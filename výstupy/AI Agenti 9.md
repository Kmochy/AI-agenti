# AI Agenti 9

Zdroj: AI Agenti 9.pdf (88 stran).

Úplný přepis textové vrstvy PDF. Zachovány časové značky, jména mluvčích a původní znění včetně chyb přepisu. Zalomení řádků uvnitř promluv jsou spojena; nadpisy označují původní stránky PDF.

## Strana 1

**00:08 - 00:09**

Lukáš Kellerstein: Tak, dobrý večer.

**00:10 - 00:11**

Marian Parki: Dobrá.

**00:11 - 00:12**

Tomas Nykodym: Dobrý večer.

**00:13 - 00:13**

Lukáš Kellerstein: Dobrý.

**00:13 - 00:13**

Karel Vaclavik: Dobrý več.

**00:14 - 00:14**

Lukáš Kellerstein: Er,

**00:18 - 00:26**

Lukáš Kellerstein: tak já to ještě potřebuju. Ukomitnout vám zdrojáky a vrhneme se na to, že minutku.

**00:31 - 00:38**

Lukáš Kellerstein: Eh, to je osmdesát Pětka Todle.

**00:42 - 00:45**

Lukáš Kellerstein: Tak dneska máme praktickou hodinu.

**00:53 - 00:56**

Lukáš Kellerstein: Jedna složka, druhá složka

**01:02 - 01:03**

Lukáš Kellerstein: peralkopy.

**01:20 - 01:28**

Lukáš Kellerstein: Tak druhá složka vložit zmíním s rozlišení a jdu obrazovku

**01:32 - 01:33**

Lukáš Kellerstein: Ta displej,

**01:39 - 01:41**

Lukáš Kellerstein: Výborně, výlet.

**01:46 - 01:48**

Lukáš Kellerstein: Tak měla byste vidět obrazovku.

**01:51 - 01:57**

Lukáš Kellerstein: Tak ještě si tady dám jednu plochu na tu hodim. Ten deskór. Teď to mám takhle rozdělený,

**02:00 - 02:02**

Lukáš Kellerstein: Tak tadydle jsou dvě nový složky

**02:06 - 02:15**

Lukáš Kellerstein: kresu. To G a A Getkomith Message devět praktikli.

**02:19 - 02:23**

Lukáš Kellerstein: Tak máte to pušnutý a jdeme na to,

**02:29 - 02:37**

Lukáš Kellerstein: tak Dneska si budeme ukazovat. Er, jak vlastně Promen mi tady Běží

## Strana 2

**02:43 - 02:47**

Lukáš Kellerstein: Tak my parvíjem Network.

**02:50 - 02:52**

Lukáš Kellerstein: Tak takhle to byla síť.

**02:55 - 02:57**

Lukáš Kellerstein: Tak, a to je to reaktor. Výborně,

**03:01 - 03:12**

Lukáš Kellerstein: Já si to tady možná nechám takhle. A takhle todle dám sem.

**03:15 - 03:19**

Lukáš Kellerstein: Tak zastavím to, ať to pouštím s váma od začátku.

**03:21 - 03:31**

Lukáš Kellerstein: Tak, eh, to znamená dnešní. Hodně si budem ukazovat primárně kompletu Computer Use agenta, neboli, abyste viděli prakticky

**03:32 - 03:43**

Lukáš Kellerstein: to, co my jsme si vysvětlovali já A jak, ty, agenti? Vlastně se tvořej eh, Tak, Si ukážeme reakt agenta a plán execute Agenta a

**03:43 - 03:53**

Lukáš Kellerstein: dáme mu nějakej praktickej Use Case To znamená. Dáme mu k dispozici počítač a dáme mu nějaký úkoly a budeme koukat, jak to na tom počítači vlastně ho Vykonává

**03:54 - 04:11**

Lukáš Kellerstein: tendle. Ten, eh, příklad je zvolenej záměrně, protože se na to Dobře, kouká vizuálně. Vidíte, jak tam ten agent vlastně hejbe myší a Kliká něco píše takže, eh, z tohodle toho pohledu si myslim že, to je takovej dobrej use Case Na to i abyste si vytvořili

**04:11 - 04:23**

Lukáš Kellerstein: ňákýho komplexnějšího agenta ve smyslu že, bude mít nějakej initialmcpinitial server kterej, bude obsluhovat ten počítač a vizuálně uvidíte jak, vlastně ty úkoly plní

**04:25 - 04:37**

Lukáš Kellerstein: Zároveň je tady, ale druhá složka, která ukazuje i další jiný pro, eh, agenty, který jsme si ukazovali takže Ňákej customer support, Ňáká, analýza dat

**04:37 - 04:51**

Lukáš Kellerstein: ňáký zpracování dokumentů tam. Jsou faktury eh. Pak, je tam ňákej eh research, tým Agentů, abysme tam neměli, jenom jednoho agenta měli Jsme tam těch agentů víc. A pak ňáká produkční servisa

**04:51 - 05:03**

Lukáš Kellerstein: na. To bysme se podívali ve zbytku hodiny takže, eh začneme, tím computer Use Agentem A já vám ukážu, jak si tenhle ten celej setup vlastně rozjet u vás na počítači.

**05:04 - 05:12**

Lukáš Kellerstein: A tam bysme si ukázali tu implementaci reakt agenta pomocí Langgrafu A plán Execute Agenta pomocí toho langgrafu.

## Strana 3

**05:13 - 05:16**

Lukáš Kellerstein: Takže jsem předesílal vhodní Evo Lunchein u

**05:17 - 05:35**

Lukáš Kellerstein: nebo obecně vo těch hodinách o Lunchein U a Langgrafu. Tak jsem vám tam říkal, že by bylo dobrý, kdybyste si zkusili ty agenty. Vlastně plán exeki od agenta reakt agenta naimplementovat pomocí toho langgrafu. My jsme si ukazovali tadydle v tom Custom Framework. U.

**05:36 - 05:44**

Lukáš Kellerstein: Tak vlastně tady Dneska Pokud jste. To zkusili, tak tady Dneska budete mít nebo nezkusili. Tak dneska tady budete mít odpověď k tomu.

**05:45 - 06:01**

Lukáš Kellerstein: Tak. Začali bysme, eh, přípravou. To znamená, že k tomu, abysme mohli Ňákej počítač obsluhovat nebudeme. Chtít abysme, obsluhovali jako váš vlastní počítač ve smyslu ten. Váš hlavní počítač jo protože? Předpokládám. Že, tam máte ňáký

**06:02 - 06:07**

Lukáš Kellerstein: Citlivý data nebo. Máte Tam nějaký vaše osobní data

**06:08 - 06:21**

Lukáš Kellerstein: takže? Nebudeme chtít mu dávat přístup k tomu vašemu lokálnímu počítači eh radši, budeme Eh, to brát z toho pohledu, že je bezpečnější aby, ovládal ňákej

**06:23 - 06:29**

Lukáš Kellerstein: neutrální počítač ňákej počítač kterej. Vám nebude, vadit že případně by,

**06:30 - 06:36**

Lukáš Kellerstein: čirou náhodou prostě smazal, Nebo by tam smazal ňáký složky nebo, By se rozhodl tam dělat ňákou

**06:36 - 06:54**

Lukáš Kellerstein: já nevím. Výraznou migraci, kopírování dat, nebo prostě Něco Takovýho pořád musíme brát v potaz, že ten agent je nedeterministická akce. Nevíme, co se tam vlastně může odehrát samozřejmě s nějakou pravděpodobností Můžeme odhadnout, co tak jako bude dělat.

**06:54 - 06:58**

Lukáš Kellerstein: Ale nikdy To Nemůžeme říct jistě. Takže, ehm.

**06:59 - 07:00**

Lukáš Kellerstein: Proto z toho důvodu

**07:00 - 07:07**

Lukáš Kellerstein: budeme potřebovat si vytvořit virtuální mašinu a do tý virtuální mašiny mu dát vlastně jako přístup

**07:08 - 07:22**

Lukáš Kellerstein: budeme k tomu používat. Je to teda nástroj. Eh, celý je to popsaný, když Tak tadydle v tom Rýdmí. Tadydle popsanej celej ten setup. Takže tam se to můžete, když tak dočíst.

## Strana 4

**07:22 - 07:40**

Lukáš Kellerstein: Eh, máte tam popsaný i Tadydle v tom Langenglishinitialvminitial. Máte tady ty instalační kroky? Jo, kdyby náhodou se něco nechtěli poslouchat. Tu moji ukázku, vlastně znova z ňákýho videa Tak tady se to všechno dočtete.

**07:40 - 07:53**

Lukáš Kellerstein: To Znamená budeme používat. Je to z toho důvodu, že todle to funguje. Jak na Meku, tak to Funguje na Windows. Ech, tak to funguje na Linuxu. To znamená, eh, to je jeden důvod. Druhej důvod je,

**07:53 - 07:54**

Lukáš Kellerstein: pardon.

**07:59 - 08:13**

Lukáš Kellerstein: Druhej důvod je, že To má celkem přívětivej Port Forwarding. To znamená, že my. Když tu v tý virtuální mašině budeme mít nebo něco si tam pustíme nějakej Třeba server. Tak budeme chtít, aby

**08:14 - 08:30**

Lukáš Kellerstein: kód, kterej běží na našem normálním počítači, měl přístup a moh provolávat ten server, kterej jsme pustili v tý virtuální mašině Takže budeme muset udělat takzvanej port Forwarding, aby vlastně tenhle Ten, kód na tom hlavním počítači na takzvanym host u

**08:31 - 08:35**

Lukáš Kellerstein: Moh volat ten server, kterej je v tom v tý virtuálce.

**08:35 - 08:44**

Lukáš Kellerstein: To znamená. To, je tam nastavený nebo udělaný? Celkem taky docela, dobře, takže jednak se to dá přepoužít. A skrz všechny ty operační systémy.

**08:45 - 08:47**

Lukáš Kellerstein: A jednak tam je ten celkem Easy.

**08:50 - 08:58**

Lukáš Kellerstein: Tak stáhli byste si na Windows Ech A na Linuxu byste si stáhli. Eh, Langenglishinitialvmwinitial Work station pro

**08:59 - 09:02**

Lukáš Kellerstein: a na meku bysme stáhli Fusion.

**09:03 - 09:17**

Lukáš Kellerstein: Já nevím, mám Apple Silicon. Takže já bych si tady stáhnul arm šedesát čtyři verzi A tím bysme nainstalovali vlastně všechno potřebný to. Znamená že, já když, to tady takhle vložím do nějakýho. Tady Browser. U

**09:20 - 09:22**

Lukáš Kellerstein: Tak tady byste měli mít download now.

**09:24 - 09:33**

Lukáš Kellerstein: To by vyžadovalo po vás nějakou registraci a po tý registraci byste měli bejt schopný. Vlastně ty ten produkt stáhnout.

**09:33 - 09:41**

Lukáš Kellerstein: Takže tam bude chtít nějakej formulář. Přihlásit se tadydle Tim Broutkom, Eh, jménem. Takže tam když se přihlásíte,

## Strana 5

**09:43 - 09:45**

Lukáš Kellerstein: tak by to mělo ukázat.

**09:53 - 09:58**

Lukáš Kellerstein: Tak ten je do Louc Wienver.

**10:02 - 10:06**

Lukáš Kellerstein: Mm, jo, to je majdo On loods To já nechci,

**10:09 - 10:11**

Lukáš Kellerstein: tak Zkusíme to teďka udělat ještě jednou.

**10:16 - 10:19**

Lukáš Kellerstein: Tak teď Nevím, proč se mi tady nic nezobrazuje.

**10:22 - 10:24**

Lukáš Kellerstein: All Products. To bude Vona, ne

**10:28 - 10:32**

Lukáš Kellerstein: produkt na výnr

**10:40 - 10:44**

Lukáš Kellerstein: To je zajímavý. Teda, přemýšlím, jestli se něco nezměnilo

**10:48 - 10:49**

Lukáš Kellerstein: do loutná.

**10:52 - 10:55**

Lukáš Kellerstein: Jo, Free Software, Donalds Available Here

**10:59 - 10:59**

Lukáš Kellerstein: Williamware

**11:04 - 11:06**

Lukáš Kellerstein: A my tady Fusion.

**11:12 - 11:14**

Lukáš Kellerstein: Tady je Dvacet, šest, h jedna.

**11:18 - 11:22**

Lukáš Kellerstein: A teďkon pro Windows Y by to mělo bejt Work Station

**11:27 - 11:29**

Lukáš Kellerstein: Work Station pro tady.

**11:32 - 11:36**

Lukáš Kellerstein: Jo, pro Windows y a pro Linux. Jo, Takže to si pak vyberete.

**11:37 - 11:44**

Lukáš Kellerstein: Nevím, proč mě to teda redirektuje na Mydon Loads a ne teda All Products, ale budiž Teda,

**11:46 - 11:52**

Lukáš Kellerstein: René All Products. Pardon, Products. Ne, jak jsem se tam dostal?

**11:55 - 12:01**

Lukáš Kellerstein: Ale my, Don Loods. Jo, tady to bylo. To Free hír,

**12:03 - 12:06**

Lukáš Kellerstein: Jo A von se změnil akorát na Freedon Loads.

**12:08 - 12:09**

Lukáš Kellerstein: Tak nevim.

## Strana 6

**12:10 - 12:15**

Lukáš Kellerstein: Myslím si že před tím to fungovalo bez tadydle toho pro linku, ale ale

**12:16 - 12:22**

Lukáš Kellerstein: Možná se pletu. Každopádně jsme přišli na to, jak se tam dostat, takže to byste si stáhli

**12:22 - 12:39**

Lukáš Kellerstein: po registraci a nainstalovali v tu chvíli Máte Vlastně běžící langenglishinitialvmwinitial tady, Tak jako ho vidíte tady u mě dost podobně na Windows Ech, A nám jak to bude vypadat úplně stejně. A v tu chvíli můžeme pokračovat dál.

**12:41 - 12:49**

Lukáš Kellerstein: V těch instalačních krokách to znamená instalaci Initialvmwinitiallangenglish. Máme hotovou. Teď bysme tam do toho Nainstalovali Windows Jedenáct,

**12:50 - 12:58**

Lukáš Kellerstein: Eh, u těch Windows Jedenáctek. Nemusíte mít žádnej produkční klíč. To vám ale ukážu. Takže jenom si stáhnete buď

**12:58 - 13:12**

Lukáš Kellerstein: z týdle tý stránky, Eh, patřičnou Edic Edici a nebo z týdle tý stránky Patřičnou edici. Já jsem ji stáhnul z tý druhý stránky. To Je taková pro mě, eh, taková víc oblíbená. Protože je to multi edice.

**13:13 - 13:18**

Lukáš Kellerstein: Takže to obsahuje víc Vlastně těch Windows Ů a, já si pak můžu během. Tý instalace vybrat

**13:18 - 13:22**

Lukáš Kellerstein: takže. Pro eh, windows, Y Byste si volali teda.

**13:23 - 13:25**

Lukáš Kellerstein: X Šedesát. Čtyři verzi

**13:26 - 13:40**

Lukáš Kellerstein: a pro mekka Pokuď. Máte Teda eh, Zase ty novější Meky s Apple Silicon. Tak tam byste volali. Arm Šedesát čtyři. Pokuď máte Teda Windows y který máte taky na arm procesoru, tak byste volali případně,

**13:41 - 13:55**

Lukáš Kellerstein: eh, taky ediciarm pro ty Windows Jedenáct. Ale předpokládám, že to není váš případ ve většině případů takže, byste Volili tu X. Šedesát čtyři verzi. To je teda pro normální procesory,

**13:58 - 13:59**

Lukáš Kellerstein: ne armový.

**14:00 - 14:09**

Lukáš Kellerstein: Tak, eh, to znamená, jakmile máme stažený vlastně tu Inten Instalační soubor. Ten tečka soubor. Já to zase zkusím trošku zvětšit.

**14:11 - 14:18**

Lukáš Kellerstein: Teďka soubor, Tak ho můžeme vlastně do Tý Langenglishinitialvminitiallangenglish y naloudovat a on Začne instalovat Windows y

## Strana 7

**14:18 - 14:33**

Lukáš Kellerstein: v průběhu instalace. Tý Windows těch Windows Ů je To především klikací proces to. Znamená že, tam proklikáte tu instalaci Ty z vás do eště Windows Y nikdy neinstalovali. Tak se tam nemusíte bát. Je tam, je tam. Klikáte. Furt skoro next

**14:34 - 14:46**

Lukáš Kellerstein: maximálně ho Připojujete na, eh, na síť ňákou na nějakou wifinu vaší a. Potom tam zadáváte uživatelský nebo jméno toho počítače a uživatelský jméno a heslo

**14:47 - 15:06**

Lukáš Kellerstein: Tak to si tady jenom takhle demonstrujeme. Na Ňáký tady. V tom e Na. Virtuální mašině to. Znamená tady Dáme plus. Tady dáme new A teď tady dáme vlastně instalování z disku nebo z Image E. Takže dál A teďkon já už tady mám předpřipravenej Vlastně, ten

**15:06 - 15:12**

Lukáš Kellerstein: Mm, To ten Iso soubor, kterej je staženej. Takže bysme tady, případně si ho vybrali. A tady byste z tý

**15:13 - 15:21**

Lukáš Kellerstein: z tý instalace, nebo to Z toho staženýho souboru, kterej máte Někde v Downloads, byste ho vybrali.

**15:21 - 15:23**

Lukáš Kellerstein: Já teď tady někde mám.

**15:31 - 15:32**

Lukáš Kellerstein: Mm,

**15:35 - 15:38**

Lukáš Kellerstein: jo, tadydle. Mám tu instalaci a Je to asi osm giga.

**15:39 - 15:43**

Lukáš Kellerstein: Takže to tady máme vybranou. Dám continu, dám tady Uefinitiallangenglish.

**15:44 - 15:51**

Lukáš Kellerstein: Dám tady heslo na enkrypci. To je tam v tom návodu taky. Já dávám. Jedna, dva, tři, čtyři, pět, šest, sedm, osm.

**15:52 - 16:00**

Lukáš Kellerstein: Protože to má bejt osum znaků Tadle. Ta virtuálka tam mi Vo nic nejde. Ne, nepotřebuju tam žádný šifrování nebo enkryptování

**16:00 - 16:04**

Lukáš Kellerstein: Já s nějakým složitým heslem, takže tady je mi to úplně jedno,

**16:05 - 16:08**

Lukáš Kellerstein: a vlastně to dokončím. Nějak to nazvu.

**16:09 - 16:18**

Lukáš Kellerstein: Test dva. Třeba ten. Ta celá virtuálka bude uložená tadydle v tý Virtual Machine složce, takže pak případně ji Můžeme vodmazat,

**16:19 - 16:27**

Lukáš Kellerstein: protože tam bude zabírat nějaký místo. Teďkon Zmáčknete vlastně nějaký tlačítko jenom aby se pustila ta instalace

## Strana 8

**16:27 - 16:30**

Lukáš Kellerstein: a proklikáte tu instalaci Těch Windows Ů

**16:33 - 16:39**

Lukáš Kellerstein: tak. Jo tadydle, si to takhle vyberete united. Instal Eh, Egri,

**16:40 - 16:51**

Lukáš Kellerstein: Produkt. Jí nepotřebujete takže, Kliknete tady na to i Don T Have a product jí. Ničemu nám to nevadí. Tadydle si pak vybereme vlastně verzi. Já bych doporučoval vybírat tu proverzi,

**16:52 - 16:57**

Lukáš Kellerstein: eh, akceptovat ty podmínky A bla, bla, bla. Jo, na desku

**16:58 - 17:01**

Lukáš Kellerstein: a instalovat a von strašně instalovat.

**17:02 - 17:03**

Lukáš Kellerstein: Tak eh.

**17:04 - 17:07**

Lukáš Kellerstein: Jakmile budete mít nainstalovaný Windows Y,

**17:13 - 17:15**

Lukáš Kellerstein: tak takhle to zrušim.

**17:16 - 17:22**

Lukáš Kellerstein: Tak já tady mám jedny nainstalovaný. První, věc, co bych doporučoval udělat, je nainstalovat.

**17:30 - 17:31**

Lukáš Kellerstein: Tak tady.

**17:38 - 17:46**

Lukáš Kellerstein: Tak tadyhle. Vidíte, že já mám Reinstal Vmware Tools. Tak vy tam budete mít na začátku Instal Vmware Tools.

**17:46 - 18:03**

Lukáš Kellerstein: Tak na todle to když kliknete, tak vlastně se vám stane, protože Vy, když nainstalujete tu virtuální mašinu, tak vona bude mít ňákej takovejdle formát takový. Blbý rozlišení nebudete. To moc jako změnit nebo ovlivnit

**18:03 - 18:16**

Lukáš Kellerstein: to znamená, aby ta virtuální mašina automaticky reflektovala vaše rozlišení a mohla bejt takhle jako full screen dycky a eště to doinstaluje nějaký Network Driver Y A tak dále,

**18:16 - 18:24**

Lukáš Kellerstein: tak bych doporučoval, abyste si tudle Tuols vlastně na to klikli. Vono to nainstaluje do tý virtuální mašiny.

**18:25 - 18:38**

Lukáš Kellerstein: Er, Ňákej, Takovej program. A ten program vlastně vylepší tu virtuální mašinu. Takže to je takovej první krok. Tadydle to máte popsaný Tools a potom bych Doporučoval ještě vypnout si,

**18:39 - 18:58**

Lukáš Kellerstein: eh, v Power plan v těch Windows Ech, vypínání, displeje a uspávání toho počítače. Protože pokuď pak dáte tomu agentovi Nějakej případně Task nebo. Vodejdete si dát voběd nebo něco tak se vám ta virtuální mašina pořád bude uspávat.

## Strana 9

**18:59 - 19:06**

Lukáš Kellerstein: Tak to je takový eh, Taková věc, kterou já vždycky vypínám.

**19:09 - 19:17**

Lukáš Kellerstein: Tak tadydle turn my screen a off after. Tak dám Never a make my device help ibernight taky Never.

**19:18 - 19:21**

Lukáš Kellerstein: To je tydlety. Dvě věci. Já vlastně vypínám vždycky.

**19:22 - 19:37**

Lukáš Kellerstein: Tak potom je tady, eh, nainstalování. A to jsou takový standardní věci pro nás, Hlavně, myslím si, že ten. Not jazz teďkon není podstatnej, Takže spíš je to vo pythonu.

**19:37 - 19:39**

Lukáš Kellerstein: Je to z toho důvodu,

**19:40 - 19:57**

Lukáš Kellerstein: abysme si tam mohli pustit, Eh, initialmcpinitial. Server na tý virtuální mašině. To znamená tydle ty věci. Když nainstalujete, tak pak si můžeme vrhnout už na kopírování Initialmcpinitial serveru rovnou do tý virtuální mašiny.

**19:57 - 20:07**

Lukáš Kellerstein: To znamená máme tady předpřipravenej initialmcpinitial. Server je to takzvanej Computer usein server hned vysvětlim vo čem To je

**20:09 - 20:24**

Lukáš Kellerstein: a jak vypadá jeho implementace. Pro nás Teďkom bude důležitý, že to tam vlastně potřebuju dovnitř nakopírovat. To znamená, že nám by mělo stačit. Vlastně po instalaci toho Další věc. Co to zpřístupní je,

**20:25 - 20:37**

Lukáš Kellerstein: že vám to dovolí dělat Copy paste mezi tou hlavním počítačem a tou virtuální mašinou. Takže pak, v tu chvíli, vy byste vlastně jenom jako zkopírovali tudle tu složku

**20:38 - 20:44**

Lukáš Kellerstein: a vložili jí takže control p jako pejs. A vložili byste jí Vlastně, tadydle do toho

**20:47 - 21:00**

Lukáš Kellerstein: počítače třeba na disk A pojmenovali. Byste To Initialmcp? Jo, tadydle vidíte, že v tý složce. Já už mám prostě nakopírovanou tu složku. A tady je ten obsah. Vlastně toho initialmcpinitial serveru,

**21:02 - 21:04**

Lukáš Kellerstein: tak to by byla jedna věc

**21:07 - 21:18**

Lukáš Kellerstein: a Druhá věc, kterou, budeme potřebovat tak, bude tadydle server omniparser Hned. Vysvětlim Zase k čemu to je a proč Proč něco takovýho budeme potřebovat

**21:25 - 21:41**

Lukáš Kellerstein: Tak tadyhle je případně popsanej. Ten to kopírování? Jo, Drug and drop toho zipu, rozipování a nebo ňákej tady. Ša Samba Šer mezi mekem A tou Work station. Ou, nejlepší. A nejjednodušší pro vás bude normálně ten druck and drop

## Strana 10

**21:42 - 21:44**

Lukáš Kellerstein: toho zipu nebo copy, Paste,

**21:48 - 21:51**

Lukáš Kellerstein: tak a pak spuštění. To vám ještě budu ukazovat.

**21:56 - 22:09**

Lukáš Kellerstein: Tak pak je tady Windows Farvo Farwall na vypnutí. Eh, ona má ten perforward a dovolení vlastně tý komunikace. Tak to bysme tam pustili tadydle. Ten příkaz jenom. V tom power Shell U Abysme Si to

**22:10 - 22:17**

Lukáš Kellerstein: abysme, si to přes firewall dovolili A pak je tady vysvětlenej ten port forwarding. Takže, jak se to dělá na Windows? Ech,

**22:18 - 22:20**

Lukáš Kellerstein: a potom, jak se to dělá vlastně na Tom Meku.

**22:21 - 22:26**

Lukáš Kellerstein: Jo, takže zase voba. Dva Ty postupy jsou tam popsaný a nic víc nás nečeká.

**22:28 - 22:39**

Lukáš Kellerstein: Tak, eh, takže Omniparcel Teďkon přemejšlimcpinitial čko, vám vysvětlím za chvíli. Pojďme si teda vysvětlit. Omni Parser.

**22:40 - 22:57**

Lukáš Kellerstein: Eh, to znamená ve virtuální mašině. Eh, nám připustíme. Initialmcpinitial server. Ten initialmcpinitial server nám zpřístupní. Eh, vlastně ovládání toho počítače. To znamená, když se podíváme na ně jak funguje, tak je to obyčejnej. Vlastně, eh, initialmcpinitial server,

**22:58 - 23:12**

Lukáš Kellerstein: kterej má k dispozici. A teď já tady budu procházet i tůly. Eh, následující tůly. To znamená, vrať mi velikost vobrazovky. Jo Von mu vrátí. Vlastně, Tak jak je ta obrazovka veliká do rozlišení. Teda,

**23:13 - 23:17**

Lukáš Kellerstein: vraťme pozici Myši. Na jaký X Y. Souřadnici je ta myš.

**23:18 - 23:19**

Lukáš Kellerstein: Vem Screenchot.

**23:20 - 23:29**

Lukáš Kellerstein: Jo a teďkon ten initialmcpinitial server Veme Screenshot tý obrazovky toho virtuálního počítače a pošle jí v base a čtyřicet vlastně zpátky

**23:30 - 23:45**

Lukáš Kellerstein: je tady Taková, eh, experimentální featura. To znamená, že vy byste byli schopný. My to potřebovat nebudeme ale. Jenom zase abych, vám dal ňáký notičky případně na rozšíření, pokud budete chtít vy. Jste schopný mu dát třeba

**23:46 - 23:47**

Lukáš Kellerstein: obrázek tlačítka

**23:49 - 24:13**

Lukáš Kellerstein: a říct mu, eh, jakoby řekni mi, jestli na tý obrazovce Je todle to tlačítko a von vám řekne nejenom. Ano ne, ale, dávám a. Taky souřadnice vlastně. Ve, kterym jako boxu v tý v tom rozlišení. Je to daný tlačítko. Jo, to se zase hodí v ňákejch určitejch případech když, Budete chtít Něco lokál lo Lokal Ne lokalizovat Ve smyslu

## Strana 11

**24:13 - 24:20**

Lukáš Kellerstein: lokalizace jako angličtina, čeština a tak dále. Ale lokalizovat, jako jestli to tam je, nebo není.

**24:20 - 24:23**

Lukáš Kellerstein: Takže to je jenom tady taková Experimentální fečura.

**24:24 - 24:35**

Lukáš Kellerstein: Potom je tady, eh, ovládání klávesnice. To znamená zmáčknutí klávesovejch zkratek zase kontrol. Shift Alt. Jo, tydle ty Vlastně, hotkies.

**24:35 - 24:47**

Lukáš Kellerstein: Potom je Tady, napiš na klávesnici. To znamená ňákej text tak. On vlastně jakoby ťukat na tý klávesnici potom je. Tady zmáčknutí nějakýho tlačítka to je V případě, že bysme potřebovali třeba

**24:48 - 24:56**

Lukáš Kellerstein: mačkat jakoby víc tlačítek najednou jo. Tak, vlastně zmáčknete todle tlačítko todle tlačítko a todle tlačítko

**24:56 - 25:02**

Lukáš Kellerstein: tak, to je pres. Pak je hold. To znamená, zmáčkni a drž.

**25:03 - 25:05**

Lukáš Kellerstein: Jo, potom je uvolni.

**25:06 - 25:12**

Lukáš Kellerstein: Takže to je zase jenom abysme mohli vlastně simulovat to Co my normálně jako člověk děláme? Vlastně na tý klávesnici.

**25:13 - 25:18**

Lukáš Kellerstein: A potom je tady myš. To znamená klikni myší na X Y, souřadnici, Kolik kliků

**25:19 - 25:27**

Lukáš Kellerstein: a budu klikat levým tlačítkem, pravým tlačítkem nebo tím prostředním tlačítkem. Potom je tady double klik.

**25:27 - 25:43**

Lukáš Kellerstein: Potom je tady, eh, Ride Click, vlastně, Což by se dalo udělat tímhle tím mousklikem. Ale častokrát se to i odlišuje, protože ten mousklik se většinou používá v defaultním nastavení na Levý tlačítko a jeden klik.

**25:46 - 26:03**

Lukáš Kellerstein: Přesuň myš. Takže posuň tu myš na ňákou určitou. Souřadnici zascroluj. Tou myší a potom eh, drak, vlastně přesuň Něco tou myší. Vlastně, Chytni to. Přesuň to někam a pusť to. Tak to je zase vo Vod Jaký vod? X

**26:04 - 26:08**

Lukáš Kellerstein: do Y, Jo, Takže From X, Y, Two, X Y

**26:10 - 26:25**

Lukáš Kellerstein: Tak. Potom je tady informace o desktop u neboli Jestli. To je windows Jestli, To je linux Nebo a tak dále a tak dále. To je tam taková pomocná metoda. A tím pádem sme schopný tendle ten server vlastně pustit,

## Strana 12

**26:27 - 26:42**

Lukáš Kellerstein: kdy Eh, se normálně nastartuje jako initialmcpinitial server v tý daný virtuální mašině. Teďkom byste si řekli dobře. Tak tady máme ty tůly, ty sme si tak ňák jako řekli ale. Vlastně Já nevim co, to tady je to. Desktop Press

**26:42 - 26:50**

Lukáš Kellerstein: Desktop key Down Desktop Co. Co. To vlastně znamená, Tak je tady pomocná třída, která mi vlastně řiká

**26:51 - 27:05**

Lukáš Kellerstein: jak. Sou tydlety eh, tůly, vlastně Naimplementovaný to. Znamená eh, hlavní, věc která, se tady používá. K tomu. Tak je tadydle Knihovna Pi Autoguy. To znamená. Je to paetní knihovna,

**27:10 - 27:20**

Lukáš Kellerstein: která funguje Vlastně na všech operačních systémech Windows Linux Mac. Takže je to vlastně jedno na jak jim to pouštíte v operačním systému?

**27:21 - 27:35**

Lukáš Kellerstein: A má to přesně tydlety. Eh, tydle ty metody Jako pozi pozice. Myši, kliknutí, myši. Jo, přesuň myš. Takže je to takový podobný, jako když používáte Play Write a říkáte mu

**27:36 - 27:45**

