# AI Agenti 6

Zdroj: AI Agenti 6.pdf (64 stran).

Úplný přepis textové vrstvy PDF. Zachovány časové značky, jména mluvčích a původní znění včetně chyb přepisu. Zalomení řádků uvnitř promluv jsou spojena; nadpisy označují původní stránky PDF.

## Strana 1

**00:08 - 00:10**

Marian Parki: Dobrý večer, všetkým.

**00:11 - 00:12**

Lukáš Kellerstein: Dobrý večer.

**00:15 - 00:15**

Ing. Ivan Kostolný: Pozdravujem.

**00:16 - 00:21**

Lukáš Kellerstein: Já vím, tak audio jsme otestovali. Slyším vás, to je dobře.

**00:24 - 00:25**

Lukáš Kellerstein: Tak.

**00:25 - 00:25**

Ondřej Tomášek: Děkuju.

**00:26 - 00:29**

Lukáš Kellerstein: Dobrý den, ještě se změním Rozlišení,

**00:30 - 00:33**

Lukáš Kellerstein: Ať se nám to nahrává bez těch okrajů.

**00:36 - 00:37**

Lukáš Kellerstein: A vy to dobře vidíte.

**00:40 - 00:43**

Lukáš Kellerstein: Tak To je změněný sdílet vobrazovku.

**00:45 - 00:47**

Lukáš Kellerstein: A máme to. Jdeme na to.

**00:48 - 00:51**

Lukáš Kellerstein: Tak to je Zoom. Tady máme hodinu

**00:52 - 00:59**

Lukáš Kellerstein: a tady máme komitnutý novej zdrojový kódy. Já to budu ukazovat. Zase tadydle. Na Tom Mimret. U

**01:02 - 01:04**

Lukáš Kellerstein: tadydle. Musim si tam nechat.

**01:06 - 01:07**

Lukáš Kellerstein: No, uvidím.

**01:09 - 01:21**

Lukáš Kellerstein: Tak dobře, pojďme na to, tak V první řadě vám chci eh, se, omluvit za minulou hodinu a poděkovat za pochopení manželka. Se nestačila vrátit s letadlem včas a

**01:21 - 01:26**

Lukáš Kellerstein: měl Jsem Tady dvě malý děti, tak mi stálo. Tak mi přišlo blbý vám tady

**01:26 - 01:30**

Lukáš Kellerstein: mít takovou důležitou hodinu Vo Lang Chain u eště s dvouma pobíhajícíma dětma.

**01:33 - 01:35**

Jakub Csontos: Třeba si zabezpečit agenta, který za postará děti.

## Strana 2

**01:36 - 01:43**

Lukáš Kellerstein: Jo, agent. To by bylo dobrý. Už mám agent prodávání věcí a na různý jiný věci. Ale zrovna na hlídání dětí.

**01:44 - 01:47**

Jakub Csontos: Mám takového doma, ale Kovoritě vám

**01:47 - 01:50**

Jakub Csontos: postal v letadle. Volám ho. Manželka, dva nula.

**01:51 - 01:56**

Lukáš Kellerstein: No, manželka dva Nula. To by bylo taky dobrý.

**01:58 - 02:04**

Lukáš Kellerstein: Tak. Takže le legenti už mi dělaj leccos, ale hlídat děti mi teda nehlídaj. A

**02:05 - 02:12**

Lukáš Kellerstein: občas bych to teda opravdu uvídal. Uvítal, protože už mám plný zuby. Občas ale to asi všichni znáte, co máte, děti.

**02:13 - 02:15**

Lukáš Kellerstein: Ale zase mám je rád, takže to je jedno s druhým.

**02:16 - 02:26**

Lukáš Kellerstein: Tak dneska máme teda hodinu vo lunchein. U. To je důležitá hodina, Já bych řek jedna z těch takovejch zásadnějších v rámci tohodle kurzu

**02:28 - 02:34**

Lukáš Kellerstein: která, by nám měla nebo, vás by měla tak nějak dovést k tomu, že,

**02:36 - 02:47**

Lukáš Kellerstein: eh, základní stavební kamery už znáte. To jsou ty první dvě hodiny a Langenglishinitialmcpinitiallangenglish. To už to to těhle dvou se vlastně Nezbavíte tohodle, Todle budete používat vždycky.

**02:48 - 03:04**

Lukáš Kellerstein: A Longflow vlastně nau domácí automatizace. Ňáký. Jednodušší věci ve firmě kde, právě potřebujete sdílet to řešení s Nějakým managementem. Chcete aby voni měli možnost si to tam nějak

**03:05 - 03:09**

Lukáš Kellerstein: taky ne? Proklikat nebo natahat a změnit trošku To Work Flow

**03:10 - 03:12**

Lukáš Kellerstein: Tak na To Jsou to děje Tři, čtyři

**03:12 - 03:26**

Lukáš Kellerstein: vlastní. Framework je jenom proto, abyste měli povědomí vo tom, co to znamená, mít vlastní Framework a jakou Volnost vám to dává Takže předpokládám, že takovejch devadesát devět procent z vás toudle cestou nepude, ale je důležitý vo ní vědět,

**03:27 - 03:35**

Lukáš Kellerstein: a tady Dnešní hodina je za mě ten nejdůležitější Framework na tvorbu Ai agentů kterej tady máme

## Strana 3

**03:36 - 03:46**

Lukáš Kellerstein: teď nejdůležitější pro mě. Hned Vysvětlím. Proč nicméně máme Tady Eště. Další dva Microsoft Agent Framework a Open Ai Agentsdkinitiallangenglish

**03:48 - 03:53**

Lukáš Kellerstein: Vo tom open Ai Agent Langenglishinitialsdkinitiallangenglish jako hodí, se to vědět

**03:54 - 04:08**

Lukáš Kellerstein: ale upřímně Neznám žádnej projekt, kterej by to jako využíval vyloženě ze začátku. Když. To vzniklo, tak sem to sem zařadil protože to bylo vod open Cokoli tak bylo

**04:09 - 04:13**

Lukáš Kellerstein: eh, vlastně top notch. Nebo tu vlastně to dobrý.

**04:13 - 04:25**

Lukáš Kellerstein: Nicméně, neznám jedinej, projekt kterej by to používal, takže přemejšlim že tudle Tu lekci pro vás trošku buď stáhnu úplně pokuď vyloženě někdo nebude Vo ten open i agent stát.

**04:26 - 04:28**

Lukáš Kellerstein: Zase Zkusim to dát do toho Diskortu

**04:28 - 04:37**

Lukáš Kellerstein: a nebo, eh. Nebo, Takže buďto stáhnu hodně, ale nechám tam ňáký povídání vo tom anebo, to vyřadím úplně

**04:37 - 04:40**

Lukáš Kellerstein: a nahradili bysme si to jinou hodinou.

**04:45 - 04:47**

Lukáš Kellerstein: Tak já ho dám sem.

**04:49 - 04:55**

Lukáš Kellerstein: Nahradili bysme si to jinou hodinou nebo, eh, počkej, dotazy lehci tady.

**04:56 - 05:15**

Lukáš Kellerstein: Nahradili bysme si to, Eh, něčím zajímavějším. A teďkon přemejšlim, Protože Langšin a Langgraf ještě sem update Oval před tímhle tím kurzem a vylepšoval jsem to a dával Jsem to nový prezentace a ještě sem vám tam dal Deep agent jako knihovnu. Hned si o tom něco povíme,

**05:16 - 05:21**

Lukáš Kellerstein: tak by možná stál Za to tudle tu hodinu trošku přetáhnout do další hodiny,

**05:22 - 05:31**

Lukáš Kellerstein: že? Microsoft, agent Framework bysme buď stáhli na půlku, ale možná bych ho nechal Celej.

**05:31 - 05:48**

Lukáš Kellerstein: Takže by to bylo tady. V tý hodině Sedmý by bylo půlka hodiny. Vlastně eště část tady z Langšinu langrafu a pak bysme ji kdyžtak přetáhli tady do tý osmý hodiny. A v tý hodin osmý hodině bysme tam dali. Třeba ten rak, vo kterej jste si Říkali to, by mi dávalo i větší smysl

## Strana 4

**05:49 - 05:56**

Lukáš Kellerstein: vám něco říct vo, Tom Ragu Než, zbytečně vás zahrnovat dalším framework Em Kterej, vlastně

**05:56 - 05:58**

Lukáš Kellerstein: si Myslím, že ani nepoužijete.

**05:59 - 06:07**

Lukáš Kellerstein: Možná jako je dobrý vo něm jako vědět, ale je to takový, jako je. Je to dobrý vědět, ale vlastně To k ničemu moc není.

**06:07 - 06:14**

Lukáš Kellerstein: Takže Microsoft, Agent Framework je tady hlavně z toho důvodu, že pravděpodobně většina z vás tady v českým prostředí

**06:15 - 06:30**

Lukáš Kellerstein: Eh, funguje na Microsoft Eko systému funguje na Microsoft Tím steku. Ať už prostě nebo Dot Net, obecně jako Framework nebo prostě a a Cloud vod Microsoft U

**06:30 - 06:48**

Lukáš Kellerstein: Tak todle je jejich řešení takže. By bylo dobrý si to ukázat jako alternativu k tomu chain U A langgrafu S tím, že využívá spoustu firem. Ať už v Americe nebo v Evropě, který nemaj vlastní Framework.

**06:48 - 06:53**

Lukáš Kellerstein: Pokud jste Google nebo Microsoft, jo, tak Máte nějaký vlastní Frameworky?

**06:54 - 07:03**

Lukáš Kellerstein: Pokud děláte Netflix nebo Airbnb nebo Uber, nebo nebo Sales, nebo nějaký jiný prostě velký společnosti,

**07:03 - 07:08**

Lukáš Kellerstein: tak který nech a Nechcete bejt jako v tom Vendorlocku

**07:08 - 07:26**

Lukáš Kellerstein: a nechcete používat jako celej ten ekosystém? Ať Microsoft u nebo Google nebo Initialavs, ka z té amazon Tak Většinou volej takovej jako neutrální framework a. To je právě ten lang China Langgraf Takže Lang China Langgraf Když, měl devdays Takzvaný devdays Developer Days.

**07:26 - 07:43**

Lukáš Kellerstein: Tak co tam přišli? Ukázat lidi z Netflix U A. A Z Uber. U. A ukazovali tam ty use. A Co voni Ten Lang China Lagrav používaj. Takže já vnímám jako ten jeden z těch nejdůležitějších, nebo ten nejdůležitější, právě proto,

**07:44 - 07:54**

Lukáš Kellerstein: že maj dobrý finance maj Dobrej, eh? Jakoby dobrý zdroje Sídlej v San Franciscu. Založil to Harrison Harrison Chase.

**07:56 - 08:00**

Lukáš Kellerstein: Chtěl jsem říct Ford, ale naštěstí sem se opravil

**08:02 - 08:06**

Lukáš Kellerstein: tak Tadydle ten pán s mezerama mezi zubama

## Strana 5

**08:07 - 08:17**

Lukáš Kellerstein: je to úplně jedno. Že Máme se zubama. Nevim, proč to říkám. Tak tadydle Vlastně na těch Na tom vobrázku Je to teda Američan. Já Myslim že, to je brit Ale, je to američan

**08:17 - 08:34**

Lukáš Kellerstein: A. Eh fungujou, teda v san Franciscu Maj, jak říkám, dostatečně dost peněz, dostatečně dost jako lidí má zájem tam pracovat. Takže, eh, řek, bych, že, je to jeden z nejlíp

**08:35 - 08:44**

Lukáš Kellerstein: Full Fondov na fondovanejch jako financovanejch projektů, který vlastně je zaměřený na agenty

**08:46 - 09:05**

Lukáš Kellerstein: alternativou. K tomu je tadydle ten novej Microsoft Agen Framework předtím, To by se to jmenovalo Semanty Karnel a autogen. A Pak tydle. Ty dva týmy se daly dohromady a řekli, že potřebujou u je Unifikovanej Framework, napříč Microsoft Em. Protože předtím byly dva každej šel trochu jinou cestou to. Bysme si vysvětlili v tý hodině

**09:05 - 09:13**

Lukáš Kellerstein: a nakonec zjistíte že Vlastně zkopírovali. Když to řeknu úplně jako. Možná na plnou hubu,

**09:14 - 09:18**

Lukáš Kellerstein: tak zkopírovali vlastně ten Lang Chain a langgraf, takže

**09:18 - 09:35**

Lukáš Kellerstein: to bysme si ukázali jako alternativu K tomu, kdybyste zůstali zůstat a firma vás tlačila. Měli jste prostě. Pracovali jste pro ňákou banku banka By Byla celá na tom Microsoftim steaku. A teď by ty projekt, manažeři a ty architekti, prostě, a, jako, eh, by Default

**09:36 - 09:51**

Lukáš Kellerstein: vybrali tenhle ten Framework tak Abyste jako vo něm měli povědomí, Abyste věděli, v čem je jinej. A V čem je stejnej jako ten Langčan? Langraf, A případně, jste Eh, jako mohli, eh, jako, argumentovat. Proč třeba ten langččina langraf

**09:51 - 09:58**

Lukáš Kellerstein: a ne ten Microsoft. Agen Framework. Von má zase výhodu, že je třeba Pro ten Dot Net. Jo, Je takovej. Ten Dot Net First

**09:58 - 10:14**

Lukáš Kellerstein: javu tam brzo, podle mě. Přidaj do toho, Microsoft Age and Framework u To ten Langer si neklade za cíl podporovat. Víc jazyků ten. Si Klade za cíl dělat ty věci jako co, nejlíp a hlavně v Tom Pythonu. A teďkon ještě Javascript u.

**10:15 - 10:21**

Lukáš Kellerstein: Takže přemejšlíme tu osmou Hodinu trošku pozměním Takže dneska se nám může stát, že stihneme,

**10:21 - 10:37**

Lukáš Kellerstein: nestihneme Deep Agents. Tak to bysme si řekli v tý hodině sedum. Zkusili bysme stihnout ten Microsoft Agent Framework? Tam Možná se nám to podaří, možná Ne, a zbytek bysme když tak dovysvětlili v tý hodině osum A tam bysme když tak nechali prostor, teda pro to pro ten rak

## Strana 6

**10:38 - 10:48**

Lukáš Kellerstein: A případně pro něco jinýho. Takže já teďkon se jenom podívám. Pak tady máme agenty v praxi a Reinforcement Learning takže já, bych tady dal do dotazu při lekci.

**10:50 - 11:03**

Lukáš Kellerstein: Chci nahradit hodinu osm Open Aia agent. Tak se to jmenuje agent s Dý K. Jo,

**11:04 - 11:15**

Lukáš Kellerstein: zkuste tam dát palce. Jestli s tím souhlasíte. A já tady pak dám. Chci místo toho

**11:17 - 11:23**

Lukáš Kellerstein: hodinu O Rag jako retrievel Augmenty Generation anebo Chci

**11:23 - 11:28**

Lukáš Kellerstein: místo. Toho hodinu o Claude Code.

**11:28 - 11:34**

Lukáš Kellerstein: Takový dvě alternativy, který mě napadaj, který by k tomu jako mohly, eh,

**11:35 - 11:38**

Lukáš Kellerstein: to zastupovat. Takže uvidíme, co vyhraje, a,

**11:41 - 11:52**

Lukáš Kellerstein: Eh, podle toho se rozhodneme na tu hodinu osum. Teď teda pojďme na. Jak říkám, je tady prezentace. Tydle ty prezentace, já už vám prezentovat nebudu. Vytvořil jsem tady pro vás takový nový, hezčí,

**11:53 - 11:57**

Lukáš Kellerstein: takže. Pojďme se na ně podívat a pojďme si to ukázat.

**11:58 - 12:12**

Lukáš Kellerstein: Tak mám tady Teda, tu jaj. Mám tady tři sub složky mám tady. Mám tady langgraf. Mám tady Deep Agents. Tak pojďme se na to vrhnout, pojďme si poukázat prezentaci

**12:13 - 12:19**

Lukáš Kellerstein: a pojďme si říct, co je co. Abysme si v tom udělali trochu pořádek a viděli jste že

**12:21 - 12:22**

Lukáš Kellerstein: tak, Open and Browser

**12:24 - 12:36**

Lukáš Kellerstein: a viděli, jste co k čemu používat. Jakou knihovnu? Takže, Langšane, Knihovna je vo jednom agentovi. To znamená, je to Framework, kterej nám Pomáhá vytvářet initial Ai Agenta.

**12:37 - 12:42**

Lukáš Kellerstein: Ten agent, kterej se pomocí toho vytváří, je React agent.

**12:43 - 12:46**

Lukáš Kellerstein: Dají se to pomocí toho vytvořit i

## Strana 7

**12:47 - 12:52**

Lukáš Kellerstein: další agenti, Ale to si ukážeme až v tý hodně o langgrafu.

**12:53 - 12:57**

Lukáš Kellerstein: Takže, teď si vysvětlíme zase takový základní stavební kameny

**12:58 - 13:09**

Lukáš Kellerstein: pro všechny knihovny od Lang Chain původně. Celá ta firma měla jenom tudletu. Jednu knihovnu. Podle toho se jmenovala i ta společnost.

**13:10 - 13:25**

Lukáš Kellerstein: Teďkon zjistili V průběhu času přidali tam Langgraf Knihovnu. Pak tam přidali Deep agent knihovnu a nakonec se přejmenovali. Jo, to Slovo Chain je tady důležitý z historickýho důvodu,

**13:26 - 13:32**

Lukáš Kellerstein: protože to bylo Language Chain Neboli jak Chain ovat navazovat na sebe

**13:33 - 13:46**

Lukáš Kellerstein: volání language modelu. Jo, to je jenom ta analogie. Lang Chain. Ono to i Mělo Takovej takovej takový logo nebo takovou ikonu, Jakoby, eh, řetězu, dvou dvou těch

**13:47 - 13:54**

Lukáš Kellerstein: koleček v tom řetězu jako že, to řetězíte, za sebou Tak to jenom, abyste chápali, proč se to tak jmenuje. Dneska už je. To

**13:55 - 14:12**

Lukáš Kellerstein: asi Už je. Dneska už je verze dva, jestli se Nepletu nebo Verze jedna. Předtím to byla verze nula. Až nula devět. To bylo vlastně tadydle. To po staru. Ten ten Chain vod verze Jedna tam přišel zase, eh, velkej velká změna, Breaking Change.

**14:13 - 14:28**

Lukáš Kellerstein: A najednou my už si ukazujeme tu novou podobu, která zase je lepší, tak Jenom abyste věděli, když náhodou byste zahlídli někde o Lang Chain u. A kdybyste tam mluvilo o Chain Ech a a templatech, tak prostě To je stará verze. My si ukazujeme tu novou.

**14:29 - 14:50**

Lukáš Kellerstein: Tak, máme tady teda nebo ukážeme si, jak provolávat model, neboli jak dělat ten llm. Langenglishinitialapiinitiallangenglish call. Jak si dělat jednoho agenta, jak pracovat s Runtime, Em a zpamětí, a co to je, A tady je kontext a je Tady Short Term a Long Term Memory. Takže to si ukážeme, Jo, to je něco Co třeba my

**14:51 - 14:55**

Lukáš Kellerstein: v tom vlastním Frameworku Budeme bysme museli řešit vlastně

**14:55 - 15:00**

Lukáš Kellerstein: vlastníma silama takže. Vysvětlíme si proč, je pro vás jakoby lepší

**15:01 - 15:05**

Lukáš Kellerstein: když, už nechcete no? Eh, Low, Code Nebo no coat

**15:06 - 15:12**

Lukáš Kellerstein: Tak proč je lepší začít vlastně takovýmhle Framework Em, Než jít tou cestou toho vyloženě vlastního Frameworku,

## Strana 8

**15:13 - 15:26**

Lukáš Kellerstein: tam se možná v nějakejch projektech dostanete Možná to budete potřebovat ale, tenhle ten framework By vám měl pokrýt všechno co, byste, potřebovali a jednoduchým způsobem takže doporučuju, začít takovýmhle framework Em,

**15:26 - 15:31**

Lukáš Kellerstein: Ukázat si, co to je, Middleware. A jak se dělá, je takzvanej Human in the Loop

**15:31 - 15:49**

Lukáš Kellerstein: Neboli, když ten agent bude něco potřebovat Tak aby se zeptal nějakýho člověka, aby mu poslal nějakou zprávu do fleku nebo něco takovýho, aby vy jste tam mohli na to odpovědět, Vodbouchli jste to? A von byl notifikovanej a vlastně pokračoval v tom v tý exekuci dál.

**15:49 - 16:01**

Lukáš Kellerstein: Takže kdyby to byl ten příklad zbraní hypotékou, Tak vlastně by se zeptal nějakýho člověka. Poslal by mu email nebo s lekovou zprávu nebo zprávu do signálu, aby si počkal na tu odpověď.

**16:03 - 16:20**

Lukáš Kellerstein: Tak, eh, pak si tady ukážeme limitace tohodle toho jednoho agenta. Takže my si ukážeme, co to vlastně jako umí, ale pak si řekneme Že, to má ňáký limitace pro nějaký věci se to nehodí a pro. Ty věci limitace který identifikujeme,

**16:20 - 16:25**

Lukáš Kellerstein: volně navážeme vlastně na. Ten Langgraf a ten langgraf nám tydle ty limitace vyřeší.

**16:26 - 16:31**

Lukáš Kellerstein: Takže to bude takhle na sebe hezky navazovat i s tím Deep Agents. Takže, pojďme se na to vrhnout.

**16:33 - 16:34**

Jiří: Můžu jenom otázku.

**16:34 - 16:35**

Lukáš Kellerstein: Určitě.

**16:35 - 16:40**

Jiří: Když se mluví jakoby o Frameworku v kontextu těch,

**16:41 - 16:47**

Jiří: eh, agentů, Mám si to představit jako třeba Dot Net Javascript reakt. A takhle.

**16:48 - 16:49**

Lukáš Kellerstein: Že to.

**16:49 - 16:49**

Jiří: Děkuju.

**16:49 - 16:50**

Lukáš Kellerstein: Mluvit na.

**16:51 - 16:57**

Lukáš Kellerstein: Jo, jo, více méně. Jo, víceméně, můžete. Je to vlastně takovej taková abstrakce toho,

## Strana 9

**16:58 - 17:09**

Lukáš Kellerstein: co Agen ti dělaj Nebo maj dělat tak někdo. Prostě si sednul a začali lidi. Začali psát ty agenty. Tim vlastním Framework. Em, jako jsme si to ukazovali

**17:09 - 17:23**

Lukáš Kellerstein: A někdo si řek hele. Tak, já jim to ulehčím a. Místo toho aby, pořád museli toho agenta vytvářet a psát tam ty lupy A tak dále. Tak někdo udělal právě tu třídu. Reakt Agent, jako jsme si ukazovali v minulý hodině

**17:23 - 17:41**

Lukáš Kellerstein: a řek a dal to vlastně do knihovny. Jo? A řek že, todle je framework Na agenty a. Tady máte prostě třídu která, se jmenuje reakt agent a tu si Můžete prostě vyvolávat, Jo, takže najednou ty lidi už nemusej. Jakoby psát každej vlastního reakt agenta.

