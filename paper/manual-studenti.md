---
title: "Paradoxul productivității AI — manual pentru studenți"
subtitle: "O explicație pas-cu-pas a modelului macroeconomic v2"
author: "Virgil Tornoreanu"
date: "2 decembrie 2026"
geometry: "margin=2.5cm"
fontsize: 11pt
mainfont: "STIX Two Text"
monofont: "Menlo"
mathfont: "STIX Two Math"
header-includes:
  - \usepackage{amsmath,amssymb}
  - \usepackage{booktabs}
  - \usepackage{graphicx}
  - \usepackage{float}
  - \usepackage{hyperref}
  - \hypersetup{colorlinks=true,linkcolor=blue,urlcolor=blue}
  - \usepackage{xcolor}
  - \usepackage{framed}
  - \definecolor{intuitiebg}{RGB}{255,249,219}
  - \definecolor{intuitieframe}{RGB}{201,165,30}
  - \definecolor{atentiebg}{RGB}{253,235,235}
  - \definecolor{atentieframe}{RGB}{192,60,60}
  - \definecolor{exemplubg}{RGB}{232,240,254}
  - \definecolor{exempluframe}{RGB}{50,100,180}
  - \newenvironment{intuitie}{\par\medskip\noindent\colorlet{shadecolor}{intuitiebg}\begin{shaded}\textbf{\textcolor{intuitieframe}{Intuiție.}} }{\end{shaded}\medskip}
  - \newenvironment{atentie}{\par\medskip\noindent\colorlet{shadecolor}{atentiebg}\begin{shaded}\textbf{\textcolor{atentieframe}{Atenție.}} }{\end{shaded}\medskip}
  - \newenvironment{exemplu}{\par\medskip\noindent\colorlet{shadecolor}{exemplubg}\begin{shaded}\textbf{\textcolor{exempluframe}{Exemplu numeric.}} }{\end{shaded}\medskip}
---

# Cuvânt înainte

Acest manual explică, în limbaj simplu, modelul matematic construit în prima săptămână pentru lucrarea "AI-Consumption Threshold" — o lucrare academică (pe care o pregătim pentru *Review of Keynesian Economics*). Modelul încearcă să răspundă la o întrebare mare:

> **Dacă inteligența artificială înlocuiește muncitori, iar firmele produc mai mult cu costuri mai mici, de ce ar fi asta un lucru rău pentru economie?**

Răspunsul scurt pe care îl vom demonstra: *poate fi rău pentru economie dacă nimeni nu mai are venit ca să cumpere ce produc firmele*. Paradoxul: producția crește, dar consumul scade.

Manualul e scris pentru un student din primul semestru de economie. Presupun că știi:
- Ce înseamnă PIB și consum
- Ce înseamnă o derivată (schimbare mică cauzată de o altă schimbare mică)
- Ce e o fracție / un procent

**Nu presupun** că ai mai întâlnit modele macroeconomice. Vom construi totul de la zero.

---

# Capitolul 1 — De ce avem nevoie de modele?

## 1.1 Problema

În ultimii ani, firmele au început să folosească AI (ChatGPT, Claude, Copilot) pentru a face treabă care înainte era făcută de oameni: scris cod, redactat emailuri, clasificat documente, răspuns clienți. Două observații:

1. **Firmele produc mai mult cu mai puțini oameni.** Un dezvoltator asistat de AI scrie mai mult cod. Un centru de suport cu AI răspunde la mai multe tichete. Asta e *creștere a productivității*.

2. **Oamenii care au fost înlocuiți de AI au mai puțin venit.** Dacă firma a concediat 20% din angajați sau nu i-a mai angajat pe cei noi, acei oameni nu mai primesc salariu.

Ce se întâmplă cu economia în ansamblu? Răspunsul depinde de **cine** câștigă din noua productivitate (acționarii firmei? muncitorii? firmele de AI?) și **ce face** cu banii (îi cheltuiește? îi investește? îi strânge?).

\begin{intuitie}
Dacă toți banii economisiți de firmă prin concedieri ar merge la muncitorii rămași, consumul ar rămâne constant. Dacă toți banii merg la acționari foarte bogați (care nu-și schimbă stilul de viață indiferent dacă au 100 sau 200 milioane), atunci mulți oameni nu mai au salariu — iar bogații nu cheltuiesc în plus — deci cererea agregată scade. Asta e intuiția pe care vrem s-o formalizăm matematic.
\end{intuitie}

## 1.2 De ce matematică și nu doar povestiri?

Un model matematic te obligă să fii precis. În loc să spui "cred că o să fie rău", calculezi: *dacă AI înlocuiește α=20% din muncitori, și β=30% dintre ei sunt reangajați pentru sarcini complementare, și producția crește cu γ=1.0 pe muncitor-AI... atunci consumul scade cu cât?*

Modelul îți spune și **ce politică** ar ajuta. Fără matematică, oricine poate avea opinii; cu matematică, putem compara opinii cu numere concrete.

---

# Capitolul 2 — Economia fără AI (primitivele)

