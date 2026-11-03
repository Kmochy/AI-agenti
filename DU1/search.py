"""Lokální textové hledání. Nepotřebuje API, databázi ani externí knihovny."""

import math
import re
import unicodedata
from collections import Counter
from pathlib import Path


STOP_WORDS = set("a aby ai ale ano bez byl byla by co do i jak jake jakeho jako je jeho jejich jsem jsou k kde kdy ktere ktery ma mi na nad nebo nez o od po podle pro pred pri se si s tak ten to tu u v ve z za ze pouze prosim lukas lekci lekce".split())


def tokens(text: str) -> list[str]:
    normalized = unicodedata.normalize("NFKD", text.casefold())
    normalized = "".join(c for c in normalized if not unicodedata.combining(c))
    words = re.findall(r"[a-z0-9]+", normalized)
    # Jednoduché zkrácení delších slov pomáhá s českým skloňováním.
    return [w[:6] if len(w) > 6 else w for w in words if len(w) > 1 and w not in STOP_WORDS]


class TranscriptSearch:
    def __init__(self, folder: Path):
        folder = folder.resolve()
        if not folder.is_dir():
            raise ValueError(f"Složka přepisů neexistuje: {folder}")
        self.chunks: list[dict] = []
        for path in sorted(folder.glob("*.md")):
            # Nečteme odkazy směřující mimo zvolenou složku.
            if path.is_symlink() or not path.is_file() or path.resolve().parent != folder:
                continue
            lines = path.read_text(encoding="utf-8-sig").splitlines()
            units = [(number, line[start:start + 900])
                     for number, line in enumerate(lines, 1)
                     for start in range(0, max(1, len(line)), 900)]
            current: list[tuple[int, str]] = []
            size = 0
            for unit in units:
                if current and size + len(unit[1]) + 1 > 2200:
                    self._add(path.name, current)
                    current = current[-1:]  # Překryv pro kontext na hranici úseků.
                    size = len(current[0][1]) + 1
                current.append(unit)
                size += len(unit[1]) + 1
            if current:
                self._add(path.name, current)
        if not self.chunks:
            raise ValueError(f"Ve složce nejsou neprázdné přepisy .md: {folder}")
        self.counts = [Counter(tokens(chunk["text"])) for chunk in self.chunks]
        self.document_frequency = Counter(word for count in self.counts for word in count)

    def _add(self, filename: str, units: list[tuple[int, str]]) -> None:
        text = "\n".join(line for _, line in units)
        if text.strip():
            self.chunks.append({"file": filename, "start_line": units[0][0],
                                "end_line": units[-1][0], "text": text})

    def search(self, query: str, limit: int = 5) -> dict:
        if not isinstance(query, str) or not query.strip() or len(query) > 1000:
            raise ValueError("Dotaz musí být neprázdný text do 1000 znaků.")
        lesson = re.search(r"lekce[\s_-]*(\d+)", query.casefold())
        content_query = re.sub(r"lekce[\s_-]*\d+", "", query, flags=re.IGNORECASE)
        terms = set(tokens(content_query))
        ranked = []
        for chunk, counts in zip(self.chunks, self.counts):
            if lesson and not re.search(r"lekce[-_]0*" + str(int(lesson[1])) + r"(?!\d)", chunk["file"].casefold()):
                continue
            # Vážená četnost: vzácnější slova mají vyšší váhu.
            score = sum((1 + math.log(counts[t])) *
                        math.log(1 + len(self.chunks) / self.document_frequency[t])
                        for t in terms if counts[t])
            if score:
                ranked.append((score, chunk))
        ranked.sort(key=lambda item: item[0], reverse=True)
        return {"query": query, "results": [dict(chunk, score=round(score, 3))
                for score, chunk in ranked[:limit]],
                "note": "Textové hledání; prázdný výsledek není důkazem, že téma v přepisech chybí."}
