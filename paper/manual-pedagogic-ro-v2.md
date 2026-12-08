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

{\fontsize{14}{18}\selectfont\color{cengageorange}\textsc{\textbf{Macroeconomia AI · Manual pedagogic (Volum II)}}}

\vspace{0.3in}

{\color{cengageteal}\rule{0.6\linewidth}{1.5pt}}

\vspace{0.5in}

{\fontsize{34}{40}\selectfont\color{cengagedarkgray}\textbf{Paradoxul productivității AI}}

\vspace{0.1in}

{\fontsize{34}{40}\selectfont\color{cengagedarkgray}\textbf{într-o economie deschisă}}

\vspace{0.4in}

{\fontsize{16}{22}\selectfont\color{cengagewarmgray}\textit{Când eficiența ucide cererea --- US, UE27, România}}

\vspace{0.3in}

{\color{cengageteal}\rule{0.4\linewidth}{0.8pt}}

\vspace{0.8in}

{\fontsize{12}{14}\selectfont\textbf{Virgil Tornoreanu, BBA, MSc. DS \& BA}}\\
{\fontsize{10}{12}\selectfont\textit{cercetător independent (Timișoara)}}\\[0.1in]
{\fontsize{12}{14}\selectfont\textbf{Prof. dr. Mihai Chiș}}\\
{\fontsize{10}{12}\selectfont\textit{Facultatea de Informatică, Universitatea de Vest din Timișoara}}\\[0.1in]
{\fontsize{12}{14}\selectfont\textbf{[Economist UVT]}}\\
{\fontsize{10}{12}\selectfont\textit{Facultatea de Economie și de Administrare a Afacerilor --- UVT}}

\vfill

{\fontsize{10}{12}\selectfont\color{cengagewarmgray}Decembrie 2026 --- Versiune de pre-selecție coautor}

\end{center}

\newpage

\thispagestyle{empty}
\vspace*{\fill}
{\footnotesize\color{cengagewarmgray}
Acest manual însoțește lucrarea de cercetare \textit{The AI Productivity Paradox: An Open-Economy Framework for Measuring Transition-Period Demand Risk} (țintă de publicare: \textit{Review of Keynesian Economics}, februarie 2027).

Toate numerele cantitative provin din implementarea reproductibilă publicată la \texttt{AI-Consumption-Model/v2} și sunt generate automat din \texttt{metrics.json} prin pipeline-ul Jinja2 descris în Secțiunea 8.2.

Licență: MIT. © 2026 Virgil Tornoreanu \& Mihai Chiș (Universitatea de Vest din Timișoara).
}
\vspace*{\fill}

\newpage
\thispagestyle{empty}
\tableofcontents

\clearpage
\pagenumbering{arabic}

\chapteropener{Prefață}{0}{Pentru cititorul-colaborator}

\begin{objectives}
\textbf{Scopul acestui manual.} Ești invitat să citești aceste pagini ca viitor \textit{coautor} al unei lucrări de macroeconomie aplicată. Textul este scris deliberat pentru un economist atent la detalii empirice, dar care nu a lucrat încă în mod explicit cu descompunerea costului AI în canale (muncă, capital, intermediar). Îți va lua aproximativ 90 de minute să-l parcurgi integral; dacă, la final, aspectele descrise în Capitolul 8 (Oportunități de coautorat FEAA-UVT) rezonează cu agenda ta de cercetare, poți deschide o conversație directă cu echipa (coordonate la pagina 2).
\end{objectives}

\section*{Cui se adresează acest manual}

Textul vizează trei tipuri de cititor:

1. \textbf{Studentul avansat la master / doctorand} care vrea să înțeleagă rapid cum se articulează un model post-Keynesian (Bhaduri--Marglin, 1990) cu o descompunere microfundamentată a costurilor AI și cu date Input--Output dezagregate (FIGARO, OECD TiVA, INS SUT). Ai nevoie de o bază de macroeconomie intermediară și de notație matricială.

2. \textbf{Cercetătorul tânăr} care caută o agendă empirică concretă pe economia românească. Vei găsi la Capitolul 6 o \textit{punte empirică} cu două canale distincte (Canal A: înlocuire autonomă, Canal B: augmentare + consolidare), care deschide șase întrebări de cercetare testabile pe datele INS SUT 2022 și Eurostat FIGARO 2022.

3. \textbf{Potențialul coautor FEAA-UVT} (destinatarul principal al acestei versiuni). Capitolul 8 descrie explicit un volum de muncă echivalent cu aproximativ 160 de ore --- o contribuție substanțială dar bine delimitată --- centrată pe extracția NACE-J63 din Eurostat FIGARO 2022 pentru România și pe interpretarea instituțională a decalajului $m_M = 0.60$ (dependența ridicată de servicii cloud importate).

\section*{Cum este structurat manualul}

Fiecare capitol începe cu o listă de obiective (\textit{Ce vei învăța în acest capitol}) și se încheie cu o secțiune de \textit{Exerciții} care verifică înțelegerea. Trei tipuri de casete punctează textul: \textit{Intuiție} (interpretarea economică a unui rezultat tehnic), \textit{De reținut} (puncte critice pentru continuitate), și \textit{Deschidere empirică} (întrebări de cercetare pe care împreună le-am putea adresa).

Toate numerele canonice din acest manual (praguri $\gamma_{Y,N} = 0.925$, $\gamma_C = 3.2833$, lățime paradox $2.3583$, elasticitate $\partial\gamma_C/\partial p_{AI} = +0.15$ pentru calibrarea SUA) sunt generate automat din codul sursă prin pipeline-ul descris în Capitolul 8. Dacă re-execuți \texttt{python3 src/export\_metrics.py \&\& bash scripts/build\_all.sh}, PDF-ul pe care îl ții în mână se reconstruiește identic.

\section*{De ce acum, și de ce această echipă}

Gradul de adopție a AI generativ în firmele americane a trecut recent de la 23\% (august 2023) la aproximativ 42\% (noiembrie 2026, surse: US Census BTOS, McKinsey State of AI 2026). Cui, Demirer, Jaffe și colab. (2025, \textit{Management Science}) documentează un \textit{speedup factor} mediu de 1.26 pentru 26.08\% dintre sarcinile cognitive expuse, cu o eroare standard de 10.3 puncte procentuale; Dell'Acqua, McFowland și colab. (2026, \textit{Organization Science}) raportează o reducere de 19 puncte procentuale pe \textit{jagged frontier} pentru sarcini complexe neomogene.

Aceste cifre sunt \textit{microeconomice}. Ele descriu ce se întâmplă la nivelul firmei individuale sau al lucrătorului individual. Nu ne spun însă, direct, dacă agregatul macroeconomic al consumului crește sau scade într-o economie în care 20\% din munca din firme este deja augmentată de AI, iar costul operațional al AI este divizat într-un \textit{simplex} de trei canale: muncă locală ($\omega_L$), capital local ($\omega_K$) și intermediar importat ($m$, care la rândul lui se descompune în $m_M$ consum intermediar și $m_D$ amortizarea capitalului străin).

Lucrarea țintește \textit{Review of Keynesian Economics} (februarie 2027). Prof. dr. Mihai Chiș (Facultatea de Informatică UVT) a confirmat coautoratul pentru partea matematică (propozițiile 1--4, pachetul de audit disponibil separat). Căutăm al treilea coautor --- un economist FEAA-UVT --- pentru calibrarea empirică a României și pentru interpretarea instituțională a deschiderii pe canalul $m_M$.

\clearpage

\chapteropener{Capitolul 1}{1}{Paradoxul AI-Consum și motivația pentru România}

\begin{objectives}
La sfârșitul acestui capitol vei putea: (i) defini conceptul de \textit{paradox AI-Consum} în termenii pragurilor $\gamma_{Y,N}$ și $\gamma_C$; (ii) distinge între produsul intern net și brut atunci când o parte din costul AI este amortizare de capital străin; (iii) interpreta calibrarea de referință pentru SUA (lățime paradox $2.3583$) și poziția diferită a României (dependență intermediară $m_M = 0.60$); (iv) formula ipoteza H1 testabilă pe datele INS SUT 2022.
\end{objectives}

\section{1.1 Problema în forma ei cea mai simplă}

Fie o economie închisă, pre-AI, cu un singur bun final. O singură firmă angajează $L_0 = 1$ unități de muncă la salariul $w_0 = 1$, obține profit $r_0 K_0 = (1-s)/s$ și produce ieșire $Y_0 = 1/s$, unde $s \in (0,1)$ este cota muncii în venitul total. Pentru SUA calibrăm $s = 0.60$; pentru UE27 (Franța--Germania ponderate) $s = 0.55$; pentru România $s = 0.48$ (date INS 2022).

Introducem acum AI. O proporție $\alpha \in [0,1]$ din forța de muncă este \textit{augmentată} de un sistem AI care are două caracteristici: (a) multiplică productivitatea muncii rămase cu un factor; (b) consumă în sine resurse operaționale pe care le descompunem în patru componente. Parametrii șocului sunt:

\begin{itemize}
\item $\alpha$ --- intensitatea adopției, $\alpha \in [0,1]$;
\item $\beta$ --- rata de \textit{reintegrare} (reinstatement) a muncii înlocuite în sarcini noi, $\beta \in [0,1)$;
\item $\gamma$ --- creșterea marginală a productivității brute atribuită AI;
\item $p_{AI}$ --- costul AI per unitate de muncă înlocuită.
\end{itemize}

Costul $p_{AI}$ nu este omogen. El se descompune într-un \textit{simplex} închis de patru canale:
$$\omega_L + \omega_K + m_M + m_D = 1, \qquad \omega_L, \omega_K, m_M, m_D \geq 0$$
unde $\omega_L$ este plata către muncă locală (ingineri AI, operatori, prompt engineers), $\omega_K$ este plata către capitalul local (servere pe teritoriul național, centre de date pe plan intern), $m_M$ este importul de servicii intermediare (cloud OpenAI/Anthropic/Google), iar $m_D$ este amortizarea capitalului străin încorporat în aceste servicii. Această descompunere este \textit{novă} în literatură și apare prima dată în Tornoreanu, Chiș și [Economist UVT] (2026).

