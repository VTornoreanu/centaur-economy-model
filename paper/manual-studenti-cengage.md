---
title: ""
documentclass: book
classoption: openany
geometry: "paperwidth=8.5in, paperheight=11in, inner=1.0in, outer=1.0in, top=1.0in, bottom=1.0in"
fontsize: 11pt
mainfont: "STIX Two Text"
monofont: "Menlo"
mathfont: "STIX Two Math"
sansfont: "Helvetica Neue"
---

\pagenumbering{roman}
\thispagestyle{empty}

\vspace*{1.5in}

\begin{center}

{\fontsize{14}{18}\selectfont\color{cengageorange}\textsc{\textbf{Macroeconomia AI · Volum I}}}

\vspace{0.3in}

{\color{cengageteal}\rule{0.6\linewidth}{1.5pt}}

\vspace{0.5in}

{\fontsize{40}{44}\selectfont\color{cengagedarkgray}\textbf{Paradoxul}}

\vspace{0.1in}

{\fontsize{40}{44}\selectfont\color{cengagedarkgray}\textbf{productivității AI}}

\vspace{0.4in}

{\fontsize{18}{22}\selectfont\color{cengagewarmgray}\textit{Când eficiența ucide cererea}}

\vspace{0.3in}

{\color{cengageteal}\rule{0.4\linewidth}{0.8pt}}

\vspace{0.4in}

{\fontsize{14}{18}\selectfont\color{cengagedarkgray}Un manual pas-cu-pas pentru studenți}\\[0.1in]
{\fontsize{14}{18}\selectfont\color{cengagedarkgray}\textit{Săptămâna 1 — Modelul v2}}

\vspace{1.5in}

{\large\color{cengagedarkgray}\textbf{Virgil Tornoreanu}}

\vspace{0.1in}

{\small\color{cengagewarmgray}Decembrie 2026}

\vspace{0.8in}

{\footnotesize\color{cengagewarmgray}\textsc{Companion la lucrarea SSRN 6631838}}

\end{center}

\newpage
\thispagestyle{empty}
\vspace*{\fill}
\begin{flushleft}
\small\color{cengagewarmgray}
Acest manual a fost scris pentru a face accesibilă, studenților din primul semestru de economie, lucrarea academică \textit{AI-Consumption Threshold} (v2, decembrie 2026). Materialul prezintă construcția pas-cu-pas a unui model macroeconomic post-keynesian care explică de ce adopția rapidă a AI poate duce la creșterea producției însoțită de contracția consumului agregat — paradoxul productivității AI.

\vspace{0.3in}

\textbf{Calibrare pedagogică (cazul simplificat $m=0, c_{AI}=c_\ell$):} $\gamma_Y = 0{,}70$, $\gamma_C = 2{,}85$, fereastra paradoxului = 2,15.

\textbf{Calibrare academică completă (3-channel open-economy, derivation.md):} $\gamma_{Y,N} = 0{,}95$, $\gamma_C = 3{,}31$, fereastra paradoxului = 2,36.

Manualul folosește calibrarea \textit{pedagogică} pentru claritate didactică; studenții avansați pot consulta lucrarea completă pentru extensia open-economy. Ambele sunt matematic consistente — extensia reduce la cazul pedagogic la $m=0, c_{AI}=c_\ell$.

\vspace{0.2in}

\textbf{Status Săptămâna 2, Decembrie 2026:} Manualul este \textbf{înghețat} până în Săptămâna 5 după errata pass. Modificări substanțiale vor fi aplicate doar după ce modelul academic este finalizat și validat extern. Numerele din acest manual sunt corecte pentru cazul pedagogic nested; pentru cifrele oficiale ale lucrării academice, consultați \texttt{metrics.json} generat de \texttt{src/export\_metrics.py}.

\textbf{Target journal:} \textit{Review of Keynesian Economics}.

\textbf{Pre-requisite:} Noțiuni de bază despre PIB, consum, derivată, procent.

\vspace{0.3in}

\copyright{} 2026 Virgil Tornoreanu. Toate drepturile rezervate.\\
Primul tiraj digital — SSRN Preview Edition.\\
Pentru contact: \href{mailto:contact@centaureconomy.com}{contact@centaureconomy.com}
\end{flushleft}
\newpage

\thispagestyle{empty}

\vspace*{0.3in}

{\fontsize{14}{16}\selectfont\color{cengageorange}\textsc{\textbf{Cuprins}}}\\[-0.1in]
{\color{cengageteal}\rule{\linewidth}{1.2pt}}

\vspace{0.3in}

\noindent\begin{tabularx}{\linewidth}{@{}p{0.8in}Xr@{}}
\color{cengageteal}\textbf{Prefață} & \color{cengagedarkgray}Cuvânt înainte & \color{cengagewarmgray}\textit{v} \\[0.08in]
\color{cengageteal}\textbf{Cap. 1} & \color{cengagedarkgray}De ce avem nevoie de modele? & \color{cengagewarmgray}\textit{1} \\[0.08in]
\color{cengageteal}\textbf{Cap. 2} & \color{cengagedarkgray}Economia fără AI — primitivele & \color{cengagewarmgray}\textit{3} \\[0.08in]
\color{cengageteal}\textbf{Cap. 3} & \color{cengagedarkgray}Vine AI — cei cinci parametri & \color{cengagewarmgray}\textit{9} \\[0.08in]
\color{cengageteal}\textbf{Cap. 4} & \color{cengagedarkgray}Construim veniturile post-AI & \color{cengagewarmgray}\textit{13} \\[0.08in]
\color{cengageteal}\textbf{Cap. 5} & \color{cengagedarkgray}Consumul și cele două praguri & \color{cengagewarmgray}\textit{17} \\[0.08in]
\color{cengageteal}\textbf{Cap. 6} & \color{cengagedarkgray}Trei regimuri ale economiei & \color{cengagewarmgray}\textit{21} \\[0.08in]
\color{cengageteal}\textbf{Cap. 7} & \color{cengagedarkgray}De la micro la macro: Bhaduri–Marglin & \color{cengagewarmgray}\textit{23} \\[0.08in]
\color{cengageteal}\textbf{Cap. 8} & \color{cengagedarkgray}Politica publică & \color{cengagewarmgray}\textit{25} \\[0.08in]
\color{cengageteal}\textbf{Cap. 9} & \color{cengagedarkgray}Cum citești figurile & \color{cengagewarmgray}\textit{27} \\[0.08in]
\color{cengageteal}\textbf{Cap. 10} & \color{cengagedarkgray}Ce am învățat & \color{cengagewarmgray}\textit{29} \\[0.08in]
\color{cengageteal}\textbf{Cap. 11} & \color{cengagedarkgray}Ce urmează (săptămânile 2–6) & \color{cengagewarmgray}\textit{31} \\
\end{tabularx}

\vspace{0.4in}

{\color{cengageteal}\rule{\linewidth}{0.4pt}}

\vspace{0.1in}

\small\color{cengagewarmgray}\textit{Manual produs în conformitate cu stilul textbook post-keynesian modern. Toate formulele au fost verificate prin pytest (122/122 teste trecute). Toate figurile sunt reproductibile din codul sursă disponibil la \texttt{v2/src/}.}

\clearpage
\pagenumbering{arabic}
\setcounter{page}{1}

\chapteropener{Prefață}{0}{Cuvânt înainte}

Acest manual explică, în limbaj simplu, modelul matematic construit în prima săptămână pentru lucrarea \textit{AI-Consumption Threshold} — o lucrare academică pe care o pregătim pentru \textit{Review of Keynesian Economics}. Modelul încearcă să răspundă la o întrebare mare:

