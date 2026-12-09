# Domácí úkol č. 2 – výroky Lukáše Kellersteina a zdroje

Tento přehled zachycuje všechny obsahové body přímé diskuse o DU2 v 5. lekci, související obecná pravidla z 1. lekce a pozdější zmínku v 9. lekci. Praktické ukázky z lekcí 3 a 4 doplňují postup realizace. Výroky jsou věrně parafrázované; nejde o doslovný přepis. Původní znění včetně chyb rozpoznávání je dostupné v odkazovaných zdrojích.

Při vyhledávání byly prohledány místní úplné Markdown přepisy lekcí 1–9 ve složce `výstupy` a dostupné přepisy lekcí 1–6 v `KB`. Přepisy v `KB` a `výstupy` jsou převody týchž lekcí, nikoli nezávislá potvrzení. Pro odkazy používám úplné převody ve `výstupy`, které zachovávají časové značky a původní stránky PDF. V prohledaných pasážích jsou přímé zmínky o DU2 v lekci 5 a retrospektivně v lekci 9. Výčet nemůže pokrýt případná sdělení mimo tyto místní přepisy nebo text na obrazovce, který nebyl vysloven.

## Hlavní zadání a všechny navazující upřesňující body

Zdrojem následující tabulky je [lekce 5, strany 3–7, 07:09–13:55](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 5.md:221>).

| Čas v lekci 5 | Obsah promluvy nebo souvislé skupiny promluv | Důsledek pro přípravu |
|---|---|---|
| 07:09–07:31 | Jiří Hruška se ptá na druhý úkol, nejprve zamění LangChain a následně opraví název na LangFlow. Lukáš na záměnu upozorní a přijme opravu. | Nezaměnit vizuální LangFlow s programovým LangChain. Otázka studenta sama není požadavkem lektora. |
| 07:32–07:44 | Lukáš výslovně otevírá domácí úkol číslo dva a chce projít jeho zadání. | Jednoznačné určení, že tento blok patří DU2. |
| 07:45–07:52 | Zadává navrhnout a vytvořit agenta v libovolné no-code platformě; připomíná probírané platformy, v přepisu je zřetelně LangFlow. | Zvolit no-code platformu; n8n je doloženo kontextem kurzu a následujícím výkladem. |
| 07:53–08:13 | Agent pracuje s databází; řešení označuje jako určitou formu RAG. | Databázová část je součástí zadání. |
| 08:14–08:28 | Jmenuje SQL, MongoDB a vektorovou databázi Qdrant; příklady už mají studenti k dispozici. Agent z databáze získává informace. | Stačí zvolit vhodný druh databáze a navázat na příklad. Neříká použít všechny. |
| 08:29–09:01 | Rozlišuje předdefinované SQL dotazy, z nichž se vybírá podle otázky, a dotazy generované modelem. | Vlastní generování SQL není jedinou přípustnou cestou. |
| 09:02–09:24 | Zobecňuje RAG na práci s databází i jiným zdrojem, například souborem. | RAG v jeho výkladu není omezen na vektory. |
| 09:25–09:53 | Výslovně odmítá omezit pojem RAG na vektorovou databázi; připouští soubory ve složce a hledání například pomocí grep. | Pro pochopení principu lze použít i textové hledání. To samo neodstraňuje databázové zadání DU2. |
| 09:54–10:11 | Mechanismus může být i regulární výraz; důležité je získat informace a vložit je do promptu modelu. | Podstatný je tok dat do odpovědi, ne konkrétní technologie hledání. |
| 10:12–10:27 | Pro procvičení doporučuje databázi, protože přístup ke zdroji před voláním modelu je běžný. | Databázová varianta nejlépe odpovídá výukovému záměru DU2. |
| 10:29–10:43 | Navazuje používáním dalších nástrojů. Mluví o agentovi nebo LLM chain ve workflow v n8n; přepis názvu platformy je poškozený. | Navrhnout další nástroj vedle práce s daty. |
| 10:44–11:03 | Vysvětluje, že za agenta zde považuje také workflow; vztah bude dále ukazovat. | Není nutné odděleně programovat vlastní agentní framework. |
| 11:03–11:22 | Upřesňuje workflow s alespoň jedním voláním LLM, s nástroji a schopností je spustit. | Nestačí pouze textová odpověď bez funkčních nástrojů. |
| 11:23–11:41 | Připouští vložení uzlu agenta do širšího procesu/workflow. | Vnější proces může být jednoduchý a pevně řízený. |
| 11:42–11:59 | Uvnitř může být základní ReAct agent; celé workflow může tvořit i jediný uzel agenta. | Jediný agentní uzel není automaticky nedostatečný rozsah. |
| 11:59–12:12 | Na procvičení doporučuje více kroků, například tři; agent může být jedním z nich. | Několik kroků je doporučení, nikoli pevně daný počet. |
| 12:13–12:23 | Nabízí možnost databázového předzpracování před odesláním do agenta. | Přípustná je i databáze mimo agentní rozhodovací smyčku. |
| 12:24–12:33 | Alternativou je databáze jako tool, kdy agent sám tvoří dotazy a získává data. | Přípustný je přímý databázový nástroj agenta. |
| 12:34–12:49 | Přidává jiný nástroj, například webové vyhledávání Tavily, Wikipedii nebo jiný dle volby studenta. | Výběr je volný; nejjednoznačnější řešení předvede jeden databázový a jeden další nástroj. |
| 12:50–13:08 | Odpovídání přes LLM považuje za přirozenou část agenta; připouští lokální model, Hugging Face, OpenRouter, Anthropic a další. | Není stanoven konkrétní model ani poskytovatel. |
| 13:09–13:21 | Vrací se ke dvěma probíraným platformám; ideálně chce commit JSON souboru s workflow do GitHubu. | Hlavním odevzdávaným artefaktem je export workflow. |
| 13:21–13:40 | Přijímá i přiložení souboru přímo k domácímu úkolu; odkazuje na ukázku odevzdání z první hodiny. | GitHub není povinná jediná možnost. |
| 13:40–13:44 | Výslovně potvrzuje, že stačí upload souboru bez commitu. | Pro splnění administrativního předání není nutný Git commit. |
| 13:50–13:55 | Deadline se má brát s rezervou, nebude jej striktně dodržovat. | Přesné datum v této promluvě nezaznívá. |