\begin{intuitie}
Pentru SUA, calibrarea de referință estimează $(\omega_L, \omega_K, m_M, m_D) = (0.20, 0.35, 0.30, 0.15)$. Aproape jumătate din costul total al AI (35 cenți din dolar) se întoarce ca remunerație a capitalului intern: investiții în servere, cipuri, centre de date pe teritoriul SUA. Pentru România, estimarea noastră preliminară este $(0.12, 0.13, 0.60, 0.15)$: 60 de cenți din leul cheltuit pe un token GPT pleacă direct către cloud-ul extern ca intermediar, iar doar 13 cenți hrănesc capitalul autohton. Diferența nu este marginală --- este structurală, și e ceea ce face ca pragul paradoxului să arate radical diferit pentru România față de SUA.
\end{intuitie}

\section{1.2 Două praguri, nu unul}

Întrebarea fundamentală este: în ce condiții adopția AI \textit{reduce} consumul agregat, chiar și atunci când creșterea productivității $\gamma$ este pozitivă?

Răspunsul se formulează prin \textit{două} praguri independente, nu unul. Primul prag, $\gamma_{Y,N}$, delimitează regiunea unde produsul intern net crește. Al doilea prag, $\gamma_C$, delimitează regiunea unde consumul agregat (potențial) crește. Dacă $\gamma_{Y,N} < \gamma < \gamma_C$, suntem într-un \textit{paradox}: produsul crește dar consumul scade.

Formal (derivarea completă este în Anexa A și în pachetul de audit pentru Prof. Chiș):
$$\gamma_{Y,N} = (1-\beta) + m \cdot p_{AI}, \qquad \gamma_C = (1-\beta)\frac{c_\ell}{c_k} + \left[m - \omega_L \left(\frac{c_{AI}}{c_k} - 1\right)\right] p_{AI}$$

unde $c_\ell, c_{AI}, c_k$ sunt ratele marginale de consum (MPC) pentru veniturile din muncă existentă, muncă nouă în AI, și capital, respectiv. Pentru SUA calibrăm $(c_\ell, c_{AI}, c_k) = (0.55, 0.30, 0.12)$.

Lărgimea paradoxului este $\gamma_C - \gamma_{Y,N}$. Pentru calibrarea SUA, valorile sunt:
$$\gamma_{Y,N} = 0.925, \qquad \gamma_C = 3.2833, \qquad \text{lățimea paradoxului} = 2.3583$$

Această lărgime este considerabilă. Înseamnă că, pentru orice $\gamma$ în intervalul $(0.925, 3.2833)$ --- adică pentru aproape orice calibrare rezonabilă a productivității AI, dat fiind că nivelurile observate empiric sunt în jurul $\gamma = 1.0$ pentru SUA --- economia americană intră în regim de paradox.

\begin{atentie}
Lărgimea nu este o curiozitate teoretică. Ea spune că, dacă $\gamma$ se situează oriunde în fereastra paradoxului, o firmă care optimizează local (maximizează profit) va adopta AI, pentru că marginea de productivitate justifică costul. Agregatul consumului va scădea totuși, deoarece reducerea cotei muncii în venit ($h = \Pi_N/\bar Y_N$) redistribuie dinspre MPC-ul mare al lucrătorului către MPC-ul mic al capitalului. Rezultatul este \textit{coerent} cu decizia individuală a firmei, dar divergent la nivel macro.
\end{atentie}

\section{1.3 De ce România este diferită}

Calibrarea noastră preliminară pentru România dă:
$$\gamma_{Y,N}^{RO} = 1.0750, \qquad \gamma_{Y,G}^{RO} = 1.0000, \qquad \gamma_C^{RO} = 3.0950$$

Observația critică: $\gamma_{Y,G}^{RO} = 1.0000$ coincide cu valoarea observată empiric a lui $\gamma$. Aceasta plasează România \textit{sub} pragul $\gamma_{Y,N}^{RO}$, într-o regiune pe care o numim \textit{Joint Contraction} --- atât produsul intern net, cât și consumul se contractă simultan la adopție.

Pentru UE27, calibrarea dă rezultate similare: $\gamma_{Y,N}^{EU} = 1.0250$, $\gamma_{Y,G}^{EU} = 0.9500$, $\gamma_C^{EU} = 3.4208$. UE27 este chiar sub pragul net, dar conține țări heterogene (Germania sub, Franța aproximativ pe prag, Polonia sub). România este cea mai expusă din eșantionul nostru.

Cauza structurală este descompunerea simplexului. România are $m_M = 0.60$ (importul de cloud) vs. SUA $m_M = 0.30$. Mecanismul este direct: NX-ul (exporturile nete) scade cu $m_M \cdot p_{AI} \cdot N$ pentru fiecare unitate de muncă înlocuită. Pentru România, scurgerea externă pe cloud este dublă.

\begin{intuitie}
\textbf{Interpretarea instituțională.} În următorii 5 ani, politica publică românească pentru AI va trebui să țintească fie (a) reducerea $m_M$ prin construcție de infrastructură cloud internă (datacenters, suveranitate cibernetică), fie (b) creșterea $\beta$ prin reconversie profesională (sarcini noi ce absorb muncă înlocuită). Propoziția 3 din Anexa A arată că ambele reduc $\gamma_C$, dar prin canale diferite. Într-un dialog cu factorii de decizie, este util să poți numi aceste două canale și să cuantifici impactul marginal al fiecăruia pe lățimea paradoxului.
\end{intuitie}

\section{1.4 Ce facem în continuare}

Restul manualului construiește, capitol cu capitol, infrastructura matematică și empirică necesară pentru a calibra România riguros. Capitolul 2 așază fundamentele contabilității naționale sub standardul SNA 2025 (reviziuit recent pentru tratamentul datelor și al IA ca activ necorporal). Capitolul 3 derivează formal descompunerea $\omega_L + \omega_K + m_M + m_D = 1$ și pragurile asociate. Capitolul 4 închide modelul cu identitatea Bhaduri--Marglin pentru o economie \textit{deschisă} (tratament care este novă în literatura post-Keynesiană).

Capitolul 5 prezintă calibrările comparative US / UE27 / RO. Capitolul 6 descrie puntea empirică bi-canal (Canal A autonomous replacement / Canal B augmentation-driven consolidation). Capitolul 7 cuantifică politicile publice. Capitolul 8 schițează explicit agenda de coautorat pentru extracția FIGARO NACE-J63 pe România.

\section{1.5 Exerciții de verificare}

\begin{enumerate}
\item Calibrarea SUA dă $\gamma_{Y,N} = 0.925$ și $\gamma_C = 3.2833$. Dacă $\gamma$ empiric pentru SUA este $1.0$, în ce regiune se află economia? (Răspuns: în fereastra paradoxului, pentru că $0.925 < 1.0 < 3.2833$.)
\item Arătați că, în modelul nostru, $\partial\gamma_C / \partial p_{AI}$ pentru SUA este $+0.15$ (indiciu: aplicați definiția $\gamma_C$ din Secțiunea 1.2 și calibrarea $(\omega_L, c_{AI}, c_k, m) = (0.20, 0.30, 0.12, 0.45)$).
\item Dacă România reduce $m_M$ de la $0.60$ la $0.40$ prin construcție de datacenters interne (cu $d\omega_K = +0.20$), cum se modifică $\gamma_C$? Aplicați Propoziția 3.2 din Anexa A.
\end{enumerate}

\clearpage

\chapteropener{Capitolul 2}{2}{Fundamentele contabilității naționale sub SNA 2025}

\begin{objectives}
La sfârșitul acestui capitol vei putea: (i) distinge rolul produsului intern net vs. brut în prezența amortizării de capital străin; (ii) explica de ce amortizarea $m_D$ \textit{nu} intră în exporturi nete în noul standard SNA 2025; (iii) identifica cum AI (ca activ necorporal) este tratată în noile reguli; (iv) construi tabelul de închidere Bhaduri--Marglin pentru o economie deschisă.
\end{objectives}

\section{2.1 Revizuirea SNA 2025 --- ce s-a schimbat}

Sistemul de Conturi Naționale (System of National Accounts, SNA) a fost actualizat în 2025 cu cel mai important set de reviziuni de la SNA 2008 încoace. Trei schimbări sunt direct relevante pentru lucrarea noastră:

1. \textbf{Datele ca activ necorporal reproductibil.} Tratamentul anterior (SNA 2008) clasifica cheltuielile cu colectarea și procesarea datelor drept consum intermediar. SNA 2025 le promovează la \textit{active fixe necorporale}, pe aceeași linie cu software-ul propriu-dezvoltat. Pentru modelul nostru, aceasta înseamnă că o parte semnificativă din cheltuiala totală cu AI (training de modele, baze de date curate) se reflectă drept \textit{formare brută de capital fix} (GFCF), nu drept consum intermediar.

2. \textbf{Amortizarea capitalului străin încorporat în importuri.} O firmă românească care consumă GPT-4 API nu plătește doar pentru energia și munca umană folosite de OpenAI; plătește și pentru amortizarea GPU-urilor Nvidia. Această componentă, $m_D$ în notația noastră, este \textit{amortizare} pentru proprietarul extern al capitalului. În SNA 2025, acest flux nu este contabilizat ca export net al României --- este tratat ca transfer internațional de venit primar, care \textit{nu} intră în $NX$ al României.

3. \textbf{Factor cost vs. market price.} Pentru calibrarea elasticităților, lucrarea folosește exclusiv măsuri la factor cost. Taxele indirecte nete pe produse (TVA, accize) sunt excluse din cota muncii $s$. Pentru România, acest ajustament reduce $s$ de la $0.52$ (market price) la $0.48$ (factor cost, date Eurostat \texttt{nama\_10\_gdp}).

\begin{atentie}
\textbf{Punct critic pentru coautorul econometrist.} Dacă extragi date FIGARO pentru România, asigură-te că folosești matricea \texttt{T\_NFC} (Non-Financial Corporations, factor cost), nu \texttt{T\_FM} (final market price). Diferența de 4 puncte procentuale în $s$ se propagă neliniar în pragul $\gamma_{Y,N}$: pentru România, trecerea de la $s = 0.52$ la $s = 0.48$ modifică pragul cu aproximativ $+0.08$. Este o diferență suficient de mare pentru a inversa semnul regimului.
\end{atentie}

\section{2.2 Identitatea veniturilor post-AI}

Fie $N \equiv w_0 \alpha L_0 = \alpha$ volumul (în unități de salariu pre-AI) al muncii înlocuite. Veniturile distribuite în economie, pentru nivelul $\alpha$ al adopției, sunt:

$$W_{\text{use}}(\alpha) = 1 - \alpha(1 - \beta) \qquad \text{(munca rămasă în firmele care folosesc AI)}$$
$$W_{AI}(\alpha) = \omega_L p_{AI} \alpha \qquad \text{(munca nouă în sectorul AI local)}$$
$$\Pi_N(\alpha) = \frac{1-s}{s} + \alpha \big[\gamma - (\omega_L + m) p_{AI}\big] \qquad \text{(profitul net al firmei care folosește AI)}$$