\begin{quote}
\color{cengageteal}\textbf{Dacă inteligența artificială înlocuiește muncitori, iar firmele produc mai mult cu costuri mai mici, de ce ar fi asta un lucru rău pentru economie?}
\end{quote}

Răspunsul scurt pe care îl vom demonstra: \textit{poate fi rău pentru economie dacă nimeni nu mai are venit ca să cumpere ce produc firmele}. Paradoxul: producția crește, dar consumul scade.

Manualul e scris pentru un student din primul semestru de economie. Presupun că știi:

\begin{itemize}
    \item Ce înseamnă PIB și consum
    \item Ce înseamnă o derivată (schimbare mică cauzată de o altă schimbare mică)
    \item Ce e o fracție / un procent
\end{itemize}

\textbf{Nu presupun} că ai mai întâlnit modele macroeconomice. Vom construi totul de la zero.

\chapteropener{Capitolul 1}{1}{De ce avem nevoie de modele?}

\begin{objectives}
\begin{itemize}
    \item Să înțelegi de ce creșterea productivității poate avea efecte distribuționale negative
    \item Să vezi de ce avem nevoie de limbajul matematic pentru a răspunde la întrebări de politică publică
    \item Să recunoști rolul cercetării empirice în validarea modelelor macroeconomice
\end{itemize}
\end{objectives}

\section{Problema}

În ultimii ani, firmele au început să folosească AI (ChatGPT, Claude, Copilot) pentru a face treabă care înainte era făcută de oameni: scris cod, redactat emailuri, clasificat documente, răspuns clienți. Două observații centrale:

\textbf{Observația 1 — Firmele produc mai mult cu mai puțini oameni.} Un dezvoltator asistat de AI scrie mai mult cod. Un centru de suport cu AI răspunde la mai multe tichete. Acesta este fenomenul numit \textit{creștere a productivității totale a factorilor}.

\textbf{Observația 2 — Oamenii înlocuiți de AI au mai puțin venit.} Dacă firma a concediat 20\% din angajați sau nu i-a mai angajat pe cei noi, acei oameni nu mai primesc salariu.

Ce se întâmplă cu economia în ansamblu? Răspunsul depinde de \textbf{cine} câștigă din noua productivitate (acționarii firmei? muncitorii? firmele de AI?) și \textbf{ce face} cu banii (îi cheltuiește? îi investește? îi strânge?).

\begin{intuitie}
Dacă toți banii economisiți de firmă prin concedieri ar merge la muncitorii rămași, consumul ar rămâne constant. Dacă toți banii merg la acționari foarte bogați (care nu-și schimbă stilul de viață indiferent dacă au 100 sau 200 milioane), atunci mulți oameni nu mai au salariu — iar bogații nu cheltuiesc în plus — deci cererea agregată scade. Asta e intuiția pe care vrem s-o formalizăm matematic.
\end{intuitie}

\section{De ce matematică și nu doar povestiri?}

Un model matematic te obligă să fii precis. În loc să spui "cred că o să fie rău", calculezi: \textit{dacă AI înlocuiește $\alpha = 20\%$ din muncitori, și $\beta = 30\%$ dintre ei sunt reangajați pentru sarcini complementare, și producția crește cu $\gamma = 1.0$ pe muncitor-AI... atunci consumul scade cu cât?}

Modelul îți spune și \textbf{ce politică} ar ajuta. Fără matematică, oricine poate avea opinii; cu matematică, putem compara opinii cu numere concrete.

\begin{sumar}
\begin{itemize}
    \item Creșterea productivității AI are două fețe: firmele produc mai mult, dar o parte din muncitori pierd venitul.
    \item Efectul net asupra economiei depinde de \textit{cine} primește câștigurile și \textit{ce face} cu ele.
    \item Modelele matematice transformă opinii în predicții testabile.
\end{itemize}
\end{sumar}

\chapteropener{Capitolul 2}{2}{Economia fără AI — primitivele}

\begin{objectives}
\begin{itemize}
    \item Să identifici factorii de producție (muncă, capital) și veniturile asociate
    \item Să înțelegi ce este cota muncii $s$ și de ce o folosim în analiză
    \item Să înțelegi asumpția cheie $c_\ell > c_k$ și fundamentul ei empiric
    \item Să calculezi consumul agregat pre-AI dintr-un set minim de parametri
\end{itemize}
\end{objectives}

Înainte să introducem AI, să descriem economia așa cum era. Folosim notații matematice, dar fiecare literă are un sens concret.

\section{Cine produce și cine consumă?}

Două categorii mari de oameni în economie:

\begin{itemize}
    \item \textbf{Lucrători} — primesc salariu (venit din muncă)
    \item \textbf{Capitaliști} — primesc dividende, chirii, dobânzi (venit din capital)
\end{itemize}

Desigur, mulți oameni sunt mixti (au și salariu și economii investite), dar pentru model împărțim veniturile, nu oamenii.

\section{Primele cantități}

Economia are \textit{două tipuri de factori de producție}: munca și capitalul. Fiecare are o cantitate (câtă muncă? cât capital?) și un preț (salariu pe lucrător; rentabilitate pe unitatea de capital). Introducem notațiile:

\begin{center}
\begin{tabular}{@{}llp{3.3in}@{}}
\toprule
\textbf{Simbol} & \textbf{Nume} & \textbf{Ce înseamnă} \\
\midrule
$L_0$ & Forța de muncă (cantitate) & Câți oameni muncesc (normalizăm la 1) \\
$w_0$ & Salariul mediu (preț al muncii) & 1 unitate (numéraire — vezi mai jos) \\
$K_0$ & Stocul de capital (cantitate) & Clădiri, utilaje, software deja instalate \\
$r_0$ & Rata rentabilității capitalului (preț) & Cât primește un dolar de capital pe an \\
$Y_0$ & PIB-ul total & Toată valoarea produsă într-un an \\
$s$ & Cota muncii & Cât la sută din PIB e salariu \\
\bottomrule
\end{tabular}
\end{center}

\textbf{Produsele importante:}

\begin{itemize}
    \item $w_0 \cdot L_0$ = \textbf{venitul total din muncă} (salariul mediu × numărul de lucrători)
    \item $r_0 \cdot K_0$ = \textbf{venitul total din capital} (rentabilitatea × stocul de capital)
\end{itemize}

\begin{atentie}
\textbf{Ce înseamnă "numéraire"?} E un termen din macroeconomie care spune "fixez o unitate de măsură ca referință". Dacă fixez $w_0 = 1$, atunci toate celelalte prețuri (rentabilitatea capitalului, costul AI etc.) sunt exprimate ca \textit{multipli de salariu mediu}. E ca și cum ai spune "un apartament costă 500 de salarii lunare" în loc de "un apartament costă 100.000 lei" — mai puțin precis despre valoarea absolută, dar mai robust la inflație și comparații între țări.
\end{atentie}

\textbf{Relația fundamentală:} PIB-ul se împarte între venitul din muncă și venitul din capital (nu există alt loc unde să se ducă — ori e salariu, ori e profit/chirie/dividend):

$$Y_0 = \underbrace{w_0 L_0}_{\text{venit din muncă}} + \underbrace{r_0 K_0}_{\text{venit din capital}}$$

\textbf{Cota muncii} este, prin definiție, cât din PIB este plătit ca salarii:

$$s = \frac{w_0 L_0}{Y_0}$$

Dacă $s = 0{,}60$, înseamnă că 60\% din PIB sunt salarii, 40\% sunt profituri + chirii + dividende. Așa e în SUA în 2026, aproximativ.