**17:41 - 17:52**

Lukáš Kellerstein: Ale stačí, když si jenom použiju tudle tu Knihovnu. A z toho použiju toho reakt agenta. Jenom ho instancujou. A Maj to vlastně vyřešený. Tak jako takhle si představte ten Framework, že To

**17:54 - 18:12**

Lukáš Kellerstein: vyřešilo spoustu věcí, který, eh, Lidi by museli jinak řešit vlastně. Každej, sám svym způsobem tak voni to unifikovali dali. To Do toho Frameworku. A teďkom vy tu knihovnu vlastně jenom použijete A spoustu těch věcí je tam vyřešenejch.

**18:12 - 18:15**

Lukáš Kellerstein: A teď ty věci, který sou vyřešený ty si teďkom budeme ukazovat.

**18:18 - 18:20**

Lukáš Kellerstein: Tak, eh, máme tady teda Lung Chain.

**18:21 - 18:23**

Lukáš Kellerstein: Máme tady langgraf a Deep Agents.

**18:24 - 18:29**

Lukáš Kellerstein: To pořadí není náhodný jo, to je Jakoby vespodu. Úplně langgraf.

**18:30 - 18:34**

Lukáš Kellerstein: Pak je nad tím je Lang Chain. A nad tím je Deep Agents.

**18:36 - 18:39**

Lukáš Kellerstein: Můžete si říct, proč začínáme Teda, tímhle Tím ale začínáme langgrafem.

**18:40 - 18:50**

Lukáš Kellerstein: Ono to má svoje důvody. A ty vám ukážu hned, jakmile se k tomu Langrapu jako dostaneme, Každopádně todle je to pořadí. Vlastně, jak je to na nad sebou postavený?

**18:50 - 19:07**

Lukáš Kellerstein: A teď záleží, jestli vy se rozhodnete teda použít knihovnu a jste vlastně máte toho agenta připravenýho. Nebo pak si rozhodnete použít Deep Agents. Což jsou takový dlouhodobě běžící agenti nebo delší dobu běžící agenti kódovací agenti

**19:07 - 19:12**

Lukáš Kellerstein: A Nebo je to langgraf. A to je vlastně jak sou ty agenti vytvořený? Povíme se za chvilku.

## Strana 10

**19:13 - 19:27**

Lukáš Kellerstein: Takže abysme věděli, kde jsme, protože až Budeme ukazovat langgraf, tak se to přesune tady dole Tak abych. Jako vysvětlil, že to není že to vysvětluju. Na přeskáčku, jakoby nebo na Přeskáčku Vlastně jako. Jo, ale záměrně.

**19:32 - 19:35**

Lukáš Kellerstein: Tak tohle necháme bejt. Tak a jdeme na to.

**19:36 - 19:42**

Lukáš Kellerstein: Máme tady, eh, knihovnu nebo Pardon, knihovnu. Máme tady,

**19:42 - 19:54**

Lukáš Kellerstein: Eh, třídu, která nám reprezentuje Open Ai klienta. Ta ten chat Open Ai pochází z tý knihovny. Nepochází teda

**19:55 - 20:09**

Lukáš Kellerstein: z knihovny Open Aia jako takový, protože víme, že. Ukazovali jsme si v tom, že tam můžeme mít klienta, kterej pochází z knihovny Open Aia a jmenuje se a Teď jsem to zapomněl. Jmenuje se

**20:10 - 20:24**

Lukáš Kellerstein: tak Open A Jay, tady Basics. A tady, když vemu tajdle ten, eh, tady Chat Complet, tak se jmenuje Open Jay Takže z knihovny Open Jay beru klienta Open a já. A Todle je pro nás známý

**20:24 - 20:30**

Lukáš Kellerstein: Lang Chain nad tím postavil Vlastně vlastního klienta, kterej vevnitř používá tohodle toho klienta.

**20:31 - 20:49**

Lukáš Kellerstein: Takže zase. Proč něco takovýho dělal? Tak hned si ukážeme. Proč Máme tady v tom modelu. Máme tady Open jaj. A tadydle je kód, kterej nám ukazuje chat Open a já vybíráme si, model, kterej budeme chtít Volat, Dáváme mu konverzaci a voláme na něm initialllminitial.

**20:51 - 20:57**

Lukáš Kellerstein: Nebo pojmenujte si tu proměnu, jak chcete. Klient? To je úplně jedno, ale tady máš tu konverzaci,

**20:57 - 21:06**

Lukáš Kellerstein: Takže to, co udělal Lung Chain hezky, To, co předtím nebylo, je že nechal, tudletu konverzaci úplně stejně, tak, jako to bylo v tý Originální knihovně.

**21:07 - 21:24**

Lukáš Kellerstein: Používáme teda ňáký dictioner y Který, tam má co. Objekt tak, je vlastně ta zpráva má. To roli má. To Content Úplně Stejně jako to bylo předtím. Systém user, Assistant Tool a tak dále a tak dále. Takže todle zůstává stejný, Mění se nám teda ten klient

**21:24 - 21:30**

Lukáš Kellerstein: A mění se nám tu. Jakou metodu voláme? Už tam nevoláme. Chat Completion. Už tady voláme. Jenom In Vogue.

**21:32 - 21:49**

Lukáš Kellerstein: Všechny objekty v an Eh, V Luncheinu jsou takzvaně. To znamená děděj vod ňákýho předka invocable určitě To. Znáte z programování clickeble A drageble A invocable Teďkon A Ty Maj metodu, Invooke.

## Strana 11

**21:50 - 22:05**

Lukáš Kellerstein: Takže, budeme si ukazovat model. Budeme si ukazovat agenta. Budeme si ukazovat týmy agentů nebo graf a všechny tydle ty objekty. Ty hlavní budou mít metodu, kterej jim budeme pře, jakoby tím je budeme vyvolávat.

**22:05 - 22:08**

Lukáš Kellerstein: Tak tahle ta má teda invouk a předáváme jí. Konverzaci.

**22:09 - 22:21**

Lukáš Kellerstein: Z toho se nám vrátí objekt. A teďkom ten objekt bude jinej objekt než z tý oficiální knihovny, protože zase je to přichází to z Luncheinu Takže jenom abysme viděli. Tady je zalogovanej typ.

**22:24 - 22:31**

Lukáš Kellerstein: Eh, Takže, já to tady jenom pustím, abysme si to ukázali, Zase něco Jsme Tady Pustili

**22:32 - 22:35**

Lukáš Kellerstein: jedna lang Chain Nula Jedna, model

**22:36 - 22:42**

Lukáš Kellerstein: a opene Jay Open Maine Dot Pie

**22:47 - 22:51**

Lukáš Kellerstein: Tak. Teď jenom doufám že, tam ještě existuje Ten Langenglishinitialgptinitiallangenglish pět. Nano.

**22:52 - 23:05**

Lukáš Kellerstein: Já tady nemám vůbec Environment. File sem si tady uvědomil, ale já myslim že, mám environment Jo. Mám, To, na tom na úrovni operačního systému. Takže pro vás. Kdybyste to chtěli provolávat, tak platí to samý,

**23:05 - 23:18**

Lukáš Kellerstein: jako bylo předtím. Potřebujete tam tu Environment proměnou Jo Tadydle se ta Environment proměna načte. Takže případně byste zkopírovali ten Environment soubor, kterej máme tady z tý první hodiny tadydle do tý složky

**23:19 - 23:32**

Lukáš Kellerstein: a von by si to z toho automaticky načetl. Já už sem si to už to nebavilo furt kopírovat, Takže já jsem si to dal do Environment proměnný toho systému. Takže von si je schopnej si to načíst. Vlastně z toho systému

**23:33 - 23:41**

Lukáš Kellerstein: Tak tadydle jsem chtěl ukázat Tenhle ten objekt. Takže Langenglishi Message. To je ten typ odpovědi kterej vlastně z toho dostáváme.

**23:41 - 23:55**

Lukáš Kellerstein: Takže jenom abyste viděli, že to je jinej, Jinej typ odpovědi. Je to jejich Prostě jako zpráva. Jo, a ta má na sobě kontent. Takže už nemusíme takový to Choices a Content A tak Dále

**23:56 - 24:00**

Lukáš Kellerstein: Nebo Choices Message Content. Něco takovýho.

**24:01 - 24:06**

Lukáš Kellerstein: Už to tady máme takhle hezky. Jenom v tom content U kontentu

## Strana 12

**24:07 - 24:23**

Lukáš Kellerstein: tak to by bylo úplnej, Jay. To by znamenalo, že D, D. Každej tenhle, ten provider tady má vlastního vlastně klienta. Vod toho Lang Chain u Jo, Takže chat open, jaj, chat, antropic,

**24:24 - 24:33**

Lukáš Kellerstein: Initiallm studio. Jo, Anslot. Ty používaj toho zase pro nás

**24:34 - 24:49**

Lukáš Kellerstein: ideálně. Už Máte nějakou Gateway, která vám běží? Jo, jako mám tady já tu Gateway. Nebo používáte tu moji Gateway? Na tý máte nasazený prostě nějaký vaše modely, ať už je to Antropic nebo cokoli tam chcete mít v tom.

**24:50 - 24:55**

Lukáš Kellerstein: A jakmile to voláte na tu Gateway, tak zase se vám to zjednodušuje výrazně

**24:56 - 25:00**

Lukáš Kellerstein: a tady byste vlastně používali už toho jenom toho klienta.

**25:01 - 25:01**

Lukáš Kellerstein: Takže

**25:02 - 25:17**

Lukáš Kellerstein: tadydle vlastně v těch ostatních případech, pokud nekomunikujete přímo s tím antropikem nebo přímo s těma ginkface. Em, Tak se s tím trápit nemusíte. Pokuď to máte schovaný za tou Gateway. Používáte všude jenom ten chat open, což je Ta nejjednodušší varianta.

**25:18 - 25:26**

Lukáš Kellerstein: Takže tadydle máme toho klienta. Tadydle říkáme, jakej model Teď tady Já používám nějakej model, kterej mám v tý Gate,

**25:26 - 25:38**

Lukáš Kellerstein: jakmile bych komunikoval přímo s Open Eye. Tak tam samozřejmě říkám ten Open Eye. Název toho modelu definujete jenom v případě, že voláte právě tu Gateway nebo Studio nebo Amslot

**25:39 - 25:53**

Lukáš Kellerstein: nebo Hugging Face, Když nepoužíváte Chat Huging Face, protože Hugging Face poskytuje open Iaapinitiallangenglish Dáváte mu klíč a říkáte Maximální počet Tokenů Máme konverzaci a Tadydle Stream. Ujeme. To znamená, že

**25:54 - 26:10**

Lukáš Kellerstein: pokuď nechceme volat. Jakože já ho zavolám a pak čekám, nic se mi neukazuje na tý na tý v tý odpovědi. A najednou se mi zobrazí celá odpověď. Tak pokuď nechcete todle chování Chcete Stream Ování takzvaně. Tak tadydle je to stream ování ukázaný

**26:11 - 26:13**

Lukáš Kellerstein: není. To nic nic těžkýho

**26:14 - 26:21**

Lukáš Kellerstein: ehm já Teď, Přemejšlim jo není. To, Nic těžkýho ehm akorát se mi ta zpráva začne ukazovat

## Strana 13

**26:22 - 26:28**

Lukáš Kellerstein: po slovech. Tak jak jste prostě zvyklý z ňákýho toho langenglishinitialčitpinitiallangenglish Takže. Já když to tady

**26:28 - 26:35**

Lukáš Kellerstein: zakomentuju já jsem zapomněl tady. Jaká je ta klávesová zkratka? Na to zakomentování. Tak to musím tady udělat

**26:37 - 26:42**

Lukáš Kellerstein: hlupách. Takhle po po tom pořádcích

**26:44 - 26:53**

Lukáš Kellerstein: tak tadydle, byste pak viděli, že von mi začne vypisovat. Měl by slovo po slovu.

**26:56 - 27:00**

Lukáš Kellerstein: Tak tak proč to trvá tak dlouho? Jestli ten Langenglishinitialgptinitiallangenglish pět Nano je

**27:02 - 27:06**

Lukáš Kellerstein: už Downgrade ovanej a už bych tam měl použít tu šestku Nějakou

**27:08 - 27:10**

Lukáš Kellerstein: Jo, to sem asi myslel. Tady trhu.

**27:19 - 27:27**

Lukáš Kellerstein: Tak kaš mě zarazilo trén, protože to tam spadlo až po takový době.

**27:28 - 27:32**

Lukáš Kellerstein: Tak uvidíme Já tady mám.

**27:33 - 27:45**

Lukáš Kellerstein: Mám tady normální verzi větší, než jedna čtyři sedum Tak možná se mi tady nacpala nějaká novější. Ale tady vidíte, že se vám to takhle prostě vystreamuje, tak jako to znáte z toho, Jo, tak to je jenom streaming, abysme si řekli

**27:47 - 28:00**

Lukáš Kellerstein: tak jinak. Tady máte ty ostatní klienty. Takže bysme tak nějak, eh, simulovali nebo napodobovali To, co jsme si ukazovali v tom Langenglishinitialapiinitiallangenglish pomocí těch oficiálních klientů Takže najednou v Lunch Chain u umíme volat

**28:01 - 28:11**

Lukáš Kellerstein: všechny Endpoint y možný, který známe, tak, jako jsme si to ukazovali. Nevím bych tam moh klidně přidat

**28:12 - 28:15**

Lukáš Kellerstein: a tak dále a tak dále, včetně tý naší tvoje,

**28:17 - 28:23**

Lukáš Kellerstein: Teď, pokud budeme chtít přidat tůly do toho volání nebo nějak naspecifikovat tůly tady,

**28:23 - 28:33**

Lukáš Kellerstein: tak tady máme Caston Tooly. To znamená, že my jsme si ukazovali, že když v Open a já chci používat Tuuly, tak musím mít tudle tu definici.

## Strana 14

**28:34 - 28:37**

Lukáš Kellerstein: A to je něco, co je docela Jako otravný definovat.

**28:38 - 28:42**

Lukáš Kellerstein: Jo, ideálně, Protože tadydle Já mám vlastně implementaci.

**28:43 - 28:56**

Lukáš Kellerstein: A ještě musim dělat tu definici, Tak by bylo, fajn kdybych moh mít Jenom tu implementaci a tu definici by někdo udělal vlastně za mě. A to je přesně to, co ten Framwork dělá, to znamená že Já tady mám tu implementaci.

**28:57 - 29:03**

Lukáš Kellerstein: To je tady a jenom nad tu implementaci vlastně vložím tady ten dekorátor. Tool.

**29:04 - 29:16**

Lukáš Kellerstein: Řeknu Takhle se jmenuje ten tůl, nebo takhle? Chci aby se jmenoval ten tůl. Takže můžu tady mít tu metodu? Já se můžu jmenovat a. A Ale Tadydle je důležitý. Co? Napíšu sem To bude jméno toho Tool. U tadyhle je popis

**29:17 - 29:26**

Lukáš Kellerstein: A tadydle je vstupní parametr tykr. A teď, místo toho abych řek. Že, ten tykr je jenom string Tak. Řeknu že, to je anotovanej string

**29:27 - 29:30**

Lukáš Kellerstein: A Ta anotace neboli. Ten popis toho je tady

**29:31 - 29:34**

Lukáš Kellerstein: jo, A tadydle dám ňákej komentář k. Tomu

**29:35 - 29:37**

Lukáš Kellerstein: to Znamená že, z tohodle toho

**29:38 - 29:40**

Lukáš Kellerstein: von je schopnej vytvořit ten předpis

**29:40 - 29:50**

Lukáš Kellerstein: protože, v tom předpisu sme měli, že to je typ funkce. To vždycky todle je vždycky. Takže potřebuje jméno, Potřebuje popis a potřebuje tady ty parametry.

**29:51 - 29:56**

Lukáš Kellerstein: A tady u toho parametru. Potřebuje dycky jméno, Datovej typ a popis.

**29:57 - 30:01**

Lukáš Kellerstein: A to všechno. Já jsem mu dal Takže jméno jméno, toho toulu popis

**30:02 - 30:18**

Lukáš Kellerstein: a pak Je tady jméno toho argumentu. Datovej typ toho argumentu a popis toho argumentu. A to všechno z toho má, takže jenom tím, že ho Takhle vodekoruju tím Túlem Tak tím pádem. Von je schopnej z toho složit. Vlastně ten předpis. A já už se s tím nemusím,

**30:18 - 30:25**

Lukáš Kellerstein: eh, zatěžovat. Takže pak mám tady jeden tůl. Tady mám ten druhej tůl. Get dividend, date.

**30:25 - 30:29**

Lukáš Kellerstein: Jo, ty si jenom takhle dám do pole. Dám si je vedle sebe

## Strana 15

**30:30 - 30:40**

Lukáš Kellerstein: a řeknu tomu eh, tomu klientovi na ten chat Open. A já řeknu. Hele, nabinduj tam tydlety tůly a tady je Máš v tý kolekci Jo,

**30:41 - 30:50**

Lukáš Kellerstein: v tu chvíli ten klient vo sobě sám o sobě už vždycky bude dávat seznam tědle těch. Toolů A jejich předpis ke každý zprávě, když ho invouknu.

**30:51 - 31:09**

Lukáš Kellerstein: Takže tadydle vlastně ten Bintoul jsme vrátí novýho klienta, kterej už je obohacenej o ty tůly a na něm Já zavolám Invouk a předám mu konverzaci. Dobrý, ale samo vo sobě tůly pro model nic neznamenaj, protože ten model mi akorát vrátí, že chce tůl kol

**31:10 - 31:17**

Lukáš Kellerstein: a tím to končí. Jo, takže jenom tady demonstrujeme to, abyste věděli, jak Tituly se spíš vytvářej

**31:18 - 31:37**

Lukáš Kellerstein: než to, že by to reálně k něčemu zatím bylo. Tůly jsou vhodný pro agenta, protože agent je umí obsluhovat ty tůly model jako Takovej nebo klient neumí. Ten mi jenom vrátí, že chce tůl kol. A teď je na mě, abych já na to reagoval tadydle ten Skript na to nijak nereaguje. Takže je to spíš vo, tom, abysme si ukázali, že

**31:38 - 31:40**

Lukáš Kellerstein: dát je tomu klientovi je možný,

**31:41 - 31:50**

Lukáš Kellerstein: není to úplně Praktický. Spíš je to vo tom, abysme si ukázali, jak ty touly definovat. A teďkon jsme si řekli, máme custom Tooly, To jsou tydle Ty

**31:51 - 32:04**

Lukáš Kellerstein: K tomu bysme se rádi vyvarovali. Chtěli bysme ty tůly spíš v initialmcpinitial serveru. Protože jsme si vysvětlili, proč ten initialmcpinitial. Server je důležitej. Takže ano. Je tady ta možnost mít Custom tuli tímhle tím jednoduchým způsobem.

**32:04 - 32:22**

Lukáš Kellerstein: Většinu. Toolů se ale budete snažit mít na serveru na Initialmcpinitial serveru, aby byly přepoužitelný. Takže tadydle je ukázaný. Jak ten initialmcpinitial. Server Dělat teďkom je tady eh, velká změna Je tady initialmcpinitial Adapter V Lang Chain. U. Je to pořád eště tak, jakoby v Betě.

**32:23 - 32:32**

Lukáš Kellerstein: Ten starej způsob vám teda ukazovat nebudu, protože byste, vlastně by vám To bylo k něčemu. Za chvíli si myslím, jakoby v řádu tejdnů

**32:33 - 32:35**

Lukáš Kellerstein: jednoho dvou tří nevim.

**32:36 - 32:45**

Lukáš Kellerstein: Oni, eh, převedou. Todle to s bety a Bude todle to jedinej způsob, jak se ty initialmcpinitial servery, jako používaj. Takže si ukážeme tedle způsob

## Strana 16

**32:50 - 32:54**

Lukáš Kellerstein: výhodou tohodle způsobu je, že se snažej Zase jít tim standardem.

**32:55 - 33:16**

Lukáš Kellerstein: Eh toho initialmcpinitial. Takže nevymejšlej kolo. Snačej se. Prostě vám to zjednodušit a to, co jsme si ukázali v Tom Initialmcpinitial. Jak se konfigurujou. Tak vidíte, že tady je úplně stejná ta konfigurace. Jedna ku jedný. Nevymejšlej tady žádný vlastní objekty nebo třídy, prostě Jenom chtěj, abyste tam zkopírovali to, co najdete na tom Git Hub U.

**33:17 - 33:19**

Lukáš Kellerstein: A teď je tady initialmcpinitial Servers,

**33:20 - 33:30**

Lukáš Kellerstein: takže sice tady je uvedenej Jeden server, ale absolutně Nic mi nebrání v tom, abych tady udělal novej řádek a tady napsal další server nevím.

**33:31 - 33:39**

Lukáš Kellerstein: Jo. Nebo, prostě jakejkoli další. A zase tam zkopíroval ten objekt, kterej ten Git Hub mi bude říkat v. Tom gi

**33:40 - 33:42**

Lukáš Kellerstein: Kidhub Mi bude říkat vithab u

**33:42 - 34:01**

Lukáš Kellerstein: Ale Asi rozumíte, co tím myslím v tom Github Initialmcpinitial Git Hub nebo popisu nebo dokumentaci. Tam bude napsaný, co tady mám dát teda za ten. A teďkon máme dva initialmcpinitial. Servery To už víme. Máme Ten má příkaz, má Command a pak máme ten, co má Urlinitiallangenglish

**34:01 - 34:05**

Lukáš Kellerstein: takže Pak si tady budeme ukazovat, jak vypadá.

**34:25 - 34:31**

Lukáš Kellerstein: Tak já tady koukám. Jenom, jestli tady mám stream. Ňákej. Eh, initialmcpinitial server

**34:31 - 34:35**

Lukáš Kellerstein: ale, vypadá to že, Tady žádnej nemám, takže Vám to neukážu.

**34:35 - 34:48**

Lukáš Kellerstein: Každopádně je to stejný jako u těch všech ostatních. Je tady Initialurlinitial. Místo toho. Jo, možná tam Přidám Ňákej eh, abysme, tam měli i příklad toho stream able langenglishinitialhttpinitiallangenglish

**34:48 - 34:55**

Lukáš Kellerstein: Tak. Každopádně Je to takovádle jednoduchá. Konfigurace tu konfiguraci já předám tadydle Initialmcpinitial adaptéru.

**34:56 - 34:58**

Lukáš Kellerstein: Vytvořím si teda tady asynchronní kontext.

**34:59 - 35:09**

Lukáš Kellerstein: A z toho jsem schopnej dostat list Toolů. Jo, tenhle Ten list. Toolů bych teda předal Tadydle tomu Bind Tools. Takže todle zůstává stejný. Nehledě na to,

## Strana 17

**35:10 - 35:20**

Lukáš Kellerstein: jako jak ty tůly předám nebo jak k nim přijdu, jestli to sou Custom Touly nebo initialmcpinitial tůly. Tady se vymění akorát todle to že z toho initialmcpinitial s titul si vemu ten list těch tůlů

**35:22 - 35:29**

Lukáš Kellerstein: tak U modelu je ale důležitý, že tady je structured output. Takže, co nám ten Framework vlastně umožňuje, je

