# DU1 – Asistent pro přepisy lekcí

Python skript plní zadání domácího úkolu: **zavolá LLM → vykoná nástroj požadovaný modelem → vrátí výsledek modelu → získá finální odpověď**. Nástroj `search_transcripts` hledá v místních Markdown přepisech. Odpovědi jsou česky a obsahují zdrojový soubor a čísla řádků.

Projekt používá OpenAI Responses API s function calling, přímo nebo přes LiteLLM. Nepotřebuje RAGFlow, vektorovou databázi ani embeddingy.

## Ověřený stav

Dne 3. 11. 2026 proběhly tři skutečné běhy přes místní LiteLLM s modelem vystaveným jako `gpt-6-luna`. Dotaz na MCP server skončil odpovědí s ručně ověřenými citacemi. U otázky na kalkulačku v první lekci a u otázky na recept agent přiznal nedostatek podkladů. Všech osm offline testů také prošlo.

Konkrétní dotazy, odpovědi a rozsah ověření jsou v [záznamu skutečného běhu](overeni-behu.md). Dostupnost stejného modelu u jiného účtu není zaručena; lze zadat jiný dostupný model podporující potřebné rozhraní.

## Rychlé spuštění pro hodnotitele

Potřebujete Python 3.10 nebo novější, ideálně `uv`, a přístup k API modelu s Responses API a function calling. API klíče a kredit nejsou součástí repozitáře.

Naklonujte celý repozitář, aby se stáhly také vstupy v `KB`:

```powershell
git clone https://github.com/Kmochy/AI-agenti.git
cd AI-agenti\DU1
uv sync
# Pouze při prvním nastavení, nepřepisujte existující .env:
Copy-Item .env.example .env
notepad .env
```

V `.env` vyplňte vlastní nastavení podle jedné z následujících variant. Skript vždy čte `DU1/.env`. Již nastavené proměnné prostředí mají přednost před hodnotami v tomto souboru.

### Varianta A: LiteLLM – ověřená cesta

Spusťte vlastní LiteLLM a v jeho administraci přidejte poskytovatele OpenAI, skutečný tajný OpenAI API klíč a dostupný model. Tracking ID není API klíč. Název modelu vystavený proxy musí odpovídat `OPENAI_MODEL`; v ověřeném prostředí šlo o `gpt-6-luna`.

```dotenv
OPENAI_API_KEY=SEM_PATRI_KLIC_K_LITELLM
OPENAI_BASE_URL=http://localhost:4000
OPENAI_MODEL=gpt-6-luna
```

| Údaj | Umístění a účel |
|---|---|
| Tajný klíč OpenAI | U poskytovatele/modelu v administraci LiteLLM; gateway se jím připojí k OpenAI |
| Klíč k LiteLLM | `OPENAI_API_KEY` v `DU1/.env`; D1 se jím připojí ke gateway |
| Model nebo alias v LiteLLM | `OPENAI_MODEL`; musí být dostupný klíči D1 |

Existující instalaci lze spravovat přes její nabídku `Open the admin UI in your browser`. Pro přidání modelu v administraci nepoužívejte tento projekt jako náhradu celé konfigurace běžící instalace.

[config.yaml](config.yaml) je volitelná ukázka pro samostatně spravovanou proxy. Čte klíč poskytovatele z proměnné `OPENAI_API_KEY` **procesu LiteLLM**; jde o jinou konfiguraci než `DU1/.env`. YAML není importní soubor pro administraci. Při použití vlastního startovacího příkazu se předává přes `--config`; autentizaci a databázi si ponechte z vlastní instalace. Po nastavení modelu přes UI tuto ukázku nepotřebujete.

### Varianta B: přímo OpenAI API

```dotenv
OPENAI_API_KEY=SEM_PATRI_TAJNY_KLIC_OPENAI
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=NAZEV_DOSTUPNEHO_MODELU
```

Nahraďte název modelem dostupným ve svém projektu. Tato cesta nevyžaduje LiteLLM; v tomto záznamu nebyla samostatně živě ověřena.

### Spuštění dotazu

Z adresáře `DU1`:

```powershell
uv run main.py "Jak lektor vysvětluje MCP server?"
```

Model můžete přepnout pro jeden běh:

```powershell
uv run main.py "Jak lektor vysvětluje MCP server?" --model gpt-6-luna
```

Bez nastavení `OPENAI_MODEL` a bez `--model` používá kód výchozí `gpt-4.1-mini`. Pro LiteLLM proto vždy nastavte název, který vaše proxy skutečně vystavuje.