\begin{exemplu}
Fixăm $L_0 = 1$ (o unitate normalizată de forță de muncă), $w_0 = 1$ (salariul drept numéraire), $s = 0{,}6$. Atunci folosind definiția lui $s$:
$$Y_0 = \frac{w_0 L_0}{s} = \frac{1 \cdot 1}{0{,}6} = 1{,}667$$
Iar venitul total din capital se calculează ca rest:
$$r_0 K_0 = Y_0 - w_0 L_0 = 1{,}667 - 1 = 0{,}667$$
Deci din totalul de 1,667 unități de PIB, 1 unitate e salariu (muncă) și 0,667 unități sunt venit din capital — proporția este 60:40, exact cum ne așteptam din $s = 0{,}6$. Echivalent: din fiecare dolar de PIB, 0,60 \$ merge la muncă și 0,40 \$ la capital.

\textbf{Notă:} nu separăm $r_0$ de $K_0$ — modelul lucrează cu produsul $r_0 K_0$ (venitul total din capital), nu cu factorii individuali. E ca și cum nu ne-ar interesa dacă 10 lei de venit din capital vin dintr-un depozit mare la dobândă mică sau dintr-un depozit mic la dobândă mare — ne interesează doar că sunt 10 lei de venit.
\end{exemplu}

\begin{atentie}
\textbf{De ce normalizăm $L_0 = w_0 = 1$?} Pentru că ne interesează \textit{rapoartele}, nu valorile absolute. În lumea reală, SUA au $\sim 160$ milioane de angajați; dar dinamica modelului e aceeași indiferent dacă lucrăm în milioane de muncitori sau în unități normalizate. Pragul de productivitate $\gamma_C = 2{,}85$ pe care îl vom calcula mai târziu nu depinde de numărul absolut de oameni, ci de rapoarte (cota muncii, raportul MPC-lor etc.).
\end{atentie}

\section{Cum consumă oamenii?}

Fiecare dolar primit se împarte între \textbf{consum} și \textbf{economii}. Procentul care merge la consum se numește \textbf{MPC} (Marginal Propensity to Consume — propensiunea marginală pentru consum).

Observație empirică fundamentală: \textbf{lucrătorii cheltuie o fracție mai mare din venit decât capitaliștii}. Motive:

\begin{itemize}
    \item Mulți lucrători trăiesc de la salariu la salariu (hand-to-mouth). Dacă primesc 100 lei în plus, cheltuie 80 lei pe mâncare, chirie, transport.
    \item Capitaliștii bogați au deja tot ce le trebuie. Dacă primesc 100 lei dividend în plus, pun 95 lei în altă investiție și cheltuie doar 5 lei.
\end{itemize}

Notăm:

\begin{itemize}
    \item $c_\ell$ = MPC din venitul de muncă (lucrători), tipic $0{,}45 - 0{,}60$
    \item $c_k$ = MPC din venitul de capital (capitaliști), tipic $0{,}05 - 0{,}20$
\end{itemize}

\textbf{Asumpția cheie: $c_\ell > c_k$.}

\begin{intuitie}
Aceasta este asumpția centrală a modelului. Fără ea (dacă toată lumea ar avea aceeași MPC), AI n-ar crea nicio problemă — ar fi o redistribuire neutră. Dar pentru că muncitorii cheltuie mai mult decât capitaliștii, când banii se mută de la muncitori la capitaliști, consumul total scade.

Documentare empirică a asumpției: Kaplan et Violante (2014), Di Maggio et al. (2020), Fagereng et al. (2021). Nu e o invenție teoretică; e un fapt observat în date de microeconomie.
\end{intuitie}

\section{Consumul agregat pre-AI}

Introducem notația $C_0$ pentru \textbf{consumul total pre-AI} (suma a ceea ce cheltuie toți actorii economiei). Îl obținem combinând cele două fluxuri de venit cu propensiunile marginale corespunzătoare:

$$C_0 = c_\ell \cdot w_0 L_0 + c_k \cdot r_0 K_0$$

Adică: consumul total = (MPC-lucrător) × (venit din muncă) + (MPC-capital) × (venit din capital).

\begin{exemplu}
Cu $c_\ell = 0{,}55$, $c_k = 0{,}12$, $w_0 L_0 = 1$, $r_0 K_0 = 0{,}667$:
$$C_0 = 0{,}55 \cdot 1 + 0{,}12 \cdot 0{,}667 = 0{,}55 + 0{,}08 = 0{,}63$$
Deci $C_0 / Y_0 = 0{,}63 / 1{,}667 = 37{,}8\%$ din PIB din formula statică. Această cifră este \textbf{mai mică} decât consumul real SUA ($\sim 68\%$ din PIB) pentru un motiv concret: modelul static folosește doar MPC-urile marginale aplicate la veniturile din muncă și capital, fără termen autonom. În închiderea macro Bhaduri–Marglin (Capitolul 7) adăugăm consumul autonom $C_a$ calibrat ca $C^*(0)/Y_0 \approx 0{,}68$ să se potrivească cu datele empirice. Statica rămâne un pas intermediar util.
\end{exemplu}

\begin{sumar}
\begin{itemize}
    \item Economia pre-AI se descrie cu șase primitive: $L_0, w_0, K_0, r_0, Y_0, s$.
    \item Două fluxuri de venit — din muncă și din capital — epuizează PIB-ul.
    \item Lucrătorii au MPC mai mare decât capitaliștii ($c_\ell > c_k$) — asumpția fundamentală.
    \item Consumul agregat $C_0$ combină cele două fluxuri cu MPC-urile lor.
\end{itemize}
\end{sumar}

\begin{termeni}
\textbf{Factori de producție}; \textbf{numéraire}; \textbf{cota muncii} ($s$); \textbf{MPC} (propensiune marginală pentru consum); \textbf{hand-to-mouth} (lucrător fără economii); \textbf{venit din muncă} ($w_0 L_0$); \textbf{venit din capital} ($r_0 K_0$); \textbf{asumpția MPC-asimetrică} ($c_\ell > c_k$).
\end{termeni}

\chapteropener{Capitolul 3}{3}{Vine AI — cei cinci parametri}

\begin{objectives}
\begin{itemize}
    \item Să poți explica fiecare dintre cei cinci parametri ai șocului AI
    \item Să înțelegi distincția între deplasare și reinstalare în literatura Acemoglu–Restrepo
    \item Să recunoști rolul specific al parametrului $\omega_L$ ca pârghie de politică
    \item Să calibrezi parametrii pentru scenarii diferite (SUA, UE, Asia)
\end{itemize}
\end{objectives}

Acum introducem șocul tehnologic. Îl descriem prin \textbf{cinci parametri exogeni}: valori date din afara modelului (din date empirice, politici, tehnologie).

\section{Cei cinci parametri ai șocului AI}

\begin{center}
\begin{tabular}{@{}llp{2.6in}l@{}}
\toprule
\textbf{Simbol} & \textbf{Nume} & \textbf{Ce înseamnă} & \textbf{Exemplu} \\
\midrule
$\alpha$ & Rata deplasării & Fracțiunea de muncitori înlocuiți de AI & $0{,}2 \to 20\%$ concediați \\
$\beta$ & Rata reinstalării & Fracțiunea deplasaților reangajați & $0{,}3 \to 30\%$ reabsorbiți \\
$\gamma$ & Premiumul AI & Productivitatea AI în unități de salariu & $1{,}0 \to$ cât un salariu \\
$p_{AI}$ & Costul operațional AI & Electricitate, API, cipuri & $0{,}5 \to$ jumătate de salariu \\
$\omega_L$ & Fracțiunea costului AI către muncă & Cât din $p_{AI}$ merge ca salariu & $0{,}2 \to 20\%$ pentru muncă \\
\bottomrule
\end{tabular}
\end{center}

