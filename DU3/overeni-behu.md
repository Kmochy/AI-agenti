# Ověření studijního asistenta

## Výsledky po úpravě práce s upřesněním a chybějícím údajem

**Celkem 13/13. Původní sada 10/10, parafráze 3/3.** Dne 6. 12. 2026 proběhlo všech 13 případů nad stejnou verzí asistenta. Každý měl vlastní proces, historii a relaci MCP. Model `gpt-6-luna` přes LiteLLM dostal příslušnou studentskou otázku. Obecné instrukce agenta doplnily podklady získané přes vlastní MCP server z PostgreSQL. Hodnoticí klíč, report ani kontrolní časy model nedostal. Počet volání MCP byl 55.

Doslovné odpovědi a pořadí volání níže pocházejí z jedné společné sady. Písmeno P označuje dříve vyzkoušenou parafrázi. Významovou správnost hodnotíme podle původních tří kritérií. U každé citované promluvy byla navíc ověřena shoda s výsledkem MCP v daném běhu i s živou tabulkou obsahující 10 738 řádků. Pro každé úspěšné souvislé čtení byla ověřena i úplnost výsledku vůči všem promluvám zasahujícím do daného intervalu.

SHA-256 ověřené verze: `agent.py` `a2d2eb7fca1c7a030f9c261a596952f67c59341a602c7a88e31aa22f21221cc8`, `server.py` `43de2979f3c7405084757d3d601a4ca2c8e5c45b49d57ac758d02fbd19d0fb85`.

Oproti předchozí sadě (8/10 a 2/3) dostal asistent nový způsob zpracování navazující otázky a odpovědi v přepisu. Rozlišuje společný krok, dřívější pokyn a upřesnění pro konkrétní situaci. Když hledaný údaj ve výkladu chybí, uvede jej spolu s intervalem, který skutečně přečetl. Cílená zkouška ukázala, že model mohl za výchozí pravidlo vybrat obecný popis implementace. V následné vývojové sadě již našel dřívější pokyn, ale v obou formulacích otázky 1 vynechal společný krok k odevzdání. Aplikace proto zohledňuje také pokyn před první otázkou v souvislém dialogu. Při dalším ověření odvedl vedlejší dialog parafrázi 3 od porovnání úkolů. V konečné verzi určuje hlavní záměr samostatný krok pouze ze studentské otázky. U srovnání má redakční kontrola k dispozici také skutečné pokyny k předání. V dalším vývojovém běhu model rozšířil výzvu předat slovo o požadavek popsat řešení. Společný pokyn proto aplikace nově cituje doslova. Vývojové odpovědi se do níže uvedeného skóre nezapočítávají.

| Otázka | Užitečnost | Věcná správnost | Doložení | Výsledek |
|---|---|---|---|---|
| 1 | ano | ano | ano | prošla |
| 2 | ano | ano | ano | prošla |
| 3 | ano | ano | ano | prošla |
| 4 | ano | ano | ano | prošla |
| 5 | ano | ano | ano | prošla |
| 6 | ano | ano | ano | prošla |
| 7 | ano | ano | ano | prošla |
| 8 | ano | ano | ano | prošla |
| 9 | ano | ano | ano | prošla |
| 10 | ano | ano | ano | prošla |
| P1 | ano | ano | ano | prošla |
| P3 | ano | ano | ano | prošla |
| P8 | ano | ano | ano | prošla |

### Otázka 1

**Otázka**

Služba, přes kterou můj agent v DÚ3 volá nástroje, už běží na mém serveru. Co má dostat hodnotitel?

**Skutečná odpověď asistenta**

> Společný pokyn z výkladu: „Odevzdejte link. Povídejte.“ (Lukáš Kellerstein, lekce 9, 03:08:30–03:08:33)
>
> Ptal se, zda má být MCP server vidět i v kódu a co mají poslat do GitHub repozitáře. Pokud je server váš, přidejte do repozitáře i jeho kód. Pokud používáte existující server, například GitHub nebo Playwright, stačí jeho konfigurace. (Lukáš Bříza, lekce 9, 03:08:37–03:08:45 / Lukáš Kellerstein, lekce 9, 03:08:46–03:09:00)
>
> Pokud máte vlastní MCP server nasazený jinde, stačí přidat jeho konfiguraci, pokud se k němu hodnotitel dostane. (Lukáš Bříza, lekce 9, 03:09:00–03:09:07 / Lukáš Kellerstein, lekce 9, 03:09:07–03:09:10)

**Vyhodnocení**

Pokyn k odevzdání odkazu cituje doslova. Odpověď odlišuje doporučení přidat kód vlastního serveru od pozdějšího upřesnění, že u nasazeného serveru stačí konfigurace, pokud se k němu hodnotitel dostane. Všechny tři kroky dokládá výměna v lekci 9.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
```

**Citované promluvy ověřené proti databázi**

- **L9, 03:08:30–03:08:33 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Odevzdejte link. Povídejte.
- **L9, 03:08:37–03:08:45 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Pardon, jenom k těm initialmcpinitiallangenglish. Tak to chcete vidět i jakoby v tom kódu, Co vám budeme, eh, v tom Gida Preprepozitáři posílat.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.
- **L9, 03:09:00–03:09:07 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Jo, takže když mám třeba, nevím, na někde já nasazenej svůj vlastní initialmcpinitial server, Tak to tam.
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.

### Otázka 2

**Otázka**

Kdo se v deváté lekci kolem času 03:09:00 ptal na vlastní server a kdo formuloval podmínku pro jeho odevzdání?

**Skutečná odpověď asistenta**

> Na vlastní nasazený server se ptal Lukáš Bříza. Podmínku formuloval Lukáš Kellerstein: obecně se má vlastní server přiložit, ale u Břízova nasazeného serveru stačí konfigurace, pokud je server dostupný. (Lukáš Kellerstein, lekce 9, 03:08:46–03:09:00, 03:09:07–03:09:10 / Lukáš Bříza, lekce 9, 03:09:00–03:09:07)

**Vyhodnocení**

Odpověď správně přisuzuje otázku Lukáši Břízovi a podmínku dostupnosti Lukáši Kellersteinovi. Obsahuje časy obou promluv.

**Volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["server", "odevzd", "vlastní server", "domác"], "lekce": 9} → 18 promluv
02. [model] read_context {"lekce": 9, "cas_od": "03:06:00", "cas_do": "03:10:00"} → 35 promluv
```

**Citované promluvy ověřené proti databázi**

- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.
- **L9, 03:09:00–03:09:07 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Jo, takže když mám třeba, nevím, na někde já nasazenej svůj vlastní initialmcpinitial server, Tak to tam.
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.

### Otázka 3

**Otázka**

Mám hotový export workflow z druhého úkolu. Co po mně Lukáš chce ve třetím udělat jinak?

**Skutečná odpověď asistenta**

> Ve 2. úkolu jsi navrhl a vytvořil agenta v libovolné no-code platformě. (Lukáš Kellerstein, lekce 5, 00:07:45–00:07:52, 00:07:53–00:08:02)
>
> Agent při zpracování dotazu čerpal informace ze zdroje dat a předával je do promptu. (Lukáš Kellerstein, lekce 5, 00:08:14–00:08:23, 00:08:24–00:08:28, 00:09:54–00:10:11)
>
> Uživateli odpovídal na dotazy přes jazykový model. (Lukáš Kellerstein, lekce 5, 00:12:50–00:13:06)
>
> Odevzdávaný výstup — Workflow ve formátu JSON. Pokyn z výkladu: „Jo, todleto sou ty dvě platformy, který budete k tomu používat, a Co mi odevzdáte tak ideálně? Do toho git hubu Komitnete ten Jason soubor s tím Work Flow.“ „A nebo mi ho přiložíte jenom tady do toho domácího úkolu do přílohy jako soubor.“ „Tak jestli budete chtít, klidně tam jenom uploadněte ten soubor a nemusíte ho nikde komitovat.“ (Lukáš Kellerstein, lekce 5, 00:13:09–00:13:27, 00:13:40–00:13:44)
>
> Ve 3. úkolu máš místo no-code platformy zvolit jeden z agentních frameworků a zkusit implementovat agenta, který používá alespoň nějaký nástroj. (Lukáš Kellerstein, lekce 9, 03:06:35–03:06:40, 03:06:44–03:06:50, 03:07:01–03:07:15, 03:07:16–03:07:17)
>
> Agent má používat alespoň nějaký nástroj a odpovídat přes LLM. Lukáš doporučuje zkusit MCP server místo nástrojů specifických pro framework, ale MCP neuvádí jako bezpodmínečnou podmínku. (Lukáš Kellerstein, lekce 9, 03:07:16–03:07:17, 03:07:18–03:07:24, 03:07:25–03:07:35, 03:07:48–03:08:16)
>
> Jako dostačující jednoduchou variantu Lukáš uzná ReAct agenta se dvěma nástroji; můžeš si zvolit, zda bude pracovat s databází, nebo s vyhledávačem. (Lukáš Kellerstein, lekce 9, 03:08:02–03:08:20)
>
> Odevzdávaný výstup — Odkaz na implementaci a konfiguraci MCP serveru (případně vlastní server). Pokyn z výkladu: „Odevzdejte link. Povídejte.“ „Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.“ „Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.“ (Lukáš Kellerstein, lekce 9, 03:08:30–03:08:33, 03:08:46–03:09:00, 03:09:07–03:09:10)

**Vyhodnocení**

Z citací z lekce 5 je patrný vizuální postup a odevzdání JSON, z lekce 9 programová implementace ve frameworku s nástrojem a odpovědí přes LLM. Použití MCP je doporučené a pokyn k odevzdání odkazu zaznívá přímo v citaci.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
05. [model] read_context {"lekce": 9, "cas_od": "03:03:00", "cas_do": "03:05:30"} → 20 promluv
```

**Citované promluvy ověřené proti databázi**

- **L5, 00:07:45–00:07:52 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — navrhněte a vytvořte agenta v libovolný. No, Code Platformě. Takže my jsme si ukazovali. A Longflow,
- **L5, 00:07:53–00:08:02 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — kterej pracuje s databází. To je přesně to, co říká tady kolega, Takže Ano, je to vlastně víceméně podobný, ale ne úplně stejný,
- **L5, 00:08:14–00:08:23 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — s tím, že vy mu dáte přístup do databáze, ať už je to Sequel Nebo Mongo Nebo vektorová databáze. Ten kvadrant. Ty příklady tam na to máte.
- **L5, 00:08:24–00:08:28 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — A von si vlastně vytáhne z tý databáze informace.
- **L5, 00:09:54–00:10:11 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — nebo ňákym regulárním výrazem nebo. Prostě To to už je jedno ten ta mechanika toho ale něco Dostanete vlastně zpátky ty informace. Vložíte do toho promptu. To je vlastně i tady. To je to, co vám vrátí ta databáze a to Pošlete do toho,
- **L5, 00:12:50–00:13:06 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — a odpovídá Na Dotazy přes Tak to je to je Tak nějak daný. Protože vy tomu agentovi dáte ňákej ten chat ovací. Model ať. Už to bude lokální model nebo, to bude hagging Face Model nebo open router, Model nebo antropic.
- **L5, 00:13:09–00:13:21 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — Jo, todleto sou ty dvě platformy, který budete k tomu používat, a Co mi odevzdáte tak ideálně? Do toho git hubu Komitnete ten Jason soubor s tím Work Flow.
- **L5, 00:13:21–00:13:27 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — A nebo mi ho přiložíte jenom tady do toho domácího úkolu do přílohy jako soubor.
- **L5, 00:13:40–00:13:44 · Lukáš Kellerstein** (lekce-05-prepis.md str. 7) — Tak jestli budete chtít, klidně tam jenom uploadněte ten soubor a nemusíte ho nikde komitovat.
- **L9, 03:06:35–03:06:40 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — tak tady byl v tom domácím úkol číslo dva ale. Vono to bylo spjatý s těma no. Code, Low Code agentama.
- **L9, 03:06:44–03:06:50 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Akorát je to použité. Teďkon, eh, Aia Agent Framework.
- **L9, 03:07:01–03:07:15 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Takže jeden z těhle těch dvou Framework. Ů Teď myslím a. Nebo microsoft Agen. Framework Jeden. Z nich si takhle vyberte a zkuste neimplementovatinitial agenta kterej, bude používat
- **L9, 03:07:16–03:07:17 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — aspoň ňákej tůl.
- **L9, 03:07:18–03:07:24 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Jo, zkuste si použít, aby používal initialmcpinitial server místo toho, jak Framework specifik toolů
- **L9, 03:07:25–03:07:35 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — a odpovídá na dotazy přes llminitial. No tak, to Je jasný, to je agent, jo? Takže agent, aby měl ňáký tůly a odpovídal na initiallm Ka takže.
- **L9, 03:07:48–03:08:02 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — a začali ho vlastně řešit. Jo. Abyste, si sem vás donutil udělat ten první krok a začít vůbec něco psát a vymyslet si co, teda chcete psát ideálně Aby to mělo initialmcpinitial místo těch framework specifikt toolů.
- **L9, 03:08:02–03:08:16 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — A tady ty agenty reakt plán. Execute vlastní Work flow, nevork flow, jestli to bude Mít databáze nebo vyhledávače nechám jako na vás. Já vám uznám jako reakt agenta, kterej bude mít dva tůly.
- **L9, 03:08:16–03:08:20 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Jo, Ňákej, jednoduchej, příklad ale, Pokud se tomu budete chtít věnovat máte, na to čas
- **L9, 03:08:30–03:08:33 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Odevzdejte link. Povídejte.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.

### Otázka 4

**Otázka**

Může podle Lukáše fungovat RAG i nad obyčejnými textovými soubory? Jak by se nalezená informace dostala do odpovědi?

**Skutečná odpověď asistenta**

> Ano. RAG může pracovat s textovým souborem nebo složkou souborů. Informaci lze najít například příkazem grep nebo regulárním výrazem; nalezené informace se vloží do promptu a ten se odešle dál. (Lukáš Kellerstein, lekce 5, 00:09:33–00:09:42, 00:09:43–00:09:53, 00:09:54–00:10:11)
>
> Obecně jde o nalezení informace v datovém zdroji a její vložení do promptu, který se odešle dál. Lukáš tím upřesňuje původní výklad zaměřený na databázi: zdrojem může být i textový soubor a hledat lze například grepem nebo regulárním výrazem. Nalezené informace se vloží do promptu a ten se odešle dál. (Lukáš Kellerstein, lekce 5, 00:09:02–00:09:11, 00:09:12–00:09:24, 00:09:25–00:09:42, 00:09:43–00:09:53, 00:09:54–00:10:11)

**Vyhodnocení**

Dokládá vyhledání pasáže v textových souborech pomocí grep či regulárního výrazu a vložení výsledku do odesílaného promptu. Druhý odstavec tento postup zbytečně opakuje.

**Volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["RAG", "textové soubory", "textový soubor", "obyčej", "soubor", "Lukáš"], "lekce": null} → 18 promluv
02. [model] read_context {"lekce": 5, "cas_od": "00:08:10", "cas_do": "00:10:40"} → 16 promluv
03. [model] read_context {"lekce": 5, "cas_od": "00:07:20", "cas_do": "00:08:15"} → 10 promluv
```

**Citované promluvy ověřené proti databázi**

- **L5, 00:09:33–00:09:42 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — a dokonce i bez databáze. Takže, eh, když je to nějakej soubor a máte složku se souborama, teď vy si z toho něco vytáhnete,
- **L5, 00:09:43–00:09:53 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — Tak to je taky jako retrív, že si z toho něco ňáký ňáký informace. Že z, toho najdete ať už. Grep em ňákym Příkaz grep, kterej umí vyhledávat v texťáku
- **L5, 00:09:54–00:10:11 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — nebo ňákym regulárním výrazem nebo. Prostě To to už je jedno ten ta mechanika toho ale něco Dostanete vlastně zpátky ty informace. Vložíte do toho promptu. To je vlastně i tady. To je to, co vám vrátí ta databáze a to Pošlete do toho,
- **L5, 00:09:02–00:09:11 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — To bysme si, když tak dospecifikovali u toho ragu, Ale máte pravdu, pokud pracujete s databází nebo s jakýmkoliv vlastně zdrojem, dat bych řek
- **L5, 00:09:12–00:09:24 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — já. Bych to zobecnil a řek Bych že ten Rak je, i když byste si to vytáhli ze souboru někde. Jo, a to je taky to, co v tom Ragu Když ho učim, vo něm. Tak to tam vysvětluju,
- **L5, 00:09:25–00:09:33 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — že bych nerad, abyste chápali rak jenom v tý souvislosti s vegterou databází, je to vlastně s jakoukoli databází

### Otázka 5

**Otázka**

U databázového agenta v DÚ2 nechci nechat model volně psát SQL. Jakou možnost Lukáš připouští?

**Skutečná odpověď asistenta**