**35:30 - 35:34**

Lukáš Kellerstein: mít structured output pro jakejkoli model,

**35:34 - 35:53**

Lukáš Kellerstein: To znamená nehledě na to, jestli sme v Open a který structured output mají na tom Langenglishinitialapiinitiallangenglish nebo sme na, eh, ňákym nebo l M studiu a používáme Open source model. A tam to output vlastně není. Neexistuje Tak ten Framework nám ho tam přidává.

**35:53 - 36:07**

Lukáš Kellerstein: To znamená, že Eh, mám tady toho klienta. Tady je to teda demonstrovaný na chat Open a Jay, ale můžete, to jo, tady je to sice demonstrovaný A chat open a jáj. Ale je to demonstrovaný na Open Source modelu, kterej mi běží tady lokálně.

**36:08 - 36:16**

Lukáš Kellerstein: Teď nevím úplně, jestli todle je Ta správná, eh, adresa toho je. Já si myslím, že ne.

**36:18 - 36:23**

Lukáš Kellerstein: Já si myslím, že pro mě to je nějakejch dvacet, čtyři tisíc, něco takovýho.

**36:24 - 36:26**

Lukáš Kellerstein: Tak můžeme to tady zkusit.

**36:31 - 36:35**

Lukáš Kellerstein: Dvacet čtyři tisíc, eh?

**36:36 - 36:46**

Lukáš Kellerstein: Er, jo. Dvacet Čtyři tisíc. Anslot Initial Apik. No, teď přemejšlím jestli von to Ne, nevolá na on slotu.

**36:49 - 36:55**

Lukáš Kellerstein: Mm, nevím, Zkusím to teďkom pustit takhle a uvidíme, co to udělá.

**36:57 - 37:04**

Lukáš Kellerstein: Eh, Cd, lunchin, jedna nula, jedna model, Ale ne, nula. Jedna model nula, čtyry.

**37:05 - 37:07**

Lukáš Kellerstein: A tady Juve Run Main.

**37:08 - 37:23**

Lukáš Kellerstein: Ten Uncslot jako takovej by měl mít votevřenej, ten jejich, jeho server, Takže nebude. Nepude to v tomhle případě, tak je to tak. Nepude to přes tu initialai. Pude to přímo do toho, kterej běží a Má svůj webovej jako Langenglishinitialapiinitiallangenglish se vede tam.

## Strana 18

**37:24 - 37:26**

Lukáš Kellerstein: Každopádně vidíte, že tadydle Movie.

**37:27 - 37:32**

Lukáš Kellerstein: Jo, má to Title Rock Director Rating A má to Movies

**37:33 - 37:45**

Lukáš Kellerstein: A recommendation a list movies. To znamená, že já mu tady říkám. Dej mi doporučení pro pět komoditní na zlepšení nálady a očekávám vod něj, že on mi vrátí objekt Movies,

**37:46 - 37:48**

Lukáš Kellerstein: kterej má proprtu Recomendation.

**37:48 - 37:51**

Lukáš Kellerstein: Mělo by to i asi množný číslo recommendations

**37:52 - 38:01**

Lukáš Kellerstein: A tam by měl bejt List všech filmů. A každej ten film bude mít titul nebo ty název. Rok kdo to režíroval? A rating

**38:02 - 38:09**

Lukáš Kellerstein: Rating je na něm. Jo, Vůbec nikde. Nevím, kde ho veme, Jestli vůbec ani nemá k dispozici tenhle. Ten agent

**38:09 - 38:12**

Lukáš Kellerstein: Googlení. Jo, nebo Web Search. Takže von si to Musí vzít

**38:13 - 38:31**

Lukáš Kellerstein: z toho, co byl natrénovanej z těch svejch znalostí z toho svýho mozku. Takže nemá nikde kam si šáhnout, takže ten rating si vymyslí. A todle to doufám, že jsou existující filmy. Jo, to to jako. Spolíhám se na něj na ty jeho natrénovaný data, takže Vidíte, že to má recommendation? Tady

**38:32 - 38:41**

Lukáš Kellerstein: vidíte, že to je pole. A teď tady jsou ty filmy. Takže Hangover, rok, dva tisíce devět director, Rating čtyři a půl titulek.

**38:44 - 38:51**

Lukáš Kellerstein: Brejcmejc, Dva tisíce, jedenáct. Paul Fake. Čtyři sedum hotfas, Dva tisíce, sedm.

**38:52 - 38:54**

Lukáš Kellerstein: Rating, čtyři, osm, step brothers.

**38:56 - 39:06**

Lukáš Kellerstein: Pár z nich jsem viděl, eh, Titl Wen Harry Meet, Sally. Osmdesát, devět a rating Čtyři devět. Jo, takže Ňáký doporučení mi dal

**39:07 - 39:20**

Lukáš Kellerstein: takže. Vidíte že, dodržuje, I když používám open source model. A tenhle ten určitě nemá žádnej structured output jako takhle. Ten Framework mi dává tu možnost, že Najednou, jakejkoli model budu volat,

**39:20 - 39:25**

Lukáš Kellerstein: tak tam můžu mít ten strak chat output, Což je velmi důležitý. Jak jsem říkal,

## Strana 19

**39:25 - 39:28**

Lukáš Kellerstein: strak output je velmi Důležitá vlastnost nebo schopnost.

**39:29 - 39:48**

Lukáš Kellerstein: Protože pak jste schopný tendle ten vlastně takhle předat. Jak vám to vrátí ten model a zavolat ňákou službu nějakej? Langenglishinitialapiinitiallangenglish. Request, kterej to třeba vystaví někde na stránce. Jo, nebo něco takovýho. Prostě ten langenglishinitialapiinitiallangenglish Request nebo ten Langenglishinitialapiinitiallangenglish Endpoint Vyžaduje jasně Definovanej objekt.

**39:48 - 39:55**

Lukáš Kellerstein: A vy ten jasně definovaný objekt toho ka dostanete. Tímhle tím pádem ve sto procentech případech.

**39:58 - 39:59**

Robin Rubeš: Mu Můžu mít dotaz

**40:00 - 40:09**

Robin Rubeš: Já, Er, vlastně, když potřebuju z modelu strukturovanej výstup, tak už při zadání mu řeknu, že Chci třeba výstup v Jason u nebo v něčem takovým.

**40:09 - 40:22**

Robin Rubeš: Jak to porovnáte tady s tím nebo co? Je výhodný vůbec používat jít tady Přes tudle jako cestu anebo spíš se s ním jako domluvit. Protože oni většinou ty výstupy takový. Ty Klasický uměj že, jo ty? Ty Standardní,

**40:22 - 40:24**

Robin Rubeš: standardně strukturovaný. Ty formáty.

**40:25 - 40:27**

Lukáš Kellerstein: Tak dobrej dotaz.

**40:27 - 40:40**

Lukáš Kellerstein: Eh, mohl bych mu tady říct vlastně to, co tady eh, říká kolega, Tak já bych mu moh říct tady. Dej mi doporučené zlepšení nálady a vrať mi to jako Jason, abych mu tam dal tu strukturu. Jo,

**40:40 - 40:54**

Lukáš Kellerstein: tak jedna věc je, že tadydle. To je pro něj jenom zpráva. To znamená, je to nedeterministická akce. Von je nedeterministickej model a může se vám v devadesáti pěti procentech případů stát že vám vrátíte Jason.

**40:55 - 41:03**

Lukáš Kellerstein: Ale v nějakým procentu příkladu nebo odpovědí, se rozhodne to ignorovat a nebo nenásledovat ten. Formát stoprocentně.

**41:04 - 41:22**

Lukáš Kellerstein: Takže vám vrátí třeba Jason, Ale bude tam chybět, nebo přepíše Titl na něco jinýho? Jo, jméno, třeba nebo něco takovýho, to znamená. Když to dám do tý zprávy, tak je to. Nemůžu se na to stoprocentně spolehnout. Můžou nastat situace a nastanou

**41:22 - 41:35**

Lukáš Kellerstein: kdy vám, ne Jako bude ignorovat tu instrukci. Bude ignorovat ten formát třeba nebo ne, ho nedodrží stoprocentně u tohodle toho structur output u je tam, je Tam, vlastně, eh,

## Strana 20

**41:35 - 41:44**

Lukáš Kellerstein: smyčka, která kontroluje, že ten výstup je správně. A jestliže není správně, tak mu to vrátí a řekne znova

**41:44 - 41:54**

Lukáš Kellerstein: jo, a Von mu to přeformátuje. Takže tadydle. Když použijete output, tak si můžete bejt jistej, že vy z toho dostanete sto procent těch případů. Ten formát, správně?

**41:55 - 42:01**

Robin Rubeš: Er, to jsme se dostali k mý druhý otázce, kterou chci položit už delší dobu. Ona nepatří přímo do tohohle bodu.

**42:01 - 42:04**

Robin Rubeš: Ale ta otázka je přesto jako podle mě relevantní. Jo,

**42:04 - 42:14**

Robin Rubeš: tady si přednášíme vo agentech, ale já si myslím, že je trošku problém chování modelů. Když mu ponecháme třeba teploty, tak jak má v default u

**42:14 - 42:33**

Robin Rubeš: Tak Vlastně on mi pro některý agenty ani nemusí fungovat úplně Dobře, jestli si rozumíme my, třeba nechcem po agentovi kreativitu, když chci velmi suchý zpracování dat, takže bych mu vlastně měl pomocí hyperparametrů potlačit, Já nevím, teplotu A ty další Top P, že jo? To jo, Jestli vlastně je někde nějaký doporučení. Pro jaký typy agentů?

**42:34 - 42:42**

Robin Rubeš: Jaký nastavení hyperparametrů, Abych vlastně se nepral ještě s tím, že ten model mi něco kreativně tam pumpuje. Vo co já třeba vůbec nestojím, že jo?

**42:43 - 42:43**

Lukáš Kellerstein: Mhm,

**42:44 - 43:00**

Lukáš Kellerstein: já si myslím. A Většinou co, vidím na projektech tak. Se s hyper Parametrama upřímně Nějak, nezatěžujou jo. Takže, Ty hyperparametry už by Default by měly bejt jako agent jako Friendly. Takže už by už byste se neměli s tím nějak prát.

**43:01 - 43:09**

Lukáš Kellerstein: Samozřejmě Pokud vám někdo tu teplotu tu modelu přenastaví na nula celá devět a bude chtít po něm, aby byl, nebo

**43:09 - 43:19**

Lukáš Kellerstein: teď jsou i ty Hodnoty od jedný od nuly do dvou. Tak kdyby tam dal jedna celá devět a chtěl by, aby byl hodně kreativní, tak pak je to možná nějakým způsobem problém. Jo, ale,

**43:20 - 43:30**

Lukáš Kellerstein: eh, ty hodnoty jsou většinou nastavený ňákejch nula tři nula. Čtyři takže je. To spíš k tý Rovině, jako aby byl faktickej. A to je to, co vod toho agenta. Chcete?

**43:31 - 43:40**

Lukáš Kellerstein: Takže Moc neznám projektů, kde by jakoby se řešilo jaký Parametry mám nastavovat u toho modelu Pro toho agenta.

## Strana 21

**43:41 - 43:57**

Lukáš Kellerstein: Ty agenti se testujou. Jo, to je něco, co já mám v tom navazujícím teďkom kurzu, kterej bude, eh, Robot Dreams publikovat nebo dělat na to marketingovou kampaň a tam se ukazuje benchmarking a trénování agentů,

**43:57 - 44:06**

Lukáš Kellerstein: takže tam vy si můžete vlastně ověřit toho, jaký sou výsledky a jedno z toho, co můžete sledovat tím trénováním nebo tim Benchmark ováním

**44:07 - 44:11**

Lukáš Kellerstein: tak, jsou hodnoty těhle těch jako parametrů. Ale všimněte si,

**44:12 - 44:22**

Lukáš Kellerstein: že když budete koukat na Benchmark y agentů a budete koukat na Benchmark y různejch agentů, kód kódů kodexů. Tak nikde se nedozvíte. Vždycky se dozvíte, na jakym modelu to testovali.

**44:23 - 44:25**

Lukáš Kellerstein: Ale nikdy se nedozvíte, vlastně, jako

**44:25 - 44:30**

Lukáš Kellerstein: jaký byly ty nastavení toho modelu. Vždycky tam nechali ty defaultní.

**44:30 - 44:43**

Lukáš Kellerstein: Jo, takže nemusíte si tim trápit hlavu. Já bejt váma, tak používám defoltní a měli byste bejt Vždycky, oukej. Pokuď budete chtít, tak si na to udělejte. Buď je to ňákej důležitej agent kterej, řeší,

**44:44 - 44:54**

Lukáš Kellerstein: doporučení léků nebo něčeho, takovýho tak Samozřejmě se musíte snažit dát mu tu faktičnost tý teploty, na co nejmenší hodnotu. Takže na nula jedna nebo něco takovýho

**44:54 - 44:59**

Lukáš Kellerstein: a péčko, taky S tím si můžete pohrát. Ale už by Default by to mělo bejt v pohodě.

**45:00 - 45:01**

Robin Rubeš: Jo, děkuju.

**45:04 - 45:10**

Lukáš Kellerstein: Tak to znamená structur. Output. To není zase něco, co nám ten Framework pomáhá. Takže už máme dvě věci, V čem nám pomáhá?

**45:11 - 45:21**

Lukáš Kellerstein: Máme to model klienta. Dobře, ale to už jsme měli předtím, Takže to není zas taková, pomoc, Takže první pomoc Je Definice těch tůlů, Že tam mám ten dekorátor. A to je všechno, co potřebuju.

**45:22 - 45:27**

Lukáš Kellerstein: Druhý je structured out. Output mi funguje, vlastně na jakýkoli modely.

**45:28 - 45:38**

Lukáš Kellerstein: I když Toto Langenglishinitialapiinitiallangenglish nemá, tak teďkon agent. Konečně takže když budeme vytvářet agenta extrémně jednoduchý,

## Strana 22

**45:39 - 45:41**

Lukáš Kellerstein: Mám tady metodu kredit agent,

**45:42 - 45:49**

Lukáš Kellerstein: který mu Dávám jméno dávám mu model, dávám mu tůly a dávám mu tu duši. Takže tu systémovej prompt

**45:50 - 45:57**

Lukáš Kellerstein: mám tady konverzaci. Všimněte si akorát že V tý konverzaci. Teďkon tady přibyl parametr jakoby Message.

**45:57 - 46:03**

Lukáš Kellerstein: Takže už to není konverzace, Jako to byla předtím, kdy to byl, kdy to bylo Pole zpráv.

**46:04 - 46:13**

Lukáš Kellerstein: Teď už je to objekt, kterej má Messages. Má to důvod, Důvod se vysvětlíme u Langrapu

**46:14 - 46:18**

Lukáš Kellerstein: A tady je vlastně to pole těch message í jo. To, Je, jediná změna

**46:19 - 46:25**

Lukáš Kellerstein: a invookneme ho zase Je To invocable takže. Modely invocable Agent. Invocable Easy

**46:26 - 46:34**

Lukáš Kellerstein: Takže. Todle To, Je todle všechno. Todle. Je to, jako že založíte agenta takhle jednoduchý. To vlastně je v tomhle Tom Frameworku.

**46:35 - 46:47**

Lukáš Kellerstein: Tenhle. Ten je React agent Takže už víme, jak Reagan agent funguje. Ukazovali jsme si ho i implementaci tady v tý minulý hodině. Todle je přesně von,

**46:48 - 46:52**

Lukáš Kellerstein: Jo, ukážeme si, co dělá ta metoda v hodině olanggrafu.

**46:53 - 47:12**

Lukáš Kellerstein: Teď to berme, Tak že? Si ukazujeme základní stavební kameny. Todle mi teda vrátí reakt agenta, Já ho můžu vyvolat. Tenhle agent nemá tůly, Takže vlastně agent? Ne. Agent k ničemu. Nebude si moct vybrat žádný tuly. Ten cyklus jenom Odpoví. Von mi vrátí odpověď. Jo, ale jenom abysme si demonstrovali

**47:13 - 47:23**

Lukáš Kellerstein: vytvoření toho agenta za zase model. To může používat, jakej chceme. Antropic, wagging, Face, bla, bla, bla, Cokoliv chceme.

**47:23 - 47:25**

Lukáš Kellerstein: Tak to je agent.

**47:25 - 47:27**

Lukáš Kellerstein: Teď si pojďme ukázat Custom Tooly.

**47:29 - 47:36**

Lukáš Kellerstein: Je to stejný jako v tý hodině nebo V týdle v tý ukázce pro ten model. Ty tůly mám tady

## Strana 23

**47:36 - 47:42**

Lukáš Kellerstein: jediný, co potřebuju. Teď už tohle dává mnohem větší smysl definovat ty tůly. Mám tady toho klienta.

**47:43 - 47:45**

Lukáš Kellerstein: Já už to asi budu používat. Todle.

**47:46 - 47:49**

Lukáš Kellerstein: Máme tady to Create agent a ty tůly máme tady.

**47:50 - 48:03**

Lukáš Kellerstein: Jo, takhle mu je jenom předám. Nemusim tam žá volat. Žádný To Bind Model Bind. Jo, Tools. Nic takovýho. Jenom mu to tady dám do tý Kolekce agent je používá zase perfektní Easy.

**48:04 - 48:06**

Lukáš Kellerstein: Když budu chtít Initialmcpinitial servery,

**48:07 - 48:16**

Lukáš Kellerstein: tak tady mám tu konfiguraci. Stejně tak, jako jsem to měl předtím, Akorát tady mám ten initialmcpinitial. Server tady. Jo, nadefinovanej hned u toho.

**48:17 - 48:29**

Lukáš Kellerstein: Takže tadydle. Vlastně říkám. Tadydle máš ty initialmcpinitial servery a teď mu je zase potřebuju ňákým způsobem dát ale. Teď mu nebudu dávat initialmcpinitial servery budu. Mu dávat všechny tůly

**48:29 - 48:36**

Lukáš Kellerstein: který, sou v tom initialmcpinitial serveru Takže si vytvořím tady initialmcpinitial adaptér. Tomu dám ten konflikt

**48:36 - 48:50**

Lukáš Kellerstein: a na něm zavolám. Vrať mi, nebo vylistuj mi všechny tůly. My víme, jaký Jsou metody na initialmcpinitial server. My už jsme si to ukazovali. Jsou tam dvě hlavní metody. List Tools neboli? Vrať mi všechny tůly a Call Tool.

**48:50 - 49:01**

Lukáš Kellerstein: Zavolej Tool. Takže tady využíváme tu jednu metodu List Tools a ta mi vrátí všechny ty Toully, který vlastně na tom initialmcinitial serveru jsou A já je pak tady. Můžu hezky takhle

**49:02 - 49:06**

Lukáš Kellerstein: jenom předat do toho Create. Agent Easy Peaser.

**49:06 - 49:08**

Lukáš Kellerstein: Jo, takže velmi jednoduchý.

**49:11 - 49:21**

Lukáš Kellerstein: Říkali jsme si, že novej initialmcpinitial protokol. Když to tak budeme říct. Nebo Standard verze dva je Stateless

**49:22 - 49:25**

Lukáš Kellerstein: a to nám demonstruje tadydle ten příklad Stateless

**49:26 - 49:29**

Lukáš Kellerstein: Může se ale stát, že budeme potřebovat

## Strana 24

**49:30 - 49:37**

Lukáš Kellerstein: stateful budeme potřebovat. Vlastně tu. Funkcionitu kde si. To drží ten stav pamatujeme si. Ten příklad s Playvright Em.

**49:38 - 49:49**

Lukáš Kellerstein: Jo, když budeme volat. Jakej Ňákej initialmcpinitial Server jako github Tak. Je to v pohodě na. Každej ten. Request se votevřel vlastně Bude to fungovat. Request, respons, request, respons.

**49:50 - 49:52**

Lukáš Kellerstein: Takhle to má fungovat jako initialhttpinitial.

**49:52 - 50:11**

Lukáš Kellerstein: Ale když budu potřebovat obsluhovat play write Tak, potřebuju aby, se Vodevřel ten play, Write. A teď se držela ta sešna s tím Play Write Em. A pak já jsem jenom v tom Playvright u Vyvolával kliky a scrolling a tak dále. Ale ta sešna vlastně zůstala vodev otevřená, Protože kdyby tam ta sešna nebyla, tak von vodevře play Write.

**50:11 - 50:18**

Lukáš Kellerstein: Vrátí se mu odpověď a Play Write umře. A pak bude druhej tůl Prostředníček. Druhej tůl.

**50:18 - 50:34**

Lukáš Kellerstein: Eh, klikni a žádnej Play. Write nebude votevřenej. Takže by to fail Feilnulo. Proto já potřebuju ten stavovej. Takže z toho důvodu tady máte demonstraci toho, jak se ten stav v tomhle tom řeší máme. Tady teda initialmcpinitial servery tady. Jich máme víc máme. Tam ten play write

**50:35 - 50:41**

Lukáš Kellerstein: A. Abysme viděli jakým, způsobem von je Schopnej si držet

**50:44 - 50:47**

Lukáš Kellerstein: recordstream. Tak je to tady, abysme byli vidět

**50:48 - 50:53**

Lukáš Kellerstein: jakým stylem je schopnej si za i si volat ty sešny

**50:55 - 51:03**

Lukáš Kellerstein: tak tady, je Client Group. Jo, vidíte. Takže nakonec tomu initialmcpinitial adaptéru nedávám vlastně jenom ten initialmcpinitial. Konflikt,

**51:04 - 51:06**

Lukáš Kellerstein: Ale volám to přes Client Group,

**51:07 - 51:11**

Lukáš Kellerstein: kterej říká Hele, jeden initialmcpinitial. Klient je jedna sešna.

**51:12 - 51:19**

Lukáš Kellerstein: Jo, A teď všechny ty tuly, který tam voláš, budou používat Tudle Tu jednu sešnu, takže zase Je to jednoduchý,

**51:19 - 51:36**

Lukáš Kellerstein: ale zase. Museli byste cíleně hledat v tý dokumentaci jak to. Udělat takže tadydle. To máte aspoň hezky takhle vedle sebe Jo, Stateless. To bude devadesát devět procent případů, který budete používat. Ale někdy ten stav budete potřebovat takže. Jenom abyste, tady měli tu ukázku s tím klient Group

## Strana 25

**51:36 - 51:47**

Lukáš Kellerstein: a zase todle. To je vlastně na ten Playvright. Takže já zase. Kdybych tady to chtěl použít zpět dvanáct,

**51:51 - 51:51**

Lukáš Kellerstein: dva,

**51:55 - 51:57**

Lukáš Kellerstein: Tak teď by se mi tady mělo otevřít Brouser.

**51:59 - 52:01**

Lukáš Kellerstein: Tak ten už tady zkouší examplom.

**52:02 - 52:08**

Lukáš Kellerstein: Ani nevím, co jsem mu tam dal, jo, aby Jo, to Stock.

**52:08 - 52:17**

Lukáš Kellerstein: Takže, von si tady našel ten Google finance. Našel si tam cenu akcie. Vidíte, že se tam teďkon vyčetl z tý stránky. Jaká byla ta cena tý akcie? Jo, to tady vidíte.