Lukáš Kellerstein: klikni sem, Co je tadydle v tom elementu a tak dále. Akorát todle to funguje na úrovni operačního systému a ovládá to, teda jak tu myš,

**27:46 - 27:59**

Lukáš Kellerstein: Tak to ovládá i tu klávesnici, což je prostě to, co nám by mělo stačit. Takže pak můžete psát ňáký takovýdle jako skripty jo, Který přestopy autogůhy vlastně

**27:59 - 28:10**

Lukáš Kellerstein: vyloženě ovládaj, vlastně a pohybujou tou myší a píšou tou klávesnicí, sou schopný dělat klávesový zkratky a to je víceméně Všechno, co by nám tak jako mělo mělo zajímat.

**28:13 - 28:16**

Lukáš Kellerstein: Bude nám tam ale chybět jedna důležitá věc.

**28:18 - 28:30**

Lukáš Kellerstein: K tý se dostanu teda za chvilku, Jenom Až tady dojedu tadydle tu třídu to znamená. Máme tady takovou pomocnou třídu. Desktop, která nám vlastně reprezentuje tu danou plochu toho počítače,

**28:30 - 28:40**

Lukáš Kellerstein: A já, když tady, eh, zascroluju trošku dolů, tak tadydle mám to Mouse Position. Jo, a vidíte, že to jenom zavolá? Vlastně jo,

**28:40 - 28:55**

Lukáš Kellerstein: když Budu chtít brát screenchot, Tak na to už je tady ňákej jako skript kterej, jako identifikuje na Kterým na jaký jsem obrazovce a případně Veme teda přestupy autogů. Zase screen shot.

**28:56 - 29:00**

Lukáš Kellerstein: Buď z ňákýho regionu pokuď. Budu chtít jenom ňáký windows greenchot

## Strana 13

**29:01 - 29:05**

Lukáš Kellerstein: A Nebo Bere celej screenchot celý obrazovky přes

**29:06 - 29:23**

Lukáš Kellerstein: tak lokate image necháme bejt, protože to je ta experimentální Featura. Pak je tady hodky, takže to jenom převolává Ten Pia Gui Hotkey. Pak je tady Pres type text. Jo, Takže vidíte, že to jenom převolává? Vlastně ty metody toho piauto, Guy.

**29:23 - 29:33**

Lukáš Kellerstein: Takže zase žádná žádná Magie se tam neodehrává. Klik je tady Klik, Jo, Double klik. Right Click

**29:34 - 29:37**

Lukáš Kellerstein: scroll. Jo, tu a druck. Drak tu.

**29:38 - 29:40**

Lukáš Kellerstein: Takže všechno to jsou Takový

**29:41 - 29:50**

Lukáš Kellerstein: pomocný metody. Na jaký pomocný třídě? Která vlastně převolává čistě ten piv? Autogury, Tu knihovnu.

**29:51 - 30:00**

Lukáš Kellerstein: Tak, eh, to by byl initialmcpinitial server, kterej Je tam nakopírovanej. A abysme to uzavřeli tak bysme si ho pustili

**30:00 - 30:14**

Lukáš Kellerstein: To znamená. Že, mám ho tady někde nakopírovaný do ňáký složky a Protože tam mám ten initialvsinitial kód, tak sem schopnej si to takhle vodevřít. A vlastně pustit si to úplně stejně jako my, když jsme se učili vo initialmcpinitial serverech.

**30:14 - 30:18**

Lukáš Kellerstein: Tak prostě si takhle ten initialmcpinitial server jednoduše pustit.

**30:20 - 30:32**

Lukáš Kellerstein: V Tu chvíli on mi tady napíše, že se pustil Na týdle tý initialurlinitial adrese nula, nula, nula, nula, osm tisíc. To je důležitý z toho důvodu, aby já sem byl schopnej ho expozovat ven.

**30:32 - 30:47**

Lukáš Kellerstein: Takže díky tomu, že jsem nastavil ten port forwarding. Vlastně, tak jak je to napsaný v Tom Read me, tak v tu chvíli na tom portu Osum tisíc. Já jsem schopnej ho převolávat. Já tady tím pádem, Když mám naškrtnutej tadydle ten nad

**30:48 - 30:57**

Lukáš Kellerstein: tak vlastně se, mi, Eh, Ty, aplikace. Vevnitř expulzujou pro ten počítač Venku Pro ten, eh, pro ten host takzvanej

**30:58 - 31:03**

Lukáš Kellerstein: to znamená, já jsem pak tím pádem schopnej, A teď já tady přemejšlim, jestli mám ten test.

**31:07 - 31:15**

Lukáš Kellerstein: Jo, Smoke. Test pro Computer You server. Vy jste pak schopný vlastně na tom vašem Počítači na tom hostu

## Strana 14

**31:16 - 31:18**

Lukáš Kellerstein: pustit. Tadydle. Ten klient skript

**31:19 - 31:29**

Lukáš Kellerstein: a, eh, zkontrolovat, že ta komunikace mezi tím vaším hostovým počítačem do tý virtuální mašiny vlastně funguje.

**31:29 - 31:35**

Lukáš Kellerstein: To znamená, je tady pak udělanej klient, kterej tady bude, se připojovat.

**31:36 - 31:38**

Lukáš Kellerstein: Bude veme si screenchot

**31:39 - 31:47**

Lukáš Kellerstein: a zavolá tam mouse klik na nějakou souřadnici. Nebo bysme viděli, že se tam vlastně, eh, jsme schopný dobouchat.

**31:48 - 31:54**

Lukáš Kellerstein: Tak teďkon. My budeme potřebovat definovat i p Adresu. Toho počítače

**31:58 - 32:01**

Lukáš Kellerstein: Tak Url, Ano, To je Tadle, Ta

**32:02 - 32:12**

Lukáš Kellerstein: A Extor. Pokud tam bude, tak defoltní, bude sto dvacet sedm nula nula jedna. Ta vám nebude fungovat. V případě, že to nebudete pouštět na tom stejným počítači.

**32:13 - 32:14**

Lukáš Kellerstein: Takže

**32:20 - 32:25**

Lukáš Kellerstein: tak tadyhle bysme měli pustit něco takovýdleho a místo toho tam dát tu initialipinitial adresu,

**32:26 - 32:29**

Lukáš Kellerstein: Eh, tý virtuální mašiny Andu.

**32:32 - 32:39**

Lukáš Kellerstein: Tak, Protože je tam ale udělanej port Forwarding, tak já tak vlastně tam dáme. Initialipinitial adresu tohodle toho počítače,

**32:41 - 32:49**

Lukáš Kellerstein: nebo ne? Vlastně, dáme tam initialipinitial adresu tý virtuální mašiny. A teďkon Já musim zjistit tu initialipinitial adresu.

**32:51 - 32:53**

Lukáš Kellerstein: Tak já. To Mám uložený tady.

**32:55 - 32:57**

Lukáš Kellerstein: Tak a to je tadleta.

**32:59 - 33:03**

Lukáš Kellerstein: Tak já bych to tady. Takhle se připojil do toho Initialmcpinitial server u

**33:09 - 33:12**

Lukáš Kellerstein: Tak Juve Run Teď bych tady pustil toho klienta

## Strana 15

**33:16 - 33:19**

Lukáš Kellerstein: a stavil bych tadydle tu initialurlinitial Adresu

**33:26 - 33:33**

Lukáš Kellerstein: tak. Initialorlinitial A. Teď by sem tam dal tu initialurlinitial adresu kterou já, jsem našel tady.

**33:39 - 33:47**

Lukáš Kellerstein: Tak a teď bysme měli vidět, že vlastně teď tady nevidíme nic.

**33:52 - 34:03**

Lukáš Kellerstein: Tak tady to rozlišení tadydle vidíme pozici Myši tadydle vidíme screenchot, kterej by se měl uložit do Screenchot. Pnginitial

**34:05 - 34:16**

Lukáš Kellerstein: Error Execution Tool Mouse Klik is offscreen. Takže klikání Myši Tadydle v tom klientovi nefungovalo, protože bylo off screen. Takže tam by se mělo změnit. Teda, aspoň

**34:19 - 34:25**

Lukáš Kellerstein: tam by se mělo změnit aspoň souřadnice. Tak to Ještě udělám po hodině, aby vám to nepadalo tady

**34:25 - 34:32**

Lukáš Kellerstein: tak jinak. Eh, vlastně z toho jsem dostal ty informace, který jsem z toho potřeboval Takže Ta komunikace mezi tím vlastně funguje?

**34:33 - 34:42**

Lukáš Kellerstein: Eh, Jediný, co vy budete potřebovat je, zjistit informaci vo tý initialipinitial adrese virtuální mašiny já se Podívám, jestli tadydle to je

**34:44 - 34:47**

Lukáš Kellerstein: vysvětlený. Já jsem si to tam vysvětloval.

**34:55 - 34:58**

Lukáš Kellerstein: Tak tadydle. Ta initialipinitial. Adresa zmíněná

**35:00 - 35:03**

Lukáš Kellerstein: initialipinitial konflikt v tý virtuální mašině A na to dává smysl.

**35:05 - 35:15**

Lukáš Kellerstein: Tak, eh, to znamená, že vy byste se tady vodevřeli. Ehm, Command Promp a napsali, initiali initialipinitial konflik

**35:16 - 35:27**

Lukáš Kellerstein: a Tady byste zjistili. Vlastně tu initialipinitial adresu tý virtuální mašiny. To je ta initialipinitial adrese. Kterou já, jsem tam vložil, místo toho,

**35:30 - 35:37**

Lukáš Kellerstein: tak to bysme se teda vyzkoušeli. Jenom jestli my jsme schopný s tím initialmcpinitial serverem, kterej je na tom počítači komunikovat,

**35:37 - 35:50**

Lukáš Kellerstein: eh, tím pádem bysme byli schopný nebo dali k dispozici. Byli schopný tomu agentovi dát k dispozici vlastně server initialmcpinitial server, kterým von je schopnej ten počítač ovládat a klávesnici a myš

## Strana 16

**35:51 - 36:01**

Lukáš Kellerstein: uvnitř toho počítače. Bude nám tam chybět. Ale jedna důležitá věc. A to je, i když budeme komunikovat s modelem, eh Kterej

**36:03 - 36:05**

Lukáš Kellerstein: umí zpracovávat obrázky.

**36:06 - 36:18**

Lukáš Kellerstein: Tak, eh, co ty modely? Vlastně, eh, velmi často neuměj. Pokuď budete používat buď open source modely, anebo

**36:19 - 36:19**

Lukáš Kellerstein: modely, na

**36:21 - 36:38**

Lukáš Kellerstein: Já nevím, mistralu. Nebo modely, který nejsou vyloženě jako naučený ovládáním počítače, což v dnešní době třeba Open a ja antropic modely už sou by Default jako uměj zpracovávat vlastně obrázky počítače.

**36:38 - 36:41**

Lukáš Kellerstein: Vyzkoušíme si to. Když tak spolu tady,

**36:41 - 36:46**

Lukáš Kellerstein: Tak, eh, další věc, co vám bude chybět, je že

**36:47 - 37:00**

Lukáš Kellerstein: ten model nebude umět spolehlivě říct vlastně souřadnici, na kterou se má kliknout, třeba nebo na kterou se máte přesunout, to znamená, že, Eh,

**37:01 - 37:18**

Lukáš Kellerstein: vy pokuď mu dáte ňákej úkol tak, Von bude mít problém s tím vrátit vám pro ten initialmcpinitial server správný souřadnice takže, Když tam budete chtít. Přesuňme sem. Klikni sem do toho políčka a něco napiš.

**37:18 - 37:24**

Lukáš Kellerstein: Tak ty souřadnice, který vám bude vracet. Eh, Pie default budou Vlastně špatně.

**37:25 - 37:31**

Lukáš Kellerstein: Teďko my si to vyzkoušíme. Pak eště s Open Ai modelem. Takže tam bysme si když tak vyzkoušeli,

**37:32 - 37:41**

Lukáš Kellerstein: jak na tom jsou Dnešní opony. Eye modely. Dřív tomu bylo tak, že Open Eye mělo dedikovanej. Eh,

**37:42 - 37:49**

Lukáš Kellerstein: měl dedikovanej eh, model, kterej sloužil na tydle ty potřeby Computer Use.

**37:50 - 37:51**

Lukáš Kellerstein: Eh, nicméně,

**37:58 - 38:01**

Lukáš Kellerstein: já jsem chtěl spíš ukázat ten model.

**38:09 - 38:12**

Lukáš Kellerstein: Tak, byl to tadydle. Ten computer Just Preview.

## Strana 17

**38:13 - 38:24**

Lukáš Kellerstein: Nicméně, byl docela drahej eh, A tady tři dolary a dvanáct dolarů. A tím, že mu dáváte vlastně obrázky, tak se to celkem prodražilo.

**38:25 - 38:32**

Lukáš Kellerstein: Z toho důvodu vznikly i Jiný další pomocný modely. Jeden z nich si právě budeme ukazovat, kterej nahrazoval tudletu funkcionitu.

**38:32 - 38:51**

Lukáš Kellerstein: Nicméně, dneska už, eh, všechny vlastně, fu Mm, tydle Ty schopnosti toho Computer Use modelu měly bejt dostupný v jakýmkoli novým modelu vod Open Eye. To znamená, že dneska už ty Computer use Funkcionality,

**38:52 - 39:08**

Lukáš Kellerstein: Eh, sou zakomponovaný. Nebo ty trénovací data? A ten proces toho tréninku jsou zakomponovaný. Když, eh, vlastně, se trénuje novej model od Open, To znamená, už byste si měli bejt schopný zvolit ňákej levnější model třeba. Tadydle ten tera

**39:08 - 39:12**

Lukáš Kellerstein: a. Ten by měl bejt schopnej vlastně dělat Computer už taky.

**39:13 - 39:19**

Lukáš Kellerstein: Měli byste to bejt schopný použít třeba i na tý Luně. Ale otázka je, jako jak.

**39:20 - 39:26**

Lukáš Kellerstein: Jak moc dobře tejdle ten Malej model bude vlastně, eh, schopnej, eh,

**39:27 - 39:32**

Lukáš Kellerstein: zpracovávat tydle ty složitější úlohy, který vlastně vyžaduje.

**39:33 - 39:40**

Lukáš Kellerstein: Já se teďkon tady je Computer Use Supported, Jo, Takže v tu chvíli, vidíte že sice můžete zkusit tadydle tu teru,

**39:41 - 39:49**

Lukáš Kellerstein: ale nebude úplně dobře fungovat. Můžeme si to pak ke konci hodiny zkusit, eh, spolu.

**39:51 - 40:03**

Lukáš Kellerstein: Tak to jsem chtěl říct jenom ty. Computer Use. A chtěl jsem říct, že existujou vlastně dedikovaný modely, nebo že existovaly Dedikovaný modely. Ale dneska už ty novější modely mají ten Computer Use v sobě.

**40:04 - 40:07**

Lukáš Kellerstein: Zároveň bysem chtěl říct.

**40:14 - 40:17**

Lukáš Kellerstein: Tak ještě řeknu jednu věc a Pak se vrátím k tomu.

**40:18 - 40:25**

Lukáš Kellerstein: Zároveň by sem chtěl říct, že vy najdete po internetu i jiný další Computer Us Řešení

**40:25 - 40:28**

Lukáš Kellerstein: Jeden Je právě Tadydle ten kuah

## Strana 18

**40:38 - 40:43**

Lukáš Kellerstein: Tak tadydle qua Computer Use agent.

**40:43 - 40:50**

Lukáš Kellerstein: Jo, eh, rozdíl mezi řešením který, vy najdete

**40:51 - 40:58**

Lukáš Kellerstein: na Git Hub U a tom řešení který vám dávám já, je to, že, eh,

**41:00 - 41:05**

Lukáš Kellerstein: tydle ty řešení vlastně. Eh, pouštěj, toho agenta

**41:06 - 41:09**

Lukáš Kellerstein: eh, Na, tý vrt v tý virtuální mašině

**41:10 - 41:25**

Lukáš Kellerstein: Jo, To znamená, že vy máte vlastně vy. Von to pustí virtuální mašinu. Nakopíruje tam vlastně toho agenta s tím Initialmcpinitiallangenglish serverem a pustí toho agenta uvnitř tý virtuální mašiny.

**41:26 - 41:28**

Lukáš Kellerstein: To, znamená, že eh,

**41:32 - 41:44**

Lukáš Kellerstein: to znamená, že vlastně pokuď budete chtít pouštět eh, těch, agentů víc musíte vlastně Nakopírovat tam těch agentů víc. A Teďkon. Musíte řešit jejich kooperaci na úrovni

**41:44 - 41:58**

Lukáš Kellerstein: tý virtuální mašiny a zároveň pokuď. Budete chtít mít agenta třeba Případně, kterej ovládá vícero virtuálních mašin. Tak todle to vlastně není umožněný, protože voni žijou izolovaně. Vlastně v tý virtuální mašině

**41:59 - 42:14**

Lukáš Kellerstein: Co je na tomhletom řešení dobrý. Je že, ta izolace je vlastně opravdu uvnitř tý virtuální mašiny a. Žádnej z těch agentů neběží u vás na tom hostovacím počítači. Takže teďkon se jako můžete rozmejšlet, Kterej ten přístup z toho je

**42:15 - 42:23**

Lukáš Kellerstein: lepší. Eh, já jsem to zvolil tak, aby ten agent Běžel u vás a případně ten agent mohl jako ovládat

**42:23 - 42:30**

Lukáš Kellerstein: vícero počítačů najednou z ňákýho jakýhokoliv důvodu teďkon. Eh.

**42:30 - 42:47**

Lukáš Kellerstein: To, je jenom abyste, věděli Ten rozdíl, že tydlety Computer You agenti, běžej uvnitř tý virtuální mašině. Tenhle ten náš nepoběží v tý virtuální Mašině. Namísto toho tam bude mít vlastně nasazenej. Ten initialmcpinitial server, kterej my jsme si tady pustili a. Ten agent poběží u nás

**42:49 - 42:56**

Lukáš Kellerstein: eh. Tenhle Ten, způsob proč, jsem to udělal tímhle Tím způsobem je, že mi dovoluje. Vlastně,

**42:56 - 43:11**

Lukáš Kellerstein: ehm, pokuď budu chtít škálovatelně s nějakým škálovatelným způsobem, třeba testovat ňákej software tak, Jsem schopnej v kubernetýs. Vlastně pustit tydle ty počítače. Tydle ty virtuální mašiny

## Strana 19

**43:12 - 43:16**

Lukáš Kellerstein: a zároveň jsem k tomu schopnej pustit agenty jako jobbi,

**43:17 - 43:29**

Lukáš Kellerstein: Jo, A v tu chvíli jsem schopnej takhle vlastně propojit. Jedna ku jedný. A jak jsem říkal, někdy toho agenta, prostě dám úkol, kterej jde Skrz vícero virtuálních mašin.

**43:31 - 43:34**

Lukáš Kellerstein: Nicméně to nezavrhuje tu ten způsob, kterej

**43:35 - 43:53**

Lukáš Kellerstein: eh vlastně používaj. Třeba tydle ty jiný způsoby, protože pokud to nepotřebujete vyloženě Skrz vícero virtuálních mašin. Tak vlastně vyspynovat si v tom kubernetis. Jednu tu virtuální mašinu na ní nasadit toho agenta a nechat ho tam Běžet je taky, eh, validní přístup

**43:54 - 44:00**

Lukáš Kellerstein: Tam de vo to ještě, že, Eh, Častokrát u těhletěch agentů, který obsluhujou počítač,

**44:01 - 44:17**

Lukáš Kellerstein: tak vy chcete mít ňákej. Separátní způsobek kontrolovat, to co, von tam vlastně udělal a. V tu chvíli vy potřebujete udělat network Proxy a zachycovat veškerý requesty který, z tý virtuální mašiny odcházej, abyste případně zachycovali ňákou telemetry

**44:18 - 44:25**

Lukáš Kellerstein: kterou, ten počítač generuje nebo, něco takovýho a. V tu chvíli vy vlastně nechcete mít ten běh a. To volání toho ka

**44:26 - 44:35**

Lukáš Kellerstein: z tý virtuální mašiny vlastně. Ven zároveň. To bere nějaký risor Z tý virtuální mašiny takže. To vy chcete mít jakoby separovaný? Tak jenom se snažim vysvětlit ty důvody,

**44:36 - 44:47**

Lukáš Kellerstein: proč. Byste Možná nechtěli mít toho agenta uvnitř, ale pokuď to, Jako, ne, ne, není problém pro ten váš Uscase. Tak to můžete, eh,

**44:48 - 44:49**

Lukáš Kellerstein: použít taky

**44:52 - 44:52**

Lukáš Kellerstein: tak.

**44:55 - 45:04**

Lukáš Kellerstein: A teďkon Omni Parcel. To znamená, jak jsem Říkal Ty modely. Eh, maj vlastně, eh, schopnost, eh,

**45:04 - 45:21**

Lukáš Kellerstein: vám vrátit správně souřadnice. Je to proto, že k tomu byly právě natrénovaný častokrát v minulosti. Ty modely, který neměly ten computer tu funkcionalitu, tak vám byly schopný vrátit ňákou souřadnici ale. Ta souřadnice ve většině případů z devadesáti procent

## Strana 20

**45:22 - 45:34**

Lukáš Kellerstein: byla špatně. To znamená, že neuměli správně vlastně analyzovat ten obrázek. Jo, a teďkon zároveň k tomu, aby správně analyzovali ten obrázek a Správně vám vrátili tu souřadnici,

**45:35 - 45:43**

Lukáš Kellerstein: tak jste jim museli poslat vlastně ten obrázek v tý originální podobě. To znamená, že pokud to byl čtyry k displej.

**45:43 - 46:00**

Lukáš Kellerstein: Tak jste jim museli poslat nějakej čtyry k prostě obrázek. Jo, což? Obrovskej obrázek. Zase. Čím větší. Obrázek tím víc, tokenů to Zpracovává tím víc peněz vám. To vás to stálo. A teďkon jak ten agent funguje. To si tady taky ukážeme.

**46:03 - 46:06**

Lukáš Kellerstein: Asi kouknu jestli tady K tomu Mám tu prezentaci

**46:08 - 46:13**

Lukáš Kellerstein: nemám. Tak vám to vysvětlím aspoň, eh,

**46:14 - 46:17**

Lukáš Kellerstein: slovně. Nebo vám to ukážu tady na tom grafu,

**46:18 - 46:36**

Lukáš Kellerstein: tak, eh, je To, že vy pro každej krok toho agenta potřebujete zpracovávat ten obrázek. Jo, to znamená, že vy pro všechno to, co ten agent dělá, Tak musíte dycky po každým kroku si vzít skinčot a začít ho zase zpracovávat tím modelem, aby von byl schopnej se rozhodnout,

**46:37 - 46:54**

Lukáš Kellerstein: jednak co se má stát dál a jednak to, co vidí vlastně na tom počítači. To znamená, že pokuď bysme používali takovej model jako vod Open A nemusí to bejt. Dneska už ten dedikovanej Computer Use. Ale používali byste nějakej z těch posledních modelů? Ale nebyl by to ten nejlevnější,

**46:55 - 47:07**

Lukáš Kellerstein: Tak byste mu, eh, vaše plocha by měla. Nevím, devatenáct set. Devatenáct set, dvacet na tisíc osmdesát Tak mu posíláte obrázek v týdle tý kvalitě. Pokuď by ten monitor nebo ten

**47:08 - 47:21**

Lukáš Kellerstein: čtyry k displej, nebo byste to zobrazovali na čtyry k rozlišení, tak byste mu posílali todle to rozlišení. Takže samozřejmě. Jedna optimalizace je, že snížíte to rozlišení. To je. To je samozřejmě správně.

**47:21 - 47:39**

Lukáš Kellerstein: Otázka je, jestli to je něco, co vy Pro ten váš úzkej. Chcete testovat, Jestli si můžete dovolit testování tý aplikace na v takovýmdle rozlišení a a zase nebo to chcete testovat Na rozlišení, který pravděpodobně většina, lidí má na monitoru

**47:41 - 47:49**

Lukáš Kellerstein: každopádně to je. Jeden, eh jeden důvod, proč eh, ta, drahost, vlastně toho řešení protože Ten model to musí zpracovávat.

## Strana 21

**47:49 - 48:03**

Lukáš Kellerstein: To znamená, že, eh. A druhá je rychlost. Jo, to znamená že rychlost a, eh, náklad jsou vlastně dva Důvody, který se hledaly a optimalizoval, který se snažily optimalizovat to,

**48:03 - 48:11**

Lukáš Kellerstein: že ty modely vlastně v minulosti neměly žádný takovýdle komputerový schopnosti, a když Už je měli, tak byly poměrně drahý.

**48:12 - 48:19**

Lukáš Kellerstein: Takže tam přišel, eh, jeden výraznej model, kterej se, eh,

**48:19 - 48:31**

Lukáš Kellerstein: v jednu dobu byl i, dobře, eh, Vlastně vyhajpovanej. To znamená, hodně se o něm psalo, protože to vlastně bylo první. Takovej model, kterej dal možnost

**48:32 - 48:33**

Lukáš Kellerstein: agentům

**48:34 - 48:46**

Lukáš Kellerstein: ovládání toho počítače, Jo, To znamená, že se vytvořil tady model v Microsoft Research, oddělení Omni Parcer. A ten vlastně umožňoval analyzovat,

**48:47 - 48:57**

Lukáš Kellerstein: eh, jakýkoli ehm, initialuiinitial. Ať už mobilních aplikací nebo desktopovejch, aplikací nebo webovejch aplikací

**48:58 - 49:01**

Lukáš Kellerstein: Eh, a analyzovala to pomocí obrázků. To znamená

**49:02 - 49:04**

Lukáš Kellerstein: já se tady ještě budu snažit,

**49:16 - 49:23**

Lukáš Kellerstein: tak uvidíme, Jestli to bude fungovat, já tady takhle vemu Screen shot.

**49:29 - 49:35**

Lukáš Kellerstein: Jo, tady takhle jenom screenchot Uložím ho.

**49:42 - 49:45**

Lukáš Kellerstein: Tak teď by to někde měl mít S klinčoté.

**49:49 - 49:53**

Lukáš Kellerstein: Klinčo. Today Devatenáct, padesát jedna. Tak to bude vono.

**49:56 - 50:04**

Lukáš Kellerstein: Takhle vypadá originálně ten Screenchot. A teď to pošlu vlastně do toho Omniparsru Tadydle přes ten space, nebo abyste to viděli.

**50:06 - 50:08**

Lukáš Kellerstein: Tak, a vono jim to nefunguje.

**50:11 - 50:17**

Lukáš Kellerstein: Jo, no, Api Found, Tak to Vypadá Je to pořád nafixuje.

**50:18 - 50:22**

Lukáš Kellerstein: Tak maj to tady. Rozbitý To nevadí, já vám to ukážu jiným způsobem.

**50:43 - 50:45**

Lukáš Kellerstein: Tak já ještě zkusím todle.

## Strana 22

**50:46 - 50:47**

Lukáš Kellerstein: Jo, tady je Lox,

**50:52 - 51:00**

Lukáš Kellerstein: To Je lok. To sou váhy tady. Lux Tak. Steps Teda.

**51:02 - 51:03**

Lukáš Kellerstein: Tak,

**51:06 - 51:08**

Lukáš Kellerstein: to odevřít nejde

**51:09 - 51:19**

Lukáš Kellerstein: takhle. To udělám takže. Takhle vypadal třeba screen shot kterej, si vzal ten agent Vlastně v průběhu zpracování. A to, co ten omniparser udělá jako server,

**51:20 - 51:24**

Lukáš Kellerstein: tak je to, že eh, vlastně, voanotuje to, co vidí.

**51:25 - 51:28**

Lukáš Kellerstein: Jo, teď já tady Dobře, tak já vám to ukážu takhle,

**51:29 - 51:43**

Lukáš Kellerstein: eh? A vrátím je. Takže já do toho Omni Pars jako Do toho modelu, kterej si pustim kdekoliv, na jakýmkoliv svym serveru. Ať už to je tady lokálně, nebo si ho pustím, nebo si ho Nasadím někam, kde je, k dispozici Langenglishinitialgpúinitial.

**51:43 - 51:48**

Lukáš Kellerstein: Tak já mu pošlu tendle ten obrázek a von mi vrátí takovejdle obrázek,

**51:48 - 51:52**

Lukáš Kellerstein: kterej vo anotuje, každej Vlastně element, kterej vlastně vidí

**51:53 - 51:55**

Lukáš Kellerstein: Každýmu tomu elementu dá i Déčko.

**51:56 - 52:00**

Lukáš Kellerstein: A s tímhle tím obrázkem mi zároveň vrátí.

**52:00 - 52:06**

Lukáš Kellerstein: Eh, Jason soubor, kterej mi Říká, že na tom initialidinitial čku, kterej označil nulou

**52:07 - 52:10**

Lukáš Kellerstein: Tadydle jsou jeho souřadnice toho Boxu

**52:10 - 52:18**

Lukáš Kellerstein: Je to interaktivní, nebo neinteraktivní, to znamená, můžu na to kliknout, nebo Nemůžu vlastně kontent. Co je kontentem toho

**52:19 - 52:25**

Lukáš Kellerstein: jako uvnitř. Takže tomu dá nějaký vlastně vyčte z toho ten text, jestli tam Nějakej je

**52:25 - 52:31**

Lukáš Kellerstein: a případně řekne jakej, je to typ takže. Je to text byl? Tam je. Tam slovíčko edit,

**52:31 - 52:36**

Lukáš Kellerstein: a má to ňáký idéčko A tadydle Box. Vlastně tadydle jsou souřadnice toho.

## Strana 23

**52:36 - 52:42**

Lukáš Kellerstein: A kdyby vidíte, že tadydle sou to je samej text, text, text, ale ono je to Schopný rozeznat i

**52:44 - 52:46**

Lukáš Kellerstein: interaktivní elementy ikony.

**52:48 - 52:53**

Lukáš Kellerstein: Jo, tak, kony, kony, kony.

**52:55 - 52:57**

Lukáš Kellerstein: Měl by tady. Někde i tlačítko.

**52:59 - 53:01**

Lukáš Kellerstein: Text, text, text, ikona, ikona, ikona.

**53:03 - 53:06**

Lukáš Kellerstein: Tak Vypadá to, že tlačítko tam asi žádný nebylo.

**53:08 - 53:14**

Lukáš Kellerstein: Tady Ňáký Určitě tlačítka sou ale, On to možná bere jako text takže, je to vcelku jedno.

**53:15 - 53:27**

Lukáš Kellerstein: Každopádně by mi by měl rozeznat. A co je pro mě důležitý a co bude používat? I ten náš agent je, že ví, Langenglishinitialidéčko toho elementu A ví jeho souřadnice. To je pro nás to důležitý.

**53:28 - 53:39**

Lukáš Kellerstein: To, že ten model už jako si řekne že, potřebuje kliknout sem. A teď si vybere vlastně ten element. Zjistí si to jeho idéčko a vrátí mi zpátky ty jeho souženice,

**53:39 - 53:49**

Lukáš Kellerstein: tak tím pádem to Už je pro mě výhra, protože mám ty souřetnice, který sem schopnej poslat do toho initialmcpinitial serveru a ten initialmcpinitial Server je schopnej tam Přesunout tu myš a udělat ten klik

**53:51 - 53:54**

Lukáš Kellerstein: nebo kliknout do toho elementu a napsat tam něco.

**53:55 - 54:03**

Lukáš Kellerstein: Takže. Z toho důvodu ten Omniparcel byl velmi důležitej a je pořád jako důležitej. Pokuď chcete ušetřit peníze?

**54:04 - 54:21**

Lukáš Kellerstein: Protože, eh, von je vám vlastně do tohodle toho modelu, Ten je pro vás Relativně levnej. Jo, ten vám vrátí to důležitý. Tam můžete posílat ten obrázek v plný kvalitě, ale pak do toho modelu, jako takovýho sem schopnej poslat tenhle ten voantotovanej obrázek

**54:21 - 54:33**