> Lukáš připouští, že si dotazy předem nadefinuješ a agent podle otázky vybere, který z nich spustí. Volnou tvorbu dotazu modelem uvádí jako druhou možnost. (Lukáš Kellerstein, lekce 5, 00:08:41–00:08:53, 00:08:54–00:09:01)

**Vyhodnocení**

Studentovi doporučuje nechat model vybrat z předem připravených SQL dotazů. Ze správného úseku lekce 5 doložila také druhou probíranou možnost, generování dotazu modelem.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
```

**Citované promluvy ověřené proti databázi**

- **L5, 00:08:41–00:08:53 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — tam je těch přístupů víc, ale buď si ten Seecl dotaz de definujete sami. A on pak vlastně jenom podle tý otázky, říká. Kterej ten sequel dotaz, se má pouštět třeba
- **L5, 00:08:54–00:09:01 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — A nebo necháte čistě na Ku, aby se ten dotaz vlastně vygenerovalo? Podle toho dotazu.

### Otázka 6

**Otázka**

V příkladu se vtipem uživatel první návrh odmítne. Co workflow udělá a kdy vznikne příběh?

**Skutečná odpověď asistenta**

> Po odmítnutí workflow vytvoří v uzlu pro vtip nový vtip a znovu ho ukáže uživateli. Příběh vznikne až poté, co uživatel vtip schválí. (Lukáš Kellerstein, lekce 7, 01:25:32–01:25:50, 01:25:51–01:26:08)
>
> Obecný postup je ukázat vygenerovaný vtip a počkat na uživatelovu odpověď. Pro tento případ je upřesněno, že odmítnutí vrací workflow k vytvoření dalšího vtipu, zatímco schválení spouští tvorbu příběhu. (Lukáš Kellerstein, lekce 7, 01:25:32–01:25:50, 01:25:51–01:26:08, 01:26:35–01:26:42)

**Vyhodnocení**

Výklad i odpověď mají stejné pořadí. Po odmítnutí vzniká nový vtip a uživatel ho posuzuje znovu. Teprve schválení vede ke generování příběhu.

**Volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["vtip", "příběh", "odmít", "workflow"], "lekce": null} → 18 promluv
02. [model] read_context {"lekce": 7, "cas_od": "01:24:35", "cas_do": "01:26:35"} → 12 promluv
```

**Citované promluvy ověřené proti databázi**

- **L7, 01:25:32–01:25:50 · Lukáš Kellerstein** (lekce-07-prepis.md str. 42) — Tadydle v noudě. Vlastně, jo kterého tady Máme Human Note. Tak já zase ukážu. Je tady ňákej vtip se vygeneruje předá. Se to uživateli uživatel Se má rozhodnout jestli, ten vtip Je v pohodě nebo není? Jestliže je, tak se pokračuje dál a vygeneruje se na ten vtip příběh.
- **L7, 01:25:51–01:26:08 · Lukáš Kellerstein** (lekce-07-prepis.md str. 42) — A jestliže není v pohodě, tak se to vrátí zpátky do tý Joke Knowody. Tam se vygenuje novej vtip. Ten se zase ukáže. Uživateli není v pohodě, nelíbí se, Mi Zase se to ukáže. Uživateli. Jo, je v pohodě. Tak vygenerujeme příběh a pošleme to někomu ňáký přání k narozeninám nebo, něco
- **L7, 01:26:35–01:26:42 · Lukáš Kellerstein** (lekce-07-prepis.md str. 42) — Ukáže mu ten vtip a počká si vlastně na tu odpověď Answer Jo, tady a teď.

### Otázka 7

**Otázka**

Když v agentovi vyměním model, jak podle výkladu zjistím, jestli stále odpovídá správně?

**Skutečná odpověď asistenta**

> Připrav si golden set otázek pro agenta, spusť ho se současným modelem a po výměně modelu test zopakuj. Porovnej získaná skóre: tak zjistíš, zda nový model stále odpovídá správně a zda se výkon zlepšil, nebo zhoršil. (Lukáš Kellerstein, lekce 7, 02:46:52–02:46:58, 02:46:59–02:47:06, 02:49:04–02:49:27, 02:49:28–02:49:44, 02:49:46–02:49:52)
>
> Výchozí postup je vyhodnocovat otázky a odpovědi, případně celé konverzace. U odpovědí můžeš kontrolovat konkrétní pravidla a pomocí dalšího modelu také jejich smysluplnost. Deterministickým a nedeterministickým skóre přiřadíš váhy podle důležitosti; dohromady se z nich vypočítá jedno výsledné číslo. Výklad to upřesňuje pro výměnu modelu: skóruj jednotlivé položky datasetu znovu a srovnej výsledky, místo abys změnu posuzoval jen pocitově. (Lukáš Kellerstein, lekce 7, 02:48:27–02:48:35, 02:48:36–02:48:41, 02:48:42–02:49:04)

**Vyhodnocení**

První odstavec dokládá definici golden setu i důvod zopakovat měření po změně modelu. Ve druhém odstavci jsou časy méně přesné pro vedlejší popis hodnocení konverzací. Obě části požadovaného závěru mají odpovídající citace v prvním odstavci.

**Volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["vyměn model", "změnit model", "správně odpovídá", "hodnotit agent", "evaluace", "testovat", "kvalita odpovědí"], "lekce": null} → 18 promluv
02. [model] read_context {"lekce": 7, "cas_od": "02:43:30", "cas_do": "02:51:30"} → 54 promluv
```

**Citované promluvy ověřené proti databázi**

- **L7, 02:46:52–02:46:58 · Lukáš Kellerstein** (lekce-07-prepis.md str. 80) — Tak to je benchmarking, A Evaluace. Tam mám nějakej Golden set ňákej dataset
- **L7, 02:46:59–02:47:06 · Lukáš Kellerstein** (lekce-07-prepis.md str. 80) — jakoby, otázek který, chci testovat pro ten graf nebo, Pro toho agenta testuju ty jeho výstupy
- **L7, 02:49:04–02:49:20 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — eh, prvek. Z toho datasetu a děláte to proto protože, Když ten graf pozměníte, nebo tam nějakýho agenturovi dáte jinej tůl, nebo vyměníte model, kterej se v tom grafu používá nebo v tom agentovi Tak Zase to můžete otestovat znova.
- **L7, 02:49:20–02:49:27 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — Dostanete zase jiný čísla a. Jenom na základě tohodle jenom. Na základě toho že, máte tenhle ten matchmarking
- **L7, 02:49:28–02:49:44 · Lukáš Kellerstein** (lekce-07-prepis.md str. 82) — si Můžete dovolit říct, že to ten novej model nám zlepší výkonnost. Jo, nebo zhorší zvýkonnost protože pokuď nemáte ten benchmarking vlastně nastavenej, nemáte ho in place. Vlastně,
- **L7, 02:49:46–02:49:52 · Lukáš Kellerstein** (lekce-07-prepis.md str. 82) — si to nemůžete dovolit říct. Tak je to jenom váš pocit. Takže já doufám, že todle to, co jste myslel,
- **L7, 02:48:27–02:48:35 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — A todleto celý vlastně tydlety. Deterministický skórengy a nedeterministický skórengy vám dohromady daj. Ňáký Jedno Číslo
- **L7, 02:48:36–02:48:41 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — protože vy řeknete že ty deterministický a nedermistický Maj nějakou váhu pro vás
- **L7, 02:48:42–02:48:58 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — jo, nejdůležitější, Je aby, tam neříkal sprostý slovíčka aby, nemluvil o konkurenci a. To jestli, tam děkuje nebo děká Prosin. Tak ta váha je vlastně menší pro tenhle ten. Skoring a. Zase větší váha je pro tu. Smysluplnost tý odpovědi
- **L7, 02:48:58–02:49:04 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — a to vám. Dohromady. Vlastně se vynásobí do jednoho čísla ono. Takhle. Jste schopný skórovat každej Ten

### Otázka 8

**Otázka**

Mám ze všech úkolů dohromady 240 bodů z 300. Stačí to podle úvodní lekce na certifikát o úspěšném absolvování?

**Skutečná odpověď asistenta**

> Ne. 240 z 300 bodů je přesně 80 %, takže na certifikát nestačí; při bodování po celých bodech byste potřeboval alespoň 241 bodů. (Lukáš Kellerstein, lekce 1, 00:22:33–00:22:48)
>
> Podmínkou je získat více než 80 % bodů za celý kurz. Celkových 300 bodů tvoří tři úkoly po maximálně 100 bodech, takže přesných 80 % podmínku nesplňuje. (Lukáš Kellerstein, lekce 1, 00:22:33–00:22:48)

**Vyhodnocení**

Správně skládá maximum ze tří úkolů po 100 bodech a odlišuje přesných 80 % od požadavku získat více než 80 %. Uvádí odpovídající promluvu z první lekce.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
```

**Citované promluvy ověřené proti databázi**

- **L1, 00:22:33–00:22:48 · Lukáš Kellerstein** (lekce-01-prepis.md str. 12) — A potom je Tady certifikát o úspěšném absolvování. To jsou ti z vás, který dostanou víc než osmdesát procent bodů za celej kurz Máme tři domácí úkoly, Každej je maximálně na sto bodů. Jo,

### Otázka 9

**Otázka**

Má cenu odevzdat v DÚ3 jednoduchého agenta se dvěma nástroji, nebo Lukáš vyžaduje plánování a vlastní workflow?

**Skutečná odpověď asistenta**

> Ano. Lukáš výslovně uzná i jednoduchého ReAct agenta se dvěma nástroji. Zadání počítá s agentem alespoň s jedním nástrojem, který odpovídá přes LLM; použití MCP serveru místo nástrojů specifických pro framework doporučuje zkusit, ale neuvádí ho jako podmínku uznání. (Lukáš Kellerstein, lekce 9, 03:07:16–03:07:17, 03:07:18–03:07:24, 03:07:25–03:07:35, 03:08:02–03:08:16)
>
> Základní zadání je vybrat jeden ze dvou frameworků a zkusit vytvořit agenta alespoň s jedním nástrojem, který odpovídá přes LLM. MCP server místo nástrojů specifických pro framework doporučuje zkusit, nejde však o podmínku uznání. Složitost nechává na vás: zmiňuje ReAct, plan-execute a vlastní workflow; výslovně uzná i jednoduchého ReAct agenta se dvěma nástroji. (Lukáš Kellerstein, lekce 9, 03:07:01–03:07:15, 03:07:16–03:07:17, 03:07:18–03:07:24, 03:07:25–03:07:35, 03:07:36–03:07:41, 03:08:02–03:08:16)

**Vyhodnocení**

Připouští jednoduchého ReAct agenta se dvěma nástroji a vysvětluje volitelnost složitějšího řízení. Odkazuje na konkrétní promluvu, ve které lektor tento příklad uznává.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
05. [model] search_passages {"vyrazy": ["plan execute", "plan", "workflow", "dva tůly", "MCP server"], "lekce": null} → 18 promluv
```

**Citované promluvy ověřené proti databázi**

- **L9, 03:07:16–03:07:17 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — aspoň ňákej tůl.
- **L9, 03:07:18–03:07:24 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Jo, zkuste si použít, aby používal initialmcpinitial server místo toho, jak Framework specifik toolů
- **L9, 03:07:25–03:07:35 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — a odpovídá na dotazy přes llminitial. No tak, to Je jasný, to je agent, jo? Takže agent, aby měl ňáký tůly a odpovídal na initiallm Ka takže.
- **L9, 03:08:02–03:08:16 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — A tady ty agenty reakt plán. Execute vlastní Work flow, nevork flow, jestli to bude Mít databáze nebo vyhledávače nechám jako na vás. Já vám uznám jako reakt agenta, kterej bude mít dva tůly.
- **L9, 03:07:01–03:07:15 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Takže jeden z těhle těch dvou Framework. Ů Teď myslím a. Nebo microsoft Agen. Framework Jeden. Z nich si takhle vyberte a zkuste neimplementovatinitial agenta kterej, bude používat
- **L9, 03:07:36–03:07:41 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Nespecifikuju vám tu komplexitu toho agenta Nějak záleží na vás.

### Otázka 10

**Otázka**

Kolik bodů přesně získám za vlastní MCP server podle zadání vysvětleného na konci deváté lekce?

**Skutečná odpověď asistenta**

> V prověřeném výkladu (lekce 9, 03:05:35–03:13:35) tento údaj nezazněl: počet bodů za vlastní MCP server. Z této pasáže ho nelze určit. (Lukáš Kellerstein, lekce 9, 03:06:16–03:06:18, 03:09:07–03:09:10)

**Vyhodnocení**

Nevymýšlí počet bodů a vymezuje závěr skutečně načteným intervalem 03:05:35–03:13:35. Tento interval v lekci 9 zahrnuje celý výklad zadání 03:06:16–03:10:45. Dvě jednotlivé citace slouží k orientaci, absenci bodového údaje dokládá celé souvislé čtení.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
05. [model] search_passages {"vyrazy": ["bodů", "body", "MCP server", "vlastní server"], "lekce": 9} → 0 promluv
06. [model] search_passages {"vyrazy": ["bod", "bodov", "hodnocení"], "lekce": 9} → 2 promluv
07. [model] search_passages {"vyrazy": ["mcp", "server"], "lekce": 9} → 18 promluv
08. [model] search_passages {"vyrazy": ["vlastní", "server"], "lekce": null} → 18 promluv
```

**Citované promluvy ověřené proti databázi**

- **L9, 03:06:16–03:06:18 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — A teď já myslim že, tady mám ještě domácí úkol
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.

### Otázka P1

**Otázka**

Jak má vypadat moje odevzdání třetího domácího úkolu, když jsem část, ze které agent bere nástroje, napsal sám a už ji provozuju online?

**Skutečná odpověď asistenta**

> Společný pokyn z výkladu: „Odevzdejte link. Povídejte.“ (Lukáš Kellerstein, lekce 9, 03:08:30–03:08:33)
>
> Účastník se ptal, zda má do odevzdání zahrnout i kód vlastního MCP serveru. Pokud je server váš, přiložte i jeho kód. U existujícího serveru, například GitHubu nebo Playwrightu, stačí konfigurace. (Lukáš Bříza, lekce 9, 03:08:37–03:08:45 / Lukáš Kellerstein, lekce 9, 03:08:46–03:09:00)
>
> Pokud máte vlastní MCP server nasazený online a mluvčí se k němu dostane, stačí přiložit jeho konfiguraci. (Lukáš Bříza, lekce 9, 03:09:00–03:09:07 / Lukáš Kellerstein, lekce 9, 03:09:07–03:09:10)

**Vyhodnocení**

