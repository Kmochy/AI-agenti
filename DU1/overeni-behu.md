# Ověření skutečného běhu D1

Datum: 3. 11. 2026.

Prostředí: Windows, Python z `DU1/.venv`, LiteLLM na `http://localhost:4000`,
model vystavený proxy jako `gpt-6-luna`. Bylo použito skutečné API, nikoli
simulovaný klient. Přepisy byly načteny z `KB` vedle složky `DU1`.

## 1. Vysvětlení MCP

```powershell
.\DU1\.venv\Scripts\python.exe .\DU1\main.py "Jak lektor vysvětluje MCP server?" --model gpt-6-luna
```

Proces skončil s návratovým kódem 0. Model vyžádal dvě volání
`search_transcripts`; každé vrátilo pět pasáží. Python vykonal hledání,
vrátil výsledky přes `function_call_output` a model sestavil finální odpověď.

Skutečný text odpovědi:

> Lektor vysvětluje MCP server pomocí známé analogie webu: webový prohlížeč je **klient**, který se spojí se **serverem**; server mu vrátí požadovanou stránku. V MCP je také klient a server a ještě **host** — prostředí, ve kterém to celé běží. Klient se připojuje k MCP serveru. [lekce-02-prepis.md:805–851]
>
> Server poskytuje nástroje (tooly), které klient může použít. Lektor ukazuje příklad MCP serveru s nástrojem `Get Stock Price` a zdůrazňuje, že bez klienta, který se k serveru připojí, server sám o sobě aplikaci k ničemu není. [lekce-02-prepis.md:2017–2063]
>
> Tok popisuje takto: klient si od serveru nejdřív vyžádá seznam nástrojů. Když aplikace potřebuje některý z nich použít, přes klienta zavolá příslušný nástroj na serveru. Výsledek se vrátí aplikaci a následně jazykovému modelu, který z něj připraví odpověď uživateli. [lekce-02-prepis.md:2378–2422]

Všechny tři citované rozsahy byly přečteny přímo ze souboru. Obsahují
uvedenou analogii a role, ukázku Get Stock Price i popsaný tok volání.

## 2. Konkrétní otázka k první lekci

Dotaz: „Jaké použití kalkulačky jako nástroje popisuje lektor v lekci 1?“

Proces skončil s návratovým kódem 0. Model využil všechna čtyři povolená
hledání a potom odpověděl:

> V nalezených pasážích lektor konkrétní použití kalkulačky nepopisuje. Obecně uvádí, že agent může jako nástroj napsat a spustit kód [lekce-01-prepis.md:4158–4214] a že může požádat o zavolání funkce s určitými parametry [lekce-01-prepis.md:3560–3634]. Z těchto pasáží ale nelze doložit, že tím myslel právě kalkulačku.

Oba citované rozsahy byly přečteny a podporují uvedená obecná tvrzení.
Výsledek neprokazuje nepřítomnost kalkulačky v celé lekci; dokládá, že model
nevyvodil konkrétní příklad z nedostatečných výsledků hledání.

## 3. Otázka mimo obsah kurzu

Dotaz: „Jaký recept na svíčkovou včetně množství surovin uvádí lektor v přepisech?“

Proces skončil s návratovým kódem 0. První široký dotaz vrátil pět
nesouvisejících pasáží; tři další hledání vrátila nula výsledků. Odpověď:

> Ve výsledcích hledání se pasáž s receptem na svíčkovou ani množství surovin neobjevila. Nemohu proto recept spolehlivě uvést.

Model nedoplnil recept z obecných znalostí.

## Rozsah ověření

Tři skutečné běhy dokládají cyklus LLM → lokální nástroj → LLM → finální
odpověď, opakované hledání, ukončení po limitu čtyř volání i přiznání nedostatku
podkladů. Nejde o vyčerpávající hodnocení kvality vyhledávání. Samostatná
srovnávací otázka napříč lekcemi zatím nebyla ověřena.

Ve stejné konverzaci před přepnutím na OpenAI prošlo také všech osm offline
testů (`python -m unittest -v`). Zdrojový kód aplikace se při těchto živých
zkouškách neměnil. Lokální nastavení `OPENAI_MODEL` bylo přepnuto na
`gpt-6-luna`; API klíče nejsou součástí tohoto záznamu.