Produsul intern net, în prețuri de bază, este
$$\bar Y_N(\alpha) = W_{\text{use}} + W_{AI} + \Pi_N = Y_0 + \alpha \big[\gamma - (1-\beta) - m p_{AI}\big]$$

Produsul intern brut (care include amortizarea capitalului străin încorporat) este
$$\bar Y_G(\alpha) = \bar Y_N(\alpha) + m_D p_{AI} \alpha$$

Diferența $\bar Y_G - \bar Y_N = m_D p_{AI} \alpha$ este amortizarea capitalului străin încorporat în importurile AI. Această mărime \textit{nu} este un venit disponibil pentru nicio entitate rezidentă; este o cheltuială economică reală, dar pentru un proprietar nerezident.

\begin{intuitie}
\textbf{De ce distincția contează operațional.} Când decidentul politic compară creșterea PIB-ului brut post-AI cu scăderea consumului, folosește frecvent $\bar Y_G$. Aceasta supraestimează capacitatea economiei de a susține un salariu real mai mare. Un indicator mai onest este $\bar Y_N$, care deduce automat tributul plătit către deținătorii externi de capital AI. Pentru România, cu $m_D = 0.15$ și $p_{AI} = 0.50$ la $\alpha = 0.20$, decalajul este $0.15 \cdot 0.50 \cdot 0.20 = 0.015$ puncte de PIB --- echivalent cu aproximativ 3 miliarde euro în 2026.
\end{intuitie}

\section{2.3 Închiderea prin cerere (Bhaduri--Marglin, 1990)}

Partea Keynesiană a modelului spune că nivelul activității economice $y^*$ nu este determinat de ofertă (nu suntem la Say), ci de cererea agregată. Identitatea de echilibru este:
$$y^* = C(y^*, h) + I(y^*, h) + G + NX$$

unde $C$ este consumul, $I$ investiția, $G$ cheltuiala publică (exogenă) și $NX$ exporturile nete. Cererea depinde de \textit{distribuția} venitului, sintetizată în cota profitului $h = \Pi_N / \bar Y_N$.

Noul pas pe care îl facem este să \textit{deschidem} economia. $NX_{AI} = -m_M \cdot p_{AI} \cdot N$ este negativ, pentru că firma care adoptă AI importă servicii cloud. Amortizarea $m_D$, cum am argumentat în 2.1, nu intră în $NX$ (SNA 2025 o clasifică drept transfer de venit primar, nu import de bunuri/servicii curente).

Închiderea linearizată este
$$y^*_{\text{open}}(\alpha) = \frac{A(\alpha)}{D(\alpha)}, \quad A(\alpha) = C_a + I_{a,0} + i_{AI} \alpha Y_0 + i_h \bar Y_N (h - h_0) - m_M p_{AI} \alpha$$
$$D(\alpha) = 1 - i_u - \bar c(\alpha)$$

unde $\bar c(\alpha) = J(\alpha) / \bar Y_N(\alpha)$ este MPC-ul ponderat pe trei surse (muncă existentă, muncă AI, capital), $i_u$ este sensibilitatea investiției la utilizarea capacității, $i_h$ este sensibilitatea investiției la cota profitului, și $i_{AI}$ este efectul adopției AI pe investiția autonomă.

Propoziția 2 (Anexa A) stabilește: dacă $i_u + c_\ell < 1$ (condiție suficientă \textit{globală}, satisfăcută în toate cele trei calibrări US/UE27/RO), atunci $D(\alpha) > 0$ pe întregul domeniu admisibil $\mathcal{A}_+$, și $y^*_{\text{open}}$ este unic și dinamic stabil.

\section{2.4 Calibrarea canonică pentru SUA}

Cu parametrii $(i_u, i_h, i_{AI}) = (0.10, 0.15, 0.08)$ și $C_a + I_{a,0}$ auto-calibrat astfel încât $y^*_{\text{open}}(0) = Y_0$ și $C^*(0)/Y_0 = 0.68$, calibrarea SUA la $\alpha = 0.20$ dă:
$$y^*_{\text{open}} = 1.588 \quad (-4.72\% \text{ vs. } y^*(0) = 1.667), \quad C^*_{\text{open}} = 1.047 \quad (-7.66\%)$$

Consumul scade mai mult decât produsul --- paradoxul operaționalizat. Lărgimea distincției consum-vs-produs se poate măsura direct din output-ul simulării.

\section{2.5 Exerciții}

\begin{enumerate}
\item Arătați că $y^*_{\text{open}} = C^* + I^* + NX^*$, unde fiecare componentă este definită prin forma funcțională din Secțiunea 2.3.
\item Pentru calibrarea SUA, verificați numeric că $0 < A(\alpha = 0.20) \leq D(\alpha = 0.20) \cdot \bar Y_N(\alpha = 0.20)$, condiția de fezabilitate economică din Propoziția 2(3).
\item Discutați: de ce SNA 2025 clasifică $m_D$ drept transfer de venit primar, nu drept import? Este această distincție robustă la utilizarea serviciilor cloud sub model de abonament lunar?
\end{enumerate}

\clearpage

\chapteropener{Capitolul 3}{3}{Descompunerea costului AI în trei canale}

\begin{objectives}
La sfârșitul acestui capitol vei putea: (i) deriva formula pragului $\gamma_C$ pornind de la identitatea veniturilor; (ii) interpreta elasticitatea $\partial\gamma_C / \partial p_{AI}$ ca o balansă între consumul intermediar și consumul salarial; (iii) demonstra dominanța canalului muncă vs. canalul capital în onshoring (Propoziția 3.2); (iv) aplica acest cadru pe o sarcină reală (exemplul firmei românești ce migrează de la GPT-4 extern la Llama auto-găzduit).
\end{objectives}

\section{3.1 De la simplex la praguri}

Reamintim simplexul costului AI: $\omega_L + \omega_K + m_M + m_D = 1$. Notăm $m \equiv m_M + m_D$ cota totală a importului (consum intermediar plus amortizare). Veniturile post-AI (Capitolul 2) implică:

$$J(\alpha) = c_\ell W_{\text{use}} + c_{AI} W_{AI} + c_k \Pi_N$$

Aceasta este cererea de consum \textit{potențial}, condiționată pe fiecare dolar de venit distribuit. Derivarea în raport cu $\alpha$ dă:
$$\frac{\partial J}{\partial \alpha} = -c_\ell (1-\beta) + c_{AI} \omega_L p_{AI} + c_k \big[\gamma - (\omega_L + m) p_{AI}\big]$$

Pragul $\gamma_C$ este valoarea lui $\gamma$ care anulează această derivată:
$$\gamma_C = (1-\beta) \frac{c_\ell}{c_k} + \left[m - \omega_L \left(\frac{c_{AI}}{c_k} - 1\right)\right] p_{AI}$$

\section{3.2 Interpretarea economică a celor doi termeni}

Prima componentă a lui $\gamma_C$ este $(1-\beta) c_\ell / c_k$. Acest termen captează pierderea de MPC asociată redistribuției dinspre muncă (cu MPC $c_\ell = 0.55$) către capital (cu MPC $c_k = 0.12$). Multiplicatorul $c_\ell / c_k = 4.58$ amplifică semnificativ costul fiecărei unități de muncă deplasate care nu este reintegrată prin $\beta$.

A doua componentă, $[m - \omega_L (c_{AI}/c_k - 1)] p_{AI}$, este un \textit{termen de recuperare parțială}. Fiecare dolar plătit AI-ului se divide. O parte, $\omega_L$, se întoarce ca salariu în sectorul AI local (cu MPC $c_{AI} = 0.30$). Dacă $c_{AI} > c_k$, aceasta parțial compensează pierderea prin redistribuție. Diferența $c_{AI}/c_k - 1 = 1.5$ pentru SUA măsoară această compensare per dolar.

Partea $m p_{AI}$ este scurgerea totală către străinătate, care nu este compensată de nicio sursă internă.

\begin{intuitie}
\textbf{Un exemplu numeric concret.} O firmă românească de software plătește \$10 pentru o oră de muncă unui dezvoltator junior ($c_\ell = 0.60$ pentru România). Decide să înlocuiască 20\% din sarcinile acestui dezvoltator cu GPT-4 ($\alpha = 0.20, p_{AI} = 0.50$, deci cheltuiala de AI este \$0.10). Din cei 10 cenți: 1.2 cenți salariul unui prompt engineer bucureștean ($\omega_L = 0.12$), 1.3 cenți amortizarea GPU-urilor firmei locale ($\omega_K = 0.13$), 6 cenți factura lunară OpenAI ($m_M = 0.60$), 1.5 cenți amortizarea GPU-urilor Nvidia încorporate în serviciul OpenAI ($m_D = 0.15$). Doar 1.2 cenți se întorc ca salariu în economia românească --- diferența de 7.5 cenți (60 + 15 = 75\% din cheltuiala de AI) este o scurgere completă.
\end{intuitie}

\section{3.3 Dominanța onshoring-ului de muncă (Propoziția 3.2)}

Presupunem acum că factorul de decizie vrea să reducă dependența externă (onshoring). Fie o deplasare marginală $dm = -d\omega_L$ (reducerea importului compensată prin creșterea remunerării muncii locale), și respectiv $dm = -d\omega_K$ (reducerea importului compensată prin creșterea remunerării capitalului local).

Propoziția 3.2 (demonstrată în Anexa A) stabilește:
$$\frac{d\gamma_C}{d\omega_L}\bigg|_{dm = -d\omega_L} = -\frac{c_{AI}}{c_k} p_{AI}, \qquad \frac{d\gamma_C}{d\omega_K}\bigg|_{dm = -d\omega_K} = -p_{AI}$$

Ratioul este $c_{AI}/c_k > 1$. Onshoring-ul prin creșterea muncii locale este \textit{mai eficient} decât onshoring-ul prin creșterea capitalului local, cu un factor exact egal cu $c_{AI}/c_k$. Pentru SUA, acesta este $2.5$; pentru România, $2.33$.

\begin{atentie}
\textbf{Implicație de politică publică.} Programele de subvenționare a datacenters interne (ex. Google în Cluj, Microsoft în București) sunt mai puțin eficiente, în termeni de reducere a riscului paradoxului, decât programele de reconversie profesională pentru inginerie AI aplicată. Cuantificarea exactă a acestui raport pentru România este o întrebare empirică deschisă, dezvoltată în Capitolul 7.
\end{atentie}