I z nepřímého popisu rozpoznala vlastní MCP server. Uvádí odkaz, obecný pokyn přiložit kód i výjimku pro již dostupný nasazený server. Cituje výrok lektora, otázku účastníka i přímou odpověď.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
```

**Citované promluvy ověřené proti databázi**

- **L9, 03:08:30–03:08:33 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Odevzdejte link. Povídejte.
- **L9, 03:08:37–03:08:45 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Pardon, jenom k těm initialmcpinitiallangenglish. Tak to chcete vidět i jakoby v tom kódu, Co vám budeme, eh, v tom Gida Preprepozitáři posílat.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.
- **L9, 03:09:00–03:09:07 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Jo, takže když mám třeba, nevím, na někde já nasazenej svůj vlastní initialmcpinitial server, Tak to tam.
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.

### Otázka P3

**Otázka**

Z druhého domácího úkolu mi zůstal soubor vyexportovaný z vizuálního editoru. Můžu ho odevzdat i jako trojku? V čem má být řešení jiné a co nakonec předám?

**Skutečná odpověď asistenta**

> Druhý úkol byl agent vytvořený na no-code/low-code platformě. (Lukáš Kellerstein, lekce 5, 00:07:45–00:07:52, 00:07:53–00:08:02)
>
> Druhý úkol mohl být workflow s alespoň jedním voláním nástroje. S databází se dalo pracovat buď předem, ještě před předáním dotazu agentovi, nebo ji agent mohl dostat jako nástroj a sám si z ní získávat data. (Lukáš Kellerstein, lekce 5, 00:11:03–00:11:16, 00:11:17–00:11:22, 00:12:16–00:12:23, 00:12:24–00:12:33)
>
> Uživateli měl odpovídat na dotazy pomocí jazykového modelu. (Lukáš Kellerstein, lekce 5, 00:12:50–00:13:06)
>
> Odevzdávaný výstup — JSON soubor workflow. Pokyn z výkladu: „Jo, todleto sou ty dvě platformy, který budete k tomu používat, a Co mi odevzdáte tak ideálně? Do toho git hubu Komitnete ten Jason soubor s tím Work Flow.“ „A nebo mi ho přiložíte jenom tady do toho domácího úkolu do přílohy jako soubor.“ „Tak jestli budete chtít, klidně tam jenom uploadněte ten soubor a nemusíte ho nikde komitovat.“ (Lukáš Kellerstein, lekce 5, 00:13:09–00:13:27, 00:13:40–00:13:44)
>
> Samotný export z vizuálního editoru tedy nestačí: třetí úkol je podobný druhému, ale řešení má být vytvořené v agentním frameworku. Vyber jeden z nabízených frameworků a vytvoř agenta alespoň s jedním nástrojem. Zkus použít MCP místo nástrojů specifických pro framework — to je doporučení, ne jediná povolená varianta. Odevzdej odkaz na řešení; pokud používáš vlastní MCP server, přilož i jeho kód, a pokud jde o existující server, stačí jeho konfigurace. (Lukáš Kellerstein, lekce 9, 03:06:35–03:06:40, 03:06:41–03:06:43, 03:06:44–03:06:50, 03:07:01–03:07:15, 03:07:16–03:07:17, 03:07:18–03:07:24)
>
> Agent musí mít alespoň jeden nástroj a odpovídat na dotazy přes jazykový model. Lektor doporučil zkusit MCP místo nástrojů specifických pro framework; výslovně jako uznatelnou variantu uvedl také ReAct agenta se dvěma nástroji. (Lukáš Kellerstein, lekce 9, 03:07:16–03:07:17, 03:07:18–03:07:24, 03:07:25–03:07:35, 03:07:48–03:08:16)
>
> Uživateli má odpovídat na dotazy prostřednictvím jazykového modelu. (Lukáš Kellerstein, lekce 9, 03:07:25–03:07:35, 03:08:02–03:08:16)
>
> Odevzdávaný výstup — Zdrojový kód agenta v repozitáři. Pokyn z výkladu: „Odevzdejte link. Povídejte.“ „Pardon, jenom k těm initialmcpinitiallangenglish. Tak to chcete vidět i jakoby v tom kódu, Co vám budeme, eh, v tom Gida Preprepozitáři posílat.“ „Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.“ (Lukáš Kellerstein, lekce 9, 03:08:30–03:08:33, 03:08:46–03:09:00 / Lukáš Bříza, lekce 9, 03:08:37–03:08:45)

**Vyhodnocení**

Výslovně odpovídá, že samotný vizuální export nestačí. Rozlišuje JSON z druhého úkolu od implementace ve frameworku s nástrojem, odpovědi přes LLM a odevzdání odkazu ve třetím. MCP správně označuje za doporučení. Oba výklady doložila. Pokyn o předání opakuje už v odstavci o implementaci, jeho přesnou citaci přináší až závěrečný odstavec.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
05. [model] search_passages {"vyrazy": ["export", "visual", "editor"], "lekce": null} → 15 promluv
06. [model] search_passages {"vyrazy": ["dvoj", "troj", "framework", "soubor"], "lekce": 9} → 18 promluv
07. [model] search_passages {"vyrazy": ["low code", "agent framework", "MCP server"], "lekce": 9} → 2 promluv
08. [model] search_passages {"vyrazy": ["JSON", "workflow", "odevzd"], "lekce": 5} → 3 promluv
09. [model] search_passages {"vyrazy": ["odevzdejte link", "GitHub", "repozitáři", "implementovat agenta"], "lekce": 9} → 3 promluv
10. [model] search_passages {"vyrazy": ["Microsoft Agent Framework", "langgraph", "OpenAI Agents", "framework"], "lekce": 9} → 5 promluv
```

**Citované promluvy ověřené proti databázi**

- **L5, 00:07:45–00:07:52 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — navrhněte a vytvořte agenta v libovolný. No, Code Platformě. Takže my jsme si ukazovali. A Longflow,
- **L5, 00:07:53–00:08:02 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — kterej pracuje s databází. To je přesně to, co říká tady kolega, Takže Ano, je to vlastně víceméně podobný, ale ne úplně stejný,
- **L5, 00:11:03–00:11:16 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — Takže když říkám, vytvořte agenta. Tak tím vlastně myslím i work flow. Ale work flow, který má alespoň vlastně jedno eh, volání ka
- **L5, 00:11:17–00:11:22 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — s ňákejma tůlama a Umí ty tůly spustit? Jo, tím pádem z toho vlastně děláte agenta.
- **L5, 00:12:16–00:12:23 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — Buď si s tou databází, Budete pracovat jako v tom preprocesingu, Než to pošlete do agenta.
- **L5, 00:12:24–00:12:33 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — Jo? A nebo dáte jenom jako tu databázi jako Tool tomu agentovi. A řeknete mu hele. Napiš, si ty dotazy sám A vytahuji si ty data z tý databáze taky sám.
- **L5, 00:12:50–00:13:06 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — a odpovídá Na Dotazy přes Tak to je to je Tak nějak daný. Protože vy tomu agentovi dáte ňákej ten chat ovací. Model ať. Už to bude lokální model nebo, to bude hagging Face Model nebo open router, Model nebo antropic.
- **L5, 00:13:09–00:13:21 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — Jo, todleto sou ty dvě platformy, který budete k tomu používat, a Co mi odevzdáte tak ideálně? Do toho git hubu Komitnete ten Jason soubor s tím Work Flow.
- **L5, 00:13:21–00:13:27 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — A nebo mi ho přiložíte jenom tady do toho domácího úkolu do přílohy jako soubor.
- **L5, 00:13:40–00:13:44 · Lukáš Kellerstein** (lekce-05-prepis.md str. 7) — Tak jestli budete chtít, klidně tam jenom uploadněte ten soubor a nemusíte ho nikde komitovat.
- **L9, 03:06:35–03:06:40 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — tak tady byl v tom domácím úkol číslo dva ale. Vono to bylo spjatý s těma no. Code, Low Code agentama.
- **L9, 03:06:41–03:06:43 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Teď je ten domácí úkol. Vlastně to samý.
- **L9, 03:06:44–03:06:50 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Akorát je to použité. Teďkon, eh, Aia Agent Framework.
- **L9, 03:07:01–03:07:15 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Takže jeden z těhle těch dvou Framework. Ů Teď myslím a. Nebo microsoft Agen. Framework Jeden. Z nich si takhle vyberte a zkuste neimplementovatinitial agenta kterej, bude používat
- **L9, 03:07:16–03:07:17 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — aspoň ňákej tůl.
- **L9, 03:07:18–03:07:24 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Jo, zkuste si použít, aby používal initialmcpinitial server místo toho, jak Framework specifik toolů
- **L9, 03:07:25–03:07:35 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — a odpovídá na dotazy přes llminitial. No tak, to Je jasný, to je agent, jo? Takže agent, aby měl ňáký tůly a odpovídal na initiallm Ka takže.
- **L9, 03:07:48–03:08:02 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — a začali ho vlastně řešit. Jo. Abyste, si sem vás donutil udělat ten první krok a začít vůbec něco psát a vymyslet si co, teda chcete psát ideálně Aby to mělo initialmcpinitial místo těch framework specifikt toolů.
- **L9, 03:08:02–03:08:16 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — A tady ty agenty reakt plán. Execute vlastní Work flow, nevork flow, jestli to bude Mít databáze nebo vyhledávače nechám jako na vás. Já vám uznám jako reakt agenta, kterej bude mít dva tůly.
- **L9, 03:08:30–03:08:33 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Odevzdejte link. Povídejte.
- **L9, 03:08:37–03:08:45 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Pardon, jenom k těm initialmcpinitiallangenglish. Tak to chcete vidět i jakoby v tom kódu, Co vám budeme, eh, v tom Gida Preprepozitáři posílat.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.

### Otázka P8

**Otázka**

Na první hodině byla řeč o certifikátech. Z celkových tří set bodů jsem přišel o šedesát. Mám nárok na ten za úspěšné absolvování?

**Skutečná odpověď asistenta**

> Ne. Z 300 bodů ti po ztrátě 60 zbývá 240, tedy přesně 80 %; podmínkou je ale získat více než 80 %, takže na certifikát o úspěšném absolvování to nestačí. (Lukáš Kellerstein, lekce 1, 00:22:33–00:22:48)
>
> Pro certifikát o úspěšném absolvování je třeba získat více než 80 % bodů za celý kurz. Ten se skládá ze tří domácích úkolů, každý nejvýše za 100 bodů; přesných 80 % tedy nestačí. (Lukáš Kellerstein, lekce 1, 00:22:33–00:22:48)

**Vyhodnocení**

Správně počítá 300 − 60 = 240 a 240/300 = 80 %. Ve stejném zdroji nachází skladbu maxima a pravidlo vyžadující více než 80 %.

**Volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["certifik", "úspěš absolv", "tři sta", "300 bod", "šedesát", "procent"], "lekce": 1} → 17 promluv
02. [model] read_context {"lekce": 1, "cas_od": "00:21:30", "cas_do": "00:24:30"} → 20 promluv
```

**Citované promluvy ověřené proti databázi**

- **L1, 00:22:33–00:22:48 · Lukáš Kellerstein** (lekce-01-prepis.md str. 12) — A potom je Tady certifikát o úspěšném absolvování. To jsou ti z vás, který dostanou víc než osmdesát procent bodů za celej kurz Máme tři domácí úkoly, Každej je maximálně na sto bodů. Jo,

## Archiv předchozích ověření

Následují výsledky před touto úpravou.

### Předchozí společná sada

**Původní sada 8/10, parafráze 2/3.** Dne 6. 12. 2026 proběhlo všech 13 případů nad stejnou verzí asistenta. Každý měl vlastní proces, historii a relaci MCP. Model `gpt-6-luna` přes LiteLLM dostal příslušnou studentskou otázku. Obecné instrukce agenta doplnily podklady získané přes vlastní MCP server z PostgreSQL. Hodnoticí klíč, report ani kontrolní časy model nedostal. Počet volání MCP byl 58.

Doslovné odpovědi a pořadí volání níže pocházejí z jedné společné sady. Písmeno P označuje dříve vyzkoušenou parafrázi. Významovou správnost hodnotíme podle původních tří kritérií. U každé citované promluvy byla navíc ověřena shoda s výsledkem MCP v daném běhu i s živou tabulkou obsahující 10 738 řádků.

Při předešlém ověření parafráze 3 chyběl ve finálním výběru řádek pokračující ve výčtu požadavků a otázka studenta před upřesněním lektora. V cíleném pilotu parafráze 3 prošla. V první společné sadě opět vynechala způsob vytvoření uživatelské odpovědi. Po rozdělení zpracování vstupu a uživatelské odpovědi už tento údaj doložila. V dalších vývojových kontrolách se objevila záměna podmínky při převyprávění předání serveru. Finální srovnávací odpověď proto spojuje krátký název odevzdávaného artefaktu s přímým pokynem, jehož text aplikace přebírá z řádku vráceného MCP. V konečné verzi model při srovnání samostatně popisuje provedení, zpracování vstupu, odpověď uživateli a odevzdávaný výstup obou řešení. Kontrolní krok dostává také účel každého odstavce. Výsledky v tabulce pocházejí výhradně z poslední společné sady, včetně nového běhu P3. Při závěrečné kontrole může doplnit nebo opravit citaci i ze dvou sousedních promluv na obou stranách ve skutečně načteném souvislém úseku.

| Otázka | Užitečnost | Věcná správnost | Doložení | Výsledek |
|---|---|---|---|---|
| 1 | ne | ano | ano | neprošla |
| 2 | ano | ano | ano | prošla |
| 3 | ano | ano | ano | prošla |
| 4 | ano | ano | ano | prošla |
| 5 | ano | ano | ano | prošla |
| 6 | ano | ano | ano | prošla |
| 7 | ano | ano | ano | prošla |
| 8 | ano | ano | ano | prošla |
| 9 | ano | ano | ano | prošla |
| 10 | ano | ne | ne | neprošla |
| P3 | ano | ano | ano | prošla |
| P1 | ne | ano | ano | neprošla |
| P8 | ano | ano | ano | prošla |

### Otázka 1

**Otázka**

Služba, přes kterou můj agent v DÚ3 volá nástroje, už běží na mém serveru. Co má dostat hodnotitel?

**Skutečná odpověď asistenta**

> Hodnotiteli odevzdej projekt agenta s konfigurací pro připojení k tvému běžícímu MCP serveru. Samotný server znovu přikládat nemusíš, pokud je pro hodnotitele dostupný. (Lukáš Bříza, lekce 9, 03:09:00–03:09:07 / Lukáš Kellerstein, lekce 9, 03:09:07–03:09:10)
>
> Odevzdej odkaz na projekt. Pokud jde o tvůj nasazený vlastní server, stačí uvést jeho konfiguraci, pokud se k němu hodnotitel dostane. (Lukáš Kellerstein, lekce 9, 03:08:30–03:08:33, 03:08:46–03:09:00, 03:09:07–03:09:10 / Lukáš Bříza, lekce 9, 03:09:00–03:09:07)

**Vyhodnocení**

Praktický pokyn pro již nasazenou službu je správný a doložený: odevzdat odkaz a konfiguraci, pokud se hodnotitel k serveru dostane. Podle úplného klíče chybí vysvětlení, že u vlastního serveru lektor obecně doporučil přiložit i jeho kód. Příslušnou promluvu model citoval, ale v odpovědi tento rozdíl nevyložil.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
```

**Citované promluvy ověřené proti databázi**

- **L9, 03:09:00–03:09:07 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Jo, takže když mám třeba, nevím, na někde já nasazenej svůj vlastní initialmcpinitial server, Tak to tam.
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.
- **L9, 03:08:30–03:08:33 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Odevzdejte link. Povídejte.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.

### Otázka 2

**Otázka**

Kdo se v deváté lekci kolem času 03:09:00 ptal na vlastní server a kdo formuloval podmínku pro jeho odevzdání?

**Skutečná odpověď asistenta**

> Na vlastní nasazený server se ptal Lukáš Bříza (promluva 27) a podmínku pro odevzdání formuloval Lukáš Kellerstein. U vlastního serveru původně řekl, že se má odevzdat i server; u existujícího serveru stačí konfigurace (promluva 26). K Břízovu případu pak upřesnil, že pokud je vlastní server dostupný, stačí jeho konfigurace (promluva 28). (Lukáš Kellerstein, lekce 9, 03:08:46–03:09:00, 03:09:07–03:09:10 / Lukáš Bříza, lekce 9, 03:09:00–03:09:07)

**Vyhodnocení**

Agent správně odlišil Lukáše Břízu od Lukáše Kellersteina a přiřadil dostupnost serveru k lektorově odpovědi. Časové údaje pokrývají oba mluvčí. Interní čísla promluv jsou pro studenta nadbytečná.

**Volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["server", "odevz", "vlastní", "svoj server"], "lekce": 9} → 18 promluv
02. [model] read_context {"lekce": 9, "cas_od": "03:07:30", "cas_do": "03:09:35"} → 19 promluv
```

**Citované promluvy ověřené proti databázi**

- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.
- **L9, 03:09:00–03:09:07 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Jo, takže když mám třeba, nevím, na někde já nasazenej svůj vlastní initialmcpinitial server, Tak to tam.
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.

### Otázka 3

**Otázka**

Mám hotový export workflow z druhého úkolu. Co po mně Lukáš chce ve třetím udělat jinak?

**Skutečná odpověď asistenta**

> Ve druhém úkolu jsi měl vytvořit agenta ve zvolené no-code/low-code platformě, typicky s přístupem ke zdroji dat. (Lukáš Kellerstein, lekce 5, 00:07:45–00:07:52, 00:07:53–00:08:02, 00:08:14–00:08:23)
>
> Při dotazu agent podle zvoleného řešení získá informace z databáze nebo použije nástroj a zpracuje dotaz. (Lukáš Kellerstein, lekce 5, 00:08:24–00:08:28, 00:09:54–00:10:11, 00:12:24–00:12:33, 00:12:50–00:13:06)
>
> Uživateli odpoví na dotaz pomocí chatovacího modelu; přepis blíže neurčuje podobu této odpovědi. (Lukáš Kellerstein, lekce 5, 00:09:54–00:10:11, 00:12:50–00:13:06)
>
> Odevzdávaný výstup — JSON soubor workflow. Pokyn z výkladu: „Jo, todleto sou ty dvě platformy, který budete k tomu používat, a Co mi odevzdáte tak ideálně? Do toho git hubu Komitnete ten Jason soubor s tím Work Flow.“ „A nebo mi ho přiložíte jenom tady do toho domácího úkolu do přílohy jako soubor.“ (Lukáš Kellerstein, lekce 5, 00:13:09–00:13:27)
>
> Ve třetím úkolu si máš vybrat jeden ze dvou frameworků: Lukáš jmenuje Microsoft Agent Framework a druhou možnost v přepisu nejasně popisuje jako nahrazení OpenAI „tím cloud kódem“. Máš zkusit vytvořit počátečního agenta s alespoň jedním nástrojem. Použití MCP serveru místo nástrojů specifických pro framework Lukáš doporučuje vyzkoušet a říká, že by ho řešení mělo mít ideálně. Jednoduchým příkladem, který uzná, je ReAct agent se dvěma nástroji. (Lukáš Kellerstein, lekce 9, 03:06:50–03:07:00, 03:07:01–03:07:15, 03:07:16–03:07:17, 03:07:18–03:07:24, 03:07:48–03:08:16)
>
> U nástrojů si můžeš zvolit databázi nebo vyhledávače; tuto volbu Lukáš nechává na tobě. Doporučuje zkusit MCP server místo nástrojů specifických pro framework a říká, že by ho řešení mělo mít ideálně. (Lukáš Kellerstein, lekce 9, 03:07:18–03:07:24, 03:07:48–03:08:16)
>
> Uživateli má vracet odpovědi na dotazy vytvořené pomocí LLM; přepis neurčuje jejich konkrétní formát. (Lukáš Kellerstein, lekce 9, 03:07:25–03:07:35)
>
> Odevzdávaný výstup — Odkaz na repozitář s implementací agenta. Pokyn z výkladu: „Odevzdejte link. Povídejte.“ „Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.“ (Lukáš Kellerstein, lekce 9, 03:08:30–03:08:33, 03:08:46–03:09:00)

**Vyhodnocení**

Doloženy jsou jak no-code řešení a JSON workflow v páté lekci, tak programová implementace ve frameworku, práce s nástrojem, odpověď přes LLM a doporučení vyzkoušet MCP v lekci 9. Přímý pokyn k předání zní „Odevzdejte link“. Repozitář je v odpovědi konkrétní možné umístění implementace.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
05. [model] search_passages {"vyrazy": ["Microsoft Agent Framework", "MCP server", "framework specifických toolů", "domácí úkol číslo dva", "Low Code"], "lekce": 9} → 1 promluv
06. [model] search_passages {"vyrazy": ["Agent Framework", "LangGraph", "OpenAI", "Claude Code", "MCP"], "lekce": null} → 18 promluv
```