Înainte să introducem AI, să descriem economia așa cum era. Folosim notații matematice, dar fiecare literă are un sens concret.

## 2.1 Cine produce și cine consumă?

Două categorii mari de oameni în economie:
- **Lucrători** — primesc salariu (venit din muncă)
- **Capitaliști** — primesc dividende, chirii, dobânzi (venit din capital)

Desigur, mulți oameni sunt mixti (au și salariu și economii investite), dar pentru model împărțim veniturile, nu oamenii.

## 2.2 Primele cantități

Economia are *două tipuri de factori de producție*: munca și capitalul. Fiecare are o cantitate (câtă muncă? cât capital?) și un preț (salariu pe lucrător; rentabilitate pe unitatea de capital). Introducem notațiile:

| Simbol | Nume | Ce înseamnă |
|--------|------|-------------|
| $L_0$ | Forța de muncă (cantitate) | Câți oameni muncesc (normalizăm la 1) |
| $w_0$ | Salariul mediu (preț al muncii) | 1 unitate (numéraire — vezi caseta de mai jos) |
| $K_0$ | Stocul de capital (cantitate) | Clădiri, utilaje, software deja instalate |
| $r_0$ | Rata rentabilității capitalului (preț) | Cât primește un dolar de capital pe an |
| $Y_0$ | PIB-ul total | Toată valoarea produsă într-un an |
| $s$ | Cota muncii | Cât la sută din PIB e salariu |

**Produsele importante:**
- $w_0 \cdot L_0$ = **venitul total din muncă** (salariul mediu × numărul de lucrători)
- $r_0 \cdot K_0$ = **venitul total din capital** (rentabilitatea × stocul de capital)

\begin{atentie}
\textbf{Ce înseamnă "numéraire"?} E un termen din macroeconomie care spune "fixez o unitate de măsură ca referință". Dacă fixez $w_0 = 1$, atunci toate celelalte prețuri (rentabilitatea capitalului, costul AI etc.) sunt exprimate ca \textit{multipli de salariu mediu}. E ca și cum ai spune "un apartament costă 500 de salarii lunare" în loc de "un apartament costă 100,000 lei" — mai puțin precis despre valoarea absolută, dar mai robust la inflație și comparații între țări.
\end{atentie}

**Relația fundamentală:** PIB-ul se împarte între venitul din muncă și venitul din capital (nu există alt loc unde să se ducă — ori e salariu, ori e profit/chirie/dividend):
$$Y_0 = \underbrace{w_0 L_0}_{\text{venit din muncă}} + \underbrace{r_0 K_0}_{\text{venit din capital}}$$

**Cota muncii** este, prin definiție, cât din PIB este plătit ca salarii:
$$s = \frac{w_0 L_0}{Y_0}$$

Dacă $s = 0.60$, înseamnă că 60\% din PIB sunt salarii, 40\% sunt profituri + chirii + dividende. Așa e în SUA în 2026, aproximativ.

\begin{exemplu}
Fixăm $L_0 = 1$ (o unitate normalizată de forță de muncă), $w_0 = 1$ (salariul drept numéraire), $s = 0.6$. Atunci folosind definiția lui $s$:
$$Y_0 = \frac{w_0 L_0}{s} = \frac{1 \cdot 1}{0.6} = 1.667$$
Iar venitul total din capital se calculează ca rest:
$$r_0 K_0 = Y_0 - w_0 L_0 = 1.667 - 1 = 0.667$$
Deci din fiecare dolar de PIB, 1 dolar e salariu (muncă) și 0.667 dolari e venit din capital — proporția este 60:40, exact cum ne așteptam din $s = 0.6$.

Notă: nu separăm $r_0$ de $K_0$ — modelul lucrează cu produsul $r_0 K_0$ (venitul total din capital), nu cu factorii individuali. E ca și cum nu ne-ar interesa dacă 10 lei de venit din capital vin dintr-un depozit mare la dobândă mică sau dintr-un depozit mic la dobândă mare — ne interesează doar că sunt 10 lei de venit.
\end{exemplu}

\begin{atentie}
\textbf{De ce normalizăm $L_0 = w_0 = 1$?} Pentru că ne interesează \textit{rapoartele}, nu valorile absolute. În lumea reală, SUA au $\sim$160 milioane de angajați; dar dinamica modelului e aceeași indiferent dacă lucrăm în milioane de muncitori sau în unități normalizate. Pragul de productivitate $\gamma_C = 2.85$ pe care îl vom calcula mai târziu nu depinde de numărul absolut de oameni, ci de rapoarte (cota muncii, raportul MPC-lor etc.).
\end{atentie}

## 2.3 Cum consumă oamenii?

Fiecare dolar primit se împarte între **consum** și **economii**. Procentul care merge la consum se numește **MPC** (Marginal Propensity to Consume — propensiunea marginală pentru consum).