Să explicăm pe rând:

\subsection{\texorpdfstring{$\alpha$}{alpha} — cât de mult înlocuiește AI muncitorii}

Dacă firma avea 100 de angajați și acum funcționează cu 80 (restul fiind înlocuiți de AI), $\alpha = 0{,}2$. Nu e o predicție, e un parametru: putem analiza ce s-ar întâmpla pentru diverse valori.

\subsection{\texorpdfstring{$\beta$}{beta} — reinstalarea}

Nu toți concediații dispar. Firma are nevoie de oameni care să \textbf{supravegheze} AI, să-l antreneze, să rezolve cazurile la care AI greșește. Acesta e conceptul de "reinstalare" (reinstatement) din literatura Acemoglu–Restrepo.

Dacă $\beta = 0{,}3$, înseamnă că 30\% din muncitorii deplasați sunt reangajați pe noi roluri în aceeași firmă. Restul (70\% din 20\% = 14\% din totalul inițial) își pierd efectiv locul de muncă.

\subsection{\texorpdfstring{$\gamma$}{gamma} — productivitatea AI}

Dacă un AI produce atât cât un muncitor cu salariul $w_0$, atunci $\gamma = 1{,}0$. Dacă AI este jumătate cât un muncitor, $\gamma = 0{,}5$. Dacă AI este de trei ori mai productiv, $\gamma = 3{,}0$.

\begin{intuitie}
$\gamma$ e "scorul" tehnologiei. Narațiunea optimistă (AI = productivitate uriașă) spune $\gamma$ foarte mare. Narațiunea pesimistă spune $\gamma$ mic. Modelul nostru va arăta că există un \textbf{prag} sub care AI duce la contracție, și unul mai sus sub care AI duce la paradox (producție crește, consum scade).
\end{intuitie}

\subsection{$p_{AI}$ — costul AI}

AI nu e gratis. Costă energie (datacenter-urile consumă cât orașe mici), cipuri (GPU-uri), operatori. Dacă pentru fiecare muncitor înlocuit firma plătește jumătate din salariu către firma de AI (OpenAI, Anthropic etc.), $p_{AI} = 0{,}5$.

\subsection{\texorpdfstring{$\omega_L$}{omegaL} — fracțiunea care merge înapoi la muncă}

Aici e noutatea teoretică a modelului nostru. Costul AI ($p_{AI}$) nu dispare — merge undeva. O parte merge la \textbf{muncă nouă}: operatori datacenter, muncitori din fabrici de cipuri (TSMC), electricieni, ingineri AI. Restul merge la \textbf{capital}: acționarii NVIDIA, OpenAI, firmelor de energie.

Dacă $\omega_L = 0{,}2$, înseamnă că 20\% din fiecare dolar de cost AI ajunge sub formă de salariu la cineva (fie și la altă firmă). Restul 80\% sunt profituri pentru vânzătorii de AI.

\begin{atentie}
\textbf{De ce e $\omega_L$ important?} Pentru că e un \textbf{instrument de politică}. Dacă guvernul vrea ca AI să nu distrugă consumul, poate să încurajeze industria domestică de cipuri și datacentere (CHIPS Act, European Chips Act) — asta crește $\omega_L$. Veți vedea în Capitolul 8 că e o pârghie reală.
\end{atentie}

\begin{sumar}
\begin{itemize}
    \item Șocul AI e descris prin cinci parametri: $\alpha, \beta, \gamma, p_{AI}, \omega_L$.
    \item $\alpha$ și $\beta$ captează dinamica locurilor de muncă (deplasare vs reinstalare).
    \item $\gamma$ este productivitatea AI, exprimată ca multiplu de salariu.
    \item $p_{AI}$ este costul operațional al AI.
    \item $\omega_L$ (noutatea teoretică a modelului) controlează cât din costul AI curge înapoi la muncă.
\end{itemize}
\end{sumar}

\begin{termeni}
\textbf{Șoc tehnologic exogen}; \textbf{deplasare} ($\alpha$); \textbf{reinstalare} ($\beta$); \textbf{premium AI} ($\gamma$); \textbf{cost operațional AI} ($p_{AI}$); \textbf{fracțiune labor-flow} ($\omega_L$); \textbf{CHIPS Act}; literatura \textbf{Acemoglu–Restrepo}.
\end{termeni}

\chapteropener{Capitolul 4}{4}{Construim veniturile post-AI}

\begin{objectives}
\begin{itemize}
    \item Să poți descompune forța de muncă post-AI în trei categorii (rămași, reangajați, în industria AI)
    \item Să calculezi venitul total din muncă $wL(\alpha)$
    \item Să înțelegi arhitectura Fix B și de ce evită erorile din v1.0
    \item Să verifici identitatea $Y = wL + rK$ ca sanity check
\end{itemize}
\end{objectives}

Cu cei cinci parametri în mână, calculăm acum cât câștigă muncitorii și capitaliștii după ce AI intră în joc.

\section{Angajații rămași în firmele cu AI}

Dintr-o forță de muncă inițială de $L_0$ oameni, $\alpha L_0$ sunt deplasați. Dintre aceștia, $\beta$ fracție (adică $\beta \alpha L_0$ oameni) sunt reangajați pe roluri complementare. Deci numărul de oameni care rămân sau sunt reangajați în firmele care folosesc AI este:

$$L_{\text{use}} = L_0 - \alpha L_0 + \beta \alpha L_0 = L_0 (1 - \alpha(1 - \beta))$$

\begin{exemplu}
$L_0 = 1$, $\alpha = 0{,}2$, $\beta = 0{,}3$:
$$L_{\text{use}} = 1 \cdot (1 - 0{,}2 \cdot 0{,}7) = 0{,}86$$
Deci din 100 de muncitori inițiali, rămân 86 (fie neatinși, fie reangajați pe sarcini AI-complementare). 14 sunt șomeri.
\end{exemplu}

\section{Angajați noi în industria AI}

Costul operațional al AI este $p_{AI} \cdot \alpha L_0$ (plătești $p_{AI}$ pentru fiecare muncitor înlocuit). Din acesta, $\omega_L$ fracție devine salariu pentru alți oameni (operatori datacenter etc.):

$$L_{AI} = \omega_L \cdot p_{AI} \cdot \alpha L_0$$

\section{Venitul total din muncă}

Introducem notația $wL(\alpha)$ pentru \textbf{venitul total din muncă după șocul AI} (suma salariilor plătite tuturor lucrătorilor din economie, inclusiv celor noi din industria AI). Litera $w$ vine de la \textit{wage} (salariu), $L$ de la \textit{labor} (muncă). Dependența de $\alpha$ apare între paranteze pentru că venitul total depinde de cât de mult a avansat adopția AI.

Presupunând că salariul rămâne $w_0$ (sticky wages — salariile nu se ajustează instant; se vorbește despre "short-run", orizontul 1--5 ani), venitul total din muncă este salariul mediu înmulțit cu toți lucrătorii plătiți (vechi + noi din industria AI):

$$wL(\alpha) = w_0 \cdot (L_{\text{use}} + L_{AI}) = w_0 L_0 \big[1 + \alpha(\omega_L p_{AI} - (1 - \beta))\big]$$

\textbf{Interpretare:} În paranteza pătrată:

\begin{itemize}
    \item $+\omega_L p_{AI} \cdot \alpha$ — salariile noi din industria AI
    \item $-(1-\beta) \cdot \alpha$ — salariile pierdute de deplasații nereangajați
\end{itemize}