\section{3.4 Elasticitatea \texorpdfstring{$\partial\gamma_C / \partial p_{AI}$}{dgamma\_C/dp\_AI}}

Propoziția 3.1 dă:
$$\frac{\partial \gamma_C}{\partial p_{AI}} = m - \omega_L \left(\frac{c_{AI}}{c_k} - 1\right)$$

Semnul este pozitiv atunci când $m > \omega_L (c_{AI}/c_k - 1)$. Pentru SUA, $0.45 > 0.20 \cdot 1.5 = 0.30$, iar elasticitatea este $+0.15$. Pentru UE27, $0.65 > 0.15 \cdot 1.5 = 0.225$, iar elasticitatea este $+0.425$. Pentru România, $0.75 > 0.12 \cdot 1.33 = 0.16$, iar elasticitatea este $+0.59$.

\textbf{Interpretare.} O creștere a $p_{AI}$ (de exemplu, prin taxare globală a serviciilor cloud) \textit{crește} pragul $\gamma_C$. Pentru România, elasticitatea $+0.59$ înseamnă că o taxă care dublează $p_{AI}$ (ex. de la $0.50$ la $1.00$) ar ridica $\gamma_C$ cu $0.295$, extinzând lărgimea paradoxului.

Aceasta este contra-intuitivă. Taxele pe AI, în acest model, \textit{nu} protejează consumul agregat --- ele îl expun suplimentar, deoarece amplifică scurgerea pe canalul $m$.

\section{3.5 Exerciții}

\begin{enumerate}
\item Verificați calibrarea: pentru SUA cu $(\omega_L, c_{AI}, c_k, m) = (0.20, 0.30, 0.12, 0.45)$, calculați $\partial\gamma_C / \partial p_{AI}$ pas cu pas.
\item Comparați eficiența onshoring-ului muncă vs. capital pentru UE27 (cu $c_{AI}/c_k = 2.5$). Ce implicație are asta pentru politica Comisiei Europene de AI Act?
\item Discutați: dacă România ar reduce $m_M$ de la $0.60$ la $0.40$ prin construcție de infrastructură cloud suverană, cum s-ar modifica $\gamma_C$? Ce presupuneri asupra $\omega_K$ este rezonabilă?
\end{enumerate}

\clearpage

\chapteropener{Capitolul 4}{4}{Bhaduri-Marglin într-o economie deschisă}

\begin{objectives}
La sfârșitul acestui capitol vei putea: (i) distinge între cererea de consum potențial $J(\alpha)$ și cererea realizată $C^*_{\text{open}}(\alpha)$; (ii) calcula semnul derivatei $\partial y^*_{\text{open}} / \partial m_M$ folosind regula lui quotient (Propoziția 4); (iii) interpreta regimurile wage-led vs. profit-led în contextul șocului AI; (iv) folosi tabelul de calibrare pentru a identifica în ce regim se află o economie dată.
\end{objectives}

\section{4.1 Consum potențial vs. consum realizat}

$J(\alpha)$ este cererea de consum \textit{potențial}, calculată prin aplicarea MPC-urilor pe veniturile distribuite. Dar nivelul activității $y^*$ poate să nu coincidă cu $\bar Y_N$: dacă $y^* < \bar Y_N$, există capacitate neutilizată, iar consumul realizat ajustează la $y^*$.

$$C^*_{\text{open}}(\alpha) = C_a + \bar c(\alpha) \cdot y^*_{\text{open}}(\alpha)$$

iar diferența de consum post-AI vs. pre-AI este:
$$\Delta C^*_{\text{open}} = \Delta J + \bar c(\alpha) \cdot \big[y^*_{\text{open}}(\alpha) - \bar Y_N(\alpha)\big]$$

Primul termen este efectul \textit{compozițional} (redistribuție de MPC). Al doilea este efectul \textit{keynesian} (capacitate neutilizată).

Pentru SUA la $\alpha = 0.20$: $\Delta J = -0.069$ și $\bar c(\alpha) [y^*_{\text{open}} - \bar Y_N] = -0.028$. Efectul compozițional domină, dar efectul keynesian este substantial --- aproximativ 29\% din contracția totală.

\section{4.2 Propoziția 4 --- monotonia exactă a onshoring-ului}

Fie o deplasare infinitezimală $dm_M = -d\omega_K$ (reducerea importului pe cont intermediar, compensată prin creșterea capitalului local). Propoziția 4 stabilește forma \textit{exactă} a derivatei efectului total:

$$\frac{\partial y^*_{\text{open}}}{\partial m_M} = -\frac{\alpha p_{AI}}{D(\alpha)} \big[1 + i_h s - u(\alpha)(\bar c(\alpha) - c_k)\big]$$

unde $u(\alpha) = y^*_{\text{open}} / \bar Y_N$ este rata de utilizare a capacității. Semnul este \textit{negativ} atât timp cât $i_h s + 1 > u(\alpha) (\bar c - c_k)$. Dar $\bar c - c_k \leq c_\ell - c_k < 1$ și $u \leq 1$, deci termenul paranteză este strict pozitiv și derivata strict negativă.

\textbf{Numeric, pentru calibrările noastre:}
$$\left.\frac{\partial y^*_{\text{open}}}{\partial m_M}\right|_{US} = -0.158, \quad \left.\frac{\partial y^*_{\text{open}}}{\partial m_M}\right|_{EU27} = -0.155, \quad \left.\frac{\partial y^*_{\text{open}}}{\partial m_M}\right|_{RO} = -0.159$$

Toate strict negative. Reducerea $m_M$ crește $y^*_{\text{open}}$ --- onshoring-ul este un instrument universal de expansiune a cererii agregate în acest cadru.

\section{4.3 Wage-led vs. profit-led}

Modelul clasic Bhaduri--Marglin permite două regime:
\begin{itemize}
\item \textbf{Wage-led:} o creștere a cotei profitului $h$ \textit{scade} $y^*$. Investiția nu reacționează suficient de puternic la profit pentru a compensa scăderea consumului.
\item \textbf{Profit-led:} o creștere a $h$ \textit{crește} $y^*$. Investiția este dominantă.
\end{itemize}

Condiția formală este $\partial y^* / \partial h$. Pentru calibrările noastre, cu $i_h = 0.15$ și MPC-uri asumate, SUA, UE27 și România sunt toate \textit{wage-led}. Aceasta este consistentă cu literatura empirică post-Keynesiană (Onaran \& Stockhammer, 2005; Stockhammer \& Lavoie, 2012) pentru economiile dezvoltate.

Implicația: redistribuția dinspre muncă (cu MPC mare) către capital (cu MPC mic) --- exact ceea ce face adopția AI --- este contraproductivă în termeni de agregat.

\begin{intuitie}
\textbf{De ce regimul wage-led este \textit{rău} pentru România în cazul AI.} Dacă economia este wage-led și AI redistribuie spre capital, cererea scade. Dacă politica publică încearcă să contracareze subvenționând capitalul (datacenters, taxe mai mici pe profit), adâncește problema. Reparaturile potrivite sunt: (a) menținerea salariului real prin $\beta$ (reconversie) și (b) reducerea $m_M$ (onshoring de intermediari). Ambele acționează \textit{direct} pe compoziția cererii, nu pe partea de ofertă.
\end{intuitie}

\section{4.4 Stabilitatea dinamică}

Propoziția 2 asigură că $y^*_{\text{open}}$ este un atractor global pentru dinamica $\dot y = \kappa(A - D y)$ cu $\kappa > 0$. Rata de convergență este $\kappa D(\alpha)$. Pentru calibrarea SUA cu $\kappa = 1$ și $D(0.20) = 0.558$, timpul de ajustare la 95\% este aproximativ $-\ln(0.05) / D = 5.37$ perioade. Dacă fiecare perioadă este un trimestru, convergența durează aproape 16 luni.

Aceasta este o avertizare pentru calibrarea empirică: dinamica tranziției nu este instantanee. Datele observate pe trimestrul $t$ reflectă adoptarea cumulată $\alpha_t$ plus un decalaj de ajustare keynesiană care poate acoperi 4-6 trimestre.

\section{4.5 Exerciții}

\begin{enumerate}
\item Verificați numeric $\partial y^*_{\text{open}} / \partial m_M = -0.158$ pentru SUA aplicând Propoziția 4 cu $u(\alpha=0.20) = 0.944$.
\item Pentru România, cu $(i_h, s, \bar c, c_k, u) = (0.15, 0.48, 0.386, 0.15, 0.924)$, arătați că $i_h s + 1 - u(\bar c - c_k) = 1 + 0.072 - 0.924 \cdot 0.236 = 0.854 > 0$.
\item Discutați condițiile sub care economia românească ar deveni \textit{profit-led}. Este realistă această tranziție pe orizontul 2026-2030?
\end{enumerate}

\clearpage

\chapteropener{Capitolul 5}{5}{Calibrarea comparativă: SUA, UE27, România}

\begin{objectives}
La sfârșitul acestui capitol vei putea: (i) folosi tabelul de calibrare pentru a localiza o economie în spațiul regimurilor; (ii) distinge între calibrarea \textit{macro} (bazată pe cote agregate) și cea \textit{derived from NACE} (I/O-dezagregată); (iii) identifica sursele de divergență între cele două metode pentru România; (iv) formula o strategie de reconciliere.
\end{objectives}

\section{5.1 Tabelul canonic}

Tabelul de calibrare din Capitolul 4 al lucrării principale (reprodus mai jos) sintetizează cele trei economii:

\begin{center}
\begin{tabular}{lccc}
\toprule
 & \textbf{SUA} & \textbf{UE27} & \textbf{România} \\
\midrule
Cota muncii $s$ (factor cost) & 0.60 & 0.55 & 0.48 \\
$\omega_L$ (muncă locală AI) & 0.20 & 0.15 & 0.12 \\
$\omega_K$ (capital local AI) & 0.35 & 0.20 & 0.13 \\
$m_M$ (import cloud) & 0.30 & 0.50 & 0.60 \\
$m_D$ (amortizare străină) & 0.15 & 0.15 & 0.15 \\
MPC muncă $c_\ell$ & 0.55 & 0.55 & 0.60 \\
MPC muncă AI $c_{AI}$ & 0.30 & 0.30 & 0.35 \\
MPC capital $c_k$ & 0.12 & 0.12 & 0.15 \\
\midrule
$\gamma_{Y,N}$ & 0.9250 & 1.0250 & 1.0750 \\
$\gamma_{Y,G}$ & 0.8500 & 0.9500 & 1.0000 \\
$\gamma_C$ & 3.2833 & 3.4208 & 3.0950 \\
Lățime paradox & 2.3583 & 2.3958 & 2.0200 \\
$\partial\gamma_C/\partial p_{AI}$ & +0.1500 & +0.4250 & +0.5900 \\
\midrule
Regim la $\gamma=1$ & \textbf{Paradox} & \textbf{Contracție} & \textbf{Joint Contraction} \\
\bottomrule
\end{tabular}
\end{center}