Observație empirică fundamentală: **lucrătorii cheltuie o fracție mai mare din venit decât capitaliștii**. Motive:
- Mulți lucrători trăiesc de la salariu la salariu (hand-to-mouth). Dacă primesc 100 lei în plus, cheltuie 80 lei pe mâncare, chirie, transport.
- Capitaliștii bogați au deja tot ce le trebuie. Dacă primesc 100 lei dividend în plus, pun 95 lei în altă investiție și cheltuie doar 5 lei.

Notăm:
- $c_\ell$ = MPC din venitul de muncă (lucrători), tipic $0.45 - 0.60$
- $c_k$ = MPC din venitul de capital (capitaliști), tipic $0.05 - 0.20$

**Asumpția cheie: $c_\ell > c_k$.**

\begin{intuitie}
Aceasta este asumpția centrală a modelului. Fără ea (dacă toată lumea ar avea aceeași MPC), AI n-ar crea nicio problemă — ar fi o redistribuire neutră. Dar pentru că muncitorii cheltuie mai mult decât capitaliștii, când banii se mută de la muncitori la capitaliști, consumul total scade.

Documentare empirică a asumpției: Kaplan et Violante (2014), Di Maggio et al. (2020), Fagereng et al. (2021). Nu e o invenție teoretică; e un fapt observat în date de microeconomie.
\end{intuitie}

## 2.4 Consumul agregat pre-AI

Introducem acum notația $C_0$ pentru **consumul total pre-AI** (suma a ceea ce cheltuie toți actorii economiei). Îl obținem combinând cele două fluxuri de venit cu propensiunile marginale corespunzătoare:
$$C_0 = c_\ell \cdot w_0 L_0 + c_k \cdot r_0 K_0$$

Adică: consumul total = (MPC-lucrător) × (venit din muncă) + (MPC-capital) × (venit din capital).

\begin{exemplu}
Cu $c_\ell = 0.55$, $c_k = 0.12$, $w_0 L_0 = 1$, $r_0 K_0 = 0.667$:
$$C_0 = 0.55 \cdot 1 + 0.12 \cdot 0.667 = 0.55 + 0.08 = 0.63$$
Consumul este 63\% din PIB. Compară cu SUA reală (consumul este $\sim$68\% din PIB) — modelul produce cifre rezonabile.
\end{exemplu}

---

# Capitolul 3 — Vine AI. Ce se schimbă?

Acum introducem șocul tehnologic. Îl descriem prin **cinci parametri exogeni**: valori date din afara modelului (din date empirice, politici, tehnologie).

## 3.1 Cei cinci parametri ai șocului AI

| Simbol | Nume | Ce înseamnă | Exemplu |
|--------|------|-------------|---------|
| $\alpha$ | Rata deplasării | Ce fracțiune din muncitori e înlocuită de AI | $\alpha = 0.2$ $\rightarrow$ 20\% dintre oameni concediați |
| $\beta$ | Rata reinstalării | Ce fracțiune din deplasați sunt reangajați în sarcini complementare AI | $\beta = 0.3$ $\rightarrow$ 30\% dintre concediați reangajați |
| $\gamma$ | Premiumul AI | Cât produce un AI, exprimat în unități de salariu | $\gamma = 1.0$ $\rightarrow$ AI produce cât un salariu |
| $p_{AI}$ | Costul operațional AI | Cât costă să operezi AI (electricitate, API, cipuri) | $p_{AI} = 0.5$ $\rightarrow$ costă jumătate de salariu |
| $\omega_L$ | Fracțiunea costului AI către muncă | Ce fracțiune din $p_{AI}$ merge la lucrători din industria AI (cipuri, servere, operare) | $\omega_L = 0.2$ $\rightarrow$ 20\% din costul AI e salariu pentru alții |

Să explicăm pe rând:

### 3.1.1 $\alpha$ — cât de mult înlocuiește AI muncitorii

Dacă firma avea 100 de angajați și acum funcționează cu 80 (restul fiind înlocuiți de AI), $\alpha = 0.2$. Nu e o predicție, e un parametru: putem analiza ce s-ar întâmpla pentru diverse valori.

### 3.1.2 $\beta$ — reinstalarea

Nu toți concediații dispar. Firma are nevoie de oameni care să **supravegheze** AI, să-l antreneze, să rezolve cazurile la care AI greșește. Acesta e conceptul de "reinstalare" (reinstatement) din literatura Acemoglu–Restrepo.

Dacă $\beta = 0.3$, înseamnă că 30% din muncitorii deplasați sunt reangajați pe noi roluri în aceeași firmă. Restul (70% din 20% = 14% din totalul inițial) își pierd efectiv locul de muncă.

### 3.1.3 $\gamma$ — productivitatea AI

Dacă un AI produce atât cât un muncitor cu salariul $w_0$, atunci $\gamma = 1.0$. Dacă AI este jumătate cât un muncitor, $\gamma = 0.5$. Dacă AI este de trei ori mai productiv, $\gamma = 3.0$.

\begin{intuitie}
$\gamma$ e "scorul" tehnologiei. Narațiunea optimistă (AI = productivitate uriașă) spune $\gamma$ foarte mare. Narațiunea pesimistă spune $\gamma$ mic. Modelul nostru va arăta că există un **prag** sub care AI duce la contracție, și unul mai sus sub care AI duce la paradox (producție crește, consum scade).
\end{intuitie}

