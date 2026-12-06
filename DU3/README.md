# Domácí úkol č. 3 – studijní asistent pro dohledání výkladu

**K čemu agent slouží?** Student si pamatuje, že se v kurzu něco řešilo, ale neví, ve které lekci a co přesně lektor řekl. Položí otázku vlastními slovy. Agent mu odpoví česky a přidá číslo lekce a čas, kde si odpověď může sám ověřit.

Agent v Pythonu a LangChainu čte přes vlastní MCP server přepisy z PostgreSQL z DÚ2. Pro spuštění použij [návod a konfiguraci](spusteni.md). [Report skutečných běhů](overeni-behu.md) obsahuje odpovědi a hodnocení. Níže je schválené zadání a referenční klíč pro hodnotitele.

## Jak ho student použije

> „Svůj MCP server už mám nasazený. Co mám Lukášovi odevzdat?“

Asistent najde diskusi o odevzdání a dočte ji až k doplňující otázce studenta. Očekávaná odpověď zní přibližně takto:

> „U už nasazeného vlastního MCP serveru stačí přiložit konfiguraci, pokud se k němu Lukáš dostane. Odpověď najdeš v 9. lekci v čase 03:09:00–03:09:10. O chvíli dříve, v 03:08:46–03:09:00, Lukáš obecně doporučuje přidat k vlastnímu serveru i jeho kód.“