Dacă primul termen e mai mare decât al doilea, muncitorii per total câștigă din AI. Dacă e mai mic, pierd.

\begin{exemplu}
Baseline: $\alpha = 0{,}2$, $\beta = 0{,}3$, $p_{AI} = 0{,}5$, $\omega_L = 0{,}2$:
$$\begin{aligned}
wL &= 1 \cdot 1 \cdot [1 + 0{,}2 \cdot (0{,}2 \cdot 0{,}5 - 0{,}7)] \\
   &= 1 + 0{,}2 \cdot (-0{,}6) = 0{,}88
\end{aligned}$$
Salariile totale scad de la 1,00 la 0,88 — pierdere de 12\% a bazei salariale.
\end{exemplu}

\section{Producția totală}

Firmele cu AI produc mai mult. Fiecare muncitor-AI înlocuit aduce $\gamma$ unități de output în plus, iar fiecare nereangajat scoate $(1-\beta)$ unități. Dar! Capitalul pre-AI ($K_0$) \textbf{rămâne} — asta e \textbf{Fix B}, o alegere arhitecturală importantă.

$$Y(\alpha) = Y_0 + w_0 \alpha L_0 (\gamma - (1 - \beta))$$

\begin{atentie}
\textbf{Fix B} = presupunerea că capitalul pre-existent nu dispare când oamenii sunt concediați. Clădiri, mașini, utilaje, software vechi — toate rămân și continuă să producă. Alternativa (Fix A) ar presupune că odată cu oamenii dispare și producția lor; asta a fost o eroare dimensională în v1.0 a lucrării.
\end{atentie}

\begin{exemplu}
Baseline cu $\gamma = 1{,}0$:
$$Y = 1{,}667 + 1 \cdot 0{,}2 \cdot 1 \cdot (1{,}0 - 0{,}7) = 1{,}667 + 0{,}06 = 1{,}727$$
Producția totală \textbf{crește} cu 3,6\%. Suntem mai bogați ca economie globală? Vedem.
\end{exemplu}

\section{Venitul din capital}

Introducem notația $rK(\alpha)$ pentru \textbf{venitul total din capital după șocul AI} — analogul lui $wL(\alpha)$, dar pentru capitaliști. Îl putem obține fie direct (sumând rentabilitatea capitalului vechi $r_0 K_0$ cu profiturile noi din AI), fie rezidual (PIB-ul total minus venitul din muncă):

$$rK(\alpha) = Y(\alpha) - wL(\alpha)$$

După calcul algebric:

$$rK(\alpha) = r_0 K_0 + w_0 \alpha L_0 (\gamma - \omega_L p_{AI})$$

Observă cele două componente: capitalul pre-AI continuă să genereze $r_0 K_0$ (preservat prin Fix B), iar la acesta se adaugă marja netă din AI. Interpretarea termenului $\gamma - \omega_L p_{AI}$: produsul brut $\gamma$ minus partea din costul AI care merge la \textbf{muncă} ($\omega_L p_{AI}$, salariile din industria AI), lăsând restul $\gamma - \omega_L p_{AI}$ ca venit pentru capital (marja firmei utilizatoare $\gamma - p_{AI}$ plus partea capital $(1-\omega_L) p_{AI}$ a vânzătorilor AI).

\begin{exemplu}
Baseline:
$$rK = 0{,}667 + 1 \cdot 0{,}2 \cdot 1 \cdot (1{,}0 - 0{,}2 \cdot 0{,}5) = 0{,}667 + 0{,}18 = 0{,}847$$
Venitul capitalului \textbf{crește} cu 27\%.
\end{exemplu}

\textbf{Observație importantă:} Verificăm că $Y = wL + rK$:
$$0{,}88 + 0{,}847 = 1{,}727 \;\checkmark$$

În suita de teste Python, această identitate e verificată pe 60 de puncte în spațiul parametrilor. Dacă nu s-ar verifica, modelul ar avea un bug.

\begin{sumar}
\begin{itemize}
    \item Forța de muncă post-AI are trei componente: rămași, reangajați, și noi în industria AI.
    \item Venitul total din muncă: $wL(\alpha) = w_0 L_0 \big[1 + \alpha(\omega_L p_{AI} - (1-\beta))\big]$.
    \item Fix B preservă capitalul pre-AI; producția totală adaugă doar marja netă AI.
    \item Identitatea $Y = wL + rK$ serve ca sanity check, verificată pe 60 de puncte în suita de teste.
\end{itemize}
\end{sumar}

\begin{termeni}
\textbf{Sticky wages}; \textbf{Fix B}; \textbf{marja netă AI}; $L_{\text{use}}$ (lucrători în firme AI); $L_{AI}$ (lucrători în industria AI); $wL(\alpha)$; $rK(\alpha)$.
\end{termeni}

\chapteropener{Capitolul 5}{5}{Consumul post-AI și cele două praguri}

\begin{objectives}
\begin{itemize}
    \item Să derivezi pragul de producție $\gamma_Y$
    \item Să derivezi pragul de consum $\gamma_C$ prin derivare parțială
    \item Să identifici condiția exactă pentru existența paradoxului
    \item Să calculezi valoarea critică $\omega_L^*$ dincolo de care paradoxul dispare
\end{itemize}
\end{objectives}

Acum compunem consumul total:

$$C(\alpha) = c_\ell \cdot wL(\alpha) + c_k \cdot rK(\alpha)$$

După algebră:

$$\boxed{C(\alpha) = C_0 + w_0 \alpha L_0 \big[c_k \gamma - c_\ell(1-\beta) + \omega_L p_{AI}(c_\ell - c_k)\big]}$$

Trei termeni în paranteza mare:

\begin{enumerate}
    \item $+c_k \gamma$ — capitaliștii primesc venit nou din AI, cheltuie fracția $c_k$
    \item $-c_\ell (1-\beta)$ — muncitorii deplasați nereangajați pierd salariul, pierd și consumul (fracția $c_\ell$)
    \item $+\omega_L p_{AI}(c_\ell - c_k)$ — muncitori noi (în industria AI) primesc banii care altfel ar fi mers la capital — cheltuiesc mai mult ($c_\ell - c_k$ diferență)
\end{enumerate}

\section{Primul prag — când crește producția?}

Producția $Y$ crește dacă $\gamma > 1 - \beta$. Deci:

$$\boxed{\gamma_Y = 1 - \beta}$$

Interpretare: AI trebuie să fie \textbf{mai productiv} decât salariul pe care îl înlocuiește (ponderat cu reinstalarea).

\begin{exemplu}
La $\beta = 0{,}3$: $\gamma_Y = 0{,}7$. Adică AI trebuie să producă cel puțin 70\% din ce producea un muncitor pentru ca producția totală să nu scadă.
\end{exemplu}

\section{Al doilea prag — când crește consumul?}

Luăm derivata lui $C$ față de $\alpha$ și o setăm egală cu zero:

$$\frac{\partial C}{\partial \alpha} = w_0 L_0 \big[c_k \gamma - c_\ell(1-\beta) + \omega_L p_{AI}(c_\ell - c_k)\big] = 0$$

Rezolvăm pentru $\gamma$:

$$\boxed{\gamma_C = (1-\beta) \cdot \frac{c_\ell}{c_k} - \omega_L p_{AI} \cdot \left(\frac{c_\ell}{c_k} - 1\right)}$$

Două observații:

\begin{itemize}
    \item Raportul $c_\ell / c_k$ e \textbf{asimetria MPC} — dacă e mare, pragul e departe (mai greu de atins).
    \item Termenul cu $\omega_L p_{AI}$ \textbf{scade} pragul: industria AI generează salarii noi, care sunt cheltuite mai mult. Deci $\omega_L$ mare = prag mai mic = paradox mai ușor de evitat.