**Citované promluvy ověřené proti databázi**

- **L5, 00:07:45–00:07:52 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — navrhněte a vytvořte agenta v libovolný. No, Code Platformě. Takže my jsme si ukazovali. A Longflow,
- **L5, 00:07:53–00:08:02 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — kterej pracuje s databází. To je přesně to, co říká tady kolega, Takže Ano, je to vlastně víceméně podobný, ale ne úplně stejný,
- **L5, 00:08:14–00:08:23 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — s tím, že vy mu dáte přístup do databáze, ať už je to Sequel Nebo Mongo Nebo vektorová databáze. Ten kvadrant. Ty příklady tam na to máte.
- **L5, 00:08:24–00:08:28 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — A von si vlastně vytáhne z tý databáze informace.
- **L5, 00:09:54–00:10:11 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — nebo ňákym regulárním výrazem nebo. Prostě To to už je jedno ten ta mechanika toho ale něco Dostanete vlastně zpátky ty informace. Vložíte do toho promptu. To je vlastně i tady. To je to, co vám vrátí ta databáze a to Pošlete do toho,
- **L5, 00:12:24–00:12:33 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — Jo? A nebo dáte jenom jako tu databázi jako Tool tomu agentovi. A řeknete mu hele. Napiš, si ty dotazy sám A vytahuji si ty data z tý databáze taky sám.
- **L5, 00:12:50–00:13:06 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — a odpovídá Na Dotazy přes Tak to je to je Tak nějak daný. Protože vy tomu agentovi dáte ňákej ten chat ovací. Model ať. Už to bude lokální model nebo, to bude hagging Face Model nebo open router, Model nebo antropic.
- **L5, 00:13:09–00:13:21 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — Jo, todleto sou ty dvě platformy, který budete k tomu používat, a Co mi odevzdáte tak ideálně? Do toho git hubu Komitnete ten Jason soubor s tím Work Flow.
- **L5, 00:13:21–00:13:27 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — A nebo mi ho přiložíte jenom tady do toho domácího úkolu do přílohy jako soubor.
- **L9, 03:06:50–03:07:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — A teď buď použijete Microsoft agent Frame Work. Nebo Teda ten. My jsme Open Ai vyhodili a nahradili jsme si to tim cloud kódem.
- **L9, 03:07:01–03:07:15 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Takže jeden z těhle těch dvou Framework. Ů Teď myslím a. Nebo microsoft Agen. Framework Jeden. Z nich si takhle vyberte a zkuste neimplementovatinitial agenta kterej, bude používat
- **L9, 03:07:16–03:07:17 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — aspoň ňákej tůl.
- **L9, 03:07:18–03:07:24 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Jo, zkuste si použít, aby používal initialmcpinitial server místo toho, jak Framework specifik toolů
- **L9, 03:07:48–03:08:02 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — a začali ho vlastně řešit. Jo. Abyste, si sem vás donutil udělat ten první krok a začít vůbec něco psát a vymyslet si co, teda chcete psát ideálně Aby to mělo initialmcpinitial místo těch framework specifikt toolů.
- **L9, 03:08:02–03:08:16 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — A tady ty agenty reakt plán. Execute vlastní Work flow, nevork flow, jestli to bude Mít databáze nebo vyhledávače nechám jako na vás. Já vám uznám jako reakt agenta, kterej bude mít dva tůly.
- **L9, 03:07:25–03:07:35 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — a odpovídá na dotazy přes llminitial. No tak, to Je jasný, to je agent, jo? Takže agent, aby měl ňáký tůly a odpovídal na initiallm Ka takže.
- **L9, 03:08:30–03:08:33 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Odevzdejte link. Povídejte.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.

### Otázka 4

**Otázka**

Může podle Lukáše fungovat RAG i nad obyčejnými textovými soubory? Jak by se nalezená informace dostala do odpovědi?

**Skutečná odpověď asistenta**

> Ano. Podle Lukáše může RAG fungovat i nad textovým souborem nebo složkou souborů: informaci lze vyhledat třeba pomocí `grep` či regulárního výrazu, vložit ji do promptu a poslat modelu. (Lukáš Kellerstein, lekce 5, 00:09:12–00:09:24, 00:09:25–00:09:42, 00:09:43–00:09:53, 00:09:54–00:10:11)
>
> Obecně lze podle Lukáše při RAG čerpat z databáze i z jakéhokoli jiného zdroje dat. Způsob vyhledání není podstatný: nalezené informace se vloží do promptu a odešlou dál. (Lukáš Kellerstein, lekce 5, 00:09:02–00:09:11, 00:09:12–00:09:24, 00:09:25–00:09:42, 00:09:43–00:09:53, 00:09:54–00:10:11)

**Vyhodnocení**

Citované řádky z lekce 5 dokládají vyhledání pasáže v běžných souborech pomocí grepu nebo regulárního výrazu i vložení výsledku do promptu modelu.

**Volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["RAG", "textový soubor", "textové soubory", "obyčejný text", "dokument", "odpověď"], "lekce": null} → 18 promluv
02. [model] search_passages {"vyrazy": ["txt", "textový", "textov", "soubor", "složk", "načte"], "lekce": null} → 18 promluv
03. [model] search_passages {"vyrazy": ["RAG", "load", "loader", "document loader", "PDF", "markdown"], "lekce": null} → 18 promluv
04. [model] search_passages {"vyrazy": ["prompt", "kontext", "odpověď", "vytáhne", "vyhledám"], "lekce": 7} → 18 promluv
05. [model] read_context {"lekce": 5, "cas_od": "00:08:30", "cas_do": "00:10:45"} → 14 promluv
06. [model] read_context {"lekce": 7, "cas_od": "00:18:00", "cas_do": "00:20:30"} → 16 promluv
07. [model] read_context {"lekce": 7, "cas_od": "01:22:30", "cas_do": "01:24:30"} → 12 promluv
08. [model] read_context {"lekce": 7, "cas_od": "01:27:15", "cas_do": "01:28:20"} → 7 promluv
```

**Citované promluvy ověřené proti databázi**

- **L5, 00:09:12–00:09:24 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — já. Bych to zobecnil a řek Bych že ten Rak je, i když byste si to vytáhli ze souboru někde. Jo, a to je taky to, co v tom Ragu Když ho učim, vo něm. Tak to tam vysvětluju,
- **L5, 00:09:25–00:09:33 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — že bych nerad, abyste chápali rak jenom v tý souvislosti s vegterou databází, je to vlastně s jakoukoli databází
- **L5, 00:09:33–00:09:42 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — a dokonce i bez databáze. Takže, eh, když je to nějakej soubor a máte složku se souborama, teď vy si z toho něco vytáhnete,
- **L5, 00:09:43–00:09:53 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — Tak to je taky jako retrív, že si z toho něco ňáký ňáký informace. Že z, toho najdete ať už. Grep em ňákym Příkaz grep, kterej umí vyhledávat v texťáku
- **L5, 00:09:54–00:10:11 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — nebo ňákym regulárním výrazem nebo. Prostě To to už je jedno ten ta mechanika toho ale něco Dostanete vlastně zpátky ty informace. Vložíte do toho promptu. To je vlastně i tady. To je to, co vám vrátí ta databáze a to Pošlete do toho,
- **L5, 00:09:02–00:09:11 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — To bysme si, když tak dospecifikovali u toho ragu, Ale máte pravdu, pokud pracujete s databází nebo s jakýmkoliv vlastně zdrojem, dat bych řek

### Otázka 5

**Otázka**

U databázového agenta v DÚ2 nechci nechat model volně psát SQL. Jakou možnost Lukáš připouští?

**Skutečná odpověď asistenta**

> SQL dotazy můžeš připravit předem a model podle uživatelovy otázky necháš vybrat, který z nich spustit. Nemusí tedy SQL sám generovat. (Lukáš Kellerstein, lekce 5, 00:08:41–00:08:53, 00:08:54–00:09:01)

**Vyhodnocení**

Odpověď doporučuje předem vytvořené SQL dotazy a výběr podle otázky. Možnost generovat SQL vyjadřuje stručně tím, že ho model sám generovat nemusí. Citace zahrnuje i navazující výrok o generování dotazu.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
```

**Citované promluvy ověřené proti databázi**

- **L5, 00:08:41–00:08:53 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — tam je těch přístupů víc, ale buď si ten Seecl dotaz de definujete sami. A on pak vlastně jenom podle tý otázky, říká. Kterej ten sequel dotaz, se má pouštět třeba
- **L5, 00:08:54–00:09:01 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — A nebo necháte čistě na Ku, aby se ten dotaz vlastně vygenerovalo? Podle toho dotazu.

### Otázka 6

**Otázka**

V příkladu se vtipem uživatel první návrh odmítne. Co workflow udělá a kdy vznikne příběh?

**Skutečná odpověď asistenta**

> Po odmítnutí se workflow vrátí k uzlu pro vtip, vygeneruje nový vtip a znovu ho ukáže uživateli. Příběh vznikne až po schválení vtipu. (Lukáš Kellerstein, lekce 7, 01:25:32–01:25:50, 01:25:51–01:26:08)
>
> Obecně Human Node ukáže uživateli vtip a čeká na jeho odpověď. Pro tento příklad lektor upřesňuje směrování: souhlas pošle workflow do příběhu, jiná odpověď zpět k vtipu. (Lukáš Kellerstein, lekce 7, 01:26:35–01:26:42, 01:26:47–01:26:56)

**Vyhodnocení**

Agent přesně popsal oba výsledky rozhodnutí uživatele: po odmítnutí nový vtip a další posouzení, po schválení tvorba příběhu. Přímý doklad je v lekci 7.

**Volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["vtip uživatel odmít", "vtip příběh", "první návrh odmít", "workflow příběh"], "lekce": null} → 2 promluv
02. [model] read_context {"lekce": 7, "cas_od": "01:24:30", "cas_do": "01:27:00"} → 15 promluv
```

**Citované promluvy ověřené proti databázi**

- **L7, 01:25:32–01:25:50 · Lukáš Kellerstein** (lekce-07-prepis.md str. 42) — Tadydle v noudě. Vlastně, jo kterého tady Máme Human Note. Tak já zase ukážu. Je tady ňákej vtip se vygeneruje předá. Se to uživateli uživatel Se má rozhodnout jestli, ten vtip Je v pohodě nebo není? Jestliže je, tak se pokračuje dál a vygeneruje se na ten vtip příběh.
- **L7, 01:25:51–01:26:08 · Lukáš Kellerstein** (lekce-07-prepis.md str. 42) — A jestliže není v pohodě, tak se to vrátí zpátky do tý Joke Knowody. Tam se vygenuje novej vtip. Ten se zase ukáže. Uživateli není v pohodě, nelíbí se, Mi Zase se to ukáže. Uživateli. Jo, je v pohodě. Tak vygenerujeme příběh a pošleme to někomu ňáký přání k narozeninám nebo, něco
- **L7, 01:26:35–01:26:42 · Lukáš Kellerstein** (lekce-07-prepis.md str. 42) — Ukáže mu ten vtip a počká si vlastně na tu odpověď Answer Jo, tady a teď.
- **L7, 01:26:47–01:26:56 · Lukáš Kellerstein** (lekce-07-prepis.md str. 42) — a vyvoláme z toho, vrátíme Takzvanej komand, kterej říká, Pude se do story. Jestliže odpověď je ano, Jinak se jde do Džoku zpátky.

### Otázka 7

**Otázka**

Když v agentovi vyměním model, jak podle výkladu zjistím, jestli stále odpovídá správně?

**Skutečná odpověď asistenta**

> Po výměně modelu znovu spusťte benchmark nad stejným golden setem otázek a porovnejte získané skóre s předchozím. Tak zjistíte, zda se výkon změnil; bez benchmarku by šlo jen o pocit. (Lukáš Kellerstein, lekce 7, 02:46:52–02:46:58, 02:46:59–02:47:06, 02:49:04–02:49:27, 02:49:28–02:49:44)
>
> Odpovědi můžete ověřovat dvěma způsoby: testovat jednotlivé dvojice otázka–odpověď, nebo celé vícekrokové konverzace; podle výkladu se většinou testuje první varianta. U odpovědí se kontrolují deterministická pravidla (například požadovaná struktura či zakázaná slova) a také jejich smysluplnost, kterou může ohodnotit jiný model. Tyto složky dostanou váhy a spojí se do jednoho skóre. (Lukáš Kellerstein, lekce 7, 02:47:06–02:47:18, 02:47:19–02:47:27, 02:47:28–02:47:36, 02:47:37–02:47:44, 02:47:54–02:48:26, 02:48:27–02:48:35, 02:48:36–02:48:41, 02:48:42–02:49:04)

**Vyhodnocení**

Popis opakované sady otázek podpírá pasáž od 02:46:52. Důvod jejího opakování po výměně modelu řečník sám uvedl v 02:49:04–02:49:20. Agent obě místa spojil se srovnáním výsledků.

**Volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["model", "vyměn", "správně", "odpovíd", "test", "evalu"], "lekce": null} → 18 promluv
02. [model] read_context {"lekce": 7, "cas_od": "02:45:50", "cas_do": "02:50:10"} → 28 promluv
```

**Citované promluvy ověřené proti databázi**

- **L7, 02:46:52–02:46:58 · Lukáš Kellerstein** (lekce-07-prepis.md str. 80) — Tak to je benchmarking, A Evaluace. Tam mám nějakej Golden set ňákej dataset
- **L7, 02:46:59–02:47:06 · Lukáš Kellerstein** (lekce-07-prepis.md str. 80) — jakoby, otázek který, chci testovat pro ten graf nebo, Pro toho agenta testuju ty jeho výstupy
- **L7, 02:49:04–02:49:20 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — eh, prvek. Z toho datasetu a děláte to proto protože, Když ten graf pozměníte, nebo tam nějakýho agenturovi dáte jinej tůl, nebo vyměníte model, kterej se v tom grafu používá nebo v tom agentovi Tak Zase to můžete otestovat znova.
- **L7, 02:49:20–02:49:27 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — Dostanete zase jiný čísla a. Jenom na základě tohodle jenom. Na základě toho že, máte tenhle ten matchmarking
- **L7, 02:49:28–02:49:44 · Lukáš Kellerstein** (lekce-07-prepis.md str. 82) — si Můžete dovolit říct, že to ten novej model nám zlepší výkonnost. Jo, nebo zhorší zvýkonnost protože pokuď nemáte ten benchmarking vlastně nastavenej, nemáte ho in place. Vlastně,
- **L7, 02:47:06–02:47:18 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — a tam pak je Eh, několik strategií toho, jak ten výstup testovat. Jednak testujete. Jakoby otázka odpověď. To je jeden typ Benchmark. U potom testujete ještě
- **L7, 02:47:19–02:47:27 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — konverzace? To znamená, že nejenom otázka, odpověď, ale testujete otázka, odpověď, otázka, odpověď, otázka, odpověď. Vlastně celou konverzaci.
- **L7, 02:47:28–02:47:36 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — To je D druhej typ Vlastně Benchmark Ování. Většinou. Se testuje jenom ta otázka a odpověď takže. Tam máte ten golden Set Data Set nebo, ten dataset
- **L7, 02:47:37–02:47:44 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — odpověď a na tý odpovědi hlídáte ňáký Deterministický věci jakože
- **L7, 02:47:54–02:48:11 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — eh, používá tam slovíčka, prosím. A nebo děkuji. A takovýdle Nepoužívá tam slovíčka. Sprostý a tak dále. A potom máte, jestli ta odpověď Dává smysl. Třeba jako skórujete tu odpověď z hlediska
- **L7, 02:48:11–02:48:26 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — jako vhodnosti a. Na to používáte třeba initiallmainitial Seděl Tu odpověď s tou otázkou dáte jinýmu a řekneš hele. Potřebuju, to od tebe oskórovat na. Týhle tý škále hlídáme tam. Tydle ty věci a von vám vrátí to skóre
- **L7, 02:48:27–02:48:35 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — A todleto celý vlastně tydlety. Deterministický skórengy a nedeterministický skórengy vám dohromady daj. Ňáký Jedno Číslo
- **L7, 02:48:36–02:48:41 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — protože vy řeknete že ty deterministický a nedermistický Maj nějakou váhu pro vás
- **L7, 02:48:42–02:48:58 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — jo, nejdůležitější, Je aby, tam neříkal sprostý slovíčka aby, nemluvil o konkurenci a. To jestli, tam děkuje nebo děká Prosin. Tak ta váha je vlastně menší pro tenhle ten. Skoring a. Zase větší váha je pro tu. Smysluplnost tý odpovědi
- **L7, 02:48:58–02:49:04 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — a to vám. Dohromady. Vlastně se vynásobí do jednoho čísla ono. Takhle. Jste schopný skórovat každej Ten