**52:18 - 52:28**

Lukáš Kellerstein: Jo, tady je Error. Nějakej měl. Tady. Volal Browser Fine, tady si z toho vzal. Ten vlastně ten z tý initialhtml ten Snapshot

**52:28 - 52:43**

Lukáš Kellerstein: tady pak viděl, že to je pět set, dvacet, dva, jedna a já jsem se ho ptal, kolik by stálo Dvanáct akcií. Dvanáct šérů. Takže Von si to vynásobil, protože použil ten další tůl, kterej měl v tom Initialmcpinitial. A to byl kalkulátor.

**52:44 - 52:48**

Lukáš Kellerstein: Jo, a dáme zpátky prostě odpověď. Šest tisíc, dvě stě. Šedesát pět dolarů.

**52:52 - 52:55**

Lukáš Kellerstein: Takže to je Ta Stavovost versus Bezestavovost.

**52:56 - 53:05**

Lukáš Kellerstein: Tak je tady samozřejmě i ten structurat output. Takže, eh, my to budeme definovat respons formátem na kryt agentovi,

**53:06 - 53:13**

Lukáš Kellerstein: a to je vlastně tím docílíme, že ten agent nám vrátí Stok. Report Takže Tadydle Ten objekt nám naplní.

**53:13 - 53:22**

Lukáš Kellerstein: Jo, a my můžeme tendle ten report začít odesílat ňákym. Newsletem Prostě. Na všechny naše klienty sme. Ňáký. Finanční poradci

**53:23 - 53:37**

Lukáš Kellerstein: každý ráno vlastně ten agent. Se vytrigruje máme ňákej nastavenej. Skežuler nebo job Kterej v pět ráno prostě zapne tady toho agenta. Dá mu vždycky tady stejnej. Prostě stejnou. Tady stejnej úkol.

**53:37 - 53:45**

Lukáš Kellerstein: Jo, teď tady udělej mi Třeba Ňákou analýzu trhu něco. Takovýho tak. Tadyhle mám jaká. Je cena microsoft U A. Jaký je delší dividend date,

## Strana 26

**53:46 - 53:51**

Lukáš Kellerstein: A? Teďkon von mi Vždycky vytvoří tadydle ten report. Naplní mi ho

**53:52 - 53:56**

Lukáš Kellerstein: i Dvouknuho Vrátíme ho zpátky a je to vyřízený.

**53:56 - 53:59**

Lukáš Kellerstein: Pardon, mě hrozně pálí. Žáha já Jsem mu rený.

**54:09 - 54:10**

Lukáš Kellerstein: Tak výborně.

**54:12 - 54:22**

Lukáš Kellerstein: Máme pět minut na to, abysme prošli tady. Rundtime a Memory, Tak uvidíme, jestli to zvládneme.

**54:26 - 54:28**

Lukáš Kellerstein: Tak pojďme se vrátit do prezentace.

**54:29 - 54:30**

Lukáš Kellerstein: Já se podívám,

**54:33 - 54:34**

Lukáš Kellerstein: abych na něco nezapomněl.

**54:35 - 54:37**

Lukáš Kellerstein: Taktéž se máme koukat do kódu

**54:39 - 54:48**

Lukáš Kellerstein: model zameldovanejma tůlama. To jsme si ukázali Initialmcpinitial server, Struct output. To jsme si ukázali.

**54:49 - 54:52**

Lukáš Kellerstein: Agent Model a Tool. To jsme si ukázali.

**54:54 - 54:55**

Lukáš Kellerstein: Agents Initialmcpinitial servera. Má

**55:00 - 55:03**

Lukáš Kellerstein: structured output pro agenta výborně

**55:06 - 55:09**

Lukáš Kellerstein: tak Run Time a Memory.

**55:11 - 55:20**

Lukáš Kellerstein: Takže kromě toho, že jsme schopný vytvořit teda model a jsme schopný vytvořit reakt agenta velmi, velmi, jednoduše až bych řek Skoro triviálně

**55:22 - 55:26**

Lukáš Kellerstein: tak. Máme nebo ten framework Nám dává k dispozici další nástroje

**55:27 - 55:36**

Lukáš Kellerstein: který bysme, pravděpodobně my sami museli někdy řešit jakmile bysme Začli rozvíjet nějaký Aj. Řešení prostě. V nějaký aplikaci

**55:37 - 55:49**

Lukáš Kellerstein: první. Je kontext druhý, Je stav a třetí je stor tak. Teď. Si pojďme ukázat Co je tím myšleno?

**55:53 - 56:05**

Lukáš Kellerstein: Tak já teď jenom přemejšlim. Tadydle je Čtrnáctá lekce je vo kontextu. Patnáctá lekce je vo stavu a šestnáctá je Vo stóru. Jo, tady je to jenom pojmenovaný jinak.

## Strana 27

**56:05 - 56:07**

Lukáš Kellerstein: Eh, my si to ještě budem připomínat.

**56:10 - 56:12**

Lukáš Kellerstein: Tak jeden agent

**56:12 - 56:24**

Lukáš Kellerstein: může obsluhovat nebo pracovat s více uživatelema. Jo, a teďkon je třeba důležitý, abysme byli schopný tomu agentovi nějakým způsobem

**56:25 - 56:31**

Lukáš Kellerstein: předat vo jakýho uživatele se jedná a to je Něco, co my vlastně budeme?

**56:31 - 56:36**

Lukáš Kellerstein: Na co budeme využívat, nebo na co se využívá takzvanej kontext.

**56:36 - 56:44**

Lukáš Kellerstein: A teď si to nepleťte s kontextem, kterýho Vo kterým se bavíme, když se bavíme vo nebo když se bavíme vo

**56:45 - 57:03**

Lukáš Kellerstein: Když máme kódovacího agenta a mluvíme vo kontextu, tak je to většinou Kontextem se v tu v tu chvíli myslí ta konverzace to. Je ten kontext vlastně? Nebo, Když dělám call tak, říkám že, posílám tu uživatelskou zprávu A pak mu do kontextu něco dávám. V tu chvíli se zase bavim vo tom, že

**57:04 - 57:07**

Lukáš Kellerstein: obohacuju vlastně tu uživatelskou zprávu,

**57:07 - 57:16**

Lukáš Kellerstein: Tak Ani jedno z tohodle toho není Ten kontext, kterej je myšlenej tady. Tady to má jako jinej význam. A je to něco,

**57:17 - 57:27**

Lukáš Kellerstein: co Je podsouvaný, nebo je to argument, kterej je vlastně dávanej a propagovanej skrz ten Framwork.

**57:28 - 57:41**

Lukáš Kellerstein: Takže já si ho můžu nadefinovat, Má to tady datovou klásu. A můžu říct? Co V tom kontextu je Ten kontext Nikdy neodchází do llmka. Takže je to takovej kontext, kterej je propagovanej

**57:42 - 57:51**

Lukáš Kellerstein: Tůlama a middelwearama Zase. Vysvětlíme si co, je ten middleware jo? Ale, různejma vlastně. Prvkama toho framworku

**57:52 - 57:56**

Lukáš Kellerstein: Tam. Se mi objeví najednou ten kontext Můžu k němu přistupovat,

**57:57 - 58:02**

Lukáš Kellerstein: Ale nikdy se ten kontext sám o sobě nedostane do toho, což je poměrně

**58:02 - 58:16**

Lukáš Kellerstein: důležitá vlastnost, protože já si do toho můžu dát Třeba něco jako user. Langenglishinitialidinitiallangenglish. A teď nebudu chtít, aby ten user Langenglishinitialidinitiallangenglish vodcházelo do Ellemka nemám tu potřebu ne, ne, Není to důležitý. Můžu tam mít

## Strana 28

**58:16 - 58:23**

Lukáš Kellerstein: uživatelský jméno a heslo. Jo, a nikdy se mi to heslo nedostane do toho, aby mi někde líknulo,

**58:24 - 58:31**

Lukáš Kellerstein: Takže tam se dávaj takovýdle typický informace. Nebo tam můžete mít user. Langenglishinitialidinitiallangenglish jeho práva

**58:32 - 58:43**

Lukáš Kellerstein: jazyk jakým má mluvit Jo, a nebo jakej má Nastavenej jako preferovanej jazyk. Ten uživatel. A v tu chvíli se vám může do toho túlu dostat,

**58:43 - 58:46**

Lukáš Kellerstein: nebo se dostane jako jeden z argumentů

**58:47 - 58:52**

Lukáš Kellerstein: Tenhle, ten run Time a ten run Time drží v sobě ten kontext.

**58:52 - 59:09**

Lukáš Kellerstein: Takže má třídu, Tool Runtime. A uvnitř má ten kontext Teďko není úplně důležitý. Důležitý je, že na Rantime u najdete vždycky ten kontext. A tadydle najednou vidíte, že Runtime kontext User Langenglishinitialidinitiallangenglish a můžete Podle toho vrátit objednávky, třeba

**59:10 - 59:16**

Lukáš Kellerstein: který máte, nebo si šáhnete do databáze a vy vytáhnete si z databáze všechny jeho vobjednávky,

**59:17 - 59:26**

Lukáš Kellerstein: ale v tom Tool Calling U. Vlastně, když se bude volat ten tůl. Jo, to si řekne vo ten tůl my. Orders

**59:26 - 59:32**

Lukáš Kellerstein: Tak. Vy Tam nikde v tý komunikaci Nebudete mít to user. Initialidinitial nikde nelíkne to. User. Langenglishinitialidinitiallangenglish

**59:32 - 59:37**

Lukáš Kellerstein: bude schovaný. Vlastně v tom Kontextu toho Frameworku Takže tůl kol nastane.

**59:38 - 59:47**

Lukáš Kellerstein: Si ten Tool vybere. Ale nebude vám muset vracet, že v tom argument toho Tool Call u Je User Langenglishinitialidinitiallangenglish. Jedna, dva, tři, čtyři,

**59:48 - 59:50**

Lukáš Kellerstein: To vy si vytáhnete z toho kontextu

**59:51 - 59:54**

Lukáš Kellerstein: a zase do toho kontextu. To na na nasetujete.

**59:55 - [01:00:11]**

Lukáš Kellerstein: Podle toho, třeba jaká aplikace vám zavolá. Ten Langenglishinitialapiinitiallangenglish Server tam budete mít v tý komunikaci mezi tím, když ten Yu To Ui ta reaktová aplikace, ten chat, nebo co to tam Bude někde klikne vodeslat

## Strana 29

**[01:00:12] - [01:00:17]**

Lukáš Kellerstein: v. Tak Tom request, u kterej vy dostanete na Langenglishinitialapiinitiallangenglish Server. Dejme tomu.

**[01:00:18] - [01:00:42]**

Lukáš Kellerstein: Bude samozřejmě uživatel ňákej ko metadata vo tom uživateli. Jo, je uživatel a role. A to budete samozřejmě i potřebovat když, Budete chtít přistupovat na langenglishinitialapiinitiallangenglish End Point y Tam Se řešej Autentizace autorizace. Má Ten uživatel přístup na tenhle ten. End point Jakou. Roli má ten uživatel a tak dále to. Jsou všechno informace Který vy v tom Token u vlastně už pro toho přihlášenýho uživatele máte.

**[01:00:43] - [01:00:48]**

Lukáš Kellerstein: A todle tu informaci jenom použijete, nebo vytáhnete z toho tokenu A

**[01:00:48] - [01:00:51]**

Lukáš Kellerstein: předáte to. Nasetujete to vlastně tomu agentovi?

**[01:00:53] - [01:00:56]**

Lukáš Kellerstein: Protože tadydle mu ten kontext setujete.

**[01:00:57] - [01:00:57]**

Lukáš Kellerstein: Jo,

**[01:00:58] - [01:01:08]**

Lukáš Kellerstein: tak v tu chvíli, když ten kontext vlastně jako s vytváří. Pardon, tadydle mu dáváte instanci toho kontextu. Tadydle mu jenom říkáte, jaký. Jakej typ kontextu budete používat?

**[01:01:08] - [01:01:19]**

Lukáš Kellerstein: Takže tadydleho, když ho involvujete toho agenta. Tak vlastně mu říkáte ten kontext. Takže tadydle byste mu předali to idéčko toho uživatele, který se dostali z toho token, u Kterej vám přišel z toho request. U

**[01:01:19] - [01:01:20]**

Lukáš Kellerstein: takhle Easy, to je.

**[01:01:20] - [01:01:25]**

Lukáš Kellerstein: Jo, a pak, když si to Initiallm Ko Řekne vo všechny jeho objednávky

**[01:01:26] - [01:01:43]**

Lukáš Kellerstein: Tak vám nemusí nikde jakoby vracet. Vy nemusíte nikde dávat tomu ku v tom textu. Jaký bylo u User Langenglishinitialidinitiallangenglish, aby von vám správně Vrátil to user. Langenglishinitialidinitiallangenglish. Tady. To vy si necháte u sebe v tom kontextu. Na tom vašem kódu to nemusí. Vo tom to Initiallm Ko vůbec vědět

**[01:01:45] - [01:01:53]**

Lukáš Kellerstein: Tak tím pádem si pojďme ukázat teda příklady. To znamená. Máme tady ten run, Time. A říkám, je to hlavně vo tom kontextu.

**[01:01:54] - [01:02:05]**

Lukáš Kellerstein: Máme tady jednak definici toho kontextu, jako jsme si to ukazovali v tý prezentaci. Máme tady ty naše vobjednávky, takže může si z toho listu vobjednávek, kterej tady mám definovaný natvrdo.

## Strana 30

**[01:02:06] - [01:02:12]**

Lukáš Kellerstein: Tak si představte, že by to bylo v databázi někde. Jo, tak si z toho Jenom vytáhnu podle toho user. Langenglishinitialidinitiallangenglish Ty jeho objednávky.

**[01:02:13] - [01:02:19]**

Lukáš Kellerstein: Fajn Jo Tadydle mám jakej typ schématu. A když ho teda invoukuju,

**[01:02:21] - [01:02:30]**

Lukáš Kellerstein: tak mu říkám Jakej ten typ Toho kontextu? Takže tady vidíte, že mám pomocnou metodu Ask, která říká, na co se ho mám zeptat? A jaký je User Langenglishinitialidinitiallangenglish

**[01:02:31] - [01:02:38]**

Lukáš Kellerstein: A teď ho tady volám. Jo, tady. Zeptej se, na jaký. Jak jaký jsem udělal objednávky pro user Langenglishinitialidinitiallangenglish Jana

**[01:02:39] - [01:02:41]**

Lukáš Kellerstein: a jaký jsem udělal objednávky pro Usaidy, Petr.

**[01:02:42] - [01:02:47]**

Lukáš Kellerstein: Jo, a von. Jenom na základě toho. User Langenglishinitialidinitiallangenglish si samozřejmě z toho vytáhne tadydle z toho orders

**[01:02:47] - [01:02:51]**

Lukáš Kellerstein: Úplně jiný objednávky pro to User. Langenglishinitialidinitiallangenglish

**[01:02:52] - [01:02:55]**

Lukáš Kellerstein: Dobrý, tak todle by byl jeden způsob, kterým k čemu by to bylo dobrý

**[01:02:56] - [01:03:00]**

Lukáš Kellerstein: další způsob čemu Je To dobrý, je dynamickej prompt. Takzvaně

**[01:03:01] - [01:03:19]**

Lukáš Kellerstein: to znamená, Máme kontext. Máme uživatele, Máme jazyk a máme nějakej level. Dejme tomu, že děláme školení A máme tady, eh, se hodí pro mě. Username. Mám tady jazyky a mám tady level. Jakej to jako je level toho studenta?

**[01:03:20] - [01:03:30]**

Lukáš Kellerstein: No, Teďkon tady podle toho levelu. Já můžu tady mít nějaký jako dodatečný texty. Takže když je to začátečník tak tady, můžu mít

**[01:03:30] - [01:03:44]**

Lukáš Kellerstein: vysvětli to, Eh, explained with one everyday comparation. No, vysvětli to jako na reálnim příkladu z reálnýho života de facto a nepoužívají žádný technický výrazy vám

**[01:03:45] - [01:03:54]**

Lukáš Kellerstein: U experta použiji, jakoby ty technický výrazy. A teď tady mám Dynamic Prompt per user.

**[01:03:54] - [01:04:06]**

Lukáš Kellerstein: A teď tady mu nastavuju Tomu Agentovi Dynamicky jeho duši jeho tu systémovou zprávu v závislosti na tom,

## Strana 31

**[01:04:08] - [01:04:10]**

Lukáš Kellerstein: co je na tom kontextu za toho uživatele.

**[01:04:12] - [01:04:22]**

Lukáš Kellerstein: Jo, a ty tady máte, seš friendly, Učitel máš. Uživatel je tady. Máš jeho jméno

**[01:04:23] - [01:04:26]**

Lukáš Kellerstein: a vždycky vodpovídej. V tomhle tom jazyce

**[01:04:27] - [01:04:31]**

Lukáš Kellerstein: maximálně dvěma větama a jeho level je takovejdle

**[01:04:32] - [01:04:41]**

Lukáš Kellerstein: jo, A a tak dále. Takže jenom chápete, že teďko najednou já, když budu vyvolávat toho agenta, tak zase to schéma je takovýdle

**[01:04:41] - [01:04:56]**

Lukáš Kellerstein: a teď Tadydle vlastně nastavuju tadydle ten dynamickej prompt. Teď si tady trošku votvírám dveře tadydle. Na ty na tu na tu vysvětlení O tom a Můžu tam definovat takzvaný a teďkom. Ten Dynamic Prompt je pro mě. Vlastně,

**[01:04:57] - [01:05:10]**

Lukáš Kellerstein: teď ho tady nastavím a pak tady tím pádem vytvořím nějaký kontexty. Jo, tady Jana. Je něm z Německa. A je to Beginner Petr je mluví anglicky. Je To expert a teďkom já, když ho Vyvolám in voke,

**[01:05:11] - [01:05:17]**

Lukáš Kellerstein: tak mu předám už jenom to, co říká. To, co chce ten uživatel a kontext.

**[01:05:18] - [01:05:34]**

Lukáš Kellerstein: A teď ten kontext je buď Jana nebo Petr nebo Karel nebo Pepa. To už je jedno. A ten zbytek už je zase dynamickej. Takže ten ta. Když už ten Agent jako takovej bude mít správně nastavenej ten systém prompt

**[01:05:37] - [01:05:39]**

Lukáš Kellerstein: podle toho jakej ten, co je v tom kontextu.

**[01:05:40] - [01:05:45]**

Lukáš Kellerstein: Takže to je jeden důležitej, Užitečnej Užitečná vlastnost.

**[01:05:48] - [01:05:51]**

Lukáš Kellerstein: Tak když se podívám na tendle ten, protože tendleten si

**[01:05:55] - [01:05:59]**

Lukáš Kellerstein: nevybavuju, V čem byl lepší než ten první

**[01:06:01] - [01:06:05]**

Lukáš Kellerstein: Czech? Stalk Shop Assistant kontext Jana

**[01:06:08] - [01:06:13]**

Lukáš Kellerstein: Langenglishinitialidinitiallangenglish. A taggy biokontext Jana.

**[01:06:15] - [01:06:27]**

Lukáš Kellerstein: Tady. To si myslím, že není teďkom pro nás zatím nějak důležitý Já Myslím, že to Je jenom rozpracování toho, jakoby komplexnější ukázka toho prvního kontextu.

## Strana 32

**[01:06:28] - [01:06:33]**

Lukáš Kellerstein: Já bych to přeskočil. Nechal bych to takhle. Máte tady tu ukázku, takže se na to klidně můžete podívat,

**[01:06:34] - [01:06:41]**

Lukáš Kellerstein: ale důležitý je pochopit princip toho kontextu. A nechci vás zase zahlcovat tadydle tim příkladem a ještě jsme sedm minut po.

**[01:06:43] - [01:06:48]**

Lukáš Kellerstein: Tak to by byl Run Time. Teď si pojďme ukázat krátkodobou a dlouhodobou paměť pojďme. Si říct

**[01:06:50] - [01:06:58]**

Lukáš Kellerstein: že, krátkodobá, paměť pro nás Bude nebo Tak jak to vysvětluje, nebo bere, Tak je konverzace.

**[01:07:00] - [01:07:07]**

Lukáš Kellerstein: My víme, že když vyvoláváme agenta, invoukujeme ho Tak mu. Dáváme konverzaci.

**[01:07:13] - [01:07:13]**

Lukáš Kellerstein: Mm,

**[01:07:18] - [01:07:20]**

Lukáš Kellerstein: Tak tady Messages.

**[01:07:20] - [01:07:21]**

Lukáš Kellerstein: Jo,

**[01:07:22] - [01:07:29]**

Lukáš Kellerstein: a teď jsme si řekli, že initial llm. Volání je bezestalový. A taky jsme si řekli, že agent tady, když Vyvolám jednou.

**[01:07:30] - [01:07:46]**

Lukáš Kellerstein: Tak von v sobě si pamatuje ty zprávy, který udělal, když ta smyčka vlastně ten lup běžel, Tak tam si pamatuje v tom poli. Všechny ty zprávy a kroky, který udělal všechny tůlkoholy, všechny vodpovědi a tak dále. Pak mi ale dá vodpověď a vlastně umře

**[01:07:47] - [01:07:52]**

Lukáš Kellerstein: A já když ho chci vyvolat znova, nebo mu chci dát novej. Vlastně novej text,

**[01:07:53] - [01:07:56]**

Lukáš Kellerstein: tak musim otevřít novou instanci toho agenta

**[01:07:56] - [01:08:00]**

Lukáš Kellerstein: a teďkon, co se stane? Dám mu jenom ten novej text.

**[01:08:01] - [01:08:04]**

Lukáš Kellerstein: Jo, bez toho předchozího. Bez tý předchozí konverzace

**[01:08:05] - [01:08:09]**

Lukáš Kellerstein: a nebo nebo si budu muset někde pamatovat tu předchozí konverzaci.

**[01:08:11] - [01:08:17]**

Lukáš Kellerstein: Tak tomudle tomu držení si tý předchozí konverzace se vlastně. Říká Short Term Memory.

## Strana 33

**[01:08:18] - [01:08:21]**

Lukáš Kellerstein: A Teď si představte, že máteinitiallangenglish A máte tady ty čety?

**[01:08:24] - [01:08:26]**

Lukáš Kellerstein: Tak každej ten chat je vlastně

**[01:08:27] - [01:08:33]**

Lukáš Kellerstein: jakoby sešna s tim agentem, kde se drží ta celá předchozí konverzace.

**[01:08:33] - [01:08:43]**

Lukáš Kellerstein: Jo, A teď ta se drží a můžete si jí držet. Samozřejmě v databázi. Když já kliknu na ten chat, tak si to načtu z ňáký Databáze tu. Konverzaci podle. Toho session Langenglishinitialidinitiallangenglish

**[01:08:44] - [01:08:46]**

Lukáš Kellerstein: A. Když ale zmáčknu jako vodeslat

**[01:08:48] - [01:08:53]**

Lukáš Kellerstein: tak, defacto z tý initialuiinitial aplikace by musel vodejít jakoby

**[01:08:54] - [01:08:59]**