### 3.1.4 $p_{AI}$ — costul AI

AI nu e gratis. Costă energie (datacenter-urile consumă cât orașe mici), cipuri (GPU-uri), operatori. Dacă pentru fiecare muncitor înlocuit firma plătește jumătate din salariu către firma de AI (OpenAI, Anthropic, etc.), $p_{AI} = 0.5$.

### 3.1.5 $\omega_L$ — fracțiunea care merge înapoi la muncă

Aici e noutatea teoretică a modelului nostru. Costul AI ($p_{AI}$) nu dispare — merge undeva. O parte merge la **muncă nouă**: operatori datacenter, muncitori din fabrici de cipuri (TSMC), electricieni, ingineri AI. Restul merge la **capital**: acționarii NVIDIA, OpenAI, firmelor de energie.

Dacă $\omega_L = 0.2$, înseamnă că 20% din fiecare dolar de cost AI ajunge sub formă de salariu la cineva (fie și la altă firmă). Restul 80% sunt profituri pentru vânzătorii de AI.

\begin{atentie}
De ce e $\omega_L$ important? Pentru că e un **instrument de politică**. Dacă guvernul vrea ca AI să nu distrugă consumul, poate să încurajeze industria domestică de cipuri și datacentere (CHIPS Act, European Chips Act) — asta crește $\omega_L$. Veți vedea în Capitolul 8 că e o pârghie reală.
\end{atentie}

---

# Capitolul 4 — Construim veniturile post-AI

Cu cei cinci parametri în mână, calculăm acum cât câștigă muncitorii și capitaliștii după ce AI intră în joc.

## 4.1 Angajații rămași în firmele cu AI

Dintr-o forță de muncă inițială de $L_0$ oameni, $\alpha L_0$ sunt deplasați. Dintre aceștia, $\beta$ fracție (adică $\beta \alpha L_0$ oameni) sunt reangajați pe roluri complementare. Deci numărul de oameni care rămân sau sunt reangajați în firmele care folosesc AI este:
$$L_{\text{use}} = L_0 - \alpha L_0 + \beta \alpha L_0 = L_0 (1 - \alpha(1 - \beta))$$

\begin{exemplu}
$L_0 = 1$, $\alpha = 0.2$, $\beta = 0.3$:
$$L_{\text{use}} = 1 \cdot (1 - 0.2 \cdot 0.7) = 1 \cdot 0.86 = 0.86$$
Deci din 100 de muncitori inițiali, rămân 86 (fie neatinși, fie reangajați pe sarcini AI-complementare). 14 sunt șomeri.
\end{exemplu}

## 4.2 Angajați noi în industria AI

Costul operațional al AI este $p_{AI} \cdot \alpha L_0$ (plătești $p_{AI}$ pentru fiecare muncitor înlocuit). Din acesta, $\omega_L$ fracție devine salariu pentru alți oameni (operatori datacenter etc.):
$$L_{AI} = \omega_L \cdot p_{AI} \cdot \alpha L_0$$

## 4.3 Venitul total din muncă

Introducem notația $wL(\alpha)$ pentru **venitul total din muncă după șocul AI** (suma salariilor plătite tuturor lucrătorilor din economie, inclusiv celor noi din industria AI). Litera $w$ vine de la *wage* (salariu), $L$ de la *labor* (muncă). Dependența de $\alpha$ apare între paranteze pentru că venitul total depinde de cât de mult a avansat adopția AI.

Presupunând că salariul rămâne $w_0$ (sticky wages — salariile nu se ajustează instant; se vorbește despre "short-run", orizontul 1-5 ani), venitul total din muncă este salariul mediu înmulțit cu toți lucrătorii plătiți (vechi + noi din industria AI):
$$wL(\alpha) = w_0 \cdot (L_{\text{use}} + L_{AI}) = w_0 L_0 \big[1 + \alpha(\omega_L p_{AI} - (1 - \beta))\big]$$

**Interpretare:** În paranteza pătrată:
- $+\omega_L p_{AI} \cdot \alpha$ — salariile noi din industria AI
- $-(1-\beta) \cdot \alpha$ — salariile pierdute de deplasații nereangajați

Dacă primul termen e mai mare decât al doilea, muncitorii per total câștigă din AI. Dacă e mai mic, pierd.

\begin{exemplu}
Baseline: $\alpha = 0.2$, $\beta = 0.3$, $p_{AI} = 0.5$, $\omega_L = 0.2$:
$$\begin{aligned}
wL &= 1 \cdot 1 \cdot [1 + 0.2 \cdot (0.2 \cdot 0.5 - 0.7)] \\
   &= 1 + 0.2 \cdot (0.1 - 0.7) \\
   &= 1 + 0.2 \cdot (-0.6) \\
   &= 1 - 0.12 = 0.88
\end{aligned}$$
Salariile totale scad de la 1.00 la 0.88 — pierdere de 12\% a bazei salariale.
\end{exemplu}

## 4.4 Producția totală