\section{5.2 Interpretarea celor trei poziții}

\textbf{SUA.} La $\gamma = 1$, SUA se află \textit{deasupra} pragului $\gamma_{Y,N} = 0.925$ dar \textit{sub} pragul $\gamma_C = 3.2833$. Economia este în \textbf{Paradox}: produsul crește, consumul scade. Lățimea $2.3583$ oferă spațiu amplu pentru intervenții de politică (vezi Capitolul 7).

\textbf{UE27.} La $\gamma = 1$, UE27 este \textit{sub} pragul net ($1.0 < 1.0250$), deci atât produsul net cât și consumul se contractă. Produsul brut (cu amortizare) este marginal pozitiv ($\gamma_{Y,G} = 0.95$), creând iluzia unei creșteri în raportările media.

\textbf{România.} Cazul cel mai sever. $\gamma_{Y,G}^{RO} = 1.000$ coincide cu $\gamma$ observat empiric. Nu există nicio marjă de siguranță. Orice șoc negativ marginal (reducere a $\gamma$ cu $\epsilon$) plasează economia în contracție brutală.

\begin{atentie}
\textbf{Robustețea calibrării.} Numerele de mai sus se bazează pe cote structurale empirice (Eurostat \texttt{nama\_10\_gdp} pentru $s$, estimări literatură pentru simplexul $\omega$). Pentru coautorul econometrist: refacerea calibrării cu matricea FIGARO T\_NFC NACE-J63 pentru 2022 este aproape sigur să deplaseze cel puțin $\omega_K^{RO}$ cu 2-4 puncte procentuale. Această recalibrare este Prioritate \#1 în agenda WP1 (vezi Capitolul 8).
\end{atentie}

\section{5.3 De ce diverge \texorpdfstring{$\omega_L$}{omega\_L} derivat din NACE de \texorpdfstring{$\omega_L$}{omega\_L} macro}

Codul de extracție \texttt{src/figaro\_extraction.py} construiește $\omega_L$ pornind de la contribuția NACE-J63 (servicii informatice, programare, cloud) în vectorul de inputuri al sectorului beneficiar. Valoarea obținută este în jur de $0.33$ pentru SUA --- semnificativ mai mare decât $\omega_L = 0.20$ din calibrarea macro.

De ce? Două motive:

1. \textbf{Ponderare vs. compoziție.} Macro-$\omega_L$ este un \textit{weight} pe cheltuiala totală AI. NACE-$\omega_L$ este un \textit{share} al input-ului J63 în costul total al sectorului beneficiar, inclusiv munca umană complementară. Primul izolează costul operațional al AI; al doilea îl combină cu toată munca umană din echipa AI.

2. \textbf{Granularitate.} Macro-$\omega_L$ se referă specific la ingineri AI care operează modele. NACE-$\omega_L$ include orice serviciu J63 (inclusiv consultanță IT clasică, nelegată de AI).

Reconcilierea celor două metode este una dintre contribuțiile deschise în WP1 (Capitolul 8).

\section{5.4 Exerciții}

\begin{enumerate}
\item Pornind de la tabelul canonic, arătați că lărgimea paradoxului pentru România ($2.0200$) este mai \textit{mică} decât pentru SUA ($2.3583$) --- ceea ce înseamnă că fereastra de intervenție este mai îngustă. Discutați implicațiile.
\item Verificați că, pentru UE27, $\partial\gamma_C / \partial p_{AI} = +0.425 = 0.65 - 0.15 \cdot 1.5$. De ce este elasticitatea UE27 intermediară între SUA și România?
\item Pentru România, dacă $\omega_K$ se recalibrează la $0.18$ (cu $m_M$ reducându-se corespunzător la $0.55$), cum se modifică $\gamma_C$ și regimul?
\end{enumerate}

\clearpage

\chapteropener{Capitolul 6}{6}{Puntea empirică: două canale distincte}