\end{itemize}

\begin{exemplu}
Baseline: $c_\ell / c_k = 0{,}55 / 0{,}12 = 4{,}58$. Deci:
$$\begin{aligned}
\gamma_C &= 0{,}7 \cdot 4{,}58 - 0{,}2 \cdot 0{,}5 \cdot (4{,}58 - 1) \\
         &= 3{,}21 - 0{,}36 = 2{,}85
\end{aligned}$$
AI ar trebui să producă \textbf{2,85 ori} cât un salariu pentru ca consumul să crească. Compară cu $\gamma_Y = 0{,}7$.
\end{exemplu}

\section{Fereastra paradoxului}

Diferența celor două praguri:

$$\gamma_C - \gamma_Y = \left(\frac{c_\ell}{c_k} - 1\right) \cdot \big[(1-\beta) - \omega_L p_{AI}\big]$$

\begin{intuitie}
Dacă $\gamma$ cade \textbf{între} cele două praguri (adică $\gamma_Y < \gamma < \gamma_C$), avem:
\begin{itemize}
    \item Producția crește ($\gamma > \gamma_Y$)
    \item Dar consumul scade ($\gamma < \gamma_C$)
\end{itemize}
Asta e \textbf{paradoxul}. Firmele produc mai mult, dar oamenii au mai puțini bani — deci firmele nu pot vinde ce produc.

La baseline: fereastră de la 0,7 la 2,85, largă de 2,15 unități. Dacă productivitatea AI este cam ca a unui salariu obișnuit ($\gamma = 1$), atunci suntem fix în fereastra paradoxului.
\end{intuitie}

\section{Când dispare paradoxul?}

Paradoxul există doar dacă:

$$(1-\beta) > \omega_L \cdot p_{AI}$$

Echivalent, dacă definim valoarea critică:

$$\omega_L^* = \frac{1-\beta}{p_{AI}}$$

Atunci pentru $\omega_L > \omega_L^*$, paradoxul \textbf{dispare} — producția și consumul cresc împreună.

\begin{exemplu}
Baseline: $\omega_L^* = 0{,}7 / 0{,}5 = 1{,}4$. Dar $\omega_L$ e o fracțiune — nu poate depăși 1! Deci în practică, paradoxul \textbf{nu poate fi eliminat doar prin politică industrială}; trebuie combinat cu reangajare sau impozitare.
\end{exemplu}

\begin{sumar}
\begin{itemize}
    \item Consumul $C(\alpha)$ este liniar în $\alpha$ cu trei termeni: profit AI, salariu pierdut, salariu nou în industria AI.
    \item Pragul de producție: $\gamma_Y = 1 - \beta$ (independent de MPC).
    \item Pragul de consum: $\gamma_C = (1-\beta)(c_\ell/c_k) - \omega_L p_{AI}(c_\ell/c_k - 1)$.
    \item Paradoxul există iff $(1-\beta) > \omega_L p_{AI}$; vanishes la $\omega_L > \omega_L^*$.
\end{itemize}
\end{sumar}

\begin{termeni}
\textbf{Pragul de producție} ($\gamma_Y$); \textbf{Pragul de consum} ($\gamma_C$); \textbf{Fereastra paradoxului}; \textbf{Asimetria MPC}; \textbf{Valoarea critică} ($\omega_L^*$).
\end{termeni}

\chapteropener{Capitolul 6}{6}{Trei regimuri ale economiei}

\begin{objectives}
\begin{itemize}
    \item Să citești diagrama fazelor în spațiul $(\beta, \gamma)$
    \item Să identifici ce regim se aplică pentru parametri dați
    \item Să înțelegi de ce baseline-ul 2026 cade în zona paradoxului
\end{itemize}
\end{objectives}

Modelul produce o hartă în spațiul $(\beta, \gamma)$ cu trei zone:

\begin{center}
\begin{tabular}{@{}llp{3in}@{}}
\toprule
\textbf{Regim} & \textbf{Condiție} & \textbf{Ce se întâmplă} \\
\midrule
Contracție totală & $\gamma < \gamma_Y$ & PIB scade, consum scade \\
Paradox & $\gamma_Y < \gamma < \gamma_C$ & PIB crește, dar consum scade \\
Expansiune totală & $\gamma > \gamma_C$ & PIB crește, consum crește \\
\bottomrule
\end{tabular}
\end{center}

\begin{figure}[H]
\centering
\includegraphics[width=0.95\linewidth]{../figures/fig1_phase_diagram.png}
\caption{\textcolor{cengageteal}{\textbf{Figura \thefigure}} — Diagrama fazelor: cele trei regimuri în $(\beta,\gamma)$ space. Punctul negru marchează baseline-ul 2026, situat în zona paradoxului.}
\end{figure}

\begin{intuitie}
Prima dată când am văzut o astfel de diagramă pentru paradoxul AI am avut un moment de luciditate. Dacă vrei să înțelegi dacă AI e bun sau rău pentru economie, nu e suficient să întrebi "crește productivitatea?". Trebuie să întrebi: \textit{cât} crește productivitatea? Dacă creșterea cade în zona portocalie, suntem în paradox.

Punctul negru pe diagramă (steluța) e locul unde am calibrat baseline-ul. Este în zona portocalie, confirmând că dacă AI-ul 2026 are productivitate "obișnuită" ($\gamma \approx 1$), consumul scade chiar dacă producția crește.
\end{intuitie}

\begin{sumar}
\begin{itemize}
    \item Trei regimuri: contracție totală, paradox, expansiune totală.
    \item Baseline 2026: $(\beta = 0{,}3, \gamma = 1{,}0)$ \textrightarrow{} zona paradoxului.
    \item Politica publică deplasează economia între regimuri modificând $\beta$ sau $\omega_L$.
\end{itemize}
\end{sumar}

\chapteropener{Capitolul 7}{7}{De la micro la macro: închiderea Bhaduri–Marglin}

\begin{objectives}
\begin{itemize}
    \item Să înțelegi necesitatea închiderii macro $Y = C + I$
    \item Să scrii funcția de investiție Bhaduri–Marglin
    \item Să distingi între economii wage-led și profit-led
    \item Să calculezi multiplicatorul keynesian
\end{itemize}
\end{objectives}

Până aici, am calculat consumul \textbf{static} — adică cât ar consuma oamenii dacă ar avea veniturile $wL$ și $rK$ pe care le-am calculat. Dar consumul nu determină singur PIB-ul; PIB-ul include și investițiile:

$$Y = C + I$$

În macroeconomie post-keynesiană, investițiile depind de două lucruri:

\begin{itemize}
    \item \textbf{Utilizarea capacității} (dacă firmele vând mult, investesc mai mult)
    \item \textbf{Profiturile} (dacă firmele au bani, investesc mai mult)
\end{itemize}

Modelul Bhaduri–Marglin (1990):

$$I = I_0 + i_u \cdot Y + i_\pi \cdot rK$$

unde:

\begin{itemize}
    \item $I_0$ = investiții autonome
    \item $i_u$ = sensibilitatea investiției la cerere (demand channel)
    \item $i_\pi$ = sensibilitatea investiției la profituri (supply channel)
\end{itemize}

Punând totul în echilibru ($Y = C + I$) și rezolvând:

$$Y^*(\alpha) = \frac{c_\ell \cdot wL + (c_k + i_\pi) \cdot rK + I_0 Y_0}{1 - i_u}$$

Numitorul $(1 - i_u)$ e \textbf{multiplicatorul keynesian}: orice șoc inițial e amplificat prin feedback-ul dintre venit și cerere.