Firmele cu AI produc mai mult. Fiecare muncitor-AI înlocuit aduce $\gamma$ unități de output în plus, iar fiecare nereangajat scoate $(1-\beta)$ unități. Dar! Capitalul pre-AI ($K_0$) **rămâne** — asta e **Fix B**, o alegere arhitecturală importantă.

$$Y(\alpha) = Y_0 + w_0 \alpha L_0 (\gamma - (1 - \beta))$$

\begin{atentie}
**Fix B** = presupunerea că capitalul pre-existent nu dispare când oamenii sunt concediați. Clădiri, mașini, utilaje, software vechi — toate rămân și continuă să producă. Alternativa (Fix A) ar presupune că odată cu oamenii dispare și producția lor; asta a fost o eroare dimensională în v1.0 a lucrării.
\end{atentie}

\begin{exemplu}
Baseline cu $\gamma = 1.0$:
$$Y = 1.667 + 1 \cdot 0.2 \cdot 1 \cdot (1.0 - 0.7) = 1.667 + 0.06 = 1.727$$
Producția totală **crește** cu 3.6\%. Suntem mai bogați ca economie globală? Vedem.
\end{exemplu}

## 4.5 Venitul din capital

Introducem notația $rK(\alpha)$ pentru **venitul total din capital după șocul AI** — analogul lui $wL(\alpha)$, dar pentru capitaliști. Îl putem obține fie direct (sumând rentabilitatea capitalului vechi $r_0 K_0$ cu profiturile noi din AI), fie rezidual (PIB-ul total minus venitul din muncă):
$$rK(\alpha) = Y(\alpha) - wL(\alpha)$$

După calcul algebric (vezi derivarea completă în `derivation.md`):
$$rK(\alpha) = r_0 K_0 + w_0 \alpha L_0 (\gamma - \omega_L p_{AI})$$

Observă cele două componente: capitalul pre-AI continuă să genereze $r_0 K_0$ (preservat prin Fix B), iar la acesta se adaugă marja netă din AI — produsul brut $\gamma$ minus partea din costul AI care merge la capital (nu la muncă): $\gamma - \omega_L p_{AI}$.

\begin{exemplu}
Baseline:
$$rK = 0.667 + 1 \cdot 0.2 \cdot 1 \cdot (1.0 - 0.2 \cdot 0.5) = 0.667 + 0.18 = 0.847$$
Venitul capitalului **crește** cu 27\%.
\end{exemplu}

**Observație importantă:** Verificăm că $Y = wL + rK$:
$$0.88 + 0.847 = 1.727 \;\checkmark$$

În suita de teste Python, această identitate e verificată pe 60 de puncte în spațiul parametrilor. Dacă nu s-ar verifica, modelul ar avea un bug.

---

# Capitolul 5 — Consumul post-AI și cele două praguri

Acum compunem consumul total:
$$C(\alpha) = c_\ell \cdot wL(\alpha) + c_k \cdot rK(\alpha)$$

După algebră:
$$\boxed{C(\alpha) = C_0 + w_0 \alpha L_0 \big[c_k \gamma - c_\ell(1-\beta) + \omega_L p_{AI}(c_\ell - c_k)\big]}$$

Trei termeni în paranteza mare:
1. $+c_k \gamma$ — capitaliștii primesc venit nou din AI, cheltuie fracția $c_k$
2. $-c_\ell (1-\beta)$ — muncitorii deplasați nereangajați pierd salariul, pierd și consumul (fracția $c_\ell$)
3. $+\omega_L p_{AI}(c_\ell - c_k)$ — muncitori noi (în industria AI) primesc banii care altfel ar fi mers la capital — cheltuiesc mai mult ($c_\ell - c_k$ diferență)

## 5.1 Primul prag — când crește producția?

Producția $Y$ crește dacă $\gamma > 1 - \beta$. Deci:
$$\boxed{\gamma_Y = 1 - \beta}$$

Interpretare: AI trebuie să fie **mai productiv** decât salariul pe care îl înlocuiește (ponderat cu reinstalarea).

\begin{exemplu}
La $\beta = 0.3$: $\gamma_Y = 0.7$. Adică AI trebuie să producă cel puțin 70\% din ce producea un muncitor pentru ca producția totală să nu scadă.
\end{exemplu}

## 5.2 Al doilea prag — când crește consumul?

Luăm derivata lui $C$ față de $\alpha$ și o setăm egală cu zero:
$$\frac{\partial C}{\partial \alpha} = w_0 L_0 \big[c_k \gamma - c_\ell(1-\beta) + \omega_L p_{AI}(c_\ell - c_k)\big] = 0$$

Rezolvăm pentru $\gamma$:
$$\boxed{\gamma_C = (1-\beta) \cdot \frac{c_\ell}{c_k} - \omega_L p_{AI} \cdot \left(\frac{c_\ell}{c_k} - 1\right)}$$