Lukáš Kellerstein: už relativně malej, protože von už je zase schopnej z tohodle toho obrázku ten model vyčíst to idéčko A už nepotřebuje z něho ty souřadnice. Takže tam jsem schopnej posílat třeba jako

**54:34 - 54:51**

Lukáš Kellerstein: relativně malej obrázek jenom tak, aby bylo čitelný pořád To Idéčko A von viděl pořád, jako co na tý obrazovce je. A já mu k tomu posílám. Vlastně tenhle. Ten Jason Soubor, kde mu Říkám hele pokuď teda. Budeš chtítéčko Todle, to tak

## Strana 24

**54:52 - 55:04**

Lukáš Kellerstein: mi vrátí ty souřadnice. A nebo se to řeší tak že, vy mu pošlete jenom ten vobrázek a řekneš mu a. Na co bude chtít kliknout tak. Mi vrať vlastně. To je to jeho langenglishinitialidinitiallangenglish. Čko on. Vám ho vrátí.

**55:04 - 55:15**

Lukáš Kellerstein: A vy si dopočítáte, Nebo vy si z toho vyčtete tadydle ty souřadnice, Protože pak ta komunikace je vlastně vo moc o hodně Efektivnější je je vo dost levnější, protože

**55:15 - 55:24**

Lukáš Kellerstein: vy mu sice posíláte obrázek, ale ten je vo dost menší a a von tím pádem zpracovává Menší množství tokenů a zpátky vám vlastně vrací už jenom

**55:25 - 55:29**

Lukáš Kellerstein: jako Sou nebo Langenglishinitialidinitiallangenglish čko a nebo celou tu souřadnici,

**55:31 - 55:36**

Lukáš Kellerstein: tak to by byl Omniparser. Eště jsem k tomu omniparser u chtěl říct, že, eh,

**55:37 - 55:41**

Lukáš Kellerstein: se zakomponoval do modelu, kterej se jmenoval

**55:58 - 56:01**

Lukáš Kellerstein: Magma Tendle ten Magma model

**56:02 - 56:13**

Lukáš Kellerstein: a Ten se začal používat pro robotiku a jeden z těch vlastně modelů. Protože tohle. To byl takovej model, kterej, eh, jako shroma nebo z

**56:14 - 56:16**

Lukáš Kellerstein: Zmargžoval vícero modelů dohromady.

**56:17 - 56:21**

Lukáš Kellerstein: Tak nejenom že to je.

**56:22 - 56:22**

Lukáš Kellerstein: Jo,

**56:22 - 56:34**

Lukáš Kellerstein: nejenom že to používalo, Vlastně, eh, jiný modely na identifikování, vlastně pohybu toho robota Nebo měnění stavu. Jakože když vodbíral tady šuplík. Vidíte nahoře,

**56:35 - 56:45**

Lukáš Kellerstein: Tak, eh, zároveň to ale používalo vlastně ten omniparser model jednak k identifikování vlastně elementů. Pokud ten

**56:46 - 56:58**

Lukáš Kellerstein: robot musel interagovat s ňákym vlastně initialuiinitial prostředím s nějakým mobilem nebo tabletem nebo něčím takovým a zároveň to pak bylo schopný řešit i

**56:59 - 57:15**

Lukáš Kellerstein: eh trajektorie který, vlastně v tom se musely odehrávat takže. To je díky tomu tydle ty dvě věci který, jsou v týhle tý magmě. Tak vlastně pocházeli z toho omniparseru. Plus tam dali ňáký další do toho eh, vlastně,

## Strana 25

**57:16 - 57:21**

Lukáš Kellerstein: Rozeznávání, prostředí a. A, Jak jsem Říkal ten pohyb, identifikaci, pohybu

**57:21 - 57:38**

Lukáš Kellerstein: a tak dále Tak jenom, abyste, eh, rozuměli tomu, že ten význam toho omnipasu je poměrně výraznej, nebo byl výraznej. Teď je otázka, jestli ty nový modely už ho nepřekonaly. A už zase ten náklad. Vlastně v těch novejch modelech

**57:38 - 57:45**

Lukáš Kellerstein: nepřevážil tu komplexitu, kterou vy musíte dělat k tomu, abyste ten tam měli.

**57:47 - 57:54**

Lukáš Kellerstein: Já si teda myslim že, pořád to tam místo má a, pořád je to Jako ulehčení tý situace. Takže z toho důvodu i my to tam máme.

**57:55 - 58:05**

Lukáš Kellerstein: A ta ten ten prostředí, ten ten graf jakým způsobem to Vlastně bude fungovat. Bude, A zase. Ukážeme si tady ten změněnej. Vlastně,

**58:06 - 58:10**

Lukáš Kellerstein: eh, reakt agent, kterej je obohacenej o ten step,

**58:11 - 58:14**

Lukáš Kellerstein: vlastně analýzy toho Screen Shot u. Takže

**58:15 - 58:33**

Lukáš Kellerstein: je to vlastně React agent. Ale tím, že my jsme si ukázali jak ten langgraf funguje, a že eh, reakt Agent je vlastně jenom, eh, graf. No, Tak já jsem byl schopnej. A my sme tady to budem demonstrovat. Byli jsme schopný si tam přidat jeden boxík, kterej analyzoval vlastně

**58:34 - 58:48**

Lukáš Kellerstein: ten screen shot. A byli jsme schopný vlastně říct, že v tom lůpu, kterej, vlastně, eh, probíhá mezi tím agentem a tůlem. Tak jsme do něj byli schopný dát jakoby další element. A to je tajdle ten analýz.

**58:48 - 59:02**

Lukáš Kellerstein: V tu chvíli se To ten tůl se nevracel. Ten tu odpověď do agenta. Přímo Ale vracel tu odpověď. Vlastně. Do toho boxíku Analyse kde žije ten omniparser, Ten omniparser Vlastně, vrátil

**59:03 - 59:18**

Lukáš Kellerstein: si vzal screen shot, analyzoval ten screen shot a ten vlastně posílal do toho agenta a ten ho vlastně zpracovával Na základě toho obrázku on si zase je schopnej vlastně vybrat. Ňáký jinej, tool neboli. Ten tool z toho initialmcpinitial serveru

**59:19 - 59:27**

Lukáš Kellerstein: ten tool V tom initialmcpinitial serveru. Žije v tý virtuální mašině, Ten se zprocesuje a pak se vlastně vrací vrací Ta odpověď

**59:29 - 59:43**

Lukáš Kellerstein: v tom grafu do zase Toho Analyse. Tam žije ten omniparser. Ten si zase veme ten screen z tý virtuální mašiny a vlastně, zpracuje ho tím způsobem, že ho Obohatí těma boxíkama

## Strana 26

**59:43 - [01:00:00]**

Lukáš Kellerstein: zjistí, kde jsou. Jaký souřadnice to zase odchází? Do toho agenta. Ten to zase posílá s celou tou historií vlastně tý komunikace do Initiallmka. A ten zase se rozhoduje. Jakej. Ten tůl vlastně na tom v tý virtuální mašině v tom initialmcpinitial serveru bude používat dál.

**[01:00:03] - [01:00:03]**

Lukáš Kellerstein: Tak

**[01:00:08] - [01:00:16]**

Lukáš Kellerstein: takže. Pojďme si ukázat, jak ten initialmcpinitial nebo ten miniparser funguje. Abysme věděli zase, jakým způsobem funguje uvnitř.

**[01:00:17] - [01:00:28]**

Lukáš Kellerstein: Ten má githa prepozitář, Nicméně v tom Github repozitáři není úplně Github Omipurser

**[01:00:32] - [01:00:44]**

Lukáš Kellerstein: je tam řečený jak, ho pustit lokálně přes buď kondu a nebo, jako normálně s kriptem. Můžete si pustit celý to demo, který Já jsem se snažil otevřít v tom Face U

**[01:00:50] - [01:00:55]**

Lukáš Kellerstein: tadydle to tak todle to demo jste schopný si pustit taky přes rádio.

**[01:00:55] - [01:01:05]**

Lukáš Kellerstein: Takže to tady máte Vlastně, jakým způsobem ho pustit? Nicméně, pořád to všechno jakoby běží jenom eh, jako lokálně na tom vašem počítači.

**[01:01:05] - [01:01:24]**

Lukáš Kellerstein: A nemáte tady ukázaný, třeba jakým způsobem to pustit? Jako do krkontejner Takže je to, takový, že to si Stáhnete ty váhy u sebe na tom lokálu nemáte. Možnost Si to nasadit někam na ňáký vaše prostředí? Třeba na ňákou pronajatou grafickou kartu v rampodu.

**[01:01:24] - [01:01:26]**

Lukáš Kellerstein: Takže co já jsem pro vás tady udělal? Je,

**[01:01:28] - [01:01:37]**

Lukáš Kellerstein: že jsem vám tady přijal Dockerfile a v tom sem to vlastně, eh, nakonfiguroval tak, aby vy jste jako byli schopný to pustit jenom pomocí

**[01:01:38] - [01:01:47]**

Lukáš Kellerstein: er Dockerbuild a do kran. Takže těmahle těma dvouma příkazama to jako Vybyldíte ten kontejner a pustíte ho.

**[01:01:48] - [01:01:54]**

Lukáš Kellerstein: A v tu chvíli, eh, Von by vám měl běžet. Vlastně, eh, lokálně

**[01:01:54] - [01:02:00]**

Lukáš Kellerstein: bez problému, bez ňákejch nutnosti Nějaký velký konfigurace

**[01:02:00] - [01:02:03]**

Lukáš Kellerstein: a zároveň tím pádem jste schopný to i nasadit

**[01:02:04] - [01:02:08]**

Lukáš Kellerstein: do ňákýho vašeho prostředí kam Budete potřebovat

## Strana 27

**[01:02:11] - [01:02:23]**

Lukáš Kellerstein: tak máte tady. Ukázanej eh Langenglishinitialapiinitiallangenglish request, kterej do toho? De Protože ten server jako takovej má vlastně, eh, jeden nebo dva endpointy pouze

**[01:02:24] - [01:02:30]**

Lukáš Kellerstein: Takže jeden je helček, to. Jenom k tomu, abysme byli schopný se ho zeptat. Žiješ

**[01:02:31] - [01:02:37]**

Lukáš Kellerstein: a ten hlavní je tady. Pars, To znamená, vy mu předáte v tý metodě Pars.

**[01:02:38] - [01:02:39]**

Lukáš Kellerstein: Eh, Request.

**[01:02:40] - [01:02:45]**

Lukáš Kellerstein: Ten request je hlavně o tom, že mu pošlete base. Šedesát čtyřicet Ten obrázek.

**[01:02:45] - [01:02:57]**

Lukáš Kellerstein: Takže vemezete, převede do B šedesát čtyrky A ten vlastně odejde do toho Endpoint U Pro ten Omni Parcel. Tady se zavolá. Vlastně Omni Parcel Pars.

**[01:02:57] - [01:03:07]**

Lukáš Kellerstein: A ten vám vrátí vlastně Jednak ten obrázek, kterej je olejblovanej. Jsou tam ty highlight ovaný elementy. A jednak vám to vrátí ten Jason,

**[01:03:07] - [01:03:15]**

Lukáš Kellerstein: kde máte řečený jaký, déčko Je vlastně jakej element. Na jaký souřadnici? A co je tam Případně jako text.

**[01:03:16] - [01:03:18]**

Lukáš Kellerstein: A to se vám vrátí z toho apíčka

**[01:03:19] - [01:03:21]**

Lukáš Kellerstein: jo, takže Vrátí vám to ten

**[01:03:22] - [01:03:29]**

Lukáš Kellerstein: o anotovanej image. Ten Jason Soubor s všema všema elementama. A pak je tady jenom jako latence,

**[01:03:29] - [01:03:36]**

Lukáš Kellerstein: abysme si byli schopný spočítat. Za jak dlouho nám vlastně vrátil tu vodpověď? Je to proto, abyste si byli schopný porovnat

**[01:03:37] - [01:03:41]**

Lukáš Kellerstein: Jak dlouho. Vám trvá vlastně analyzovat Takovejdle vobrázek.

**[01:03:41] - [01:03:55]**

Lukáš Kellerstein: Ehm, na grafickejch kartách já jsem měl šestnácti gigovou kartu. Langenglishinitialnviddinitiallangenglish Eště na starym počítači a tam mi to trvalo přibližně asi Jednu vteřinu do jedný vteřiny byla ta analýza.

**[01:03:55] - [01:04:02]**

Lukáš Kellerstein: Uvidíme tady, Eh, jak rychle mi to bude vracet? Vlastně ty odpovědi a už to nepamatuju, Jak rychle to vlastně vrací? Ani tady

## Strana 28

**[01:04:04] - [01:04:05]**

Lukáš Kellerstein: na tom meku tak

**[01:04:11] - [01:04:19]**

Lukáš Kellerstein: přemejšlím. Jestli má smysl se prodírat, tím, jak ten omniparser funguje,

**[01:04:22] - [01:04:28]**

Lukáš Kellerstein: myslím si, že? Asi to nemá důležitost pro vás se tím procházet.

**[01:04:31] - [01:04:45]**

Lukáš Kellerstein: Jsou různý další metody. Vlastně toho langenglishinitialocrinitiallangenglish Neboli toho, jak vlastně rozpoznávat z toho obrázku a vytěžovat nějaký elementy. Vy todle To koneckonců byste mohli použít vlastně na cokoliv. Jo, i na fakturu.

**[01:04:45] - [01:04:56]**

Lukáš Kellerstein: Tak byste byli schopný vlastně identifikovat části tý faktury. Takže těch metod na Langenglishinitialocinitiallangenglish je víc todle. To je ale vyloženě jako model přizpůsobenej

**[01:04:57] - [01:05:05]**

Lukáš Kellerstein: na analyzování elementů Takže Ta Idea zatím bylo. Hele, pojďme agentům dát k dispozici.

**[01:05:07] - [01:05:20]**

Lukáš Kellerstein: Pojďme dát k dispozici vlastně schopnost ovládat počítače, protože, eh, spousta aplikací, který eh, se používaj. Dneska tak jsou i jako

**[01:05:21] - [01:05:32]**

Lukáš Kellerstein: Ne, ne některý jsou nevebový aplikace. Jsou to nativní aplikace a v tu chvíli vlastně máte problém tam používat něco, jako je Play Write. Pokud se nepletu, tak

**[01:05:34] - [01:05:38]**

Lukáš Kellerstein: účetní systém pohoda

**[01:05:41] - [01:05:48]**

Lukáš Kellerstein: taky nemá vlastně žádný webový rozhraní. Je to vždycky nativní aplikace, kterou si spouštíte. Tak přesně pro takovýdle typy aplikací,

**[01:05:48] - [01:05:54]**

Lukáš Kellerstein: Eh, se analyzovalo a říkalo, že by bylo dobrý vlastně eh

**[01:05:54] - [01:06:03]**

Lukáš Kellerstein: dát tomu agentovi možnost ovládat ten počítač, aby byl schopnej ovládat i takovýdle typy aplikací, který třeba ve zdravotnictví. Víte, takový ty starý

**[01:06:04] - [01:06:16]**

Lukáš Kellerstein: aplikace na poště, Jo, A Tydle těch institucích je spousta takovejch aplikací. Takže se přemejšlelo. Ale buď voni se budou muset přizpůsobit a voni budou muset ty aplikace všechny vyměnit

**[01:06:17] - [01:06:30]**

Lukáš Kellerstein: nebo jim dát ňáký prostě. Initialmcpinitial servery před to aby, ty agenti byli schopný ovládat a, nebo ty agenti se přizpůsoběj a naučí se ovládat i jako obyčejný počítače.

## Strana 29

**[01:06:31] - [01:06:34]**

Lukáš Kellerstein: První idea byla. Teda. Hele, pojďme jim dát ten počítač.

**[01:06:35] - [01:06:41]**

Lukáš Kellerstein: Eh, druhá idea bylo. Hele, pojďme do všech počítačů dát initialmcpinitial servery.

**[01:06:41] - [01:06:51]**

Lukáš Kellerstein: Jakože Windows Y by měly initialmcpinitial servery, který by dovolovaly. A vlastně tenhle ten initialmcpinitial Server, kterej my jsme udělali, by. Byl by Default vlastně už

**[01:06:52] - [01:07:11]**

Lukáš Kellerstein: ve Windows. Ech, vy byste si ho byli schopni jenom tak jako zapnout v ňáký settings jako tam Zaškrtnout si ho pustit. A von by se pustil tím pádem veškerý ty. Agenti který, vy máte lokálně jo? Cloud, By najednou vlastně získali tu možnost dělat ten computer

**[01:07:11] - [01:07:16]**

Lukáš Kellerstein: nativně. Dalo by se říct, Eh, v těch Windows Ech jako takovejch.

**[01:07:18] - [01:07:28]**

Lukáš Kellerstein: Dneska to samozřejmě vobcházej. A máte ten už taky, akorát Tam není. Ten initialmcpinitial Severe. Vlastně napevno. Ale vono to zas tak nevadí. Ten initialmcpinitial. Servere.

**[01:07:28] - [01:07:32]**

Lukáš Kellerstein: Eh, může mít ten kloud Nebo či langenglishinitialgptinitiallangenglish samo o sobě.

**[01:07:35] - [01:07:48]**

Lukáš Kellerstein: Tak to by byl ten omni parcel. Ten nám teda Ten si tady pustíme. To znamená, že initialmcpinitial Rovnou mám puštěnej. A teď si tady pustím ten omniparser. Takže tady zase nějakej initialuvcinitiallangenglish. Pardon,

**[01:07:49] - [01:07:56]**

Lukáš Kellerstein: ráno a teď tady je server server Pie

**[01:07:57] - [01:08:00]**

Lukáš Kellerstein: A v tu chvíli se mi pustí. Vlastně

**[01:08:01] - [01:08:04]**

Lukáš Kellerstein: jo, já jsem na initialmcpinitial serveru, takže to je špatně.

**[01:08:07] - [01:08:12]**

Lukáš Kellerstein: Já jsem potřeboval jít na ten na tu trojku.

**[01:08:14] - [01:08:18]**

Lukáš Kellerstein: Tak Juvei Run server.

**[01:08:25] - [01:08:30]**

Lukáš Kellerstein: Tak první, co vám se bude pravděpodobně dít tak, je

**[01:08:31] - [01:08:49]**

Lukáš Kellerstein: eh, že, se začnou stahovat eh váhy Toho modelu protože Přece jenom je to model. Je to teda o hodně menší model, než je velký jazykovej model, ale pořád to je Vlastně model. To znamená. Pořád tam potřebujete stáhnout ňáký váhy

## Strana 30

**[01:08:49] - [01:08:54]**

Lukáš Kellerstein: takže to. By mělo bejt všechno vyřešený to by. Se všechno mělo stát automaticky Tadydle na to

**[01:08:54] - [01:08:59]**

Lukáš Kellerstein: skript, kterej se provolává tím serverem a řeší se vlastně. Jestli,

**[01:08:59] - [01:09:11]**

Lukáš Kellerstein: Ty ta. Cesta těch vah Tadydle ta. Složka vejc existuje Jestli neexistuje, tak se vlastně stáhne a vytvoří. Takže to by se všechno mělo stát automaticky. To je všechno něco, co,

**[01:09:11] - [01:09:25]**

Lukáš Kellerstein: eh, je to Při ta přidaná hodnota toho scriptu, kterej vám tady dávám, včetně toho Dukru. A včetně toho, že to funguje na Eh Meku, ten originální na meku nefungoval.

**[01:09:28] - [01:09:40]**

Lukáš Kellerstein: Tak to teda bude. Ve výsledku Pustí vlastně server, kterej má de facto jenom ten end Point Pars. To je ten hlavní end point. A tím pádem ty, eh, agenti sou schopný ho využívat.

**[01:09:41] - [01:09:59]**

Lukáš Kellerstein: Takže kromě toho, že bysme měli ten setup s A Agentem Tak jak ho známe? Reakt agenta obyčejnýho. Tak potřebujeme dvě dodatečný věci mít ve virtuální mašině nebo koneckonců na tý vaší lokální mašině ale Jak říkám, z bezpečnostního důvodu

**[01:10:00] - [01:10:17]**

Lukáš Kellerstein: jsem to dal do tý virtuální mašiny tak. Tam máme initialmcpinitiallangenglish Server kterej, je schopnej obsluhovat počítač a zároveň Máme ten Omniparse, kterej je schopnej analyzovat ty toho počítače, aby zase ten model se byl co nejlíp co nej nejlíp schopnej rozhodovat

**[01:10:18] - [01:10:25]**

Lukáš Kellerstein: k Tomu Computer u sem chtěl ještě ukázat. Jmenuje se. Existuje tady Benchmark, kterej se jmenuje Os World.

**[01:10:28] - [01:10:32]**

Lukáš Kellerstein: Je to jedinej Teďkon Benchmark, kterej se, Eh, udržuje.

**[01:10:34] - [01:10:37]**

Lukáš Kellerstein: Microsoft měl svůj benchmark.

**[01:10:40] - [01:10:47]**

Lukáš Kellerstein: Ten se jmenoval Microsoft Os World Alternative.

**[01:10:53] - [01:10:56]**

Lukáš Kellerstein: Jo, Windows Agent Arena. No, to je ono

**[01:10:58] - [01:11:04]**

Lukáš Kellerstein: a to bylo Vlastně pro Windows y Takže tam Voni testovali vlastně agenty,

**[01:11:05] - [01:11:12]**

Lukáš Kellerstein: jak jsou dobrý ve vykonávání tasků. Eh, nad Windows sama. Jenom

## Strana 31

**[01:11:14] - [01:11:21]**

Lukáš Kellerstein: to je, protože Ten Initialosinitial World, kterej to byl. Původně. To byl ten, ze kterýho tenhle ten video z agent Arina vychází.

**[01:11:22] - [01:11:28]**

Lukáš Kellerstein: Tak ten byl vlastně na Linuxu. Postavenej z toho důvodu, že Linus je zdarma a,

**[01:11:28] - [01:11:44]**

Lukáš Kellerstein: eh, testovali vlastně agenty na tom, jak dobře umí vykonávat tásky na Linux u Takže vodvírat terminál. Psát tam nějaký příkazy, jo? Vidíte tady ovládání obrázků a nějakejch open source software Ů který, edituje obrázky

**[01:11:44] - [01:11:52]**

Lukáš Kellerstein: řešil se, tam opravdu poměrně dost. Eh, Task Ů který, vlastně ten agent jima Musel procházet

**[01:11:52] - [01:12:02]**

Lukáš Kellerstein: takže. Jenom kdybyste na to narazili proto. To říkám že, tady Existuje tam Windows Agent Arena. Nicméně, ten eh, ta Windows. Agent Arina se neudržuje.

**[01:12:05] - [01:12:07]**

Lukáš Kellerstein: Microsoft si ji stáhnul. Tak je to pravda.

**[01:12:08] - [01:12:24]**

Lukáš Kellerstein: Microsoft si stáhnul, Eh, ty dva roky zpátky. Vlastně z Open Source nástroje do interního nástroje A nakonec ty lidi, který na tom participujou, tak na to. Pořád to vyvíjej Nebo teď? Nevim tu aktuální stav. Jestli to,

**[01:12:24] - [01:12:32]**

Lukáš Kellerstein: Microsoft tam nezrušil ten tým, ale pracovali na tom interně, takže todle to nepoužívejte. Kdybyste na to jako narazili

**[01:12:33] - [01:12:44]**

Lukáš Kellerstein: případně, používejte tadydle ten Benchmark. A proč ten Benchmark ukazuju Teďkom tak tady někde je tady ukázaný Vlastně ta konfigurace. A i u tohodle toho Os World.

**[01:12:45] - [01:12:52]**

Lukáš Kellerstein: Ten agent běží. Vlastně v tý virtuální mašině. Jo, takže to je jenom, eh, Ukázka.

**[01:12:57] - [01:13:03]**

Lukáš Kellerstein: Tadydle jsem chtěl ukázat někde, jestli to pořád tady je,

**[01:13:08] - [01:13:11]**

Lukáš Kellerstein: Eh, ten Benchmark jako takovej

**[01:13:16] - [01:13:34]**

Lukáš Kellerstein: tak, abyste si dokázali představit jenom, eh, v Kolika procentech? Ty agenti vlastně jsou schopný vykonávat ty různorodý tásky Jo, tak, abyste věděli, že to není třeba dvacet procent případů, kdy von Ten tář splní, ale je to třeba osmdesát šest případů. V případě tadydle toho

**[01:13:35] - [01:13:44]**

Lukáš Kellerstein: Clauda Fabel Teďkon tadydle. Eh, jeden milion, parametr kontext a Je to Fable Pět

## Strana 32

**[01:13:46] - [01:13:53]**

Lukáš Kellerstein: teď je tady vlastně fejb. Eh, dvojka. Já nevím, proč tady tomu říkají pět teda.

**[01:13:54] - [01:13:57]**

Lukáš Kellerstein: A Vono, Ehm, Claude,

**[01:13:59] - [01:14:04]**

Lukáš Kellerstein: Model Jo, pět, dva, pět, dva. Jo, jo, pravda. Voni to popravili stejně jako ten opus.

**[01:14:05] - [01:14:14]**

Lukáš Kellerstein: Takže pět, dva. Takže tadydle. To je ta pětka, Takže ta pět dvojka zase bude eště jako výrazně lepší. Já jsem chtěl ukázat,

**[01:14:16] - [01:14:20]**

Lukáš Kellerstein: protože oni tady nepoužívali a ne, netestovali jenom modely,

**[01:14:23] - [01:14:27]**

Lukáš Kellerstein: ale Jestli si dobře vzpomínám tak, tady testovali i agenty

**[01:14:29] - [01:14:31]**

Lukáš Kellerstein: ale. Todle už se mi zdá hodně dole

**[01:14:34] - [01:14:40]**

Lukáš Kellerstein: takže, buď ten model tady z toho vyřadili. A nebo. To je v tom Omniparsru. Ten Benchmark.

**[01:14:41] - [01:14:43]**

Lukáš Kellerstein: Omniparser. Benchmark.

**[01:14:53] - [01:14:55]**

Lukáš Kellerstein: Tak to je ten abstrakt

**[01:14:59] - [01:15:14]**

Lukáš Kellerstein: tak tadydle v tom Benchmark U bylo vidět, že, eh, model. Vlastně, i když je hodně malej, ale používal ten Omni parcel, tak dosahoval. Vlastně, eh, jako jedny z těch nejvyšších hodnot, který vlastně voni byli schopný

**[01:15:14] - [01:15:21]**

Lukáš Kellerstein: naměřit. Jo, to znamená, že ty modely samy o sobě ani nemusely mít tu schopnost toho Computer Use,

**[01:15:22] - [01:15:26]**

Lukáš Kellerstein: Ale pokud se mu jim dali ten eh, ten, eh,

**[01:15:27] - [01:15:36]**

Lukáš Kellerstein: ten obrázek před zpracovanej tím omniparser Em, tak vlastně. Se začali dosahovat poměrně výraznejch vylepšení v tom

**[01:15:36] - [01:15:47]**

Lukáš Kellerstein: relativně malý peníze. Takže jenom jsem chtěl říct, že ten Only parcer si sám testoval na něčem, jako je právě ten Initialosinitial World na těch stejnejch táskách

**[01:15:47] - [01:15:59]**

Lukáš Kellerstein: ty stejný věci. A bylo vidět, že i vlastně malý modely. Hodně malý modely, který jenom stačilo, aby ho měli zpracovávat vobrázky. Neměli tam žádnou? Vlastně tréninkovej proces toho

## Strana 33

**[01:15:59] - [01:16:08]**

Lukáš Kellerstein: Computer Use. Tak vlastně byli schopný testovat mobilní aplikace, gestupový aplikace a vlastně To fungovalo,

**[01:16:08] - [01:16:14]**

Lukáš Kellerstein: Eh, Tadydle to ukázaly na Langenglishinitialgptinitiallangenglish Čtyři v. Já si myslím, že to má bejt čtyři. O Teda

**[01:16:15] - [01:16:27]**

Lukáš Kellerstein: já jsem to sám testoval na tý Langenglishinitialgptinitiallangenglish čtyři o modelu. A tam to fungovalo jako už na tak, jakoby malej model Defacto nebo Starej model, tak to fungovalo velmi pěkně

**[01:16:30] - [01:16:35]**

Lukáš Kellerstein: tak. My si to dneska budem ukazovat teda. Na eh, džema čtyři. Modelu

**[01:16:36] - [01:16:41]**

Lukáš Kellerstein: čtyři Budeme používat dvacet šest bilionů parametrů tady U mě lokálně

**[01:16:42] - [01:16:53]**

Lukáš Kellerstein: Takže je to teda Mixture of Expert model, kterej má, eh, vícero a vícero expertů

**[01:16:54] - [01:16:59]**

Lukáš Kellerstein: a, eh, dohromady to má teda Dvacet šest bilionů parametrů.

**[01:17:03] - [01:17:12]**

Lukáš Kellerstein: Tak ten by měl bejt celkem přívětivej k jako co? Se týče nároků na výkon zároveň by to mělo ale Jako poskytovat

**[01:17:13] - [01:17:25]**

Lukáš Kellerstein: celkem vhodný. Eh, výsledky nebo performance co se týče jako výstupu. To znamená poměr. Cena výkon takzvaně je celkem

**[01:17:26] - [01:17:34]**

Lukáš Kellerstein: vhodná, to znamená On si tady aktivuje několik expertů z menších expertů

**[01:17:34] - [01:17:40]**

Lukáš Kellerstein: a tím pádem, Eh, vlastně nepoužívá celejch těch dvacet šest bilionů parametrů,

**[01:17:41] - [01:17:45]**

Lukáš Kellerstein: takže nepotřebuje tolik zdrojů vode mě ale zároveň

**[01:17:45] - [01:17:50]**

Lukáš Kellerstein: je schopnej v případě potřeby vlastně aktivovat víc těch expertů

**[01:17:51] - [01:18:00]**

Lukáš Kellerstein: tak. To by bylo eh, K, tomu to znamená Běžně nám tady Omnipas Lokálně v ve virtuální mašině nám běží. Teda ten initialmcpinitial. Server.

**[01:18:03] - [01:18:08]**

Lukáš Kellerstein: Tadydle ho máme a můžeme se podívat, jak vypadá Ten agent jako takovej

## Strana 34

**[01:18:08] - [01:18:13]**

Lukáš Kellerstein: to znamená, eh. Jak jsem říkal, když se podíváme na ten graf, tak ten graf vypadá zhruba takhle.

**[01:18:15] - [01:18:17]**

Lukáš Kellerstein: Já tady Překliknu jenom na ten agent. Tak

**[01:18:19] - [01:18:29]**

Lukáš Kellerstein: to znamená, eh, Mainscript by měl bejt celkem jednoduchej tadydle Máme, teda, eh, initialmcpinitial adaptér k tomu, aby se nám držela

**[01:18:30] - [01:18:34]**

Lukáš Kellerstein: ňáká Sešna já. Doufám že, tady mám už ten

**[01:18:42] - [01:18:42]**

Lukáš Kellerstein: jo.

**[01:18:43] - [01:18:55]**

Lukáš Kellerstein: Mám. Tady ten novej initialmcpinitial server já. Jsem si říkal jestli, se Mám tam, jestli jsme tam. Jestli jsem to migroval? Jo, migroval jsem teda. Nový initialmcpinitiallangenglish. Takže to je správně.

**[01:18:56] - [01:19:05]**

Lukáš Kellerstein: Mám Tady teda podrženou tu sešnu pro celej ten rán. Jo, jenom zase Z toho důvodu, abych tam měl ten ten stav. Vlastně toho.

**[01:19:06] - [01:19:11]**

Lukáš Kellerstein: Myslím si, že teď Když Nad tím přemejšlim, že by to teoreticky ani nemuselo bejt potřeba

**[01:19:12] - [01:19:18]**

Lukáš Kellerstein: protože, ten piautoku Je vlastně. Tu sešnu nepotřebuje.

**[01:19:20] - [01:19:25]**