\begin{objectives}
La sfârșitul acestui capitol vei putea: (i) distinge formal Canal A (autonomous replacement) de Canal B (augmentation-driven consolidation); (ii) înțelege de ce estimările microeconomice recente (Cui 2025, Dell'Acqua 2026) nu se traduc direct într-o estimare a $\gamma$; (iii) formula o strategie de identificare empirică pentru România; (iv) identifica sursele primare de date (CNP, INS, ANOFM) necesare.
\end{objectives}

\section{6.1 Problema identificării}

Literatura microeconomică recentă oferă două tipuri de estimări:
\begin{itemize}
\item \textbf{Speedup factor (Cui et al., 2025):} pentru cele 26.08\% dintre sarcinile cognitive expuse, AI aduce o accelerare medie de factor 1.26 (eroare standard 10.3 puncte procentuale).
\item \textbf{Jagged frontier (Dell'Acqua et al., 2026):} pentru sarcini complexe neomogene, reducerea timpului este de 19 puncte procentuale, dar cu heterogenitate ridicată --- unele sarcini accelerează, altele decelerează.
\end{itemize}

Niciuna dintre aceste estimări nu se mapează direct pe parametrul $\gamma$ din modelul nostru. Motivul: ele măsoară productivitatea \textit{per sarcină}, nu \textit{per unitate de muncă înlocuită}. Pentru a trece de la micro la $\gamma$, avem nevoie de un \textit{weight structural} pe sarcini.

\section{6.2 Canal A --- înlocuire autonomă}

Fie $q$ fracțiunea muncii care este \textit{complet} înlocuită de AI (sarcini de rutină ce nu necesită supraveghere umană). Pentru acest canal, $\gamma_A = q \cdot 1.0$: productivitatea rămâne egală cu cea a muncii înlocuite (prin construcție, dacă AI nu adaugă valoare peste munca înlocuită, firma nu ar adopta-o; de aceea $\gamma_A$ este o \textit{limită inferioară}, nu o estimare punct).

Estimările literaturii (Noy \& Zhang, 2023; Peng et al., 2023) sugerează $q \in [0.08, 0.15]$ pentru profesiile de birou în SUA. Pentru România, dată fiind compoziția ocupațională mai concentrată în servicii de call center și outsourcing IT, estimările preliminare ale noastre sunt $q^{RO} \in [0.12, 0.20]$ (surse: Mintor 2024, ANOFM 2025).

\section{6.3 Canal B --- consolidare augmentare-driven}

Al doilea canal nu înlocuiește muncă; o \textit{consolidează}. Fie $S$ speedup-ul mediu per sarcină augmentată. O echipă pre-AI de 10 oameni devine, cu aceeași producție, o echipă de $10/S$. Reducerea de muncă este $\alpha_B = 1 - 1/S$, iar productivitatea equivalentă este $\gamma_B = 1$ (prin construcție de fixed-output).

Pentru Cui 2025 cu $S = 1.26$, $\alpha_B = 0.206$. Pentru Dell'Acqua 2026 cu reducere timp 19\%, $S_{eq} = 1 / (1 - 0.19) = 1.235$, deci $\alpha_B = 0.19$.

\begin{intuitie}
\textbf{De ce este critică distincția.} Canal A și Canal B au aceleași consecințe macro (reducere a muncii), dar \textit{implicații diferite pentru politica publică}. Canal A este reversibil prin $\beta$ (reconversia către sarcini nerobotizate). Canal B este mai dificil de inversat: echipa a fost deja consolidată, iar reintegrarea cere expansiunea agregată a cererii, nu doar formare profesională.
\end{intuitie}

\section{6.4 Testul de falsificare}

Propoziția 1 stabilește că \textit{paradoxul strict invers} (produs scade și consum crește) este imposibil. Falsificarea empirică a modelului cere \textit{joint} îndeplinirea a două condiții:
$$\text{(a)} \quad c_\ell / c_k \lesssim 1.25, \qquad \text{sau} \qquad \text{(b)} \quad \beta \geq 0.78$$

Niciuna nu este plauzibilă empiric: $c_\ell / c_k = 4.58$ pentru SUA, iar rata de reintegrare observată istoric (Autor \& Salomons, 2018) este $\beta \in [0.10, 0.30]$. Modelul este \textit{robust}, dar testul formal al robusteții este un exercițiu econometric substantial.

\section{6.5 Deschidere empirică pentru România}

\begin{quote}
\textit{Deschidere empirică.} Agenda noastră pentru România, pe orizontul 2027-2028, este triplă:
\begin{enumerate}
\item \textbf{Calibrarea $q^{RO}$ și $\alpha_B^{RO}$} prin micro-studii pe un eșantion de 200 firme de outsourcing IT din Timișoara / București / Cluj (parteneriat cu ANIS --- Asociația Patronală a Industriei de Software și Servicii).
\item \textbf{Extracția $\omega_L^{RO}$, $\omega_K^{RO}$ din FIGARO 2022} pentru NACE-J63, reconciliat cu INS SUT 2022. Aceasta este contribuția deschisă în WP1.
\item \textbf{Identificarea $\beta^{RO}$} prin follow-up longitudinal la 24 luni, folosind date ANOFM pentru fluxul ocupațional și INS \texttt{lmps} pentru profile de reconversie.
\end{enumerate}
\end{quote}

\section{6.6 Exerciții}

\begin{enumerate}
\item Pentru Cui 2025 cu $S = 1.26$ și SE $= 0.103$, construiți un interval de încredere 95\% pentru $\alpha_B$.
\item Dacă România are $q^{RO} = 0.15$ și $\alpha_B^{RO} = 0.19$, care este adopția totală $\alpha^{RO}$? (Indiciu: sunt canale separate, nu cumulative pe aceeași persoană.)
\item Discutați: ce surse de date ar fi necesare pentru a identifica \textit{separat} $\beta^{RO}$ pentru Canal A vs. Canal B?
\end{enumerate}

\clearpage

\chapteropener{Capitolul 7}{7}{Politici publice --- cuantificare}

\begin{objectives}
La sfârșitul acestui capitol vei putea: (i) clasa cele patru categorii de intervenție pe criteriul lor de pârghie primară; (ii) ordona eficiența lor pentru România; (iii) identifica compromisurile buget-eficiență.
\end{objectives}

\section{7.1 Patru categorii de politici}

\begin{enumerate}
\item \textbf{Reintegrare (reinstatement).} Programe de reconversie profesională care cresc $\beta$. Mecanism: reduc efectul direct al termenului $(1-\beta) c_\ell / c_k$ în $\gamma_C$.
\item \textbf{Onshoring intermediar.} Investiții în infrastructură cloud internă (datacenters suverane). Mecanism: reduc $m_M$ (Propoziția 4), direct pe $y^*_{\text{open}}$.
\item \textbf{Onshoring capital.} Subvenții pentru fabricarea de cipuri interne (CHIPS Act US). Mecanism: cresc $\omega_K$, cu compensație prin $m_M \downarrow$. Eficacitate relativă vs. onshoring de muncă: $c_k / c_{AI} < 1$ (dominată).
\item \textbf{Venit de bază universal (UBI).} Transfer direct care crește $c_k$ efectiv (căci o parte din venitul capital se redirecționează către consumatori cu MPC mare). Mecanism: schimbă ponderea compoziției.
\end{enumerate}

\section{7.2 Ordinarea pentru România}

Propoziția 3.2 din Capitolul 3 stabilește dominanța canalului muncă vs. canal capital, cu factor $c_{AI}/c_k = 2.33$ pentru România. Prin urmare, pentru România, ordinea de eficiență (per unitate de buget) este:

$$\text{Reintegrare} \quad > \quad \text{Onshoring muncă} \quad > \quad \text{Onshoring capital} \quad > \quad \text{UBI}$$

UBI este în ultima poziție pentru că acționează \textit{după} redistribuția AI --- nu previne contracția cererii, doar o compensează parțial post-factum. Reintegrarea, în contrast, previne însăși redistribuția.

\begin{atentie}
Ordinea de mai sus este pentru criteriul \textit{lățimii paradoxului}. Alte criterii (echitate, viteză de implementare) pot da ordine diferite. UBI, de exemplu, se poate implementa în 6-12 luni; reconversia profesională cere 3-5 ani. Decidentul politic trebuie să optimizeze multi-criterial.
\end{atentie}

\section{7.3 Cuantificarea CHIPS Act (SUA)}

CHIPS and Science Act 2022 alocă \$52 miliarde pentru producția internă de cipuri. În termenii modelului nostru, aceasta este un transfer de la $m_M$ către $\omega_K$ pe orizontul 2024-2030. Calibrarea noastră estimează un multiplicator fiscal (impact pe PIB) de $g_{CHIPS} \in [3.0, 3.2]$ pentru calibrarea SUA canonică.

Pentru România (în ipoteza unui CHIPS Act românesc de \euro 5 mld pe 5 ani), multiplicatorul estimat este mai mic, în jur de $2.1$, din cauza $m_M$ structural mai mare (scurgerea pe import este mai mare pentru fiecare euro cheltuit).

\section{7.4 Exerciții}

\begin{enumerate}
\item Pentru România, dacă guvernul investește 1 miliard euro în reconversie (cu impact estimat $\Delta\beta = +0.15$), cât se reduce $\gamma_C$?
\item Comparați eficiența CHIPS Act pentru SUA vs. UE27. De ce multiplicatorul este diferit?
\item Discutați: ce argumente ar susține prioritizarea UBI peste reintegrare pe baze non-eficientă (echitate, drepturi civile)?
\end{enumerate}

\clearpage

\chapteropener{Capitolul 8}{8}{Oportunități de coautorat FEAA-UVT --- WP1}

\begin{objectives}
Acest capitol prezintă explicit volumul și compensația pentru contribuția coautorului econometrist FEAA-UVT. Scop: oferi o imagine clară a ceea ce îți propunem, înainte de prima conversație directă.
\end{objectives}

\section{8.1 Volum estimat și livrabile}

Contribuția coautorului se structurează în jurul unui pachet de lucru WP1 cu trei livrabile distincte, totalizând aproximativ 160 de ore de muncă efectivă pe un orizont de 8 săptămâni (februarie--martie 2027):

\begin{itemize}
\item \textbf{WP1.a (60 ore):} Extracția NACE-J63 din Eurostat FIGARO 2022 pentru România și reconcilierea cu INS SUT 2022. Produs: un fișier Python \texttt{src/figaro\_extraction\_ro.py} testabil, un tabel de calibrare (matricea $(\omega_L, \omega_K, m_M, m_D)^{RO}$) și o notă tehnică de 4-6 pagini.
\item \textbf{WP1.b (50 ore):} Interpretarea instituțională a decalajului $m_M = 0.60$ pentru România --- identificarea celor 10 mari consumatori de cloud importat, structura contractelor, dependențe strategice. Sursa: interviuri scurte cu 15-20 firme + analiză de documente publice (ONRC, bursă).
\item \textbf{WP1.c (50 ore):} Secțiunea empirică (Capitolul 5 al lucrării principale) --- redactare integrată cu echipa, cu focus pe interpretarea calibrării RO și pe implicațiile de politică publică pentru Guvern / Comisia Europeană.
\end{itemize}

\section{8.2 Pipeline-ul reproductibil}

Toate numerele canonice folosite în manual sunt generate automat printr-un pipeline Jinja2 + pytest care elimină derivul între cod și text. Fluxul este:

\begin{enumerate}
\item \texttt{python3 src/export\_metrics.py} --- generează \texttt{metrics.json} din primitive;
\item \texttt{python3 src/plots\_v2.py} --- regenerează 6 figuri (Okabe-Ito colorblind-safe, STIX Two fonts);
\item \texttt{python3 src/render\_docs.py} --- randează templatele \texttt{.md.j2} în markdown cu valori injectate din JSON;
\item \texttt{pandoc *.md -o *.pdf --pdf-engine=xelatex} --- compilează la PDF;
\item \texttt{python3 -m pytest tests/ -q} --- rulează 272+ teste de consistență (analitic vs. finite-diff, derivare vs. prose, PDF gold-file).
\end{enumerate}

Pentru coautorul econometrist: contribuția ta va fi integrată în același pipeline. Codul de extracție FIGARO va fi \texttt{src/figaro\_extraction\_ro.py}, testat cu \texttt{tests/test\_figaro\_ro.py}, iar rezultatele vor alimenta \texttt{metrics.json} prin structura \texttt{cross\_country\_IO}. Zero manipulare manuală a numerelor.

\section{8.3 Atribuire și poziționare pe lucrare}

Pentru lucrarea țintită la \textit{Review of Keynesian Economics} (decizie editorială așteptată pentru mai 2027), ordinea coautorilor este:

\begin{enumerate}
\item \textbf{Virgil Tornoreanu} (first author, corresponding) --- cercetător independent, Timișoara.
\item \textbf{Prof. dr. Mihai Chiș} (second author) --- Facultatea de Informatică UVT, coordonator Olimpiada Internațională de Matematică; contribuție: derivarea și verificarea propozițiilor matematice.
\item \textbf{[Economist UVT]} (third author) --- Facultatea de Economie și de Administrare a Afacerilor UVT; contribuție: WP1.a--c de mai sus.
\end{enumerate}

Pentru manualul pedagogic de față (destinat publicării separate în rețeaua academică românească pe parcursul 2027), ordinea este identică, iar partajarea redevențelor urmează regulile standard CMM (Romanian Mathematical Society).

\section{8.4 FIGURI DE INTEGRARE --- sarcină de evaluare}

Ca parte a dialogului inițial, îți propunem o sarcină de evaluare scurtă (estimată 4-8 ore), care are două roluri: (a) să te familiarizezi cu pipeline-ul nostru; (b) să ne ajute pe toți trei să calibrăm compatibilitatea de stil de lucru înainte de a formaliza angajamentul WP1.

\begin{quote}
\textbf{Sarcina FIGARO (candidate task).}

\noindent\textit{Context.} Fișierul \texttt{src/figaro\_extraction.py} conține în prezent o extracție preliminară pentru US și EU27 bazată pe estimări literatură. Pentru România, structura este populată cu valori provizorii $(\omega_L, \omega_K, m_M, m_D)^{RO} = (0.12, 0.13, 0.60, 0.15)$ care necesită validare pe baza FIGARO 2022.

\noindent\textit{Cerinta.} Download FIGARO \texttt{naio\_10\_fcp} pentru 2022, sector J63 (servicii IT), pentru România. Extrage matricea de input și calculează cele patru cote $(\omega_L^{RO}, \omega_K^{RO}, m_M^{RO}, m_D^{RO})$ astfel încât suma lor să fie exact 1. Compară cu valorile provizorii. Discută diferențele în 1-2 paragrafe.

\noindent\textit{Livrabil.} Un notebook Jupyter (\texttt{figaro\_ro\_candidate.ipynb}) sau un script Python (\texttt{figaro\_ro\_candidate.py}) de aproximativ 100-150 linii, însoțit de o notă tehnică de maxim o pagină. Poți trimite rezultatul la \texttt{virgil@tornoreanu.ro} cu o copie la profesorul Chiș.
\end{quote}

\section{8.5 Contact}

Pentru întrebări despre pachet, calibrare sau pipeline:

\begin{itemize}
\item \textbf{Virgil Tornoreanu} --- \texttt{virgil@tornoreanu.ro} (coordinare principală);
\item \textbf{Prof. dr. Mihai Chiș} --- UVT, Facultatea de Informatică (coordonat prin Virgil în această etapă).
\end{itemize}

Preferăm o primă conversație față în față la Facultatea de Economie UVT (campus Timișoara, sala a cadrului didactic al tău). Alocare estimată: 60 minute, agenda: (i) prezentarea lucrării și a WP1, (ii) discuția sarcinii FIGARO, (iii) întrebări. Dacă agenda ta îți permite, propun intervalul 8-15 ianuarie 2027. Pentru programare, scrie-mi direct.

\clearpage

\chapteropener{Capitolul 9}{9}{Productivitatea AI endogenă și pragul $\beta_{\text{safe}}$ de reintegrare}

\begin{objectives}
Până la finalul capitolului vei:
\begin{itemize}
\item înțelege de ce productivitatea AI nu e un scalar fix $\gamma$, ci o funcție $\gamma(\alpha)$ descrescătoare în rata de adopție;
\item distinge între cele trei praguri sociale și private de adopție ($\alpha_J^*$, $\alpha^*$, $\alpha_{\text{firm}}$) și putea citi \textit{gap-ul de eșec de piață} $\alpha_{\text{firm}} - \alpha^*$;
\item explica de ce, pentru economii dependente de cloud importat (SUA, UE27, România), optimul social de adopție AI este practic zero sub calibrările empirice actuale;
\item argumenta de ce politica $\beta$ (reintegrarea muncii) are un rol pivot pentru deschiderea unei ferestre sigure de adopție (pragul $\beta_{\text{safe}}$).
\end{itemize}
\end{objectives}

\section{9.1 De ce gamma nu e un scalar fix}

Capitolele 1--8 au tratat productivitatea AI $\gamma$ ca un parametru exogen, egal pentru toate sarcinile economiei. Această simplificare a permis izolarea mecanismului paradoxului (Propozițiile 1--4 din Anexa A), dar ignoră un fapt empiric central din literatura task-based (Acemoglu \& Restrepo, 2018, 2022; Autor, 2022): \textbf{câștigurile de productivitate ale AI sunt heterogene între sarcini}, iar firmele adoptă rațional mai întâi sarcinile unde AI e cel mai productiv.

\begin{intuitie}
Cum folosești asistentul AI la job depinde de sarcină:
\begin{itemize}
\item \textbf{Scrisul unui email formal}: GPT-4 îți dă un draft în 30 secunde, versiune bună. Productivitate $\gamma \approx 2$.
\item \textbf{Aranjarea unui scenariu de teatru în 3 acte cu 4 personaje care au traume distincte}: AI te poate ajuta la schelet, dar structura narativă îți cere încă 4 ore. Productivitate $\gamma \approx 1.1$.
\item \textbf{Negocierea unei dispute salariale cu un furnizor}: AI aproape inutil. Productivitate $\gamma \approx 0.8$.
\end{itemize}
Dacă firma automatizează 20\% din sarcinile cele mai ușoare pentru AI, $\bar\gamma \approx 1.9$ (aproape de maximum). Dacă automatizează 80\% din sarcini, $\bar\gamma \approx 1.2$ (mult mai mic, pentru că a ajuns la sarcinile grele).
\end{intuitie}

Formal, indexăm sarcinile cu $u \in [0, 1]$ în ordinea descrescătoare a avantajului AI, și definim funcția de productivitate task-level $\gamma(u)$ ca fiind \textbf{continuă și strict descrescătoare}. Pragul de adopție $\alpha$ corespunde fracției din masa salarială pre-AI care este dislocată.

Productivitatea agregată la rata de adopție $\alpha$ este media funcției pe intervalul $[0, \alpha]$:
$$\bar\gamma(\alpha) = \frac{1}{\alpha}\int_0^\alpha \gamma(u)\,du.$$

\section{9.2 Cele trei praguri de adopție}

Când înlocuim $\gamma$ scalar cu $\gamma(\alpha)$ endogen, derivatele $\partial Y_N / \partial \alpha$ și $\partial C / \partial \alpha$ nu mai sunt liniare în $\alpha$. Ele \textbf{își schimbă semnul} la valori specifice ale lui $\alpha$, corespunzătoare sarcinii marginale unde productivitatea sa iese din zona profitabilă.

\textbf{Pragul producției sociale} (Propoziția 5* din Anexa C): $\alpha^*$ este valoarea unde $\gamma(\alpha^*) = \gamma_{Y,N}$. Peste $\alpha^*$, adoptarea unei noi sarcini aduce o productivitate sub pragul producției nete, deci produsul total scade.

\textbf{Pragul consumului social} (Propoziția 6*): $\alpha_J^* = \text{clip}(\gamma^{-1}(\gamma_C), 0, 1)$ este valoarea unde $\gamma(\alpha_J^*) = \gamma_C$. Dacă $\gamma_C > \gamma(0)$ (caz practic pentru SUA, UE27, România), $\alpha_J^* = 0$ --- consumul scade de la prima sarcină automatizată.

\textbf{Pragul privat} (Propoziția 7*): $\alpha_{\text{firm}} = \text{clip}(\gamma^{-1}(p_{AI}), 0, 1)$ este valoarea unde firma găsește că AI costă mai mult decât produce. Firmele adoptă până aici.

\begin{atentie}
Sub condițiile standard ($\gamma_C > \gamma_{Y,N} > p_{AI}$, satisfăcute de toate cele trei economii analizate), cele trei praguri sunt ordonate:
$$\alpha_J^* \leq \alpha^* \leq \alpha_{\text{firm}}.$$
Diferențele reprezintă trei eșecuri distincte de piață:
\begin{itemize}
\item \textbf{Gap de eșec de piață} $\alpha_{\text{firm}} - \alpha^* > 0$: firmele adoptă dincolo de optimul social al producției potențiale. Externalitatea ignorată: pierderea de salarii pentru muncitorii dislocați.
\item \textbf{Gap de prudență} $\alpha^* - \alpha_J^* \geq 0$: chiar și la nivelul producției potențiale, consumul agregat scade deja. Externalitatea: asimetria de înclinație marginală spre consum (muncitorii consumă mai mult decât capitaliștii).
\end{itemize}
\end{atentie}

\section{9.3 Calibrarea empirică a lui gamma(alpha)}

Am calibrat $\gamma(u)$ folosind 5 studii publicate (Peng 2023, Noy-Zhang 2023, Dell'Acqua 2026 cu două puncte, Cui 2026), fiecare oferind o estimare $\gamma$ la o cuantilă specifică $u$ a masei salariale. Am testat 4 forme funcționale (liniară, exponențială, lege de putere, logistic). RMSE $\approx 0.06$--$0.09$ pentru toate, indicând potrivire rezonabilă dată fiind natura ilustrativă a coordonatelor $u$.

\begin{exemplu}
\textbf{Rezultat empiric (SUA, formă liniară cu fit pe 5 ancore reordonate descendent)}: $\gamma_{\max} = 2.411$, $\gamma_{\min} = 0.214$.

Dat fiind $\gamma_{Y,N} = 0.925$ pentru SUA:
$$\alpha^* = \frac{\gamma_{\max} - \gamma_{Y,N}}{\gamma_{\max} - \gamma_{\min}} = \frac{2.411 - 0.925}{2.411 - 0.214} = \frac{1.486}{2.197} = 0.676.$$

Dat fiind $p_{AI} = 0.50$:
$$\alpha_{\text{firm}} = \frac{\gamma_{\max} - p_{AI}}{\gamma_{\max} - \gamma_{\min}} = \frac{2.411 - 0.50}{2.197} = 0.870.$$

Dat fiind $\gamma_C = 3.283 > \gamma_{\max} = 2.411$: $\alpha_J^* = 0$ (corner).

\textbf{Interpretare}: firmele vor adopta AI pe 87\% din sarcini, dar optimul social al producției este doar 67.6\% (gap de eșec de piață = \textbf{19.4 puncte procentuale} de over-adopție). Consumul agregat scade de la prima adopție.
\end{exemplu}

\section{9.4 Descompunerea pierderii și canalele de politică}

Propoziția 8* din Anexa C extinde cadrul la \textbf{optimul social sub cererea agregată de impact} $D_{\text{open}}(\alpha) = J(\alpha) + I_a + NX(\alpha)$ (verificarea Bhaduri--Marglin cu feedback complet de consum este flagged pentru revizia v2.3). Acolo, pragul relevant devine:
$$\gamma_{C,\text{open}} = \gamma_C + \frac{m_M \cdot p_{AI}}{c_k}.$$

Pentru SUA: $\gamma_{C,\text{open}} = 3.283 + 1.25 = 4.533$. Pentru România (cu MPC-urile canonice $c_k = 0.15$, nu $0.12$): $\gamma_{C,\text{open}} = 3.095 + 0.60 \cdot 0.50 / 0.15 = 5.095$.

Întrucât $\gamma_{\max}$ empiric $\approx 2.4$ este departe sub $\gamma_{C,\text{open}}$ pentru toate cele trei economii, \textbf{optimul social sub cererea de impact este} $\alpha_{\text{opt}} = 0$ \textbf{universal}. Orice adopție AI reduce cererea agregată de impact sub externalitățile MPC + scurgere.

\begin{atentie}
Pierderea de cerere de impact pentru SUA (la $\gamma_{\max} = 2.5$, formă liniară) se descompune exact în:
\begin{itemize}
\item \textbf{58.8\% externalitate de consum (asimetrie MPC)}: muncitorii dislocați consumă mai mult per dolar decât acționarii AI. $L_J = 0.2140$ unități de $w_0 L_0$.
\item \textbf{41.2\% externalitate de scurgere străină}: import de cloud spre furnizori nerezidenți. $L_{NX} = 0.1500$ unități de $w_0 L_0$.
\end{itemize}
Total: $L_D = L_J + L_{NX} = 0.3640$ unități de $w_0 L_0$. Externalitatea de consum este \textbf{canalul mai mare} (59\%), dar această pondere caracterizează doar magnitudinea canalelor și nu se traduce direct într-o ierarhie welfare a pârghiilor: la rata privată curentă de adopție, o creștere cu un punct procentual a $\beta$ și o reducere cu un punct procentual a $m_M$ (realocat spre capital intern) produc câștiguri comparabile în cererea de impact ($\approx 0.0055 W_0\alpha$ versus $\approx 0.0056 W_0\alpha$ pentru SUA).
\end{atentie}

Canalele de politică disponibile (Propoziția 8C din Anexa C):

\begin{enumerate}
\item \textbf{Creșterea $\beta$} (reintegrarea muncii) --- o creștere de o unitate a $\beta$ reduce $\gamma_C$ cu $c_\ell/c_k$ (echivalent, $0.01 \cdot c_\ell/c_k$ pe punct procentual), atacând canalul de asimetrie MPC. Are un rol \textbf{pivot} pentru deschiderea ferestrei sigure de adopție: pentru SUA la $\gamma_{\max} = 2.5$, pragul $\beta_{\text{safe}} = 0.47$.
\item \textbf{Reducerea $m_M$} (cloud suveran, CHIPS-equivalent) --- realocarea unei unități de $m_M$ spre capital intern (astfel încât $m = m_M + m_D$ și termenul de scurgere scad amândouă) reduce $\gamma_{C,\text{open}}$ cu $p_{AI}(1 + 1/c_k)$ (echivalent, $0.01 \cdot p_{AI}(1 + 1/c_k)$ pe punct procentual), atacând canalul de scurgere. \textbf{Critică pentru România} unde $m_M = 0.60$.
\item \textbf{Creșterea $\omega_L$} (onshoring muncă locală AI) --- efect dual, afectează atât $\gamma_C$ cât și $\gamma_{Y,N}$.
\item \textbf{Taxa Pigouvian $\tau_{AI}$}: aliniază $\alpha_{\text{firm}}$ cu $\alpha_{\text{opt}}$ via Propoziția 8C, dar nu poate muta $\alpha_{\text{opt}}$ sub regim corner. Complementară lui $\beta$.
\end{enumerate}

Un clasament welfare-level ar necesita specificarea costurilor de implementare, dincolo de scopul acestui exercițiu static.

\begin{intuitie}
Puse împreună, mesajul politic este:
\begin{itemize}
\item România nu are nevoie să \textbf{încetinească adopția AI} --- ci să \textbf{restructureze costul AI} (cloud local + reintegrare muncă). O economie de tip "centaur" nu vine de la refuzul AI, ci de la direcționarea câștigurilor spre muncă locală.
\item La celelalte cote date, creșterea lui $\beta$ reduce pragul consumului $\gamma_C$ către $\gamma_{\max}$ și deschide fereastra sigură. Realocările între componentele costului AI (de exemplu $m_M \to \omega_L$) pot reduce și ele $\gamma_C$ și $\gamma_{C,\text{open}}$ sub $\gamma(0)$; reintegrarea rămâne pivotul specific pragului $\beta_{\text{safe}}$.
\item Taxa pe AI singură nu rezolvă nimic --- doar aliniază $\alpha_{\text{firm}}$ cu $\alpha_{\text{opt}}$, dar $\alpha_{\text{opt}} = 0$ oricum sub calibrarea actuală.
\end{itemize}
\end{intuitie}

\section{9.5 Cum interpretezi rezultatele din acest capitol}

\begin{sumar}
\begin{itemize}
\item $\gamma(\alpha)$ \textbf{endogenizează} productivitatea AI: mai multe sarcini adoptate înseamnă productivitate medie mai mică (sarcinile grele vin ultime).
\item Apar \textbf{trei praguri sociale/private de adopție}, ordonate $\alpha_J^* \leq \alpha^* \leq \alpha_{\text{firm}}$, cu diferențele cuantificând eșecurile de piață.
\item Sub calibrarea empirică actuală, \textbf{toate trei economiile (SUA, UE27, România) sunt în regim corner}: $\alpha_J^* = \alpha_{\text{opt}} = 0$. Consumul și cererea de impact scad de la prima adopție AI.
\item \textbf{Canalele de politică au pondere diferită pe țări}: în SUA externalitatea de consum = 59\% din pierdere (vs. 41\% scurgere), în România scurgerea ajunge la 55\% (vs. 45\% consum). Ponderile descriu magnitudinea canalelor — nu ierarhia pârghiilor: o creștere cu un punct procentual a $\beta$ și o reducere cu un punct procentual a $m_M$ (realocat spre capital intern) produc câștiguri aproape identice în cererea de impact la rata privată curentă de adopție. Un clasament welfare-level ar necesita specificarea costurilor de implementare, dincolo de scopul acestui exercițiu static. Ambele pârghii sunt complementare.
\item \textbf{Teza "economiei centaurului"} rămâne susținută: nu încetinește adopția AI, ci rebalansează redistribuția câștigurilor spre muncă locală (prin $\beta$ și $\omega_L$).
\end{itemize}
\end{sumar}

Pentru detaliile tehnice --- funcțiile $\gamma(u)$ calibrate pe cele 5 studii empirice, demonstrațiile formale ale Propozițiilor 5*--8*, și tabelul comparativ cu $v2.0$ sub $\gamma$ constant --- vezi lucrarea academică (SSRN 6631838 v2.2, Secțiunea 4.5 și Anexa C) și repo-ul reproducibil pe GitHub (\texttt{src/model\_v3.py}, 34 teste unitare).

\begin{termeni}
\begin{itemize}
\item \textbf{Productivitate task-level} $\gamma(u)$: productivitatea AI pe sarcina de la cuantila wage-bill $u$, în unități de salariu
\item \textbf{Cuantila masei salariale} $u$: parametrul care identifică sarcina --- ordine descrescătoare a avantajului AI
\item \textbf{Gap de eșec de piață}: $\alpha_{\text{firm}} - \alpha^*$ --- over-adopție privată peste optimul social
\item \textbf{Gap de prudență}: $\alpha^* - \alpha_J^*$ --- distanța între optimul producției și optimul consumului
\item \textbf{Regim corner}: când pragul optim ($\alpha_J^*$ sau $\alpha_{\text{opt}}$) este la zero --- orice adopție AI reduce bunăstarea
\item \textbf{$\gamma_{C,\text{open}}$}: pragul consumului în economie deschisă $= \gamma_C + m_M \cdot p_{AI} / c_k$
\end{itemize}
\end{termeni}

\clearpage

\chapteropener{Glosar bilingv}{G}{Dicționar de termeni RO-EN}

\begin{center}
\begin{tabular}{p{5cm}p{5cm}p{3.5cm}}
\toprule
\textbf{Română} & \textbf{Engleză} & \textbf{Notație} \\
\midrule
cota muncii & labor share & $s$ \\
cota profitului & profit share & $h$ \\
rata de reintegrare & reinstatement rate & $\beta$ \\
intensitatea adopției AI & AI adoption intensity & $\alpha$ \\
costul operațional AI & AI operating cost & $p_{AI}$ \\
productivitate AI & AI productivity factor & $\gamma$ \\
canal muncă & labor channel & $\omega_L$ \\
canal capital & capital channel & $\omega_K$ \\
canal intermediar importat & imported intermediate channel & $m_M$ \\
canal amortizare străină & foreign depreciation channel & $m_D$ \\
rata marginală a consumului & marginal propensity to consume & $c_\ell, c_{AI}, c_k$ \\
prag produs net & net-product threshold & $\gamma_{Y,N}$ \\
prag consum & consumption threshold & $\gamma_C$ \\
lățimea paradoxului & paradox width & $\gamma_C - \gamma_{Y,N}$ \\
exporturi nete AI & AI net exports & $NX_{AI}$ \\
rata de utilizare a capacității & capacity utilization & $u$ \\
multiplicator deschis & open-economy multiplier & $1/D(\alpha)$ \\
închidere Bhaduri-Marglin & Bhaduri-Marglin closure & --- \\
regim condus-de-salarii & wage-led regime & --- \\
regim condus-de-profit & profit-led regime & --- \\
descompunere trei canale & three-channel decomposition & --- \\
înlocuire autonomă & autonomous replacement & Canal A \\
consolidare prin augmentare & augmentation-driven consolidation & Canal B \\
tabel oferta-utilizare & supply-use table (SUT) & --- \\
SNA 2025 & System of National Accounts 2025 & --- \\
FIGARO & EU Inter-country I-O database & --- \\
\bottomrule
\end{tabular}
\end{center}

\clearpage

\chapteropener{Referințe}{R}{Bibliografie selectată}

\noindent\textbf{Fundament post-Keynesian:}

Bhaduri, A. \& Marglin, S. (1990). Unemployment and the real wage: The economic basis for contesting political ideologies. \textit{Cambridge Journal of Economics}, 14(4), 375--393.

Keynes, J. M. (1936). \textit{The General Theory of Employment, Interest and Money.} Macmillan.

Onaran, Ö. \& Stockhammer, E. (2005). Two different export-oriented growth strategies: Accumulation and distribution in Turkey and South Korea. \textit{Emerging Markets Finance and Trade}, 41(1), 65--89.

Stockhammer, E. \& Lavoie, M. (2012). Post-Keynesian economics. In \textit{Handbook of Alternative Monetary Economics}. Edward Elgar.

Palley, T. (2016). Wage- vs. profit-led growth: The role of the distribution of wages. \textit{Metroeconomica}, 68(1), 162--185.

Carvalho, L. \& Rezai, A. (2016). Personal income inequality and aggregate demand. \textit{Cambridge Journal of Economics}, 40(2), 491--505.

\noindent\textbf{AI și automatizare:}

Acemoglu, D. \& Restrepo, P. (2020). Robots and jobs: Evidence from US labor markets. \textit{Journal of Political Economy}, 128(6), 2188--2244.

Autor, D. \& Salomons, A. (2018). Is automation labor-displacing? Productivity growth, employment, and the labor share. \textit{Brookings Papers on Economic Activity}, 1, 1--87.

Cui, Z., Demirer, M., Jaffe, S., Musolff, L., Peng, S. \& Salz, T. (2025). The effects of generative AI on high-skilled work. \textit{Management Science}. DOI: 10.1287/mnsc.2025.00535.

Dell'Acqua, F., McFowland, E., Mollick, E. et al. (2026). Navigating the jagged technological frontier. \textit{Organization Science}. DOI: 10.1287/orsc.2025.21838.

Humlum, A. \& Vestergaard, E. (2025). Still waters, rapid currents: Generative AI impacts on the Danish labor market. NBER Working Paper 33777.

Noy, S. \& Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. \textit{Science}, 381(6654), 187--192.

Peng, S., Kalliamvakou, E., Cihon, P. \& Demirer, M. (2023). The impact of AI on developer productivity: Evidence from GitHub Copilot. \textit{arXiv:2302.06590}.

Korinek, A. \& Stiglitz, J. (2017). Artificial intelligence, globalization, and strategies for economic development. NBER Working Paper 24174.

Draghi, M. (2024). The future of European competitiveness. European Commission report.

\noindent\textbf{Date și contabilitate:}

Timmer, M., Dietzenbacher, E., Los, B., Stehrer, R. \& de Vries, G. (2015). An illustrated user guide to the World Input-Output Database. \textit{Review of International Economics}, 23(3), 575--605.

United Nations (2025). \textit{System of National Accounts 2025.} UN Statistics Division.

Karabarbounis, L. \& Neiman, B. (2014). The global decline of the labor share. \textit{Quarterly Journal of Economics}, 129(1), 61--103.

Barkai, S. (2020). Declining labor and capital shares. \textit{Journal of Finance}, 75(5), 2421--2463.

Baldwin, R. (2019). \textit{The Globotics Upheaval: Globalization, Robotics, and the Future of Work.} Oxford University Press.

Mian, A., Straub, L. \& Sufi, A. (2021). Indebted demand. \textit{Quarterly Journal of Economics}, 136(4), 2243--2307.

Kaplan, G., Violante, G. L. \& Weidner, J. (2014). The wealthy hand-to-mouth. \textit{Brookings Papers on Economic Activity}, 1, 77--153.

\vspace{0.3in}

\noindent\textit{Pentru lista completă de 40+ referințe (inclusiv HANK, I/O, și empirica românească), vezi \texttt{references.bib} în directorul reproducibil.}