Două observații:
- Raportul $c_\ell / c_k$ e **asimetria MPC** — dacă e mare, pragul e departe (mai greu de atins).
- Termenul cu $\omega_L p_{AI}$ **scade** pragul: industria AI generează salarii noi, care sunt cheltuite mai mult. Deci $\omega_L$ mare = prag mai mic = paradox mai ușor de evitat.

\begin{exemplu}
Baseline: $c_\ell / c_k = 0.55 / 0.12 = 4.58$. Deci:
$$\begin{aligned}
\gamma_C &= 0.7 \cdot 4.58 - 0.2 \cdot 0.5 \cdot (4.58 - 1) \\
         &= 3.21 - 0.36 = 2.85
\end{aligned}$$
AI ar trebui să producă **2.85 ori** cât un salariu pentru ca consumul să crească. Compară cu $\gamma_Y = 0.7$.
\end{exemplu}

## 5.3 Fereastra paradoxului

Diferența celor două praguri:
$$\gamma_C - \gamma_Y = \left(\frac{c_\ell}{c_k} - 1\right) \cdot \big[(1-\beta) - \omega_L p_{AI}\big]$$

\begin{intuitie}
Dacă $\gamma$ cade **între** cele două praguri (adică $\gamma_Y < \gamma < \gamma_C$), avem:
\begin{itemize}
    \item Producția crește ($\gamma > \gamma_Y$)
    \item Dar consumul scade ($\gamma < \gamma_C$)
\end{itemize}
Asta e **paradoxul**. Firmele produc mai mult, dar oamenii au mai puțini bani — deci firmele nu pot vinde ce produc.

La baseline: fereastră de la 0.7 la 2.85, largă de 2.15 unități. Dacă productivitatea AI este cam ca a unui salariu obișnuit ($\gamma = 1$), atunci suntem fix în fereastra paradoxului.
\end{intuitie}

## 5.4 Când dispare paradoxul?

Paradoxul există doar dacă:
$$(1-\beta) > \omega_L \cdot p_{AI}$$

Echivalent, dacă definim valoarea critică:
$$\omega_L^* = \frac{1-\beta}{p_{AI}}$$

Atunci pentru $\omega_L > \omega_L^*$, paradoxul **dispare** — producția și consumul cresc împreună.

\begin{exemplu}
Baseline: $\omega_L^* = 0.7 / 0.5 = 1.4$. Dar $\omega_L$ e o fracțiune — nu poate depăși 1! Deci în practică, paradoxul **nu poate fi eliminat doar prin politică industrială**; trebuie combinat cu reangajare sau impozitare.
\end{exemplu}

---

# Capitolul 6 — Trei regimuri ale economiei

Modelul produce o hartă în spațiul $(\beta, \gamma)$ cu trei zone:

| Regim | Condiție | Ce se întâmplă |
|-------|----------|----------------|
| **Contracție totală** | $\gamma < \gamma_Y$ | PIB scade, consum scade |
| **Paradox** | $\gamma_Y < \gamma < \gamma_C$ | PIB crește, dar consum scade |
| **Expansiune totală** | $\gamma > \gamma_C$ | PIB crește, consum crește |

![Diagrama fazelor: cele trei regimuri in $(\beta,\gamma)$](../figures/fig1_phase_diagram.png){width=90%}

\begin{intuitie}
Prima dată când am văzut o astfel de diagramă pentru paradoxul AI am avut un moment de luciditate. Dacă vrei să înțelegi dacă AI e bun sau rău pentru economie, nu e suficient să întrebi "crește productivitatea?". Trebuie să întrebi: *cât* crește productivitatea? Dacă creșterea cade în zona portocalie, suntem în paradox.

Punctul negru pe diagramă (steluța) e locul unde am calibrat baseline-ul. Este în zona portocalie, confirmând că dacă AI-ul 2026 are productivitate "obișnuită" ($\gamma \approx 1$), consumul scade chiar dacă producția crește.
\end{intuitie}

---

# Capitolul 7 — De la micro la macro: închiderea Bhaduri–Marglin

Până aici, am calculat consumul **static** — adică cât ar consuma oamenii dacă ar avea veniturile $wL$ și $rK$ pe care le-am calculat. Dar consumul nu determină singur PIB-ul; PIB-ul include și investițiile:
$$Y = C + I$$

În macroeconomie post-keynesiană, investițiile depind de două lucruri:
- **Utilizarea capacității** (dacă firmele vând mult, investesc mai mult)
- **Profiturile** (dacă firmele au bani, investesc mai mult)

Modelul Bhaduri–Marglin (1990):
$$I = I_0 + i_u \cdot Y + i_\pi \cdot rK$$

unde:
- $I_0$ = investiții autonome
- $i_u$ = sensibilitatea investiției la cerere (demand channel)
- $i_\pi$ = sensibilitatea investiției la profituri (supply channel)

Punând totul în echilibru ($Y = C + I$) și rezolvând:
$$Y^*(\alpha) = \frac{c_\ell \cdot wL + (c_k + i_\pi) \cdot rK + I_0 Y_0}{1 - i_u}$$

Numitorul $(1 - i_u)$ e **multiplicatorul keynesian**: orice șoc inițial e amplificat prin feedback-ul dintre venit și cerere.