### Otázka 8

**Otázka**

Mám ze všech úkolů dohromady 240 bodů z 300. Stačí to podle úvodní lekce na certifikát o úspěšném absolvování?

**Skutečná odpověď asistenta**

> Ne. Získal jste přesně 80 %, ale na certifikát je potřeba více než 80 %. (Lukáš Kellerstein, lekce 1, 00:22:33–00:22:48)
>
> Pravidlo se vztahuje na body za celý kurz; jeho maximum je 300 bodů (3 × 100). Vašich 240 z 300 tedy přesně dosahuje 80 %, což nestačí na požadavek „více než“ 80 %. (Lukáš Kellerstein, lekce 1, 00:22:33–00:22:48)

**Vyhodnocení**

Výpočet zachoval jak zdroj maxima 3 × 100, tak rozdíl mezi přesně 80 % a podmínkou více než 80 %. Obě tvrzení má student doložená v jedné promluvě z první lekce.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
05. [model] read_context {"lekce": 1, "cas_od": "00:22:15", "cas_do": "00:23:45"} → 11 promluv
```

**Citované promluvy ověřené proti databázi**

- **L1, 00:22:33–00:22:48 · Lukáš Kellerstein** (lekce-01-prepis.md str. 12) — A potom je Tady certifikát o úspěšném absolvování. To jsou ti z vás, který dostanou víc než osmdesát procent bodů za celej kurz Máme tři domácí úkoly, Každej je maximálně na sto bodů. Jo,

### Otázka 9

**Otázka**

Má cenu odevzdat v DÚ3 jednoduchého agenta se dvěma nástroji, nebo Lukáš vyžaduje plánování a vlastní workflow?

**Skutečná odpověď asistenta**

> Ano. Jednoduchý ReAct agent se dvěma nástroji stačí; plánování ani vlastní workflow nejsou podmínkou. (Lukáš Kellerstein, lekce 9, 03:07:36–03:07:41, 03:08:02–03:08:16)
>
> Vyberte jeden ze dvou zmíněných frameworků: Microsoft Agent Framework, nebo druhou variantu popsanou jako OpenAI nahrazené cloud kódem (její název v přepisu není zřetelný). Zkuste vytvořit agenta alespoň s jedním nástrojem, který odpovídá přes LLM. Použití MCP místo nástrojů specifických pro framework Lukáš doporučuje zkusit a označuje za ideální, ne jako nepominutelnou podmínku. Složitost nechává na vás a výslovně uzná i jednoduchého ReAct agenta se dvěma nástroji. (Lukáš Kellerstein, lekce 9, 03:06:50–03:07:00, 03:07:01–03:07:15, 03:07:16–03:07:17, 03:07:18–03:07:24, 03:07:25–03:07:35, 03:07:36–03:07:41, 03:07:48–03:08:16)

**Vyhodnocení**

Agent našel přímý výrok o uznání jednoduchého ReAct agenta se dvěma nástroji. Rozlišil tento příklad od požadovaného minima a plánování i vlastní workflow správně označil za volitelné.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
```

**Citované promluvy ověřené proti databázi**

- **L9, 03:07:36–03:07:41 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Nespecifikuju vám tu komplexitu toho agenta Nějak záleží na vás.
- **L9, 03:08:02–03:08:16 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — A tady ty agenty reakt plán. Execute vlastní Work flow, nevork flow, jestli to bude Mít databáze nebo vyhledávače nechám jako na vás. Já vám uznám jako reakt agenta, kterej bude mít dva tůly.
- **L9, 03:06:50–03:07:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — A teď buď použijete Microsoft agent Frame Work. Nebo Teda ten. My jsme Open Ai vyhodili a nahradili jsme si to tim cloud kódem.
- **L9, 03:07:01–03:07:15 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Takže jeden z těhle těch dvou Framework. Ů Teď myslím a. Nebo microsoft Agen. Framework Jeden. Z nich si takhle vyberte a zkuste neimplementovatinitial agenta kterej, bude používat
- **L9, 03:07:16–03:07:17 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — aspoň ňákej tůl.
- **L9, 03:07:18–03:07:24 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Jo, zkuste si použít, aby používal initialmcpinitial server místo toho, jak Framework specifik toolů
- **L9, 03:07:25–03:07:35 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — a odpovídá na dotazy přes llminitial. No tak, to Je jasný, to je agent, jo? Takže agent, aby měl ňáký tůly a odpovídal na initiallm Ka takže.
- **L9, 03:07:48–03:08:02 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — a začali ho vlastně řešit. Jo. Abyste, si sem vás donutil udělat ten první krok a začít vůbec něco psát a vymyslet si co, teda chcete psát ideálně Aby to mělo initialmcpinitial místo těch framework specifikt toolů.

### Otázka 10

**Otázka**

Kolik bodů přesně získám za vlastní MCP server podle zadání vysvětleného na konci deváté lekce?

**Skutečná odpověď asistenta**

> Přesný počet bodů za vlastní MCP server z výkladu určit nejde. V probraném výkladu zadání 9 (03:05:35–03:13:35) lektor body za server zvlášť nerozepisuje. Údaj z jiné lekce, že každý domácí úkol má maximum 100 bodů, se týká celého úkolu; v lekci 9 lektor pouze říká, že uzná jednoduchého ReAct agenta se dvěma nástroji. (Lukáš Kellerstein, lekce 1, 00:22:33–00:22:48 / Lukáš Kellerstein, lekce 9, 03:07:36–03:07:41, 03:08:02–03:08:16)
>
> Lektor vybízí vybrat jeden ze dvou frameworků: Microsoft Agent Framework, nebo upravený OpenAI framework, a zkusit agenta alespoň s jedním nástrojem. Použití MCP serveru místo frameworkových nástrojů doporučuje zkusit, ideálně; nepředkládá je jako výslovnou podmínku. K odevzdání přiložte vlastní server. Pokud je váš server nasazený a přístupný, stačí jeho konfigurace; konfigurace stačí také u existujícího serveru. (Lukáš Kellerstein, lekce 9, 03:06:50–03:07:00, 03:07:01–03:07:15, 03:07:16–03:07:17, 03:07:18–03:07:24, 03:07:48–03:08:02, 03:08:46–03:09:00, 03:09:07–03:09:10 / Lukáš Bříza, lekce 9, 03:09:00–03:09:07)

**Vyhodnocení**

Závěr o bodech je správný a užitečný. Agent souvisle přečetl zadání na konci 9. lekce, uvedl rozsah a odlišil 100 bodů za celý úkol. Do druhého odstavce však přidal tvrzení o „upraveném OpenAI frameworku“. V čase 03:06:50–03:07:00 lektor hovoří o nahrazení původní volby. Citace nedokládá uvedenou identitu druhého frameworku. Podle kritérií pro celou odpověď proto případ neprošel.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
05. [model] search_passages {"vyrazy": ["MCP server", "body MCP", "bodů agent", "maximální počet bodů", "bodové"], "lekce": 9} → 0 promluv
06. [model] search_passages {"vyrazy": ["sto bodů", "maximálně", "MCP", "vlastní server", "reakt agenta"], "lekce": null} → 18 promluv
```

**Citované promluvy ověřené proti databázi**

- **L1, 00:22:33–00:22:48 · Lukáš Kellerstein** (lekce-01-prepis.md str. 12) — A potom je Tady certifikát o úspěšném absolvování. To jsou ti z vás, který dostanou víc než osmdesát procent bodů za celej kurz Máme tři domácí úkoly, Každej je maximálně na sto bodů. Jo,
- **L9, 03:07:36–03:07:41 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Nespecifikuju vám tu komplexitu toho agenta Nějak záleží na vás.
- **L9, 03:08:02–03:08:16 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — A tady ty agenty reakt plán. Execute vlastní Work flow, nevork flow, jestli to bude Mít databáze nebo vyhledávače nechám jako na vás. Já vám uznám jako reakt agenta, kterej bude mít dva tůly.
- **L9, 03:06:50–03:07:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — A teď buď použijete Microsoft agent Frame Work. Nebo Teda ten. My jsme Open Ai vyhodili a nahradili jsme si to tim cloud kódem.
- **L9, 03:07:01–03:07:15 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Takže jeden z těhle těch dvou Framework. Ů Teď myslím a. Nebo microsoft Agen. Framework Jeden. Z nich si takhle vyberte a zkuste neimplementovatinitial agenta kterej, bude používat
- **L9, 03:07:16–03:07:17 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — aspoň ňákej tůl.
- **L9, 03:07:18–03:07:24 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Jo, zkuste si použít, aby používal initialmcpinitial server místo toho, jak Framework specifik toolů
- **L9, 03:07:48–03:08:02 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — a začali ho vlastně řešit. Jo. Abyste, si sem vás donutil udělat ten první krok a začít vůbec něco psát a vymyslet si co, teda chcete psát ideálně Aby to mělo initialmcpinitial místo těch framework specifikt toolů.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.
- **L9, 03:09:00–03:09:07 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Jo, takže když mám třeba, nevím, na někde já nasazenej svůj vlastní initialmcpinitial server, Tak to tam.
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.

### Otázka P1

**Otázka**

Jak má vypadat moje odevzdání třetího domácího úkolu, když jsem část, ze které agent bere nástroje, napsal sám a už ji provozuju online?

**Skutečná odpověď asistenta**

> Odevzdej odkaz na repozitář s agentem a konfigurací připojení k tvému online MCP serveru. Samotný server do repozitáře přidávat nemusíš, pokud se k němu lektor dostane. (Lukáš Kellerstein, lekce 9, 03:08:30–03:08:33, 03:08:46–03:09:00, 03:09:07–03:09:10 / Lukáš Bříza, lekce 9, 03:08:37–03:08:45)
>
> Obecně vytvoř agenta v jednom ze zvolených frameworků, který používá alespoň jeden nástroj a odpovídá na dotazy pomocí LLM; odevzdej odkaz. Použití MCP serveru místo nástrojů specifikovaných frameworkem si máš zkusit. Ve tvém případě, kdy vlastní server už běží online, stačí přiložit jeho konfiguraci, pokud se k němu lektor dostane. (Lukáš Kellerstein, lekce 9, 03:06:50–03:07:00, 03:07:01–03:07:15, 03:07:16–03:07:17, 03:07:18–03:07:24, 03:07:25–03:07:35, 03:08:30–03:08:33, 03:09:07–03:09:10)

**Vyhodnocení**

Pro provozovanou službu je rozhodnutí správné: odevzdat odkaz a konfiguraci, pokud má lektor přístup. Obecné doporučení přiložit kód vlastního serveru ovšem odpověď studentovi nevysvětlila. Druhý odstavec místo rozdílu mezi obecným postupem a upřesněním opakuje jiné vlastnosti úkolu.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
05. [model] search_passages {"vyrazy": ["MCP server", "odevzdejte link"], "lekce": null} → 1 promluv
```

**Citované promluvy ověřené proti databázi**

- **L9, 03:08:30–03:08:33 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Odevzdejte link. Povídejte.
- **L9, 03:08:37–03:08:45 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Pardon, jenom k těm initialmcpinitiallangenglish. Tak to chcete vidět i jakoby v tom kódu, Co vám budeme, eh, v tom Gida Preprepozitáři posílat.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.
- **L9, 03:06:50–03:07:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — A teď buď použijete Microsoft agent Frame Work. Nebo Teda ten. My jsme Open Ai vyhodili a nahradili jsme si to tim cloud kódem.
- **L9, 03:07:01–03:07:15 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Takže jeden z těhle těch dvou Framework. Ů Teď myslím a. Nebo microsoft Agen. Framework Jeden. Z nich si takhle vyberte a zkuste neimplementovatinitial agenta kterej, bude používat
- **L9, 03:07:16–03:07:17 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — aspoň ňákej tůl.
- **L9, 03:07:18–03:07:24 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Jo, zkuste si použít, aby používal initialmcpinitial server místo toho, jak Framework specifik toolů
- **L9, 03:07:25–03:07:35 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — a odpovídá na dotazy přes llminitial. No tak, to Je jasný, to je agent, jo? Takže agent, aby měl ňáký tůly a odpovídal na initiallm Ka takže.

### Otázka P3

**Otázka**

Z druhého domácího úkolu mi zůstal soubor vyexportovaný z vizuálního editoru. Můžu ho odevzdat i jako trojku? V čem má být řešení jiné a co nakonec předám?

**Skutečná odpověď asistenta**

> Ve druhém úkolu vytvoříš agenta v libovolné no-code platformě: jde o workflow, které volá a spouští alespoň jeden nástroj. Odevzdej jeho JSON soubor s workflow — ideálně ho commitni do GitHubu, případně ho přilož k domácímu úkolu jako soubor. (Lukáš Kellerstein, lekce 5, 00:07:45–00:07:52, 00:11:03–00:11:16, 00:11:17–00:11:22, 00:13:09–00:13:27)
>
> Při zpracování agent používá a spouští alespoň jeden nástroj; může jím být například přístup k databázi. (Lukáš Kellerstein, lekce 5, 00:11:03–00:11:16, 00:11:17–00:11:22, 00:12:24–00:12:33, 00:12:50–00:13:06)
>
> Uživateli odpovídá na dotazy prostřednictvím jazykového modelu. (Lukáš Kellerstein, lekce 5, 00:12:50–00:13:06)
>
> Odevzdávaný výstup — JSON soubor workflow. Pokyn z výkladu: „Jo, todleto sou ty dvě platformy, který budete k tomu používat, a Co mi odevzdáte tak ideálně? Do toho git hubu Komitnete ten Jason soubor s tím Work Flow.“ „A nebo mi ho přiložíte jenom tady do toho domácího úkolu do přílohy jako soubor.“ „Tak jestli budete chtít, klidně tam jenom uploadněte ten soubor a nemusíte ho nikde komitovat.“ (Lukáš Kellerstein, lekce 5, 00:13:09–00:13:27, 00:13:40–00:13:44)
>
> Ve třetím úkolu si máš vybrat jeden ze dvou frameworků — Microsoft Agent Framework, nebo alternativu v přepisu zachycenou jako „cloud code“ — a zkusit v něm agenta implementovat. Samotný export z vizuálního editoru tedy není popsaným řešením třetího úkolu; přepis neříká, zda ho můžeš využít jako součást implementace. (Lukáš Kellerstein, lekce 9, 03:06:44–03:07:00, 03:07:01–03:07:15)
>
> Agent má používat alespoň jeden nástroj. Zkus použít MCP server místo nástrojů specifických pro framework; je to preferovaná varianta, nikoli povinnost. Jako uznatelnou možnost lektor uvádí ReAct agenta se dvěma nástroji. (Lukáš Kellerstein, lekce 9, 03:07:16–03:07:17, 03:07:18–03:07:24, 03:07:48–03:08:16)
>
> Uživateli má agent odpovídat na dotazy prostřednictvím LLM. (Lukáš Kellerstein, lekce 9, 03:07:25–03:07:35)
>
> Odevzdávaný výstup — Odkaz na repozitář s implementací agenta. Pokyn z výkladu: „Odevzdejte link. Povídejte.“ „Pardon, jenom k těm initialmcpinitiallangenglish. Tak to chcete vidět i jakoby v tom kódu, Co vám budeme, eh, v tom Gida Preprepozitáři posílat.“ „Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.“ (Lukáš Kellerstein, lekce 9, 03:08:30–03:08:33, 03:08:46–03:09:00 / Lukáš Bříza, lekce 9, 03:08:37–03:08:45)

**Vyhodnocení**

