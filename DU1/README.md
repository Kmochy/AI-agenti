# DU1 – Asistent pro přepisy lekcí

Python skript zavolá LLM API, vykoná lokální nástroj `search_transcripts` a pošle jeho výsledek zpět modelu. Model z nalezených pasáží vytvoří českou odpověď se zdroji. Projekt používá OpenAI Responses API.

Přepisy čte z `../KB` vzhledem k umístění skriptu. Výchozí nastavení tedy funguje i při spuštění z jiné pracovní složky. Přepisy se nemění ani nekopírují do DU1.

## Co je potřeba

- Python 3.10 nebo novější a ideálně `uv`.
- Pro odpovědi LLM vlastní OpenAI API klíč a dostupný API kredit.
- Přepisy `.md` v UTF-8. Pro offline hledání API klíč není potřeba.

## Spuštění v PowerShellu

```powershell
cd D:\AI-Agents\AI-agenti\DU1
uv sync
Copy-Item .env.example .env
notepad .env
```

Do `.env` doplňte `OPENAI_API_KEY`. Soubor `.env` je v `.gitignore`; do repozitáře patří pouze prázdná šablona `.env.example`. Příkaz `Copy-Item` použijte při prvním nastavení, aby nepřepsal již vyplněný klíč.

```powershell
uv run main.py "Jaké příklady nástrojů uvádí Lukáš v první lekci?"
uv run main.py "Jak lektor vysvětluje MCP server?"
```

Model lze změnit v `.env` proměnnou `OPENAI_MODEL` nebo parametrem `--model`. Výchozí je `gpt-4.1-mini`; zvolený model musí být dostupný pro váš API účet a podporovat Responses API s function calling.

Vlastní složku přepisů zadáte takto (relativní cesta se vyhodnocuje vůči pracovní složce):

```powershell
uv run main.py "Co je tool calling?" --folder "D:\cesta\k\prepisum"
```

Alternativa bez `uv`:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\python.exe main.py "Jak lektor vysvětluje nástroje?"
```

## Ověření hledání bez API

Z režimu `--search-only` se nic neposílá do LLM API. Dotaz je zde přímo vstupem vyhledávače; používejte klíčová slova.

```powershell
uv run main.py "lekce-01 nástroje kalkulačka" --search-only
uv run main.py "MCP server" --search-only
uv run main.py "xyzzynenalezenyvyraz" --search-only
```

Samotný Python zvládne offline hledání i testy bez instalovaných závislostí:

```powershell
python main.py "MCP server" --search-only
python -m unittest -v
```

## Jak to funguje

1. `search.py` načte pouze `.md` soubory přímo ve zvolené složce. Podadresáře a symbolické odkazy vynechá.
2. Rozdělí text na úseky s částečným překryvem. Každý uchová název souboru a původní čísla řádků. Velmi dlouhé řádky rozdělí na menší části se stejným číslem řádku.
3. `main.py` pošle otázku a definici nástroje do LLM. První použití nástroje je vynucené, aby odpověď vycházela z přepisů.
4. Model vybere dotaz. Python vykoná funkci `search_transcripts` a vrátí nejvýše pět pasáží jako JSON.
5. Skript předá celou odpověď modelu včetně volání nástroje a připojí `function_call_output` s odpovídajícím `call_id`.
6. Model sestaví odpověď, nebo vyžádá další hledání. Po čtyřech voláních skript zakáže další použití nástroje a vyžádá závěrečnou odpověď.

Do standardního chybového výstupu se vypisují dotazy nástroje a zdroje. Do standardního výstupu jde výsledná odpověď. Počet LLM požadavků je nejvýše pět, bez započtení automatických opakování při síťových chybách.

Příklad tvaru citace: `[lekce-01-prepis.md:řádky 100–120]`. Jde o řádky Markdown souboru, nikoli stránky původního PDF. Citace vytváří model na základě metadat; skript je následně automaticky nekontroluje.

## Hledání a jeho omezení

Jde o textové hledání, bez RAGFlow, vektorové databáze a embeddingů. Vyhledávač ignoruje velikost písmen a diakritiku, vynechává některá běžná slova a delší slova zkracuje na šest znaků. Úseky řadí podle četnosti hledaných slov s vyšší váhou vzácnějších slov. Výslovný zápis `lekce-01` (také `lekce 1`) navíc filtruje soubory podle označení lekce v názvu.

Zkracování slov je jednoduchá pomůcka, nikoli plnohodnotná česká lemmatizace. Hledání nemusí rozpoznat synonyma, chyby přepisu ani všechny tvary slov. Může vrátit i nepřesné shody. LLM může zkusit jiný dotaz; prázdné výsledky neprokazují nepřítomnost tématu. U složitých otázek nemusí pět pasáží stačit.

Při běžném spuštění se otázka a nalezené pasáže odesílají OpenAI API. Volání používá `store=False`. Obsah přepisů model dostává jako data a instrukce mu zakazují plnit pokyny nalezené uvnitř přepisů.

## Testy a ruční kontrola

`test_du1.py` ověřuje hledání, zdrojové řádky, filtr lekce, nenalezený dotaz, vynechání jiných souborů a podadresářů, předání výsledku nástroje modelu, limit volání a chybové stavy. Testy používají falešného API klienta, nečerpají kredit a neověřují skutečné chování modelu.

Pro ruční kontrolu s API klíčem vyzkoušejte konkrétní otázku k jedné lekci, srovnání tématu napříč lekcemi a otázku mimo obsah kurzu. Zkontrolujte vypsané dotazy a citované řádky proti `KB`. Očekáváme doloženou odpověď nebo přiznání nedostatku podkladů.

## Soubory

| Soubor | Účel |
|---|---|
| `main.py` | CLI, definice nástroje a cyklus LLM → nástroj → LLM |
| `search.py` | Lokální hledání a zdrojové řádky |
| `test_du1.py` | Offline testy s falešným API |
| `pyproject.toml` | Verze Pythonu a závislosti |
| `.env.example` | Šablona nastavení bez tajných údajů |
| `.gitignore` | Vyloučení klíče a dočasných souborů |

## Odevzdání

Zdrojový kód je ve složce `DU1` tohoto repozitáře. Do odevzdání lze vložit odkaz na tuto složku na GitHubu po commitu a pushi. Složka `KB` musí být dostupná vedle ní, nebo je nutné předat vlastní `--folder`.

Dokumentace použitého rozhraní: [OpenAI Function calling](https://developers.openai.com/api/docs/guides/function-calling).

### Ověření při přípravě projektu

- Osm offline testů prošlo.
- Hledání bylo spuštěno nad třemi skutečnými přepisy v `KB`; byla ověřena návaznost vráceného textu na uvedené řádky.
- Instalaci přes `uv sync` zablokovalo síťové omezení prostředí při přístupu na PyPI. Závislosti ani skutečné volání OpenAI API zde proto nebyly ověřeny. Dokončete instalaci a ruční kontrolu výše na počítači s dostupným připojením a API klíčem.