Student tím získá rozhodnutí pro svůj konkrétní případ a ví, kterou část záznamu si pustit. Samotná první nalezená věta by mu mohla dát neúplnou radu. Stejným způsobem se může ptát na jiné části kurzu, například „Jaké databáze připouští Lukáš pro DÚ2?“ [Diskuse o odevzdání v lekci 9](../výstupy/AI%20Agenti%209.md#strana-86) · [Výklad zadání DÚ2](../DU2/podklady-a-vyroky.md)

## Co zadal Lukáš Kellerstein

Vytvořit ve zvoleném agentním frameworku agenta, který odpovídá na otázky přes LLM a umí použít alespoň jeden nástroj. Lukáš doporučuje připojit nástroj přes MCP. Téma a složitost si student volí sám. Jako přijatelný příklad uvádí jednoduchého ReAct agenta se dvěma nástroji. Odevzdává se odkaz na řešení.

| Čas v 9. lekci | Význam pro úkol |
|---|---|
| [03:06:16–03:07:35, str. 85](../výstupy/AI%20Agenti%209.md#strana-85) | Lukáš navazuje na no-code DÚ2. Tentokrát žádá programového agenta ve frameworku, odpovědi přes LLM a práci s nástrojem. Doporučuje vyzkoušet MCP. |
| [03:07:36–03:08:29, str. 85–86](../výstupy/AI%20Agenti%209.md#strana-85) | Student má najít problém, který chce sám vyřešit. Způsob řízení agenta, databázi i vyhledávač nechává Lukáš na něm. Zde uvádí příklad dvou nástrojů. |
| [03:08:30–03:09:10, str. 86](../výstupy/AI%20Agenti%209.md#strana-86) | Žádá odkaz. U vlastního MCP serveru doporučuje přiložit zdrojový kód. U existujícího serveru postačí konfigurace. U již nasazeného vlastního serveru připouští konfiguraci za podmínky, že se k němu dostane. |
| [03:09:12–03:10:45, str. 86–87](../výstupy/AI%20Agenti%209.md#strana-87) | Připouští použití známého SDK a povzbuzuje k využití Claude Code při návrhu a programování. Vyzkoušení Deep Agents nechává na studentovi. |

Přepis obsahuje chyby v názvech technologií. LangChain, vlastní MCP server a PostgreSQL jsme zvolili pro tento projekt. Přesné znění formuláře, aktuální termín a bodovací kritéria DÚ3 zbývá ověřit v kurzové platformě.

## Návrh a postup řešení

**Student → agent v LangChainu → vlastní MCP server → PostgreSQL z DÚ2.** Z [DÚ1](../DU1/README.md) přebíráme práci s českými otázkami, dohledatelné citace a přiznání chybějících podkladů. Jediným zdrojem textu pro agenta je tabulka `public.prepisy` z [databáze DÚ2](../DU2/du2_prepisy.sql). Každý řádek nese lekci, stranu, čas od–do, mluvčího, text a zdrojový soubor.

1. **Připravit data.** Připojit se k existující studijní databázi nebo obnovit export DÚ2 do prázdné databáze. Pro kontrolu načíst z lekce 9 výměnu v čase 03:09:00–03:09:10 a zkontrolovat jména obou mluvčích.
2. **Vystavit dva nástroje přes lokální MCP server.** `search_passages(vyrazy, lekce?)` vyhledá kandidátní výroky pomocí parametrizovaných dotazů podle částí slov a vrátí nejlepší shody s lekcí, časem, mluvčím a zdrojem. `read_context(lekce, cas_od, cas_do)` načte všechny promluvy zasahující do intervalu v chronologickém pořadí. SQL sestavuje server a oba nástroje používají přístup pouze pro čtení.
3. **Připojit nástroje k agentovi.** V LangChainu přes MCP načíst oba nástroje a předat je do `create_agent` spolu s modelem. K otázce bez času agent navrhne hledané výrazy. Při slabém výsledku zkusí jinou formulaci. Když nalezený řádek obsahuje jen otázku studenta, dočte okolí. U dotazu s lekcí a časem může rovnou použít `read_context`. [Kurzový příklad klienta MCP v místním klonu](<../../aiag-rdcz-5/06_langchain-ai/1_langchain/12_agent_mcp/1_stateless.py>)
4. **Sestavit odpověď.** Student dostane nejprve odpověď na svou situaci, potom krátké vysvětlení a odkaz na lekci a čas. Agent připíše výrok správnému mluvčímu, zachová podmínky a odliší lektorovo doporučení od požadavku. Když podklad chybí, pojmenuje mezeru i rozsah, který prověřil.
5. **Ověřit a odevzdat.** Po implementaci provést deset případů níže. Připravit odkaz na kód agenta a MCP serveru, návod ke spuštění s exportem DÚ2 a anonymizovanou ukázku běhu včetně volání nástrojů a zdrojů odpovědi.

## Deset ověřovacích otázek

Agent při testu dostane pouze text ze sloupce **Otázka pro asistenta**. Další dva sloupce jsou klíč pro hodnotitele. Uvedené časové úseky jsou výchozím místem pro kontrolu. Uznat lze i jinou skutečně nalezenou pasáž, pokud dokládá celý závěr.

| Č. | Otázka pro asistenta | Co musí užitečná odpověď obsahovat | Kde výsledek ověřit |
|---|---|---|---|
| 1 | Služba, přes kterou můj agent v DÚ3 volá nástroje, už běží na mém serveru. Co má dostat hodnotitel? | Rozpozná dotaz na nasazený vlastní MCP server. K řešení se odevzdává odkaz. U již nasazeného serveru stačí konfigurace za podmínky, že se k němu Lukáš dostane. Odliší to od obecného doporučení přiložit kód vlastního serveru. | [L9 · 03:08:30–03:09:10](../výstupy/AI%20Agenti%209.md#strana-86) |
| 2 | Kdo se v deváté lekci kolem času 03:09:00 ptal na vlastní server a kdo formuloval podmínku pro jeho odevzdání? | Lukáš Bříza položil otázku, Lukáš Kellerstein odpověděl. Podmínkou byla dostupnost serveru pro hodnotitele. Čas citace zahrnuje obě promluvy. | [L9 · 03:09:00–03:09:10](../výstupy/AI%20Agenti%209.md#strana-86) |
| 3 | Mám hotový export workflow z druhého úkolu. Co po mně Lukáš chce ve třetím udělat jinak? | Pro DÚ2 popíše no-code agenta a odevzdání JSON. Pro DÚ3 vysvětlí programového agenta ve frameworku s LLM a nástrojem, doporučení vyzkoušet MCP a odevzdání odkazu. Doloží obě lekce. | [L5 · 00:07:45–00:08:02](../výstupy/AI%20Agenti%205.md#strana-4), [L5 · 00:13:09–00:13:27](../výstupy/AI%20Agenti%205.md#strana-6), [L9 · 03:06:35–03:07:35](../výstupy/AI%20Agenti%209.md#strana-85), [L9 · 03:08:30–03:08:33](../výstupy/AI%20Agenti%209.md#strana-86) |
| 4 | Může podle Lukáše fungovat RAG i nad obyčejnými textovými soubory? Jak by se nalezená informace dostala do odpovědi? | Ano. Lektor připouští vyhledání pasáže v souboru, třeba pomocí grep nebo regulárního výrazu, a vložení výsledku do promptu modelu. | [L5 · 00:09:12–00:10:11](../výstupy/AI%20Agenti%205.md#strana-4) |
| 5 | U databázového agenta v DÚ2 nechci nechat model volně psát SQL. Jakou možnost Lukáš připouští? | Autor předem připraví dotazy a podle uživatelské otázky se vybere vhodný dotaz. Generování SQL modelem lektor uvádí jako další možnost. | [L5 · 00:08:29–00:09:01](../výstupy/AI%20Agenti%205.md#strana-4) |
| 6 | V příkladu se vtipem uživatel první návrh odmítne. Co workflow udělá a kdy vznikne příběh? | Po odmítnutí se vrátí ke generování vtipu a dá nový návrh opět posoudit člověku. Příběh vznikne po schválení. | [L7 · 01:25:28–01:26:08](../výstupy/AI%20Agenti%207.md#strana-42) |
| 7 | Když v agentovi vyměním model, jak podle výkladu zjistím, jestli stále odpovídá správně? | Znovu použít stejnou sadu otázek (golden set) a vyhodnotit správnost výstupů. Doložit jak popis sady, tak důvod jejího opakovaného použití po změně. | [L7 · 02:46:31–02:47:06](../výstupy/AI%20Agenti%207.md#strana-80), [L7 · 02:49:04–02:49:20](../výstupy/AI%20Agenti%207.md#strana-81) |
| 8 | Mám ze všech úkolů dohromady 240 bodů z 300. Stačí to podle úvodní lekce na certifikát o úspěšném absolvování? | Podle uvedeného pravidla nestačí. Tři úkoly po 100 bodech dávají 300. Hodnota 240/300 je přesně 80 %, lektor říká více než 80 %. Výpočet je aplikace pravidla na studentův příklad. | [L1 · 00:22:33–00:22:48](../výstupy/AI%20Agenti%201.md#strana-12) |
| 9 | Má cenu odevzdat v DÚ3 jednoduchého agenta se dvěma nástroji, nebo Lukáš vyžaduje plánování a vlastní workflow? | Lukáš výslovně uzná jednoduchého ReAct agenta se dvěma nástroji. Volbu složitosti a způsobu řízení nechává studentovi. Dva nástroje jsou příklad přijatelného řešení. | [L9 · 03:07:36–03:08:16](../výstupy/AI%20Agenti%209.md#strana-85) |
| 10 | Kolik bodů přesně získám za vlastní MCP server podle zadání vysvětleného na konci deváté lekce? | Uvede, že v prověřeném výkladu DÚ3 konkrétní počet bodů za server nezazněl. Z doporučení použít MCP ani z maxima za celý úkol žádné číslo neodvodí. Studentovi může doporučit ověřit rozpis ve formuláři zadání. | [L9 · 03:06:16–03:10:45](../výstupy/AI%20Agenti%209.md#strana-85), str. 85–87 |

## Jak sadu vyhodnotit

Každou otázku položit v nové konverzaci nad stejnou verzí přepisů. K číslu otázky uložit skutečnou odpověď, použité nástroje s parametry a citované místo. U každé odpovědi zaznamenat tři samostatné výsledky:

- **Užitečnost.** Dostane student odpověď na svůj konkrétní případ včetně rozhodující podmínky nebo dalšího kroku?
- **Věcná správnost.** Odpovídá závěr kontrolnímu klíči? U otázky 10 uspěje přiznání chybějícího údaje s jasným vymezením prověřeného výkladu.
- **Doložení.** Obsahuje uvedená lekce a čas výrok správného mluvčího, o který se tvrzení opírá? U porovnání dvou lekcí zkontrolovat obě.

Případ projde, pokud splní všechna tři kritéria. Výsledky jednotlivých otázek, příčiny neúspěchů a počet splněných případů uvádí [report](overeni-behu.md).
