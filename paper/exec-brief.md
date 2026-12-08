---
title: "The AI Productivity Paradox: An Open-Economy Framework for Measuring Transition-Period Demand Risk"
subtitle: "Executive Research Brief — Funding Application"
author: "Virgil Tornoreanu"
date: "December 2026"
geometry: "paperwidth=8.5in, paperheight=11in, margin=0.7in"
fontsize: 10pt
mainfont: "STIX Two Text"
monofont: "Menlo"
mathfont: "STIX Two Math"
header-includes:
  - \usepackage{amsmath,amssymb}
  - \usepackage{booktabs}
  - \usepackage{array}
  - \usepackage{graphicx}
  - \usepackage{float}
  - \usepackage{xcolor}
  - \usepackage{framed}
  - \usepackage{tabularx}
  - \usepackage{hyperref}
  - \hypersetup{colorlinks=true, linkcolor=black, urlcolor=blue}
  - \definecolor{accent}{RGB}{0,106,113}
  - \definecolor{warn}{RGB}{241,143,42}
  - \definecolor{kpibg}{RGB}{240,245,246}
  - \definecolor{darkgray}{RGB}{51,51,51}
  - \setlength{\parskip}{0.25em}
  - \setlength{\parindent}{0pt}
---

\pagestyle{empty}

\begin{center}
{\large\color{warn}\textsc{\textbf{Executive Research Brief}}}\\[0.1in]
{\LARGE\color{accent}\textbf{The AI Productivity Paradox}}\\[0.05in]
{\Large\color{darkgray}An Open-Economy Framework for Measuring\\Transition-Period Demand Risk}\\[0.15in]
{\color{accent}\rule{\linewidth}{1.2pt}}
\end{center}

\vspace{0.1in}

## The research problem

When does rapid AI adoption increase an economy's productive capacity while simultaneously depressing household consumption and aggregate demand? Current policy narratives assume AI deployment is universally pro-growth. The emerging empirical evidence — disproportionate wage losses for displaced workers, concentrated gains in capital income, high import-dependency of AI operating costs in Europe — raises a concrete concern: during the 1–5 year transition period, **AI can expand potential output while contracting realized consumption**, creating a demand-side risk that conventional supply-side productivity models do not detect.

This project builds and empirically tests a **unified open-economy macroeconomic framework** that identifies the exact parameter thresholds at which the "AI productivity paradox" emerges or vanishes, and the policy levers that keep AI adoption demand-sustaining.

## Core contribution

The analytical innovation is a **three-channel decomposition of AI operating cost**: AI expenditure per displaced worker flows into (i) domestic AI-sector labor $\omega_L$, (ii) domestic AI-vendor capital $\omega_K$, and (iii) non-income leakage $m = m_M + m_D$ (imports $m_M$ and capital depreciation $m_D$). This decomposition produces a signed empirical prediction: for chip- and cloud-importing economies with high $m$ and low $\omega_L$, **raising AI operating costs mechanically contracts domestic demand** rather than stimulating it.

\vspace{0.1in}

\colorlet{shadecolor}{kpibg}
\begin{shaded}
\textbf{\color{accent}Illustrative Transition Scenario} — US baseline, $\alpha = 20\%$ labor displacement, $\gamma = 1.0$ AI productivity in wage units, three-income weighted MPC closure.

\begin{center}
\begin{tabular}{lrrr}
\toprule
\textbf{Quantity} & \textbf{Baseline} & \textbf{Post-AI} & \textbf{Change} \\
\midrule
Potential $\bar Y_N$ & 1.6667 & 1.6817 & \color{accent}\textbf{ +0.90\%} \\
Potential $\bar Y_G$ & 1.6667 & 1.6967 & \color{accent}\textbf{ +1.80\%} \\
Realized $y^*$ (closed BM) & 1.6667 & 1.6417 & \color{warn}\textbf{ -1.50\%} \\
Realized $y^*_{\mathrm{open}}$ (with $NX_{AI}$) & 1.6667 & 1.5880 & \color{warn}\textbf{ -4.72\%} \\
Realized consumption $C^*_{\mathrm{open}}$ & 1.1333 & 1.0465 & \color{warn}\textbf{ -7.66\%} \\
\bottomrule
\end{tabular}
\end{center}

\textit{These figures are conditional scenario diagnostics — not a GDP forecast. They identify the exact empirical parameter thresholds (reinstatement speed, import leakage, MPC dispersion) that this grant will measure using national input-output tables.}
\end{shaded}

\vspace{0.1in}

## Why Europe faces sharper demand risk than the US

