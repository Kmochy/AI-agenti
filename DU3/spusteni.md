# Spuštění studijního asistenta

Každé spuštění začíná jedinou českou otázkou a prázdnou historií. LangChain spustí vlastní [MCP server](server.py) jako podproces přes stdio a načte oba jeho nástroje. Po první rešerši model dostane historii ke kontrole a podle potřeby si dočte další promluvy. Pro běh potřebuje podporu volání nástrojů a strukturovaného výstupu JSON Schema.

Záměr asistent určí ze samotné otázky. Pokud se student ptá na situaci, kterou účastník kurzu řešil doplňující otázkou, model označí otázku a odpověď. Aplikace v témže souvisle načteném úseku dohledá předchozí vyjádření odpovídajícího mluvčího. Společný pokyn aplikace ocituje doslova. Z navazující otázky a odpovědi model vysvětlí, co lektor původně doporučil a jaká podmínka platí pro studentův případ. Když model v prověřeném výkladu nenajde požadovaný údaj, aplikace k pojmenování mezery připojí rozsah skutečného volání `read_context`.

U srovnání model pro každou variantu vysvětlí provedení, zpracování vstupu, odpověď uživateli a podobu odevzdávaného výstupu. K názvu výstupu aplikace připojí doslovné znění vybraného pokynu k předání. U srovnání a běžných vysvětlení dostane model sestavené odstavce s jejich účelem a citovanými řádky k další věcné kontrole. Vidí i dvě sousední promluvy na každé straně, pokud pocházejí ze souvislého čtení. Jména mluvčích, lekce i časy přebírá aplikace z řádků vrácených serverem.

## 1. Připrav prostředí

Příkazy pro PowerShell spusť z kořene repozitáře. Potřebuješ Python (ověřeno s 3.13), PostgreSQL s přepisy a OpenAI-kompatibilní rozhraní modelu podporujícího volání nástrojů. V tomto projektu lze použít LiteLLM z DÚ1.

```powershell
$pracovni = Join-Path $env:USERPROFILE 'CodexScratch/du3-studium'
New-Item -ItemType Directory -Force $pracovni | Out-Null
$env:PIP_CACHE_DIR = Join-Path $pracovni 'pip-cache'
$env:TEMP = $pracovni
$env:TMP = $pracovni
python -m venv "$pracovni/venv"
$py = "$pracovni/venv/Scripts/python.exe"
& $py -m pip install -r DU3/requirements.txt
```

Na Linuxu a macOS je interpret vytvořeného prostředí v `venv/bin/python`. Cesty ke skriptům a konfiguračním souborům si aplikace odvodí také při spuštění z jiné složky.

## 2. Připoj přepisy

Pokud už máš databázi z DÚ2, použij její adresu dostupnou z procesu Pythonu. Pro kontejner s publikovaným portem je to z hostitele obvykle `127.0.0.1` a publikovaný port. Model dostává jen výsledky nástrojů.

Pro novou instalaci použij klienta PostgreSQL 16.15 nebo novějšího a účet s právem založit databázi. Následující příkazy předpokládají nastavené připojení administrátora v prostředí PostgreSQL. Vytvoří samostatnou databázi. Pokud název už existuje, vyber jiný volný název.

```powershell
createdb du3_studium
if ($LASTEXITCODE -eq 0) {
    psql -X -v ON_ERROR_STOP=1 --single-transaction -d du3_studium -f DU2/du2_prepisy.sql
}
```

Přístup aplikaci můžeš přidělit vlastní rolí. V nové databázi otevři `psql -d du3_studium` a použij následující příkazy. Heslo zadáš až na výzvu klienta.

```sql
CREATE ROLE du3_reader LOGIN;
\password du3_reader
GRANT CONNECT ON DATABASE du3_studium TO du3_reader;
GRANT USAGE ON SCHEMA public TO du3_reader;
GRANT SELECT ON public.prepisy TO du3_reader;
```

Kontrolní dotaz ukáže počty řádků v jednotlivých lekcích. Rozsah a otisk ověřených dat uvádí [report](overeni-behu.md).

```sql
SELECT lekce, count(*) FROM public.prepisy GROUP BY lekce ORDER BY lekce;
```

## 3. Nastav model a databázi