Lukáš Kellerstein: Celá ta konverzace Celej ten kontext by musel vodejít na to vaše initialapiinitial,

**[01:09:00] - [01:09:09]**

Lukáš Kellerstein: aby se to předalo tomu agentovi na Tom Langenglishinitialapiinitiallangenglish, aby ten End Point. Vlastně invouknul toho agenta se všema zprávama, který byly v Tom Session Langenglishinitialidinitiallangenglish.

**[01:09:11] - [01:09:25]**

Lukáš Kellerstein: Teď může někdo namítnout Dobře, ale To nepotřebuju posílat Z toho Langenglishinitialuinitiallangenglish. Všechno přece. Já můžu poslat poslední zprávu uživatele. A Session Langenglishinitialidinitiallangenglish A na. Tom Langenglishinitialapiinitiallangenglish Jestli To zase můžu vytáhnout z tý databáze, tak ano můžete.

**[01:09:26] - [01:09:42]**

Lukáš Kellerstein: Pak teda ale řešíte že, máte Jakoby double feching Jednou. To fečujete pro a. Pak to zase fečujete pro Langenglishinitialapiinitiallangenglish. Jo, ale možný sou samozřejmě obě dvě. Teď záleží na tom, co vy budete z hlediska Performance a tak dále preferovat rychlost

**[01:09:43] - [01:09:46]**

Lukáš Kellerstein: nebo Jeden zdroj pravdy nebo prostě něco takovýdle

**[01:09:47] - [01:09:51]**

Lukáš Kellerstein: každopádně. Todle to funguje i v langšane

**[01:09:52] - [01:09:55]**

Lukáš Kellerstein: To. Znamená že, mám tady předefinovaný

**[01:09:55] - [01:09:59]**

Lukáš Kellerstein: tadydle in memory Saver Jo, Jsou to Czech Point y

**[01:10:00] - [01:10:05]**

Lukáš Kellerstein: paměť. Jakoby, ale prostě Pro mě je to spíš konverzace než paměť. Upřímně,

## Strana 34

**[01:10:05] - [01:10:08]**

Lukáš Kellerstein: ale je to in memory Saver.

**[01:10:09] - [01:10:15]**

Lukáš Kellerstein: Já jsem schopnej Tomu agentovi říct, když ho vytvářím. Že máš tady Czech Pointer

**[01:10:16] - [01:10:32]**

Lukáš Kellerstein: A Ten Czech Pointer je teda in Memory, to znamená, že když mi ten server Defacto, drží se to v paměti. Jo, když mi ten server vlastně jako spadne a teď se votevře znova, tak jsem všechnu tu tu krátkodobou paměť a ty kondenzace ztratil

**[01:10:32] - [01:10:44]**

Lukáš Kellerstein: takže. Todle je dobrý na to abyste, si to vyzkoušeli nicméně, Není, to jako vhodný. Úplně je to říkám jenom v tý paměti. Takže je to na jenom na vysvětlení toho mechanismu.

**[01:10:45] - [01:10:51]**

Lukáš Kellerstein: Jo, a v tu chvíli. Já můžu toho agenta vyvolat. Vlastně jenom s tou poslední zprávou.

**[01:10:53] - [01:10:59]**

Lukáš Kellerstein: A Von si všechno to před tím, vlastně jako donačte z toho Czech Point u

**[01:11:01] - [01:11:05]**

Lukáš Kellerstein: A teďkon já, tady, bla bla bla konflikt.

**[01:11:12] - [01:11:15]**

Lukáš Kellerstein: Tak Trade Langenglishinitialidinitiallangenglish. Jo, to je vlastně jakoby to Session langenglishinitialidinitiallangenglish

**[01:11:16] - [01:11:19]**

Lukáš Kellerstein: Takže to je ta konfigurace, kterou já předávám

**[01:11:20] - [01:11:24]**

Lukáš Kellerstein: tadydle. Do toho asku do tý metody. Pomocný ask.

**[01:11:25] - [01:11:30]**

Lukáš Kellerstein: A ten konflikt pak jde, Když ho invoukuju, tak mu říkám ten text.

**[01:11:31] - [01:11:32]**

Lukáš Kellerstein: A tadydle s tím konfigem.

**[01:11:33] - [01:11:40]**

Lukáš Kellerstein: Takže když ho vytvářím toho agenta, tak mu říkám, kde bude vlastně držet tu paměť s těma konverzacema.

**[01:11:40] - [01:11:44]**

Lukáš Kellerstein: A pak, když ho invoukuju, tak říkám. Pro jakou konverzaci? Já ho invoukuju.

**[01:11:46] - [01:11:56]**

Lukáš Kellerstein: Jo, takže tadydle to jakoby říkám, že je Jana. Tady je Jana braný jako čet s Janou. Ale není tady řešený že, jana. Má třeba deset chatů

**[01:11:56] - [01:12:04]**

Lukáš Kellerstein: jo takže, tady, by mělo bejt Jana deset nebo něco takovýho. A u jako to jméno toho uživatele. Upřímně nepatří. Úplně jakoby do toho.

## Strana 35

**[01:12:05] - [01:12:08]**

Lukáš Kellerstein: Jo, to by spíš mělo vycházet z toho kontextu.

**[01:12:09] - [01:12:26]**

Lukáš Kellerstein: Každopádně těch, eh, těch Czech Point ů takzvaně maj implementovanejch víc to. Znamená můžete. Používat sequel Light to Je tady Vlastně vod nich už jako připravený. To znamená, Vy toho checkpoint. A Pardon, toto scrollování

**[01:12:28] - [01:12:43]**

Lukáš Kellerstein: Jo, tady as Czech Pointer, takže vy můžete vlastně toho Czech Pointer a vytvořit předat mu ho. A najednou se to ukládá do Sequela Light do souboru. Teda tím pádem, jakmile chcete sequela databázi, ale jako serverovou databázi. Tak je tady Postgres.

**[01:12:45] - [01:12:52]**

Lukáš Kellerstein: Takže v tu chvíli používáte jako Czechponter Postgres, kterej jste si předtím Tady Postgres Urlinitiallangenglish,

**[01:12:52] - [01:12:57]**

Lukáš Kellerstein: Já Tady musim. Todle Chip Pointer tady vytvořili.

**[01:12:58] - [01:13:04]**

Lukáš Kellerstein: To znamená. Mám tady jeden Connection String do jedný databáze a do druhý, Jo, v závislosti, Třeba na tom

**[01:13:04] - [01:13:06]**

Lukáš Kellerstein: já nevím o čem se bavíme.

**[01:13:07] - [01:13:11]**

Lukáš Kellerstein: Nebo nebo jakej agent používá. Jaký jiný checkpoint ry?

**[01:13:12] - [01:13:15]**

Lukáš Kellerstein: Jo, tak jenom abyste věděli, že Postgres tady funguje. Taky

**[01:13:16] - [01:13:23]**

Lukáš Kellerstein: A potom je tady sumarizace. Tam můžeme přeskočit ten middelwear Ale.

**[01:13:23] - [01:13:25]**

Lukáš Kellerstein: Já Ty mýdlové ryšší probrat až tady

**[01:13:26] - [01:13:33]**

Lukáš Kellerstein: takže, krátkodobá, Paměť je konverzační paměť. Vlastně to jsou ty čety A dlouhodobá paměť

**[01:13:34] - [01:13:48]**

Lukáš Kellerstein: je faktická paměť. To znamená, to je ta paměť vo tom, že Já se jmenuju Lukáš. Já mám takovýdle auto. Chodím do takovýdle práce. Tak to jsou vlastně jakoby to je pro mě ta paměť a Tomu se tady říká dlouhodobá paměť.

**[01:13:49] - [01:13:54]**

Lukáš Kellerstein: Je to proto, že dlouhodobá je napříč těma konverzacema.

**[01:13:55] - [01:14:02]**

Lukáš Kellerstein: Proto se tomu říká dlouhodobá. Takže Krátkodobá paměť je To, co máte v kontextu, To, co si pamatujete v rámci toho jednoho. Chat u

## Strana 36

**[01:14:04] - [01:14:16]**

Lukáš Kellerstein: a dlouhodobá paměť je napříč těma všema chatama. Jo, A vy si do toho jste schopný vkládat ňáký informace takže. Tadydle vidíte zase in memory Store

**[01:14:16] - [01:14:19]**

Lukáš Kellerstein: tady Je To tady jako ne czech Pointer. Ale Store.

**[01:14:20] - [01:14:27]**

Lukáš Kellerstein: A do toho Storu jste schopný jakoby vkládat informace Teďkom. Vy je tam nemusíte vkládat jako sami.

**[01:14:28] - [01:14:35]**

Lukáš Kellerstein: Jo, ale tady je Ukázaný ten mechanismus toho, jak v tom story vyhledávat, jak do něj něco vkládat a tak dále,

**[01:14:36] - [01:14:54]**

Lukáš Kellerstein: poku pokuď chcete, aby si něco pamatoval ten agent sám. Tak mu tady nasetujete proměnou Store Czech Pointer je teda ta konverzace. A store je ta dlouhodobá paměť a teď zase Máte in memory Saver? To je ten Czech Pointer. Krátkodobá. Paměť nebo in memory store a. To Je ta dlouhodobá paměť

**[01:14:55] - [01:14:58]**

Lukáš Kellerstein: a zase Abyste Neměli jenom

**[01:15:02] - [01:15:13]**

Lukáš Kellerstein: tak. A abyste neměli jenom, eh, ten in memory. Tak je tady ukázanej. Eh, in memory. To je in memory store, Ale

**[01:15:17] - [01:15:19]**

Lukáš Kellerstein: Tak to je Stor.

**[01:15:23] - [01:15:27]**

Lukáš Kellerstein: Tadydlečte mě jako. Nezajímá. Mě zajímá ten kontext

**[01:15:28] - [01:15:41]**

Lukáš Kellerstein: a mě zajímá, tady by měla bejt, eh, takže tím nas na Uložim Ňáký fakta vo janě. Tady, do toho stóru pak. Si tady můžu vyhledat v tom store to. Už jsme měli v těch předchozích příkladech. Takže to není zajímavý.

**[01:15:42] - [01:15:44]**

Lukáš Kellerstein: Tadydle je kontext.

**[01:15:44] - [01:15:50]**

Lukáš Kellerstein: Já chci do toho kontextu říct, že to je Jana a chci, aby ten tůl

**[01:15:51] - [01:15:59]**

Lukáš Kellerstein: aby se vyhledalo z toho Stóru. Všechno vojaně tadydle. Je to vodrenkovaný.

**[01:16:03] - [01:16:05]**

Lukáš Kellerstein: Ne, ne, ne,

**[01:16:06] - [01:16:16]**

Lukáš Kellerstein: to je jenom enumerate. To mě teďkon taky nezajímá, Já myslel, že tady je příklad. Jestli to ten tůl vytáhne, eh, vytáhne si z kontextu, že To je Jana

**[01:16:17] - [01:16:22]**

Lukáš Kellerstein: a v tom tool u Jo, tady relevant. Memories, kde on je

## Strana 37

**[01:16:24] - [01:16:28]**

Lukáš Kellerstein: Jo, on je to neimplementovanej. Jasně, jasně.

**[01:16:29] - [01:16:32]**

Lukáš Kellerstein: A Teďkon Pardon, relevant. Memories.

**[01:16:37] - [01:16:50]**

Lukáš Kellerstein: Jo, to je spíš aby Když to pustíme. Jo, jo, už už. Vim. Už vim to. Když to pustíme, tak my bysme měli vidět, že von si vlastně vytáhne Automaticky pomocí tady toho middle u a toho kontextu.

**[01:16:50] - [01:16:54]**

Lukáš Kellerstein: Všechny paměti, nebo všechny ty informace vo Janě,

**[01:16:55] - [01:16:57]**

Lukáš Kellerstein: bez toho, aniž my bysme museli něco dělat.

**[01:16:59] - [01:17:03]**

Lukáš Kellerstein: Jo, takže tadydle to je tady vlastně jako jen navíc, abysme si my sami

**[01:17:03] - [01:17:08]**

Lukáš Kellerstein: koukli do toho storu a vyselektili si ty informace Vo tý janě,

**[01:17:09] - [01:17:14]**

Lukáš Kellerstein: pomocí tý otázky nebo toho promptu. A koukli se, co tam vlastně jakoby bylo.

**[01:17:15] - [01:17:30]**

Lukáš Kellerstein: Nicméně, todle to se stane automaticky pokuď Vy tomu agentovi řeknete hele. Tadydle, je kontext toho. Si vlastně vytáhne toho uživatele tadydle. Máš Relevant memories To. Z toho stóru si vytáhneš ty relevantní paměti.

**[01:17:31] - [01:17:37]**

Lukáš Kellerstein: A potom je tady Tool Remember. To je, když tam bude chtít něco vložit. A to je zase předefinovanej tool,

**[01:17:38] - [01:17:46]**

Lukáš Kellerstein: kterým Von si do toho bude moct zapisovat. Takže vy mu vlastně řeknete v? Kontextu máš Uživatele používáme. Tendle Ten Stor

**[01:17:47] - [01:17:55]**

Lukáš Kellerstein: když. Budeš chtít něco ukládat do toho stor u. Tak tady na to máš tůl. A když budeš chtít něco vytahovat, tak tady máš zase jakoby jinej tůl

**[01:17:57] - [01:18:02]**

Lukáš Kellerstein: A všechno. To samozřejmě nemusí žít jenom v paměti. Může to žít zase v tý postgres databázi.

**[01:18:02] - [01:18:17]**

Lukáš Kellerstein: Takže ideálně prostě máte chaty. V tom Postgresu. A máte i tu dlouhodobou paměť v tom postgresu. A pak tam vidíte ty tabulky Kde vlastně tam ta memorie uložená, Já jsem Tady někde měl ukázaný. Jo, tady

**[01:18:18] - [01:18:30]**

Lukáš Kellerstein: tady je Table Store. A tadyhle je Memories, tečka Jana. Jo, tak tam bude vlastně stor objekt, tabulka, co budou ty paměti? A pak tam bude

## Strana 38

**[01:18:36] - [01:18:37]**

Lukáš Kellerstein: Memories Tečka Jana.

**[01:18:38] - [01:18:39]**

Lukáš Kellerstein: Kde to bude uložený?

**[01:18:40] - [01:19:00]**

Lukáš Kellerstein: Tak máme tady ještě vektory. Eh, já bych to Teďka nekomplikoval. Nechal bych si to možná do tý hodině. Vo tom ragu ty vektory, abysme to ne nekomplikovali. Takže Krátkodobá dlouhodobá paměť je důležitý to rozlišovat. A teďkon máme tady middelwery Eh, V, rámci toho framework U Neboli

**[01:19:00] - [01:19:09]**

Lukáš Kellerstein: Pokud, někdo z vás zná middelver teď já se, Tady, Zkusím tady posunout paměť. Tady máme vysvětlenou middelvehar

**[01:19:16] - [01:19:16]**

Lukáš Kellerstein: tak.

**[01:19:17] - [01:19:18]**

Lukáš Kellerstein: Já jsem chtěl

**[01:19:25] - [01:19:34]**

Lukáš Kellerstein: mm. Byly, vypsaný tady hm. Hm, Hm ehm,

**[01:19:39] - [01:19:47]**

Lukáš Kellerstein: já, hledám eh, Nebo Myslel jsem, že tady je jinej obrázek. Já to tady ukážu na tomhle vobrázku, nebo abych vysvětlil, co to ten Middlever je,

**[01:19:49] - [01:19:50]**

Lukáš Kellerstein: Právě to píšu

**[01:19:55] - [01:19:58]**

Lukáš Kellerstein: tak Hledám tady takovej vobrázek.

**[01:20:02] - [01:20:04]**

Lukáš Kellerstein: Tady zapnetu.

**[01:20:08] - [01:20:13]**

Lukáš Kellerstein: Tak middlever většinou funguje tak. Že vy máte nějakej request tadydle? Zatím Si představte že, je ten server,

**[01:20:15] - [01:20:17]**

Lukáš Kellerstein: kam chcete vlastně jako doputovat?

**[01:20:18] - [01:20:22]**

Lukáš Kellerstein: A teď vy před něj postavíte tadydle ty Middlewyery,

**[01:20:23] - [01:20:27]**

Lukáš Kellerstein: což jsou takový jako jako dveře, nebo stěny.

**[01:20:28] - [01:20:38]**

Lukáš Kellerstein: A ten request přijde a přijde na ten první middleware a vykoná logiku, která je vlastně tady napsaná v tom Middlewaru, a pak V určitej okamžik se zavolá tadydle to Next.

**[01:20:39] - [01:20:47]**

Lukáš Kellerstein: A to Nex Řiká hele. Předá, vám to dalšímu jo. To, znamená že, to předá dál Tady Bude zase ňáká jiná logika která, se vyplní

## Strana 39

**[01:20:47] - [01:20:55]**

Lukáš Kellerstein: a. Pak zase bude next a. Next To zase pošle dál. Tady. Bude zase ňáká Jiná logika, která se vyplní. A pak už se to pošle. Vlastně na ten

**[01:20:56] - [01:21:06]**

Lukáš Kellerstein: server. Takže třeba Langenglishinitialapiinitiallangenglish server, nebo agent. Jo, a teď Ten agent něco provede a pak to bude chtít vodeslat tu odpověď zpátky.

**[01:21:06] - [01:21:10]**

Lukáš Kellerstein: Tak vodešle, zpátky. A vlastně se vyplní to,

**[01:21:11] - [01:21:15]**

Lukáš Kellerstein: co je po Tom Next u. Takže tadydle by vlastně mělo bejt taky to next.

**[01:21:15] - [01:21:22]**

Lukáš Kellerstein: Na základě toho se to poslalo na toho agenta, Agent to pošle zpátky jako odpověď. A pak se vyplní. Ta část

**[01:21:23] - [01:21:38]**

Lukáš Kellerstein: v tom Middleware, u která je za tím vlastně nextem, a teď ten to zase předá dál. Zase se vyplní to, co je za tím nextem. Ten to zase předá zpátky. Zase se vyplní. To, co je za tím Nextem A pak teprve jde ta odpověď.

**[01:21:39] - [01:21:53]**

Lukáš Kellerstein: A teď typicky máte logovací middle Wéry, Máte autentizační nebo autorizační middel wary protože, ten middelwer je schopnej říct něco ve smyslu. A tady ne. Tady. Nemáš přístup

**[01:21:53] - [01:22:06]**

Lukáš Kellerstein: a pošle tomu už po toho uživatele zpátky Jo, nemusí to vždycky poslat Na ten další Middleware záleží jakoby, jak je ten middleware neimplementovaný. Takže když je autorizační, tak on se koukne na roli toho uživatele a řekne. Hm.

**[01:22:06] - [01:22:13]**

Lukáš Kellerstein: Ale, tadydle tim nemůžu pustit protože, nemáš patřičnou roli tak. To zabrzdí vlastně. Ještě před tím než, to vůbec na ten server dojde,

**[01:22:13] - [01:22:24]**

Lukáš Kellerstein: jo? Nemáte logovací. A ty zase jako Logujou všechny ty vodpovědi? Třeba někam? Jo, na ňáký databáze nebo, tak tak, tadydle sou tenhle Ten koncept je taky.

**[01:22:25] - [01:22:36]**

Lukáš Kellerstein: A je poměrně víc a víc využívanej. Takže tadydle máte jenom zase? Jakým způsobem ty fungujou? Ve smyslu Máme tady vlastní middleware

**[01:22:36] - [01:22:43]**

Lukáš Kellerstein: Tracer. A teď tadydle jsou ukázaný ehm eventy,

**[01:22:44] - [01:22:49]**

Lukáš Kellerstein: na který ten middleware je schopnej se jako navázat. Jo, na na napojit takzvaně,

**[01:22:50] - [01:22:55]**

Lukáš Kellerstein: To znamená v tý data. Tý prezentaci tadydle byly takovýdle události,

## Strana 40

**[01:22:55] - [01:23:08]**

Lukáš Kellerstein: na který vy jste schopný se napojit Takže předtím, než se ten agent pustí nebo potom, až se. Když už se dokončil nebo před tím, než se zavolá model, nebo když se bude volat model,

**[01:23:08] - [01:23:22]**

Lukáš Kellerstein: nebo potom, Co se zavolal model? Nebo když se bude volat Tool Call? Jo, to sou takový základní event y, na který ten Middleware je schopnej reagovat. To znamená, že tadydle. V tom případě ten náš Middleware

**[01:23:22] - [01:23:23]**

Lukáš Kellerstein: Tracer,

**[01:23:25] - [01:23:41]**

Lukáš Kellerstein: kterej chceme, aby trajsoval jakoukoliv to všechno, co se děje, prostě v tom agentovi, Tak von vlastně jako používá tadydle ty metody, který přesně odpovídaj těm eventům. A tadydle ten prostě jenom printuje, Jo, jenom abysme měli jako

**[01:23:42] - [01:23:50]**

Lukáš Kellerstein: takovej jako hodně damy Tracer. Tak vám to printuje do konzole. A my. Pak vidíme přesně, co se v tom agentovi děje

**[01:23:50] - [01:23:54]**

Lukáš Kellerstein: Teď ten tracer. Jsem schopnej dát tadydle do toho middelwaru

**[01:23:55] - [01:24:02]**

Lukáš Kellerstein: jo. A, řeknu že, tracer Jeden je outer a druhej je inner To zase Vychází tadydle jenom z toho

**[01:24:03] - [01:24:09]**

Lukáš Kellerstein: pytle. Tadydle z toho initu, že mu dávám nějakej Lemble Label a dávám nějakej intent.

**[01:24:09] - [01:24:19]**

Lukáš Kellerstein: Jo, Ňákej, záměr ale, Jako moc důležitý. Není. Důležitý je, že tam má Middlever a můžu tam vkládat ňáký svoje middlevery.

**[01:24:20] - [01:24:29]**

Jiří: Pardon, můžu otázku k tomu middelweru To? Je klasický přetížení co, zdědil ten tracer z tý nevím? Jak, se jmenuje.

**[01:24:30] - [01:24:31]**

Lukáš Kellerstein: Ano, přesně tak.

**[01:24:31] - [01:24:32]**

Jiří: Jo, okej.

**[01:24:32] - [01:24:45]**

Lukáš Kellerstein: Přesně tak, Todle. To jsou metody, který jsou vlastně na tom. Agent Middleware U. A já je tady pře vlastně Reimplementuju. Já si jako nepamatuju, že ten agent Middleware je abstraktní třída nebo interface,

**[01:24:45] - [01:24:54]**

Lukáš Kellerstein: ale myslím, že to je abstraktní třída, ale tipuju teďkom, Ne, nejsem si jistej. A vy tady vlastně implementujete ty jeho metody, který přicházejí z toho

## Strana 41

**[01:24:56] - [01:25:12]**

Lukáš Kellerstein: tak. A teď to je vlastní Middleware a Teďkon jako můžete napsat vlastní Middleware. Rozhodně zajímáte tu ukázku. Nicméně už ten Lang Chain má v sobě tolik, že byste neměli mít úplně tu potřebu psát ten. Vlastní middleware

**[01:25:13] - [01:25:17]**

Lukáš Kellerstein: jsou. Tady už předpřipravený a. Tady jsou právě popsaný