Časy 13:47 a 13:58 obsahují pouze přechodové slovo „Tak“. Od 14:04 se lektor vrací k prezentaci a ukázce dynamického workflow; nepřidává zde další přímou podmínku DU2.

## Bezprostřední vysvětlení principu RAG před zadáním

V [lekci 5, 04:24–07:04](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 5.md:131>) Lukáš vysvětluje sled: získání relevantních informací ze zdroje, obohacení uživatelova promptu a vygenerování odpovědi. V čase 05:31–06:31 konkrétně popisuje vytažení dat před voláním LLM a jejich vložení do promptu. V čase 06:34–07:04 připomíná rozdílné databáze a přístupy; vektorová databáze je časté téma článků o RAG, ale není jedinou možností.

Tento blok vysvětluje důvod databázového kroku. Není samostatným požadavkem na vektorový index. Předchozí diskuse o případné další výuce RAG v osmé hodině není součástí zadání DU2.

## Obecná pravidla odevzdání a hodnocení

Následující výroky pocházejí ze studijního průvodce v 1. lekci a vztahují se obecně k domácím úkolům, tedy i k DU2. Nepřidávají konkrétní bodovací kritéria jeho technického řešení.

| Čas v lekci 1 | Výrok a jeho význam |
|---|---|
| 11:55–12:19 | Lektor ukazuje kanál pro dotazy k domácím úkolům a vybízí k otázkám i během výuky. [Zdroj](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 1.md:443>). |
| 15:43–16:25 | Materiály a případné úkoly se odemykají v den lekce. Detail úkolu v kurzu obsahuje zadání, způsob odevzdání, termín a maximální body. [Zdroj](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 1.md:525>). |
| 16:26–17:38 | Chápe studium při práci a rodině. Za hlavní hranici považuje konec kurzu; do té doby mají být úkoly odevzdané. Zmiňuje opravu do čtrnácti dnů po skončení kvůli certifikátům a nestrhávání bodů za překročení průběžného data. Doporučuje řešit úkol brzy po hodině. [Zdroj](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 1.md:543>). |
| 17:49–18:10 | Zpětná vazba bývá hlavně bodové hodnocení; rozsah komentářů závisí na kapacitě. [Zdroj](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 1.md:579>). |
| 19:08–20:16 | Odevzdává se přes detail úkolu. Preferuje dostupný GitHub repozitář, nejlépe veřejný. Soukromý přístup je možný, ale může komplikovat kontrolu kvůli expiraci pozvánky. [Zdroj](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 1.md:621>). |
| 20:17–21:36 | Přijímá soubor nebo ZIP se zdrojovým řešením. Jeden repozitář může obsahovat všechny úkoly; do odevzdání se vloží odkaz na konkrétní soubor nebo složku. [Zdroj](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 1.md:643>). |
| 21:37–22:11 | Repozitáře si stahuje a prochází. K hodnocení může připojit komentář, zejména u výjimečného případu. [Zdroj](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 1.md:675>). |
| 22:33–22:48 | Tři domácí úkoly, každý maximálně za 100 bodů; pro certifikát o úspěšném absolvování uvádí více než 80 % za kurz. [Zdroj](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 1.md:701>). |
| 22:48–23:24 | Úkoly umožňují jednoduchá i složitá řešení. Laťku pro úplné odevzdání popisuje jako dostupnou i pro začátečníka. [Zdroj](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 1.md:705>). |
| 23:25–24:36 | Cílem je vyzkoušet si látku, udělat první krok a mít něco, k čemu se lze později vrátit. Připouští vlastní napsání i nechání kódu napsat; složitější dotažení je možnost navíc. [Zdroj](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 1.md:721>). |