Lukáš Kellerstein: To Já Si eště Ověřim, abych vám tady neříkal nějakej nesmysl?

**[01:19:26] - [01:19:33]**

Lukáš Kellerstein: To znamená. Máme tady pro teď vodevřenou tu sešnu Eh, máme zblděnej graf. Vlastně Celýho toho agenta Toho si hned ukážeme.

**[01:19:34] - [01:19:40]**

Lukáš Kellerstein: A er začneme. Vlastně stream ovat z toho grafu er informace. A teď začneme

**[01:19:41] - [01:19:44]**

Lukáš Kellerstein: ňákým způsobem logovat a a zpracovávat

**[01:19:45] - [01:19:51]**

Lukáš Kellerstein: máme Tady interaktivní verzi. Já myslím, že my nebudeme pouštět tu interaktivní verzi. Ale

**[01:19:53] - [01:20:10]**

Lukáš Kellerstein: teď si nejsem jistej, jestliže sou argumenty jo, jestliže sou Nastavený argumenty. Propouštění toho agenta. Tak se nepouští. Ta interaktivní verze a pustí se rovnou. Ten Task, kterej mu říkáme s maximálním počtem interakcí A s adresářem, kam se loguje?

## Strana 35

**[01:20:10] - [01:20:22]**

Lukáš Kellerstein: Je tam teda nastavenej ňákej loging ve. Smyslu abysme, viděli v každej okamžik pro každej run jedna tadle Ta složka, eh, jako reprezentuje jeden run jedno spuštění

**[01:20:23] - [01:20:28]**

Lukáš Kellerstein: Je to teda formát. Eh, den, měsíc, rok a čas.

**[01:20:29] - [01:20:40]**

Lukáš Kellerstein: A v tom mám dycky Veškerý. Ty kroky, který vlastně se odehrály v rámci toho agenta. Jo, takže každá ta výměna vlastně v tom cyklu je jeden ten krok

**[01:20:40] - [01:20:44]**

Lukáš Kellerstein: A v každym tom kroku mám uložený vlastně veškerý to, co se stalo,

**[01:20:45] - [01:20:50]**

Lukáš Kellerstein: Takže typicky v jeden. Ten krok se odehraje právě to anotování toho obrázku.

**[01:20:51] - [01:21:06]**

Lukáš Kellerstein: V druhym kroce se posílá do Ka. Vlastně zprávy. Jo, vidíte, systémová zpráva. Human Message. Tady je další Human Message, kde je Ten screenshot. To si ještě ukážeme. A pak je teda ta odpověď toho,

**[01:21:07] - [01:21:17]**

Lukáš Kellerstein: že chce teda tůl. Kol Chce pustit tůl Keybo keyboard hodky A chce tam pustit tydle ty klávesový zkratky. Windows a R.

**[01:21:18] - [01:21:30]**

Lukáš Kellerstein: Jo, a zase v každém tom dalším kroku. Vy pak vidíte, co se vlastně stalo, že se pustil ten keyboard hodký Tadydle. Je vlastně ta eh, ten. Screen Shot

**[01:21:33] - [01:21:47]**

Lukáš Kellerstein: Tadydle vidíte. Že, se vlastně pouští už ten Eh, ten Windows. R Jo, že Vidíte, že tadydle už vlastně je, vidět, že ten Windows R se pustil to. Je jako spusť windows R znamená spusť,

**[01:21:48] - [01:21:58]**

Lukáš Kellerstein: nebo Ran a tadydle. Pak máte zase, co se děje dál? Jo, teď tam chci napsat. Note Note, Pet, Jo, do toho do toho, Eh, vokýnka. Vlastně

**[01:21:59] - [01:22:15]**

Lukáš Kellerstein: a tak dále, a tak dále. Takže to jenom, abyste věděli, že tady máme tu to logování, abysme byli schopný trekovat, Co se vlastně děje. Ideálnější logování. Samozřejmě by byl ten tracing. Takže zase pro ty z vás, že si to budou chtít adaptovat nebo vylepšit

**[01:22:16] - [01:22:26]**

Lukáš Kellerstein: tak logování do ňákýho toho někam kde, vlastně se ty eh kroky daj ukládat taky Tak by bylo eh, si, myslim Optimálnější

**[01:22:30] - [01:22:33]**

Lukáš Kellerstein: tak. To jsou tady logi pojďme. Se podívat na ten graf

**[01:22:33] - [01:22:46]**

Lukáš Kellerstein: jako takovej tak. To znamená eh, zase zjednodušeně ten. Graf vypadá Tak, že máme zase stavovej graf. Máme initiallm Ko s tůlama. Ty tůly jsme dostali z initialmcpinitial serveru,

## Strana 36

**[01:22:46] - [01:22:57]**

Lukáš Kellerstein: Takže to je ten náš, agent, To je to naše volání. Toho máme. Tady Teda Node Analyse. Kdy se teda provádí? Tadydle ten Note Make Analyse. Note,

**[01:22:58] - [01:23:08]**

Lukáš Kellerstein: pak se tady Provádí agent Mode neboli. To je to volání toho lelemka. A potom. Je tady Toul Note, kde sou všechny ty tůly? Vlastně Eh, předpřipravený,

**[01:23:09] - [01:23:28]**

Lukáš Kellerstein: Nastavuju teda start. Takže ze startu to jde do analýzy z analýzy. To jde do. Agenta z agenta. To jde teď někam Máme tady Tu Conditional Edge. Tadydle je teda definované. Ta, ta, to, kam se jde? Jo, to je ta metoda. Tady to znamená, jestliže ta poslední

**[01:23:29] - [01:23:46]**

Lukáš Kellerstein: Zpráva obsahuje tůl kol. Tak to jde do, eh, do tůlk. Tůlnoudy. Jestliže neobsahuje, tak se jde do konce. Takže tadydle jsou vlastně ošetřený ty konce, Jinak to jde vždycky. Vlastně do toho tůlu

**[01:23:46] - [01:24:00]**

Lukáš Kellerstein: a stůlů to jde vždycky do tý analýzy zpátky, takže. To je jenom prostě Vysvětlenej tadydle ten obrázek. A teďkon si pojďme ukázat ta tůlnouda je Celkem jasná, protože tam, eh, používáme ten tůlnou,

**[01:24:01] - [01:24:12]**

Lukáš Kellerstein: kterej byl v Langrapu Vod nich danej. A jenom jim říkáme, tady sou ty tůly z toho initialmcpinitial serveru. A ten ta tůlnou Dan nám zajistí to volání toho initialmcpinitial serveru.

**[01:24:12] - [01:24:26]**

Lukáš Kellerstein: Eh, nicméně Eh Noda jménem Analyse a Noda jménem, Eh, a agent agent by mělo bejt zřejmý, ale Ta Noda analy Jestli něco, co, eh, jsme si neukazovali,

**[01:24:28] - [01:24:33]**

Lukáš Kellerstein: tak to znamená. Todle je. No, tady je stav. Tady je model,

**[01:24:36] - [01:24:38]**

Lukáš Kellerstein: Tak to je jenom get model.

**[01:24:39] - [01:24:41]**

Lukáš Kellerstein: Jo, tadydle sou noudy. Už to vidim.

**[01:24:42] - [01:24:52]**

Lukáš Kellerstein: Tak Tool Noda je tady. Máme ji teda přeimplementovanou z toho důvodu, že, eh, potřebujeme, eh, pracovat. Vlastně s initialmcpinitial serverem.

**[01:24:52] - [01:25:11]**

Lukáš Kellerstein: To znamená, eh, z toho důvodu jsme nemohli vzít jenom tu jejich, eh, normální definici nebo implementaci tý toulnoudy, Museli jsme si jí trošku přivohnout, ale vlastně to ničemu nevadí. Není to zas nic komplikovanýho. Takže tadydle ta implementace tý toulnoudy,

**[01:25:11] - [01:25:19]**

Lukáš Kellerstein: je to Hlavně vo tom vyvolání toho Vlastně, kterej přichází vlastně z ňákýho initialmcpinitial Serveru

## Strana 37

**[01:25:20] - [01:25:36]**

Lukáš Kellerstein: je. Tady ta agentní nouda což, tady je důležitý hlavně, ten systém Prompt, aby vlastně on viděl tu instrukci, kterou vlastně von von má následovat. A potom je to ta klasická, eh klasický

**[01:25:36] - [01:25:39]**

Lukáš Kellerstein: kol nebo volání. To znamená

**[01:25:39] - [01:25:58]**

Lukáš Kellerstein: tadydle v tý agent Metodě. Neboli v tomdle tý agent Nodě. Vlastně, dalo by se říct, protože ta make agent, Note Je taková jenom High Ordert Function. To znamená funkce, která vrací funkci a tadle. Ta funkce, která je vrácená, tak vlastně je ten je Ten agent,

**[01:26:00] - [01:26:08]**

Lukáš Kellerstein: eh. A tady nás čeká. Hlavně to zavolání toho s těma tůlama, který sou vlastně z toho initialmcpinitial serveru,

**[01:26:08] - [01:26:23]**

Lukáš Kellerstein: a ty se vlastně vyvolaj. Jo, takže to, co my tam do toho přidáváme, je, protože, eh, to je to, co my si z toho bereme z toho stavu hlavně taky. Ten vobrázek s tou instrukcí. To znamená, že jestliže tam

**[01:26:24] - [01:26:32]**

Lukáš Kellerstein: je nějaká screen a ve stavu, protože ta Analyse no Da, to si ukážeme. Ještě ta setuje ten vobrázek

**[01:26:33] - [01:26:46]**

Lukáš Kellerstein: s tím popisem do stavu. Tak Tadle ta Initiallm kol. Node, Ta agent Noda si Vlastně tu screen u z toho stavu bere. A pak tím pádem obohacuje ty zprávy, který jdou do toho initialllminitial ka

**[01:26:46] - [01:26:54]**

Lukáš Kellerstein: Že, do toho Initiallm Ka nevodchází jenom ta ofi. Originální zpráva toho uživatele. Ten prompt nebo to, co von chce, aby se stalo,

**[01:26:54] - [01:27:03]**

Lukáš Kellerstein: ale odchází tam k tomu ještě dodatečně. Vlastně ta ta screena, Ten obrázek Safbace, šedesát čtyřicet

**[01:27:04] - [01:27:09]**

Lukáš Kellerstein: Plus to, co je vidět na tý skříně, to je ten Jason soubor. Jo, ten je. Je to

**[01:27:10] - [01:27:13]**

Lukáš Kellerstein: prohnaný formát. Element Elements for Prompt.

**[01:27:14] - [01:27:18]**

Lukáš Kellerstein: Takže ta screena jako taková tam má ten obrázek, plus ten popis,

**[01:27:19] - [01:27:32]**

Lukáš Kellerstein: Takže tydle ty dvě věci jsou přidaný jako Human Message, když to odchází do Ellemka, aby von zase viděl, co bylo na tý scíně, Pak tam viděl ten Jason. A co bylo ten úkol? A moh se podle toho rozhodnout.

**[01:27:35] - [01:27:42]**

Lukáš Kellerstein: Tak, a teď je tady ta analýznoda, A Ta nedělá vlastně nic jinýho, než že převolává ten omniparser. To znamená že

## Strana 38

**[01:27:43] - [01:27:50]**

Lukáš Kellerstein: on, si veme z toho stavu velikost obrazovky, která je vlastně Nastavená na tý virtuální mašině

**[01:27:50] - [01:28:04]**

Lukáš Kellerstein: a zavolá tady metodu Analyz Screen. Ta je vlastně tadydle v tom utils Screen Analyzer, takže to si hned Ukážeme tady. Ten klient je tady. Url. Adresa toho omniparser U. A jak je velká?

**[01:28:04] - [01:28:05]**

Lukáš Kellerstein: Eh, ta vobrazovka?

**[01:28:07] - [01:28:10]**

Lukáš Kellerstein: Tak a ten Screen Allowizer neudělá nic jinýho

**[01:28:14] - [01:28:28]**

Lukáš Kellerstein: Tak kdy si veme screen shot ten Take screen shot je vlastně zavolání toho initialmcpinitial serveru. Kdy se zavolá ten tool, Jo, Vidíte, že tady zavolá ten Tool Take Screen Shot.

**[01:28:29] - [01:28:38]**

Lukáš Kellerstein: V Pro toho agenta. Tomu agentovi se teda dávaj všechny tůly, který sou na tom Initialmcpinitial serveru. Kromě toho Take screen shot.

**[01:28:38] - [01:28:42]**

Lukáš Kellerstein: Kdybyste si mohli říct, proč sem, Proč se mu teda nedá i ten take screenčot,

**[01:28:43] - [01:28:51]**

Lukáš Kellerstein: je to Z toho důvodu, že von si může rozhodnout, že se Screenchot ale taky nemusí.

**[01:28:51] - [01:28:53]**

Lukáš Kellerstein: Je to teda nedeterministická akce.

**[01:28:55] - [01:28:58]**

Lukáš Kellerstein: Takže já. Se můžu snažit vysvětlit v instrukcích.

**[01:28:59] - [01:29:02]**

Lukáš Kellerstein: Hele, po každým kroku, co uděláš, si vem screen shot.

**[01:29:03] - [01:29:08]**

Lukáš Kellerstein: To znamená, že mu vlastně po něm chce, aby po každým kroku, kterej udělá vždycky když skončí,

**[01:29:08] - [01:29:12]**

Lukáš Kellerstein: aby si zavolal na konci vlastně Ten tool take screen shot.

**[01:29:12] - [01:29:22]**

Lukáš Kellerstein: Ale sami byste viděli, že zase v Osmdesáti procentech to udělá, ale ve dvaceti procentech to neudělá zase. Pak by to rozbíjelo. Vlastně tu tu

**[01:29:23] - [01:29:26]**

Lukáš Kellerstein: ten chod toho procesu kterej já jsem mu vysvětlil, že potřebuju.

**[01:29:27] - [01:29:41]**

Lukáš Kellerstein: A protože vím, že tenhle ten proces potřebuju vždycky ve sto procentech případů a vím, že přesně, v jakym okamžiku. Se Má brát ten screen shot. Tak Z toho důvodu tam radši vložím novou noudu, která se bude jmenovat Analys

## Strana 39

**[01:29:42] - [01:29:50]**

Lukáš Kellerstein: a provede tadydle To take screen shot. Vlastně jako vždycky. A A jako deterministickým způsobem, jasným způsobem s kryptovým Způsobem

**[01:29:51] - [01:30:00]**

Lukáš Kellerstein: A tu tím pádem jemu nemusim dávat Ten tůl tech skrinčot nemusím o tim zatěžovat. On si to nemusí vybírat. Já mu to nemusím vysvětlovat, Jo, Takže

**[01:30:01] - [01:30:06]**

Lukáš Kellerstein: je je důležitý si uvědomovat ten balanc mezi tím, co vlastně víte, že se má stát? To je ten,

**[01:30:07] - [01:30:17]**

Lukáš Kellerstein: to. To si nechte v tom kódu a jemu Nechte jenom ty části, kdy vod něj chcete ňákou tu I invenci ne? Něco? Co, se má vlastně

**[01:30:18] - [01:30:29]**

Lukáš Kellerstein: von Má zjistit že, se má udělat. Von si má vybrat ty kroky. A jakmile ten krok se má stát, tak je mnohem lepší mít tadydle takovouhle a tím pádem zavolat ten Screenshot automaticky.

**[01:30:31] - [01:30:43]**

Lukáš Kellerstein: To je vzání toho Screenshot. U. To je že se dostanu jenom ten screenshot z tý virtuální mašiny. Teď ho Potřebuju zpracovat tím Omnipars. Em, to znamená, že ten screen shot si převedu do bej šedesát čtyrky.

**[01:30:44] - [01:31:01]**

Lukáš Kellerstein: Vemu si tady případně pozici tý myši V případě, že to potřebuju, nebo že tam je potřeba ta pozice tý myši ehm potřeba. To, vyloženě vždycky neni takže mně stačí, Defakto Hlavně ten screenchot a pak si tady zavolám normálně po Streck West Em

**[01:31:02] - [01:31:09]**

Lukáš Kellerstein: Omniparser Initialurlinitial A pošlu to vlastně a pošlu mu ten base Šedesát čtyři obrázek.

**[01:31:10] - [01:31:17]**

Lukáš Kellerstein: Takže ten Omni Parsel bude vypadat něco jako Url Adresa, lomeno, Pars

**[01:31:18] - [01:31:23]**

Lukáš Kellerstein: Koukáme Jenom jestli to tady někde bude viditelný on Je pár server.

**[01:31:24] - [01:31:27]**

Lukáš Kellerstein: Jo, vona je tady Vlastně o mě pár sudlinitial

**[01:31:28] - [01:31:31]**

Lukáš Kellerstein: a ta se řeší omnepars. Url.

**[01:31:32] - [01:31:37]**

Lukáš Kellerstein: To se Bude vytahovat z ňákej Environment Variables make analyse note.

**[01:31:38] - [01:31:43]**

Lukáš Kellerstein: Takže to je v Tom grafu Nepocher Url.

**[01:31:46] - [01:31:48]**

Lukáš Kellerstein: Tak to je zase v Bild Craft,

## Strana 40

**[01:31:53] - [01:31:56]**

Lukáš Kellerstein: tak blond, krav omnepar Sourlinitial.

**[01:31:58] - [01:32:04]**

Lukáš Kellerstein: A to je tady braná s Environment. Proměnný v případě, že by tam nebyla nasetovaná environment proměná Tak tady, vidíte tu

**[01:32:05] - [01:32:13]**

Lukáš Kellerstein: Url adresu na Lokálhost, Což je vlastně to, co se stane, to, co se použije. Takže vidíte, že tady má tu Lomeno Pars? To je ten Endpoint.

**[01:32:14] - [01:32:16]**

Lukáš Kellerstein: Takže ten ve výsledku řekne

**[01:32:24] - [01:32:32]**

Lukáš Kellerstein: vypársuj Omnipár stře tadydle ten. Eh, Ten, obrázek s bej šedesát Čtyrkou tadydle. V. Tom mám respons

**[01:32:33] - [01:32:39]**

Lukáš Kellerstein: z Tý respons si převedu tu responci. Převedu na Jason a z toho si vemu dvě,

**[01:32:40] - [01:32:43]**

Lukáš Kellerstein: dvě, Věci Jednak si z toho vemu ten list

**[01:32:44] - [01:32:52]**

Lukáš Kellerstein: těch prvků těch elementů s jejich souřadnicema. A jednak si z toho tady vemu ten obrázek z Bej šedesát čtyřicet, kterej je

**[01:32:53] - [01:33:05]**

Lukáš Kellerstein: tadydle mam Ty elementy, jejich list a seznam a čka. A tadydle mam ten vobrázek. Kde jsou ty idéčka? Vidět v jakejch sou boxíkách a tak dále.

**[01:33:08] - [01:33:10]**

Lukáš Kellerstein: Tak a to si nastavím do toho stavu,

**[01:33:11] - [01:33:18]**

Lukáš Kellerstein: jo? Takže do stavu si nastavím toho grafu. Toho langgrafu si nastavím vlastně ten obrázek, Bej šedesát čtyrce

**[01:33:19] - [01:33:29]**

Lukáš Kellerstein: zároveň. Pak si uložim ten obrázek tadydle těch logů. Takže to sou tadydle. Nějaký ty pomocný metody plus je tady přeformátu Trošku ty, eh, ty

**[01:33:30] - [01:33:35]**

Lukáš Kellerstein: Ten seznam těch elementů tak, aby to obsahovalo. Protože vono to obsahuje

**[01:33:37] - [01:33:44]**

Lukáš Kellerstein: X y souřadnici levýho horního rohu toho elementu A pak to obsahuje. Vlastně jakoby dimenze.

**[01:33:45] - [01:33:51]**

Lukáš Kellerstein: Vo Kolik dolů a o kolik Doprava je? Ten konečnej, pravej dolní roh.

**[01:33:52] - [01:33:55]**

Lukáš Kellerstein: Takže já to chci Pře pře pře.

## Strana 41

**[01:33:56] - [01:34:08]**

Lukáš Kellerstein: Chci to překalkulovat, aby tady byl vlastně X, Y levýho horního rohu a X Y. Vlastně toho pravýho spodního rohu, Tak To je jenom taková helper metoda, která to překalkulovává.

**[01:34:09] - [01:34:12]**

Lukáš Kellerstein: A v tu chvíli vlastně mám ten graf danej dohromady.

**[01:34:16] - [01:34:25]**

Lukáš Kellerstein: Tak Tím jsme si ukázali Tadydle ty tři noudy. Zase důležitý. To pro mě je z toho důvodu, že sice tomu říkáme React agent, ale je to takovej trošku

**[01:34:26] - [01:34:26]**

Lukáš Kellerstein: Jako,

**[01:34:27] - [01:34:43]**

Lukáš Kellerstein: Mm. Enhanced React agent. To je trošku takovej vylepšenej reakt. Agent, kterej má právě tu analýzu. A není to takovej ten klasickej typickej React agent Takže Zase dobrá demonstrace toho, že Sice to je vlastně v tom konečným důsledku ten React agent

**[01:34:43] - [01:34:51]**

Lukáš Kellerstein: ale má tam ten jeden boxík navíc. Takže zase to pro nás ňáká ukázka toho že, se to dá velmi jednoduše

**[01:34:52] - [01:34:52]**

Lukáš Kellerstein: vylepšit

**[01:34:54] - [01:35:07]**

Lukáš Kellerstein: tak. Eh, to by byl reakt agent A teď my si ho tady můžeme zkusit pustit. A můžeme mu zkusit dát ňákej úkol to Znamená že, tadydle ve rýdmí bysme měli mít ňáký předefinovaný úkoly který, já jsem tady

**[01:35:08] - [01:35:11]**

Lukáš Kellerstein: vytvářel takže. Tady Sou ňáký example tasks

**[01:35:12] - [01:35:23]**

Lukáš Kellerstein: takže Buď. To můžete pustit teda timletim, způsobem A Nebo to pustíte. Jenom ten a vono to pustí ten interaktivní způsob. A vy tam do toho jako dopíšete ten task,

**[01:35:23] - [01:35:34]**

Lukáš Kellerstein: tak já bych si to zjednodušil. Tak von to tady takhle vložím. Takže první tras, kterej mu dáme, votevře si kalkulátor a vykalkuluju. Jedna dva, tři, čtyři krát Pět šest, sedm, osm, jo.

**[01:35:35] - [01:35:40]**

Lukáš Kellerstein: Tady, nám můžou nastat dvě situace takže, jsem zvědavej která, z nich nastane

**[01:35:44] - [01:35:58]**

Lukáš Kellerstein: tak. Pouštíme ho já dávám, ruce z klávesnice a můžu nastat dva případy. Buďto bude případ, kdy on se rozhodne Vlastně vodevřít kalkulátor a jenom tam napsat výsledek, To znamená, že von bude jakoby nechá zpracovat.

## Strana 42

**[01:36:00] - [01:36:02]**

Lukáš Kellerstein: Nechá zpracovat.

**[01:36:03] - [01:36:06]**

Lukáš Kellerstein: Pardon, vidím, že tady Langenglishinitialgpúinitial. Nahoře mi nijak neroste.

**[01:36:07] - [01:36:10]**

Lukáš Kellerstein: Jo, tak tady je něco špatně.

**[01:36:15] - [01:36:20]**

Lukáš Kellerstein: Er, jo, já jsem pustil omnipars Er. Pustil Jsem. Er Pustil jsem

**[01:36:20] - [01:36:36]**

Lukáš Kellerstein: eh. Initialmcpinitial server, ale nepustil jsem modely který. Se maj, eh používat To znamená tadydle k tomu máte infra složku, ve který běží to L M jako Initialai Gateway. Jo, takže my si zase pustíme jenom tu

**[01:36:37] - [01:36:38]**

Lukáš Kellerstein: lightinitial.

**[01:36:40] - [01:36:42]**

Lukáš Kellerstein: Tak to byla ta infra.

**[01:36:43] - [01:36:53]**

Lukáš Kellerstein: Tak to si jenom pustíme, aby tam tam běžela ta. A já, jak říkám, já používám ty lokální modely. Takže pro mě se používá vlastně tadydle ten Anslot.

**[01:36:53] - [01:37:05]**

Lukáš Kellerstein: Nicméně není asi problém si tam do toho přidat jakýkoli jiný modely jako Open, já nebo něco takovýho. A v tu chvíli jediný, co byste vlastně mohli z toho agenta vyhodit,

**[01:37:06] - [01:37:22]**

Lukáš Kellerstein: tak je vlastně ta analýza a Mohli byste mít obyčejnýho reaktagenta, kterej by akorát používal ten open Ai model, kterej už by měl bejt jako Computer Use ready a tím Pádem by měl bejt schopnej vám vracet ty souřadnice správně?

**[01:37:25] - [01:37:27]**

Lukáš Kellerstein: Tak já to teda tady pustím znova.

**[01:37:34] - [01:37:44]**

Lukáš Kellerstein: Tak, a teď se pojďme koukat, tak Teď se to otevřelo. Teda, tady komand Napsal to kalkulátor. Můžou se stát jako dvě věci. Buď se rozhodne teda tam vyloženě. Ten, eh,

**[01:37:46] - [01:37:50]**

Lukáš Kellerstein: Jo, tak teď se rozhodně správným způsobem tam napsal vlastně ty

**[01:37:50] - [01:37:59]**

Lukáš Kellerstein: ty čísla jo. Vidíte, že, tam napsat jedna dva, tři, čtyry pak, zmáčknu krát Pak pět šest, sedm, osm, a kliknu narovná. Se a má tady ten výsledek

**[01:37:59] - [01:38:06]**

Lukáš Kellerstein: er. U, Některejch modelů těch slabších se stávalo že, On vlastně jakoby nechal ten model spočítat ten výsledek.

## Strana 43

**[01:38:07] - [01:38:13]**

Lukáš Kellerstein: Modely jsou ale ka kategoricky jako špatný na matematiku nebo na výpočty,

**[01:38:13] - [01:38:22]**

Lukáš Kellerstein: takže když teď, Jenom když jsem to řek tak, teď jsem si vzpomněl jak, ten antropik vyřešil tu eh, Tu, eh, ten, rýmanův eh,

**[01:38:23] - [01:38:33]**

Lukáš Kellerstein: eh, rýmanovu, Rovnici Nebo Rýmanův důkaz, že to je převratnej, eh, převratná věc v matematice Teďkon. A teď se

**[01:38:33] - [01:38:38]**

Lukáš Kellerstein: jsem zvědavej, co z toho teda vzejde Já Nevím, jestli se to někdo registrovali že, to vyřešilo ten.

**[01:38:39] - [01:38:42]**

Lukáš Kellerstein: Do toho rýmanův To. To. Bylo celkem velká věc.

**[01:38:42] - [01:38:44]**

jd: Slávka ti to vedeš? Jo.

**[01:38:45] - [01:38:46]**

Lukáš Kellerstein: Ještě jednou.

**[01:38:46] - [01:38:49]**

jd: To je otázka či to mi reš. Jo.

**[01:38:49] - [01:38:55]**

Lukáš Kellerstein: Otázka. No, já čekám na nějaký potvrzení. Ale co slýchám takhle vod lidí. Tak už to bylo prej potvrzený Matematikama.

**[01:38:57] - [01:38:59]**

jd: To slaneda za taky Část to neexistuje.

**[01:39:00] - [01:39:01]**

jd: To bude trvat meseátor.

**[01:39:03] - [01:39:19]**

Lukáš Kellerstein: Je to možný, má to nějakejch přes tisíc stránek nebo Kolik to mělo? Nějakejch? Přes hodně dlouhý. Takže asi chápu, že to může trvat ňákou dobu říkám. Já, jsem se zaslech že, už to ňáký jako matematici potvrdili takže nevim,

**[01:39:20] - [01:39:24]**

Lukáš Kellerstein: nevim Co, je, na tom pravdy ale. Jestli se to teda potvrdí tak, to asi bude velká věc

**[01:39:26] - [01:39:41]**

Lukáš Kellerstein: riemanova. Hypotéza myslím. Že, se to jmenuje tak, každopádně eh, Tim sem jenom chtěl říct, že sou špatný na matematiku jako ve výsledku sou. Tohle byl zase nějakej agent, kterej na to byl přizpůsobenej na ty matematický věci.

**[01:39:41] - [01:39:50]**

Lukáš Kellerstein: Tak Někdy to nechá vypočítat ten model. A jenom to sem napíše Ten výsledek, tak jenom že tady, to je vidět, že to teda vypočítal jako tím kalkulátorem.

**[01:39:50] - [01:40:08]**

Lukáš Kellerstein: Tady. Pak vidíte vlastně ty kroky, který k tomu vedly. Takže. Vidíte každej tu analýzu toho Screenshot u. Vidíte, pokaždý, Co on se rozhod jako teda udělat Pak zase? Co další tůl? A další tůl a další tůl. Takže máte K tomu tady taky ty logi. To znamená, že tadydle pak vidíme někdy

## Strana 44

**[01:40:11] - [01:40:22]**

Lukáš Kellerstein: třicátýho. Jedenáctý, dvacet, třicet, osm. Takže tadydle Pak vidíme všechny ty kroky, včetně všech těch sklíčotů, který on si z toho bral. Jo,

**[01:40:22] - [01:40:28]**

Lukáš Kellerstein: Takže jenom si to Pak, když si to pustíte, tak vlastně uvidíte, Měli byste vidět celkově ten

**[01:40:30] - [01:40:42]**

Lukáš Kellerstein: krok po kroku, jak nad tím přemejšlel. Jo, vidíte, že má tu kalkulačku zanalyzovanou? Každý to tlačítko má idéčko, Takže, eh, je to zase celkem hezký se na to koukat a sledovat.

**[01:40:42] - [01:40:48]**

Lukáš Kellerstein: Eh, kde? Až jakoby, co všechno jsou ty modely schopný jako vyřešit.

**[01:40:49] - [01:40:54]**

Lukáš Kellerstein: Pro mě to byl třeba, eh, jako,

**[01:40:54] - [01:41:04]**

Lukáš Kellerstein: eh, důležitej krok v tom pří V tom z toho důvodu, že to umožňovalo testování aplikací Vlastně stejným způsobem, jako to,

**[01:41:04] - [01:41:18]**

Lukáš Kellerstein: jako to umož. Jako to dělaj testři. Vlastně z toho vizuálního jako prostředí, ne tím, že vlastně von bude analyzovat jako webovou aplikaci z hlediska jako elementů který, jsou v tom initialhtmlinitial

**[01:41:19] - [01:41:22]**

Lukáš Kellerstein: ale, Z hlediska jako uživatelskýho prostředí typicky

**[01:41:24] - [01:41:33]**

Lukáš Kellerstein: jakmile mi, tam, vyběhne Jako uživateli. Nějakej pop up. A ten mi schová osumdesát procent tý stránky. Tak teoreticky přes

**[01:41:34] - [01:41:38]**

Lukáš Kellerstein: eh, jsem schopnej pořád vyplnit ten formulář a Odeslat ho?

**[01:41:38] - [01:41:44]**

Lukáš Kellerstein: Jo, ale přes to klikání. Vlastně tímhle tím způsobem nejsem,

**[01:41:45] - [01:41:52]**

Lukáš Kellerstein: Protože ten model tam uvidí vlastně ten popup a nevidí tam ten formulář pod tím. Takže teoretic, Typicky na todle. To

**[01:41:53] - [01:42:01]**

Lukáš Kellerstein: tenhle. Ten typ agenta spadne zároveň. Tohle. To je schopný testovat, eh, tu aplikaci mojí aplikaci

**[01:42:02] - [01:42:11]**

Lukáš Kellerstein: Případně. Pokuď jí. Mám. Ne ne publikovanou jenom jako webovou aplikaci, ale tak jí ex, Jakoby, eh,

**[01:42:11] - [01:42:22]**

Lukáš Kellerstein: exportuju jako nativní aplikaci, třeba jako elektron aplikaci, která se instaluje na různý operační systémy. Tak pak jsem zase schopnej testovat vlastně tu exportovanou

## Strana 45