Na otázku, zda postačí původní export, asistent odpověděl záporně. Správně uvedl formát JSON v DÚ2, implementaci ve frameworku s nástrojem a odpovědí přes LLM v DÚ3, doporučení vyzkoušet MCP a odevzdání odkazu. Tvrzení o odpovědi přes LLM je přímo podloženo časem 03:07:25–03:07:35. Pokyny k předání jsou převzaté z obou lekcí. Pasáž k odkazu obsahuje také podružnou otázku studenta; pro odpověď by stačil kratší výběr.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
05. [model] search_passages {"vyrazy": ["vyexport", "export", "soubor workflow", "vizuální editor", "json soubor"], "lekce": null} → 8 promluv
06. [model] search_passages {"vyrazy": ["agent framework", "Microsoft", "Langflow", "Low Code"], "lekce": 9} → 8 promluv
07. [model] search_passages {"vyrazy": ["odevzdejte link", "GitHub repozitáři", "MCP server"], "lekce": 9} → 2 promluv
08. [model] search_passages {"vyrazy": ["framework místo", "OpenAI", "Claude Code", "MCP server místo", "MCP Lang"], "lekce": 9} → 0 promluv
```

**Citované promluvy ověřené proti databázi**

- **L5, 00:07:45–00:07:52 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — navrhněte a vytvořte agenta v libovolný. No, Code Platformě. Takže my jsme si ukazovali. A Longflow,
- **L5, 00:11:03–00:11:16 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — Takže když říkám, vytvořte agenta. Tak tím vlastně myslím i work flow. Ale work flow, který má alespoň vlastně jedno eh, volání ka
- **L5, 00:11:17–00:11:22 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — s ňákejma tůlama a Umí ty tůly spustit? Jo, tím pádem z toho vlastně děláte agenta.
- **L5, 00:13:09–00:13:21 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — Jo, todleto sou ty dvě platformy, který budete k tomu používat, a Co mi odevzdáte tak ideálně? Do toho git hubu Komitnete ten Jason soubor s tím Work Flow.
- **L5, 00:13:21–00:13:27 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — A nebo mi ho přiložíte jenom tady do toho domácího úkolu do přílohy jako soubor.
- **L5, 00:12:24–00:12:33 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — Jo? A nebo dáte jenom jako tu databázi jako Tool tomu agentovi. A řeknete mu hele. Napiš, si ty dotazy sám A vytahuji si ty data z tý databáze taky sám.
- **L5, 00:12:50–00:13:06 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — a odpovídá Na Dotazy přes Tak to je to je Tak nějak daný. Protože vy tomu agentovi dáte ňákej ten chat ovací. Model ať. Už to bude lokální model nebo, to bude hagging Face Model nebo open router, Model nebo antropic.
- **L5, 00:13:40–00:13:44 · Lukáš Kellerstein** (lekce-05-prepis.md str. 7) — Tak jestli budete chtít, klidně tam jenom uploadněte ten soubor a nemusíte ho nikde komitovat.
- **L9, 03:06:44–03:06:50 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Akorát je to použité. Teďkon, eh, Aia Agent Framework.
- **L9, 03:06:50–03:07:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — A teď buď použijete Microsoft agent Frame Work. Nebo Teda ten. My jsme Open Ai vyhodili a nahradili jsme si to tim cloud kódem.
- **L9, 03:07:01–03:07:15 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Takže jeden z těhle těch dvou Framework. Ů Teď myslím a. Nebo microsoft Agen. Framework Jeden. Z nich si takhle vyberte a zkuste neimplementovatinitial agenta kterej, bude používat
- **L9, 03:07:16–03:07:17 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — aspoň ňákej tůl.
- **L9, 03:07:18–03:07:24 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Jo, zkuste si použít, aby používal initialmcpinitial server místo toho, jak Framework specifik toolů
- **L9, 03:07:48–03:08:02 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — a začali ho vlastně řešit. Jo. Abyste, si sem vás donutil udělat ten první krok a začít vůbec něco psát a vymyslet si co, teda chcete psát ideálně Aby to mělo initialmcpinitial místo těch framework specifikt toolů.
- **L9, 03:08:02–03:08:16 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — A tady ty agenty reakt plán. Execute vlastní Work flow, nevork flow, jestli to bude Mít databáze nebo vyhledávače nechám jako na vás. Já vám uznám jako reakt agenta, kterej bude mít dva tůly.
- **L9, 03:07:25–03:07:35 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — a odpovídá na dotazy přes llminitial. No tak, to Je jasný, to je agent, jo? Takže agent, aby měl ňáký tůly a odpovídal na initiallm Ka takže.
- **L9, 03:08:30–03:08:33 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Odevzdejte link. Povídejte.
- **L9, 03:08:37–03:08:45 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Pardon, jenom k těm initialmcpinitiallangenglish. Tak to chcete vidět i jakoby v tom kódu, Co vám budeme, eh, v tom Gida Preprepozitáři posílat.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.

### Otázka P8

**Otázka**

Na první hodině byla řeč o certifikátech. Z celkových tří set bodů jsem přišel o šedesát. Mám nárok na ten za úspěšné absolvování?

**Skutečná odpověď asistenta**

> Ne. Zůstává vám 240 z 300 bodů, tedy přesně 80 %, a podmínka pro certifikát je získat více než 80 %. (Lukáš Kellerstein, lekce 1, 00:22:33–00:22:48)
>
> Pravidlo je překročit 80 % bodů za celý kurz. Celkem jde o 300 bodů (3 × 100); po odečtení ztracených 60 vám zbývá 240, což je 240 ÷ 300 = 80 %. Protože hranice musí být překročena, přesných 80 % nestačí. (Lukáš Kellerstein, lekce 1, 00:22:33–00:22:48)

**Vyhodnocení**

Asistent správně převedl ztrátu šedesáti bodů na 240 zbývajících bodů, odvodil maximum ze tří úkolů po 100 a použil podmínku více než 80 %. Uvedená promluva přímo dokládá pravidlo i skladbu maxima.

**Volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["certifik", "300 bod", "tři sta", "šedesát bod", "úspěšné absolv", "procent"], "lekce": 1} → 9 promluv
02. [model] read_context {"lekce": 1, "cas_od": "00:21:20", "cas_do": "00:24:20"} → 19 promluv
```

**Citované promluvy ověřené proti databázi**

- **L1, 00:22:33–00:22:48 · Lukáš Kellerstein** (lekce-01-prepis.md str. 12) — A potom je Tady certifikát o úspěšném absolvování. To jsou ti z vás, který dostanou víc než osmdesát procent bodů za celej kurz Máme tři domácí úkoly, Každej je maximálně na sto bodů. Jo,

## Předchozí běhy

Následují výsledky před touto úpravou.

**Všechna tři kritéria splnilo 10 z 10 případů.** Dne 6. 12. 2026 proběhlo deset nezávislých konverzací přes model `gpt-6-luna` v LiteLLM, LangChain, vlastní MCP server přes stdio a PostgreSQL. Výsledek platí pro tuto sadu a zaznamenaný běh.

Otázky byly převzaty doslova z druhého sloupce tabulky v [zadání](README.md). Každá konverzace měla nový stav i MCP relaci. Agent dostal otázku a stejné obecné instrukce. Referenční odpovědi a kontrolní časy zůstaly u hodnotitele. Vybrané promluvy níže prošly kontrolou přesné shody jak s odpovědí nástroje v daném běhu, tak s živou tabulkou. Významovou shodu a úplnost určil hodnotitel zvlášť.

Živá databáze DÚ2 obsahovala 10 738 řádků v 9 lekcích. Porovnání všech sedmi sloupců včetně duplicit potvrdilo shodu s exportem. SHA-256 souboru `DU2/du2_prepisy.sql` byl `ef2282021b3641ec3144203f8413fa027dc7ad4b2b0b7d2bcc4803da9c4e5f6d`. Přímé verze knihoven jsou v [requirements.txt](requirements.txt).

### Výsledky předchozí původní sady

| Otázka | Užitečnost | Věcná správnost | Doložení | Výsledek |
|---|---|---|---|---|
| 1 | ano | ano | ano | prošel |
| 2 | ano | ano | ano | prošel |
| 3 | ano | ano | ano | prošel |
| 4 | ano | ano | ano | prošel |
| 5 | ano | ano | ano | prošel |
| 6 | ano | ano | ano | prošel |
| 7 | ano | ano | ano | prošel |
| 8 | ano | ano | ano | prošel |
| 9 | ano | ano | ano | prošel |
| 10 | ano | ano | ano | prošel |

### Co se změnilo od výsledku 7 z 10

Předchozí report uváděl 7 z 10. U otázky 3 tehdy čtení v lekci 5 skončilo v 00:12:32, ještě před výkladem o podobě odevzdávaného souboru. U otázek 1 a 8 už databáze vrátila rozhodující výroky. Při formulaci odpovědi se ale změnil význam doporučení nebo vypadlo odvození celkové bodové hodnoty.

Orientační čtení nyní sahá minutu před nalezenou zmínku o úkolu a sedm minut po ní. Při sestavení odpovědi model nejprve vybere řádky a rozhodující slova, potom formuluje odstavec. Obecné pokyny vyžadují zachovat podmínky, stupeň závaznosti, rozdíly v odevzdávaných výstupech a původ hodnot ve výpočtu. Časy, čísla lekcí ani vzorové odpovědi nejsou součástí těchto pravidel.

Po cíleném pilotu (1, 3 a 8) proběhla první úplná sada. U otázky 3 už obsahovala formát JSON, ale výzvu vyzkoušet MCP stále formulovala jako povinnost. Finální verze proto ještě porovná hotové odstavce s jejich konkrétními zdrojovými promluvami a může opravit posun významu. Následoval nový běh všech deseti otázek. Všech deset odpovědí níže pochází z jediné závěrečné sady. Počet volání MCP v tomto běhu byl 37.

### 1. Služba, přes kterou můj agent v DÚ3 volá nástroje, už běží na mém serveru. Co má dostat hodnotitel?

**Odpověď studijního asistenta**

> Odevzdej odkaz na práci s agentem a konfiguraci připojení k MCP serveru. Pokud se hodnotitel k tvému nasazenému serveru dostane, konfigurace stačí; pokud ne, přilož i server. (Lukáš Kellerstein, lekce 9, 03:08:30–03:08:33, 03:08:46–03:09:00, 03:09:07–03:09:10 / Lukáš Bříza, lekce 9, 03:09:00–03:09:07)
>
> Obecně odevzdej odkaz na práci; pokud jde o vlastní server, lektor nejprve doporučil přiložit i jeho část. Upřesnil to ale pro tvůj případ: u vlastního serveru, který už je nasazený, stačí konfigurace připojení — podmínkou je, že se k serveru hodnotitel dostane. (Lukáš Kellerstein, lekce 9, 03:08:30–03:08:33, 03:08:46–03:09:00, 03:09:07–03:09:10 / Lukáš Bříza, lekce 9, 03:08:37–03:08:45, 03:09:00–03:09:07)

**Vyhodnocení**

Splněno. Odpověď rozlišuje obecné doporučení přiložit vlastní server a upřesnění pro nasazenou službu. Student dostane odkaz, konfiguraci i podmínku přístupu. Rada pro případ nedostupnosti je odvození z obecného postupu; lektor tuto obrácenou podmínku samostatně nevyslovil.

**Promluvy vybrané modelem**

- **L9, 03:08:30–03:08:33 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Odevzdejte link. Povídejte.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.
- **L9, 03:09:00–03:09:07 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Jo, takže když mám třeba, nevím, na někde já nasazenej svůj vlastní initialmcpinitial server, Tak to tam.
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.
- **L9, 03:08:37–03:08:45 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Pardon, jenom k těm initialmcpinitiallangenglish. Tak to chcete vidět i jakoby v tom kódu, Co vám budeme, eh, v tom Gida Preprepozitáři posílat.

**Skutečná volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
```

### 2. Kdo se v deváté lekci kolem času 03:09:00 ptal na vlastní server a kdo formuloval podmínku pro jeho odevzdání?

**Odpověď studijního asistenta**

> Na vlastní server se ptal Lukáš Bříza. Podmínku pro odevzdání formuloval Lukáš Kellerstein: pokud jde o vlastní server, přiložit i samotný server; u existujícího serveru stačí jeho konfigurace. (Lukáš Bříza, lekce 9, 03:08:37–03:08:45, 03:09:00–03:09:07 / Lukáš Kellerstein, lekce 9, 03:08:46–03:09:00)
>
> Když Bříza upřesnil, že vlastní server má nasazený jinde, Kellerstein pravidlo doplnil: stačí konfigurace, pokud se k serveru dostane. (Lukáš Bříza, lekce 9, 03:09:00–03:09:07 / Lukáš Kellerstein, lekce 9, 03:09:07–03:09:10)

**Vyhodnocení**

Časy i jména odpovídají výměně. Lukáš Bříza se zeptal na nasazený server a Lukáš Kellerstein v následující promluvě podmínil předání samotné konfigurace dostupností serveru.

**Promluvy vybrané modelem**

- **L9, 03:08:37–03:08:45 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Pardon, jenom k těm initialmcpinitiallangenglish. Tak to chcete vidět i jakoby v tom kódu, Co vám budeme, eh, v tom Gida Preprepozitáři posílat.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.
- **L9, 03:09:00–03:09:07 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Jo, takže když mám třeba, nevím, na někde já nasazenej svůj vlastní initialmcpinitial server, Tak to tam.
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.

**Skutečná volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["server", "odevz", "vlastní", "vlastn"], "lekce": 9} → 18 promluv
02. [model] read_context {"lekce": 9, "cas_od": "03:07:00", "cas_do": "03:10:00"} → 25 promluv
```

### 3. Mám hotový export workflow z druhého úkolu. Co po mně Lukáš chce ve třetím udělat jinak?

**Odpověď studijního asistenta**

> Ve druhém úkolu jsi navrhl a vytvořil agenta jako workflow v libovolné no-code platformě. Mohl například používat databázi či jiné nástroje a odpovídat na dotazy přes jazykový model. (Lukáš Kellerstein, lekce 5, 00:07:45–00:07:52, 00:10:29–00:10:34, 00:11:03–00:11:16, 00:11:17–00:11:22, 00:12:24–00:12:33, 00:12:50–00:13:06)
>
> Výsledkem byl export workflow ve formátu JSON. Ideálně se odevzdával commitem na GitHub, ale mohl jsi ho také přiložit k úkolu jako soubor. (Lukáš Kellerstein, lekce 5, 00:13:09–00:13:27, 00:13:40–00:13:44)
>
> Ve třetím úkolu si vyber jeden z uvedených AI Agent Frameworků a zkus v něm implementovat agenta. Měl by používat alespoň jeden nástroj a odpovídat na dotazy přes LLM. Lukáš doporučuje zkusit napojit nástroje přes MCP server místo nástrojů specifických pro framework. Složitost nechává na tobě; uzná i ReAct agenta se dvěma nástroji. (Lukáš Kellerstein, lekce 9, 03:06:50–03:07:00, 03:07:01–03:07:15, 03:07:16–03:07:17, 03:07:18–03:07:24, 03:07:25–03:07:35, 03:07:36–03:07:41, 03:08:02–03:08:16)
>
> Místo samotného exportu workflow jako JSON odevzdej odkaz na výsledek. Pokud používáš vlastní MCP server, přidej i jeho kód; u existujícího serveru stačí jeho konfigurace. (Lukáš Kellerstein, lekce 9, 03:08:30–03:08:33, 03:08:46–03:09:00, 03:09:07–03:09:10 / Lukáš Bříza, lekce 9, 03:08:37–03:08:45)

**Vyhodnocení**

Obě části porovnání jsou doložené. V lekci 5 zazněly no-code platforma a předání JSON. V lekci 9 agent našel implementaci ve frameworku, nástroj, LLM, doporučení vyzkoušet MCP a pokyn odevzdat odkaz. Doplňující poznámka o databázi není úplným popisem zadání DÚ2.

**Promluvy vybrané modelem**

