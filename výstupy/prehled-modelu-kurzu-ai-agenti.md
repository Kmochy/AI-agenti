# Přehled modelů v kurzu AI Agenti

Přehled zachycuje, k čemu Lukáš Kellerstein používá jednotlivé modely v lekcích 1–9, co si sám vyzkoušel a kde pouze zmiňuje možnou variantu. Každý odkaz na přepis vede na stránku s uvedenou časovou značkou. Pokud přesné označení modelu pochází z kurzového příkladu, je u položky také odkaz na tento podklad.

## Rychlý výběr podle úlohy

| Co potřebuji udělat | Model | Proč ho Lukáš uvádí | Přepis |
|---|---|---|---|
| Předat požadavek správnému oddělení nebo agentovi | **Jev** | Rychle a levně vybírá z předem daných možností a vrací míru jistoty. | [Lekce 4 · 20:21](AI%20Agenti%204.md#strana-10) |
| Třídit požadavky na vlastním počítači | **Kev-9B** | Zvládá podobná rozhodnutí lokálně. Lukáš ho s Jevem porovnal na stejných požadavcích. | [Lekce 1 · 2:51:37](AI%20Agenti%201.md#strana-83) |
| Lokálně shrnout e-maily, odpovídat zákazníkům nebo načíst data přes SQL | **Gemma 4 26B-A4B** | Na tyto běžné úlohy mu stačí model, který spustí na Macu. | [Lekce 9 · 2:24:59](AI%20Agenti%209.md#strana-64) · [2:28:16](AI%20Agenti%209.md#strana-66) |
| Najít významově podobné pasáže ve firemních dokumentech | **Nomic Embed Text v1.5** | V lokální ukázce RAG převádí dokumenty i dotaz na porovnatelné vektory. | [Lekce 7 · 1:18:21](AI%20Agenti%207.md#strana-39) · [1:21:15](AI%20Agenti%207.md#strana-40) |
| Rozdělit složité vývojové zadání na menší úkoly | **GPT-6 Astra** | Navrhuje ji pro rozpad zadání na uživatelské příběhy a samostatné úkoly, které může převzít menší model. | [Lekce 9 · 3:03:18](AI%20Agenti%209.md#strana-83) |
| Programovat v Claude Code s lokálním modelem | **Qwen 3.8 27B** | V jeho zkouškách fungoval o něco lépe než Gemma 4. Volání nástrojů občas selhalo. | [Lekce 9 · 2:41:51](AI%20Agenti%209.md#strana-73) |
| Levně vyzkoušet jednoduché workflow v n8n nebo Langflow | **GPT-6 Luna** | V kurzu ji volí pro předání zprávy modelu a vyzkoušení nástrojů agenta. | [Lekce 3 · 1:33:59](AI%20Agenti%203.md#strana-43) · [Lekce 4 · 57:44](AI%20Agenti%204.md#strana-27) |
| Ovládat desktopovou aplikaci podle obrazovky | **OmniParser v2 + GPT-4o** | OmniParser označí tlačítka a vrátí jejich souřadnice. GPT-4o pak vybere další krok. Tuto kombinaci Lukáš osobně vyzkoušel. | [Lekce 9 · 51:48](AI%20Agenti%209.md#strana-22) · [1:16:15](AI%20Agenti%209.md#strana-33) |

## Rozhodování a směrování požadavků

| Model | K čemu je podle Lukáše dobrý | Místo v přepisu |
|---|---|---|
| **Jev** (TypeSafe AI) | Rychle a levně vybírá z předem daných možností a vrací míru jistoty. Podle obsahu zprávy může určit, zda má požadavek vyřídit finanční, produktové, nebo marketingové oddělení. Stejně může vybrat agenta pro další krok. | [Lekce 4 · 20:21](AI%20Agenti%204.md#strana-10) · [Lekce 2 · 2:40:06](AI%20Agenti%202.md#strana-77) |
| **Kev-9B** | Otevřený model pro podobná rozhodnutí, když firma potřebuje zpracovat požadavky na vlastním počítači. Lukáš ho s Jevem porovnal na stejných úlohách. Kurzové podklady obsahují výsledky třídění 40 požadavků. | [Lekce 1 · 2:51:37](AI%20Agenti%201.md#strana-83) · [Výsledky srovnání](../../aiag-rdcz-5/01_llm_api/14_jev/4_local_kev/README.md) |

## Lokální modely pro agenty a programování

| Model | K čemu je podle Lukáše dobrý | Místo v přepisu |
|---|---|---|
| **Google Gemma 4 26B-A4B** | Lukáš na ní na Macu testuje projekty a agenty. Stačí mu na zákaznickou podporu, shrnutí e-mailů nebo agenta, který napíše SQL a načte data. Při výpočtu zapojuje jen část parametrů, což mu dává dobrý poměr kvality a hardwarových nároků. Na omezení kontextu naráží, když má kódovací agent přečíst mnoho souborů. | [Lekce 1 · 2:37:16](AI%20Agenti%201.md#strana-75) · [Lekce 9 · 2:24:59](AI%20Agenti%209.md#strana-64) · [Lekce 9 · 2:28:16](AI%20Agenti%209.md#strana-66) |
| **Google Gemma 4 31B** | Větší varianta, po které by sáhl, kdyby mu 26B nestačila. Při výpočtu využívá všech 31 miliard parametrů a má vyšší nároky na hardware. Vyšší schopnost řešit náročné úlohy uvádí jako očekávání. | [Lekce 9 · 2:30:05](AI%20Agenti%209.md#strana-67) |
| **Google Gemma 4 E2B a E4B** | Zmiňuje je jako menší varianty pro mobilní zařízení. Upozorňuje na jejich kratší kontext, který omezuje množství dat zpracovaných najednou. | [Lekce 9 · 2:29:43](AI%20Agenti%209.md#strana-66) |
| **Qwen 3.8 27B** | Při jeho zkouškách fungoval v Claude Code o něco lépe než Gemma 4, i když občas selhalo volání nástroje. U tohoto Qwenu vyzdvihuje i možnost rozšířit kontext až na milion tokenů. | [Lekce 9 · 2:31:42](AI%20Agenti%209.md#strana-67) · [Lekce 9 · 2:41:51](AI%20Agenti%209.md#strana-73) |
| **Qwen 3.6** | Zmiňuje jej jako starší verzi při rozhovoru o používání Qwenu s Claude Code. Vlastní srovnávací test ani zvláštní přednost této verze neuvádí. | [Lekce 9 · 2:43:05](AI%20Agenti%209.md#strana-73) |
| **Kimi** | Příklad velmi velkého otevřeného modelu pro organizaci s vlastní výpočetní kapacitou. Lukáš tuto možnost zvažuje pro firemní provoz a výslovně říká, že takto velké modely sám netestoval. | [Lekce 9 · 2:33:20](AI%20Agenti%209.md#strana-68) |
| **DeepSeek** | Na jeho souborech vysvětluje, co si při stažení modelu uživatel přenese a jak natrénované váhy určují konkrétní podobu modelu. Používá ho jako příklad lokálně provozovatelného modelu. | [Lekce 1 · 54:35](AI%20Agenti%201.md#strana-26) · [Lekce 5 · 44:05](AI%20Agenti%205.md#strana-20) |
| **GLM** | Jmenuje ho mezi velkými čínskými modely dostupnými na Hugging Face. Žádnou úlohu, pro kterou by ho osobně vybral, v těchto pasážích neuvádí. | [Lekce 1 · 53:22](AI%20Agenti%201.md#strana-25) · [Lekce 9 · 2:33:20](AI%20Agenti%209.md#strana-68) |
| **Meta Llama a Microsoft Phi** | Na obou rodinách vysvětluje význam otevřených vah. Uživatel si může váhy stáhnout a provozovat model na vlastním hardwaru. Jejich kvalitu pro jednotlivé úlohy zde neporovnává. | [Lekce 1 · 55:27](AI%20Agenti%201.md#strana-26) |
| **OpenAI gpt-oss-120b** | Jeden ze dvou modelů v kurzové konfiguraci Cerebras, druhým je Qwen 3.8 27B. Pro živou demonstraci Lukáš oceňuje rychlost, s jakou na čipech Cerebras přichází odpověď. Přesná označení obou modelů uvádí README. | [Lekce 1 · 2:42:04](AI%20Agenti%201.md#strana-78) · [Modely v příkladu Cerebras](../../aiag-rdcz-5/01_llm_api/13_cerebras/README.md) |

## Modely OpenAI a Anthropic

| Model | K čemu je podle Lukáše dobrý | Místo v přepisu |
|---|---|---|
| **GPT-6 Astra** | Silný model pro rozplánování složitého zadání. Může z něj vytvořit uživatelské příběhy a ty rozdělit na samostatně proveditelné úkoly pro menší model. Lukáš doplňuje, že při vlastní práci obvykle nechává celou implementaci jednomu modelu. | [Lekce 9 · 3:03:18](AI%20Agenti%209.md#strana-83) · [Lekce 9 · 3:04:58](AI%20Agenti%209.md#strana-84) |
| **GPT-6 Luna** | Levná volba pro jednoduchá volání v n8n a Langflow. Na Luně ukazuje, jak uzel workflow předá zprávu modelu a jak agent dostane k dispozici nástroje. | [Lekce 3 · 1:33:59](AI%20Agenti%203.md#strana-43) · [Lekce 4 · 57:44](AI%20Agenti%204.md#strana-27) |
| **GPT Terra** | Zvažuje ji jako levnější možnost pro ovládání počítače podle snímků obrazovky. U Terry i Luny ponechává otevřené, jak spolehlivě zvládnou složitější úlohy. | [Lekce 9 · 38:52](AI%20Agenti%209.md#strana-17) |
| **GPT-6 Sol** | Jmenuje ho mezi dostupnými variantami při výběru modelu v n8n. V této ukázce mu nepřisuzuje samostatnou přednost. | [Lekce 3 · 1:33:59](AI%20Agenti%203.md#strana-43) |
| **GPT-5 nano** | Na jednoduchém příkladu v LangChainu ukazuje základní volání modelu a postupné vypisování odpovědi. Při demonstraci řeší i pomalou odezvu. | [Lekce 6 · 22:47](AI%20Agenti%206.md#strana-11) · [Lekce 6 · 26:44](AI%20Agenti%206.md#strana-13) |
| **GPT-4.1 mini** | Na modelu bez režimu rozšířeného uvažování ukazuje omezení při dodržení přesného počtu slov. V jeho pokusu model vytvořil větu, ale požadovanou délku jen přibližně odhadl. | [Lekce 1 · 1:19:18](AI%20Agenti%201.md#strana-37) |
| **GPT-4o** | Lukáš ho osobně vyzkoušel při ovládání aplikací. Když model dostal obrazovku předzpracovanou OmniParserem, fungovala podle jeho zkušenosti tato kombinace dobře i se starším modelem. | [Lekce 9 · 1:16:15](AI%20Agenti%209.md#strana-33) |
| **GPT-4V** | Označení čte z ukázky práce s obrazovkou. Sám vyslovuje pochybnost, zda zde nemělo být uvedeno GPT-4o. Vlastní zkušenost v následující větě připisuje výslovně GPT-4o. | [Lekce 9 · 1:16:08](AI%20Agenti%209.md#strana-33) |
| **Claude Opus 5** | Opus mu slouží jako měřítko při zkoušení otevřených modelů v Claude Code. U verze 5 mu vadila špatně čitelná anglická shrnutí. Pomohlo mu nastavit vlastní výstupní styl s jednodušší angličtinou. | [Lekce 8 · 1:38:24](AI%20Agenti%208.md#strana-46) · [Lekce 8 · 2:03:21](AI%20Agenti%208.md#strana-56) |
| **Claude Opus 4.5** | Na příkladu Anthropicu vysvětluje vyhledávání nástrojů. Agent si z rozsáhlého seznamu vybere několik relevantních nástrojů. V rozebíraném příkladu se tím ušetří tokeny a zrychlí odpověď. | [Lekce 6 · 1:30:42](AI%20Agenti%206.md#strana-43) |
| **Claude Fable 5 a 5.2** | U Fable 5 ukazuje výsledek v benchmarku ovládání počítače. U 5.2 očekává další zlepšení. Podle jeho zkušenosti tato varianta spotřebuje víc tokenů než Opus, proto při volbě zohledňuje zbývající limit. | [Lekce 9 · 1:13:16](AI%20Agenti%209.md#strana-31) · [Lekce 8 · 1:32:48](AI%20Agenti%208.md#strana-43) |
| **Claude Sonnet a Claude Haiku** | V konfiguraci Claude Code ukazuje, jak pro Sonnet, Haiku a Opus namapovat různé vlastní modely. Obě jména tu používá při vysvětlení nastavení, jejich výkon na konkrétní úloze nehodnotí. | [Lekce 8 · 2:04:17](AI%20Agenti%208.md#strana-57) |

## Obrazovka, robotika a vyhledávání

| Model | K čemu je podle Lukáše dobrý | Místo v přepisu |
|---|---|---|
| **Microsoft OmniParser v2** | Pomáhá agentovi najít, kam na obrazovce kliknout. Ze snímku vyčte prvky rozhraní, jejich identifikátory a souřadnice. Hodí se i pro desktopové aplikace. Hlavní model pak může dostat menší anotovaný obrázek, což šetří tokeny. | [Lekce 9 · 51:48](AI%20Agenti%209.md#strana-22) · [Lekce 9 · 1:04:57](AI%20Agenti%209.md#strana-28) |
| **Magma** | Příklad využití vidění v robotice. Robot rozpoznává prostředí, určuje pohyb a může také pracovat s displejem. Lukáš zmiňuje otevírání zásuvky a interakci s mobilem či tabletem. | [Lekce 9 · 55:37](AI%20Agenti%209.md#strana-24) |
| **OpenAI computer-use-preview** | Model specializovaný na ovládání počítače. Lukáš upozorňuje na cenu provozu, protože po každém kroku musí agent vyhodnotit další snímek obrazovky. To je důvod zkoušet levnější modely i předzpracování snímků. | [Lekce 9 · 37:32](AI%20Agenti%209.md#strana-16) · [Lekce 9 · 46:18](AI%20Agenti%209.md#strana-20) |
| **Mistral** | Na příkladu vysvětluje, že schopnost popsat obrázek ještě nezaručuje přesné určení souřadnic pro kliknutí. Konkrétní variantu ani vlastní výsledek testu Mistralu neuvádí. | [Lekce 9 · 36:03](AI%20Agenti%209.md#strana-16) |
| **OpenAI text-embedding-3-small** | Převádí text na vektor pro vyhledávání významově podobných pasáží. Lukáš zdůrazňuje, že dokumenty i dotaz je třeba převádět stejným embeddingovým modelem, aby se daly porovnat jejich vektory. | [Lekce 7 · 1:21:15](AI%20Agenti%207.md#strana-40) |
| **Nomic Embed Text v1.5** | Lokální embeddingový model v ukázce vyhledávání ve firemních dokumentech. Lukáš vysvětluje princip na dokumentech fiktivní firmy Helix Robotics. Přesný název modelu a spuštění přes LM Studio dokládá kurzový příklad. | [Lekce 7 · 1:18:21](AI%20Agenti%207.md#strana-39) · [Kurzová ukázka RAG](../../aiag-rdcz-5/07_Microsoft_Agent_Framework/2_workflows/1_simple/3_rag/README.md) |

## Další krátké zmínky

| Model | V jaké souvislosti ho Lukáš uvádí | Místo v přepisu |
|---|---|---|
| **Google Gemini** | Příklad jiného modelu, na který lze přepnout stejné agentní workflow. Jeho kvalitu pro konkrétní úlohu zde nesrovnává. | [Lekce 3 · 1:56:03](AI%20Agenti%203.md#strana-53) |
| **Grok** | Na jeho názvu vysvětluje rozdíl mezi modelem, API a chatovou aplikací. Samostatnou přednost modelu tu nehodnotí. | [Lekce 1 · 1:04:12](AI%20Agenti%201.md#strana-30) |
| **Nano Banana** | Zazní v názvu hotové šablony n8n pro tvorbu videa. Lukáš zde prochází příklady workflow a model samostatně netestuje. | [Lekce 3 · 42:40](AI%20Agenti%203.md#strana-20) |