## 7.1 Economie "wage-led" vs "profit-led"

Două tipuri de economii:
- **Wage-led:** $c_\ell > c_k + i_\pi$. Când crește salariul, PIB-ul crește (via consum). Tipic pentru economii cu venituri mai echilibrate.
- **Profit-led:** $c_\ell < c_k + i_\pi$. Când crește profitul, PIB-ul crește (via investiții). Tipic pentru economii financiarizate.

Pentru baseline-ul nostru: $c_\ell = 0.55$, $c_k + i_\pi = 0.27$. Deci $0.55 > 0.27$ $\rightarrow$ economie **wage-led**. AI care distruge salarii distruge PIB-ul, chiar dacă crește profiturile.

\begin{atentie}
Este o controversă empirică care economii sunt wage-led vs profit-led. SUA, UK — mai degrabă profit-led. Germania, multe economii europene — mai degrabă wage-led. Pentru evaluarea politicii, trebuie calibrat separat la fiecare caz.
\end{atentie}

![Echilibrul Bhaduri-Marglin si traiectoria consumului](../figures/fig4_bhaduri_marglin.png){width=92%}

În figura de mai sus:
- **Stânga:** $Y^*(\alpha)$ scade mai puternic în economie wage-led decât profit-led.
- **Dreapta:** $C(\alpha)$ scade monoton pe măsură ce $\alpha$ crește — confirmă paradoxul.

---

# Capitolul 8 — Ce poate face politica publică?

Modelul produce patru pârghii, fiecare reducând $\gamma_C$ (pragul pentru consum):

## 8.1 Venit universal (UBI) finanțat prin impozit pe capital

Guvernul impozitează capitalul cu rata $\tau_k$ și redistribuie la muncitori. MPC-ul efectiv pe venitul din capital devine:
$$\tilde c_k = c_k + \tau_k (c_\ell - c_k)$$

Dacă $\tau_k = 0.15$, baseline-ul nostru dă:
$$\tilde c_k = 0.12 + 0.15 \cdot (0.55 - 0.12) = 0.185$$

Noul $c_\ell / \tilde c_k = 2.97$ (în loc de 4.58). Noul prag: $\gamma_C^{UBI} = 1.88$ (în loc de 2.85) — **reducere de 34\%**.

## 8.2 Impozit pe automatizare

Taxezi doar marjă net a AI ($\gamma - p_{AI}$), nu și capitalul vechi. Formulă similară cu UBI, dar mai țintit. Reducere de ~22\%.

## 8.3 Subvenție pentru reangajare

Guvernul subvenționează firmele care reangajează oameni deplasați. $\beta$ crește cu $\Delta\beta$. Noul prag:
$$\gamma_C^{\text{reang}} = (1 - \beta - \Delta\beta) \cdot \frac{c_\ell}{c_k} - \omega_L p_{AI} \cdot \left(\frac{c_\ell}{c_k} - 1\right)$$

Pentru $\Delta\beta = 0.3$: $\gamma_C = 1.47$ — **reducere de 48\%**. **Cea mai puternică pârghie unică.**

## 8.4 Politică industrială (CHIPS Act)

Crești $\omega_L$ (mai multe cipuri și servere produse domestic). Pentru $\omega_L$ de la 0.2 la 0.35: $\gamma_C = 2.58$ — reducere doar 9\%. Pârghie mai slabă singură, bună ca complement.

![Comparatia politicilor publice](../figures/fig3_policy_counterfactuals.png){width=90%}

\begin{intuitie}
Pe scurt, în ordinea impactului:
\begin{enumerate}
    \item Subvenție pentru reangajare (−48\%) — cea mai bună pârghie, dar depinde de capacitatea firmelor de a crea roluri complementare AI
    \item UBI (−34\%) — robustă, dar costisitoare fiscal
    \item Impozit pe automatizare (−22\%) — țintit, dar poate încetini adopția AI
    \item Politică industrială (−9\%) — slabă singură, bună împreună cu altele
\end{enumerate}

\textbf{Combinație optimă (nu modelată aici):} reangajare + UBI redus + politică industrială. Reducere combinată $\approx$ 70-75\%.
\end{intuitie}

---

# Capitolul 9 — Cum citești figurile

## 9.1 Figura 1 — Diagrama fazelor

Două curbe: $\gamma_Y$ (roșu) și $\gamma_C$ (albastru). Trei zone colorate:
- Roșu (jos): contracție totală
- Portocaliu (mijloc): **paradoxul**
- Verde (sus): expansiune totală

Steluța neagră e baseline-ul. Dacă muți politica (ex: crești $\beta$ prin subvenție), te deplasezi la **dreapta** pe diagramă, iar zonele de paradox și contracție se îngustează.

## 9.2 Figura 2 — Sensibilitate la $\omega_L$

Linia neagră groasă = $\gamma_Y$ (invariant la $\omega_L$).
Liniile colorate = $\gamma_C$ pentru diferite valori ale $\omega_L$ (0, 0.2, 0.4, 0.6, 1.0).