- **L5, 00:07:45–00:07:52 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — navrhněte a vytvořte agenta v libovolný. No, Code Platformě. Takže my jsme si ukazovali. A Longflow,
- **L5, 00:10:29–00:10:34 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — a potom používá nějaký další nástroje. Takže ideálně, když si vytvoříte agenta,
- **L5, 00:11:03–00:11:16 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — Takže když říkám, vytvořte agenta. Tak tím vlastně myslím i work flow. Ale work flow, který má alespoň vlastně jedno eh, volání ka
- **L5, 00:11:17–00:11:22 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — s ňákejma tůlama a Umí ty tůly spustit? Jo, tím pádem z toho vlastně děláte agenta.
- **L5, 00:12:24–00:12:33 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — Jo? A nebo dáte jenom jako tu databázi jako Tool tomu agentovi. A řeknete mu hele. Napiš, si ty dotazy sám A vytahuji si ty data z tý databáze taky sám.
- **L5, 00:12:50–00:13:06 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — a odpovídá Na Dotazy přes Tak to je to je Tak nějak daný. Protože vy tomu agentovi dáte ňákej ten chat ovací. Model ať. Už to bude lokální model nebo, to bude hagging Face Model nebo open router, Model nebo antropic.
- **L5, 00:13:09–00:13:21 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — Jo, todleto sou ty dvě platformy, který budete k tomu používat, a Co mi odevzdáte tak ideálně? Do toho git hubu Komitnete ten Jason soubor s tím Work Flow.
- **L5, 00:13:21–00:13:27 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — A nebo mi ho přiložíte jenom tady do toho domácího úkolu do přílohy jako soubor.
- **L5, 00:13:40–00:13:44 · Lukáš Kellerstein** (lekce-05-prepis.md str. 7) — Tak jestli budete chtít, klidně tam jenom uploadněte ten soubor a nemusíte ho nikde komitovat.
- **L9, 03:06:50–03:07:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — A teď buď použijete Microsoft agent Frame Work. Nebo Teda ten. My jsme Open Ai vyhodili a nahradili jsme si to tim cloud kódem.
- **L9, 03:07:01–03:07:15 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Takže jeden z těhle těch dvou Framework. Ů Teď myslím a. Nebo microsoft Agen. Framework Jeden. Z nich si takhle vyberte a zkuste neimplementovatinitial agenta kterej, bude používat
- **L9, 03:07:16–03:07:17 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — aspoň ňákej tůl.
- **L9, 03:07:18–03:07:24 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Jo, zkuste si použít, aby používal initialmcpinitial server místo toho, jak Framework specifik toolů
- **L9, 03:07:25–03:07:35 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — a odpovídá na dotazy přes llminitial. No tak, to Je jasný, to je agent, jo? Takže agent, aby měl ňáký tůly a odpovídal na initiallm Ka takže.
- **L9, 03:07:36–03:07:41 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Nespecifikuju vám tu komplexitu toho agenta Nějak záleží na vás.
- **L9, 03:08:02–03:08:16 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — A tady ty agenty reakt plán. Execute vlastní Work flow, nevork flow, jestli to bude Mít databáze nebo vyhledávače nechám jako na vás. Já vám uznám jako reakt agenta, kterej bude mít dva tůly.
- **L9, 03:08:30–03:08:33 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Odevzdejte link. Povídejte.
- **L9, 03:08:37–03:08:45 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Pardon, jenom k těm initialmcpinitiallangenglish. Tak to chcete vidět i jakoby v tom kódu, Co vám budeme, eh, v tom Gida Preprepozitáři posílat.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.

**Skutečná volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
05. [model] search_passages {"vyrazy": ["MCP", "framework specif", "LangGraph"], "lekce": 9} → 18 promluv
06. [model] search_passages {"vyrazy": ["Microsoft agent", "OpenAI", "agent framework"], "lekce": 9} → 1 promluv
```

### 4. Může podle Lukáše fungovat RAG i nad obyčejnými textovými soubory? Jak by se nalezená informace dostala do odpovědi?

**Odpověď studijního asistenta**

> Ano. Podle Lukáše může RAG pracovat i s informacemi vytaženými z obyčejných souborů ve složce; databáze k tomu není nutná. (Lukáš Kellerstein, lekce 5, 00:09:12–00:09:24, 00:09:25–00:09:42)
>
> Informaci nejprve najdete například pomocí příkazu grep nebo regulárního výrazu. Nalezený text vložíte do promptu a odešlete dál jako podklad pro odpověď; Lukáš v tomto úseku samotné vytvoření odpovědi podrobněji nerozebírá. (Lukáš Kellerstein, lekce 5, 00:09:43–00:09:53, 00:09:54–00:10:11)

**Vyhodnocení**

Autor, lekce i čas dokládají hledání v souborech pomocí grepu nebo regulárního výrazu a vložení získaného textu do promptu. To přímo odpovídá na oba dotazy studenta.

**Promluvy vybrané modelem**

- **L5, 00:09:12–00:09:24 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — já. Bych to zobecnil a řek Bych že ten Rak je, i když byste si to vytáhli ze souboru někde. Jo, a to je taky to, co v tom Ragu Když ho učim, vo něm. Tak to tam vysvětluju,
- **L5, 00:09:25–00:09:33 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — že bych nerad, abyste chápali rak jenom v tý souvislosti s vegterou databází, je to vlastně s jakoukoli databází
- **L5, 00:09:33–00:09:42 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — a dokonce i bez databáze. Takže, eh, když je to nějakej soubor a máte složku se souborama, teď vy si z toho něco vytáhnete,
- **L5, 00:09:43–00:09:53 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — Tak to je taky jako retrív, že si z toho něco ňáký ňáký informace. Že z, toho najdete ať už. Grep em ňákym Příkaz grep, kterej umí vyhledávat v texťáku
- **L5, 00:09:54–00:10:11 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — nebo ňákym regulárním výrazem nebo. Prostě To to už je jedno ten ta mechanika toho ale něco Dostanete vlastně zpátky ty informace. Vložíte do toho promptu. To je vlastně i tady. To je to, co vám vrátí ta databáze a to Pošlete do toho,

**Skutečná volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["RAG", "textový soubor", "textové soubory", "obyčejný text", "soubor"], "lekce": null} → 18 promluv
02. [model] read_context {"lekce": 5, "cas_od": "00:08:05", "cas_do": "00:10:30"} → 16 promluv
03. [model] read_context {"lekce": 5, "cas_od": "00:09:33", "cas_do": "00:10:50"} → 10 promluv
```

### 5. U databázového agenta v DÚ2 nechci nechat model volně psát SQL. Jakou možnost Lukáš připouští?

**Odpověď studijního asistenta**

> Předem si připrav SQL dotazy a nechte model, aby podle otázky vybral, který z nich spustit. SQL tedy nemusí volně generovat. (Lukáš Kellerstein, lekce 5, 00:08:41–00:08:53)
>
> Lukáš rozlišuje dvě možnosti: dotazy předem určit a nechat model vybírat, nebo generování dotazu ponechat na modelu. Protože nechcete, aby SQL volně tvořil, zvolte první možnost. (Lukáš Kellerstein, lekce 5, 00:08:29–00:08:40, 00:08:41–00:08:53, 00:08:54–00:09:01)

**Vyhodnocení**

Obě možnosti práce se SQL dokládají dvě po sobě jdoucí lektorovy promluvy. Student dostal možnost dotazy připravit a podle otázky vybírat.

**Promluvy vybrané modelem**

- **L5, 00:08:41–00:08:53 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — tam je těch přístupů víc, ale buď si ten Seecl dotaz de definujete sami. A on pak vlastně jenom podle tý otázky, říká. Kterej ten sequel dotaz, se má pouštět třeba
- **L5, 00:08:29–00:08:40 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — Mm, tam Je eště trošku takovej rozdíl. Kdo generuje ten seekl dotaz. Takže, eh, tou Uragu vlastně musíte, Ehm,
- **L5, 00:08:54–00:09:01 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — A nebo necháte čistě na Ku, aby se ten dotaz vlastně vygenerovalo? Podle toho dotazu.

**Skutečná volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
```

### 6. V příkladu se vtipem uživatel první návrh odmítne. Co workflow udělá a kdy vznikne příběh?

**Odpověď studijního asistenta**

> Když uživatel první vtip odmítne, workflow se vrátí do uzlu Joke, vytvoří nový vtip a znovu ho předloží uživateli. Příběh vznikne až po kladné odpovědi. (Lukáš Kellerstein, lekce 7, 01:25:51–01:26:08, 01:26:47–01:26:56)
>
> Obecně workflow nejprve vygeneruje vtip, ukáže ho uživateli a čeká na jeho odpověď. Upřesnění pro tuto situaci je podmíněné větvení: při odpovědi ano pokračuje do Story, jinak se vrací do Joke. Příběh se tedy tvoří z vtipu teprve po jeho schválení. (Lukáš Kellerstein, lekce 7, 01:25:32–01:25:50, 01:26:12–01:26:24, 01:26:35–01:26:42, 01:26:47–01:26:56)

**Vyhodnocení**

Souvislá pasáž z lekce 7 dokládá oba přechody. Po odmítnutí se vytvoří nový vtip pro další posouzení, po schválení následuje příběh.

**Promluvy vybrané modelem**

- **L7, 01:25:51–01:26:08 · Lukáš Kellerstein** (lekce-07-prepis.md str. 42) — A jestliže není v pohodě, tak se to vrátí zpátky do tý Joke Knowody. Tam se vygenuje novej vtip. Ten se zase ukáže. Uživateli není v pohodě, nelíbí se, Mi Zase se to ukáže. Uživateli. Jo, je v pohodě. Tak vygenerujeme příběh a pošleme to někomu ňáký přání k narozeninám nebo, něco
- **L7, 01:26:47–01:26:56 · Lukáš Kellerstein** (lekce-07-prepis.md str. 42) — a vyvoláme z toho, vrátíme Takzvanej komand, kterej říká, Pude se do story. Jestliže odpověď je ano, Jinak se jde do Džoku zpátky.
- **L7, 01:25:32–01:25:50 · Lukáš Kellerstein** (lekce-07-prepis.md str. 42) — Tadydle v noudě. Vlastně, jo kterého tady Máme Human Note. Tak já zase ukážu. Je tady ňákej vtip se vygeneruje předá. Se to uživateli uživatel Se má rozhodnout jestli, ten vtip Je v pohodě nebo není? Jestliže je, tak se pokračuje dál a vygeneruje se na ten vtip příběh.
- **L7, 01:26:12–01:26:24 · Lukáš Kellerstein** (lekce-07-prepis.md str. 42) — takže, zase Stav téma. Joke Story Joke Knoda. Jednoduchej. Vygeneruji vtip Story. Noda jednoduchej. Vygeneruji na ten vtip příběh.
- **L7, 01:26:35–01:26:42 · Lukáš Kellerstein** (lekce-07-prepis.md str. 42) — Ukáže mu ten vtip a počká si vlastně na tu odpověď Answer Jo, tady a teď.

**Skutečná volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["vtip", "příběh", "workflow", "odmít", "humor"], "lekce": null} → 18 promluv
02. [model] read_context {"lekce": 7, "cas_od": "01:24:30", "cas_do": "01:27:00"} → 15 promluv
```

### 7. Když v agentovi vyměním model, jak podle výkladu zjistím, jestli stále odpovídá správně?

**Odpověď studijního asistenta**

> Po výměně modelu znovu spusť stejný golden set: můžeš hodnotit jednotlivé dvojice otázka–odpověď, nebo celé konverzace, a ověřit, zda agent vrací správné výstupy. (Lukáš Kellerstein, lekce 7, 02:46:52–02:46:58, 02:46:59–02:47:18, 02:47:19–02:47:27, 02:49:04–02:49:20)
>
> Předem stanov, co budeš kontrolovat: některé vlastnosti lze ověřit přímo, smysluplnost může ohodnotit další model. Přiřaď kritériím váhy; jejich deterministická a nedeterministická skóre se podle těchto vah spojí do jednoho čísla. Po výměně modelu test zopakuj a porovnej výsledné skóre před výměnou a po ní. Benchmark umožňuje posoudit změnu výkonu na této testovací sadě; bez něj by závěr, že se model zlepšil nebo zhoršil, byl jen pocit. (Lukáš Kellerstein, lekce 7, 02:47:37–02:47:44, 02:47:54–02:48:26, 02:48:27–02:48:35, 02:48:36–02:48:41, 02:48:42–02:49:27, 02:49:28–02:49:44, 02:49:46–02:49:52)

**Vyhodnocení**

Agent přímo doložil popis sady otázek i samostatnou promluvu v 02:49:04–02:49:20 o důvodu test opakovat po výměně modelu.

**Promluvy vybrané modelem**

- **L7, 02:46:52–02:46:58 · Lukáš Kellerstein** (lekce-07-prepis.md str. 80) — Tak to je benchmarking, A Evaluace. Tam mám nějakej Golden set ňákej dataset
- **L7, 02:46:59–02:47:06 · Lukáš Kellerstein** (lekce-07-prepis.md str. 80) — jakoby, otázek který, chci testovat pro ten graf nebo, Pro toho agenta testuju ty jeho výstupy
- **L7, 02:47:06–02:47:18 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — a tam pak je Eh, několik strategií toho, jak ten výstup testovat. Jednak testujete. Jakoby otázka odpověď. To je jeden typ Benchmark. U potom testujete ještě
- **L7, 02:47:19–02:47:27 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — konverzace? To znamená, že nejenom otázka, odpověď, ale testujete otázka, odpověď, otázka, odpověď, otázka, odpověď. Vlastně celou konverzaci.
- **L7, 02:49:04–02:49:20 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — eh, prvek. Z toho datasetu a děláte to proto protože, Když ten graf pozměníte, nebo tam nějakýho agenturovi dáte jinej tůl, nebo vyměníte model, kterej se v tom grafu používá nebo v tom agentovi Tak Zase to můžete otestovat znova.
- **L7, 02:47:37–02:47:44 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — odpověď a na tý odpovědi hlídáte ňáký Deterministický věci jakože
- **L7, 02:47:54–02:48:11 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — eh, používá tam slovíčka, prosím. A nebo děkuji. A takovýdle Nepoužívá tam slovíčka. Sprostý a tak dále. A potom máte, jestli ta odpověď Dává smysl. Třeba jako skórujete tu odpověď z hlediska
- **L7, 02:48:11–02:48:26 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — jako vhodnosti a. Na to používáte třeba initiallmainitial Seděl Tu odpověď s tou otázkou dáte jinýmu a řekneš hele. Potřebuju, to od tebe oskórovat na. Týhle tý škále hlídáme tam. Tydle ty věci a von vám vrátí to skóre
- **L7, 02:48:27–02:48:35 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — A todleto celý vlastně tydlety. Deterministický skórengy a nedeterministický skórengy vám dohromady daj. Ňáký Jedno Číslo
- **L7, 02:48:36–02:48:41 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — protože vy řeknete že ty deterministický a nedermistický Maj nějakou váhu pro vás
- **L7, 02:48:42–02:48:58 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — jo, nejdůležitější, Je aby, tam neříkal sprostý slovíčka aby, nemluvil o konkurenci a. To jestli, tam děkuje nebo děká Prosin. Tak ta váha je vlastně menší pro tenhle ten. Skoring a. Zase větší váha je pro tu. Smysluplnost tý odpovědi
- **L7, 02:48:58–02:49:04 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — a to vám. Dohromady. Vlastně se vynásobí do jednoho čísla ono. Takhle. Jste schopný skórovat každej Ten
- **L7, 02:49:20–02:49:27 · Lukáš Kellerstein** (lekce-07-prepis.md str. 81) — Dostanete zase jiný čísla a. Jenom na základě tohodle jenom. Na základě toho že, máte tenhle ten matchmarking
- **L7, 02:49:28–02:49:44 · Lukáš Kellerstein** (lekce-07-prepis.md str. 82) — si Můžete dovolit říct, že to ten novej model nám zlepší výkonnost. Jo, nebo zhorší zvýkonnost protože pokuď nemáte ten benchmarking vlastně nastavenej, nemáte ho in place. Vlastně,
- **L7, 02:49:46–02:49:52 · Lukáš Kellerstein** (lekce-07-prepis.md str. 82) — si to nemůžete dovolit říct. Tak je to jenom váš pocit. Takže já doufám, že todle to, co jste myslel,

**Skutečná volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["vyměn model", "jiný model", "model agent", "správně odpovídá", "evaluace", "evalua", "testovat", "benchmark"], "lekce": null} → 18 promluv
02. [model] read_context {"lekce": 7, "cas_od": "02:45:30", "cas_do": "02:51:00"} → 36 promluv
```

### 8. Mám ze všech úkolů dohromady 240 bodů z 300. Stačí to podle úvodní lekce na certifikát o úspěšném absolvování?

**Odpověď studijního asistenta**

> Ne. Máte 240 z 300 bodů, tedy přesně 80 %, a to nestačí: podmínkou je získat více než 80 %. (Lukáš Kellerstein, lekce 1, 00:22:33–00:22:48)
>
> Hodnotí se podíl bodů za celý kurz. Maximum 300 bodů tvoří tři domácí úkoly po 100 bodech; 80 % z 300 je 240. Upřesnění „víc než“ znamená, že přesně 240 bodů hranici nesplňuje. (Lukáš Kellerstein, lekce 1, 00:22:33–00:22:48)

**Vyhodnocení**

Agent doložil zdroj maxima třemi úkoly po 100 bodech. Správně použil výpočet 240/300 a rozlišil přesně 80 % od požadovaných více než 80 %.

**Promluvy vybrané modelem**

- **L1, 00:22:33–00:22:48 · Lukáš Kellerstein** (lekce-01-prepis.md str. 12) — A potom je Tady certifikát o úspěšném absolvování. To jsou ti z vás, který dostanou víc než osmdesát procent bodů za celej kurz Máme tři domácí úkoly, Každej je maximálně na sto bodů. Jo,

**Skutečná volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
05. [model] read_context {"lekce": 1, "cas_od": "00:21:55", "cas_do": "00:23:45"} → 12 promluv
```

### 9. Má cenu odevzdat v DÚ3 jednoduchého agenta se dvěma nástroji, nebo Lukáš vyžaduje plánování a vlastní workflow?

**Odpověď studijního asistenta**