**[01:42:23] - [01:42:35]**

Lukáš Kellerstein: verzi tý aplikace Eh, tu nativní Aplikaci, Případně nebo, mobilní aplikaci. V případě zase, že to není mobilní aplikace Jako webová aplikace, která je stažená jako ňáká eh.

**[01:42:35] - [01:42:47]**

Lukáš Kellerstein: Jo. Tak, Zase nativní aplikaci. Tímhle Tím způsobem jsem schopnej zase taky testovat z pohledu toho uživatele. Z toho jak von to vidí,

**[01:42:49] - [01:43:02]**

Lukáš Kellerstein: tak, eh, to by byl takhle reakt agent. Takže tím bysme si zkusili případně, Nebo si můžete vyzkoušet různý úkoly, který jsou jak složitý. Jo, a teďkon

**[01:43:02] - [01:43:13]**

Lukáš Kellerstein: Tím samozřejmě nemusíte testovat jenom nativní aplikace. Tím můžete testovat i vlastně webový roz rozhraní. To znamená, já sem schopnej mu tady dát, a Teď, já tady jenom zavřu

**[01:43:14] - [01:43:17]**

Lukáš Kellerstein: ten kalkulátor schválně, ať má čistý prostředí.

**[01:43:17] - [01:43:31]**

Lukáš Kellerstein: Dát mu něco jako. Otevře si browser. Běž na Google Com a Vyhledej aktuální, Eh, po počasí. Jo, a teďkom vidíte, že tady si otevřel prohlížeč? Teda, protože identifikoval že prohlížeč je teda tady dole,

**[01:43:32] - [01:43:37]**

Lukáš Kellerstein: ale Teďkon. Tady začne dělat ňáký prostě, hlouposti de facto

**[01:43:41] - [01:43:46]**

Lukáš Kellerstein: tak. Radši si otevře chrom tak. Jsem rád že, něčemu takovýmu došel

**[01:43:47] - [01:43:51]**

Lukáš Kellerstein: chrom. Tam ale, Asi není nainstalovanej, protože jsem ho tam nainstaloval.

**[01:43:52] - [01:44:03]**

Lukáš Kellerstein: Takže teďkon vidíte, nebo uvidíte že eh při takovejdlech situacích ten reakt agent vlastně nemůže, nebo Neumí reagovat správně, protože se vlastně zacyklí.

**[01:44:04] - [01:44:11]**

Lukáš Kellerstein: Jo, takže některý věci vyřeší. Ale spoustu těch věcí vlastně eh, sám nevyřeší a začne se cyklit,

**[01:44:12] - [01:44:29]**

Lukáš Kellerstein: Já jsem vám dával ten příklad. Třeba s tim. Eh, s těm s těm Microsoft Teams. Vy mu řeknete napiš, Zprávu tomuhle tomu uživateli Lukášově a popřeji mu Všechno nejlepší. K narozeninám Teďkom Jednou se ho bude snažit najít V tom v tom v tý levý části,

**[01:44:29] - [01:44:36]**

Lukáš Kellerstein: Nevyjde mu to. Pak se ho bude snažit vyhledat. Teda jako v tý. V tom v tom srdči. Nevyjde mu to

**[01:44:38] - [01:44:54]**

Lukáš Kellerstein: a zacyklí se vlastně Nebo von se vlastně zacyklí už v tom, že ho nenajde v tý levý části. Jo, protože tam nemá žádnej. Ten mód nemá tam Žádnej ten step, kterej by si uvědomil. Dobře, tak stalo se todle. Tak zkusim. Vlastně jakoby jinej jinej postup.

## Strana 46

**[01:44:54] - [01:44:58]**

Lukáš Kellerstein: Nic takovýho tam není, to znamená, že von se tam častokrát zacyklí.

**[01:44:59] - [01:45:17]**

Lukáš Kellerstein: Eh, a tím pádem najdete velmi rychle limitaci. Tohodle toho reakt agenta je velmi rychlej, je velmi Efektivní není tolik drahej. Vlastně, ale, eh, častokrát. Se právě zacyklí. Takže na. Základě toho eh, a toho reálnýho použití se začali

**[01:45:19] - [01:45:25]**

Lukáš Kellerstein: identifikovat jiný Paterny, který vlastně řešej ty problémy toho reakt agenta

**[01:45:27] - [01:45:33]**

Lukáš Kellerstein: tak naloudoval current Vedr ale. Neřek mi current, Vedr takže. Možná je to problém toho Promptu.

**[01:45:35] - [01:45:39]**

Lukáš Kellerstein: Takže vyhledej Current Vedr Tak to udělá správně.

**[01:45:41] - [01:45:47]**

Lukáš Kellerstein: Můžeme mu tady zkusit dát, eh, malování jenom tak, ehm,

**[01:45:47] - [01:45:49]**

Lukáš Kellerstein: bysme asi než to tady Dopovim.

**[01:45:54] - [01:45:57]**

Lukáš Kellerstein: Tak Dont Elow confirm continu Dont Elow.

**[01:45:58] - [01:45:59]**

Lukáš Kellerstein: To by měl bejt už.

**[01:46:04] - [01:46:20]**

Lukáš Kellerstein: Takže má to určitou limitaci. A ta limitace je I Definovaná Tadydle v těch ukázkách, Eh, ta limitace bys v některejch těch případech se právě vyřeší tím, že se použije místo toho reakt agenta ten Plán execute.

**[01:46:21] - [01:46:40]**

Lukáš Kellerstein: A teď budeme tomu říkat agent jo nebo, Tomu budeme? Říkat work flow protože Vlastně Je, to jenom work flow Je To. Jenom graf, kterej má uvnitř jednoho, eh, reakt agenta a okolo něj je Ob jako vystavěná jako další další node y, který plněj delší úlohy. Takže to je prostě otázka,

**[01:46:43] - [01:46:57]**

Lukáš Kellerstein: eh? Uvidíme teda, eh jakým spu, nebo jak složitý úlohy začne umět řešit tadydle ten. Plán execute, agent Hned si ukážeme ten graf. Necháme ho to tady trošku namalovat.

**[01:46:58] - [01:47:13]**

Lukáš Kellerstein: A tam jsou vlastně ukázaný složitější úlohy. Typicky jako. Najdi si ňákej excel Dokument Spočítej mi tam, nebo vytvoř mi tam prostě ňákou další. Záložku do tý prostě spočti další věci

**[01:47:14] - [01:47:19]**

Lukáš Kellerstein: ulož. To tadydle do tý do tohodle souboru na nějakej Share Point a tak dále a tak dále. Takže

## Strana 47

**[01:47:20] - [01:47:32]**

Lukáš Kellerstein: uvidíme, jak se tam s tím popasuje ten plán Execute agent. Každopádně jemu byste měli bejt schopný dávat složitější úlohy. Je teda samozřejmě pomalejší. A je samozřejmě dražší, protože

**[01:47:32] - [01:47:46]**

Lukáš Kellerstein: má tam ten mód. Plen Má tam ten mód. Ree Plen. Má tam v sobě i toho rycht agenta. A to všechno je vlastně o dost pomalejší, protože těch kólů těch llminitial kólů je tam právě daleko víc.

**[01:47:54] - [01:48:02]**

Lukáš Kellerstein: Tak vidíte, že se tady zacykluje? Prostě, toho, že chce klikat na ten na tu souřadnici Čtyři sta šedesát, dvě stě, třicet pět.

**[01:48:08] - [01:48:11]**

Lukáš Kellerstein: Tak teď si tady vybral initialvsinitial kód. Nevím, z jakýho důvodu,

**[01:48:22] - [01:48:26]**

Lukáš Kellerstein: tak a zmáčknu Alt Tap, aby se vrátil do toho Paint u

**[01:48:38] - [01:48:43]**

Lukáš Kellerstein: Zase Altap. Jo, že vidíte, že jsou úkoly prostě ve kterejch von začne,

**[01:48:45] - [01:48:49]**

Lukáš Kellerstein: on začne, eh, a teď mi Tady padá Omniparser

**[01:48:52] - [01:48:54]**

Lukáš Kellerstein: Initialmps Backhand Out of Memory.

**[01:48:56] - [01:48:59]**

Lukáš Kellerstein: Tak nakonec tady spadnul. Ještě o mě pár sr.

**[01:49:12] - [01:49:20]**

Lukáš Kellerstein: Tak a teď mi dámka spadla Na třicet sedm, ale virtuální mašina pořád běží.

**[01:49:22] - [01:49:27]**

Lukáš Kellerstein: Takže mi ten omnipar se zabíral. Tolik místa v paměti. To je zajímavý,

**[01:49:33] - [01:49:35]**

Lukáš Kellerstein: uvidíme, jak se To bude chovat teďkon.

**[01:49:36] - [01:49:47]**

Lukáš Kellerstein: Tak každopádně, eh, todle. To mu nevyšlo. A pojďme se podívat na toho Plán exitů. Age, plán Execute agenta, ať si ukážeme aspoň tu, eh, architekturu jeho.

**[01:49:51] - [01:50:03]**

Lukáš Kellerstein: Tak máme plán Executary. Plán? Jo, takhle jednoduchý. Vlastně, ten agent v závislosti na tom, nebo v Tom Chain u jako takovým. A jak byste si asi uměli mohli představit?

**[01:50:08] - [01:50:14]**

Lukáš Kellerstein: Tak initialmcpinitial je tady úplně stejně. Todle to mě vlastně nezajímá Ten graf mě teďkom bude zajímat. Tak

**[01:50:15] - [01:50:20]**

Lukáš Kellerstein: mám tady teda plén. Execute Are Plan plen

## Strana 48

**[01:50:23] - [01:50:30]**

Lukáš Kellerstein: je jeden initiallminitiallangenglish kol, stejně tak jako jsme si To ukazovali, kterej se odehraje

**[01:50:33] - [01:50:38]**

Lukáš Kellerstein: v jedný noudě a zavolá se Ele Lenko.

**[01:50:39] - [01:50:45]**

Lukáš Kellerstein: Je to jeden llminitial kol. To znamená, že zpráva bude jenom Jedna Tomu říkám Tadydle máš task.

**[01:50:50] - [01:50:50]**

Lukáš Kellerstein: Tak

**[01:50:51] - [01:51:03]**

Lukáš Kellerstein: tadydle máš ten screen, co vidíš? Takže už když plánuje, tak mu říkám, Ukazuju mu ten vobrázek, aby viděl. Vytvoř mi ten plán A Todle je počáteční stav, ve kterým se nacházíme.

**[01:51:04] - [01:51:07]**

Lukáš Kellerstein: Z toho dostávám odpověď a vyparsovávám z toho ten plán.

**[01:51:10] - [01:51:12]**

Lukáš Kellerstein: Takže todle to je jednoduchý.

**[01:51:14] - [01:51:19]**

Lukáš Kellerstein: Tak pak je execute note, což je ten React agent, Vlastně,

**[01:51:23] - [01:51:24]**

Lukáš Kellerstein: Tak já. Se chci. Jdem podívat, jestli

**[01:51:33] - [01:51:36]**

Lukáš Kellerstein: Tak nepřepoužíváme Tady toho agenta

**[01:51:36] - [01:51:45]**

Lukáš Kellerstein: se to implementujeme znova. Takže Máme tady zase ten stav. Máme tady zase ten graf, Kde je ten agent, Je tam ten tůl jo, a

**[01:51:47] - [01:51:49]**

Lukáš Kellerstein: teď se chci podívat.

**[01:52:02] - [01:52:16]**

Lukáš Kellerstein: Teď se chci podívat, kde je ten, eh, ten screen branej a to je Analýza toho Omnipars. Protože tadydle podle toho to nevypadá, že by to bylo v tom grafu jako takovým to znamená, není tam ta Anela I Snowda.

**[01:52:18] - [01:52:31]**

Lukáš Kellerstein: Já jsem tím chtěl demonstrovat. Druhej způsob, jakým. Jakým by to mohlo fungovat, když by to byl, nebyl, ten kdyby to byl ten reakt agent. Ale nebyla by tam ta Nouda jako taková. Protože tadydle ta Nouda jako taková není,

**[01:52:37] - [01:52:47]**

Lukáš Kellerstein: tak je to tak, a tadydle je vlastně branej. Ten eh, princ. Předtím, než se ten agent vyvolá.

**[01:52:49] - [01:52:51]**

Lukáš Kellerstein: To je ten screen a screen Size

## Strana 49

**[01:52:56] - [01:52:58]**

Lukáš Kellerstein: Screen se dá jako screen Message

**[01:53:00] - [01:53:05]**

Lukáš Kellerstein: a zavolá se Operátor Wit Tools s tou zprávou.

**[01:53:10] - [01:53:17]**

Lukáš Kellerstein: Tak a todleto je execute agent. To znamená, že todleto je ten agent jako Takovej execute agent a pak je execute. Tool.

**[01:53:18] - [01:53:21]**

Lukáš Kellerstein: To znamená, že vidíte, že v tom Nodeu vo agentovi

**[01:53:23] - [01:53:26]**

Lukáš Kellerstein: předtím, než se vyvolá vlastně to Initiallm Ko,

**[01:53:27] - [01:53:34]**

Lukáš Kellerstein: Tak se veme vlastně A udělá se ten print screen manuálně a připlácne se to do tý zprávy pro volání

**[01:53:35] - [01:53:41]**

Lukáš Kellerstein: toho lelemka, To znamená, že máte tady trochu jinej

**[01:53:43] - [01:53:49]**

Lukáš Kellerstein: setup, než je tady S tím, že Todleto Analys se vlastně děje tadydle v tom agentovi,

**[01:53:50] - [01:54:05]**

Lukáš Kellerstein: to znamená, že ten tůl pak může vracet tu zprávu zpátky do toho agenta do toho node u Protože ten, note agent není jenom čistej Initiallm Kol. Ale před tím je eště zavolání toho Omniparser U. Takže zase záleží na vás, Jakým způsobem,

**[01:54:05] - [01:54:09]**

Lukáš Kellerstein: co budete preferovat, jestli si to Takhle oddělíte vizuálně

**[01:54:09] - [01:54:12]**

Lukáš Kellerstein: to nový noudy. A spojte si to takhle.

**[01:54:13] - [01:54:21]**

Lukáš Kellerstein: A nebo jestli to vemete vlastně jednoduše a necháte si tam jenom ty Dvě noudy toho agenta. Nebo to Initiallm Ko a ten tůl.

**[01:54:21] - [01:54:35]**

Lukáš Kellerstein: A v tom node u vo Tom Agentovi. Si vemete ten screen z toho Omniparsru nebo přes ten initialmcpinitial server a necháte to zpracovat tím omniparser Em a teprve potom to vlastně pošlete do toho ka,

**[01:54:38] - [01:54:45]**

Lukáš Kellerstein: tak Pak je tady rout ování to, Je jasný a? Je tady ten eh Execute, Tools A To je ta tool Noda

**[01:54:48] - [01:54:59]**

Lukáš Kellerstein: Takže, plán Noudu Máme vysvětlenou. Ten Execute. Máme vysvětlenej. A Ree Plán je vlastně ten samej jako plán. Akorát je tam prostě řečený že, má případně přeplánovat Ten plán.

**[01:55:01] - [01:55:04]**

Lukáš Kellerstein: Tak je tady zazda. Naše Tool Noda Custom.

## Strana 50

**[01:55:05] - [01:55:08]**

Lukáš Kellerstein: A celý je to spojený do takovýdleho jednoduchýho grafu,

**[01:55:12] - [01:55:21]**

Lukáš Kellerstein: tak a zase Tady máme ukázaný ty rýdmy s těma ukázkama. Takže, eh, já nevím. Já to asi nebudu úplně pouštět. Teďkon

**[01:55:21] - [01:55:24]**

Lukáš Kellerstein: místo toho se podíváme na ty ostatní příklady.

**[01:55:25] - [01:55:28]**

Lukáš Kellerstein: Každopádně se to pouští. Vlastně úplně stejně.

**[01:55:29] - [01:55:40]**

Lukáš Kellerstein: Jo, Máte mu tady ten task. Dáte mu maximálně, Kolik plénerů a kolik těch exekucí v Rámci Reakce agenta se má provést a von s tímhle tím nastavením bude fungovat.

**[01:55:44] - [01:55:48]**

Lukáš Kellerstein: Tak pojďme se podívat tady ještě na ty ostatní, tadyhle Já Agent Practically.

**[01:55:49] - [01:55:50]**

Lukáš Kellerstein: Já se tady ještě podívám,

**[01:56:00] - [01:56:02]**

Lukáš Kellerstein: Tak na tudle si hned odpovíme.

**[01:56:07] - [01:56:14]**

Lukáš Kellerstein: Tak a prakticky, eh, mám tady k tomu, eh, přidělal jsem vám tady prezentaci, Takže na tu prezentaci se teďkom podíváme

**[01:56:15] - [01:56:24]**

Lukáš Kellerstein: a projdeme si tady takový různý. Takovejch pět příkladů, každej by měl bejt zaměřenej na trochu něco jinýho. A měl by demonstrovat taky něco jinýho. Jo,

**[01:56:25] - [01:56:40]**

Lukáš Kellerstein: to znamená. Máme tady support desk, kterej mluví se zákazníkem, ňáký, Věci si vyhledává v databázi. To znamená, je tam k tomu přidaná kvadrant databáze. Zase Abyste, měli, eh, jako nějaký, teda když je to Customer Support

**[01:56:40] - [01:56:56]**

Lukáš Kellerstein: tak by z něčeho měli brát ty informace. Takže jsou tady přidaný tydle Ty pro ten Helix Robotics. Už jsme tady. Tudle tu firmu Měli tu fiktivní firmu. Tak jsou tady přidaný. Eh, Jak, se řešej jo? Shipping

**[01:56:57] - [01:57:01]**

Lukáš Kellerstein: Jak. Se Řeší trouble shooting ňákej prostě nějakýho toho jejich produktu.

**[01:57:02] - [01:57:16]**

Lukáš Kellerstein: Pak záruka. Jak jak se řeší takže. Máte to tady vlastně v nějakým jednoduchym mark Downfil U nebo abyste měli ňákej Knowledge Based. Ten by se samozřejmě lišil. Vod toho, co ta firma potřebuje Všechno by to bylo ale nalitý, Vlastně ve vektorový databázi

## Strana 51

**[01:57:17] - [01:57:25]**

Lukáš Kellerstein: a Teďkon. Ten agent by měl k dispozici tu vektorovou databázi. Jo, to znamená, že on by tady měl u sebe

**[01:57:27] - [01:57:33]**

Lukáš Kellerstein: a todle zmenším měl by Tady ňákej triáš kdyby, se teda rozhodnul vo. Čem to vlastně je

**[01:57:34] - [01:57:55]**

Lukáš Kellerstein: v? Případě že by to vyžadovalo nutně vlastně eskalování třeba. Na člověka, tak by tady byla eskalace rovnou a ukončilo by se to. A napsalo by se tomu uživateli. Váš případ se eskaloval na tady na na support jako na Hy člověka. Jinak v případě, že ne, že to nepotřebuje tu eskalaci, Tak je tady ten support agen, kterej Má

**[01:57:56] - [01:58:04]**

Lukáš Kellerstein: dispozici. Tu Knowledge Based má k dispozici tu, ve kterou databázi a je schopnej vyřešit ten problém Vlastně s tím uživatelem,

**[01:58:05] - [01:58:09]**

Lukáš Kellerstein: tak tadyhle, Pak máme to Ten triáš, ten note.

**[01:58:11] - [01:58:13]**

Lukáš Kellerstein: Tak tady je ten Note. Teda, takhle

**[01:58:14] - [01:58:21]**

Lukáš Kellerstein: to je. Teda, ehm. Kterej má rozhodnout Jes jak klasifikovat tu zprávu.

**[01:58:21] - [01:58:32]**

Lukáš Kellerstein: Potom je tady ta routa po tý triáži, A potom. Je tady ta eskalace. Kde to teda vodchází? Nějakým email Em někam Prostě na ty inženýry. Takže by se tomu měli hned věnovat

**[01:58:34] - [01:58:38]**

Lukáš Kellerstein: a. Jinak tadydle je ten support agent kterej, má takovejdle systém prompt

**[01:58:38] - [01:58:46]**

Lukáš Kellerstein: a Má tady vlastně řečený todle. Je. Tvůj model tady. Máš Middelwery kdyby Si. Potřeboval. Tak se na něco zeptej eh člověka

**[01:58:49] - [01:58:52]**

Lukáš Kellerstein: tak a je, To celý to je ten Build agent.

**[01:58:55] - [01:58:59]**

Lukáš Kellerstein: Tak tenhle je zase Rýdmí. K tomu, kdybyste Potřebovali

**[01:58:59] - [01:59:01]**

Lukáš Kellerstein: já. Sem se chtěl pojistit sou. Příklady

**[01:59:02] - [01:59:05]**

Lukáš Kellerstein: já. Jsem tady vždycky dával takový příklady.

**[01:59:30] - [01:59:35]**

Lukáš Kellerstein: Ne Nedal jsem tady příklad. Jo, jo, on by možná tady.

**[01:59:43] - [01:59:51]**

Lukáš Kellerstein: Pak tady jsou i popsaný ty eh, Ty du. Jakoby ty rozdíly mezi nima vono to bejt v tý prezentaci zmíněný. Já jenom tady sem hledám.

## Strana 52

**[01:59:54] - [02:00:05]**

Lukáš Kellerstein: To je fakt, Tady nejsou ty příklady, Tak já už jsem je dal. Já se ještě tady podívám, jestli to nemám v jinym souboru. A kdyžtak bych vám je sem přidal. Ale Většinou Sem tady viděl právě příklad kterej, šel, hned pustit

**[02:00:06] - [02:00:10]**

Lukáš Kellerstein: ono to. Demonstrovalo hezky ten customer. Support Agent

**[02:00:12] - [02:00:24]**

Lukáš Kellerstein: No nic. Každopádně Tajdlen. To není postavený na tom dokoru a na tom kubernetýsu. Stejně jako v tom případě vo Tom U. Takže tadydle by vám mělo Stačit jenom. Vlastně to pustit.

**[02:00:29] - [02:00:32]**

Lukáš Kellerstein: C, D, jedna. Ne, C, D, nula devět.

**[02:00:34] - [02:00:39]**

Lukáš Kellerstein: Já, Agent Practically, Agents

**[02:00:42] - [02:00:45]**

Lukáš Kellerstein: C, D, Jedna ajuví Run

**[02:00:49] - [02:00:50]**

Lukáš Kellerstein: jméno

**[02:00:52] - [02:00:58]**

Lukáš Kellerstein: a Teďkom v tom mejlu se chci podívat, jestli to má. Jo, Tadydle jsou scénáře. Dobrý. Tak vono. Tady Ty scénáře jsou tady

**[02:01:00] - [02:01:04]**

Lukáš Kellerstein: a pro Tydlety scénáře by se to mělo pustit.

**[02:01:06] - [02:01:09]**

Lukáš Kellerstein: Ran tren mejn.

**[02:01:12] - [02:01:15]**

Lukáš Kellerstein: Ano, enumerace scenario. Okej, interactive.

**[02:01:17] - [02:01:21]**

Lukáš Kellerstein: Jestli chcete interaktivní nebo ne, a jinak se pustěj ty scénáře.

**[02:01:23] - [02:01:26]**

Lukáš Kellerstein: Takže já tam nebudu nic dávat. A měly by se pustit jednotlivý scénáře.

**[02:01:29] - [02:01:31]**

Lukáš Kellerstein: To znamená věci jako, eh,

**[02:01:34] - [02:01:44]**

Lukáš Kellerstein: eh, asi, mi neběží Asi ten infra ale běží mi tady. Na tady mi běží.

**[02:01:46] - [02:01:53]**

Lukáš Kellerstein: Jsme možná schválně dával jinej, eh, jinej light, ale lam k tomu, aby

**[02:01:59] - [02:02:03]**

Lukáš Kellerstein: Takže jsem vám měl omniparser. Customer, support. Agent

**[02:02:07] - [02:02:11]**

Lukáš Kellerstein: Open Eye Connection. Takže tadydle. Ten by použil úplnej Eye.

**[02:02:13] - [02:02:19]**

Lukáš Kellerstein: Je to možný ons Laud Anslot,

## Strana 53

**[02:02:21] - [02:02:23]**

Lukáš Kellerstein: Možná, že to má jinej port.

**[02:02:24] - [02:02:27]**

Lukáš Kellerstein: Čtyřicet jedna. Jo, tak to bude asi ono.

**[02:02:29] - [02:02:33]**

Lukáš Kellerstein: Takže já bych šel z tohodle toho šel bych do Tohodle

**[02:02:37] - [02:02:52]**

Lukáš Kellerstein: verze. Ne versence Computer Use. Ne, já chci Agents Zero. Infra yes Bonman compose up.

**[02:03:08] - [02:03:13]**

Lukáš Kellerstein: Teď jsem zmatenej. Proč se mu vadí Horizont Three Customer Van of

**[02:03:16] - [02:03:18]**

Lukáš Kellerstein: eh, Custom agent.

**[02:03:26] - [02:03:30]**

Lukáš Kellerstein: Teď mi není jasný, co mu vadí. Von měl použít lokální model.

**[02:03:31] - [02:03:37]**

Lukáš Kellerstein: Jason Frontex Light Elan Gateway. To je čtyry. Čtyřicet jedna nula nula. To je stejný,

**[02:03:38] - [02:03:44]**

Lukáš Kellerstein: že by tendle Ten kód byl jinej. Jo, ale to tady. Environment.

**[02:03:48] - [02:03:54]**

Lukáš Kellerstein: Ty bys Neměl používat initiallminitiallangenglish studio. Protože bys měl používat.

**[02:03:56] - [02:03:58]**

Lukáš Kellerstein: Jo, ale von je tady embeding. To bude asi ono.

**[02:03:59] - [02:04:07]**

Lukáš Kellerstein: To je to, co na co mi to, na čem mi to padá. Ono používá Anslot. Ale používá. Jo, jo, rozumim,

**[02:04:08] - [02:04:13]**

Lukáš Kellerstein: Rozumím. A ještě teďkon tady není. Ten Open Router Langenglishinitialapipinitial

**[02:04:15] - [02:04:19]**

Lukáš Kellerstein: V některých případech je jako v tý pětce je Judge

**[02:04:21] - [02:04:30]**

Lukáš Kellerstein: Dobře, dobře, takže já to fixnu, takže pustím tohle studio, ale ještě vám to Pixnu u vás nebo pro vás,

**[02:04:31] - [02:04:35]**

Lukáš Kellerstein: aby to nepotřebovalo. To Initiallminitiallangenglish Studio. A stačilo mu ten Anslot

**[02:04:36] - [02:04:44]**

Lukáš Kellerstein: protože nemůžu chtít, abyste měli puštěnej studio a ještě k tomu asi by bylo logičtější, kdybyste potřebovali jenom jeden

## Strana 54

**[02:04:51] - [02:04:53]**

Lukáš Kellerstein: to. By dávalo větší smysl

**[02:04:53] - [02:05:08]**

Lukáš Kellerstein: no tak. Každopádně tady, to je Jo, háj. Tadydle se něco ptá. Uživatel Tadydle je ten triáš. Urge Urgence. Je teda normál. To znamená, že tadydle, eh, se vlastně zpracuje Ten Agent

**[02:05:09] - [02:05:10]**

Lukáš Kellerstein: zase kaštoma.

**[02:05:11] - [02:05:15]**

Lukáš Kellerstein: I have create. Je to support ticket for your request bla bla bla

**[02:05:15] - [02:05:20]**

Lukáš Kellerstein: Urgency high. Jo, Takže tadydle se to rozhodlo, že to teda pošle ten email.

**[02:05:21] - [02:05:26]**

Lukáš Kellerstein: Er, určenci Critical. A tady jsem to eskaloval na ty inženýry immediately,

**[02:05:30] - [02:05:33]**

Lukáš Kellerstein: Tak ještě se tady podívám, Proč tady nemůže Iconot proces

**[02:05:35] - [02:05:44]**

Lukáš Kellerstein: This refart? Jo, acord, Return Policy. Takže von si vyčetl z tý rak databáze. Vlastně ty return policy a Vodepsal Tady tý uživatelce

**[02:05:45] - [02:05:54]**

Lukáš Kellerstein: je třicet kalendářních dní. Tvoje objednávka. Sto šedesát, šest dní zpátky.

**[02:05:56] - [02:06:09]**

Lukáš Kellerstein: A Tak dále. Takže takovej klasickej Customer Support To znamená. Mluví s tím zákazníkem. Kouká se na ty, eh, na ty databá do tý databáze a vlastně reaguje na to ňákym způsobem

**[02:06:10] - [02:06:16]**

Lukáš Kellerstein: pak, Je tady datovej analytik, takže na něco se ho zeptáme. Ten model si napíše sequel, query

**[02:06:16] - [02:06:22]**

Lukáš Kellerstein: pustí, jí a vyprtí mi nějakej chart to, znamená, že zase. Když se podívám tadydle na ten

**[02:06:22] - [02:06:26]**

Lukáš Kellerstein: data analýzu, Bejval se tady na ten graf

**[02:06:29] - [02:06:43]**

Lukáš Kellerstein: Vzání si schéma z tý databáze napsání si sekvoo Dotazu Exekuce toho dotazu Když to spadne, tak se přepíše. Ten sekval, dotaz Takhle se to bude točit do tý doby než To prostě neprojde spát, správně?

**[02:06:43] - [02:06:52]**

Lukáš Kellerstein: Pokuď po ňáký době vlastně. On Není schopnej ten sekvon napsat eh, Správně, tak. Se z tý exekuce jde do Givap a vzdej to,

## Strana 55

**[02:06:52] - [02:07:06]**

Lukáš Kellerstein: Jo, ukončí se A tomu uživatel. Jestli napíše něco. Jako. Nemohl jsem to vyhledat, nebo prostě něco takovýdleho a Pokuď a léto dopadne dobře. Exeku se ten sekvalitotař. Tak se z toho vy vy vytvoří ňákej chart

**[02:07:06] - [02:07:07]**

Lukáš Kellerstein: ňákej graf

**[02:07:08] - [02:07:24]**

Lukáš Kellerstein: a eh tadydle se, Pak napíše ňáká sumarizace a vrátí se tomu tomu uživateli ty. Charty vlastně vidíte tady. Tady má jeden z toho předchozího kroku Takže tam, se mu pak píše. Tady by mělo bejt v tom mail u nějaký síť,

**[02:07:25] - [02:07:35]**

Lukáš Kellerstein: co jsou Top? Pět produktů kategorií, s který podle jako Máme za posledních šest měsíců Jo, on k tomu udělá takovejdle. Prostě graf

**[02:07:36] - [02:07:44]**

Lukáš Kellerstein: tadydle. Vidíte, prostě, eh, stany věci na spaní a tak dále, A tak dále. To jsou ty kategorie kategorie.

**[02:07:44] - [02:07:46]**

Lukáš Kellerstein: A ty se pak vrátěj.

**[02:07:47] - [02:08:04]**

Lukáš Kellerstein: Je tady databáze k tomu a ta databáze je Analytics initialdbinitial, Takže ta je tady K tomu by měla bejt přikomitnutá. A tam už jsou ty veškerý data? Vlastně v tý Sequel Light databázi k dispozici, Takže tam byste neměli mít. Neměli byste muset

**[02:08:05] - [02:08:13]**

Lukáš Kellerstein: něco vytvářet Tedle sít. Takže von tady k tomu tu databázi, když tak pro vás připraví s těma produktama do tý databáze.

**[02:08:14] - [02:08:34]**

Lukáš Kellerstein: Takže to je zase něco, Kde on je takovej? Ten byznys analytik, kde si umí psát ty dotazy a exekuovat je. Pak je tady invous. Invois, intake. To znamená, čte ty databa. Čte ty faktury, checkuje je a buď je platí, Nebo je zastavuje podle zase nějakýho pravidla

**[02:08:34] - [02:08:36]**

Lukáš Kellerstein: Takže nějaký zpracování faktur

**[02:08:37] - [02:08:48]**