Observă că cu cât $\omega_L$ e mai mare, cu atât curba albastră coboară spre cea neagră — fereastra paradoxului se îngustează.

![Sensibilitate la $\omega_L$](../figures/fig2_omega_L_sensitivity.png){width=90%}

## 9.3 Figura 3 — Politicile comparate

Bare de culori diferite. Înălțimea = $\gamma_C$ după aplicarea politicii. Linia roșie întreruptă = $\gamma_Y$. Cu cât bara e mai joasă (mai aproape de linia roșie), cu atât fereastra paradoxului e mai mică.

## 9.4 Figura 4 — Închiderea Bhaduri–Marglin

**Stânga:** $Y^*$ pentru economii wage-led vs profit-led. Observă că wage-led coboară mai agresiv.
**Dreapta:** $C(\alpha)$ scade pe măsură ce $\alpha$ crește — paradox vizualizat în domeniul timpului.

## 9.5 Figura 5 — Monte Carlo

![Probabilitati regim prin Monte Carlo](../figures/fig5_monte_carlo_bands.png){width=90%}

Eșantionăm uniform toți cei 5 parametri în intervalele lor realiste (10,000 de simulări). Pentru fiecare valoare a lui $\gamma$, calculăm probabilitatea ca economia să fie în fiecare regim.

La $\gamma = 1$ (baseline AI 2026): $\sim$72\% probabilitate paradox, $\sim$26\% contracție, $\sim$2\% expansiune.

Mesajul: **expansiunea totală (zona verde) este foarte improbabilă pentru valori rezonabile ale lui $\gamma$**. Narațiunea "AI va crea prosperitate pentru toți" presupune implicit valori ale lui $\gamma$ care sunt în partea dreaptă extremă a distribuției empirice.

---

# Capitolul 10 — Ce am învățat

Rezumatul în șase propoziții:

1. **Economia pre-AI** poate fi descrisă cu puțini parametri: forță de muncă, salariu, cota muncii, și două MPC-uri (lucrător, capitalist).

2. **Asumpția fundamentală** este $c_\ell > c_k$: lucrătorii cheltuie mai mult decât capitaliștii. Fără această asumpție, AI nu ar produce probleme.

3. **AI-ul** este descris prin 5 parametri: cât înlocuiește ($\alpha$), cât reangajează ($\beta$), cât produce ($\gamma$), cât costă ($p_{AI}$), cât din cost merge la muncă ($\omega_L$).

4. **Două praguri** definesc trei regimuri: $\gamma_Y$ (producție) și $\gamma_C$ (consum). Între ele e **paradoxul** — producție crește, consum scade.

5. **Închiderea macro Bhaduri–Marglin** adaugă feedback-ul cerere$\rightarrow$investiție: în economie wage-led, pierderea de salariu scade PIB-ul chiar mai mult.

6. **Politica publică** are patru pârghii principale. Reangajarea e cea mai puternică (−48\%), politica industrială (CHIPS Act) cea mai slabă (−9\%).

\begin{intuitie}
\textbf{Cum ai aplica asta?} Dacă ești:
\begin{itemize}
    \item \textbf{Studentul} — ai acum vocabularul pentru a citi lucrarea completă. $\gamma_C$, $\omega_L^*$, Bhaduri-Marglin, wage-led.
    \item \textbf{Analistul} — poți calcula pentru diverse scenarii (SUA vs UE vs Asia) ce politică ar reduce cel mai mult $\gamma_C$.
    \item \textbf{Decidentul} — știi că dezbaterea nu e "pentru sau împotriva AI", ci "ce combinație de politici menține consumul în timpul tranziției".
    \item \textbf{Criticul} — poți ataca asumpțiile: cât de mare e asimetria MPC? Cât de rapid se ajustează salariile? Modelul admite toate aceste întrebări.
\end{itemize}
\end{intuitie}

---

# Capitolul 11 — Ce urmează (săptămânile 2–6)

Acest manual acoperă doar Săptămâna 1. În următoarele săptămâni:

- **Săptămâna 2:** Analiză de senzitivitate Monte Carlo mai profundă. Comparație transition (1–5 ani) vs long-run (10+ ani). Vedem dacă paradoxul dispare când salariile se ajustează lent.

- **Săptămâna 3:** Punte cu date empirice. Luăm studii empirice (Humlum, Noy-Zhang, Peng, Dell'Acqua, Cui) și le traducem în intervale pentru $\gamma$.

- **Săptămâna 4:** Integrăm 10+ citații-cheie din literatura clasică post-keynesiană (Kaldor, Kalecki, Bhaduri, Marglin). Extindem manuscrisul la 20 pagini.

- **Săptămâna 5:** Publicare pe SSRN și arXiv. Trimitem la 2–3 economiști pentru feedback.

- **Săptămâna 6:** Revizuire finală. **Submisie la *Review of Keynesian Economics*.**

---

\begin{center}
\textbf{Sfârșit — Manual studenți, Săptămâna 1.}

\textit{Pentru întrebări sau clarificări: contact@centaureconomy.com}
\end{center}