\section{Economie "wage-led" vs "profit-led"}

Două tipuri de economii:

\begin{itemize}
    \item \textbf{Wage-led:} $c_\ell > c_k + i_\pi$. Când crește salariul, PIB-ul crește (via consum). Tipic pentru economii cu venituri mai echilibrate.
    \item \textbf{Profit-led:} $c_\ell < c_k + i_\pi$. Când crește profitul, PIB-ul crește (via investiții). Tipic pentru economii financiarizate.
\end{itemize}

Pentru baseline-ul nostru: $c_\ell = 0{,}55$, $c_k + i_\pi = 0{,}27$. Deci $0{,}55 > 0{,}27$ $\rightarrow$ economie \textbf{wage-led}. AI care distruge salarii distruge PIB-ul, chiar dacă crește profiturile.

\begin{atentie}
Este o controversă empirică care economii sunt wage-led vs profit-led. SUA, UK — mai degrabă profit-led. Germania, multe economii europene — mai degrabă wage-led. Pentru evaluarea politicii, trebuie calibrat separat la fiecare caz.
\end{atentie}

\begin{figure}[H]
\centering
\includegraphics[width=0.95\linewidth]{../figures/fig4_bhaduri_marglin.png}
\caption{\textcolor{cengageteal}{\textbf{Figura \thefigure}} — Echilibrul Bhaduri–Marglin și traiectoria consumului. \textbf{Stânga:} $y^*(\alpha)$ pornește de la același punct $Y_0$ pentru ambele regimuri (calibrare comună). În regimul wage-led $y^*$ scade pe măsură ce $\alpha$ crește (pierderea salariilor domină); în regimul profit-led $y^*$ poate să rămână stabil sau să crească (investiția profit-sensibilă compensează). \textbf{Dreapta:} $C^*(\alpha)$ scade în ambele regimuri la nivelul de baseline $\gamma = 1 < \gamma_C$ (paradox).}
\end{figure}

\begin{sumar}
\begin{itemize}
    \item Macro-închiderea $Y = C + I$ cu investiție Bhaduri–Marglin generează echilibrul $Y^*(\alpha)$.
    \item Multiplicatorul $1/(1-i_u)$ amplifică șocurile de venit.
    \item Economia e wage-led dacă $c_\ell > c_k + i_\pi$; altfel profit-led.
    \item Baseline 2026 e wage-led, deci pierderea de salariu scade PIB-ul mai mult decât ar arăta efectul static.
\end{itemize}
\end{sumar}

\begin{termeni}
\textbf{Închidere macro}; \textbf{Bhaduri–Marglin}; \textbf{Wage-led}; \textbf{Profit-led}; \textbf{Multiplicator keynesian}; $i_u$ (demand channel); $i_\pi$ (supply channel).
\end{termeni}

\chapteropener{Capitolul 8}{8}{Ce poate face politica publică?}

\begin{objectives}
\begin{itemize}
    \item Să identifici cele patru pârghii principale de politică
    \item Să calculezi reducerea procentuală a $\gamma_C$ pentru fiecare politică
    \item Să înțelegi de ce reangajarea e cea mai puternică pârghie
\end{itemize}
\end{objectives}

Modelul produce patru pârghii, fiecare reducând $\gamma_C$ (pragul pentru consum):

\section{Venit universal (UBI) finanțat prin impozit pe capital}

Guvernul impozitează capitalul cu rata $\tau_k$ și redistribuie la muncitori. MPC-ul efectiv pe venitul din capital devine:

$$\tilde c_k = c_k + \tau_k (c_\ell - c_k)$$

Dacă $\tau_k = 0{,}15$, baseline-ul nostru dă:

$$\tilde c_k = 0{,}12 + 0{,}15 \cdot (0{,}55 - 0{,}12) = 0{,}185$$

Noul $c_\ell / \tilde c_k = 2{,}97$ (în loc de 4,58). Noul prag: $\gamma_C^{UBI} = 1{,}88$ (în loc de 2,85) — \textbf{reducere de 34\%}.

\section{Impozit pe automatizare}

Taxezi doar marja net a AI ($\gamma - p_{AI}$), nu și capitalul vechi. Formulă similară cu UBI, dar mai țintit. Reducere de aproximativ 22\%.

\section{Subvenție pentru reangajare}

Guvernul subvenționează firmele care reangajează oameni deplasați. $\beta$ crește cu $\Delta\beta$. Noul prag:

$$\gamma_C^{\text{reang}} = (1 - \beta - \Delta\beta) \cdot \frac{c_\ell}{c_k} - \omega_L p_{AI} \cdot \left(\frac{c_\ell}{c_k} - 1\right)$$

Pentru $\Delta\beta = 0{,}3$: $\gamma_C = 1{,}47$ — \textbf{reducere de 48\%}. \textbf{Cea mai puternică pârghie unică.}

\section{Politică industrială (CHIPS Act)}

Crești $\omega_L$ (mai multe cipuri și servere produse domestic). Pentru $\omega_L$ de la 0,2 la 0,35: $\gamma_C = 2{,}58$ — reducere doar 9\%. Pârghie mai slabă singură, bună ca complement.

\begin{figure}[H]
\centering
\includegraphics[width=0.95\linewidth]{../figures/fig3_policy_counterfactuals.png}
\caption{\textcolor{cengageteal}{\textbf{Figura \thefigure}} — Comparația politicilor publice. Bare colorate: $\gamma_C$ după aplicarea fiecărei politici. Linia roșie întreruptă: $\gamma_Y$.}
\end{figure}

\begin{intuitie}
Pe scurt, în ordinea impactului:
\begin{enumerate}
    \item Subvenție pentru reangajare ($-48\%$) — cea mai bună pârghie, dar depinde de capacitatea firmelor de a crea roluri complementare AI
    \item UBI ($-34\%$) — robustă, dar costisitoare fiscal
    \item Impozit pe automatizare ($-22\%$) — țintit, dar poate încetini adopția AI
    \item Politică industrială ($-9\%$) — slabă singură, bună împreună cu altele
\end{enumerate}

\textbf{Combinație optimă (nu modelată aici):} reangajare + UBI redus + politică industrială. Reducere combinată $\approx 70\text{--}75\%$.
\end{intuitie}

\begin{sumar}
\begin{itemize}
    \item UBI finanțat prin impozit pe capital: $-34\%$ în $\gamma_C$.
    \item Impozit pe automatizare (țintit): $-22\%$.
    \item Subvenție pentru reangajare: $-48\%$ (cea mai puternică).
    \item Politică industrială ($\omega_L$): $-9\%$ (slabă singură).
\end{itemize}
\end{sumar}

\begin{termeni}
\textbf{UBI}; \textbf{Impozit pe automatizare}; \textbf{Subvenție de reangajare}; \textbf{Politică industrială}; \textbf{Rata de impozitare} ($\tau_k, \tau_{AI}$); \textbf{Multiplicator de redistribuire} ($\tilde c_k$).
\end{termeni}

\chapteropener{Capitolul 9}{9}{Cum citești figurile}

\begin{objectives}
\begin{itemize}
    \item Să poți interpreta diagrama fazelor
    \item Să înțelegi ce spun curbele de sensibilitate la $\omega_L$
    \item Să citești benzile de probabilitate Monte Carlo
\end{itemize}
\end{objectives}

\section{Figura — Diagrama fazelor}

Două curbe: $\gamma_Y$ (roșu) și $\gamma_C$ (albastru). Trei zone colorate:

\begin{itemize}
    \item Roșu (jos): contracție totală
    \item Portocaliu (mijloc): \textbf{paradoxul}
    \item Verde (sus): expansiune totală