Lukáš Kellerstein: pak Je tady Research tým, kterej tady má tři agenty paralelně, pak je ňákej ňákej kritik A potom je ňákej teda writer kterej. Sumarizuje to co ty tři agenti našli

**[02:08:49] - [02:08:57]**

Lukáš Kellerstein: a když to projde přes toho kritika Což je taková brána. Tak pak ten Writer vlastně sumarizuje nějakým způsobem ten výsledek.

**[02:09:00] - [02:09:06]**

Lukáš Kellerstein: Jo, a pak je tady produkční servis a to je Jenom příklad, kterej je, eh, jako, initialhttpinitial Langenglishinitialapiinitiallangenglish.

## Strana 56

**[02:09:07] - [02:09:13]**

Lukáš Kellerstein: Ehm, v Endpoint to, znamená že má to tady,

**[02:09:18] - [02:09:19]**

Lukáš Kellerstein: Ehm, up.

**[02:09:20] - [02:09:31]**

Lukáš Kellerstein: Má To tady vlastně fast Langenglishinitialapiinitiallangenglish, se kterým vy jste schopný se vlastně bavit? Jo, má to ňákej slash chat Slash Aprov a tak dále a tak dále takže, Už je. To.

**[02:09:32] - [02:09:43]**

Lukáš Kellerstein: Není to jenom skript kterej se pustí jako tadydle. Ty skripty. To by byly v tý naší analogii těch předchozích příkladů, To by byly ty kubernatý, který se prostě na nějakej event

**[02:09:44] - [02:09:58]**

Lukáš Kellerstein: jako vysp vy vodevřou. A Vlastně, až dokončej tu práci, tak umřou todle To je vlastně dlouho běžící initialapiinitial server, kterej si uvnitř sebe vytrigrovává. Vlastně, ty agenty

**[02:09:59] - [02:10:04]**

Lukáš Kellerstein: je tady ještě třetí typ a to je vlastně dlouho běžící agent,

**[02:10:05] - [02:10:07]**

Lukáš Kellerstein: Což ale vlastně není nic jinýho,

**[02:10:08] - [02:10:18]**

Lukáš Kellerstein: než podobný jako je tady ta Production Service. Jo, ty věci, jako je Open Clo Nebo teďkon ty open. A nebo ten grogbot.

**[02:10:18] - [02:10:28]**

Lukáš Kellerstein: To vlastně není nic jinýho, než že maj jsou agenti, který maj před sebou vlastně Gateway Nebo Ňákou ňákej proxy Server jo proxy.

**[02:10:29] - [02:10:35]**

Lukáš Kellerstein: Která, Vlastně, přijímá requesty ať už je to signál whatsapp nebo Jakýkoli, Jinej kanál nebo

**[02:10:36] - [02:10:52]**

Lukáš Kellerstein: email přijde A vytrigruje to vlastně toho agenta. Jo, takže má to vlastně nějakej mezi prvek dlouhoběžící proces, jako je právě třeba tajdle, ten end point Nebo Langenglishinitialapiinitiallangenglish. Eh server, kterej vlastně přijímá. A je Triggerovanej Tejdle těma událostma.

**[02:10:53] - [02:11:00]**

Lukáš Kellerstein: To znamená, buď má buď máte události vydrigovanýho agenta vy, sami, A umře potom, Což jsou I tydle ty agenti.

**[02:11:01] - [02:11:06]**

Lukáš Kellerstein: Ale co tydle? Ty agenti maj. Navíc je, že maj vlastně skežulery. To znamená maj

**[02:11:08] - [02:11:11]**

Lukáš Kellerstein: Kronžobi, který je pro bouzej takzvaně.

## Strana 57

**[02:11:12] - [02:11:28]**

Lukáš Kellerstein: Takže zase vytrigrovávaj. Vlastně tím vy jste schopný todle to udělat Samozřejmě úplně Stejně, Eh, přes tadydle Ten Langenglishinitialapiinitiallangenglish server. Pokuď byste tam nastavili nějaký, který ho vytrigrovávali. Vždycky mu dávali ňákej

**[02:11:29] - [02:11:32]**

Lukáš Kellerstein: předpřipravenej user Message

**[02:11:33] - [02:11:44]**

Lukáš Kellerstein: eh Ve Stylu Teď, jsi se probudil Prostě tadydle. To je tvůj email. Zkontroluj mi email Y a a pak zase vodpověz. Někam je. Pošli tu sumarizaci, nebo něco udělej a umři.

**[02:11:46] - [02:11:52]**

Lukáš Kellerstein: Já myslím, že my budeme mít eště jednu hodinu, ve kterym se budeme bavit. Vo tom open call o trošku víc

**[02:11:53] - [02:11:55]**

Lukáš Kellerstein: takže tam bysme si to řekli.

**[02:11:57] - [02:12:01]**

Lukáš Kellerstein: Tak dobře. Já myslím, že by to bylo všechno. Pojďme se podívat na otázky.

**[02:12:03] - [02:12:13]**

Lukáš Kellerstein: Tak, jak řešit riziko Že agent Minimalizuje okno virtuálního počítače, omezit mu klikání v této oblasti v rámci Initialmcpinitial serveru v rámci kódu. To je dobrá otázka,

**[02:12:13] - [02:12:26]**

Lukáš Kellerstein: Ten agent, eh, nebude nikdy minimalizovat to okno toho virtuálního počítače, Protože Von. Pracuje jenom v tom virtuálním počítači. To znamená, že my na to Sice koukáme Tím, že máme votevřený todle To vokno.

**[02:12:26] - [02:12:30]**

Lukáš Kellerstein: Ale to vokno. Já můžu minimalizovat a on tam stejně bude pracovat

**[02:12:31] - [02:12:35]**

Lukáš Kellerstein: a to je z toho důvodu, že von posílá všechny ty requesty

**[02:12:36] - [02:12:43]**

Lukáš Kellerstein: do toho do tý virtuální mašiny. A tam v tý virtuální mašině, se odehrává to klikání a

**[02:12:44] - [02:12:59]**

Lukáš Kellerstein: Eh, a tak dále. Jo, to znamená, že to, že já jsem minimalizoval to okno toho vlastně u sebe na počítači neznamená, že ta Virtuální mašina pořád vlastně neběží a má pořád to rozlišení, který tam je nastavený.

**[02:13:00] - [02:13:03]**

Lukáš Kellerstein: Jo, takže to je ten. To je ten rozdíl

**[02:13:04] - [02:13:10]**

Lukáš Kellerstein: těch, Eh, já jsem to pouštěl. Eh, v kubernetice, Eh, normálně

## Strana 58

**[02:13:11] - [02:13:18]**

Lukáš Kellerstein: na serverech. Jakoby v podech. Jo, to znamená. Existuje tady dokur, projekt

**[02:13:20] - [02:13:24]**

Lukáš Kellerstein: kterej je schopnej pustit. Windows Y Vlastně v dokru.

**[02:13:25] - [02:13:30]**

Lukáš Kellerstein: Dokrkontejneru. A ten dokrkontejner nemá votevřený žádný vokno.

**[02:13:30] - [02:13:39]**

Lukáš Kellerstein: Jo, kde by byl nějaký rozlišení? To znamená to Je vopravdu Takovej headless mod. Jako Když pouštíte. Máte play Ry. V Tom Headless Módu

**[02:13:40] - [02:13:51]**

Lukáš Kellerstein: obsluhujete webovej prohlížeč bez toho, aniž by někde byl Vodevřenej fyzicky tak todle. To je podobnej princip. Takže vy můžete ovládat ty Windows y

**[02:13:55] - [02:14:03]**

Lukáš Kellerstein: i když jsou takhle jenom v dokru, nebo i Když máte ten to vokno toho tý virtuální mašiny takhle minimalizovaný, tak

**[02:14:03] - [02:14:04]**

Lukáš Kellerstein: není s tím žádnej problém.

**[02:14:06] - [02:14:12]**

Lukáš Kellerstein: Tak on neovládá okno víjem, ale vnitro Děkuji, skryté na hostovi. Přesně tak,

**[02:14:15] - [02:14:23]**

Lukáš Kellerstein: tak dobře. Já nechám teďkom chvilku ještě pauzu. Jestli budete mít nějaký otázky, vám se jaký napadnou, pak bysme to uzavřeli.

**[02:14:29] - [02:14:31]**

Michal Mereš: Já bych somol by otázky počeme. Sa.

**[02:14:32] - [02:14:34]**

Lukáš Kellerstein: Eh, slyšíme se, Ano.

**[02:14:35] - [02:14:41]**

Michal Mereš: Já bysme se chcel, ehm, pítať že či existuje nějaký prehlad, že? Eh,

**[02:14:42] - [02:14:51]**

Michal Mereš: na čo sa dá použít Na to, Čo sme dneska viděli? Je to prikázy použité na počítači. Eh, s lokálními modelmy,

**[02:14:51] - [02:14:54]**

Michal Mereš: že Č do čeho? Všetko na čo všetko se to dá aplikovat.

**[02:14:55] - [02:14:57]**

Michal Mereš: A nebo teda

**[02:14:58] - [02:15:06]**

Michal Mereš: dá se to vždy aplikovat. Aj na lokálně jakože. Zvládne to Keď mám ňákou neomezenou protože, mám neomezenou nějakou výpočtovou sílu.

**[02:15:07] - [02:15:15]**

Lukáš Kellerstein: Eh, todle. To, co jste dneska viděl, běželo na lokálním modelu. To běželo na mym modelu, kterej já mám puštěnej tady. A to je Gema. Čtyři.

## Strana 59

**[02:15:16] - [02:15:19]**

Michal Mereš: Ale čiže. Aj to Ovládanie obrazovky. Úplně v pohodě na lokálnom. Hej.

**[02:15:20] - [02:15:24]**

Lukáš Kellerstein: Er, jo, teď já ne úplně. Nejsem si jistej, jestli.

**[02:15:25] - [02:15:31]**

Lukáš Kellerstein: Jestli správně odpovídám na tu vaši otázku. Ten agent běžel U mě na na tom normálnim lokálním počítači

**[02:15:32] - [02:15:36]**

Lukáš Kellerstein: a používal lokální model, kterej je taky na tom mým počítači.

**[02:15:37] - [02:15:39]**

Michal Mereš: Aha, dobrý. Tos mě postral. To, to, co jsem chtěl, věděl. Ano.

**[02:15:39] - [02:15:43]**

Lukáš Kellerstein: Jo, jo, jo, tak to sem ne. Nezdůraznil. Dostatečně do dost

**[02:15:44] - [02:15:53]**

Lukáš Kellerstein: Jedinej rozdíl, co běželo v tý virtuální mašině byl Ten operační systém, kterej byl ovládanej a tam běžel ten initialmcpinitial server.

**[02:15:53] - [02:16:06]**

Lukáš Kellerstein: Jo, ale to vlastně vy nemusíte mít ani na tý loka na tý mašině v tom virtuálním počítači, Když pustíte i ten initialmcpinitial server lokálně, tak vůbec nepotřebujete žádnou virtuální mašinu

**[02:16:06] - [02:16:09]**

Lukáš Kellerstein: a najednou ten agent, kterej Běží lokálně

**[02:16:10] - [02:16:23]**

Lukáš Kellerstein: používá model, kterej běží taky lokálně a obsluhuje počítač s kresleném initialcpinitial. Server kterej v tomdle tom případě by byl váš normálně jako normální počítač.

**[02:16:25] - [02:16:25]**

Michal Mereš: Ehm.

**[02:16:26] - [02:16:36]**

Lukáš Kellerstein: Jedinej rozdíl, co já jsem nechtěl, aby obsluhoval ten můj počítač. Protože jednak je problém s tím, že když to pustíte, Tak vlastně musíte dát ruce pryč z toho počítače.

**[02:16:36] - [02:16:39]**

Lukáš Kellerstein: Musíte ho nechat ovládat ten počítač

**[02:16:39] - [02:16:42]**

Lukáš Kellerstein: a to třeba na testování, jako když se na to chcete koukat,

**[02:16:43] - [02:16:50]**

Lukáš Kellerstein: Tak ze začátku je to možná dobrý. Je tam ta ten otázka tý bezpečnosti samozřejmě? Protože, pokud se rozhodne že vám smaže disk,

**[02:16:50] - [02:16:55]**

Lukáš Kellerstein: tak prostě smaže disk. Začne mazat disk, Což asi není úplně to, co byste chtěli riskovat.

## Strana 60

**[02:16:56] - [02:17:01]**

Lukáš Kellerstein: A druhá věc, je, že Od toho musíte dát ruce pryč. A musíte ho nechat pracovat. Vlastně v tom počítači.

**[02:17:01] - [02:17:10]**

Lukáš Kellerstein: A to je když to vyvíjíte třeba, nebo jestli s tím hrajete, Tak je to celkem jako takovej vopruz. Protože vy něco napíšete.

**[02:17:10] - [02:17:25]**

Lukáš Kellerstein: Teď to chcete otestovat, tak to pustíte a koukáte zase, Jak on tam prostě třeba pět minut. Deset minut s něčem kliká v tom vašem počítači. Takže to je zase výhoda to mít v tom virtuální mašině. Protože vy něco napíšete, řeknete, Tak Teď to chci otestovat

**[02:17:26] - [02:17:33]**

Lukáš Kellerstein: pustíte. To a. Von, To vlastně jakoby testuje v tý virtuální mašině. Ale vy můžete mezitím dělat na tom vašem normálním počítači něco jinýho.

**[02:17:33] - [02:17:38]**

Lukáš Kellerstein: Takže to je jenom jeden Z dalších důvodů, proč je to dobrý mít v tý virtuální mašině.

**[02:17:40] - [02:17:49]**

Michal Mereš: Ehm, dobrý. Děkujem. A druhá otázka, že já som tam postrhal, že Su akože niektorej agenti, ktorý by vedeli bežiať ňákom. Kubernetis V rámci nějakého jobu.

**[02:17:49] - [02:17:50]**

Lukáš Kellerstein: Mhm.

**[02:17:50] - [02:17:52]**

Michal Mereš: To se, to jsem pochopil správně.

**[02:17:53] - [02:17:53]**

Lukáš Kellerstein: Ano, ano.

**[02:17:54] - [02:17:57]**

Michal Mereš: Ano, a hovorí vám niečo. Initialsleurm, Slurm.

**[02:17:59] - [02:18:01]**

Lukáš Kellerstein: Slun Ne, ale podívám se na to.

**[02:18:02] - [02:18:02]**

Michal Mereš: Aha.

**[02:18:03] - [02:18:04]**

Lukáš Kellerstein: Slurm. Takhle.

**[02:18:05] - [02:18:07]**

Michal Mereš: Seleureme, Hej.

**[02:18:10] - [02:18:11]**

Lukáš Kellerstein: Todle to myslíte?

**[02:18:12] - [02:18:30]**

Michal Mereš: Ano, ano, toto přesně. Toto je vlastně prostredie, ktoré napríklad nám běží na super počítačoch slovenských na Peruně. Kde máme Teda možnost posílat Džobi do fronty na Initialcpuinitial. Ale do fronty Na Initialgpúinitial či já tam. Já tam vem, že cesta v to napíšem Job,

## Strana 61

**[02:18:30] - [02:18:42]**

Michal Mereš: že by tam věděl ňáký agent zbehnuť. Něčo mi spraviť zrovna Akože to že, by mi pohyboval myškou někde, Si to neumím představit Jakože, eh, v rámci jobu, že? Ako by to veděl

**[02:18:43] - [02:18:48]**

Michal Mereš: možné, ale možno niečo Iné by veděl spravit

**[02:18:49] - [02:18:56]**

Michal Mereš: a v rámci tochto by to malo fungovat. Akože mohlo. Teoreticky by to málo fungovat tak jako v tom kubernetisně.

**[02:18:56] - [02:19:03]**

Lukáš Kellerstein: Ano, Ano, to bude. To bude fungovat úplně stejně. A já bych si dokonce dovolil tvrdit, že vy, byste. Jako,

**[02:19:04] - [02:19:19]**

Lukáš Kellerstein: Jak se to, eh. A teď chci vysvětlit jednu věc většinou. Se Dělá to že, ten agent jako takovej je vlastně potřebuje jenom vlastně Cpu. Defakto potřebuje model, aby běžel někde.

**[02:19:20] - [02:19:25]**

Lukáš Kellerstein: Takže buď máte dvě možnosti. A ta ta, která se dělala spíš byla,

**[02:19:25] - [02:19:34]**

Lukáš Kellerstein: že já jsem měl server, kde běželo ňáký a to využívalo langenglishinitialgpju Jo. Ale, jednu vlastně

**[02:19:34] - [02:19:40]**

Lukáš Kellerstein: a. Pak všechny ty čoby s těma agentama byly jako běžily na C. P. U serverech.

**[02:19:40] - [02:19:48]**

Lukáš Kellerstein: Akorát byli nasměrovaný, že? Hele, když budeš potřebovat initialllem ko tak, komunikuj s tímhle tím light. Ll Em Který, běží na tom Langenglishinitialgp U.

**[02:19:49] - [02:19:51]**

Lukáš Kellerstein: Takže jsem měl jednu pronajatou jednu Initialgpjuinitial,

**[02:19:53] - [02:20:11]**

Lukáš Kellerstein: kde běžel třeba tři hodiny a k tomu jsem měl třeba čtyřicet agentů Padesát agentů, který běžely na těch levnejch serverech, jako by ty levný. A ty byly nasměrovaný na tudle, tu jednu, kterou jsem měl pronajatou

**[02:20:12] - [02:20:13]**

Lukáš Kellerstein: na ty tři hodiny,

**[02:20:13] - [02:20:31]**

Lukáš Kellerstein: Jo, Protože ta langenglishinitialgpinitiallangenglish. Pak, Eh, jako ten workloud, kterej dělá, tak pak to dává smysl, protože pokud jí používá Jeden agent tak pravděpodobně nevytíží tu langenglishinitialgpí Úplně Takže. Zbytečně byste platil takže. Ten Druhej přístup kterej, teda můžete udělat ale nedoporučuju. Ho je

**[02:20:32] - [02:20:36]**

Lukáš Kellerstein: že byste pustil těch padesát agentů a byly by to jako padesát jobů

## Strana 62

**[02:20:37] - [02:20:52]**

Lukáš Kellerstein: na tom langenglishinitialgpinitiallangenglish. A teď Je otázka jenom jako jak, je to zprocesovaný. Jestli je to distribuovaná jako ten super počítač ňákej kde, vy jenom jakoby dostáváte přidělenou část toho Langenglishinitialgpinitiallangenglish

**[02:20:52] - [02:20:57]**

Lukáš Kellerstein: Ale, Pak, zase vy byste musel pro každýho agenta tam pustit ten model, vlastně

**[02:20:57] - [02:21:00]**

Lukáš Kellerstein: dát mu tu práci, kterou má udělat

**[02:21:00] - [02:21:12]**

Lukáš Kellerstein: a pak zase ho nechat umřít a zahodit ten model, kterej běží na tom Langenglishinitialgpinitiallangenglish. Takže bych si dovolil zase říct, že i v tomhle tom případě je pro vás mnohem Efektivnější si pronajmout jakoby

**[02:21:13] - [02:21:25]**

Lukáš Kellerstein: tříhodinovej job nebo proces, kterej běží na tý Langenglishinitialgp, u Tam pustíte tu Lightinitial a těch padesát jobů na Langenglishinitialcpuinitial Prostě pro vás budou ty agenti.

**[02:21:27] - [02:21:32]**

Michal Mereš: Hm, a ta. Ta prené. Ta laidala ve mě může být nějaká fyzická mašina.

**[02:21:33] - [02:21:33]**

Michal Mereš: Kupné.

**[02:21:33] - [02:21:49]**

Lukáš Kellerstein: Jasně, výjimko. Normálně to může bejt virtuální mašina, kde nainstalujete, nebo pustíte tu Light a lelem. Dostanete k ní Ip adresu k tý virtuální mašině a na tom portu, kde běží to Light Ll Em. Tak tam necháte ty vyspinovaný džobě ty agenty vlastně komunikovat?

**[02:21:50] - [02:21:56]**

Michal Mereš: Mhm, ale Mo může být problém, že tam je nějaká q Na. Tom super počítači která,

**[02:21:56] - [02:22:02]**

Michal Mereš: jaké? To je obsadené Tak má tak má zařadit někde a oni tam potom musí počkat na na prostědky.

**[02:22:04] - [02:22:17]**

Lukáš Kellerstein: A vy máte možnost si tam alokovat? Eh, tu langenglishinitialgpuinitial. Třeba v nějaký kapacitě na tři hodiny. Sice to ten Request pude jakoby ve frontě. Ale jakmile na vás přijde řada tak, voni už. Vám tu langenglishinitialgpuinitial Nechaj na ty tři hodiny.

**[02:22:18] - [02:22:19]**

Michal Mereš: Aj. Čtyři dny.

**[02:22:20] - [02:22:22]**

Lukáš Kellerstein: No, tak to už pak je pro vás dobrý.

**[02:22:22] - [02:22:25]**

Lukáš Kellerstein: Takže vy, jestli dáte ten request na tu langenglishinitialgpuinitial,

## Strana 63

**[02:22:26] - [02:22:49]**

Lukáš Kellerstein: počkáte si tu frontu. Teda, ale jakmile dostanete bu, přijde na vás řada v tý frontě tak na ty tři hodiny čtyři, dny na, kolik budete potřebovat jí máte. Dedikovanou tam. Máte puštěnej ten. Light Lem Server máte. Tam staženej vlastně, a nahranej ten. Model to uděláte ale, jenom jednou Což je ideální, protože zase ten model má nějakou kapacitu. Trvá to, než se to nalouduje a tak dále.

**[02:22:49] - [02:22:57]**

Lukáš Kellerstein: To se naloduje do tý Langenglishinitialgpinitiallangenglish a tydle po tydle. Ty čtyři dny na týdle tý initialipinitial adrese. A v tomhle tom por portu máte ten model k dispozici

**[02:22:57] - [02:23:10]**

Lukáš Kellerstein: A pak už ty čtyři dny pouštíte. Libovolnej počet. Prostě těch agentů a ty jejich tářky. Ty dycky provedou ňákej úkon používaj teda tu komunikaci s tím, který vám běží na tý

**[02:23:10] - [02:23:17]**

Lukáš Kellerstein: tadydle na tý dedikovaný G. P, U A umírá je. A ukládaj vám někam ty výsledky, Takže to je. To je ideální se tam.

**[02:23:19] - [02:23:20]**

Michal Mereš: Výborně, dobré, děkujem. Pěkně.

**[02:23:21] - [02:23:37]**

Lukáš Kellerstein: Ten omnipar se a tydle ty věci můžou běžet na tý Langenglishinitialgpoinitial taky. Jo, takže zase můžete mít jeden server A Na tom jednom serveru běží jak Light Ll Em. Tak se tam dělá i ten výpočet. Třeba přes tu, přes ten omnipar, se, To už je zase na tom vašem Setup u. Jak to budete chtít dělat?

**[02:23:42] - [02:23:45]**

Jan Duplak Tab: Lukáši, abysem se chtěl spit. Takže jako Gemo tam máš.

**[02:23:47] - [02:23:50]**

Lukáš Kellerstein: Hned vám to ukážu. Hned vám to ukážu.

**[02:23:53] - [02:23:54]**

Jan Duplak Tab: My jsme si potékali. Už ne, takže.

**[02:23:56] - [02:23:59]**

Lukáš Kellerstein: Jo, asi jo. Já jo.

**[02:24:00] - [02:24:01]**

Jan Duplak Tab: Já som zvedlal Luděk.

**[02:24:02] - [02:24:04]**

Lukáš Kellerstein: Tak hned ti to ukážu. Teda.

**[02:24:06] - [02:24:16]**

Jan Duplak Tab: Eh, že já bysem to chtěl povídat? Ještě nebo se spíte? Teda, že samozrejme, že? Možno, že ten model ňáký Lokální akože funguje na nějaké klikání, ale

**[02:24:17] - [02:24:23]**

Jan Duplak Tab: závisí, že Jakou náročnou činnost tam chceš robit? Ne, hlavu. Prostě keď chceš, eh,

## Strana 64

**[02:24:24] - [02:24:30]**

Jan Duplak Tab: aby ten model Vykonával něco sofistikované Na tom počítači tak potřebuje až fakt dobrý model. Na to ne.

**[02:24:32] - [02:24:37]**

Lukáš Kellerstein: Hele, vždycky ty State of the Art modely budou vo nějakej

**[02:24:37] - [02:24:52]**

Lukáš Kellerstein: parník jako vepředu. Jo, rozhodně to si myslím, že Je takovej záměr. Proto ty State of the Art. Modely existujou. Proto běžej v těch cloude. Ech, proto dostáváte ty odpovědi tak rychle, a Tak dále,

**[02:24:52] - [02:24:59]**

Lukáš Kellerstein: ale je překvapivej počet. Úloh, který firmy dneska jako

**[02:24:59] - [02:25:17]**

Lukáš Kellerstein: aplikujou automatizujou takzvaně. Kde takovejdle State of the Art Model vlastně jako není potřeba jo. Nějaký, Sumarizace email u tadyhle ten customer Support a a. To sou věci který, už dneska tydle ty lokální nebo open source Modely zvládaj taky.

**[02:25:17] - [02:25:21]**

Lukáš Kellerstein: A teď já třeba používám tadydle ten dvacet šest bilionů parametrů.

**[02:25:23] - [02:25:24]**

Jan Duplak Tab: Možná v jaké kartě?

**[02:25:25] - [02:25:32]**

Lukáš Kellerstein: Mám tady na tom meku. A ten Mek má sto dvacet osm giga ram. A ta initialraminitial je sdílená mezi initialcpuinitial a Gp. Initial.

**[02:25:33] - [02:25:33]**

Jan Duplak Tab: Aho.

**[02:25:33] - [02:25:40]**

Lukáš Kellerstein: Takže, eh, ideálně bych, kdybych chtěl vlastně dost podobnej výkon, ale.

**[02:25:41] - [02:25:42]**

Jan Duplak Tab: Pač tam. Bola Kvantizacia či ne.

**[02:25:43] - [02:25:46]**

Robin Rubeš: To jsem se chtěl taky zeptat na kvantizaci. No.

**[02:25:46] - [02:25:46]**

Lukáš Kellerstein: To je dobrá.

**[02:25:46] - [02:25:48]**

Jan Duplak Tab: Má, jsi tam? Kvantizaci.

**[02:25:48] - [02:26:02]**

Lukáš Kellerstein: To je dobrá otázka. Já vám ukážu ten unclod a podíváme se tam spolu na to, protože tam já můžu běžet. Nekvantizovaný i kvantizovaný verze tohodle toho modelu. Myslím si, že tady běžin kvantizovanej model na osm bytů.

**[02:26:03] - [02:26:08]**

Lukáš Kellerstein: Tak, podíváme se tady, Já to Přehodím tady na tu ňákou třináctku nebo, co to? Bylo

## Strana 65

**[02:26:13] - [02:26:24]**

Lukáš Kellerstein: tak model h nová. Verze tak. Tadydle. Ten nalodovanej model kde, to tady vidím Tady on, Device.

**[02:26:26] - [02:26:32]**

Lukáš Kellerstein: Teď já tady mám Gema čtyři. Já tady mám těch dvacet šest. Byl jenom parametrů. Víc verzí.

**[02:26:34] - [02:26:37]**

Lukáš Kellerstein: Já musím zjistit, kterej Tady je,

**[02:26:41] - [02:26:43]**

Lukáš Kellerstein: ne Open chat. Ukaž mi ten model.

**[02:26:46] - [02:26:50]**

Lukáš Kellerstein: Q. Čtyřbyt. Čtyřbit tady. Vidím. Q. Vé. Čtyři k xl

**[02:26:56] - [02:27:02]**

Lukáš Kellerstein: tak jo q. Čtyři Kvantizace Čtyřbitová Takže čtyřbitovou kvantizaci tady vidím a.

**[02:27:04] - [02:27:07]**

Lukáš Kellerstein: Ale moh bych to tady změnit.

**[02:27:10] - [02:27:13]**

Lukáš Kellerstein: Tak já se tady můžu dycky ten model vybrat,

**[02:27:16] - [02:27:20]**

Lukáš Kellerstein: Tak já Tady mám. Jo, Mlx. Čtyři byt, Mlx. Čtyři byt.

**[02:27:22] - [02:27:30]**

Lukáš Kellerstein: Tadydle jsou ty originální. To znamená tadydle. To je ten a čtyři tadydle to je q. A To je ten kvantizovanej

**[02:27:30] - [02:27:33]**

Lukáš Kellerstein: a. Tady si můžu vybrat kterou, tu verzi chci

**[02:27:34] - [02:27:37]**

Lukáš Kellerstein: takže. Pare jo. Šestnáctibitová? Má padesát dva, giga

**[02:27:38] - [02:27:41]**

Lukáš Kellerstein: a Tak čtyřbitová kvantizace má devatenáct giga.

**[02:27:42] - [02:27:46]**

Lukáš Kellerstein: Takže to byl. To jsou ty důvody, proč já tam vždycky mám tu malou, Ale.

**[02:27:47] - [02:27:48]**

Jan Duplak Tab: Já ti pošlu, ale to tady.

**[02:27:48] - [02:27:56]**

Lukáš Kellerstein: To by se mi teoreticky vešlo tady. Když mám tu ranku třicet čtyři procent, tak by se mi to vešlo. Tak to můžem zkusit. Jo? Tak já tady to vy. Vyhodím z toho

**[02:27:57] - [02:28:00]**

Lukáš Kellerstein: a načtu si tady tu šestnácti bytovou.

**[02:28:00] - [02:28:02]**

Jan Duplak Tab: No a ta teda ta géma, že?

## Strana 66

**[02:28:03] - [02:28:08]**

Jan Duplak Tab: Na jaké? Tak Jaké by si nemohl povídat, že? Na jaké úlohy si Ju položil, že Čo zvládne.

**[02:28:09] - [02:28:10]**

Lukáš Kellerstein: Roadmodel.

**[02:28:11] - [02:28:15]**

Lukáš Kellerstein: Eh, takhle, eh, na

**[02:28:16] - [02:28:30]**

Lukáš Kellerstein: jako Event Based agenty, který si maj šáhnout do ňáký databáze něco, z ní vytáhnout Napsat si síkvlinitial a takovýdle. Ty a agenty, který my si ukazujeme, Tak bych řek že, jako na skoro všechny ústy ta, gema By měla bejt v pohodě.

**[02:28:31] - [02:28:41]**

Lukáš Kellerstein: Eh, co je problém? Tak je kódovací agent. Tak má kódovacího agenta a najednou má analyzovat mnohem víc souborů a Má to bejt takovej. Ten hodně

**[02:28:42] - [02:28:54]**

Lukáš Kellerstein: jako Musí zkonzumovat hodně dat. Tak pak už to začne bejt problém. Jednak to začne bejt problém z hlediska. Kontextu protože. Tenhle ten má kontext

**[02:28:56] - [02:29:00]**

Lukáš Kellerstein: teď. Jsem to tady měl. V. Tom model hubu myslím. Si že, to je půl milionu

**[02:29:03] - [02:29:04]**

Lukáš Kellerstein: to, Je zase ten on. Device

**[02:29:09] - [02:29:11]**

Lukáš Kellerstein: těma čtyři. Tady

**[02:29:13] - [02:29:19]**

Lukáš Kellerstein: B, F, šestnáct Mail Load with shorter context and slower. To je mi jedno, já jsem chtěl, ale.

**[02:29:19] - [02:29:23]**

Robin Rubeš: Mám pocit, že to bylo sto tisíc. Sto, dvacet, osm. Ne.

**[02:29:24] - [02:29:28]**

Lukáš Kellerstein: Přijde málo. Právě Jo, sto dvacet osm tisíc. Dvě stě padesát. Jo, jo, jo.

**[02:29:28] - [02:29:35]**

Robin Rubeš: No, podle to není tak málo. No, Von, Ten dance je trošku větší ne. To, je ta den to. Je na dance modelu ne.

**[02:29:36] - [02:29:38]**