Zkopíruj [vzor](.env.example) jako `DU3/.env` a nastav `DATABASE_URL` na skutečný přístup. Pro připojení s heslem je tvar `postgresql://uzivatel:heslo@host:port/databaze`; zvláštní znaky v uživateli a hesle kóduj pro URL. Připojení lze rovněž nastavit proměnnou prostředí.

Agent automaticky načítá `OPENAI_BASE_URL`, `OPENAI_MODEL` a `OPENAI_API_KEY` z `DU1/.env`. Při samostatném nasazení odkomentuj tyto položky ve vlastním `DU3/.env` a doplň je. U LiteLLM použij klíč aplikace pro přístup k proxy a alias vystavený proxy. Přednost mají proměnné prostředí, potom DÚ3 a nakonec DÚ1.

## 4. Polož otázku

```powershell
& $py -B DU3/agent.py "Kdo se v deváté lekci kolem času 03:09:00 ptal na vlastní server a kdo formuloval podmínku pro jeho odevzdání?"
```

Volitelný přepínač `--trace "$pracovni/ukazka.json"` uloží otázku, model, odpověď, názvy nástrojů, přesné argumenty, stav a vrácené promluvy. Stopa může obsahovat jména z přepisu. V reportu je příklad bez přístupových údajů a bez údajů o tazateli.

Samotný server lze spustit příkazem `python -B DU3/server.py` z prostředí s nainstalovanými závislostmi. Čeká na MCP klienta na standardním vstupu. Agent jej spouští automaticky stejným interpretem. Pro jiný MCP klient lze použít například tuto konfiguraci po úpravě absolutních cest. Server si načte připojení z přilehlého souboru `.env`.

```json
{
  "mcpServers": {
    "prepisy": {
      "command": "/absolutni/cesta/venv/bin/python",
      "args": ["-B", "/absolutni/cesta/DU3/server.py"]
    }
  }
}
```

## Jak fungují nástroje

U dotazů zmiňujících zadání, úkol nebo zkratku DÚ s číslem provede klient nejprve orientační hledání výrazů „domácí úkol“ a „domácím úkol“. K první shodě v každé nalezené lekci načte minutu před shodou a sedm minut po ní. Časy i čísla lekcí tak určuje aktuální obsah PostgreSQL. Poté model pokračuje ve vlastním hledání podle studentské otázky. Stopa rozlišuje tato úvodní volání (`origin: orientace`) od voleb modelu (`origin: model`).

- `search_passages(vyrazy, lekce?)` vyhodnocuje doslovnou shodu částí slov bez ohledu na velikost písmen. Zohlední vzácnost výrazů a text dvou předchozích i dvou následujících řádků. Z jednoho 18sekundového úseku vrátí jednu shodu, do výběru přednostně zahrne zástupce různých lekcí a až 18 výsledků seřadí podle skóre. Každý výsledek má vlastní čas, autora a zdroj.
- `read_context(lekce, cas_od, cas_do)` vrací všechny řádky překrývající uzavřený interval včetně hraničních promluv. Osmiminutové omezení na jedno volání chrání kontextové okno modelu. Delší výklad lze číst po částech.

Server vytvoří pro každé volání transakci pouze pro čtení a použije parametrizovaný SQL dotaz nad `public.prepisy`. Úspěšné vyhledání kandidáta ještě nedokládá celý závěr. Pro kontrolu mluvčího a navazujících podmínek slouží souvislé čtení.

## Jak zopakovat deset případů

Následující příklad pošle agentovi výhradně sloupec s otázkou. Všechny klíče, názvy případů a hodnocení zůstávají na straně hodnotitele. Každé volání vytvoří nový proces agenta i serveru. Po skončení porovnej skutečné odpovědi a vrácené pasáže se třemi kritérii v [zadání](README.md).

```powershell
$otazky = @(Get-Content -Encoding utf8 DU3/README.md |
    Where-Object { $_ -match '^\| \d+ \|' } |
    ForEach-Object { ($_ -split '\|')[2].Trim() })
if ($otazky.Count -ne 10) { throw 'Očekáváno deset otázek.' }
for ($i = 0; $i -lt $otazky.Count; $i++) {
    $stopa = Join-Path $pracovni ('otazka-{0:00}.json' -f ($i + 1))
    & $py -B DU3/agent.py $otazky[$i] --trace $stopa
    if ($LASTEXITCODE -ne 0) { throw "Případ $($i + 1) nedoběhl." }
}
```