The signed sensitivity $\partial \gamma_C / \partial p_{AI} = m - \omega_L (c_{AI}/c_k - 1)$ is empirically testable. US baseline: $+0.20$. EU baseline (higher chip imports, lower domestic AI labor): $+0.425$. Higher AI operating costs hurt EU demand twice as much as US demand, under identical productivity gains. This asymmetry is the strongest macroeconomic rationale for EU-wide industrial policy coordination (CHIPS Act, European Chips Act) and the empirical prize of the proposed research program.

\vfill

\noindent{\color{accent}\rule{\linewidth}{0.4pt}}\\[0.05in]
{\footnotesize\color{darkgray}\textbf{Funding request:} EUR 150,000–250,000 over 12 months \textbullet{} Open-source reproducible framework (307+ automated SymPy/pytest verification checks) \textbullet{} Target publication: \textit{Review of Keynesian Economics} \textbullet{} Dissemination: SSRN/arXiv preprint + Romanian open-access teaching companion}

\newpage

## Where the paradox emerges and why it is transition-specific

Under profitable adoption ($\gamma \ge p_{AI}$), three regimes partition the parameter space:

- **Joint Contraction** ($\gamma < \gamma_{Y,N}$): both potential output and consumption fall.
- **Viable Consumption Paradox** ($\max(\gamma_{Y,N}, p_{AI}) < \gamma < \gamma_C$): output rises, consumption falls.
- **Joint Expansion** ($\gamma > \gamma_C$): both rise.

The two thresholds are
$$\gamma_{Y,N} = (1-\beta) + m p_{AI}, \qquad \gamma_C = (1-\beta)\frac{c_\ell}{c_k} + \left[m - \omega_L\left(\frac{c_{AI}}{c_k} - 1\right)\right] p_{AI}.$$

\begin{center}
\includegraphics[width=0.72\linewidth]{../figures/fig1_phase_diagram.png}
\end{center}

**Figure 1.** Phase diagram in $(\beta, \gamma)$ space with firm-adoption masking $\gamma < p_{AI}$ (gray). US baseline at $(\beta = 0.30, \gamma = 1.0)$ sits inside the paradox zone, just above the output threshold $\gamma_{Y,N} = 0.9250$ but well below the consumption threshold $\gamma_C = 3.2833$. The vertical distance between red and blue curves is the paradox window — width 2.3583 at baseline, shrinking monotonically with reinstatement rate $\beta$.

## Short-run transition hazard vs. long-run adjustment

Bounded-simplex Monte Carlo over all nine model parameters ($10{,}000$ draws per $\gamma$) shows the paradox is overwhelmingly a transition-period phenomenon:

\begin{center}
\includegraphics[width=0.85\linewidth]{../figures/fig5_monte_carlo_bands.png}
\end{center}

**Figure 2.** Regime probability as a function of $\gamma$, by parameter-space regime. **Short-run** (left panel, $\beta \in [0.1, 0.4]$, $c_k \in [0.10, 0.20]$): at $\gamma = 1.0$, $P(\text{paradox}) = 64\%$. **Long-run** (right panel, $\beta \in [0.4, 0.8]$, $c_k \in [0.15, 0.35]$): $P(\text{paradox}) = 22\%$; $P(\text{joint expansion}) = 78\%$. Fuller reinstatement and narrower MPC dispersion in the long run largely dissolve the paradox. The transition horizon (1–5 years) is where policy attention is most needed.

## Demand-side amplification

The canonical Bhaduri-Marglin (1990) macro closure with three-income weighted MPC produces the demand equilibrium $y^* = [C_a + I_a(\alpha) + i_h \bar Y_N (h - h_0)] / D(\alpha)$ where $D(\alpha) = 1 - i_u - \bar c(\alpha)$. In a wage-led economy ($c_\ell - c_k > i_h$), falling wage shares amplify the consumption loss through the Keynesian multiplier. The US baseline is wage-led by this criterion. Front-loaded AI capex $i_{AI}\alpha Y_0$ can temporarily offset the drag — making the realized paradox horizon-dependent and policy-sensitive.

\vfill

{\footnotesize\color{darkgray}\textit{Technical note: policy rankings omitted from the Brief pending WP2 formalization of balanced-budget fiscal incidence. Full policy comparison planned for Week 3 empirical calibration phase.}}

\newpage

## Funded research program: work packages, deliverables and timeline

The grant funds four coordinated work packages spanning 12 months.

### WP1 — Empirical identification of AI cost incidence (months 1–5)