**[01:25:18] - [01:25:22]**

Lukáš Kellerstein: middelvéry který za, vás řešej určitý problémy

**[01:25:22] - [01:25:42]**

Lukáš Kellerstein: takže máme Tady tydle. Ten teďkon tady. Ty skripty, který odpovídaj tomu, co co máme v tom zdrojovym kódu Jo Limit reliability Context Guard Rails a tak dále. A ty máte vlastně tady jako popsaný. Tak já pro urychlení času si jenom tady projdeme v tý tabulce, ale máte tam Ty implementace

**[01:25:42] - [01:25:53]**

Lukáš Kellerstein: Takže máme. Tady limity. Máme tady Middle Wary Model Call Limit a Tool Call Limit. Když budu chtít limitovat, kolikrát se může Volat model nebo kolik toolů se může volat?

**[01:25:54] - [01:26:02]**

Lukáš Kellerstein: Reliability, model, retraj. Budu chtít, aby v případě, že mi to upadne na jednom modelu, aby se ten model

**[01:26:03] - [01:26:09]**

Lukáš Kellerstein: budu chtít, aby když mi spadne ten model, aby měl nějakej Falback, aby si zavolal třeba jinej model

**[01:26:09] - [01:26:21]**

Lukáš Kellerstein: nebo to samý u tůlů Budu chtít zkoušet ten Tool zavolat dvakrát. Když mi ta databáze nebude najednou na chvíli odpovídat, nechám to celý spadnout nebo tam Dám nějakej retraj,

**[01:26:21] - [01:26:25]**

Lukáš Kellerstein: nebo jak mám reagovat v případě, že tůl vlastně vrátí chybu

**[01:26:26] - [01:26:29]**

Lukáš Kellerstein: Tadydle Máte pak na kontext, Kontext editing,

**[01:26:29] - [01:26:32]**

Lukáš Kellerstein: Když model uvidí Osmnáct set tokenů.

**[01:26:33] - [01:26:45]**

Lukáš Kellerstein: Jo, jak se zareaguje? Začne kon jako sumarizovat ten kontext nebo ne? Jo, protože tadydle v tom jednom v tý jedný ukázce tam byl ten.

**[01:26:46] - [01:26:49]**

Lukáš Kellerstein: To je. Já jsem říkal, že si to nechám. Na Ty na ty, eh, na ty

**[01:26:50] - [01:26:59]**

Lukáš Kellerstein: middelwery tak. Tady pak Máte, že můžete editovat a a vyčistit třeba Tool Usage v celym tom kontextu

**[01:27:00] - [01:27:05]**

Lukáš Kellerstein: Důležitý ale je, že vy, to vlastně jakoby z toho Kontextu dáváte pryč

## Strana 42

**[01:27:06] - [01:27:10]**

Lukáš Kellerstein: jenom proto, když se volá, to abyste ušetřili tokeny.

**[01:27:11] - [01:27:14]**

Lukáš Kellerstein: Ale neznamená to, že to z tý konverzace jako vodstraňujete,

**[01:27:15] - [01:27:20]**

Lukáš Kellerstein: to znamená, že ten Middleware vlastně pořád drží tu originální konverzaci.

**[01:27:20] - [01:27:27]**

Lukáš Kellerstein: Ale je tam ten middleware Když ten agent bude chtít volat, to tak tenhle, ten Middleware. Jakoby vyčistí ty zprávy

**[01:27:28] - [01:27:33]**

Lukáš Kellerstein: z tý konverzace. Nebo tam vodstraní? Jo, Clear Tool Use Edit

**[01:27:34] - [01:27:47]**

Lukáš Kellerstein: nebo s, Eh, z menší zprávy, který Jsou větší Nad osmnáct set a. Tendle ten. Vočištěnej vlastně. Konverzaci tenhle. Ten vočištěnej kontext já. Nechci moc používat ten slovo kontext protože, tady máme jinej kontext.

**[01:27:47] - [01:27:54]**

Lukáš Kellerstein: Ale tu konverzaci. Ta se pošle do Ellemka. Ale v Tom agentovi pořád zůstává ten originální kontext,

**[01:27:55] - [01:28:06]**

Lukáš Kellerstein: což je výhoda, jo, protože Todle se za vás děje automaticky, ale furt máte jakoby ten tu zálohu toho, že tam máte celou tu konverzaci, kdežto když to budete dělat sami. Ten kontext Inženýring takzvaně.

**[01:28:07] - [01:28:19]**

Lukáš Kellerstein: Tak většinou celej ten kontext a tu konverzaci jakoby zkompaktujete nebo, proházíte a přijdete vo ty data tadydle V tom případě ne tadydle. V tom případě middleware u

**[01:28:19] - [01:28:24]**

Lukáš Kellerstein: se to děje. Ale teďkon zase pokažd pro každou zprávu, která je do toho Initiallm ka.

**[01:28:25] - [01:28:26]**

Lukáš Kellerstein: To je něco, co můžete chtít.

**[01:28:28] - [01:28:29]**

Lukáš Kellerstein: Nebo to chtít nemusíte.

**[01:28:32] - [01:28:49]**

Lukáš Kellerstein: Tak to je ten kontext. Pak jsou. To znamená nějaký redakty, masky, Blokování zahešování informací. Než to jde do toho nějakej anonymizační tůl, kterej vlastně pošle konverzaci s uživatelem. A teď vy budete chtít anonymizovat některý údaje.

**[01:28:49] - [01:28:51]**

Lukáš Kellerstein: Tak to je Guartril. Třeba

**[01:28:52] - [01:29:08]**

Lukáš Kellerstein: Tool Selection. Nějaký Tool Selector nebo Tool Emulater. Když budete potřebovat pustit toho agenta na ňákym prostředí kde Ty Touly nejsou úplně dostupný. Tak si tam dáte tenhle. Ten emulater a von bude emulovat. Vlastně jakoby chování toho toulu.

## Strana 43

**[01:29:09] - [01:29:13]**

Lukáš Kellerstein: V na produkci Máte databáze s reálnejma s reálnejma Datama.

**[01:29:14] - [01:29:33]**

Lukáš Kellerstein: Teďkon Budete to chtít nasadit nějakej staging prostředí. Nemáte tam tu databázi? Tak tam dáte, Bude tool emulátor a budete emulovat mokovat tu databázi Jo, nebo Tool select. Může to. Můžete si vybrat ten tůl nebo dávat nějakou předefinovanou sadu těch tůlů

**[01:29:33] - [01:29:38]**

Lukáš Kellerstein: Tomu v základě Na tom, vo čem se s ním bavíte? Jo, třeba

**[01:29:40] - [01:29:50]**

Lukáš Kellerstein: tak. A potom jsou tady agentury Tooly, file systém Shell Tool a to do list. Tohleto nechám na ten, eh, Deep agent. Protože tam to bude dávat větší smysl než to tady

**[01:29:50] - [01:29:53]**

Lukáš Kellerstein: pou než to tady vysvětlovat.

**[01:29:53] - [01:30:02]**

Lukáš Kellerstein: Takže, podívejte se na to tady. Třeba ten llminitial Tool Selection. My si myslim že, by vás že, by vás moh Eh, zajímat.

**[01:30:02] - [01:30:17]**

Lukáš Kellerstein: Jo, protože tím šetříte. Vlastně zase ty tůly a odpovídá to který tůly potřebuju na tudle tu votázku, tak to je zase Takovej ten Tool Selector. Já nevím, jestli jsem to tady ukazoval už, ale možná ne

**[01:30:18] - [01:30:23]**

Lukáš Kellerstein: antropic, protože túly prostě byly velkej problém, jednu dobu

**[01:30:24] - [01:30:31]**

Lukáš Kellerstein: Tůl srdč, tůl. Tak antropic přišel stůlem, kterej vyhledává relevantní tůly.

**[01:30:32] - [01:30:34]**

Lukáš Kellerstein: Jo, teď tady na to měli.

**[01:30:35] - [01:30:38]**

Lukáš Kellerstein: Todle není úplně vono. Já jsem chtěl Ten blockpost.

**[01:30:39] - [01:30:41]**

Lukáš Kellerstein: To je asi on.

**[01:30:42] - [01:30:58]**

Lukáš Kellerstein: Jo, tady na tom takový video dotovali ještě v opusu čtyry pět. Tak vlastně. Buď. Jste mu dávali všechny ty tůly a stálo vám to velký počet tokenů, protože pořád ste posílali těch třeba šedesát tůlů a nebo jste tam měl jenom Jeden tůl.

**[01:30:58] - [01:31:14]**

Lukáš Kellerstein: To se jmenovalo Tool Search Tool. A teď vy jste mu dali, co říká uživatel. A von měl v sobě ten list těch šedesát tůlů a z toho vám vrátil třeba relevantních. Pět, šest tůlů. A to teprve jste poslali do toho, Jo, takže

**[01:31:14] - [01:31:22]**

Lukáš Kellerstein: co bylo Jasný je, že to ušetřilo tokeny, co nebylo jasný? A co voni zkoumali je je rychlost toho odpovídání

## Strana 44

**[01:31:22] - [01:31:36]**

Lukáš Kellerstein: a zjistili, že je to nejenom jako levnější. Ale je to i rychlejší, protože ten model zase nemusí přemejšlet. Jako jestli potřebuje všechny tituly, urychlí tady tu komunikaci, takže jenom Tadydle je takovej blockpost.

**[01:31:37] - [01:31:50]**

Lukáš Kellerstein: Jo, Github. Třicet pět tulů, dvacet šest tisíc tokenů slek jedenáct tulů, Dvacet jedna tisíc tokenů. Ono když to takhle načtete, Tak nakonec je to nějakejch padesát Pět tisíc tokenů. A to je úplně jako zbytečný.

**[01:31:51] - [01:31:56]**

Lukáš Kellerstein: Takže tam je ten Tool s Electromidular, taky, Abyste něco takovýho mohli udělat v tom Lung Chain u.

**[01:31:58] - [01:32:08]**

Lukáš Kellerstein: Tak to by byly. A jeden z těch middel warů který, já, taky považuju za zásadní. Tak je tady, eh, Human in the Loop. Takže tadydle máme

**[01:32:09] - [01:32:16]**

Lukáš Kellerstein: middelwer kterej, eh, se bude bude, interaktovat toho agenta

**[01:32:17] - [01:32:31]**

Lukáš Kellerstein: pro tydlety Tůly pro jeden tůl. Druhej tůl, třetí tůl, Čtvrtej tůl. A tady se jenom říká jako, eh, interaktovat. Ano, neříká se ale nic moc, Jako co ten uživatel má? Jako

**[01:32:31] - [01:32:34]**

Lukáš Kellerstein: z čeho si má vybírat, nebo co se mu má říkat

**[01:32:35] - [01:32:42]**

Lukáš Kellerstein: a. Tadydle když, Se bude používat execute Tak dovolený rozhodnutí je schválit nebo rejectnout.

**[01:32:43] - [01:33:00]**

Lukáš Kellerstein: Takže, umíte si představit, že když se bude chtít vyvolat tůl Exekuce tak parametrem toho Túlu, bude Ten Sekwell příkaz. Takže ten Sekwell příkaz se vlastně jako ukáže tomu uživateli. A von bude moct říct Approvu nebo, a tadyhle je pak Jakoby popis toho

**[01:33:01] - [01:33:10]**

Lukáš Kellerstein: Human and the Loop. Takže se mu ukáže Sequel Execution requires Approval. Ukáže se mu ten sequel, příkaz a dá se mu na výběr schválit nebo odmítnout.

**[01:33:11] - [01:33:18]**

Lukáš Kellerstein: Pak tady bude send email a rozhodnutí má schválit, Editovat nebo odmítnout.

**[01:33:19] - [01:33:28]**

Lukáš Kellerstein: Jo, v tom editování bude dostane. Možnost, jako aby změnil ten email tam něco a zase tadydle. To bude nějakej titulek před tím, než se ho zeptáme,

**[01:33:29] - [01:33:33]**

Lukáš Kellerstein: tak eh, my, to tady budeme simulovat. Ale

**[01:33:34] - [01:33:37]**

Lukáš Kellerstein: Human and the Loop. Pardon za to scrollování. Zase.

## Strana 45

**[01:33:38] - [01:33:43]**

Lukáš Kellerstein: Já jsem tady chtěl ukázat. Tak tadydle jsou ty tůly vypsaný u toho agenta.

**[01:33:43] - [01:33:49]**

Lukáš Kellerstein: Já jsem chtěl spíš říct. Když se pustí ten exempl, tak se mu dá agent.

**[01:33:50] - [01:33:52]**

Lukáš Kellerstein: Takže. Já musím do toho Run Exampl.

**[01:33:53] - [01:33:55]**

Lukáš Kellerstein: Tak ještě o kousek tady.

**[01:33:56] - [01:34:06]**

Lukáš Kellerstein: Takže v tom run exemplu. Já se v terminálu zeptám. Mám pustit tenhle ten příklad. Já řeknu, Jo, teď se to začne pouštět. A teď tadydle je ten konflikt.

**[01:34:07] - [01:34:19]**

Lukáš Kellerstein: Tady Ten konflikt je tady jenom proto, abysme tam měli tu konverzaci tu zase Neni. Úplně důležitý. Důležitý je, že vyvol. Vyvolám toho agenta s ňákou zprávou s ňákym teda tím konfigem

**[01:34:20] - [01:34:25]**

Lukáš Kellerstein: a ošetřim že když mi přijde z toho modelu vlastně ten interapt.

**[01:34:26] - [01:34:30]**

Lukáš Kellerstein: Takže von mi ten ten most Vlastně, ten agent mi vrátí. Hele,

**[01:34:30] - [01:34:39]**

Lukáš Kellerstein: přerušuju svoje svoje vykonávání Zase to přichází z tý konfigurace toho, kdy tam bylo interapt a vyjmenovaný Na jakejch tůlech?

**[01:34:40] - [01:34:43]**

Lukáš Kellerstein: Tak já si z toho vemu proč se vlastně interaptnul.

**[01:34:44] - [01:34:50]**

Lukáš Kellerstein: A teď to předám tadydle Metodě Get Human Decision a předám mu ty data tý interrupce

**[01:34:51] - [01:35:00]**

Lukáš Kellerstein: a teďkon ten Get Human Decision Je jenom to, že mi v terminálu vypíše přesně jakoby co po mně Teda, chce. Takže mi vypíše tu hlavičku

**[01:35:01] - [01:35:02]**

Lukáš Kellerstein: toho interakt,

**[01:35:03] - [01:35:14]**

Lukáš Kellerstein: to co Bylo nastavený tady tudle hlavičku. Dá mi tam ten sekelo příkaz a dá mi tam ty možnosti. Jo, takže je tady na to metoda pomocná. Já Myslim že, je nahoře tady

**[01:35:15] - [01:35:21]**

Lukáš Kellerstein: nebo dole jo. Tady, Je Human Input get. Human Decision

**[01:35:22] - [01:35:34]**

Lukáš Kellerstein: Jo. Takže, Tady pak vidíte a je Tady vyprintováno jenom v terminálu. Vlastně, to, co Z čeho si mám vybrat? A tadydle se čeká vlastně na na ten můj, na to moje zadání do toho terminálu, co tam zadám.

## Strana 46

**[01:35:35] - [01:35:44]**

Lukáš Kellerstein: Takže když tam zadám a nebo approve, tak se to tak se to vrátí jako approof E. Jako Edit. Tak mi se mi to ještě zeptá. Co teda tam jako chci editovat.

**[01:35:44] - [01:35:46]**

Lukáš Kellerstein: Jo, tady co tam chci editovat

**[01:35:47] - [01:35:55]**

Lukáš Kellerstein: a jinak se mi vrátí. Tady je, pak je reject. Takže reject. A proč třeba tak

**[01:35:57] - [01:36:03]**

Lukáš Kellerstein: tak? A to je jednoduchý místo toho, že bych to dal do toho terminálu, tak samozřejmě můžu poslat.

**[01:36:04] - [01:36:14]**

Lukáš Kellerstein: Můžu poslat zprávu do sleku nebo něco takovýho? Jo, co je tady ale hezky udělaný je že když já pošlu, vlastně udělám ten interapt,

**[01:36:15] - [01:36:17]**

Lukáš Kellerstein: tak já toho agenta vlastně můžu zabít.

**[01:36:18] - [01:36:29]**

Lukáš Kellerstein: Von mi nemusí bejt někde v paměti toho Langenglishinitialepinitiallangenglish serveru. Dejme tomu. A to je to, co chci ukázat Teďkom Tady jsou praktický příklady. K tomu se chci teďkon dostat

**[01:36:29] - [01:36:38]**

Lukáš Kellerstein: Tak, eh, nemusim Vlastně V Langenglishinitialipiinitiallangenglish serveru. Pokuď ho Pustim. Tak ho nemusím tam nikde držet jako v tý paměti a čekat, než mi ten uživatel odpoví.

**[01:36:39] - [01:36:58]**

Lukáš Kellerstein: Jo, protože to by se vám taky mohlo stát, že tam čekáte na odpověď Čtyřiceti padesáti uživatelů. Sto uživatelů a najednou vám ten server Je přetíženej. A teď nedej Bože, pokuď to. Tenhle Ten server žije v ňákym prostředí jako je kuberneties kde v jakejkoli okamžik může bejt Ten server vlastně zabitej.

**[01:36:58] - [01:37:08]**

Lukáš Kellerstein: Tak najednou by se to zabilo a v tý. Takže by to zabilo paměť toho serveru a v tý paměti Držim tu komunikaci toho agenta, Takže bych přišel vo ty agenty

**[01:37:09] - [01:37:25]**

Lukáš Kellerstein: a pak by ten uživatel vodpověděl A najednou už by tam ten server, kterej čeká Neni, tak je to udělaný chytře. A je to udělaný tak, že v tom Czech Point u se vlastně jako řekne že se čekalo na odpověď uživatele. A ten může s umřít

**[01:37:25] - [01:37:37]**

Lukáš Kellerstein: v tý databázi. Kde mám vlastně ty konverzace? Tak Je tam ten krok. Čekáme na odpověď. A jakmile ta odpověď přijde, tak vlastně Von si znovu vytvoří novou instanci toho agenta,

**[01:37:38] - [01:37:48]**

Lukáš Kellerstein: nalouduje do něj vlastně ten sa. Vytvoří si ho v ten samej okamžik, Jakoby ve kterým umřel a předá mu tu odpověď. A on vlastně v tu chvíli pokračuje dál,

## Strana 47

**[01:37:49] - [01:37:52]**

Lukáš Kellerstein: Jo, Takže ty, ty, ty, eh,

**[01:37:53] - [01:37:59]**

Lukáš Kellerstein: rozhodnutí. Vlastně, nebo ty agenti, čekaj v tý databázi. To je ten Czech Point. To je ten bod,

**[01:37:59] - [01:38:12]**

Lukáš Kellerstein: Jo, A pak z toho bodu obnovy. Vlastně, vy ho obnovíte? Dáte mu tu odpověď a von pokračuje v tom běhu ale, není, nečeká nikde v nějaký paměti jako vodevřenej. Takže je to jako dobře udělaný.

**[01:38:14] - [01:38:18]**

Lukáš Kellerstein: Tak pojďme se teďkon podívat. Tadydle na ten na ten,

**[01:38:20] - [01:38:27]**

Lukáš Kellerstein: eh, to sou Ty Middlvé. To je ten prův v Repap.

**[01:38:28] - [01:38:32]**

Lukáš Kellerstein: Jo, já to mám vlastně jiný prezentaci. Jo, já to mám jiný prezentaci.

**[01:38:33] - [01:38:41]**

Lukáš Kellerstein: Tak jo, uděláme Za chvilku, pojďme si tady votevřít ještě jednu prezentaci, kterou tady pro vás mám. A to je tadydle té praktický příklady. Jo,

**[01:38:42] - [01:38:50]**

Lukáš Kellerstein: ty praktický Příklady sem se snažil dotlačit vopravdu do jako, opravdu, co nejvíc. Jakoby eh

**[01:38:51] - [01:38:53]**

Lukáš Kellerstein: produkčnímu prostředí. Co to jde?

**[01:38:55] - [01:39:00]**

Lukáš Kellerstein: Takže Máme tady eh, ňákejch, pět příkladů, jestli se nepletu.

**[01:39:09] - [01:39:09]**

Lukáš Kellerstein: Mm,

**[01:39:15] - [01:39:18]**

Lukáš Kellerstein: eh, teďka hledám vobrázek a nečtu si, co tady je

**[01:39:19] - [01:39:27]**

Lukáš Kellerstein: one Agent Real Job, to je jasný, Máme všechny Součástky už u sebe to je jasný? To je to, co jsme si ukázali.

**[01:39:28] - [01:39:41]**

Lukáš Kellerstein: Eh, kde? Agenti? Běžej v produkci to, že jsem se to snažil dotlačit do tý produkce. Ty skripty máte pustitelný. Ať je to tadydle. Nějakejch pět příkladů je tady. Jo, vysvětlíme si ty příklady stručně.

**[01:39:42] - [01:39:50]**

Lukáš Kellerstein: Ale chci ukázat, že každej ten příklad ste schopný pustit jako backend a frontend. Každej ten příklad má svoji webovou aplikaci,

**[01:39:51] - [01:39:58]**

Lukáš Kellerstein: ve který Vy jste schopný vlastně vytrigrovat toho agenta? Ten agent žije vlastně jako na bekend u.

## Strana 48

**[01:39:58] - [01:40:00]**

Lukáš Kellerstein: Jo, tadydle je dycky ten agent,

**[01:40:01] - [01:40:04]**

Lukáš Kellerstein: a takhle ta Struktura je společná pro všechny ty příklady.

**[01:40:05] - [01:40:11]**

Lukáš Kellerstein: Takže ty příklady se lišej. To co vlastně? Jakej problém tim agentem řešíte

**[01:40:11] - [01:40:14]**

Lukáš Kellerstein: ale, zároveň a to je, co co jsem se snažil ukázat.

**[01:40:15] - [01:40:18]**

Lukáš Kellerstein: Jak je ten agent, jako kde žije?

**[01:40:19] - [01:40:23]**

Lukáš Kellerstein: Jo, A Teďkon. Eh, by bylo vhodný právě tadydle

**[01:40:30] - [01:40:31]**

Lukáš Kellerstein: ukázat jeden.

**[01:40:32] - [01:40:34]**

Lukáš Kellerstein: Já se vrátim k těmhle těm slide

**[01:40:38] - [01:40:40]**

Lukáš Kellerstein: Tak tady. Je ten dokr. Tady

**[01:40:40] - [01:40:52]**

Lukáš Kellerstein: ten agent žije jako jiný. Eh, třeba v kubernetýs, většinou, byste měli ty vaše řešení zakládat na kubernetisu to. Znamená že,

**[01:40:52] - [01:41:01]**

Lukáš Kellerstein: příklad vo autě exeku nebo trigruje job V kubernetisu a tam je spuštěnej Ten agent agent

**[01:41:02] - [01:41:05]**

Lukáš Kellerstein: vlastně vyplní ten úkol a umře jako ten job.

**[01:41:06] - [01:41:19]**

