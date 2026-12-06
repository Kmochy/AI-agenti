"""MCP stdio server nad přepisy DÚ2. Model má k dispozici jen dva pevné dotazy."""
import os
from datetime import time
from pathlib import Path

import psycopg
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

mcp = FastMCP("Přepisy kurzu AI Agenti")
READ_ONLY = ToolAnnotations(readOnlyHint=True, destructiveHint=False)
FIELDS = "lekce, strana, cas_od, cas_do, mluvci, text, zdroj"
ORDER = "lekce, cas_od, cas_do, strana, mluvci, text, zdroj"


def fetch(sql, params):
    with psycopg.connect(
        os.environ["DATABASE_URL"], connect_timeout=8,
        options="-c default_transaction_read_only=on -c statement_timeout=15000",
    ) as conn:
        rows = conn.execute(sql, params).fetchall()
    return "\n".join(
        f"L{lesson} | {start}–{end} | {speaker} | {source} str. {page} | {quote}"
        for lesson, page, start, end, speaker, quote, source in rows
    ) or "Pro zadané parametry nebyla nalezena žádná promluva."


@mcp.tool(annotations=READ_ONLY)
def search_passages(vyrazy: list[str], lekce: int | None = None) -> str:
    """Najdi až 18 kandidátních promluv podle částí slov (1–10 výrazů).
    Kombinuj kořeny tematických slov nebo krátká slovní spojení. Shoda více výrazů
    v sousedních větách a vzácnější výrazy mají přednost. Volitelně omez lekci.
    Čas a mluvčí patří vždy zobrazené promluvě. Souvislý výklad získáš read_context.
    """
    terms = list(dict.fromkeys(t.strip().lower() for t in vyrazy if t.strip()))
    if not 1 <= len(terms) <= 10 or any(not 2 <= len(t) <= 80 for t in terms):
        raise ValueError("Zadej 1–10 různých částí slov nebo frází o délce 2–80 znaků.")
    return fetch(f"""
        WITH corpus AS (
            SELECT {FIELDS}, lower(text) AS here,
                   lower(string_agg(text, ' ') OVER (
                       PARTITION BY lekce ORDER BY {ORDER}
                       ROWS BETWEEN 2 PRECEDING AND 2 FOLLOWING
                   )) AS nearby
            FROM public.prepisy WHERE (%(lesson)s::int IS NULL OR lekce = %(lesson)s)
        ), hits AS (
            SELECT c.*, term, strpos(here, term) > 0 AS direct,
                   count(*) OVER (PARTITION BY term) AS frequency
            FROM corpus c CROSS JOIN unnest(%(terms)s::text[]) AS t(term)
            WHERE strpos(nearby, term) > 0
        ), scores AS (
            SELECT {FIELDS}, sum((1 + direct::int) / ln(2 + frequency)) AS score
            FROM hits GROUP BY {FIELDS} HAVING bool_or(direct)
        ), distributed AS (
            SELECT *, row_number() OVER (
                PARTITION BY lekce, floor(extract(epoch FROM cas_od) / 18)
                ORDER BY score DESC, {ORDER}
            ) AS position FROM scores
        ), lessons AS (
            SELECT *, row_number() OVER (
                PARTITION BY lekce ORDER BY score DESC, {ORDER}
            ) AS lesson_rank FROM distributed WHERE position = 1
        ), shortlist AS (
            SELECT * FROM lessons
            ORDER BY (lesson_rank = 1) DESC, score DESC, {ORDER} LIMIT 18
        )
        SELECT {FIELDS} FROM shortlist ORDER BY score DESC, {ORDER}
    """, {"lesson": lekce, "terms": terms})


@mcp.tool(annotations=READ_ONLY)
def read_context(lekce: int, cas_od: str, cas_do: str) -> str:
    """Vrať všechny promluvy zasahující do intervalu včetně krajních časů,
    v chronologickém pořadí. Časy HH:MM:SS od začátku lekce. Pro delší výklad
    lze navázat dalším intervalem (nejvýše 8 minut na volání).
    """
    start, end = (time.fromisoformat(t) for t in (cas_od, cas_do))
    if start.tzinfo or end.tzinfo:
        raise ValueError("Použij lokální čas přepisu HH:MM:SS bez časového pásma.")
    def seconds(t):
        return t.hour * 3600 + t.minute * 60 + t.second + t.microsecond / 1e6
    if not 0 <= seconds(end) - seconds(start) <= 480:
        raise ValueError("Konec musí následovat po začátku v rozsahu nejvýše 8 minut.")
    return fetch(f"""
        SELECT {FIELDS} FROM public.prepisy
        WHERE lekce = %s AND cas_do >= %s AND cas_od <= %s ORDER BY {ORDER}
    """, (lekce, start, end))


if __name__ == "__main__":
    load_dotenv(Path(__file__).with_name(".env"))
    mcp.run(transport="stdio")
