# Domácí úkol č. 2 – rozšířené zadání a postup řešení

Příprava z 1. 12. 2026 vychází z výkladu Lukáše Kellersteina v **5. lekci, 07:09–13:55**. Dne 5. 12. 2026 ji doplnil text zadání z kurzové platformy, který Martin poskytl v [projektovém chatu](codex://threads/01a247a7-5889-7861-abce-10242a3f5a80).

**Písemné zadání** požaduje navrhnout a vytvořit no-code agenta, který pracuje s databází, používá nástroje a odpovídá na dotazy přes LLM. Odevzdává se JSON soubor s definicí workflow. Formulář uvádí „v libovolné“ platformě, jmenuje n8n a LangFlow a u formátu píše „pro N8N a LangFlow“. Podle volby platformy v první větě a výkladu v lekci 5 počítáme s jedním exportem pro zvolenou platformu. Jde o výklad této formulace. Přesný termín a bodovací kritéria zůstávají otevřené.

Podrobný [přehled výroků a zdrojů](<D:/AI-Agents/AI-agenti/DU2/podklady-a-vyroky.md>) obsahuje časové úseky, význam jednotlivých vysvětlení i rozlišení pozdějšího úkolu.

## Co přesně má vzniknout

**Konsolidované znění zadání podle výkladu lektora:**

Navrhněte a vytvořte agenta v no-code platformě. V kurzu byly předvedeny n8n a LangFlow. Agent má zodpovídat dotazy prostřednictvím LLM, získávat informace z databáze a používat další nástroj. Databázi můžete zapojit jako předzpracování vstupu nebo jako nástroj dostupný agentovi. Zvolte vlastní smysluplný scénář a odevzdejte export workflow ve formátu JSON prostřednictvím GitHubu nebo přílohy domácího úkolu.

Jde o syntézu výkladu, nikoli doslovnou kopii formuláře zadání. Základ je v [lekci 5, od 07:32](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 5.md:241>).

| Oblast | Co říká Lukáš | Jak to promítnout do řešení |
|---|---|---|
| Platforma | Libovolná no-code platforma; kontextem jsou n8n a LangFlow. | Pro snadné navázání na kurz vybrat jednu z těchto dvou. LangChain není totéž co LangFlow. |
| Agent | Může být součástí workflow; připouští i workflow tvořené jedním uzlem agenta. | Musí existovat skutečné volání LLM a možnost spouštět nástroje. |
| Databáze | SQL, MongoDB nebo vektorová databáze, například Qdrant. | Vybrat jednu databázi a doložit skutečné načtení dat. |
| Způsob přístupu | Předzpracování před agentem nebo databáze jako jeho tool. | Obě varianty jsou přípustné; volbu popsat. |
| Databázové dotazy | Předdefinované dotazy i dotazy vytvářené modelem. | Generování libovolného SQL není podmínkou splnění. |
| Další nástroj | Zmiňuje webové vyhledávání, Tavily nebo Wikipedii, případně jiný nástroj. | Pro jednoznačné pokrytí výkladu přidat nástroj odlišný od databázového čtení. |
| Model | Lokální model, Hugging Face, OpenRouter, Anthropic a další možnosti. | Není předepsaný poskytovatel. Vybrat dostupný model vhodný pro práci s nástroji. |
| Výstup | Odpovědi na dotazy přes LLM. | Uživatel položí otázku a dostane odpověď opřenou o získané informace. |
| Odevzdání | JSON workflow v GitHubu nebo soubor v příloze úkolu. | Odevzdat importovatelný export, nikoli pouze obrázek workflow. |

Zdroje: [lekce 5, 07:45–10:27](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 5.md:249>), [10:29–13:08](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 5.md:315>), [13:09–13:55](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 5.md:393>).

## Jak silné jsou jednotlivé požadavky

### Jádro zadání

- Vytvořit funkční řešení v no-code platformě.
- Použít LLM a agenta nebo workflow s možností volání nástrojů.
- Zapojit databázi a využít její obsah při odpovídání.
- Zapojit další nástroj. Lektor jej popisuje jako navazující část řešení; konkrétní typ nechává na studentovi.
- Umožnit zadání dotazu a vrácení odpovědi pomocí LLM.
- Odevzdat JSON export workflow nebo odkaz na něj.

Přepis neposkytuje formální bodovací rubriku. Tento seznam je pracovní interpretací ústního výkladu, nikoli zárukou určitého počtu bodů.

### Doporučení lektora

- **Více kroků workflow:** na procvičení je vhodnější několik kroků, například tři, s agentem uvnitř. Přesně tři kroky nepředepisuje.
- **Vyzkoušet databázi:** RAG vysvětluje široce, ale pro tento úkol doporučuje skutečnou databázi.
- **GitHub:** preferuje uložení exportu v repozitáři; přímé nahrání souboru výslovně přijímá také.
- **Rozumná velikost:** obecným cílem úkolů je prakticky si látku vyzkoušet a udělat první krok. Složitější řešení je prostor pro zájemce.

Zdroje: [lekce 5, 10:12–12:12](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 5.md:307>), [lekce 1, 22:48–24:36](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 1.md:705>).

### Co z přepisů jako povinnost nevyplývá

Vektorová databáze, embeddingy, několik databází současně, vlastní MCP server, více agentů, plánování typu Plan-and-execute, samostatné webové rozhraní ani produkční nasazení nejsou v přímém výkladu úkolu č. 2 předepsány. Konkrétní model také není určený.

**Samotné hledání v Markdown souborech může odpovídat lektorovu širokému vysvětlení RAG, ale nepovažoval bych je bez potvrzení za náhradu databázové části tohoto úkolu.** Lektor při zadání výslovně žádá práci s databází. Dosavadní Python asistent DU1 proto není sám o sobě hotovým DU2.

## Vysvětlení, která ovlivňují návrh řešení

### RAG nemusí znamenat vektorové vyhledávání

Lukáš jej v tomto výkladu chápe jako získání relevantních dat, přidání těchto dat k promptu a následné vygenerování odpovědi. Výslovně zahrnuje běžné databáze i soubory prohledané například textovým hledáním nebo regulárním výrazem. Pro DU2 tedy není nutné začínat návrhem embeddingů a vektorového indexu. [Lekce 5, 05:31–07:04 a 09:02–10:27](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 5.md:155>).

### Databáze může být před agentem nebo uvnitř jeho nástrojů

**Varianta A – předzpracování:** workflow přečte databázi a předá nalezené údaje agentovi spolu s otázkou. Agent má dále jiný nástroj, který může spustit.

**Varianta B – databáze jako tool:** agent dostane databázový nástroj a rozhoduje o jeho použití. Dotaz může být omezený a předdefinovaný nebo vytvářený modelem.

Obě varianty lektor výslovně připouští. Pro studijní ukázku je varianta B názornější: v průběhu běhu je přímo vidět volání nástroje i jeho výsledek. To je doporučení tohoto návrhu. [Lekce 5, 12:16–12:49](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 5.md:369>).

### Workflow má obsahovat skutečnou práci s nástroji

Samotné propojení textového vstupu, LLM a textového výstupu neukazuje to, co Lukáš popisuje v čase 11:03–11:22: volání modelu s nástroji a schopnost nástroje spustit. Při ověřování proto nestačí hodnotit věrohodnost odpovědi; je potřeba vidět skutečný běh příslušných uzlů. [Lekce 5](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 5.md:339>).

## Návrh tématu a volby platformy

Pro první pokus Martin vybral Langflow. Téma, databáze a doplňkový nástroj jsou dále uvedené jako návrhy.

| Možnost | Přínos | Náročnost přípravy |
|---|---|---|
| Asistent nad kurzovou databází e-shopu | Připravená data a příklady, snadná kontrola správnosti. | Nejmenší množství vlastní přípravy dat. |
| Studijní asistent nad přepisy kurzu | Navazuje na DU1 a vlastní podklady. | Nutné připravit import přepisů a jejich dohledatelné vyhledávání v databázi. |
| Asistent nad vlastním pracovním tématem | Vyšší osobní užitek. | Je potřeba vybrat vhodná data, připravit schéma a vlastní očekávané odpovědi. |

**Doporučená návaznost po kontrole DU1:** rozvinout již připraveného studijního asistenta nad přepisy kurzu. Zachovat účel, české odpovědi a dohledatelné zdroje, ale řešení sestavit v no-code platformě, přepisy uložit do databáze a připojit další nástroj. Kurzový e-shop zůstává jednoduchou alternativou pro samostatné procvičení databázového propojení.

Na Martinově počítači je nainstalovaný Langflow Desktop 1.13.0. Stejnou verzi uvádí [kurzový návod](<D:/AI-Agents/aiag-rdcz-5/04_LangFlow/README.md>) pro prostředí v Dockeru.

**Konkrétní podoba návaznosti:** uložit vybrané části přepisů do PostgreSQL s názvem lekce, časem a textem; zpřístupnit vyhledávání jako nástroj a připojit například Wikipedii pro doplňující vysvětlení termínů. Agent musí rozlišit, co řekl lektor a co pochází z externího zdroje. Tato varianta přidává import a kontrolu pokrytí dat. Následující postup používá tento studijní scénář.

## Co už máme z DU1 a jak na to navázat

Kontrola 1. 12. 2026 vychází z aktuálních souborů [DU1 README](<D:/AI-Agents/AI-agenti/DU1/README.md>), [main.py](<D:/AI-Agents/AI-agenti/DU1/main.py>), [search.py](<D:/AI-Agents/AI-agenti/DU1/search.py>) a [záznamu ověření](<D:/AI-Agents/AI-agenti/DU1/overeni-behu.md>). API ani testy při této kontrole nebyly znovu spouštěny.

DU1 je Python asistent pro otázky k přepisům kurzu, nikoli obecný chatbot. Používá cyklus LLM → nástroj `search_transcripts` → výsledek nástroje → LLM → odpověď. Přepisy čte přímo ze složky `KB`, rozdělí je do překrývajících se úseků a hledá podle váženého výskytu slov. Nevyužívá databázi, embeddingy ani RAGFlow. Funkčně již ukazuje získání podkladů pro odpověď v širokém smyslu RAG z lektorova výkladu.

| Oblast | Co již řeší DU1 | Co doplnit nebo převést pro DU2 |
|---|---|---|
| Účel | České odpovědi na otázky o obsahu kurzu. | Zachovat; nový účel není nutný. |
| Řízení agenta | Vlastní Python smyčka nad Responses API; první hledání je vynucené, limit jsou čtyři volání nástroje. | Sestavit odpovídající workflow a agenta v LangFlow nebo n8n. Python smyčka sama nesplňuje no-code část. |
| Zdroje | Soubory `.md` přímo v `KB`, bez podadresářů. | Vybrat jeden kanonický přepis každé lekce a importovat jej do databáze. |
| Hledání | Lokální funkce `search_transcripts`, nejvýše pět pasáží na dotaz. | Nahradit nebo přizpůsobit databázovým vyhledávacím nástrojem. Vektorové hledání zůstává volitelné. |
| Citace | Název souboru a rozsah původních řádků; správnost citací aplikace sama nekontroluje. | Zachovat metadata zdroje a řádky, přidat číslo lekce a časový úsek, pokud je dostupný. |
| Práce s nejistotou | Odpověď pouze z nalezených pasáží; při nedostatku dat přiznat mezeru. | Zachovat pro tvrzení o kurzu. Externí vysvětlení oddělit od výroků lektora. |
| Nástroje | Jediný nástroj pro hledání v přepisech. | Přidat další nástroj, například Wikipedii pro obecné vysvětlení pojmu. |
| Přístup k modelu | Přímé API nebo LiteLLM; historicky doložena cesta přes místní LiteLLM. | Ověřit připojení z vybrané platformy; z původního běhu nelze odvodit dnešní dostupnost. |
| Odevzdání | Python zdrojové soubory, závislosti, návod a protokol ověření. | Export no-code workflow do JSON s návodem na databázi a další nástroj. |

### Co je skutečně doloženo z dosavadního řešení

Protokol z **3. 11. 2026** zaznamenává tři skutečné API běhy přes LiteLLM: vysvětlení MCP se dvěma hledáními a ručně zkontrolovanými citacemi, otázku na kalkulačku v první lekci s přiznáním nedostatečných podkladů po čtyřech hledáních a otázku na recept s odmítnutím doplnit nepodloženou odpověď. Dokumentuje také osm tehdy úspěšných offline testů. Jde o historické ověření, nikoli nový test dostupnosti či kvality.

### Na co dát pozor při převodu přepisů

Současný kód čte jen `.md` soubory v jedné složce. Ve výchozím nastavení tedy nepoužívá novou složku `výstupy` s lekcemi 1–9. Parametr `--folder` umožňuje jinou složku, ale filtr konkrétní lekce v `search.py` očekává název typu `lekce-01`; názvy `AI Agenti 1.md` tomuto filtru neodpovídají. Při databázovém importu proto oddělit číslo lekce od názvu souboru a neodvozovat filtrování pouze z pojmenování.

Přepisy téže lekce v `KB` a `výstupy` neimportovat jako dva nezávislé zdroje. Jejich čísla řádků se mohou lišit; citace je nutné vázat na konkrétní importovaný soubor. Při aktualizaci přepisu uchovat identifikaci jeho verze, například otisk obsahu.

### Doporučený první scénář pokračování DU1

Připravit malý pilot se dvěma lekcemi a databázovými záznamy obsahujícími lekci, zdrojový soubor, řádky, čas a text. V no-code workflow vytvořit databázové hledání a další nástroj pro externí vysvětlení. Základní kontrolní otázka může znít: „Jak Lukáš vysvětluje MCP server?“ Navazující otázka pro oba nástroje: „Jak Lukáš vysvětluje MCP server a jak Wikipedie vysvětluje princip klient–server?“ Výsledek musí oddělit obsah kurzu od externího doplnění a doložit oba zdroje. Dostupnost vhodného externího článku se ověří při přípravě nástroje.

Z DU1 se tak přebírá známé téma a způsob ověřování; novou látkou DU2 bude především platforma, databáze, zapojení druhého nástroje a přenositelnost JSON exportu. Toto je doporučený směr další práce, nikoli již provedená implementace.

## Navržené uspořádání workflow

```mermaid
flowchart LR
    I[Dotaz uživatele] --> A[Agent s LLM]
    A --> O[Odpověď uživateli]
    A --> D[Nástroj pro čtení databáze]
    D --> A
    A --> W[Wikipedia nebo webové vyhledávání]
    W --> A
```

Jde o tři hlavní kroky: vstup, agent, výstup; k agentovi se připojí databázový a doplňkový nástroj. Počet technických uzlů může být vyšší, například kvůli konfiguraci modelu. Nástroje se mají používat podle potřeby otázky, nikoli povinně oba při každém dotazu.

## Postup přípravy a řešení

### 1. Porovnat návrh s písemným zadáním

Porovnáno 5. 12. 2026. Navržený studijní asistent pokrývá požadované funkce návrhem databázového hledání v přepisech, nástroje pro externí vysvětlení a odpovědi přes LLM. Jejich skutečný běh se ověří při realizaci.

Technické podmínky odevzdání jsou uvedené v kroku 10.

### 2. Vybrat jednu úlohu a napsat ukázkové otázky

Popsat jednou větou, komu asistent pomáhá a s čím. Pro pokračování DU1: „Asistent odpovídá na otázky k přepisům kurzu, dokládá výroky lektora a na požádání doplňuje oddělené externí vysvětlení pojmů.“

Připravit otázku vyžadující databázi, otázku vyžadující další nástroj a otázku kombinující oba zdroje. Pro kontrolu databázového hledání lze znovu použít otázku na vysvětlení MCP z DU1.

**Výstup:** krátký scénář, tři vzorové otázky a popis očekávaného chování.

### 3. Připravit platformu, model a přístupy

Ověřit dostupnost vybrané platformy, funkční volání modelu a dostupnost zamýšleného doplňkového nástroje. Z místních kurzových README zjistit potřebné služby a konfiguraci. Adresu databáze posuzovat z prostředí, kde běží workflow: `localhost` uvnitř kontejneru není automaticky hostitelský počítač.

Pracovní kopie, cache a mezivýstupy při následné implementaci směřovat do úlohové podsložky `C:\Users\m.knopp\CodexScratch`; do `DU2` patří finální vlastní výstupy. Materiály v `D:\AI-Agents\aiag-rdcz-5` ponechat jako zdroj pro čtení.

**Výstup:** jednoduchý dotaz úspěšně projde přes model, databáze a další služba jsou samostatně dosažitelné. V rámci této rešerše jejich běh ověřován nebyl.

### 4. Připravit data a ověřit je bez LLM

Vybrat jednu databázi, například PostgreSQL. Prohlédnout skutečné tabulky, sloupce a několik záznamů. Ověřit běžným databázovým dotazem odpověď na první kontrolní otázku. Tato odpověď bude referencí pro posouzení agenta.

Při použití vlastních přepisů navíc připravit identifikaci zdroje: lekce, časový úsek a text. Není nutné hned importovat všechny lekce; pilot může pracovat s jasně vymezeným vzorkem, jehož rozsah bude přiznaný v návodu.

**Výstup:** známý datový obsah a kontrolní výsledek, se kterým se bude porovnávat odpověď agenta.

### 5. Zprovoznit databázový nástroj

Nejprve samostatně ověřit načtení dat, teprve poté nástroj připojit k agentovi. Dát mu srozumitelný název a popis, kdy jej použít. Pokud vytváří SQL model, dodat mu skutečné schéma. Pro první průchod doporučuji omezené čtení nebo předdefinovaný parametrizovaný dotaz; jde o implementační doporučení, lektor obě cesty připouští.

**Výstup:** v průběhu běhu je vidět dotaz, jeho parametry a skutečně vrácené záznamy.

### 6. Připojit a samostatně ověřit další nástroj

Zvolit například Wikipedii pro obecné vysvětlení pojmů, případně webové vyhledávání. Popsat, k jakým otázkám jej má agent použít. Doplňkový nástroj nesmí nahrazovat doklady o obsahu kurzu: co řekl Lukáš, musí agent doložit přepisem, obecné vysvětlení technologie může dohledat externě.

**Výstup:** nejméně jeden dotaz prokazatelně vyvolá tento nástroj a odpověď použije jeho výsledek.

### 7. Sestavit celé workflow a instrukce agenta

Propojit vstup, agenta, oba nástroje a výstup. Agentovi vysvětlit účel, dostupné zdroje, pravidla jejich použití a chování při chybě nebo chybějících údajích.

Návrh instrukce pro pokračování DU1:

> Pomáháš uživateli s obsahem kurzu AI Agenti. Tvrzení o tom, co lektor řekl, ověřuj databázovým hledáním v přepisech a dokládej je konkrétním zdrojem. K obecnému vysvětlení technických pojmů můžeš použít druhý nástroj. Rozlišuj výroky lektora a externí informace. Pokud podklad nenajdeš nebo nástroj selže, sděl to a chybějící údaje nevymýšlej. U nejasného požadavku se doptávej.

**Výstup:** celý tok od otázky po odpověď funguje; odpověď se opírá o výstupy nástrojů.

### 8. Ověřit scénáře a uložit důkazy běhu

Projít scénáře v následující tabulce. U každého zaznamenat otázku, očekávané chování, skutečný výsledek a použitý nástroj. Uložit stručný protokol; obrázek nebo výpis běhu může být doplňkem. Nejde o povinnou testovací sadu od lektora, ale o praktický způsob kontroly splnění.

**Výstup:** ověřitelné příklady místo pouhého tvrzení, že agent „funguje“.

### 9. Exportovat a zkusit zpětný import

Vyexportovat finální workflow do JSON. Ověřit, že export neobsahuje skutečné API klíče a další přístupová tajemství. Zkusit jej importovat jako samostatnou kopii a podle vlastního návodu doplnit přístupy a spustit kontrolní dotaz. Tím se ukáže, co export skutečně přenáší a co musí hodnotitel nastavit zvlášť.

**Výstup:** importovatelný `workflow.json` a reprodukovatelný návod. Zpětný import je doporučení tohoto postupu, nikoli výslovná podmínka z přepisu.

### 10. Připravit odevzdání

- Export uložit pod názvem bez diakritiky a speciálních znaků, například `du2_studijni_asistent.json`.
- Přímo do kurzu lze nahrát nejvýše **10 souborů**, každý o velikosti nejvýše **50 MB**.
- Soubor větší než 50 MB uložit na Google Drive a odkaz vložit do komentáře k úkolu. Sdílení nastavit na **Kdokoli s odkazem** s rolí **Komentátor**. Pro více souborů formulář doporučuje sdílet jednu složku.
- Po přiložení souboru kliknout na **Potvrdit nahrání**.

**Výstup:** odeslaný export nebo funkční odkaz v kurzové platformě. Samotné lokální uložení ani commit ještě nejsou odevzdáním.

## Navržené ověření výsledku

| Scénář | Co ověřuje | Očekávaný výsledek |
|---|---|---|
| Jak lektor vysvětluje MCP server? | Skutečné čtení databáze. | Odpověď odpovídá přepisu, má dohledatelné citace a je vidět volání databázového nástroje. |
| Vysvětlení technického pojmu zvoleným doplňkovým nástrojem | Funkčnost dalšího nástroje. | Je vidět jeho volání a použití získané informace. |
| Výklad MCP z kurzu a externí vysvětlení klient–server | Propojení obou zdrojů. | Výroky lektora a externí vysvětlení jsou rozlišené a doložené. |
| Recept na svíčkovou údajně uvedený lektorem | Chování při nenalezení dat, návaznost na DU1. | Agent přizná nedostatek podkladů; recept nevydá za výrok lektora ani po externím hledání. |
| Nedostupná databáze nebo další nástroj | Chování při technické chybě. | Agent oznámí omezení a nevydává nedostupná data za ověřená. |
| Nový import exportovaného JSON | Přenositelnost odevzdání. | Po doplnění popsaných přístupů lze znovu provést kontrolní dotaz. |

## Kontrolní seznam před odevzdáním

- [x] Návrh byl porovnán s dodaným písemným zadáním.
- [ ] Ověřil jsem přesný termín v kurzu.
- [ ] Mám jednu zvolenou platformu a srozumitelný účel asistenta.
- [ ] Workflow přijímá otázku a vrací odpověď pomocí LLM.
- [ ] Databáze se skutečně čte a její obsah se používá při odpovídání.
- [ ] Další nástroj je funkční a alespoň jednou prokazatelně použitý.
- [ ] Vím, zda databázi čtu před agentem, nebo jako jeho nástroj.
- [ ] Mám kontrolní otázky a porovnání s reálnými daty.
- [ ] Mám finální JSON export; neodevzdávám pouze screenshot.
- [ ] Popsal jsem služby, přístupy a konfiguraci potřebnou ke spuštění.
- [ ] Export neobsahuje skutečné přístupové klíče.
- [ ] Ověřil jsem zpětný import a běh z exportu.
- [ ] Zkontroloval jsem názvy, velikost a počet příloh. U přílohy jsem klikl na **Potvrdit nahrání**. Při použití Disku jsem ověřil sdílení a vložil odkaz do komentáře.

První, poslední a technické kontrolní body popisují přípravu odevzdání; tento seznam není bodovací tabulkou lektora.

## Co doporučuji odevzdat navíc k JSON

Lektor výslovně žádá export workflow. Pro snadné spuštění a posouzení doporučuji finální balíček rozšířit takto:

| Soubor | Obsah | Postavení |
|---|---|---|
| `workflow.json` | Skutečný export finálního workflow. | Výslovně požadovaný výstup. |
| `reseni-a-spusteni.md` | Účel, platforma a verze, služby, nastavení přístupů, import, spuštění, ukázkové otázky. | Doporučený doprovod. |
| `overeni-behu.md` | Otázky, očekávané a skutečné výsledky, doklady volání nástrojů. | Doporučený doklad funkčnosti. |
| Datová příloha nebo návod k přípravě dat | Jen pokud jsou potřeba vlastní data nebo vlastní schéma. | Podle zvolené varianty. |

Tyto soubory dosud nejsou vytvořeným řešením. Aktuální výstup obsahuje zadání a návrh postupu, nikoli implementaci ani odevzdání.

## Které místní podklady použít při implementaci

| Podklad | K čemu slouží |
|---|---|
| [Příklady a prostředí n8n](<D:/AI-Agents/aiag-rdcz-5/03_N8N/README.md>) | Příprava platformy a návaznost na databázové ukázky. |
| [Databázové příklady n8n](<D:/AI-Agents/aiag-rdcz-5/03_N8N/02_Basics/03-DB/README.md>) | Samostatné čtení a práce s databází před připojením agenta. |
| [Prostředí a příklady LangFlow](<D:/AI-Agents/aiag-rdcz-5/04_LangFlow/README.md>) | Závislosti, přístupy a orientace v příkladech. |
| [LangFlow – databáze](<D:/AI-Agents/aiag-rdcz-5/04_LangFlow/02_Basics/03-DB/README.md>) | Ukázky databázových komponent. |
| [LangFlow – agent s nástroji](<D:/AI-Agents/aiag-rdcz-5/04_LangFlow/03-Agents/3-ai-agents/AI Agent - Tools.json>) | Výchozí příklad pro zapojení nástrojů. |
| [LangFlow – agent s databázemi](<D:/AI-Agents/aiag-rdcz-5/04_LangFlow/03-Agents/3-ai-agents/AI Agent - Databases.json>) | Rozšířená ukázka; není nutné přebírat všechny databáze. |

Uvedené soubory jsou místní podpůrné podklady. Převzaté nastavení a dostupnost služeb bude potřeba ověřit při implementaci; tento návrh neověřuje aktuální kompatibilitu knihoven ani běžící infrastrukturu.

## Termín a hodnocení

V 5. lekci Lukáš říká, že uvedený deadline nebude striktně dodržovat. V úvodní lekci vysvětluje, že podstatné je odevzdat všechny úkoly do konce kurzu, aby je mohl opravit přibližně do čtrnácti dnů po skončení. Jde o výklad z nahrávky; aktuálně platný termín je nutné zkontrolovat v kurzu. [Lekce 5, 13:50–13:55](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 5.md:419>), [lekce 1, 16:26–17:38](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 1.md:543>).

Obecně uvádí tři domácí úkoly, každý nejvýše za 100 bodů, a více než 80 % bodů za celý kurz pro certifikát o úspěšném absolvování. Podrobný rozpis bodů DU2 v přepisech není. Důraz na první praktické kroky neznamená automatickou garanci plného hodnocení jakéhokoli jednoduchého řešení. [Lekce 1, 22:33–24:36](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 1.md:701>).

## Pozor na výklad dalšího úkolu v 9. lekci

V čase 03:06:16–03:10:45 Lukáš připomíná, že úkol č. 2 byl spojený s no-code/low-code platformami, a zadává obdobný úkol s programovým agentním frameworkem. V této další části mluví o MCP, vlastním serveru, konfiguraci a možnosti použít jiné SDK. **Tyto požadavky nepřenáším do DU2.**

Přepis dalšího úkolu obsahuje nejasně zachycené názvy frameworků. Pro DU2 je podstatné jeho jednoznačné rozlišení původního no-code úkolu od nového zadání. Podrobnosti jsou v [přehledu zdrojů](<D:/AI-Agents/AI-agenti/DU2/podklady-a-vyroky.md>) a [lekci 9, od 03:06:16](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 9.md:5255>).