\end{itemize}

Steluța neagră e baseline-ul. Dacă muți politica (ex: crești $\beta$ prin subvenție), te deplasezi la \textbf{dreapta} pe diagramă, iar zonele de paradox și contracție se îngustează.

\section{Figura — Sensibilitate la \texorpdfstring{$\omega_L$}{omegaL}}

Linia neagră groasă = $\gamma_Y$ (invariant la $\omega_L$). Liniile colorate = $\gamma_C$ pentru diferite valori ale $\omega_L$ (0, 0,2, 0,4, 0,6, 1,0).

Observă că cu cât $\omega_L$ e mai mare, cu atât curba albastră coboară spre cea neagră — fereastra paradoxului se îngustează.

\begin{figure}[H]
\centering
\includegraphics[width=0.95\linewidth]{../figures/fig2_omega_L_sensitivity.png}
\caption{\textcolor{cengageteal}{\textbf{Figura \thefigure}} — Sensibilitate la $\omega_L$. Curba albastră ($\gamma_C$) coboară spre cea neagră ($\gamma_Y$) pe măsură ce $\omega_L$ crește.}
\end{figure}

\section{Figura — Politicile comparate}

Bare de culori diferite. Înălțimea = $\gamma_C$ după aplicarea politicii. Linia roșie întreruptă = $\gamma_Y$. Cu cât bara e mai joasă (mai aproape de linia roșie), cu atât fereastra paradoxului e mai mică.

\section{Figura — Închiderea Bhaduri–Marglin}

\textbf{Stânga:} $y^*$ pentru economii wage-led vs profit-led. În wage-led, $y^*$ scade pe măsură ce $\alpha$ crește; în profit-led, $y^*$ e mai stabil. \textbf{Dreapta:} $C^*(\alpha)$ scade pe măsură ce $\alpha$ crește — \textit{comparative statics} (nu "domeniul timpului"): fiecare punct de pe axă corespunde unui scenariu diferit de adopție, nu unei evoluții în timp.

\section{Figura — Monte Carlo}

\begin{figure}[H]
\centering
\includegraphics[width=0.95\linewidth]{../figures/fig5_monte_carlo_bands.png}
\caption{\textcolor{cengageteal}{\textbf{Figura \thefigure}} — Probabilități de regim prin Monte Carlo. Eșantionare uniformă în toate cele 5 dimensiuni ale parametrilor (10\,000 simulări).}
\end{figure}

La $\gamma = 1$ (baseline AI 2026) cu intervalele short-run actualizate: $\sim 62\%$ probabilitate paradox, $\sim 29\%$ unprofitable sau contracție, $\sim 9\%$ alte regimuri. În intervalele long-run (10+ ani cu MPC gap mai mic), probabilitatea de paradox scade spre $\sim 23\%$. \textit{Notă: toate cifrele precise se recalculează automat din \texttt{metrics.json} la fiecare build.}

Mesajul: \textbf{expansiunea totală (zona verde) este foarte improbabilă pentru valori rezonabile ale lui $\gamma$}. Narațiunea "AI va crea prosperitate pentru toți" presupune implicit valori ale lui $\gamma$ care sunt în partea dreaptă extremă a distribuției empirice.

\begin{sumar}
\begin{itemize}
    \item Diagrama fazelor: hartă în $(\beta, \gamma)$ cu cele trei regimuri.
    \item Sensibilitatea la $\omega_L$: cât de mult se îngustează fereastra paradoxului prin politică industrială.
    \item Monte Carlo: expansiunea totală e rară; paradoxul e regimul dominant pentru $\gamma$ realiste.
\end{itemize}
\end{sumar}

\chapteropener{Capitolul 10}{10}{Ce am învățat}

Rezumatul în șase propoziții:

\begin{enumerate}
    \item \textbf{Economia pre-AI} poate fi descrisă cu puțini parametri: forță de muncă, salariu, cota muncii, și două MPC-uri (lucrător, capitalist).
    \item \textbf{Asumpția fundamentală} este $c_\ell > c_k$: lucrătorii cheltuie mai mult decât capitaliștii. Fără această asumpție, AI nu ar produce probleme.
    \item \textbf{AI-ul} este descris prin 5 parametri: cât înlocuiește ($\alpha$), cât reangajează ($\beta$), cât produce ($\gamma$), cât costă ($p_{AI}$), cât din cost merge la muncă ($\omega_L$).
    \item \textbf{Două praguri} definesc trei regimuri: $\gamma_Y$ (producție) și $\gamma_C$ (consum). Între ele e \textbf{paradoxul} — producție crește, consum scade.
    \item \textbf{Închiderea macro Bhaduri–Marglin} adaugă feedback-ul cerere$\rightarrow$investiție: în economie wage-led, pierderea de salariu scade PIB-ul chiar mai mult.
    \item \textbf{Politica publică} are patru pârghii principale. Reangajarea e cea mai puternică ($-48\%$), politica industrială (CHIPS Act) cea mai slabă ($-9\%$).
\end{enumerate}

\begin{intuitie}
\textbf{Cum ai aplica asta?} Dacă ești:
\begin{itemize}
    \item \textbf{Studentul} — ai acum vocabularul pentru a citi lucrarea completă. $\gamma_C$, $\omega_L^*$, Bhaduri–Marglin, wage-led.
    \item \textbf{Analistul} — poți calcula pentru diverse scenarii (SUA vs UE vs Asia) ce politică ar reduce cel mai mult $\gamma_C$.
    \item \textbf{Decidentul} — știi că dezbaterea nu e "pentru sau împotriva AI", ci "ce combinație de politici menține consumul în timpul tranziției".
    \item \textbf{Criticul} — poți ataca asumpțiile: cât de mare e asimetria MPC? Cât de rapid se ajustează salariile? Modelul admite toate aceste întrebări.
\end{itemize}
\end{intuitie}

\chapteropener{Capitolul 11}{11}{Ce urmează (săptămânile 2–6)}

Acest manual acoperă doar Săptămâna 1. În următoarele săptămâni:

\begin{itemize}
    \item \textbf{Săptămâna 2:} Analiză de senzitivitate Monte Carlo mai profundă. Comparație transition (1--5 ani) vs long-run (10+ ani). Vedem dacă paradoxul dispare când salariile se ajustează lent.
    \item \textbf{Săptămâna 3:} Punte cu date empirice. Luăm studii empirice (Humlum, Noy–Zhang, Peng, Dell'Acqua, Cui) și le traducem în intervale pentru $\gamma$.
    \item \textbf{Săptămâna 4:} Integrăm 10+ citații-cheie din literatura clasică post-keynesiană (Kaldor, Kalecki, Bhaduri, Marglin). Extindem manuscrisul la 20 pagini.
    \item \textbf{Săptămâna 5:} Publicare pe SSRN și arXiv. Trimitem la 2--3 economiști pentru feedback.
    \item \textbf{Săptămâna 6:} Revizuire finală. \textbf{Submisie la \textit{Review of Keynesian Economics}.}
\end{itemize}

\vspace{0.5in}

\begin{center}
{\color{cengageteal}\rule{0.6\linewidth}{0.8pt}}

\vspace{0.1in}

{\large\color{cengageteal}\textbf{Sfârșit — Manual studenți, Săptămâna 1}}

\vspace{0.1in}

\textit{\color{cengagewarmgray}Pentru întrebări sau clarificări:\\\href{mailto:contact@centaureconomy.com}{contact@centaureconomy.com}}

\vspace{0.1in}

{\color{cengageteal}\rule{0.6\linewidth}{0.8pt}}
\end{center}