## Praktické ukázky použitelné pro řešení

Tyto pasáže vysvětlují realizaci. Nejsou dodatečnými povinnostmi pro DU2.

| Zdroj | Co Lukáš předvádí | Využití při přípravě |
|---|---|---|
| [Lekce 3, 45:11–47:10](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 3.md:1199>) | Workflow n8n je JSON soubor; export obsahuje uzly, propojení a konfiguraci. | Pochopit, co přesně odevzdat a proč screenshot nestačí jako export. |
| [Lekce 3, 01:28:02–01:32:18](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 3.md:2405>) | Databázové prostředí s ukázkovými daty uživatelů, produktů a objednávek; import příkladů, přístupy, síťové adresy v Dockeru, jednoduchý SELECT i možnost generovat dotaz. | Zprovoznit databázi a samostatné čtení před zapojením modelu. |
| [Lekce 3, 02:09:48–02:13:45](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 3.md:3657>) | Databáze jako nástroj agenta, informace o schématu v systémové zprávě, příklad pěti nejdražších produktů, kontrola výsledku dotazu a možnost opravy chybného SQL. | Dodat agentovi schéma a zkontrolovat skutečný výsledek nástroje. Automatická oprava chyb je ukázka, ne garantovaná vlastnost každého řešení. |
| [Lekce 4, 59:56–01:01:32](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 4.md:1757>) | Chatový vstup a agent v LangFlow; připojení databázových komponent jako nástrojů. Zmiňuje Qdrant, Elasticsearch, MongoDB, PostgreSQL a S3 pro soubory. | Vzor propojení chatového agenta a nástrojů; nepožaduje všechny databáze. |

## Pozdější zmínka o DU2 při zadávání dalšího úkolu