Lukáš Kellerstein: Jo, a teď. Předtím, než ten job umře, tak ten výsledek se pošle. Vlastně nebo někam uloží do ňáký databáze takže. Tam máte třeba eh, ukázku, na to na ten příklad vo autě budeme. Si to Ještě si to ukážeme

**[01:41:20] - [01:41:37]**

Lukáš Kellerstein: Pokuď Je tam. Ale třeba příklad Wor Shop U. Zase tam je nějakej chat s uživatelem, tak je pravděpodobně lepší aby to žilo vlastně jakoby ve Webovym serveru. Takže tady pak máte deployment a servisu normálně webovýho serveru. App I serveru Fast langenglishinitialapiinitiallangenglish

**[01:41:37] - [01:41:50]**

Lukáš Kellerstein: a tam vlastně ten agent. To jakoby vytrigrujete v tom Endpoint u A Von pak jakoby vrátí tu odpověď tomu Langenglishinitialuinitiallangenglish. Jo, a zase ten Endpoint jako skončí. Nebo ta exekuce toho endpoint u skončí.

**[01:41:50] - [01:41:58]**

Lukáš Kellerstein: Pak sou tam ňáký. Je. Tady bankovní příklad to. Znamená je, tady agent kterej, Hledá jako podvody v bance.

## Strana 49

**[01:41:59] - [01:42:01]**

Lukáš Kellerstein: A to je nastavený jako Crohn Job.

**[01:42:01] - [01:42:19]**

Lukáš Kellerstein: Takže ve dvě ráno, dycky se pustí ten job, ten agent prostě Začne procházet ty transakce. Jo, tam prochází dvě, tři hodiny. Nebo vy vytrigrujete těch agentů prostě stovky a oni začnou procházet různý typy účtů A tak dále. A pak zase všechny poumíraj. Jo,

**[01:42:20] - [01:42:30]**

Lukáš Kellerstein: a potom jsou tady aerolinky. To je zase chat s uživatelem, kde on se zruš, Ruší selet. A teď vy dáváte tomu uživateli možnost? Ať se přebookuje.

**[01:42:31] - [01:42:45]**

Lukáš Kellerstein: A teď von v tom chat u teda s tím agentem řešit Kam se chce přebook? Ovat, kdy chce letět a tak dále. Tak zase to je dobrý, aby Ten agent žil v tom aplikační nebo, v tom Langenglishinitialapiinitiallangenglish serveru, aby si s tím to langenglishinitialuinitiallangenglish mohlo vlastně jako povídat.

**[01:42:47] - [01:42:59]**

Lukáš Kellerstein: Tak to sou ty čtyry příklady a tady mám ještě Personal Assistant. Ten Vi. Vidim, že mi v tý databázi chybí. A to je na paměť, jestli se nepletu. Takže, to bysme si ukázali,

**[01:43:00] - [01:43:01]**

Lukáš Kellerstein: Já teď se vrátím zpátky.

**[01:43:04] - [01:43:15]**

Lukáš Kellerstein: Tak, eh, kdy je teda jeden agent dost? Jo, protože my se pořád pohybujeme v Luncheinu, to je jeden agent. Jenom tak na jaký? Use Case Y. Vám to stačí.

**[01:43:15] - [01:43:31]**

Lukáš Kellerstein: Když Máte jakoby jeden úkol v jedný doméně. Jo, zabokuj auto, triážuj tendle Ten alert vo čem je tenhle ten alert něco takovýho? Když To má tři až osm tůlů. Nějakej takový rozpětí. Ne, když jich má jako třicet.

**[01:43:32] - [01:43:35]**

Lukáš Kellerstein: Nějaký malý modely se v třiceti tůlech ztratěj,

**[01:43:36] - [01:43:50]**

Lukáš Kellerstein: Eh, řešíte, Jeden případ v jednom okamžiku takže, jednoho zákazníka jeden alert jeden, booking Jo, nikdo neříká, že nemůžete řešit třicet zákazníků současně ale, Třicet zákazníků řeší třicet agentů.

**[01:43:51] - [01:44:05]**

Lukáš Kellerstein: Eh vobjednávky. Který, Maj, eh kde, se, měněj vlastně ty kroky. Jo, to znamená, že případ vod případu. Ten model si vybírá. Jaký teda kroky? Má dělat? Typickej příklad je Ta

**[01:44:05] - [01:44:21]**

Lukáš Kellerstein: Zrušil se let. Vy máte čet s za zákazníkem a zákazník? Vlastně, jako si vybírá jiný lety. A teď se vás bude ptát jako na různý otázky. Ten proces tam není úplně jako. Jasně definovanej. Von se v tom procesu může vracet zpátky.

## Strana 50

**[01:44:21] - [01:44:31]**

Lukáš Kellerstein: Jo, takže tam je dobrý mít třeba nějakýho takovýho agenta. Todle to možná někomu nedávaj smysl. U toho langgrafu si to vysvětlíme víc.

**[01:44:32] - [01:44:48]**

Lukáš Kellerstein: Eh, A nebo děláte ňáký riskantní akce to, znamená. Potřebujete počkat na ňákýho uživatele třeba? Ten uživatel tam řešíte ten. Booking a Von se něco zeptá a teď ten ňáký ten si nebude jistej, tak se zeptá nebo vytrigruje ten Human in the loop. A zeptá se ňákýho

**[01:44:50] - [01:44:52]**

Lukáš Kellerstein: jo. Teď, to je mi tady zhasla Obrazovka,

**[01:44:53] - [01:45:02]**

Lukáš Kellerstein: Už se rozsvítila. Eh, tak se zeptáte ňákýho interního zaměstnance toho letiště nebo, toho toho kdo, dělá řeší ty letenky jo takže? Human, and The Loop,

**[01:45:04] - [01:45:17]**

Lukáš Kellerstein: Tak a pro jiný procesy. Je tady prostě. Když máte nějakej fixní proces, jako je, třeba, eh, jako je braní hypotéky, jo, Nebo Máte ňákej dlouhodobej task jako, děláte ňákej research prostě napříč

**[01:45:18] - [01:45:28]**

Lukáš Kellerstein: vědeckejma dokumentama jo tak. Na To, je zase deep Agents Na ten fixní proces i langgraf. Ještě si budem vysvětlovat. Jenom dávám příklady Jaký. Sou ty jiný alternativy,

**[01:45:28] - [01:45:34]**

Lukáš Kellerstein: nebo budete chtít obs řešit pět set dokumentů najednou Tak na to zase není úplně dobrej jeden agent.

**[01:45:34] - [01:45:46]**

Lukáš Kellerstein: A nebo nebudete potřebovat žádnej judgement Žádný. Langenglishinitialapiinitiallangenglish Jo Žádný, Ko tak, pak je zbytečný úplně dělat nějakýho agenta. A je mnohem lepší mít normálně čistej kód.

**[01:45:47] - [01:45:50]**

Lukáš Kellerstein: Ne necpat všechno do toho initiallelem Ka jo, tak jenom zase,

**[01:45:50] - [01:45:55]**

Lukáš Kellerstein: abysme si to vyspecifikovali. Tak máme tady ty příklady. Já teďkon,

**[01:45:56] - [01:46:00]**

Lukáš Kellerstein: eh, s váma doprojdu. A tadydle máte dva příklady

**[01:46:00] - [01:46:07]**

Lukáš Kellerstein: Na exercise, kdybyste si jako Chtěli navnímat tydle ty příklady a pak si řekli. Tak já si to chci vyzkoušet.

**[01:46:08] - [01:46:16]**

Lukáš Kellerstein: Tak tadydle máte dva takovýdle jako příklady, na kterejch si to můžete vyzkoušet. Máte je tam uvedený v tom rýdmí.

**[01:46:20] - [01:46:34]**

Lukáš Kellerstein: Tak Todle to nechám bejt model. Pro Tak teďkon, eh, kde to můžete pouštět. Takže můžete to pouštět jako normální scripty. Takže přes

## Strana 51

**[01:46:34] - [01:46:40]**

Lukáš Kellerstein: def, jo? Jako normální frontend a back end pustíte jako ju v run a Běží vám, to

**[01:46:40] - [01:46:53]**

Lukáš Kellerstein: nebo z toho můžete udělat kontejner. To je to, právě, že jsem se to snažil dotlačit do co nejvíc produkčního řešení Takže vy tady každej ten bekend nebo frontend má normálně Docker file. Takže jste schopný z toho udělat?

**[01:46:54] - [01:46:58]**

Lukáš Kellerstein: Jste ten agent, Jste z toho schopný udělat ten Docker kontejner.

**[01:46:59] - [01:47:00]**

Lukáš Kellerstein: A

**[01:47:00] - [01:47:08]**

Lukáš Kellerstein: abysme to byli schopný pustit ňákym kubernetýsu a. Vy jste to kubernetýs měli vlastně k dispozici a Nemuseli, jste si ho někde

**[01:47:08] - [01:47:25]**

Lukáš Kellerstein: někde vymejšlet? Jak. Jak to kuberneties získáte, Tak se vám tady udělal lokální kubernetice. To znamená, že máte tady rýdmy, Kde v něčem jako je třeba ten Macbook. Třeba na pod menu nebo v dokru si pustíte tady k tři D,

**[01:47:26] - [01:47:35]**

Lukáš Kellerstein: který vám vlastně Vyspinuje kubernetýz. Takže já. Když tady mám podmená, tak buď použijete tady kain jako kubernetiz. To je jeden způsob

**[01:47:36] - [01:47:44]**

Lukáš Kellerstein: a nebo se tady vyspinujou K tři dé kontejnery. Takže tady někde je. Teďkon Lang Chain Agents.

**[01:47:45] - [01:47:48]**

Lukáš Kellerstein: Tak teď mi to já jsem na to kliknul, tak mi to tady přeskočilo.

**[01:47:52] - [01:47:54]**

Lukáš Kellerstein: Ehm, jo, dolů.

**[01:47:56] - [01:47:59]**

Lukáš Kellerstein: Tady Lunchan Agents, tady. Jo,

**[01:48:00] - [01:48:06]**

Lukáš Kellerstein: to znamená, že von si votevře kubernetýz a dá si tady vlastně tři noudy si tady udělá takhle

**[01:48:08] - [01:48:20]**

Lukáš Kellerstein: Jo server. Agent jedna, agent dva a agent Lb. Teď nevím, co je tenhle ten poslední, ale jeden je jako Master. No, Master a druhý sou jako

**[01:48:21] - [01:48:28]**

Lukáš Kellerstein: každopádně todle. To je jeden kuberantý z klastr a vy se do něj ste schopný připojit třeba Tadydle aplikací headlemp.

**[01:48:28] - [01:48:34]**

Lukáš Kellerstein: A já. Když si to vlastně tady na to kliknu, tak teď mi tady žádnej neběží, takže my si ukážeme, jak to pustit,

## Strana 52

**[01:48:36] - [01:48:38]**

Lukáš Kellerstein: Tak máme tady Rýdmí.

**[01:48:39] - [01:48:44]**

Lukáš Kellerstein: Teď je tady tadydle. Máte ukázaný, co si k tomu případně máte jako doinstalovat

**[01:48:45] - [01:48:49]**

Lukáš Kellerstein: a důležitý teďkon pro mě, je, abych já to pustil

**[01:48:50] - [01:48:58]**

Lukáš Kellerstein: také. Tři d klaster list a. Pak je tady a tady někde puštění

**[01:49:01] - [01:49:06]**

Lukáš Kellerstein: tak. Já se tady na K tomu podívám. K tři D Klastr list.

**[01:49:07] - [01:49:13]**

Lukáš Kellerstein: Vidím, že tam mám ten jeden vlastně kubernetický cluster tady a já ho můžu ká tři D.

**[01:49:14] - [01:49:16]**

Lukáš Kellerstein: Eh, klastr.

**[01:49:18] - [01:49:19]**

Lukáš Kellerstein: Teď tady byl start.

**[01:49:21] - [01:49:27]**

Lukáš Kellerstein: Tak, Create s tím Konflik Class Cluster Teďka. Jaml mi ho vytvoří

**[01:49:27] - [01:49:30]**

Lukáš Kellerstein: a já jsem měl, za to, že tady byl i start.

**[01:49:35] - [01:49:39]**

Lukáš Kellerstein: Tak a teď. Já tady nevidím Teďka rychle. Ten příkaz na start.

**[01:49:41] - [01:49:51]**

Lukáš Kellerstein: Nevím, proč. Jo, tady je k vytvoření. Jestliže neexistuje ten klastr, tak použijete tenhle komand. Jestliže existuje a vrátí vám ten

**[01:49:52] - [01:49:56]**

Lukáš Kellerstein: Cluster list, už nějakej list, takže tenhle ten

**[01:49:56] - [01:50:02]**

Lukáš Kellerstein: vlastně, To se vrátilo, Mě Tak použijete k tři dé Cluster start. A jenom ho nastartujete. Jo,

**[01:50:03] - [01:50:04]**

Lukáš Kellerstein: no, teď jsem tady. Blbim Tom

**[01:50:07] - [01:50:15]**

Lukáš Kellerstein: start. Tak Já to ká tři. D Klaster. Start lang Chain Agents

**[01:50:16] - [01:50:23]**

Lukáš Kellerstein: Tak. Teď on se vám nastartuje vy. Tím pádem uvidíte tady že, se pouští Tady na tý na týdle, na tý straně.

**[01:50:26] - [01:50:27]**

Lukáš Kellerstein: Tak bek

**[01:50:28] - [01:50:38]**

Lukáš Kellerstein: ať si pustějete tři noudy a celej zelenej. Takže nakonec tady mám ten Lang Chain agent. Tady je Unavailable. Když bych to tady někde refresh nul nějakým způsobem,

## Strana 53

**[01:50:39] - [01:50:40]**

Lukáš Kellerstein: tak je aktiv.

**[01:50:41] - [01:50:53]**

Lukáš Kellerstein: Já tím pádem se do něj můžu kliknout. A najednou vidím, že tam mám všechny ty pody a servisy. A Node A prostě se k tomu chovám úplně stejně jako k Nějakýmu k jakýmukoliv jinýmu kubernetý z klastru.

**[01:50:54] - [01:51:07]**

Lukáš Kellerstein: To znamená, že jsem schopnej tam, eh, dá brát nódy, konfigurovat, nasazovat a tak dále, a tím pádem tadydle. Můžu ty vlastně ty, eh, příklady do toho nasadit

**[01:51:08] - [01:51:15]**

Lukáš Kellerstein: tadydle v tý složce Keites máte všechny. Ty resource y pro ten kubernetýs Včetně Name Space u

**[01:51:15] - [01:51:20]**

Lukáš Kellerstein: A pustíte. Vlastně jenom ten deploj. Jo, Takže tadydle v tom rýdmí, pak zase máte ukázaný

**[01:51:23] - [01:51:38]**

Lukáš Kellerstein: tak inkuberneties, jak to pustit. Tak tady pak máte jak vybildit jednotlivý Ty, ty image E a pak Pustitlinitial Apply a von to do toho nasadí, takže pojďme si zkusit schválně. A teď si nepamatuju, jestli tam už ty

**[01:51:39] - [01:51:44]**

Lukáš Kellerstein: všechny name Space Y a tak. Mám tadydle zdroje. Name Spacey,

**[01:51:45] - [01:51:49]**

Lukáš Kellerstein: tak tadydle Není ten automotiv. Tak si to aspoň ukážeme, jak to tam dostat.

**[01:51:50] - [01:51:56]**

Lukáš Kellerstein: Takže tadydle v tom, eh, i test. Takže já pak vlastně pudu Do toho,

**[01:51:58] - [01:52:02]**

Lukáš Kellerstein: C. D. Padesát practical. Pudu do toho automotive

**[01:52:04] - [01:52:11]**

Lukáš Kellerstein: Tak a tadydle pustim Vlastně to Langenglishinitialqcinitiallangenglish T l apply kejtess

**[01:52:15] - [01:52:21]**

Lukáš Kellerstein: tak a myslím si, že todle mi snad bude stačit. Teď si nepamatuju, co tam mám. Jako defaultní

**[01:52:23] - [01:52:25]**

Lukáš Kellerstein: Initialqc T, L, ale uvidíme,

**[01:52:44] - [01:52:46]**

Lukáš Kellerstein: Já bych chtěl viděl Ten kontext

**[01:52:52] - [01:52:53]**

Lukáš Kellerstein: jel.

**[01:52:54] - [01:52:55]**

Lukáš Kellerstein: Eh, kontex.

## Strana 54

**[01:52:56] - [01:52:57]**

Lukáš Kellerstein: Current Context.

**[01:52:59] - [01:53:04]**

Lukáš Kellerstein: Jo, tak vono to Běží. Do Open Shift. U tam úplně ne. Nepotřebuju.

**[01:53:05] - [01:53:08]**

Lukáš Kellerstein: Naštěstí ten klastr neběží. Takže to je dobrý.

**[01:53:13] - [01:53:18]**

Lukáš Kellerstein: Tak ukážu. Když tak, eh, tak ukážeme to Takhle ukážu klód,

**[01:53:19] - [01:53:26]**

Lukáš Kellerstein: Pustíme si klot a zeptáme se ho. My budeme mít tu asi tu hodinu vo tom klóru. Podle toho, jak to tam vypadalo,

**[01:53:27] - [01:53:45]**

Lukáš Kellerstein: tak už mu takhle řekneme i want two select Dlang Chain Agents, Eh, kubernetý k tři. D

**[01:53:46] - [01:53:55]**

Lukáš Kellerstein: Two My Q. Ctl Context And Deploidis tak

**[01:53:56] - [01:54:03]**

Lukáš Kellerstein: já. Bych Tady mohl q tady je Kontex, Tak Todle je von.

**[01:54:04] - [01:54:07]**

Lukáš Kellerstein: Ale todle je kontext k tři D Agents.

**[01:54:09] - [01:54:11]**

Lukáš Kellerstein: Já bych chtěl asi změnit konflikt.

**[01:54:14] - [01:54:15]**

Lukáš Kellerstein: Kontext, Current.

**[01:54:19] - [01:54:20]**

Lukáš Kellerstein: Ehm,

**[01:54:31] - [01:54:36]**

Lukáš Kellerstein: tak kontextway to mě Jako nezajímá kontext.

**[01:54:38] - [01:54:44]**

Lukáš Kellerstein: Lang Chain Agents Cat Pots.

**[01:54:46] - [01:54:51]**

Lukáš Kellerstein: Ježiš, já jsem na. Měl to vyhledávání qb City El

**[01:54:54] - [01:54:59]**

Lukáš Kellerstein: Tak. Todle Ale, já chci name Space mě jako nezajímá. Chci Get Pots.

**[01:55:02] - [01:55:09]**

Lukáš Kellerstein: Jasně, a to byl Default a Name Space, kterej se tady používá, tak byl automotiv, jestli se nepletu.

**[01:55:10] - [01:55:12]**

Lukáš Kellerstein: Jo, ale žádný resorty tam nejsou.

**[01:55:13] - [01:55:19]**

Lukáš Kellerstein: Takže já bych to někoho chtěl nadeplojovat do toho kontextu, takže bych pustil kontext

## Strana 55

**[01:55:21] - [01:55:23]**

Lukáš Kellerstein: a teď bych tam pustil to apply

**[01:55:26] - [01:55:33]**

Lukáš Kellerstein: Všechno. V káčku k osum s deple is done

**[01:55:34] - [01:55:46]**

Lukáš Kellerstein: Tak. Von už nadeploval za mě rychlejší než já teď vidíte. Že tady je Nam Space auto najednou. Třicet osm, vteřin starej. A když na něj kliknu, tak pak tady vidim všechny ty pody, který Tady jsou nadeplejovaný.

**[01:55:46] - [01:55:57]**

Lukáš Kellerstein: Takže vidíte, že tady dvakrát na dvě instance bekend u jeden frontend a jedna databáze. Jo, to odpovídá tomu, co vlastně Ten projekt, nebo ten příklad, jako potřebuje.

**[01:55:58] - [01:55:59]**

Lukáš Kellerstein: To všechno tam máte.

**[01:56:01] - [01:56:13]**

Lukáš Kellerstein: Tak a teďkom Von mi udělá port forwarding abych já se dostal vlastně na to na ten fronten toho příkladu. A je tady na osmdesát osmdesát. Jedna portů se mi to vodevře

**[01:56:13] - [01:56:19]**

Lukáš Kellerstein: takže já pak z toho Usoudim. Lokál, host, osmdesát, osmdesát jedna.

**[01:56:20] - [01:56:23]**

Lukáš Kellerstein: A vidím tady ten. To je vlastně pro tenhleten případ.

**[01:56:23] - [01:56:30]**

Lukáš Kellerstein: A teď tady máme nějakej uživatelskej customer Request Hele, sem Jana Nováková. Můj Tiguan. S nějakým vinem

**[01:56:31] - [01:56:48]**

Lukáš Kellerstein: se mu rozsvítila Czech Engine, zkontroluj si motor. Ta ta kontrolka a můj kód Reader Ukazuje padesát nula. Čtyři, dvacet. Je to bezpečný řídit můžu to. Přivíst Příští tejden a můžete se kouknout jestli tam nejsou, ňáký,

**[01:56:48] - [01:56:56]**

Lukáš Kellerstein: kterýkoli takový Ty svolávací akce na moje auto. A teď mi to vlastně pošlete do toho.

**[01:56:57] - [01:57:08]**

Lukáš Kellerstein: To, co se stane, je vlastně tady jenom ukázaný, jenom Abyste jako, cháp, si mohli přečíst, co se stane. My si to ukážeme v tom kubernetýsu. To znamená, že tadydle se podíváme na,

**[01:57:10] - [01:57:12]**

Lukáš Kellerstein: eh, Klastr.

**[01:57:13] - [01:57:21]**

Lukáš Kellerstein: Já budu chtít, Jo, ten Hemspace auto. Tadydle jsou ty pody všechny? Jo, žádný eventy nenastaly.

**[01:57:21] - [01:57:23]**

Lukáš Kellerstein: A teďka, když na to kliknu,

## Strana 56

**[01:57:26] - [01:57:31]**

Lukáš Kellerstein: vodešlu to tak todle. To je Job Starting. To znamená, že Teď by se mi tady mělo ukázat.

**[01:57:32] - [01:57:42]**

Lukáš Kellerstein: Jo, Service Adviser jako agent tadydle, ten Teďkon Pustil devět sekund a. Teď tady něco dělá já. Nevím můžu, kliknout můžu. Se kouknout tady na logi

**[01:57:43] - [01:57:56]**

Lukáš Kellerstein: jo? Teď? Tady vidím vlastně Get Open Recall. Jo, teď, Von se tady kouká na do databáze na recall, vobjednávky a tak dále A odesílá vlastně výsledek,

**[01:57:57] - [01:58:00]**

Lukáš Kellerstein: Jo, a Teď, já bych v tom initialuinitial měl vidět.

**[01:58:02] - [01:58:09]**

Lukáš Kellerstein: Hello, Mrs. Nováková. Vehicly safe to drive it this code medium severity indicated need ripper, bla Bla, bla.

**[01:58:09] - [01:58:14]**

Lukáš Kellerstein: Zalogovali jsme vás do tadydle na ten datum Na tenhle ten čas.

**[01:58:15] - [01:58:19]**