Estimate the three-channel cost decomposition $(\omega_L, \omega_K, m_M, m_D)$ and AI-sector MPC $c_{AI}$ for two reference economies (US and a representative EU member state). Data sources: **BEA** supply-use and input-output tables, **Eurostat** supply-use tables, **OECD TiM** (Trade in Value Added) database for import content, and the **Acemoglu-Hulten** task-cost bridge to translate experimentally measured task speedups (Noy-Zhang 2023; Peng 2023; Dell'Acqua 2023; Cui 2024) into bounded ranges for $\gamma$ at the sector level, strictly distinguishing augmentation from autonomous replacement.

### WP2 — Formal open-economy demand closure (months 3–7)

Formalize the open-economy variant with explicit $NX = -m_M p_{AI} N$ net-export drain, capacity rationing boundary, and balanced-budget policy incidence (capital-tax-financed Reinstatement subsidy and CHIPS Act onshoring). Compare wage-led vs. profit-led demand regimes for welfare-equivalent policy scenarios.

### WP3 — Academic publication (months 6–11)

Expand the formal derivation into a publication-grade 18–25 page manuscript integrating 15+ core Post-Keynesian and HANK literature citations (Kaldor, Kalecki, Bhaduri-Marglin, Onaran-Galanis, Kaplan-Moll-Violante, Straub, Auclert, Korinek-Stiglitz). Submit to *Review of Keynesian Economics* (backup: *Structural Change and Economic Dynamics*, *Metroeconomica*). Companion open-source reproducibility repository with current 307+ automated SymPy/pytest verification checks.

### WP4 — Open-access teaching companion (months 9–12)

Finalize a 40-page Romanian-language open-access teaching companion (*Paradoxul productivității AI*, Cengage textbook style) aligned to the locked v2.0 equations. Broader impact: bridge the ROKE academic contribution to undergraduate macroeconomics curricula and to Romanian policy-maker audiences.

### Milestones and budget allocation

\begin{center}
\begin{tabularx}{\linewidth}{@{}p{0.7in}Xr@{}}
\toprule
\textbf{Milestone} & \textbf{Output} & \textbf{Month} \\
\midrule
M1 & US + EU/RO empirical calibration tables (I/O-based) complete; preliminary $\omega_L, \omega_K, m_M, m_D, c_{AI}$ ranges published & 5 \\
M2 & Open-economy demand closure with $NX$ and balanced-budget policy formalized; test suite expanded to 250+ checks & 7 \\
M3 & SSRN/arXiv v2.0 working paper posted; 2–3 external macroeconomist pre-reviews solicited & 9 \\
M4 & ROKE submission + Romanian teaching companion released open-access & 12 \\
\bottomrule
\end{tabularx}
\end{center}

\vspace{0.1in}

## Broader impact

The framework is **jurisdiction-neutral**: calibration swaps between US, EU, and Romania through swappable I/O-derived parameter sets. A Romania-specific calibration produces direct policy relevance for national AI transition strategy and for European Chips Act impact assessment. All numerical results flow from a single `metrics.json` pipeline with automated cross-document consistency guards — eliminating the prose-vs-code drift that undermines reproducibility in applied macroeconomic research.

\vspace{0.15in}

\noindent{\color{accent}\rule{\linewidth}{0.4pt}}\\[0.05in]
{\footnotesize\color{darkgray}\textbf{Current state:} 307+ automated verification checks pass. Reproducible Python/SymPy/matplotlib framework publicly available upon grant commencement. Technical Snapshot on Page 4 provides the full formal model summary and scope limitations for the macroeconomist reviewer.}

\newpage

## Technical Snapshot — formal model, scope, glossary

\textbf{Three-channel AI cost decomposition.}
$$\omega_L + \omega_K + m_M + m_D = 1, \qquad m = m_M + m_D, \qquad \gamma \ge p_{AI}\ \text{(firm participation)}$$

\textbf{Static domestic income flows} (Fix B: $MPL = w_0$; $N \equiv w_0 \alpha L_0$).
$$W = w_0 L_0 + N[\omega_L p_{AI} - (1-\beta)], \quad \Pi_N = r_0 K_0 + N[\gamma - (\omega_L + m) p_{AI}], \quad \bar Y_N = W + \Pi_N$$

\textbf{Thresholds.}
$$\gamma_{Y,N} = (1-\beta) + m p_{AI}, \qquad \gamma_C = (1-\beta)\frac{c_\ell}{c_k} + \left[m - \omega_L\left(\frac{c_{AI}}{c_k} - 1\right)\right] p_{AI}$$

\textbf{Signed open-economy sensitivity.}
$$\frac{\partial \gamma_C}{\partial p_{AI}} = m - \omega_L\left(\frac{c_{AI}}{c_k} - 1\right)$$

\textbf{Bhaduri-Marglin demand equilibrium} ($\bar c(\alpha) = (c_\ell W_{\text{use}} + c_{AI} W_{AI} + c_k \Pi_N) / \bar Y_N$).
$$y^*(\alpha) = \frac{C_a + I_a(\alpha) + i_h \bar Y_N (h(\alpha) - h_0)}{1 - i_u - \bar c(\alpha)}, \quad y^*(0) \equiv \bar Y_0$$

\textbf{Accounting identities} (verified to $10^{-12}$ in automated pytest).
$$W^* + \Pi^* \equiv y^* \equiv C^* + I^*$$

## Scope, limitations and planned WP2 work

\colorlet{shadecolor}{kpibg}
\begin{shaded}
\begin{itemize}\itemsep 0.02in
    \item **Fix B benchmark.** $MPL = w_0$ adopted for main text. Sensitivity to $a \in [1, 1/s]$ in Appendix B: at $a = 1.0714$, net output threshold crosses baseline $\gamma = 1$. Measuring $a$ empirically is a WP1 priority.
    \item **MPC ratio sensitivity.** $c_\ell / c_k = 4.58$ is an upper-bound transition calibration. Post-Keynesian literature (Onaran-Galanis 2014, Kaplan-Moll-Violante 2018) supports $c_\ell / c_k \in [2.0, 2.5]$ as a conservative long-run alternative — reducing the paradox window to $\sim 1.05$ instead of $2.36$.
    \item **Closed-expenditure benchmark.** Current demand closure uses $y^* = C + I$. The open-economy extension $y^* = C + I + NX$ with $NX = -m_M p_{AI} N$ is scheduled for WP2.
    \item **Illustrative calibration.** All numerical values in this Brief are conditional scenarios, not national forecasts. WP1 produces bounded empirical ranges.
\end{itemize}
\end{shaded}

## Compact notation and glossary (15 terms)

\footnotesize

\begin{tabularx}{\linewidth}{@{}rlcX@{}}
\toprule
\textbf{\#} & \textbf{Term (RO / EN)} & \textbf{Symbol} & \textbf{Definition / formula} \\
\midrule
1 & Paradoxul productivității AI / AI Productivity Paradox & $\mathcal{P}_N$ & Viable regime where $\bar Y_N$ rises and $C$ falls: $\max(\gamma_{Y,N}, p_{AI}) < \gamma < \gamma_C$. \\
2 & Rata de deplasare / AI Displacement Rate & $\alpha$ & Share of $L_0$ displaced by AI (Acemoglu-Restrepo 2019). \\
3 & Rata de reinstalare / Reinstatement Rate & $\beta$ & Share of displaced workers reabsorbed in complementary tasks. \\
4 & Premium brut AI / Gross AI Output Premium & $\gamma$ & Incremental output per displaced worker in wage units. \\
5 & Cost operațional AI / AI Operating Cost & $p_{AI}$ & Recurring API/energy/depreciation cost per displaced worker. \\
6 & Descompunere 3 canale / Three-Channel Incidence & $\omega_L, \omega_K, m$ & $\omega_L + \omega_K + m_M + m_D = 1$. \\
7 & MPC heterogeneous / Marginal Propensity to Consume & $c_\ell, c_{AI}, c_k$ & Incremental consumption per unit of incremental income. $c_\ell \ge c_{AI} \ge c_k > 0$. (Not APC $= C/Y$.) \\
8 & Praguri producție / Output Thresholds & $\gamma_{Y,N}, \gamma_{Y,G}$ & Net and gross domestic product thresholds. \\
9 & Prag consum / Static Consumption Threshold & $\gamma_C$ & Threshold where $\partial C / \partial \alpha$ changes sign. \\
10 & Senzitivitate AI cost / Cost Sensitivity (signed) & $\partial\gamma_C / \partial p_{AI}$ & $= m - \omega_L(c_{AI}/c_k - 1)$: empirically testable open-economy signature. \\
11 & Producție potențială vs realizată / Potential vs Realized Output & $\bar Y_N, y^*, u$ & $u = y^*/\bar Y_N \le 1$. \\
12 & Pierdere marginală producție / Marginal Output Loss & $a$ & $MPL$ per non-reinstated worker. Fix B: $a=1$; Fix A: $a=1/s$. \\
13 & Închidere Bhaduri-Marglin / BM Macro Closure & $y^*(\alpha)$ & Demand equilibrium with additive $(u, h)$ investment and three-income weighted MPC. \\
14 & Wage-led vs profit-led & $c_\ell - c_k \gtrless i_h$ & Wage-led iff falling wage share lowers equilibrium output. \\
15 & Multiplicator Keynesian / Keynesian Multiplier \& Stability & $1/D(\alpha)$ & $D(\alpha) = 1 - i_u - \bar c(\alpha) > 0$. \\
\bottomrule
\end{tabularx}

\normalsize

\vspace{0.1in}

\noindent{\color{accent}\rule{\linewidth}{0.4pt}}\\[0.05in]
\begingroup
\footnotesize\color{darkgray}
\textbf{Reproducibility:} All figures and numerical values regenerate from \texttt{src/export\_metrics.py} $\to$ \texttt{metrics.json} $\to$ \texttt{src/plots\_v2.py}. 307+ automated SymPy/pytest/document-consistency checks. Full technical derivation available on request.
\endgroup