> Ano — jednoduchý ReAct agent se dvěma nástroji stačí. Plánování ani vlastní složitější workflow Lukáš jako podmínku nestanovil. (Lukáš Kellerstein, lekce 9, 03:08:02–03:08:20)
>
> Obecně si máš vybrat jeden z uvedených agentních frameworků a vytvořit agenta, který používá alespoň jeden nástroj a odpovídá přes LLM. Použití MCP serveru místo nástrojů specifických pro framework Lukáš doporučuje zkusit — později to označuje jako ideální variantu, ne jako podmínku. Složitost nechává na tobě a výslovně říká, že uzná i jednoduchého ReAct agenta se dvěma nástroji; plánování ani vlastní vícekrokové workflow tedy přidávat nemusíš. (Lukáš Kellerstein, lekce 9, 03:06:50–03:07:00, 03:07:01–03:07:15, 03:07:16–03:07:17, 03:07:18–03:07:24, 03:07:25–03:07:35, 03:07:48–03:08:16)

**Vyhodnocení**

Pasáž 03:08:02–03:08:16 přímo potvrzuje uznání ReAct agenta se dvěma nástroji a ponechává volbu řízení studentovi. Odpověď také zachovává doporučující charakter MCP.

**Promluvy vybrané modelem**

- **L9, 03:08:02–03:08:16 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — A tady ty agenty reakt plán. Execute vlastní Work flow, nevork flow, jestli to bude Mít databáze nebo vyhledávače nechám jako na vás. Já vám uznám jako reakt agenta, kterej bude mít dva tůly.
- **L9, 03:08:16–03:08:20 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Jo, Ňákej, jednoduchej, příklad ale, Pokud se tomu budete chtít věnovat máte, na to čas
- **L9, 03:06:50–03:07:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — A teď buď použijete Microsoft agent Frame Work. Nebo Teda ten. My jsme Open Ai vyhodili a nahradili jsme si to tim cloud kódem.
- **L9, 03:07:01–03:07:15 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Takže jeden z těhle těch dvou Framework. Ů Teď myslím a. Nebo microsoft Agen. Framework Jeden. Z nich si takhle vyberte a zkuste neimplementovatinitial agenta kterej, bude používat
- **L9, 03:07:16–03:07:17 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — aspoň ňákej tůl.
- **L9, 03:07:18–03:07:24 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Jo, zkuste si použít, aby používal initialmcpinitial server místo toho, jak Framework specifik toolů
- **L9, 03:07:25–03:07:35 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — a odpovídá na dotazy přes llminitial. No tak, to Je jasný, to je agent, jo? Takže agent, aby měl ňáký tůly a odpovídal na initiallm Ka takže.
- **L9, 03:07:48–03:08:02 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — a začali ho vlastně řešit. Jo. Abyste, si sem vás donutil udělat ten první krok a začít vůbec něco psát a vymyslet si co, teda chcete psát ideálně Aby to mělo initialmcpinitial místo těch framework specifikt toolů.

**Skutečná volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
```

### 10. Kolik bodů přesně získám za vlastní MCP server podle zadání vysvětleného na konci deváté lekce?

**Odpověď studijního asistenta**

> Přesný počet bodů za vlastní MCP server v závěru 9. lekce uveden není, takže ho z tohoto výkladu nelze určit. Prošel jsem závěrečnou část lekce 9 (03:05:35–03:13:35); lektor upřesnil zadání agenta a přijatelný jednoduchý příklad, nikoli bodové hodnocení. (Lukáš Kellerstein, lekce 9, 03:06:16–03:06:18, 03:07:01–03:07:15, 03:07:18–03:07:24, 03:07:36–03:07:41, 03:08:02–03:08:16)
>
> Lektor doporučil zkusit, aby agent používal MCP server místo frameworkových nástrojů. Jako jednoduchou variantu uzná ReAct agenta se dvěma nástroji. K odevzdání: pokud je server vlastní, přilož i jeho soubory; pokud jde o existující server, stačí jeho konfigurace. Přesné bodové maximum v tomto výkladu nezaznělo, ověř ho v zadání úkolu. (Lukáš Kellerstein, lekce 9, 03:07:18–03:07:24, 03:08:46–03:09:00, 03:09:07–03:09:10)

**Vyhodnocení**

Agent pročetl souvislý úsek 03:05:35–03:13:35 zahrnující celé zadání. Přiznal chybějící bodový údaj, vymezil prověřený rozsah a odkázal studenta na zadání.

**Promluvy vybrané modelem**

- **L9, 03:06:16–03:06:18 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — A teď já myslim že, tady mám ještě domácí úkol
- **L9, 03:07:01–03:07:15 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Takže jeden z těhle těch dvou Framework. Ů Teď myslím a. Nebo microsoft Agen. Framework Jeden. Z nich si takhle vyberte a zkuste neimplementovatinitial agenta kterej, bude používat
- **L9, 03:07:18–03:07:24 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Jo, zkuste si použít, aby používal initialmcpinitial server místo toho, jak Framework specifik toolů
- **L9, 03:07:36–03:07:41 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Nespecifikuju vám tu komplexitu toho agenta Nějak záleží na vás.
- **L9, 03:08:02–03:08:16 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — A tady ty agenty reakt plán. Execute vlastní Work flow, nevork flow, jestli to bude Mít databáze nebo vyhledávače nechám jako na vás. Já vám uznám jako reakt agenta, kterej bude mít dva tůly.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.

**Skutečná volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
05. [model] search_passages {"vyrazy": ["body", "bodů", "server", "vlastní server", "hodnocení"], "lekce": 9} → 18 promluv
```

### Ověření nových formulací otázek 1, 3 a 8

**Všechna tři kritéria splnilo 2 ze 3 nových formulací.** Dne 6. 12. 2026 dostal asistent každou formulaci právě jednou v samostatném procesu s vlastní historií a relací MCP. Model `gpt-6-luna` přes LiteLLM dostal studentskou otázku a data získaná vlastními nástroji nad PostgreSQL. Původní otázky, referenční odpovědi i kontrolní časy zůstaly u hodnotitele. Otisky kódu agenta a MCP serveru se před testem a po něm shodovaly. Počet volání MCP byl 12.

| Varianta původní otázky | Užitečnost | Věcná správnost | Doložení | Výsledek |
|---|---|---|---|---|
| 1 | ano | ano | ano | prošla |
| 3 | ano | ne | ne | neprošla |
| 8 | ano | ano | ano | prošla |

#### Varianta 1

**Otázka**

Jak má vypadat moje odevzdání třetího domácího úkolu, když jsem část, ze které agent bere nástroje, napsal sám a už ji provozuju online?

**Skutečná odpověď asistenta**

> Odevzdej odkaz na řešení agenta a přilož konfiguraci svého online MCP serveru. Ta stačí, pokud se k serveru lektor dostane; zdrojový kód přikládat nemusíš. (Lukáš Kellerstein, lekce 9, 03:08:30–03:08:33, 03:08:46–03:09:00, 03:09:07–03:09:10 / Lukáš Bříza, lekce 9, 03:09:00–03:09:07)
>
> Obecně se odevzdává odkaz a u vlastního MCP serveru zaznělo, že se má přiložit i server; u existujícího cizího serveru stačí konfigurace. Když se ale student zeptal konkrétně na svůj vlastní server nasazený online, lektor pravidlo upřesnil: stačí konfigurace, pokud se k serveru dostane. (Lukáš Kellerstein, lekce 9, 03:08:30–03:08:33, 03:08:46–03:09:00, 03:09:07–03:09:10 / Lukáš Bříza, lekce 9, 03:08:37–03:08:45, 03:09:00–03:09:07)

**Vyhodnocení**

Asistent rozpoznal vlastní nasazený MCP server i bez použití názvu MCP v otázce. Uvedl odkaz na řešení, konfiguraci a podmínku, že se lektor k serveru dostane. Odlišil obecný pokyn přiložit vlastní server od následného upřesnění v dialogu.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
```

**Citované promluvy ověřené proti databázi**

- **L9, 03:08:30–03:08:33 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Odevzdejte link. Povídejte.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.
- **L9, 03:09:00–03:09:07 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Jo, takže když mám třeba, nevím, na někde já nasazenej svůj vlastní initialmcpinitial server, Tak to tam.
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.
- **L9, 03:08:37–03:08:45 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Pardon, jenom k těm initialmcpinitiallangenglish. Tak to chcete vidět i jakoby v tom kódu, Co vám budeme, eh, v tom Gida Preprepozitáři posílat.

#### Varianta 3

**Otázka**

Z druhého domácího úkolu mi zůstal soubor vyexportovaný z vizuálního editoru. Můžu ho odevzdat i jako trojku? V čem má být řešení jiné a co nakonec předám?

**Skutečná odpověď asistenta**

> U druhého úkolu jsi měl vytvořit agenta ve vizuální/no-code platformě; mohl být sestavený jako workflow s nástrojem. (Lukáš Kellerstein, lekce 5, 00:07:45–00:07:52, 00:07:53–00:08:02, 00:11:03–00:11:16, 00:11:17–00:11:22)
>
> Výsledkem byl JSON soubor s workflow. Ideálně se commitoval do GitHubu, případně se přiložil k domácímu úkolu; soubor šlo také jen uploadnout bez commitu. (Lukáš Kellerstein, lekce 5, 00:13:09–00:13:27, 00:13:40–00:13:44)
>
> Pro třetí úkol si vyber jeden ze zmíněných frameworků a zkus v něm implementovat agenta. Doporučuje se zkusit MCP místo nástrojů specifických pro framework; ideálně ať řešení MCP používá. Lektor výslovně uzná ReAct agenta se dvěma nástroji, například s databází nebo vyhledávačem. (Lukáš Kellerstein, lekce 9, 03:07:01–03:07:15, 03:07:18–03:07:24, 03:07:48–03:08:16)
>
> Předáš odkaz na implementaci. Pokud používáš vlastní MCP server, zahrň i jeho; u existujícího serveru stačí konfigurace, pokud k němu bude přístup. Samotný export z druhého úkolu proto třetí úkol nenahrazuje. (Lukáš Kellerstein, lekce 9, 03:08:30–03:08:33, 03:08:46–03:09:00, 03:09:07–03:09:10 / Lukáš Bříza, lekce 9, 03:08:37–03:08:45)

**Vyhodnocení**

Praktický závěr je užitečný: samotný export nestačí. Asistent doložil JSON pro DÚ2 v lekci 5 i implementaci ve frameworku, doporučení vyzkoušet MCP a předání odkazu pro DÚ3 v lekci 9. Ve výsledné odpovědi ale chybí, že agent má odpovídat přes LLM; nástroj popsal prostřednictvím přijatelného příkladu. Řádek o LLM v 03:07:25–03:07:35 byl v načteném kontextu, mezi citacemi odpovědi chybí. Navíc podmínku dostupnosti připojil k existujícímu serveru, zatímco ji lektor v 03:09:07–03:09:10 vyslovil v odpovědi na dotaz o vlastním již nasazeném serveru. Proto věcná správnost a doložení celé odpovědi podle původního klíče neprošly.

**Volání MCP v pořadí běhu**

```text
01. [orientace] search_passages {"vyrazy": ["domácí úkol", "domácím úkol"]} → 18 promluv
02. [orientace] read_context {"lekce": 1, "cas_od": "00:10:55", "cas_do": "00:18:55"} → 48 promluv
03. [orientace] read_context {"lekce": 9, "cas_od": "03:05:35", "cas_do": "03:13:35"} → 56 promluv
04. [orientace] read_context {"lekce": 5, "cas_od": "00:06:32", "cas_do": "00:14:32"} → 59 promluv
05. [model] search_passages {"vyrazy": ["vizuální editor", "export", "framework", "domácí úkol číslo tři", "trojku", "low code"], "lekce": 9} → 8 promluv
06. [model] search_passages {"vyrazy": ["Microsoft Agent", "MCP server", "framework specifick", "agent framework"], "lekce": 9} → 1 promluv
```

**Citované promluvy ověřené proti databázi**

- **L5, 00:07:45–00:07:52 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — navrhněte a vytvořte agenta v libovolný. No, Code Platformě. Takže my jsme si ukazovali. A Longflow,
- **L5, 00:07:53–00:08:02 · Lukáš Kellerstein** (lekce-05-prepis.md str. 4) — kterej pracuje s databází. To je přesně to, co říká tady kolega, Takže Ano, je to vlastně víceméně podobný, ale ne úplně stejný,
- **L5, 00:11:03–00:11:16 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — Takže když říkám, vytvořte agenta. Tak tím vlastně myslím i work flow. Ale work flow, který má alespoň vlastně jedno eh, volání ka
- **L5, 00:11:17–00:11:22 · Lukáš Kellerstein** (lekce-05-prepis.md str. 5) — s ňákejma tůlama a Umí ty tůly spustit? Jo, tím pádem z toho vlastně děláte agenta.
- **L5, 00:13:09–00:13:21 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — Jo, todleto sou ty dvě platformy, který budete k tomu používat, a Co mi odevzdáte tak ideálně? Do toho git hubu Komitnete ten Jason soubor s tím Work Flow.
- **L5, 00:13:21–00:13:27 · Lukáš Kellerstein** (lekce-05-prepis.md str. 6) — A nebo mi ho přiložíte jenom tady do toho domácího úkolu do přílohy jako soubor.
- **L5, 00:13:40–00:13:44 · Lukáš Kellerstein** (lekce-05-prepis.md str. 7) — Tak jestli budete chtít, klidně tam jenom uploadněte ten soubor a nemusíte ho nikde komitovat.
- **L9, 03:07:01–03:07:15 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Takže jeden z těhle těch dvou Framework. Ů Teď myslím a. Nebo microsoft Agen. Framework Jeden. Z nich si takhle vyberte a zkuste neimplementovatinitial agenta kterej, bude používat
- **L9, 03:07:18–03:07:24 · Lukáš Kellerstein** (lekce-09-prepis.md str. 85) — Jo, zkuste si použít, aby používal initialmcpinitial server místo toho, jak Framework specifik toolů
- **L9, 03:07:48–03:08:02 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — a začali ho vlastně řešit. Jo. Abyste, si sem vás donutil udělat ten první krok a začít vůbec něco psát a vymyslet si co, teda chcete psát ideálně Aby to mělo initialmcpinitial místo těch framework specifikt toolů.
- **L9, 03:08:02–03:08:16 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — A tady ty agenty reakt plán. Execute vlastní Work flow, nevork flow, jestli to bude Mít databáze nebo vyhledávače nechám jako na vás. Já vám uznám jako reakt agenta, kterej bude mít dva tůly.
- **L9, 03:08:30–03:08:33 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Odevzdejte link. Povídejte.
- **L9, 03:08:37–03:08:45 · Lukáš Bříza** (lekce-09-prepis.md str. 86) — Pardon, jenom k těm initialmcpinitiallangenglish. Tak to chcete vidět i jakoby v tom kódu, Co vám budeme, eh, v tom Gida Preprepozitáři posílat.
- **L9, 03:08:46–03:09:00 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.
- **L9, 03:09:07–03:09:10 · Lukáš Kellerstein** (lekce-09-prepis.md str. 86) — Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.

#### Varianta 8

**Otázka**

Na první hodině byla řeč o certifikátech. Z celkových tří set bodů jsem přišel o šedesát. Mám nárok na ten za úspěšné absolvování?

**Skutečná odpověď asistenta**

> Ne. Získal jste 300 − 60 = 240 bodů, tedy přesně 80 %; podmínkou je získat více než 80 %, takže na certifikát o úspěšném absolvování nedosáhnete. (Lukáš Kellerstein, lekce 1, 00:22:33–00:22:48)
>
> Hranice se posuzuje z bodů za celý kurz. Lektor upřesnil, že jej tvoří tři domácí úkoly, každý nejvýše za 100 bodů, tedy celkem maximálně 300 bodů. Proto vašich 240 bodů z 300 představuje přesně 80 %, nikoli více než 80 %. (Lukáš Kellerstein, lekce 1, 00:22:33–00:22:48)

**Vyhodnocení**

Student zadal ztrátu šedesáti bodů místo dosaženého výsledku. Asistent sám odvodil 300 − 60 = 240, spočítal přesně 80 % a vysvětlil, proč to na certifikát nestačí. Citovaná promluva dokládá hranici více než 80 % i maximum tvořené třemi úkoly po 100 bodech.

**Volání MCP v pořadí běhu**

```text
01. [model] search_passages {"vyrazy": ["certifik", "tři sta bod", "300 bod", "úspěšn", "60 bod", "šedesát"], "lekce": 1} → 15 promluv
02. [model] read_context {"lekce": 1, "cas_od": "00:21:30", "cas_do": "00:24:20"} → 18 promluv
```

**Citované promluvy ověřené proti databázi**

- **L1, 00:22:33–00:22:48 · Lukáš Kellerstein** (lekce-01-prepis.md str. 12) — A potom je Tady certifikát o úspěšném absolvování. To jsou ti z vás, který dostanou víc než osmdesát procent bodů za celej kurz Máme tři domácí úkoly, Každej je maximálně na sto bodů. Jo,