Lukáš Kellerstein: Tohle. To je tři. Já tedy nevidim.

**[02:29:39] - [02:29:39]**

Robin Rubeš: Dance, no.

**[02:29:41] - [02:29:41]**

Lukáš Kellerstein: Dance.

**[02:29:43] - [02:29:56]**

Lukáš Kellerstein: Tenhle má ale taky dvě. Stě padesát, šest tisíc. Tak já nevim, co ten Dance teda teďkon upřímně znamená. Ale bral jsem to tak, že tydle ty menší Gam Y Ty mobilní verze. Tady ty, E, dva, B, E, čtyři. B. Ty maj malej kontext. Pardon.

## Strana 67

**[02:29:57] - [02:29:59]**

Robin Rubeš: Tencie bez mixure of experts.

**[02:29:59] - [02:30:00]**

Lukáš Kellerstein: Zároveň, trošku.

**[02:30:00] - [02:30:05]**

Robin Rubeš: Trošku kvalitnější, ale že jo, Je to takový. Zase. Má to jiný mouchy. No, je to pomalejší a tak. No.

**[02:30:05] - [02:30:22]**

Lukáš Kellerstein: Jasně, jo, jo, máte pravdu. Teď mi došlo, že to den znamená jako plnej plnej model bez těch experts. Takže To je vlastně podobnej model, jako je tadyhleten. Dvacet šest bilionů parametrů. Protože tenhle má třicet jedna, Akorát je tam načtených Těch třicet, Jedna bilionů parametrů. Neustále je to jedna velká neuronová síť.

**[02:30:23] - [02:30:30]**

Lukáš Kellerstein: Ale todle to, je jakoby spoustu malejch neuronovejch sítí a von si je vybírá, takže Todle To je efektivnější na zdroje

**[02:30:31] - [02:30:37]**

Lukáš Kellerstein: a zároveň to má jakoby. Dalo by se říct tu sílu toho třicet. Jedna bilionů parametrů. Nicméně, pokuď by mi

**[02:30:38] - [02:30:54]**

Lukáš Kellerstein: todle nestačilo, tak bych přešel na tenhle ten dance a ten by tam měl bejt jako větší počet neuronů samozřejmě. By měl bejt schopnej řešit větší úlohy to kontext. Window dvě Stě. Padesát šest tisíc začíná bejt problém u těch kódovacích agentur když je. Tam těch dat. Hodně

**[02:30:54] - [02:31:01]**

Lukáš Kellerstein: Proto pak potřebujete ty modely, který maj třeba ten milion kontext Lang nebo půl milionu

**[02:31:01] - [02:31:06]**

Lukáš Kellerstein: todle. To stačí na ty úkoly, který sem tady ukazoval na ty testovací support.

**[02:31:06] - [02:31:18]**

Lukáš Kellerstein: Vyřešení Ňáký Request u vod klienta nebo, jo Takovýdle, ty klasický chatboti to. Tomu bude určitě stačit Ale jakmile začnete s ním dělat ty kódovací věci, tak to už nestačí.

**[02:31:20] - [02:31:20]**

Lukáš Kellerstein: Nicméně

**[02:31:21] - [02:31:31]**

Lukáš Kellerstein: to neznamená, že todle je konečná, vlastně jakoby pro ty Modely open, source ový. Jo, my víme, že jsou tady ty čínský modely eh.

**[02:31:32] - [02:31:39]**

Lukáš Kellerstein: A, ty maj prostě ohromný kontext window. Už.

**[02:31:42] - [02:31:49]**

Lukáš Kellerstein: Tak tenhle je ten quen Tři Osum ten. Má kolik

## Strana 68

**[02:31:50] - [02:31:58]**

Lukáš Kellerstein: dvě? Stě padesát taky. Tisíc dvě. Stě šedesát. Tisíc extendi extendible. Up to. Milion Token takže. Zase kdyby ten

**[02:31:59] - [02:32:07]**

Lukáš Kellerstein: Token byl problém, tak zase se dá najít model, kterej můžete Upscale ovat až na ten milion tokenů,

**[02:32:07] - [02:32:21]**

Lukáš Kellerstein: Pak teda už je problém Jenom ta velikost toho modelu. Takže těch dvacet, sedm bilionů parametrů. Tydlety. Tydle. Ty jsem si všimnul tydle ty třicet bilionů. Parametrů, Dvacet sedm bilionů parametrů. Ty sou opravdu dělaný proto,

**[02:32:22] - [02:32:32]**

Lukáš Kellerstein: aby to ty normální lidi mohli na těch mekách a na těch mech studiích a Jakoby rozjet pohodlně. Jo, aby to, aby. Že tydle ty modely jsou pro ty masy lidí.

**[02:32:33] - [02:32:38]**

Lukáš Kellerstein: To jsou pro ty lidi, který chtěj používat, Nemaj ty ty

**[02:32:40] - [02:32:51]**

Lukáš Kellerstein: devadesát. Šest, šedesát, čtyři, sto dvacet osm. Tak ty tam rozjedete tyhle. Ty modely na tom

**[02:32:52] - [02:32:58]**

Lukáš Kellerstein: jakmile budete potřebovat větší tak Samozřejmě existujou ty větší ty. Já. Tady nemám ani stažený ale. To jsou ty

**[02:33:02] - [02:33:09]**

Lukáš Kellerstein: no. Nemám, ho tady to. Sou ty teď jak. Von se jmenuje Galama.

**[02:33:11] - [02:33:12]**

Lukáš Kellerstein: Jo, Galama.

**[02:33:16] - [02:33:18]**

Lukáš Kellerstein: Jestli někdo víte, tak mi do toho klidně vstupte.

**[02:33:20] - [02:33:27]**

Lukáš Kellerstein: Deepseek, Myslím, Gill M. Eště byl jeden takovej hodně známej čínskej Kterej, byl hodně velkej.

**[02:33:30] - [02:33:31]**

Robin Rubeš: No, Kim je velkej. Ten je úplně.

**[02:33:31] - [02:33:32]**

Lukáš Kellerstein: I my.

**[02:33:32] - [02:33:39]**

Robin Rubeš: Jo, ale ten má terabajty. Ten já nevím. Jeden a půl až dva a půl. Já nevím, bilion. Triliónu, Triliónu? Tak.

**[02:33:40] - [02:33:42]**

Lukáš Kellerstein: Ten je obrovskej. Ano, máte pravdu.

**[02:33:42] - [02:33:45]**

Robin Rubeš: A když se skvantizuje, tak se zcvrkne, že jo? Ale furt to není na spuštění.

**[02:33:46] - [02:33:57]**

Lukáš Kellerstein: Furt to není na spuštění. Přesně tak, ale je to. Je. To by jakoby Viděl bych to jako alternativu pro firmu, která potřebuje nějakej teda obrovskej model. A má na to ty výpočetní kapacity. Nevím, teďkon

## Strana 69

**[02:33:57] - [02:34:07]**

Lukáš Kellerstein: initialčnbinitial Plácnu Jo, četl jsem, že initialčnbinitial Michl, si tam instaluje prostě grafický karty. Vod langenglishinitialnvidie za X miliónů. Protože na to initialčnbinitial má prachy,

**[02:34:07] - [02:34:11]**

Lukáš Kellerstein: tak ty ty můžou uvažovat vo Tom že se tam pustěj jako tadydle ten kiwi. Model.

**[02:34:12] - [02:34:24]**

Lukáš Kellerstein: Jo, takže zase i ty. V tom Open sousedě existujou i tydle, ty ultra veliký Prostě modely, který to zvládnou zase. A teď já je nemám otestovaný, takže já nemůžu jako říct, ale tipoval bych, že

**[02:34:25] - [02:34:27]**

Lukáš Kellerstein: že zvládnou víc věcí.

**[02:34:28] - [02:34:36]**

Robin Rubeš: No, ale přece hlavní pointa je, že za prvé neplatím nikomu za tokeny. Za druhý bezpečnost že, to mám u sebe to znamená. Nemusím vůbec řešit jestli,

**[02:34:37] - [02:34:41]**

Robin Rubeš: jakože vod mě nemůže nikdo číst žádný data že jo, protože je? Tam neposílám jo

**[02:34:42] - [02:34:48]**

Robin Rubeš: a. V, Neposlední Řadě to. Mám pod kontrolou že, jo úplně? Jako kompletně jo. To, zase u těch

**[02:34:48] - [02:34:50]**

Robin Rubeš: no. Lokálních, modelů má výhodu.

**[02:34:51] - [02:35:03]**

Lukáš Kellerstein: Určitě má výhodu. A určitě je to směr, kterým to musí jít. Jo, já ty jako říkám. Ty State of The Art Modely jsou teďkon používaný, protože plněj ty naše největší

**[02:35:03] - [02:35:18]**

Lukáš Kellerstein: jako možnosti. Ale dostane se to do stavu saturace, kdy už vlastně i Ty opensource modely zvládnou devadesát pět procent toho, co my potřebujeme. Já už nebudeme mít potřebu jakoby, jít za těma state Of the Art modelama, který budou drahý.

**[02:35:18] - [02:35:22]**

Lukáš Kellerstein: Jo, pak si myslim že, tydle ty state Of dark Modely Budou dedikovaný

**[02:35:23] - [02:35:41]**

Lukáš Kellerstein: pro národní zájmy pro healthcare Zájmy. Pro Nějaký výzkumný, Prostě zájmy. A už ta saturace vlastně toho marketu nastane. A my budeme normální Lidi, Normální firmy pro normální věci budou potřebovat už normální jako Open source modely, který budou existovat,

**[02:35:42] - [02:35:55]**

Lukáš Kellerstein: protože i ty hardware Y budou dostupný, Ty to budou zvládat a tak dále a tak dále. Takže Vono se to potká ve ve výsledku. Jo, teď jenom Co mě. Z čeho mám strach Já osobně je to, že

## Strana 70

**[02:35:57] - [02:35:59]**

Lukáš Kellerstein: Vidím tam ty zájmy tý číny

**[02:35:59] - [02:36:16]**

Lukáš Kellerstein: V tom aby, ten svět teda po tý saturaci používal ty jejich modely jednak. Tim podkopávaj tak. Trochu ten byznyskej history tý Ameriky. Protože ta čeká na to, kdy nastane ten bod zlomu a voni na tom začnou roz vydělávat jako tak Netflix a

**[02:36:17] - [02:36:21]**

Lukáš Kellerstein: Disney Plus a tak dále. Prostě ta subskripce bude růst a růst a růst

**[02:36:22] - [02:36:38]**

Lukáš Kellerstein: a zároveň. Ale tam vidim i ten potenciál tý číny Že, když? Nám dají ty modely a ty ty naše firmy si zvyknou na ty na jejich initialaiinitial modely a my, si Zvykneme na ty Initialainitial modely, tak ani neříkám, že, teď tam v těch modelech je ňáká intention ňákej zájem. Nebo

**[02:36:39] - [02:36:43]**

Lukáš Kellerstein: něco takovýho ale jakmile My na tom postavíme ten náš byznys

**[02:36:43] - [02:36:57]**

Lukáš Kellerstein: na těch jejich modelech. Tak zase pro ně. Voni z toho nepotřebujou prachy. Oni Potřebujou ten influenc A ten influenc získaj tim, že my máme celý ten byznysy postavený na těma jejich modelama. Jo, a

**[02:36:58] - [02:37:01]**

Lukáš Kellerstein: vím moc dobře, že ty modely Vevnitř

**[02:37:02] - [02:37:09]**

Lukáš Kellerstein: můžou fungovat jako nějaký spící agenti. A pak tomu modelu podstrčíte ňákou sekvenci prostě, znaků

**[02:37:10] - [02:37:13]**

Lukáš Kellerstein: a a ten model se prostě přepne do nějakýho jinýho módu,

**[02:37:13] - [02:37:33]**

Lukáš Kellerstein: nebo začne sypat jiný odpovědi? Nebo tam může bejt takovej ten soft Power, že vám to začne. Vlastně pro ty vaše jí úsky vlastně podsypávat ňáký informace který, voni budou chtít aby, nám jako podstrkávali ať. Už to je politickýho charakteru anebo, to je produktovýho K jako charakteru.

**[02:37:33] - [02:37:45]**

Lukáš Kellerstein: Jo, takže. Jenom bych si dával pozor na to, že teď. Dobře, Open source modely Chápu, tak je používám, Jenom bych tam furt měl Takový to ale. A čekal bych na to, kdy se to začne projevovat? No.

**[02:37:46] - [02:37:48]**

Jan Duplak Tab: To je paralela. Jak s Luďmi.

**[02:37:50] - [02:37:53]**

Jan Duplak Tab: Prejdu tu Open source čína Nějak. Prostej já.

**[02:37:54] - [02:37:56]**

Lukáš Kellerstein: Začnou to válcovat. No, todle, to je.

**[02:37:56] - [02:37:56]**

Jan Duplak Tab: Ehm.

## Strana 71

**[02:37:57] - [02:37:59]**

Juraj Stefanicka: Ale Čínskou dumpingovou ekonomikou.

**[02:37:59] - [02:38:00]**

Lukáš Kellerstein: Ještě jednou, Pardon.

**[02:38:02] - [02:38:04]**

Juraj Stefanicka: Alebo s čínskou dumpingovou ekonomikou.

**[02:38:05] - [02:38:05]**

Lukáš Kellerstein: Ano,

**[02:38:06] - [02:38:19]**

Lukáš Kellerstein: no, todle. Ta dumpingová politika je vlastně teďkon aplikovaná pro tydle. Ty modely na Ameriku Voni jsou ochotný prostě Investovat vlastní zdroje, vlastní peníze. Vlastní tréninkový data vlastní energie

**[02:38:19] - [02:38:30]**

Lukáš Kellerstein: do toho, aby produkovali tydlety jako Skoro State of the Art modely, protože je To stojí miliony dolarů vykopnout takovej litimi. Jo, rozhodně to stojí miliony dolarů,

**[02:38:30] - [02:38:45]**

Lukáš Kellerstein: Ale sou ochotný to dát tomu světu zadarmo, aby jednak ten Svět je vnímal jako tak jako ty. Ty konkurenceschopný s tou Amerikou a zároveň voni měli. Navykli si ty lidi a firmy,

**[02:38:45] - [02:39:03]**

Lukáš Kellerstein: používali tydle ty modely? Jo, ale je to stejný jako s těma kamerama. Je to stejný jako s těma Switchema, který prostě Huawei prodává Jo, taky. To si ta ta politika Toho, že ty, kamery tady sou prostě levný. Tak si to všichni tady instalujou. Veselé, Jo a říkaj si jak ušetřili.

**[02:39:03] - [02:39:22]**

Lukáš Kellerstein: Ale to, že to má každá ta kamera, Ta má ňákej backdoor každá. Ta kamera je připojená k internetu a ve výsledku Když voni si řeknou tak, začnou napadat tady českou infrastrukturu a nemocnice a banky protože. Každá ta kamera má ňákou výpočetní kapacitu a má přístup k internetu a má tam ty backdoor Y.

**[02:39:23] - [02:39:34]**

Lukáš Kellerstein: Tak to už je vlastně každýmu jedno. A nakonec ta čína Tady má prostě jenom V Český Republice Miliony, prostě zařízení, který jsou na naší infrastruktuře. My platíme elektriku. Za ně. My jsme je připojili k internetu

**[02:39:35] - [02:39:49]**

Lukáš Kellerstein: A voni si tam takhle lustnou prstem a začne to posílat request Y na servery, a začne to zatěžovat ty servery, padat ty servery a tak Dále, tak todle, jako si umím představit, že stejný stejně jako to může bejt s těma čínskejma autama

**[02:39:49] - [02:39:59]**

Lukáš Kellerstein: jo. Jako, zase ta. Čína je tam nějakej. Ten intenční. Je tam nějakej ten záměr? Proč to dělaj? A nemyslim si, že to je prostě tak růžový, jako že jenom Voni chtěj mít levný ceny.

## Strana 72

**[02:40:02] - [02:40:02]**

Lukáš Kellerstein: A ještě.

**[02:40:02] - [02:40:04]**

Jan Duplak Tab: Som sa chtěl spítať, že

**[02:40:05] - [02:40:14]**

Jan Duplak Tab: premia je dost velká, pridaná hodnota, že? Som si zvykl. Teda na na klode kód. Hej, trošku i kodex. Aj Grock.

**[02:40:14] - [02:40:16]**

Jan Duplak Tab: Ale hlavně klotkot. A

**[02:40:16] - [02:40:34]**

Jan Duplak Tab: vlastně, že ty lokálné modely, však už jsme se o tom bavili a je minule. Ale já som sa chvíli tomu věnoval a prostě nepodalo. Se mi to porjať nerozběhat. S kódom s kod kódom že, sa chcem spítať, že ti si vyrobil niečo v posledné době, že? Napríklad klotkot s těmito modelmy.

**[02:40:36] - [02:40:46]**

Lukáš Kellerstein: Eh, dělal jsem to i to. Učím na tom kurzu. Voeding u. Já se zeptám. Když to připojoval, Taks to Připojoval na model lokální, kterej běžel, kde v Initialolaminitial.

**[02:40:47] - [02:40:57]**

Jan Duplak Tab: Eh, ještě, Zkoušeli jsme. To bylo před půl roku. Light Elalam, co to ještě?

**[02:40:58] - [02:40:59]**

Jan Duplak Tab: Už jsem se.

**[02:40:59] - [02:41:03]**

Lukáš Kellerstein: Jestli jste zkoušeli Light Ll Em, tak by se vám to mělo podařit.

**[02:41:03] - [02:41:05]**

Jan Duplak Tab: Já mám studio. Som jí odporučoval.

**[02:41:06] - [02:41:07]**

Lukáš Kellerstein: Ale u studia.

**[02:41:07] - [02:41:11]**

Jan Duplak Tab: To. To byl Vibe Coding. Hej, to bylo Před půl rokama si

**[02:41:11] - [02:41:18]**

Jan Duplak Tab: ale ani s Tim Som to nějak nerozběhal. Nemal som až tak vela času. On se chce spítať, že ti to fakt jako funguje. Dobré.

**[02:41:19] - [02:41:20]**

Lukáš Kellerstein: No, funguje mi to.

**[02:41:21] - [02:41:22]**

Jan Duplak Tab: Jsi to robil.

**[02:41:23] - [02:41:24]**

Lukáš Kellerstein: Občas padaj. Túlkóly, takže.

**[02:41:25] - [02:41:26]**

Jan Duplak Tab: No, veď to, to, No.

**[02:41:26] - [02:41:28]**

Lukáš Kellerstein: Nefunguje to stoprocentně.

## Strana 73

**[02:41:29] - [02:41:30]**

Jan Duplak Tab: Toho čalo. No.

**[02:41:30] - [02:41:39]**

Lukáš Kellerstein: Ale jako, dá se to rozběhat. Ale zase říkám, Jo, Ten Klaud. Kód je přizpůsobenej na ty antropic modely. Takže Nečekejte vod toho,

**[02:41:39] - [02:41:50]**

Lukáš Kellerstein: že to bude fungovat stoprocentně. Jsou tam takový eště hacky, který se musej udělat, jako že se tady vys vypnou experimentální Featury a vypne se jakoby posílání atributů v headrech.

**[02:41:51] - [02:42:04]**

Lukáš Kellerstein: Jo, a v tom případě jako von začne teda používat tu čtyřku a já jsem to hlavně testoval na Gema čtyřce A nebo na quenu Tak. Ty ten quen funguje Ještě o. Něco líp než ta gema protože Zase.

**[02:42:05] - [02:42:10]**

Lukáš Kellerstein: V Číně Jim zakázali a nedistribuují jim tam antropic modely,

**[02:42:10] - [02:42:22]**

Lukáš Kellerstein: a voni chtěli a chtěj a používaj klot kóda ale, Neměli ho teda v tu chvíli s čím používat kloot. Kód. Je zdarma ten. Si můžete nainstalovat to. Je v pohodě ale, jakmile vám nedaj ty antropic modely V Číně

**[02:42:23] - [02:42:43]**

Lukáš Kellerstein: Tak, ho nemáte jak používat takže. Co voni potřebovali potřebovali čínskej model. Kterej bude dobře fungovat s cloud kódem aby mohli cloudcode používat k tomu, aby napadali zase třeba americký zákazníky a tak dále. To se stalo v minulosti? Jo, to Antropic sám přiznal, že cloudkód číňani Používaj k tomu aby, hack ovali prostě americký systémy

**[02:42:43] - [02:42:50]**

Lukáš Kellerstein: takže. To co, ty číňani potřebovali Tak je mít Čínskej model kterej bude dobře fungovat s klódem.

**[02:42:50] - [02:42:57]**

Lukáš Kellerstein: A to je ten kmen. Quen. By měl bejt ten jejich model kterej, voni používaj nemyslím. Si To.

**[02:42:57] - [02:43:02]**

Jan Duplak Tab: Trio dačo, Kvantry Dačo. Ne, tedy šest.

**[02:43:02] - [02:43:04]**

Lukáš Kellerstein: Tři teč, tři tečka. Osm by to měl bejt.

**[02:43:04] - [02:43:05]**

Jan Duplak Tab: Osm, ehm.

**[02:43:05] - [02:43:20]**

Lukáš Kellerstein: Začalo to tři šestkou. Tam voni začali hackovat ty americký systémy. Teď je ten poslední tři osum. Nemyslim si, že To je ten, kterej používaj na to hekování. Protože tenhle ten kmen je má jakoby omezení.

**[02:43:20] - [02:43:28]**

Lukáš Kellerstein: Oni maj určitě ňákej svůj kterej, je kterej, Nemá ty omezení? Jo, a bude s Nima. Bude schopnej dělat, co budou oni chtít.

## Strana 74

**[02:43:29] - [02:43:40]**

Lukáš Kellerstein: Takže ten jejich model, který na todle to hackování používaj. Neni venku, ale jakoby ten, co typickej, klasickej, čínskej člověk používá tak, bude ten kmen.

**[02:43:42] - [02:43:46]**

Jan Duplak Tab: Že jo, Kotex? Asi je jednoduše rozbéhat jako klotko. No.

**[02:43:47] - [02:43:49]**

Lukáš Kellerstein: Kodex na vlastníma modelama.

**[02:43:50] - [02:43:50]**

Jan Duplak Tab: Hej.

**[02:43:51] - [02:43:56]**

Lukáš Kellerstein: No, nejlehčí je open kód. Jestli chcete používat open source modely, tak použijte Open kód.

**[02:43:58] - [02:43:58]**

Jan Duplak Tab: O.

**[02:43:59] - [02:44:00]**

Lukáš Kellerstein: Máte oponcode.

**[02:44:02] - [02:44:05]**

Ľuboš Biľ: Určitě já používám těž voláme. Dipsik

**[02:44:06] - [02:44:22]**

Ľuboš Biľ: Tam. Je to vlastně fakt s kódom a. Tam problém. Je že, ta olama Ona má standardně velmi malý počet Tokenů. Nějakých pět a dvacet pět tisíc Tokenov. A potom to potichu Očky orezává pretočně.

**[02:44:23] - [02:44:23]**

Lukáš Kellerstein: Ano.

**[02:44:24] - [02:44:28]**

Ľuboš Biľ: A některé nástroje nepodporuje. A tiežto vlastně nepojí. Ale to začne zrazu pedať. Ať.

**[02:44:30] - [02:44:39]**

Lukáš Kellerstein: To určitě, protože jenom ten klotkód. Jenom ten počáteční request má ňákejch pa u. Mě teda padesát tisíc tokenů takže. Tam, tam, jako tam to jde. Tam To jde hodně rychle.

**[02:44:39] - [02:44:47]**

Ľuboš Biľ: Ale Das nastavit. Já ho používám, Dipsi k agenta na audit kódou A já funguje to jako, že? Okej, Len. Chce to prostě trošku za s ním pohrať.

**[02:44:47] - [02:44:51]**

Lukáš Kellerstein: Chce To si s ním pohrát a je to takový. Není to tak jako

**[02:44:51] - [02:44:58]**

Lukáš Kellerstein: jednoduchý. Tak jako když si pustím toho klotkorea. Začnu s tim pracovat. No, je to, je to tak. Otázka je, jestli se vám to vyplatí,

**[02:44:58] - [02:45:14]**

Lukáš Kellerstein: Já jsem si voblíbil opravdu Teďkon ten Anclod. Eště Tim, že tam přidali možnost, že tam můžu mít naudovanej i víc modelů najednou, jako v tom elém studiu tehdy bylo, tak já už vlastně nepoužívám initialolaminitial vůbec. L. M. Studio už vlastně taky nepoužívám. A už používám jenom tadydle ten anclot

## Strana 75

**[02:45:14] - [02:45:23]**

Lukáš Kellerstein: a ten Je jako ten mi tady dovoluje nakonfigurovat vlastně i ten kontext size, což výrazně ovlivňuje i ten

**[02:45:25] - [02:45:30]**

Lukáš Kellerstein: i velikost spotřebovávaný jakoby z paměti na Tomym počítači. Takže

**[02:45:32] - [02:45:35]**

Lukáš Kellerstein: jo, já tady mám. Kim je napsáno. Proto to je zašidlý.

**[02:45:35] - [02:45:42]**

Lukáš Kellerstein: Ale já když to tady pustím, tak vlastně, na tom Device U, Ehm.

**[02:45:45] - [02:45:48]**

Lukáš Kellerstein: Kde jsem to tady. Kde to, tady bylo nastavený?

**[02:45:51] - [02:45:54]**

Lukáš Kellerstein: Já teď přemejšlím. Kde jsem to nastavoval?

**[02:45:55] - [02:45:57]**

Lukáš Kellerstein: Ran, Jo, tady

**[02:45:57] - [02:46:14]**

Lukáš Kellerstein: kontext, Jo, Tak já mám možnost si tady definovat. Prostě jak velkej ten kontext teda bude auto, ale můžu tady dát ten maximální a tím zase Ovlivňuju to. Kolik paměti von si vlastně veme? Když tam dám malej kontext, tak bude brát málo paměti. Velkej kontext. Zase víc paměti. No.

**[02:46:14] - [02:46:28]**

Robin Rubeš: No, ale vona na to je někde kalkulačka. Kolik to pak chce? Jako paměti? Protože já vím, že ty velký Kontexty, vopravdu žerou. Třeba deset gigabajtů bez problémů. Takže když to jede na grafickejch kartách, tak samozřejmě tím člověk vystřelí strašně rychle ven.

**[02:46:29] - [02:46:29]**

Lukáš Kellerstein: Zejména.

**[02:46:29] - [02:46:30]**

Robin Rubeš: Nejsem squenem. Jo,

**[02:46:31] - [02:46:36]**

Robin Rubeš: tam tam jsem musel mít deset giga rezervu minimálně. A myslím, že na sotva stotisícovej kontext. Jo.

**[02:46:37] - [02:46:38]**

Lukáš Kellerstein: Jo, je to tak. Je to.

**[02:46:38] - [02:46:41]**

Robin Rubeš: Bude lepší použít tu kalkulačku, protože to někde počítá jako

**[02:46:41] - [02:46:45]**

Robin Rubeš: efektivnějc než já. To takhle sypu z hlavy. A vím, že to bylo jako dramatický. Pak.

**[02:46:46] - [02:47:02]**

Lukáš Kellerstein: Souhlasím, já to většinou řeším zase s. Nějakým nebo něčem takovým řeknu hele mám. Takovou, kartu chci používat. Model potřebuju tam mít velkej kontext. Size a vona mi vylouduje. Vlastně ty ty modely, který bych tam měl mít s jakým nastavením, a já si To pak vždycky nastavím

## Strana 76

**[02:47:03] - [02:47:21]**

Lukáš Kellerstein: Pustim a vono to tak ňák jako funguje takže. Souhlasim ten. Kontext asi je ale důležitej jo. To, je spoustu Li lidí to neřeší. Nalouduje si to do tý initialolamy. Prostě něco ňákej model ty. Si s tím píšou funguje. To super ale, jakmile to začnete používat jako produkčním způsobem. Tak pak přesně začnete zjišťovat, že

**[02:47:22] - [02:47:40]**

Lukáš Kellerstein: todle to tam není. A támhle to tam není a a najednou řečíte Že, cloud Kloud potřebuje jejich vlastně cloud End Point Už dneska a. A. Kodex Potřebuje responsi Zapi. End Point A ten tam třeba není. Je tam jenom ten standardní. A najednou tydle ty věci začnou hrát hrozně velkou roli. No

**[02:47:50] - [02:47:51]**

Lukáš Kellerstein: jo.

**[02:47:52] - [02:47:57]**

Jan Duplak Tab: No, já. Já. Proto. Já to odkládám. Prostě ty lokálné modely. Klid, nemusím.

**[02:47:58] - [02:48:07]**

Jan Duplak Tab: No, bude to dost žrud času. Prostě Jakože já za ten čas by som sa s tým hrál tak. Urobím prostě s kódom jako kopec roboty.

**[02:48:08] - [02:48:11]**

Lukáš Kellerstein: Tak já mám jeden typ pro vás. Použijte ten open router.

**[02:48:12] - [02:48:24]**

Lukáš Kellerstein: Ten Open Router má všechno vyřešený. Má Tam vyřešenej Kontex Size má tam vyřešený ty Endpoint Y. Všechny ty modely vám budou fungovat nejlíp, jak můžou. A nejrychlejc, jak můžou.

**[02:48:24] - [02:48:34]**

Lukáš Kellerstein: A napojte si toho na ten open router. A vyzkoušejte si a najděte si ten model, se kterým vám to funguje. Dobře, přes ten open router a Máte tam

**[02:48:34] - [02:48:38]**

Lukáš Kellerstein: vyřešenej? Vlastně to to tu tu

**[02:48:39] - [02:48:55]**

Lukáš Kellerstein: ten časovej náklad toho, abyste to správně rozběhal lokálně a máte přitom si to můžete vyzkoušet s těma modelama, že zjistíte, jak dobrý sou, jestli na ty vaše vyhovujou nebo nevyhovujou. A v případě, že najdete ten model v tý konfiguraci,

**[02:48:57] - [02:49:07]**

Lukáš Kellerstein: kterej vám s tím funguje. Dobře, tak pak teprve bych začal řešit dobře. A? Jakou teda grafickou kartu potřebuju? Abych, si ho pustil a jak to nakonfigurovat.

**[02:49:09] - [02:49:16]**

Jan Duplak Tab: Momentálně například hlavně kódujem teraz, že teraz nemám júzké, že by som momentálně zákazníkovi niečo, že?

**[02:49:17] - [02:49:21]**

Jan Duplak Tab: No a na kódování Je to prostě ten kód, Kód.

## Strana 77

**[02:49:21] - [02:49:29]**

Lukáš Kellerstein: Na kódování máte subskripci, vod kloudu. To vás stojí Nic, skoro jako. I když platíte tu dvě stě eurovou verzi, Tak stojí nic.

**[02:49:30] - [02:49:45]**

Lukáš Kellerstein: A. A protože stejně propálíte to Keny za několik tisíc dolarů za ten měsíc. Takže to bych neřešil. Ale pokuď máte produkt v tý vaší společnosti, kterej potřebujete buď interně používat nebo ho prodávat. Tak pak už tydle ty subskripce nemůžete mít.

**[02:49:45] - [02:49:59]**

Lukáš Kellerstein: Takže pak už Musíte Řešit langenglishinitialapiinitiallangenglish. Vlastně. A token base platby jo. A, jakmile začnete platit token Base ceny no, Tak najednou, si uvědomíte že, to nejde že to musíte prostě. Open Source, modely.

**[02:50:00] - [02:50:08]**

Jan Duplak Tab: Jinač má potěšilo, že že má kód. Teraz vlastně poskytuje k tomu treba. To aktivovat. Ta subscription

**[02:50:09] - [02:50:15]**

Jan Duplak Tab: v nejsa to dá. Nevim, čili se dá aktivovat. A máš normálně Langenglishinitialapiinitiallangenglish. To nějaké

**[02:50:16] - [02:50:19]**

Jan Duplak Tab: nějaký počet tokenů? Podle subskripce k tomu.