Zdroj: [lekce 9, strany 85–87, 03:06:16–03:10:45](<D:/AI-Agents/AI-agenti/výstupy/AI Agenti 9.md:5255>).

| Čas v lekci 9 | Co Lukáš říká | Vztah k DU2 |
|---|---|---|
| 03:06:16–03:06:40 | Chce sdělit domácí úkol a připomíná, že předchozí úkol č. 2 byl spjatý s no-code/low-code agenty. | Potvrzuje původní zaměření DU2. |
| 03:06:41–03:07:15 | Nový úkol je obdobný, ale má používat programový agentní framework. Zřetelně jmenuje Microsoft Agent Framework; druhá možnost a změna vůči původně plánovanému OpenAI jsou přepsané nejasně kolem Claude Code. | Nové zadání, nikoli změna platformy DU2. Z poškozeného přepisu nelze bezpečně určit všechny přesné názvy SDK. |
| 03:07:16–03:07:35 | Agent má mít nástroj a odpovídat přes LLM; vybízí ke zkoušce MCP místo nástrojů specifických pro framework. | Vztahuje se k novému úkolu. MCP není tímto zpětně povinné v DU2. |
| 03:07:36–03:08:02 | Komplexitu nechává na studentovi, chce vlastní problém a první implementační krok; opět preferuje MCP. | Dokládá výukový přístup, ne novou rubriku DU2. |
| 03:08:02–03:08:29 | Volbu agentního vzoru, workflow, databází a vyhledávačů ponechává otevřenou. Pro nový úkol přijme jednoduchého ReAct agenta se dvěma nástroji. | Požadavek či příklad dvou nástrojů v této větě nepoužívat jako citaci minimálního počtu nástrojů DU2. |
| 03:08:30–03:08:33 | Chce odevzdat odkaz. | Administrativní požadavek nového úkolu; DU2 má vlastní výklad JSON/přílohy v 5. lekci. |
| 03:08:37–03:09:10 | Na dotaz Lukáše Břízy vysvětluje předání MCP: u vlastního serveru je vhodné přiložit i server, u existujícího stačí konfigurace. U již nasazeného vlastního serveru připouští konfiguraci, pokud se k serveru dostane. | Pokyny k reprodukovatelnosti nového úkolu. Nevyžadují vlastní MCP server pro DU2. |
| 03:09:12–03:09:41 | Na dotaz Jana Duplaka připouští jiné známé SDK. Přesný název v přepisu není spolehlivě čitelný. | Nepřepisovat nejasný název na jisté konkrétní SDK. |
| 03:09:41–03:10:18 | Neočekává, že vše studenti napíší sami. Vybízí ke spolupráci s Claude Code nad kurzovým repozitářem a zadáním, protože se tím také učí. | Výslovné povzbuzení k AI asistenci zde zaznívá při novém úkolu; širší možnost nechat si kód napsat zazněla už obecně v lekci 1. |
| 03:10:21–03:10:45 | Student dál popisuje své SDK; lektor nenutí změnu a nabízí pouze vyzkoušení Deep Agents. | Deep Agents není povinnou technologií DU2. |

## Nejasnosti, které přepisy samy neřeší

- Přesné datum odevzdání DU2 a aktuální konec kurzu.
- Písemné zadání Martin doplnil 5. 12. 2026. Formát, limity příloh a postup odevzdání shrnuje [příprava DU2](README.md). Podrobná bodovací kritéria v dodaném textu chybí.
- Výslovné přijetí řešení pouze nad soubory namísto databáze. Obecná definice RAG takové zdroje zahrnuje, ale vlastní zadání databázi uvádí.
- Doslovné názvy některých produktů a SDK v poškozených úsecích přepisu 9. lekce. Pro řešení DU2 je není potřeba domýšlet.

## Navazující pracovní dokument

[Rozšířené zadání a návrh postupu řešení](<D:/AI-Agents/AI-agenti/DU2/README.md>) převádí tyto podklady na konkrétní kroky, kontrolní scénáře a návrh odevzdávaných souborů.