Lukáš Kellerstein: Jo, a teďkon tadydle je. Eště jestli se nepletu,

**[01:58:24] - [01:58:27]**

Lukáš Kellerstein: myslím si, že u tohodle toho ještě byl jeden jako Slash

**[01:58:28] - [01:58:46]**

Lukáš Kellerstein: Initialurlinitial. Adresa, kde jste mohli vidět ty vobjednávky, Tak jenom, eh, Srdc, Ipi mejn Loud api request Langenglishinitialapiinitiallangenglish Held

**[01:58:48] - [01:58:49]**

Lukáš Kellerstein: Ups.

**[01:58:52] - [01:58:54]**

Lukáš Kellerstein: Ne, nevidím co tady

**[01:58:58] - [01:59:05]**

Lukáš Kellerstein: nevidím. To tady. Myslím si, že to tady bylo, ale teď to tady nevidím, Jo, admin. Jo, to je reset.

**[01:59:07] - [01:59:09]**

Lukáš Kellerstein: Initialapiinitial. Held Langenglishinitialapiinitiallangenglish request.

**[01:59:13] - [01:59:20]**

Lukáš Kellerstein: Mm, ne, já myslím, že to by tady na to bylo tlačítko, někde to nevadí,

**[01:59:21] - [01:59:34]**

Lukáš Kellerstein: tak jsou tady dva příklady. Teda, takže to si můžete vyzkoušet jenom abyste se dostali s těma agentama, když už si ukazujeme co Nejblíž produkci. Jak to pravděpodobně budete nasazovat jo. A, todle to je teda automotiv

**[01:59:35] - [01:59:45]**

Lukáš Kellerstein: který, budou chtít tadydle ten e Commerce Což, je vlastně To nasazení přes přes, Eh, no, this one

**[01:59:47] - [01:59:52]**

Lukáš Kellerstein: přes webovej server. To znamená, že tadydle pak nebudu mít. Vidíte, že tady ten agent vlastně jako není.

## Strana 57

**[01:59:53] - [02:00:02]**

Lukáš Kellerstein: Je schovanej v tom bekend U A tadydle je implementace toho agenta. Takže používá to ten tak, jak jsme si to ukazovali, Create agent jo,

**[02:00:03] - [02:00:06]**

Lukáš Kellerstein: a tak dále. Ale žije to vlastně v tom bekend U.

**[02:00:06] - [02:00:18]**

Lukáš Kellerstein: A teď ten důvod má to tady. Store Initialmcpinitiallangenglish server, Takže používáte ňákou databázi tomu? Agentovi jsme udělali initialmcpinitial server ten. Initialmcpinitial server. Je dukkerfile. Je. To teda streameble

**[02:00:19] - [02:00:30]**

Lukáš Kellerstein: Langenglishinitialhttpinitiallangenglish jo Server je to Normálně nasazený jako server. Takže pak budeme mít v tom kubernetics backhand a píčko frontend a budeme mít initialmcpinitial server

**[02:00:31] - [02:00:38]**

Lukáš Kellerstein: jo. A, zase všechno To je schovaný takhle hezky v tom kubernetýsu. On mi to tady teďko nasadí. Takže my tady pak uvidíme

**[02:00:39] - [02:00:41]**

Lukáš Kellerstein: v tom Name space u Tady Shop.

**[02:00:42] - [02:00:47]**

Lukáš Kellerstein: V tom shop U Zase tady uvidíme v těch bodech. Jo Backhand, backhand.

**[02:00:48] - [02:00:54]**

Lukáš Kellerstein: Tak máme tady jeden backhand, druhej bekend frontend databázi Stor,

**[02:00:55] - [02:01:03]**

Lukáš Kellerstein: Což je vlastně ten initialmcpinitial server. Jo, takže backhand Front and databáze Druhej backhand a startem. Backhand je vždycky dvakrát.

**[02:01:03] - [02:01:08]**

Lukáš Kellerstein: Tak je to tam Hlavně z toho důvodu, aby případně jste si mohli vyzkoušet,

**[02:01:09] - [02:01:16]**

Lukáš Kellerstein: že když jeden ten server zabijete, tak třeba ten tu ke ty konverzaci že se vám načítaj z tý databáze tak,

**[02:01:17] - [02:01:20]**

Lukáš Kellerstein: abyste si to mohli vyzkoušet zároveň Je to dobrý,

**[02:01:21] - [02:01:37]**

Lukáš Kellerstein: eh, vlastně vidět, že každej ten request Může přistát na jinym bekend u. A stejně vám to funguje. Jo, neni. Nejste odkázaný na nějakej jeden jako backen, na kterym všechny ty Uživatelé musej přistávat. Nemáte tam žádnou sešnu, kterou byste museli držet.

**[02:01:40] - [02:01:46]**

Lukáš Kellerstein: Tak Pojďme si to teda ukázat V Tom Initialuinitial. Já myslím, že to Má osmdesát, osmdesát, dva.

## Strana 58

**[02:01:47] - [02:01:56]**

Lukáš Kellerstein: Tak. A to je Trail. Takže to je ňákej outdoor shop tady. Mám Nějakou svoji kartu tadydle Si můžete založit Novýho Shopera. Tím získáte nový ídéčko

**[02:01:56] - [02:02:14]**

Lukáš Kellerstein: tady. Máte ukázaný ňáký tady dotazy který můžete, tady zkusit poslat takže potřebuju, Tady ňáký trail running shoes Jo, a teď vidíte vlastně ty akce, který von vidě jako dělá, že si hledá ty produkty, vrací se ty produkty z tý databáze A pak vám tady doporučí něco.

**[02:02:15] - [02:02:19]**

Lukáš Kellerstein: Jo, takže tím pádem vidíte, že tady není žádnej novej job.

**[02:02:20] - [02:02:25]**

Lukáš Kellerstein: Jo, a všechno se to odehrává, vlastně v tom Bekend U. Takže když se do toho Bekend u podíváte do těch logů,

**[02:02:26] - [02:02:33]**

Lukáš Kellerstein: tak tady pak vidíte. Tady. Nevím, jestli to je Zrovna v tomhle tak. Vypadá to, že v tomhle se ten agent nepustil.

**[02:02:34] - [02:02:41]**

Lukáš Kellerstein: Takže tady bych neměl zavřít. Měl bych jít zavřít, Měl bych jít do toho druhýho. A v tom druhym bych měl vidět.

**[02:02:41] - [02:02:47]**

Lukáš Kellerstein: Tak, a tady už to vidím. Shopper. Jo, a už tady vidím prostě Get Product se volalo.

**[02:02:48] - [02:02:50]**

Lukáš Kellerstein: A tady někde. Když to skoro nahoře

**[02:02:50] - [02:03:01]**

Lukáš Kellerstein: tak tady je háj. Jo, tady je ten ten, co co vlastně po mě chtěl. Tady je pak. Vlastně, co se tady stalo a tak dále a tak dále. Tady Vidíte toho agenta? Vlastně, jako,

**[02:03:01] - [02:03:03]**

Lukáš Kellerstein: eh, vidíte ho.

**[02:03:04] - [02:03:09]**

Lukáš Kellerstein: Er, executelyho v tom, eh, webovým initialapiinitial.

**[02:03:11] - [02:03:18]**

Lukáš Kellerstein: Tak, a teď vy na to můžete navázat. Takže tadydle, jestli přicházej ty levnější v modrý,

**[02:03:19] - [02:03:30]**

Lukáš Kellerstein: Jo, tadydle. Protože von vám nabídnul dvě jedny dražší, Jedny levnější. Tak vy mu pak říkáte ty levnější máte v modrym a jo, ve Čtyřicet tady. Co jsou v modrym? Každopádně, bla, bla, bla. Jo, a teď

**[02:03:31] - [02:03:34]**

Lukáš Kellerstein: tak vložme. Vložme je do tý karty.

**[02:03:34] - [02:03:38]**

Lukáš Kellerstein: Jo, a teď von Zase tady se mi to objeví v tý kartě.

## Strana 59

**[02:03:39] - [02:03:40]**

Lukáš Kellerstein: Jo,

**[02:03:43] - [02:03:54]**

Lukáš Kellerstein: tak a teď se vás na něco zeptám a takhle s ním můžete vlastně Jako komunikovat. A máte tady nějakej chat? Kde se to pouští ten agent Na tom Bekend? U je to teda krátkodobě běžící

**[02:03:55] - [02:04:08]**

Lukáš Kellerstein: jako agent který vlastně vám nevadí, kdyby náhodou tam jako někde upad. Vy tu konverzaci máte v tom stóru? Takže i kdyby ten kubernetý se rozhod Vlastně ten server zabít.

**[02:04:09] - [02:04:21]**

Lukáš Kellerstein: Tak když ten request přistane znova jako na jinym serveru, tak zase on si to z toho Czech Pointru načte, Protože má zase všechny ty kroky a. A tý konverzace. Takže tohle. To by mělo bejt v pohodě.

**[02:04:23] - [02:04:26]**

Lukáš Kellerstein: Tak, a pak sou tady ty Další příklady. Ty, já už teda pouštět nebudu.

**[02:04:28] - [02:04:41]**

Lukáš Kellerstein: Ale je to teda vo tom, že třeba tadydle ten Fraud Detection pro tu banku je To teda Cronjob. V tom kubernetice a tadydle Pro ty Aerolinky. Je to teda ňákej deployment service takže. Nějakej webovej server jo,

**[02:04:43] - [02:04:51]**

Lukáš Kellerstein: Je, tady Teda, ještě jeden příklad na ten personal. Assistant Memory. To je vyloženě pro to, abysme demonstrovali tu dlouhodobou paměť.

**[02:04:52] - [02:05:08]**

Lukáš Kellerstein: Takže je to proto je to osobní asistent. Takže proto tam máte chat, Ve kterym se pamatuje. Nejenom ta konverzace, ale máte tam i napříč těma konverzacema, demonstrovanou tu paměť jako dlouhodobou. Takže si s ním otevřete jeden chat

**[02:05:09] - [02:05:19]**

Lukáš Kellerstein: tam napíšete. Jak se jmenujete, Co máte za auto a pak vodevřete novej chat A tam se ho zeptáte, jak se jmenuju. A co mám za auto? A von to bude vědět. Vlastně napříč těma chatama,

**[02:05:23] - [02:05:32]**

Lukáš Kellerstein: Tak dobře, To by byl Lang Chain. Já si myslím, že dneska by to stačilo. Já si myslím, že příští hodinu bysme začli. Ten langgraf.

**[02:05:33] - [02:05:35]**

Lukáš Kellerstein: Máme tam ještě Deep Agents.

**[02:05:35] - [02:05:42]**

Lukáš Kellerstein: Já si myslím, že to když to vystačí, tak na tu jednu další hodinu.

**[02:05:43] - [02:05:48]**

Lukáš Kellerstein: Takže bysme udělali to plán by Byl teda následující. Já se kouknu, jak to dopadlo tady.

## Strana 60

**[02:05:48] - [02:05:51]**

Lukáš Kellerstein: Takže chcete to nahradit a chcete místo toho Kloot kód,

**[02:05:52] - [02:05:54]**

Lukáš Kellerstein: Takže bysme to udělali tak, že bysme

**[02:05:55] - [02:06:07]**

Lukáš Kellerstein: příští hodinu věnovali langgrafu A deep Agents Protože. Tam je to vlastně stejně obsáhlý mám. Tam taky tydle ty příklady v tom kubernety jak pro Deep Agents. Tak pro ten langgraf.

**[02:06:07] - [02:06:12]**

Lukáš Kellerstein: Takže za mě je důležitý, abyste todle to, abysme todle to si vysvětlili,

**[02:06:13] - [02:06:29]**

Lukáš Kellerstein: abyste uměli a věděli jak. To. Vlastně, Hned si to můžete na vašem počítači začít zkoušet. Protože ty agenti nepotřebujou lokální model. Vy můžete si to napojit na ňákej open router. Nebo Si vlastně lokálně pustíte

**[02:06:30] - [02:06:33]**

Lukáš Kellerstein: já. Si jako nejsem jistej pro ty z vás který, nemáte mekka

**[02:06:33] - [02:06:41]**

Lukáš Kellerstein: Tak, si myslím, že to budu muset trochu upravit, aby. Protože tam nemáte k tři D, Ale máte k tři s.

**[02:06:42] - [02:06:58]**

Lukáš Kellerstein: Třeba na Windows. Ech, Jestli máte, případně mi napište Direct Message. A já bych vám to upravil. Eh, nevím, jestli se k tomu teďkom dostanu jako hned zejtra Dneska, ale, eh.

**[02:06:58] - [02:07:02]**

Lukáš Kellerstein: Chtěl bych vidět, že tam ten request, jakoby vod vás je, A že to chcete

**[02:07:03] - [02:07:22]**

Lukáš Kellerstein: bejt schopný pustit na tom Windows U, Jestli teda to nedáte dohromady svejma silama třeba s nějakým cloud kódem, že mu řeknete hele. Učitel, nám dá tadydle ty příklady ale, Funguje to jenom na. Potřebuju to předělat na Windows Y. Tak von vám to předělá. Jo, ale pokuď třeba neznáte ještě kloud, kód neumíte, s tím pracovat,

**[02:07:23] - [02:07:24]**

Lukáš Kellerstein: tak se mi klidně ozvěte.

**[02:07:26] - [02:07:41]**

Lukáš Kellerstein: Takže bysme to udělali, že příští hodinu bude Langrap a Deep agent, protože to považuju za důležitý probrat tydle ty dvě pořádně a i s těma příkladama. A místo tý osmý hodiny bysme dali Microsoft agent Framework na půl hodiny

**[02:07:42] - [02:07:49]**

Lukáš Kellerstein: Nebo na půl vyučovací hodiny. A na druhou půlku tý vyučovací hodiny bysme dali Claude Claud.

**[02:07:50] - [02:08:08]**

Lukáš Kellerstein: A potom nás čeká Aia v praxi. Tam Mám Těch příkladů taky. Hafo pro vás Takže tam. Bysme si aplikovali nebo znovu ukázali další typy příkladů pro agenty v praxi, který sou založený na Lang Chain u a Langgrafu.

## Strana 61

**[02:08:08] - [02:08:13]**

Lukáš Kellerstein: Takže tam bysme si to ukázali v praxi, včetně agenta, kterej umí ovládat počítač,

**[02:08:13] - [02:08:24]**

Lukáš Kellerstein: No a pak nás čeká už jenom reinforcement Learning. Abysme si uvědomili, že ne všechny agenti jsou založený na velkejch jazykovejch modelech, a proč tomu tak je A Pak, už je jenom diskuzní hodina,

**[02:08:27] - [02:08:31]**

Lukáš Kellerstein: takže. Tak já se k němu přesunu na otázky a cokoliv máte tak klidně pište

**[02:08:33] - [02:08:45]**

Lukáš Kellerstein: prosím, pro Kloud. Kód pro na Windows, prosím. O úpravu příkladu pro kloud. Kód na Windows Cloud. Kód jsme ještě neměli, ale asi předpokládám, že myslíte těch příkladů na Lung Chain pro ty Windows Y.

**[02:08:46] - [02:08:51]**

Lukáš Kellerstein: Takže. Dobře, jestli to tak jak to říkám, tak to vám udělám,

**[02:08:53] - [02:09:02]**

Lukáš Kellerstein: jak moc unifikované přístupy k Ai Light Llm Lang Chain zvládají obsluhovat specifické vlastnosti modelu jako Cashing a podobně.

**[02:09:02] - [02:09:06]**

Lukáš Kellerstein: Eh, To, je docela dobrá otázka. On ten Cashing

**[02:09:07] - [02:09:20]**

Lukáš Kellerstein: Nezáleží moc, snad jako je to jedno, vyvolává vlastně ten model. To, kde ten Cashing se řeší tak, je právě jako nastavení

**[02:09:20] - [02:09:35]**

Lukáš Kellerstein: a, To vy máte třeba v tom mým příkladu Vo tý už vyřešený. Tady někde jsem to řešil a, když jsem to někde popisoval jak, tam ten Cashing jako je s. Jak Jak se tam zapíná? Runtime?

**[02:09:37] - [02:09:42]**

Lukáš Kellerstein: Takže, zkuste se podívat tadydle do toho rýdmy. Já jsem to tam Právě Řešil

**[02:09:43] - [02:09:47]**

Lukáš Kellerstein: prokešink a řešil jsem tam eště

**[02:09:50] - [02:09:59]**

Lukáš Kellerstein: eh Napojení, Kód, kódu. A kodexu vlastně na. Tudle tu initialai gateway Takže tam Pak Musíte. Řešit že, ta musí podporovat

**[02:10:00] - [02:10:18]**

Lukáš Kellerstein: kodex Dneska. Používá responzi s langenglishinitialapiinitiallangenglish Takže. Potřebujete Podporu aby, ta gateway Podporovala responzy S langenglishinitialapiinitiallangenglish a antropic má Zase svůj end point pro Kloot kód. Takže musíte vyřešit, aby vobě ty varianty vlastně jako fungovaly, aby ty toolkóly fungovaly,

## Strana 62

**[02:10:19] - [02:10:33]**

Lukáš Kellerstein: takže to sem tam taky řešil takže. Je to tam všechno vyřešený a zároveň tam máte vyřešený i pro rak jako. Ehm, Databázi vektorovou tak, jsem vám tam rozběhal. Vlastně v tom tady tej

**[02:10:34] - [02:10:35]**

Lukáš Kellerstein: text.

**[02:10:39] - [02:10:45]**

Lukáš Kellerstein: Text and point inference. Něco. Tak tak se to jmenuje. Text embeding, inference

**[02:10:46] - [02:11:02]**

Lukáš Kellerstein: a tam je Vystavenej embeding model a re Ranking model. Protože ty se ty Gateway E nebo ty Některý neuměj. Ten re ranking. Takže jsem to taky zakomponoval. Tak vy máte ten Antropic Road? Vidíte

**[02:11:08] - [02:11:11]**

Lukáš Kellerstein: Antropic Road? Nevím, proč to v tý tabulce nemůžu označit

**[02:11:12] - [02:11:15]**

Lukáš Kellerstein: Antropic Road anebo Kodex je, tady,

**[02:11:19] - [02:11:25]**

Lukáš Kellerstein: Tak ještě přemejšlím. Ještě jsem chtěl říct něco s tím Cashingem jsem tady taky řešil

**[02:11:29] - [02:11:34]**

Lukáš Kellerstein: ale, Cashing Byl jedna z těch důležitejch věcí kterou, jsem tady vlastně řešil protože, eh,

**[02:11:35] - [02:11:47]**

Lukáš Kellerstein: pak. Se mi stávalo že, jsem volal ty requesty a voni jak, nebyli nakešovaný takže, to hrozně dlouho trvalo. Takže proto jsem. Pak i tady mám ten Benchmark, abyste si to mohli jako ověřit, že?

**[02:11:48] - [02:11:55]**

Lukáš Kellerstein: Že ten Cashing tam funguje Kec

**[02:12:01] - [02:12:02]**

Lukáš Kellerstein: kvetly

**[02:12:15] - [02:12:18]**

Lukáš Kellerstein: Jsem V šedesáti čtyrech procentech, takže mi ještě půlka chybí.

**[02:12:20] - [02:12:28]**

Lukáš Kellerstein: Odscrollovat ve Shoot Use. To není ono. Repozitory Layout Design Decisions.

**[02:12:29] - [02:12:39]**

Lukáš Kellerstein: Contributing vodvos Removed Mm, teď to tady nevidím takhle rychle, Ale mám to tady někde popsaný s tím Cashingem,

**[02:12:40] - [02:12:49]**

Lukáš Kellerstein: takže se na to pusťte nějakýho cloud kóde A on vám to tam ukáže. Ale Řešilo se to konfigurací tadydle v těch konfigách pro. To

## Strana 63

**[02:12:49] - [02:13:01]**

Lukáš Kellerstein: tak. Se tady jednak řešilo tokeny a Potom se tady řešilo input tokeny a output tokeny a jejich velikosti protože. Von tam pak třeba neměli nadefinovaný ty modely jenom. Malý kontext

**[02:13:01] - [02:13:10]**

Lukáš Kellerstein: Nikoli tu kontext lenky, kterou tam mají k dispozici a tak dále a tak dále. Takže je to tady fakt všechno popsaný i v těch rý tady v těch komentářích.

**[02:13:11] - [02:13:13]**

Lukáš Kellerstein: Takže tam si to pak kdyžtak přečtěte.

**[02:13:16] - [02:13:24]**

Lukáš Kellerstein: Tak, mluvil jste o tom před minutou, Jo, jo, tak to sou ty příklady, Eh, u Na

**[02:13:25] - [02:13:32]**

Lukáš Kellerstein: Windows. Ech, teďkon. Vono vám to na Windows. Ech poběží. Jo, ty příklady. Jenom abysme měli jasno, když si to pustíte normálně jako

**[02:13:33] - [02:13:37]**

Lukáš Kellerstein: Juve Run. Tak vám to poběží. Tady jde o ten kubernetýz,

**[02:13:38] - [02:13:48]**

Lukáš Kellerstein: aby ten kubernetíz tadydle ten lokální jste si mohli pustit na Windows. Ech, protože na Windows Ech, Pravděpodobně, vám nebude fungovat k tři d

**[02:13:48] - [02:13:51]**

Lukáš Kellerstein: Ale, bude vám fungovat k tři s

**[02:13:52] - [02:13:58]**

Lukáš Kellerstein: tak A tadydle jsou důvody. Kdyby se někdo z vás divil, proč jsem vybral k tři D nebo k tři s.

**[02:13:59] - [02:14:15]**

Lukáš Kellerstein: Tak proč jsem nevybral Kain nebo Mini Cube nebo Ranger Desktop. Tak tady vlastně je popsaný. Proč ten Kain třeba nemá ingres a Load Balancer a tak dále, Takže já jsem zase chtěl bejt co nejvíc v realitě, jako je možný, což je to k tři s.

**[02:14:22] - [02:14:28]**

Lukáš Kellerstein: Tak já z toho věřím, Já si tady vyspinuju ňákou windows Mašinu a zkusím si to tam nastavit taky

**[02:14:29] - [02:14:39]**

Lukáš Kellerstein: dobře. Jestli, Teda nejsou žádný jiný otázky klidně Se ještě Ptejte nebo tady napište. Tak bysme se teda viděli v pondělí

**[02:14:40] - [02:14:46]**

Lukáš Kellerstein: A v pondělí bysme si teda ukázali langgraf, jak do toho celýho zapadá Langgraf spolu s Deep Agents.

**[02:14:48] - [02:14:49]**

Lukáš Kellerstein: Tak hezký večer.

**[02:14:58] - [02:14:59]**

Marian Parki: Skvělé, Pěkný, večer.

## Strana 64

**[02:15:00] - [02:15:00]**

Lukáš Kellerstein: Taky.

**[02:15:01] - [02:15:02]**

pvojacek: Díky, Pěknej, večer.

**[02:15:02] - [02:15:03]**

Karel Vaclavik: Díky.

**[02:15:03] - [02:15:04]**

Ondřej Tomášek: Na, shle.

**[02:15:04] - [02:15:05]**

Lukáš Kellerstein: Na, shle.