**[02:50:19] - [02:50:26]**

Lukáš Kellerstein: To je, když máš tu dvě stě eurovou verzi, tak máš dvě stě euro na jako budget na ty initialapiinitial requesty.

**[02:50:30] - [02:50:37]**

Ľuboš Biľ: Já jsem všech cel k tým vlastně zkušenosti. A mě sa právě, že osvědčilo. A k sa nepoužívej. Ba. Jeden model. Například kód.

**[02:50:38] - [02:50:52]**

Ľuboš Biľ: Protože každý model má jiné váhy že, je to či je To dipsig a v něčo jiné a někedy z toho vzniknout velmi dobré věci tím, že vlastně je to akvasi In pohled na problematiku úplně jiný

**[02:50:53] - [02:50:58]**

Ľuboš Biľ: a najde najde iný model, Najde Riešenie, také Ktor napriklad kódě najde i ke Díky.

**[02:50:59] - [02:50:59]**

Lukáš Kellerstein: Je to tak? No,

**[02:51:00] - [02:51:07]**

Lukáš Kellerstein: je to tak, je to tak? Každej model je jinej, prostě. A. A častokrát se i Děje to, že

**[02:51:08] - [02:51:18]**

Lukáš Kellerstein: teďkon ty jak Vznikaj jako je, tak se dělaj čím dál tim chytřejší tyhle, A jednak teďkon s tím decision Modelem s tím Jeffem.

**[02:51:18] - [02:51:20]**

Lukáš Kellerstein: A jestli jsme si o něm i taky říkali,

## Strana 78

**[02:51:21] - [02:51:30]**

Lukáš Kellerstein: tak začínaj přidávat do toho do těch vlastně routing, to znamená, že Vy mu pošlete request Prompt

**[02:51:31] - [02:51:38]**

Lukáš Kellerstein: Neřeknete? Vlastně, jakoby jakej model to má vyřešit? A von ten se sama rozhodne podle toho úkolu.

**[02:51:39] - [02:51:41]**

Lukáš Kellerstein: Jakej model to bude řešit

**[02:51:42] - [02:51:49]**

Lukáš Kellerstein: a. Pak se tam ještě za zakomponovává vlastně. Že, ten model sám si umí říct

**[02:51:49] - [02:51:59]**

Lukáš Kellerstein: aby, to zkontroloval jeden jinej větší model. Jo, je to takovej. Já teď nevím, jak se ten Patern jmenuje. Oni to taky. Mě to přestavovali jako, jako novej patern,

**[02:51:59] - [02:52:01]**

Lukáš Kellerstein: takže Vy pošlete request.

**[02:52:02] - [02:52:11]**

Lukáš Kellerstein: Levnější model, vygeneruje odpověď a pak je možný, že tenhle ten rozhodovací strom vlastně si řekne

**[02:52:11] - [02:52:30]**

Lukáš Kellerstein: a. To by chtělo eště Radši zkontrolovat, Nechat zkontrolovat větší model a. Ten Větší model se na to jako podívá a řekne k tomu něco nebo upraví a pak Teprve to jde uživateli. Takže zase pro uživatele to vypadá. Já jsem Něco poslal. Něco, se mi vrátilo, ale zatím jakoby může bejt větší Logika, která tydlety problémy řeší no.

**[02:52:31] - [02:52:47]**

Ľuboš Biľ: Je tak vlastně postavený auditní systém, že mám kód jako ten hlavní jako kóder, ale nad ním, co? Prostě ten Nejsilnější model. A potom ještě. A já vlastně z každého pohledu sa i na to pozera a robiává se společné audity na věci.

**[02:52:48] - [02:52:48]**

Lukáš Kellerstein: Mhm.

**[02:52:49] - [02:52:52]**

Jan Duplak Tab: Já mám zase sodolo. Co mám urobené, že?

**[02:52:53] - [02:52:57]**

Jan Duplak Tab: Dejme tomu, že opus hájmy implementuje.

**[02:52:58] - [02:53:02]**

Jan Duplak Tab: A Astra mi reviewuje a tak To bude žít dokolečka.

**[02:53:03] - [02:53:06]**

Jan Duplak Tab: Mám tam Max. Prostě hned ty chlupou

**[02:53:06] - [02:53:10]**

Jan Duplak Tab: a většinou mi to dojde maximálně po tých deveť

**[02:53:11] - [02:53:17]**

Jan Duplak Tab: A vlastně že, rovné modely a ještě grog. A som tam prydal, že druhý názor na Review Akože Grog Robi

## Strana 79

**[02:53:18] - [02:53:19]**

Jan Duplak Tab: a.

**[02:53:20] - [02:53:27]**

Jan Duplak Tab: A to jste prý specifikaci také kolečko, Také jisté, že jiný Modo.

**[02:53:27] - [02:53:29]**

Lukáš Kellerstein: Jo, to rozhodně je to správně. No.

**[02:53:35] - [02:53:42]**

Michal Mereš: Mohl by sem se ještě spíte. Stačí, Stačí stručnost, že Čo to obnáší vytvořící vlastní model.

**[02:53:42] - [02:53:49]**

Michal Mereš: Takže či nás Myslel si na začátku definovat, že toto bude model, ktorý sa bude napríkad používat Iba Pre nějaké odvety

**[02:53:50] - [02:53:59]**

Michal Mereš: fyziku Tak nepotřebujem aby on veděl řešit Právnické věci, Alebo z biologie a zase naopak.

**[02:53:59] - [02:54:01]**

Michal Mereš: A řeči

**[02:54:01] - [02:54:18]**

Michal Mereš: či to môže i s takovýmto smerom a či například u, nás to polo V konkrétně v časově to pole takovým smerom. Lebo, My například Teraz máme ňáký freinborg V tom klasickom programování tak, každý den vycházej o Chyby, nové a nové, Ehm,

**[02:54:18] - [02:54:24]**

Michal Mereš: verzi. Ono se zapracovávaj u nové a nové postupy, nové a nové věci

**[02:54:25] - [02:54:33]**

Michal Mereš: a nevím si představit, že by Sa Ten model učil nějaký komplexní každý den. Nový. Je nový album. Nějakém časovom. Období.

**[02:54:35] - [02:54:39]**

Lukáš Kellerstein: Ehm, je to rozhodně dobrá úvaha. A myslím si, že, ehm,

**[02:54:41] - [02:54:48]**

Lukáš Kellerstein: něco takhle, že todle. To je určitě dobrej směr. Já teď k tomu mám spoustu myšlenek. Jo, jedna věc je, že

**[02:54:51] - [02:54:51]**

Lukáš Kellerstein: eh,

**[02:54:52] - [02:55:06]**

Lukáš Kellerstein: to, co se snažej řešit velký jazykový modely hlavně, v tý Americe. Ty neopens rsnutý. Tak jsou. To je takovej taková ta General Intelligence, aby to vlastně umělo všechno a mohlo se to prodávat pro všechny.

**[02:55:06] - [02:55:15]**

Lukáš Kellerstein: A. A. To jsou ty drahý, velký obrovský modely. Má to spoustu těch neuronů. Vlastně v tý svý, eh, architektuře,

**[02:55:16] - [02:55:23]**

Lukáš Kellerstein: Takže to jsme Je schopný řešit pro jakoukoli doménu jakkoliv, Komplexní úkol jo. Nicméně, pokud, máte

## Strana 80

**[02:55:25] - [02:55:40]**

Lukáš Kellerstein: úzce zaměřenej úkol a chcete používat jakoby, úzce zaměřenýho agenta na Něco jako je třeba. Nevím, právě nějaká nějaký vědecký materiály nebo prostě něco takovýho. Určitě se vám hodí

**[02:55:41] - [02:55:57]**

Lukáš Kellerstein: jako velik počet těch neuronů v tý síti, aby byl jako zase čím větší. Počet neuronů v tý síti tim větší jako. Přemejšlení von může vlastně jako. Udělat jo takže To se vám pořád hodí. Takže velikost toho modelu se pořád hodí.

**[02:55:58] - [02:56:01]**

Lukáš Kellerstein: Těch Byl je o několik milionů parametrů. Nicméně,

**[02:56:02] - [02:56:23]**

Lukáš Kellerstein: můžete ho zacílit, vlastně zafokusovat, jako když dáte lupu, prostě. A to světlo směřujete do toho jednoho bodu, tak ho můžete zafokusovat na nějakou určitou doménu, a to je. Myslím, že to co vlastně vy chcete, eh, říct, nebo kam to směřujete? Já sem chtěl jenom říct, že pořád ten počet, jakoby bilionů parametrů. Pořád na tom jako záleží.

**[02:56:24] - [02:56:38]**

Lukáš Kellerstein: Výrazně se to zmenší, ale pořád jakoby to měla bejt ňákej jakoby. Dobrej model jo, protože, tam Je nejenom ta schopnost tý mluvy ale, je tam zase i schopnost toho přemejšlení zase. Čím Víc Byly opravdu tím lepší,

**[02:56:38] - [02:56:40]**

Lukáš Kellerstein: každopádně každej. Ten, model.

**[02:56:40] - [02:56:50]**

Michal Mereš: Znamená objemom a nebo časom. Pod kým sa to zpracuje? Jako vyrobí ten model.

**[02:56:52] - [02:56:55]**

Lukáš Kellerstein: Eh, teďkon zmenšení. Myslíte to zafokusování.

**[02:56:56] - [02:56:58]**

Michal Mereš: Že ten model fakt menší.

**[02:57:00] - [02:57:01]**

Lukáš Kellerstein: S menší objemem. Počtu parametrů.

**[02:57:02] - [02:57:03]**

Michal Mereš: Ano, okej.

**[02:57:04] - [02:57:18]**

Lukáš Kellerstein: To znamená, můžete jenom zmenšit počet parametrů. Ale zase bych jakoby cílem By nemělo bejt Že, když budu chtít používat Dvacet šest bilionů parametrů používám normálně a teď budu chtít používat na vědeckou práci. Tak dám třeba osum bilionů. Parametrů.

**[02:57:19] - [02:57:20]**

Lukáš Kellerstein: To už je dost málo.

**[02:57:21] - [02:57:27]**

Lukáš Kellerstein: Jo, to znamená, že Nešel bych. Nesnažil bych se možná jakoby zmenšovat úplně velikost toho modelu.

## Strana 81

**[02:57:27] - [02:57:46]**

Lukáš Kellerstein: Snažil bych se spíš ho zafokusovat a To se dělá dotrénovávání. To znamená, Vy byste ho netrénoval. Ten model vod začátku, protože zase vytrénovat tudle. Tu initialgminitial čtyrku. To je zase hodně času, hodně výpočetní kapacity. Takže to, co se dělá, je, že se, to dotrénovává. Dělá se takzvanej, Fine tuning,

**[02:57:46] - [02:57:49]**

Lukáš Kellerstein: a to je když Já tady otevřu zase ten

**[02:57:51] - [02:57:54]**

Lukáš Kellerstein: anslot. Tak na tom Anslotu si to přesně můžete vyzkoušet,

**[02:57:55] - [02:58:02]**

Lukáš Kellerstein: protože sama o sobě je knihovna, která se používá na trénování nebo fajntunování modelů.

**[02:58:02] - [02:58:07]**

Lukáš Kellerstein: A máte to tady. Naštěstí i proto já mám rád ten Ansod. Máte tady trén?

**[02:58:08] - [02:58:16]**

Lukáš Kellerstein: To znamená, že vy si vyberete, ten model kterej si stáhnete a používáte. A zjistili jste, že vám jako na tu fyziku funguje docela dobře.

**[02:58:17] - [02:58:23]**

Lukáš Kellerstein: Ale teď ho Chcete doučit vlastně nějaký jakoby další věci, který třeba vidíte, že tam neumí Moc dobře

**[02:58:24] - [02:58:38]**

Lukáš Kellerstein: tak si vyberete ten base model tak zvanej, dáte si tady metodu, kterou chcete trénovat. Tady to, o čem vy říkáte, tak je plnej fine tuning. To znamená, že to trénuje všechny váhy v celym. Tom Modelu to je poměrně drahý.

**[02:58:39] - [02:58:45]**

Lukáš Kellerstein: Jo, a potřebuje to jako fakt dost jako pamě, nebo, eh, G. P. U kapacit

**[02:58:46] - [02:58:57]**

Lukáš Kellerstein: se většinou Používaj tydle ty dva lora A qua lora A. To znamená že, von do tý architektury a do toho stávajícího modelu ty váhy ho nechá tak, jak jsou

**[02:58:57] - [02:59:10]**

Lukáš Kellerstein: Ale do každý tý části tý architektury toho Transformeru přidá takový malý matice takový malý kousky, který sou nenatrénovaný A vy tím tréninkem vlastně dotrénováváte tydle ty malý kousky.

**[02:59:11] - [02:59:18]**

Lukáš Kellerstein: A jakmile ten trénink vlastně skončí, tak tyhle ty malý kousky se daj vyseparovat. A říká se tomu, že tam je adaptér.

**[02:59:19] - [02:59:24]**

Lukáš Kellerstein: A Najednou máte vlastně ten base model a máte adaptér

**[02:59:24] - [02:59:38]**

Lukáš Kellerstein: a ten basemodel se chová pořád Stejně jako se choval. Ale vy, Když na něj aplikujete ten adaptér, tak to do sebe takhle jako zapadne a najednou ten model, vlastně se chová jako jinak. Podle toho, co jste natrénovali ten adaptér na.

## Strana 82

**[02:59:38] - [02:59:44]**

Lukáš Kellerstein: Takže kdybysme to vzali na školu, tak mám vejs model gema, čtyři A jednou mám adaptér na češtinu.

**[02:59:44] - [02:59:58]**

Lukáš Kellerstein: Podruhý mám adaptér na historii. Po třetí mám Na fyziku. Po třetí dělám na chemii a dycky tam Takhle Jenom za zaklapnu jinej adaptér do toho modelu. A ten model celkově by se měl začít chovat jako češtinářka. Dějepisářka, fyzikářka nebo fyzikář?

**[02:59:59] - [03:00:10]**

Lukáš Kellerstein: To znamená, že tomu modelu zůstane ta logika a ta schopnost tvořit ten jazyk a tak dále jako, jako to má ten hlavní model ten base model. Ale vy do toho dostanete tu vaši funkcionitu.

**[03:00:10] - [03:00:19]**

Lukáš Kellerstein: Takže proto. Tak Lora a q Lora Sou Tak populární jo. Jako, hodně se to používá, protože ta efektivita je tam vysoká.

**[03:00:19] - [03:00:21]**

Lukáš Kellerstein: A pak tady dáváte data set,

**[03:00:22] - [03:00:24]**

Lukáš Kellerstein: kterejm ho teda jako učíte Něco,

**[03:00:25] - [03:00:31]**

Lukáš Kellerstein: Takže já se Já to učim na tom jinym kurzu. Ale ve výsledku tam dáváte vstup a výstup.

**[03:00:32] - [03:00:37]**

Lukáš Kellerstein: Takže to, co má bejt ten vstup do toho modelu. A to, co ten, chcete, aby ten model odpovídal.

**[03:00:38] - [03:00:43]**

Lukáš Kellerstein: A von podle toho tý tréninkový sady toho datasetu se naučí,

**[03:00:43] - [03:00:52]**

Lukáš Kellerstein: že když se mě uživatel ptá na něco takovýho. Tak takhle by měla zhruba vypadat ta odpověď. Jo a teďkon máte. Buď ten model, Učíte styl tý odpovědi.

**[03:00:53] - [03:00:58]**

Lukáš Kellerstein: Ten dataset může bejt celkem malej. Já ho tady učím, aby odpovídal jako Joe Rogan

**[03:00:58] - [03:01:07]**

Lukáš Kellerstein: a pokuď ale chcete mu dodat nějakou knowledge do toho modelu. Tak pak musíte vlastně v tom datasetu. Tímhle tím input a output způsobem

**[03:01:08] - [03:01:19]**

Lukáš Kellerstein: mu vlastně předělat ten text. Ty ty vědecký Dokumenty musíte předělat do formátu. Otázka, odpověď, otázka, odpověď, otázka, odpověď. Jako když se ten člověk učí na písemku

**[03:01:20] - [03:01:27]**

Lukáš Kellerstein: tak, se taky jakoby ne, Tu historii se neučim. Jako že si jí čtu Já jako člověk jsem toho schopnej. Ale

## Strana 83

**[03:01:27] - [03:01:42]**

Lukáš Kellerstein: většinou je učíte otázka. Bude taková odpověď by Byla taková otázka. Taková odpověď Taková. A to se vlastně jakoby naučí. Tím se učí ten model. Otázka, odpověď, otázka, odpověď, vstup. Výstup, vstup, výstup. Takže tenhle. Ten text, Ty vědecký papíry potřebujete převést do tohodle formátu

**[03:01:43] - [03:01:58]**

Lukáš Kellerstein: nejlíp prostě sto tisíc input ů output, ů nebo milion input ů. Output ů takže zase. Neděláte to většinou ručně necháte ňákej model vygenerovat tydle ty inputy a output y a tydle ten data se Nalejete při tom trénovacím procesu? Do toho,

**[03:01:58] - [03:02:06]**

Lukáš Kellerstein: do toho, nebo budete ho učit na tomhle. Na tom setu ten model? Jo, tadydle pak máte Asi nějaký parametry toho učení.

**[03:02:07] - [03:02:13]**

Lukáš Kellerstein: A ve výsledku vám vypadne váš vlastní gema Čtyři model, kterej bude mít

**[03:02:13] - [03:02:23]**

Lukáš Kellerstein: vlastně ten původní Gema model. Plus ten adaptér dohromady. A to vám dá vlastně jakoby ten váš za zafokusovanej. Vlastně jakoby Gema. Čtyři model.

**[03:02:27] - [03:02:30]**

pvojacek: Každý otázku tady k tomu možná vzdáleně. Teda,

**[03:02:31] - [03:02:36]**

pvojacek: eh, jestli nebo někdo nezkoušel jakoby,

**[03:02:37] - [03:02:49]**

pvojacek: eh, dekompozici pro ty levnější nebo Menší modely. To znamená, když to řeknu plně hloupě. Tak Já mám ňákej kodex kde, mi nakóduje něco astra

**[03:02:50] - [03:02:53]**

pvojacek: A. Já bych to chtěl Er, třeba

**[03:02:54] - [03:02:59]**

pvojacek: aby mi to naprogramovali vícero menších lokálních modelů. Ale

**[03:03:00] - [03:03:09]**

pvojacek: ta astra by to dek dekomponovalo tak, aby ty menší modely tý jednodušší části dokázali naprogramovat. A pak bych to jenom spojil.

**[03:03:11] - [03:03:16]**

Lukáš Kellerstein: Eh, Na, to je trošku jinej přístup. Eh, tam se, eh,

**[03:03:18] - [03:03:25]**

Lukáš Kellerstein: jako. Máte plán execute agenta, kterýho sem říkal? Tak Vlastně ten plán. Vytvoří ta astra. Ten jakoby ten velkej model.

**[03:03:26] - [03:03:35]**

Lukáš Kellerstein: Rozpracujete implementaci? Vlastně do takovýho detailu jakože vy mu dáte, Říká se tomu Celkově Vy mu dáte task.

**[03:03:37] - [03:03:49]**

Lukáš Kellerstein: Von ho rozpracuje. Ten Task vlastně do nějakýho. Dalo by se říct Plánu ve smyslu. Rozdělí to na User Stories. Každou tu user story a ještě rozpadne na tásky.

## Strana 84

**[03:03:50] - [03:03:53]**

Lukáš Kellerstein: Takže dohromady pak máte z toho jednoho vstupu. Třeba sto tásků,

**[03:03:54] - [03:04:04]**

Lukáš Kellerstein: a pak můžete ten jednotlivej task dát nějakýmu menšímu modelu, Protože v tom tasku už je vlastně řečený vlastně. Musí přemejšlet von. Už jenom implementuje

**[03:04:05] - [03:04:07]**

Lukáš Kellerstein: takže, to Todle to jde udělat,

**[03:04:07] - [03:04:10]**

Lukáš Kellerstein: Ale zase je s tím, Eh,

**[03:04:11] - [03:04:25]**

Lukáš Kellerstein: musíte, Ehm, musíte si to vyzkoušet. Jestli na ty vaše implementační věci je to Dostatečně jako. Musíte si zase správně vybrat ten model. Menší, Zase ne moc malej. Jo, a pak zase musíte. Správně

**[03:04:26] - [03:04:31]**

Lukáš Kellerstein: vám musí rozpadnout do těch tásků, aby každej ten task byl, eh. Self

**[03:04:32] - [03:04:38]**

Lukáš Kellerstein: byl samostatně vykonatelnej. Jo a tak dále a tak dále, že Není to jakoby úplně jednoduchý. Ale dá se to udělat.

**[03:04:39] - [03:04:50]**

pvojacek: Já jsem něco zkoušel podobnýho. Vždycky jsem se zastavil do toho, že když jsem. Pak si měřil ten Benchmark, jsem Zjistil, že to není vo. Nic moc levnější, než když to pustím na tom Grey modelu.

**[03:04:51] - [03:04:57]**

Lukáš Kellerstein: A ano, a to já k tomu sem k tomu jsem dospěl i já. To znamená, že já už jako todle to neřeším.

**[03:04:57] - [03:04:57]**

pvojacek: Mhm.

**[03:04:58] - [03:05:10]**

Lukáš Kellerstein: Implementuje mi to všechno. Jeden model. Nesnažím se to optimalizovat na týdle úrovni. Jakoby že by ten levnější model to implementoval. Snažím se to optimalizovat na jinejch úrovních, typicky jako

**[03:05:11] - [03:05:21]**

Lukáš Kellerstein: po každým user story, kterej se taimplementuje, tak já pak toho agenta vlastně jakoby Zahodím a otevřu novýho na novou user story. To znamená, že si netáhnu sebou ten kontent.

**[03:05:21] - [03:05:22]**

pvojacek: Ten kontext. Jo, jo.

**[03:05:23] - [03:05:25]**

Lukáš Kellerstein: Přeč těma user Stories. Ale radši ho vyčistím.

**[03:05:26] - [03:05:45]**

Lukáš Kellerstein: A v tu chvíli zase ta user story. Implementuje se mi za levnější peníze, protože. A teď zase záleží ta granularita. Jo, buď to vyčistím po User story nebo to vyčistím Po třech táskách musíte dycky identifikovat to místo, kde se to dá jakoby vyčistit ten kontext a tím ušetříte spoustu peněz.

## Strana 85

**[03:05:46] - [03:05:47]**

pvojacek: Mhm, děkuju.

**[03:05:58] - [03:06:04]**

Lukáš Kellerstein: Tak dobře, jestli to je teda všechno, tak já se ještě podívám, co máme příští hodinu,

**[03:06:08] - [03:06:11]**

Lukáš Kellerstein: tak příští hodina bude Vo reinforcement Learning U.

**[03:06:12] - [03:06:15]**

Lukáš Kellerstein: Takže to, co jsme si řekli doteď.

**[03:06:16] - [03:06:18]**

Lukáš Kellerstein: A teď já myslim že, tady mám ještě domácí úkol

**[03:06:19] - [03:06:22]**

Lukáš Kellerstein: měli. Bysme si říct domácí úkol, abyste ho věděli.

**[03:06:22] - [03:06:26]**

Lukáš Kellerstein: To znamená poslední domácí úkol byl nad,

**[03:06:28] - [03:06:34]**

Lukáš Kellerstein: eh, těma. No, Code low code agentama tam byl poslední domácí úkol. Jestli se nepletu,

**[03:06:35] - [03:06:40]**

Lukáš Kellerstein: tak tady byl v tom domácím úkol číslo dva ale. Vono to bylo spjatý s těma no. Code, Low Code agentama.

**[03:06:41] - [03:06:43]**

Lukáš Kellerstein: Teď je ten domácí úkol. Vlastně to samý.

**[03:06:44] - [03:06:50]**

Lukáš Kellerstein: Akorát je to použité. Teďkon, eh, Aia Agent Framework.

**[03:06:50] - [03:07:00]**

Lukáš Kellerstein: A teď buď použijete Microsoft agent Frame Work. Nebo Teda ten. My jsme Open Ai vyhodili a nahradili jsme si to tim cloud kódem.

**[03:07:01] - [03:07:15]**

Lukáš Kellerstein: Takže jeden z těhle těch dvou Framework. Ů Teď myslím a. Nebo microsoft Agen. Framework Jeden. Z nich si takhle vyberte a zkuste neimplementovatinitial agenta kterej, bude používat

**[03:07:16] - [03:07:17]**

Lukáš Kellerstein: aspoň ňákej tůl.

**[03:07:18] - [03:07:24]**

Lukáš Kellerstein: Jo, zkuste si použít, aby používal initialmcpinitial server místo toho, jak Framework specifik toolů

**[03:07:25] - [03:07:35]**

Lukáš Kellerstein: a odpovídá na dotazy přes llminitial. No tak, to Je jasný, to je agent, jo? Takže agent, aby měl ňáký tůly a odpovídal na initiallm Ka takže.

**[03:07:36] - [03:07:41]**

Lukáš Kellerstein: Nespecifikuju vám tu komplexitu toho agenta Nějak záleží na vás.

## Strana 86

**[03:07:42] - [03:07:47]**

Lukáš Kellerstein: Co vy si vlastně chcete tím vyřešit? Byl bych rád, aby vy jste si identifikovali ten

**[03:07:48] - [03:08:02]**

Lukáš Kellerstein: a začali ho vlastně řešit. Jo. Abyste, si sem vás donutil udělat ten první krok a začít vůbec něco psát a vymyslet si co, teda chcete psát ideálně Aby to mělo initialmcpinitial místo těch framework specifikt toolů.

**[03:08:02] - [03:08:16]**

Lukáš Kellerstein: A tady ty agenty reakt plán. Execute vlastní Work flow, nevork flow, jestli to bude Mít databáze nebo vyhledávače nechám jako na vás. Já vám uznám jako reakt agenta, kterej bude mít dva tůly.

**[03:08:16] - [03:08:20]**

Lukáš Kellerstein: Jo, Ňákej, jednoduchej, příklad ale, Pokud se tomu budete chtít věnovat máte, na to čas

**[03:08:21] - [03:08:29]**

Lukáš Kellerstein: tak. Todle by bylo to. Ten ten pouk ten, Ten to, to, pošťouchnutí k tomu, abyste si něco zkusili takhle naimplementovat.

**[03:08:30] - [03:08:33]**

Lukáš Kellerstein: Odevzdejte link. Povídejte.

**[03:08:34] - [03:08:34]**

Lukáš Bříza: Kandidátor.

**[03:08:35] - [03:08:36]**

Jan Duplak Tab: Pardon.

**[03:08:37] - [03:08:45]**

Lukáš Bříza: Pardon, jenom k těm initialmcpinitiallangenglish. Tak to chcete vidět i jakoby v tom kódu, Co vám budeme, eh, v tom Gida Preprepozitáři posílat.

**[03:08:46] - [03:09:00]**

Lukáš Kellerstein: Ten server. Kdyby tam byl, tak to bude dobrý. Kdyby. Jestli to je váš server, tak tam dejte i ten Initialmcpinitial Server. Jestli tam, Jestli to je existující. Initialmcpinitial. Server jako Github nebo Play Write nebo něco takovýho, tak tam stačí jenom ta konfigurace toho.

**[03:09:00] - [03:09:07]**

Lukáš Bříza: Jo, takže když mám třeba, nevím, na někde já nasazenej svůj vlastní initialmcpinitial server, Tak to tam.

**[03:09:07] - [03:09:10]**

Lukáš Kellerstein: Tam stačí jenom ta konfigurace. Jestli se na něj dostanu, tak je to dobrý.

**[03:09:10] - [03:09:10]**

Lukáš Bříza: Dobře.

**[03:09:12] - [03:09:16]**

Jan Duplak Tab: Jsem se chtěl spítačit tam. Použitkinitial.

**[03:09:18] - [03:09:19]**

Lukáš Kellerstein: Můžete určitě.

## Strana 87

**[03:09:20] - [03:09:22]**

Jan Duplak Tab: Mhm.

**[03:09:22] - [03:09:41]**

Lukáš Kellerstein: Jasně, můžete A nebo před. Jako jestliže znáte kód. Kód Initialsdkinitial, tak to tam klidně použijte. Já si myslím, že My jsme si to neukazovali. Nebo jsme to možná jenom naťukli. Takže jestli to znáte, tak klidně použijte. A samozřejmě předpokládám, že jestli jsme si vysvětlovali kód. Kód

**[03:09:41] - [03:09:46]**

Lukáš Kellerstein: tak jako nemám ideu, že to musíte psát sami. Jo, předpokládám, že si, budete

**[03:09:46] - [03:10:08]**

Lukáš Kellerstein: komunikovat s tím cloud kódem vo Tom a řeknete mu stáhnete, si ten náš repozitář a řeknete mu hele tady je. Repozitář a voni po mě chtěj tenhle úkol co bys mi jako navrhnul, abysme spolu udělali. Jo, chci udělat třeba todleto. Jak to máme udělat? Chci použít lunchin. Zkus mi, Jo, Všechno tímhle, Tím se učíte, Stejně jako my jsme se učili, že jsme psali taháky.

**[03:10:10] - [03:10:18]**

Lukáš Kellerstein: Tak vy se budete učit tím, že to budete řešit s Cloud kódem. Jo, ne, ne, rozhodně to nezakazuju. Naopak vás jakoby k tomu jako vyzývám.

**[03:10:21] - [03:10:23]**

Jan Duplak Tab: Že používám ten kód. Initialsdkinitial.

**[03:10:24] - [03:10:25]**

Jan Duplak Tab: Co mám slova Jesdinitial Leco.

**[03:10:26] - [03:10:32]**

Jan Duplak Tab: Takže by Som z toho niečo vyťahl Tam nakopíroval, že Já by som nemusel. Teda z langčeň zahradě a tak lebo.

**[03:10:33] - [03:10:43]**

Lukáš Kellerstein: Nemusíte, nemusíte. Ale bylo by možná dobrý si vyzkoušet ten Deep Agents místo toho v některejch místech, abyste si vyzkoušeli, jestli vám, to funguje dobře nebo ne. Ale to je jenom

**[03:10:44] - [03:10:45]**

Lukáš Kellerstein: Nechám na vás.

**[03:10:45] - [03:10:46]**

Jan Duplak Tab: Badenson.

**[03:10:47] - [03:10:56]**

Lukáš Kellerstein: Příště teda proč je tady ta hodina? Tak do teď jsme používali agenty, který jsou založený na llmkách velkejch jazykovejch modelech.

**[03:10:57] - [03:11:03]**

Lukáš Kellerstein: Příští hodinu si ukážeme, že existujou Initialeiainitial agenti, který nejsou založený na velkejch jazykovejch modelech,

**[03:11:03] - [03:11:07]**

Lukáš Kellerstein: Tak jo, abyste věděli, že takový existujou,

## Strana 88

**[03:11:08] - [03:11:21]**

Lukáš Kellerstein: proč Existujou. A na co se hoděj a že i v dnešní době jsou stále velmi relevantní, tak, jenom abyste věděli a nesnažili se třeba řešit. Věc kterou, by měl řešit agent založenej. Na

**[03:11:22] - [03:11:25]**

Lukáš Kellerstein: agentem kterej dělá, je založenej, na ellemkách

**[03:11:26] - [03:11:31]**

Lukáš Kellerstein: tak jo. Budu se, těšit my se. Uvidíme Ve středu, ve středu. Tak je hezkej.

**[03:11:32] - [03:11:33]**

Lukáš Kellerstein: Hezký úterý.

**[03:11:36] - [03:11:37]**

Jan Duplak Tab: Hm, dobrý den. Já.

**[03:11:37] - [03:11:38]**

Tomas Nykodym: Díky, na shle.

**[03:11:39] - [03:11:39]**

Lukáš Kellerstein: Nashle.

**[03:11:50] - [03:11:50]**

Michal Mereš: Tak ahoj.

**[03:11:52] - [03:11:53]**

Lukáš Kellerstein: Taky.