Bez `uv` lze závislosti nainstalovat takto:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\python.exe main.py "Jak lektor vysvětluje MCP server?"
```

## Vstupní přepisy

Skript standardně čte `.md` soubory ze složky [KB](../KB) vedle `DU1`, nezávisle na aktuálním pracovním adresáři. V repozitáři jsou sledované přepisy lekcí 1–3, které pro spuštění stačí. Není potřeba získávat původní PDF ani přepisy kopírovat do `DU1`. Další přepisy ve složce se načtou automaticky.

Vlastní složku lze zadat parametrem; relativní cesta se vyhodnotí vůči pracovnímu adresáři:

```powershell
uv run main.py "Co je tool calling?" --folder "D:\cesta\k\prepisum"
```

## Hledání a testy bez API

Režim `--search-only` nic neposílá do API a nepotřebuje žádný klíč. Zadaný text je přímo vyhledávacím dotazem, proto použijte klíčová slova:

```powershell
uv run main.py "MCP server" --search-only
uv run main.py "lekce-01 nástroje" --search-only
uv run main.py "xyzzynenalezenyvyraz" --search-only
uv run python -m unittest -v
```

Offline hledání i testy fungují také bez instalace externích knihoven:

```powershell
python main.py "MCP server" --search-only
python -m unittest -v
```

Osm testů kontroluje hledání a zdrojové řádky, filtr lekce, nenalezený dotaz, vynechání jiných souborů a podadresářů, předání výsledku nástroje modelu, limit volání a chybové stavy. Používají simulovaný klient a nečerpají kredit. Skutečný API běh dokládá samostatný [záznam](overeni-behu.md).

## Jak funguje cyklus LLM a nástroje

1. `search.py` načte soubory `.md` přímo ze zvolené složky. Podadresáře a symbolické odkazy vynechá.
2. Text rozdělí do překrývajících se úseků s původním názvem souboru a čísly řádků.
3. `main.py` pošle modelu otázku, instrukce a definici `search_transcripts`. První volání nástroje je vynucené.
4. Model vybere klíčová slova. Python vykoná hledání a vrátí nejvýše pět pasáží jako JSON.
5. Skript předá modelu historii včetně `function_call` a výsledku `function_call_output` se správným `call_id`.
6. Model odpoví nebo požádá o další hledání. Po čtyřech voláních nástroje skript vyžádá finální odpověď bez dalších nástrojů.

Dotazy nástroje a nalezené zdroje se vypisují na stderr, finální odpověď na stdout. Jeden běh provede nejvýše pět LLM požadavků, bez automatických opakování při přechodných chybách. Klient má timeout 60 sekund a nejvýše dvě automatická opakování jednotlivého požadavku; vlastní opakování může provádět také gateway.

## Omezení

Hledání ignoruje velikost písmen a diakritiku, vynechává některá běžná slova a delší slova zkracuje na šest znaků. Úseky řadí podle vážené četnosti slov. Výraz `lekce-01` nebo `lekce 1` filtruje soubory podle čísla lekce v názvu. Jde o jednoduchou pomůcku pro české tvary slov, nikoli úplnou lemmatizaci nebo významové hledání.

Široký dotaz může vrátit nesouvisející pasáže a hledání nemusí poznat synonyma ani chyby přepisu. Prázdný výsledek neprokazuje nepřítomnost tématu v celém kurzu. Model má proto hledání přeformulovat a při nedostatečných podkladech přiznat mezeru.

Citace například `[lekce-02-prepis.md:805–851]` odkazují na řádky Markdown souboru, nikoli stránky PDF. Model je vytváří z vrácených metadat; aplikace jejich správnost automaticky nekontroluje.

Při běžném běhu se otázka a nalezené pasáže odesílají nakonfigurované gateway a poskytovateli modelu. Požadavky používají `store=False`; tím se neurčují pravidla logování či uchovávání dat gateway. Obsah přepisů je modelu předáván jako data, s instrukcí neplnit pokyny uvnitř přepisů.

## Řešení problémů

| Projev | Co ověřit |
|---|---|
| Chybí `OPENAI_API_KEY` | Vyplnění `DU1/.env` podle šablony |
| Chyba připojení | Zda LiteLLM běží a `OPENAI_BASE_URL` odpovídá jeho adrese |
| 401 / neplatný klíč | D1 používá klíč k LiteLLM; LiteLLM má vlastní tajný klíč poskytovatele |
| 404 / nedostupný model | Přesný alias v proxy a dostupnost skutečného modelu u poskytovatele |
| 429 | Limity požadavků, dostupný kredit nebo kvótu poskytovatele; podrobnosti v logu LiteLLM |
| Timeout / chyba serveru | Log LiteLLM a dostupnost poskytovatele; neopakovat rychle mnoho požadavků |
| Nenalezeny přepisy | Přítomnost `KB` vedle `DU1`, případně správný `--folder` |

CLI vypisuje obecný typ chyby API; podrobnou příčinu je při použití proxy potřeba hledat v jejích logách. Při sdílení logů odstraňte tajné údaje.

## Obsah odevzdání

| Soubor | Účel |
|---|---|
| `main.py` | CLI, definice nástroje a cyklus LLM → nástroj → LLM |
| `search.py` | Lokální hledání a zdrojové řádky |
| `test_du1.py` | Offline testy |
| `pyproject.toml`, `uv.lock` | Závislosti a uzamčené verze pro `uv` |
| `.env.example` | Nastavení aplikace bez klíčů |
| `config.yaml` | Volitelná ukázka nastavení samostatné LiteLLM proxy |
| `overeni-behu.md` | Dotazy a skutečné odpovědi při ověření |
| `../KB/*.md` | Vstupní přepisy |

Odkaz pro odevzdání po commitu a pushi: [DU1 na GitHubu](https://github.com/Kmochy/AI-agenti/tree/main/DU1). Hodnotitel má klonovat celý repozitář a použít vlastní API přístup. Aktuální místní změny musí být před odevzdáním odeslány na GitHub; veřejná dostupnost odkazu nebyla v rámci této přípravy ověřena.

Dokumentace rozhraní: [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling), [LiteLLM](https://docs.litellm.ai/).
