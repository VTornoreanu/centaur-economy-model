---
title: "The AI Productivity Paradox: An Open-Economy Framework for Measuring Transition-Period Demand Risk"
author: |
  | Virgil Tornoreanu, BBA, MSc. DS & BA
  | *Independent researcher, Timișoara, Romania*
  |
  | *Note:* A mathematical audit of Propositions 1–4 is in progress with an independent external verifier.
date: "December 2026"
abstract: |
  We develop a canonical Post-Keynesian open-economy framework in which AI
  adoption can simultaneously raise potential output and contract realized
  aggregate consumption during a 1–5 year transition period. The AI operating
  cost per displaced worker is decomposed into a four-component cost simplex
  with two domestic income shares — labor ($\omega_L$) and capital ($\omega_K$) —
  and two non-income leakages ($m = m_M + m_D$: imported intermediates and
  resident Consumption of Fixed Capital under UN SNA 2025). Combined with heterogeneous
  marginal propensities to consume ($c_\ell > c_{AI} \ge c_k$), this yields
  two closed-form thresholds: an output threshold $\gamma_{Y,N} = (1-\beta) + m p_{AI}$
  and a consumption threshold $\gamma_C = (1-\beta)(c_\ell/c_k) + [m - \omega_L(c_{AI}/c_k - 1)] p_{AI}$.
  The open-economy signed sensitivity $\partial \gamma_C / \partial p_{AI} = m - \omega_L(c_{AI}/c_k - 1)$
  is empirically testable and distinguishes chip-importing economies (where
  higher AI costs *contract* domestic demand) from autarkic benchmarks. A
  canonical Bhaduri–Marglin $(u, h)$ demand closure with three-income weighted
  MPC produces realized output and consumption trajectories that reproduce
  the paradox within bounded-simplex Monte Carlo over 10,000 draws. At a
  transition-regime US baseline, $P(\text{paradox})$ reaches 64%
  in the short run and 22% in
  the long run. For Romania and chip-importing EU economies, the paradox
  resolves into Joint Contraction (output and consumption both falling) at
  baseline AI productivity $\gamma = 1$. We examine four structural policy levers —
  reinstatement subsidies, universal basic income, automation taxes, and
  CHIPS-type / onshoring industrial policy — and document their directional
  effect on $\gamma_C$. All results are fully reproducible from an open-source
  Python/SymPy pipeline with 307+ automated
  verification checks.
geometry: "paperwidth=8.5in, paperheight=11in, margin=1in"
fontsize: 11pt
mainfont: "STIX Two Text"
mathfont: "STIX Two Math"
header-includes:
  - \usepackage{amsmath,amssymb}
  - \usepackage{booktabs}
  - \usepackage{array}
  - \usepackage{graphicx}
  - \usepackage{float}
  - \usepackage{hyperref}
  - \hypersetup{colorlinks=true,linkcolor=blue,urlcolor=blue,citecolor=blue}
---

\pagenumbering{arabic}

# 1. Introduction

The deployment of generative artificial intelligence across professional services, software engineering, writing, and consulting has triggered a vigorous debate about aggregate labor-market and productivity consequences. The canonical positive narrative — grounded in task-cost aggregation (Acemoglu, 2025) — holds that AI augments human productivity and thereby raises total factor productivity by $+0.53\%$ to $+0.66\%$ over the coming decade. A parallel empirical literature documents substantive task-level **time reductions**: $-40\%$ in professional writing (Noy and Zhang, 2023, *Science*; implied throughput $+67\%$), $-55.8\%$ in software engineering with GitHub Copilot (Peng et al., 2023; implied throughput $+126\%$), $-25.1\%$ with quality improvement in management consulting on within-frontier tasks (Dell'Acqua et al., 2026, *Organization Science*; outside-frontier accuracy drops $-19$ pp), and $+26.08\%$ more completed tasks (SE $10.3$ pp) in field experiments with 4,867 developers across Microsoft, Accenture, and a Fortune 100 enterprise (Cui et al., 2026, *Management Science*).

Yet these empirical measurements are of **augmentation** under assisted conditions with largely preserved quality. Following Tornoreanu (2026), we term the resulting economic configuration — in which human workers and AI operate as a complementary team on the same task bundle — the **centaur economy**, by analogy with the post-1997 human–machine "centaur" chess teams. The macroeconomic question — whether a transition toward a centaur economy can simultaneously expand productive capacity and depress household consumption and aggregate demand — remains underexplored. This paper fills the gap.

**Our contribution.** We develop a Post-Keynesian framework in the tradition of Bhaduri and Marglin (1990), Kalecki (1954), and Kaldor (1955), augmented by a novel open-economy decomposition of the AI operating cost flow. Our core analytical result is a pair of closed-form thresholds — one for potential output, one for consumption — that identify when an economy enters the *viable paradox zone*: a region of parameter space where AI adoption raises potential net domestic product while contracting realized aggregate consumption. The paradox is strongest in economies with (i) high MPC asymmetry $c_\ell / c_k$ (characteristic of transition periods with limited household saving smoothing), (ii) low reinstatement rate $\beta$ (short-run before labor markets reconfigure), and (iii) high import leakage $m_M$ for AI capital goods (characteristic of chip-importing economies). A single signed sensitivity, $\partial \gamma_C / \partial p_{AI} = m - \omega_L(c_{AI}/c_k - 1)$, summarizes the open-economy exposure.

**Implications.** The framework predicts that short-run AI transition risks are concentrated in the European Union — where chip import dependency reaches 60% (Draghi, 2024) — and especially in peripheral EU economies such as Romania. These are precisely the economies for which the European Chips Act, CHIPS Act onshoring, and targeted reinstatement subsidies are macroeconomically rationalized. At the same time, in autarkic or AI-vendor-heavy economies (notably the United States), the paradox resolves more readily through domestic labor recycling.

**Structure.** Section 2 reviews the relevant literatures on wage-led vs. profit-led demand regimes, MPC heterogeneity, and task-based automation. Section 3 develops the unified open-economy model. Section 4 calibrates the model to input-output data for the United States, European Union (EU27), and Romania via Eurostat FIGARO, OECD TiVA/ICIO, and national statistical sources. Section 5 presents the empirical bridge from published task-level AI speedups to macro parameters, following Acemoglu-Hulten task-cost aggregation. Section 6 discusses policy counterfactuals and robustness. Section 7 concludes.

# 2. Related literature

## 2.1 Post-Keynesian demand regimes

The theoretical backbone of this paper is the Bhaduri–Marglin (1990) classification of demand regimes into wage-led and profit-led configurations, with the former characterized by $c_\ell - c_k > i_h$ (consumption out of wages dominates profit-driven investment response) and the latter by the reverse. Empirical evaluations have been mixed: Onaran and Galanis (2014) found most mature economies to be wage-led in isolation but profit-led when open-economy trade channels are included; Stockhammer and Wildauer (2016) survey wage-led growth evidence across a broader cross-section. Carvalho and Rezai (2016) and Palley (2016) sharpen the distribution–demand connection by showing that *personal* (rather than only functional) income inequality systematically depresses aggregate demand, consistent with the compositional MPC redistribution channel we isolate here. Our paper contributes to this literature by (i) introducing an AI-specific cost incidence channel that interacts with the demand regime, (ii) formalizing a signed open-economy threshold-sensitivity result, and (iii) connecting the regime boundary to empirically measurable I/O shares.

## 2.2 MPC heterogeneity and the two-agent approach

Kaplan and Violante (2014) establish that aggregate MPC estimates mask substantial household heterogeneity: wealthy hand-to-mouth households exhibit MPCs close to permanent-income consumers on wealth shocks but respond strongly to liquidity shocks. Di Maggio, Kermani and Majlesi (2020, *Journal of Finance*) distinguish MPCs out of unrealized capital gains (~0.03–0.05) from dividend distributions (~0.25–0.35), providing the empirical foundation for our capital-MPC calibration $c_k$. Fagereng, Holm and Natvik (2021, *AEJ: Macroeconomics*) exploit Norwegian lottery data to document strong MPC heterogeneity, with top-decile households exhibiting MPCs in the 0.20–0.40 range — our calibration point for $c_{AI}$ (AI-sector workers in the top-decile income distribution). Mian, Straub and Sufi (2021, *QJE*) show that persistent redistribution toward high-savers depresses aggregate demand via an "indebted demand" mechanism, which maps directly onto the compositional shift from $c_\ell$ to $c_k$ that drives our paradox window. Kaplan, Moll and Violante (2018, *AER*) extend the heterogeneous-agent framework to monetary policy; Auclert (2019, *AER*) decomposes monetary transmission through MPC heterogeneity channels. Straub (2019) emphasizes permanent-income smoothing, which we incorporate in our long-run counterfactual.

## 2.3 Task-based automation and AI productivity

Acemoglu and Restrepo (2019, *JEP*; 2020, *JPE*) formalize the displacement–reinstatement task framework that we adopt for the $\alpha$–$\beta$ structure. Acemoglu (2025, *Economic Policy*) applies Hulten-style aggregation to task-level cost savings, deriving the $+0.53\%$–$+0.66\%$ ten-year TFP uplift from AI. Autor (2024) distinguishes between the labor-share and task-content effects of automation. The empirical AI-task-speedup studies we draw on are Noy and Zhang (2023, *Science*), Peng et al. (2023) on Copilot, Dell'Acqua et al. (2026, *Organization Science*) on BCG consultants, and Cui et al. (2026, *Management Science*) covering three enterprise field experiments. Humlum and Vestergaard (2025) provide Danish field evidence that early AI deployment produces only small wage and hours effects — a finding we interpret as consistent with Channel A (replacement) proceeding slowly while Channel B (augmentation-driven consolidation) proceeds faster. Channel B formalizes the firm-level mechanism that would operate during a transition toward the centaur economy: with output held fixed, the model maps the human–AI productivity gain to a reduction in required labor input rather than to higher output per worker.

## 2.4 Open-economy value chains and input-output decomposition

Our open-economy calibration builds on the global value chain literature. Timmer, Erumban, Los, Stehrer and de Vries (2014, *JEP*) develop the WIOD methodology for decomposing final demand into domestic and foreign value added. Johnson and Noguera (2017, *REStat*) refine the TiVA aggregation. Baldwin, Freeman and Theodorakopoulos (2023, *BPEA* / NBER WP 31820) document hidden foreign value-added exposure in ICT and semiconductor supply chains — the empirical grounding for our $m_M$ calibration. Cadestin, Jaax, Miroudot and Zürcher (2021, OECD STI Policy Paper 118) separate intangible capital flows in electronics GVCs. Karabarbounis and Neiman (2014, *QJE*) and Barkai (2020, *Journal of Finance*) provide the labor-share and pure-profit decomposition framework for capital-income calibration. Korinek and Stiglitz (2019) frame the overall AI distribution question.

# 3. The model

## 3.1 Pre-AI economy

The economy is characterized by six primitives: labor force $L_0$ (normalized to 1), wage $w_0 \equiv 1$ (numéraire), capital $K_0$, return on capital $r_0$, output $Y_0$, and the pre-AI labor share $s$. By accounting identity, $Y_0 = w_0 L_0 + r_0 K_0 = w_0 L_0 / s$, so $r_0 K_0 = w_0 L_0 (1-s) / s$. The baseline labor share is $s = 0.60$ following BEA NIPA Table 1.14 for corporate value added, proprietor-adjusted; for Romania, Eurostat Supply-Use tables yield a materially lower $s_{RO} \approx 0.45$–0.50.

Two household types aggregate consumption. Workers (labor income) consume fraction $c_\ell$ of marginal income; capitalists (capital income) consume fraction $c_k$. For the AI-sector labor sub-group — concentrated in the top-decile income distribution — the marginal propensity is $c_{AI} \in [c_k, c_\ell]$. Baseline transition-regime calibration: $(c_\ell, c_{AI}, c_k) = (0.55, 0.30, 0.12)$.

## 3.2 AI shock parameterization

AI adoption is characterized by the tuple $(\alpha, \beta, \gamma, p_{AI}, \omega_L, \omega_K, m_M, m_D)$:

- $\alpha \in [0, 1]$: fraction of pre-AI labor displaced by AI
- $\beta \in [0, 1]$: reinstatement rate (fraction of displaced workers reabsorbed into AI-complementary tasks within the same firm; Acemoglu-Restrepo, 2019)
- $\gamma \in [p_{AI}, \infty)$: AI gross output premium per displaced worker, in wage units, subject to firm participation $\gamma \ge p_{AI}$
- $p_{AI} \in [0, \infty)$: AI operating cost per displaced worker, in wage units
- $\omega_L + \omega_K + m_M + m_D = 1$: four-component cost simplex for each unit of $p_{AI}$, grouped into three economic uses — domestic AI-sector labor ($\omega_L$), domestic AI-vendor capital ($\omega_K$), and non-income leakage $m = m_M + m_D$ (imported intermediate goods/services $m_M$ and resident Consumption of Fixed Capital $m_D$)

The accounting identity $\omega_L + \omega_K + m = 1$ (with $m = m_M + m_D$) is enforced both in the formal model and in the empirical calibration (Section 4).

## 3.3 Static potential income flows (Fix B)

Each displaced-and-not-reinstated worker reduces domestic value added by exactly $w_0$ (Fix B benchmark; $MPL = w_0$). The pre-AI capital stock $K_0$ is preserved. Using firms deploy AI at operating cost $p_{AI}$, of which fraction $m_M$ leaves the domestic economy via imported intermediates and fraction $m_D$ is booked as resident Consumption of Fixed Capital (bridging GDP $\to$ NDP per SNA 2025).

Writing $N \equiv w_0 \alpha L_0$ for the shock scale, the static flows are:

$$W(\alpha) = w_0 L_0 + N \big[\omega_L p_{AI} - (1-\beta)\big]$$
$$\Pi_N(\alpha) = r_0 K_0 + N \big[\gamma - (\omega_L + m) p_{AI}\big]$$
$$\bar Y_N(\alpha) = W(\alpha) + \Pi_N(\alpha) = Y_0 + N \big[\gamma - (1-\beta) - m p_{AI}\big]$$

where $\bar Y_N$ is potential net domestic product. The accounting identity $\bar Y_N \equiv W + \Pi_N$ is verified symbolically in `tests/test_derivation_identities.py` and numerically on a 60-point parameter grid to $10^{-12}$. The gross domestic product adds back depreciation: $\bar Y_G = \bar Y_N + m_D p_{AI} N$.

## 3.4 Thresholds

Setting $\partial \bar Y_N / \partial \alpha = 0$ gives the net output threshold:
$$\boxed{\gamma_{Y,N} = (1-\beta) + m p_{AI}}$$

Setting $\partial C / \partial \alpha = 0$ gives the consumption threshold (using heterogeneous MPC):
$$\boxed{\gamma_C = (1-\beta) \cdot \frac{c_\ell}{c_k} + \left[m - \omega_L \cdot \left(\frac{c_{AI}}{c_k} - 1\right)\right] p_{AI}}$$

**The open-economy sensitivity** is
$$\boxed{\frac{\partial \gamma_C}{\partial p_{AI}} = m - \omega_L \cdot \left(\frac{c_{AI}}{c_k} - 1\right)}$$

For $m > \omega_L(c_{AI}/c_k - 1)$ — typical of chip-importing economies — the sensitivity is positive, meaning higher AI operating costs contract domestic consumption.

## 3.5 Three regimes

Under profitable adoption ($\gamma \ge p_{AI}$), the parameter space partitions into:

- **Joint Contraction** ($p_{AI} \le \gamma < \gamma_{Y,N}$): both $\bar Y_N$ and $C$ fall
- **Viable Consumption Paradox** ($\max(\gamma_{Y,N}, p_{AI}) < \gamma < \gamma_C$): $\bar Y_N$ rises, $C$ falls
- **Joint Expansion** ($\gamma > \gamma_C$): both rise

The viable paradox zone is non-empty iff (i) $\omega_L < \omega_L^* \equiv ((1-\beta)/p_{AI}) \cdot (c_\ell - c_k)/(c_{AI} - c_k)$ and (ii) $\gamma_C > p_{AI}$ (profitable adoption with contraction; see Appendix A.1 for proof).

![Phase diagram of the three regimes in the $(\beta, \gamma)$ plane at the canonical US calibration. The teal curve is $\gamma_{Y,N}(\beta)$; the orange curve is $\gamma_C(\beta)$. The region between them (orange shading) is the viable paradox zone. The region below $\gamma_{Y,N}$ (red shading) is Joint Contraction. The region above $\gamma_C$ (green shading) is the expansion zone.](../figures/fig1_phase_diagram.png){ width=85% }

## 3.6 Macro closure — Bhaduri–Marglin $(u, h)$

The static income flows do not close aggregate demand. We adopt the canonical Bhaduri–Marglin (1990) additive investment specification:

$$I(\alpha) = I_a(\alpha) + i_u \cdot y^* + i_h \cdot \bar Y_N(\alpha) \cdot (h(\alpha) - h_0)$$

where $h(\alpha) = \Pi_N / \bar Y_N$ is the profit share. We model AI capex as an autonomous shift: $I_a(\alpha) = I_{a,0} + i_{AI} \alpha \bar Y_0$. Goods-market equilibrium yields

$$\boxed{y^*(\alpha) = \frac{C_a + I_a(\alpha) + i_h \bar Y_N(\alpha) [h(\alpha) - h_0]}{1 - i_u - \bar c(\alpha)}}$$

where $\bar c(\alpha) = (c_\ell W_{\text{use}} + c_{AI} W_{AI} + c_k \Pi_N) / \bar Y_N$ is the three-income weighted MPC. Autocalibration imposes $y^*(0) = \bar Y_0$ and $C^*(0) / \bar Y_0 = 0.68$ (US PCE/GDP), fixing $C_a$ and $I_{a,0}$.

## 3.7 Open-economy closure

With import leakage $m_M > 0$, the goods-market identity becomes $y_N = C + I_N + NX$ where $NX_{AI} = -m_M p_{AI} N$ (imports of AI intermediate goods). The open-economy equilibrium is

$$y^*_{\text{open}}(\alpha) = \frac{C_a + I_a(\alpha) + i_h \bar Y_N(\alpha) (h - h_0) - m_M p_{AI} N}{1 - i_u - \bar c(\alpha)}$$

Under UN SNA 2025 (§§2.55–2.56, 22.19–22.20), $m_D p_{AI} N$ denotes Consumption of Fixed Capital (CFC) on produced AI assets held by a resident economic owner (including a resident foreign-owned affiliate). It bridges gross and net domestic product ($\bar Y_G = \bar Y_N + m_D p_{AI} N$) and gross and net investment ($I_G = I_N + m_D p_{AI} N$) without entering $NX$. Services purchased from nonresident offshore compute suppliers are classified entirely under imported intermediates ($m_M p_{AI} N$) in $NX_{AI}$.

# 4. Calibration

## 4.1 Baseline cross-country empirical calibration

Table 1 reports illustrative, literature-informed US, EU27, and Romania cost-share scenarios. An accompanying NACE-C26/J62/J63 extraction scaffold (`src/figaro_extraction.py`) documents the workflow against Eurostat FIGARO (`naio_10_fcp`, 2022 edition), OECD ICIO/TiVA 2023, and INS Supply-Use Tables 2022, pending official micro-level extraction.

**Table 1.** Cross-country I/O calibration of AI operating cost incidence.

| Parameter | United States | EU27 | Romania |
|-----------|--------------:|-----:|--------:|
| $s$ (labor share) | 0.60 | 0.55 | 0.48 |
| $c_\ell$ (worker MPC) | 0.55 | 0.55 | 0.60 |
| $c_{AI}$ (AI-sector MPC) | 0.30 | 0.30 | 0.35 |
| $c_k$ (capital MPC) | 0.12 | 0.12 | 0.15 |
| $\omega_L$ (domestic AI labor) | 0.20 | 0.15 | 0.12 |
| $\omega_K$ (domestic AI capital) | 0.35 | 0.20 | 0.13 |
| $m_M$ (imported leakage) | 0.30 | 0.50 | 0.60 |
| $m_D$ (depreciation) | 0.15 | 0.15 | 0.15 |
| $m = m_M + m_D$ | 0.45 | 0.65 | 0.75 |

Source: BEA NIPA + GDP-by-industry, OECD TiVA 2023, Eurostat FIGARO 2022, INS Romania Supply-Use 2022, ANIS Romania 2024/2025 Industry Study. See Karabarbounis and Neiman (2014), Barkai (2020), Baldwin, Freeman and Theodorakopoulos (2023), Cadestin et al. (2021) for cross-walk methodology.

## 4.2 Implied thresholds and sensitivities

At baseline shock $(\beta = 0.30, p_{AI} = 0.50, \gamma = 1.0)$, the three economies yield:

**Table 2.** Implied model thresholds by country.

| Quantity | United States | EU27 | Romania |
|----------|--------------:|-----:|--------:|
| $\gamma_{Y,N}$ | 0.925 | 1.025 | 1.075 |
| $\gamma_{Y,G}$ | 0.850 | 0.950 | 1.000 |
| $\gamma_C$ | 3.283 | 3.421 | 3.095 |
| $\partial \gamma_C / \partial p_{AI}$ | +0.150 | +0.425 | +0.590 |
| $\omega_L^*$ | 3.34 | 3.34 | 3.15 |
| $\omega_L^*$ feasible? | No | No | No |
| Regime at $\gamma = 1$ | Paradox | Joint Contraction | Joint Contraction |

**Key cross-country result.** Romania and EU27 — chip-importing economies with higher $m$ — sit *below* their net output threshold $\gamma_{Y,N}$ at baseline $\gamma = 1$, placing them in Joint Contraction in *potential NDP* ($\bar Y_N$ and potential consumption $J$ both falling; note that potential GDP still rises for EU27 at $\gamma_{Y,G}=0.950$ and is flat for Romania at $\gamma_{Y,G}=1.000$). The US, with $\gamma_{Y,N} = 0.925 < 1 < \gamma_C$, sits in the Viable Paradox zone. The open-economy sensitivity $\partial \gamma_C / \partial p_{AI}$ is nearly four times larger in Romania than the US, meaning Romanian consumption is substantially more exposed to upward AI operating cost shifts.

## 4.3 Bhaduri–Marglin realized equilibrium

At the US baseline, autocalibrated so $y^*(0) = \bar Y_0 = 1.6667$ and $C^*(0) / \bar Y_0 = 0.68$:

- Potential net output: $\bar Y_N(\alpha = 0.2) = 1.6817$ (+0.90%)
- Potential gross output: $\bar Y_G(\alpha = 0.2) = 1.6967$ (+1.80%)
- Realized output, closed: $y^*(\alpha = 0.2) = 1.6417$ (-1.50%)
- Realized output, open: $y^*_{\text{open}}(\alpha = 0.2) = 1.5880$ (-4.72%)
- Realized consumption, open: $C^*_{\text{open}}(\alpha = 0.2) = 1.0465$ (-7.66%)

The 4.72% drop in realized output (open-economy, with $NX_{AI}$) exceeds the 1.50% closed-economy drop, while potential net output rises by 0.90%. **Realized output moves in the opposite direction of potential output** for a chip-importing economy — the quantitative macroeconomic policy signal of the paradox.

![Bhaduri--Marglin equilibrium: closed vs. open-economy trajectories for $y^*(\alpha)$ at the canonical US calibration, plus realized consumption $C^*(\alpha)$. The dashed curve is the capacity ceiling $\bar Y_N(\alpha)$. The open-economy wage-led curve lies strictly below the closed-economy counterpart, by the magnitude of $NX_{AI}$.](../figures/fig4_bhaduri_marglin.png){ width=95% }

# 5. Empirical bridge from task speedups to macro parameters

## 5.1 Two-channel mapping

Four published AI-assistance randomized experiments provide task-level evidence: Noy–Zhang 2023 ($t = 0.40$ time reduction, writing), Peng 2023 ($t = 0.558$, Copilot software), and Dell'Acqua 2026 (pooled assisted correctness gap of $-19$ pp on an outside-frontier task; implied within-frontier $t = 0.251$). Cui 2026 reports a distinct metric — $+26.08\%$ more completed tasks (SE $10.3$ pp, $S = 1.2608$ throughput; implied fixed-output staffing release $20.69\%$), not a time-saved measurement. We map each study to macro model parameters via two explicit channels, respecting the distinction between elapsed-time reduction and throughput uplift:

**Channel A — Autonomous replacement.** AI replaces displaced FTE's tasks at quality-adjusted parity: $\gamma = q \cdot 1.0$, where $q \le 1$ is quality retention. Adoption is profitable iff $\gamma \ge p_{AI}$. The task experiments do **not** identify Channel A — they measure assisted human performance.

**Channel B — Human–AI complementarity and staffing adjustment.** This channel formalizes the firm-level mechanism relevant to a transition toward the centaur economy. Workers use AI to perform the same task bundle; the model-implied throughput multiplier is $S = 1 + \psi \cdot t/(1-t)$, where $\psi \in [0, 1]$ is a composite realization factor. Under constant demand and fixed output, the implied reduction in required labor is $\alpha_{\text{implied}} = 1 - 1/S$, with $\gamma_{\text{equiv}} = 1.0$ (fixed-output parity). Under demand expansion, $\gamma_{\text{equiv}} = S$.

\noindent\begin{minipage}{\linewidth}
\textbf{Table 3.} Empirical bridge: published speedups to macro parameters.\par\smallskip
{\centering
\begin{tabular}{@{}l c c c c l@{}}
\toprule
Study & $t$ & $S$ & $\alpha_{\text{opt}}$ & $\alpha_{\text{cen}}$ & Quality \\
\midrule
Noy--Zhang 2023      & 0.40  & 1.667  & 0.26 & 0.15 & Improved \\
Peng 2023            & 0.558 & 2.262  & 0.40 & 0.25 & Retained \\
Dell'Acqua 2026      & 0.251 & 1.335  & 0.15 & 0.08 & Mixed (jagged) \\
Cui 2026 (3 firms)   & ---$^\dagger$  & 1.2608 & 0.207$^\dagger$ & --- & Retained \\
\bottomrule
\end{tabular}\par}
\smallskip
\noindent{\footnotesize $^\dagger$ Cui 2026 reports a throughput metric ($+26.08\%$ more completed tasks, SE $10.3$ pp) rather than an elapsed-time reduction $t$. The reported value $\alpha = 1 - 1/S = 0.207$ is the unscaled ($\psi = 1$) fixed-output consolidation upper bound.}\par
\end{minipage}

**Critical interpretation.** Under Channel B fixed-output consolidation, $\gamma_{\text{equiv}} \equiv 1.0$ for every $S > 1$. Published studies therefore move $\alpha$ (headcount consolidation up to ~40%), **not** $\gamma$. The paradox claim is strengthened by *empirical $\alpha$ being large*, consistent with macro baseline $\alpha = 0.20$.

## 5.2 Robustness: Dell'Acqua (2026) and the jagged frontier

Dell'Acqua et al. (2026, *Organization Science*) document a −19 percentage-point accuracy drop on tasks outside the AI "frontier" — a quality degradation that reduces Channel A's $q$ substantially below 0.90. Whenever workers use AI outside the capability frontier, the replacement channel (A) becomes unprofitable even at $p_{AI} = 0.50$. This supports a *mixed* deployment strategy: augmentation inside the frontier, human-only outside.

## 5.3 Humlum-Vestergaard (2025) as empirical consistency check

Humlum and Vestergaard (2025, NBER WP 33777) document precise null effects on earnings and recorded hours in Denmark during early AI deployment, together with evidence of task reorganization. This does not measure staffing release per se, but is consistent with our Channel B interpretation: in the short run, firms reorganize or consolidate headcount (changing $\alpha$) rather than autonomously replacing (Channel A), and the labor market absorbs the released workers into either reinstatement ($\beta$ rises) or external redeployment that does not register as a separate macro displacement.

![Two-channel empirical bridge: four published AI-assistance studies mapped to implied adoption $\alpha_{\text{implied}}$ under three realization scenarios. Fixed-output consolidation implies $\gamma_{\text{equiv}} = 1$; the empirical variation is in $\alpha$, not $\gamma$.](../figures/fig6_empirical_bridge.png){ width=90% }

# 6. Policy counterfactuals, extensions and discussion

## 6.1 Four policy levers under balanced-budget normalization

The model identifies four macroeconomic levers that lower the consumption threshold $\gamma_C$:

**UBI** (capital-tax-financed transfer to workers): the effective capital MPC rises to $\tilde c_k = c_k + \tau_k (c_\ell - c_k)$. At the canonical US scenario, $\tau_k = 0.15$ yields $\gamma_C^{\text{UBI}} = 2.2491$ (-31.5%).

**Automation tax** (on AI net margin $\gamma - p_{AI}$): redistributes marginal AI rent. At $\tau_{AI} = 0.30$, $\gamma_C^{\text{auto}} = 1.8414$ (-43.9%).

**Reinstatement subsidy** (raises $\beta$ by $\Delta\beta$): lowers both $\gamma_{Y,N}$ and $\gamma_C$. At $\Delta\beta = 0.30$ (i.e., $\beta: 0.30 \to 0.60$), $\gamma_C^{\text{reinst}} = 1.9083$ (-41.9%) while $\gamma_{Y,N}$ falls from $0.925$ to $0.625$.

**CHIPS Act / onshoring** (shifts $m_M$ into $\omega_L$ with $dm_M = -d\omega_L$): lowers both $\gamma_{Y,N}$ and $\partial\gamma_C / \partial p_{AI}$. At $\omega_L : 0.20 \to 0.35$ with $m : 0.45 \to 0.30$, $\gamma_C^{\text{chips}} = 3.0958$ (-5.7%).

*Fiscal comparison note.* The raw-lever elasticities above are directional illustrations, not equal-budget welfare rankings. A full equal-fiscal-cost comparison would require an explicit government-household transfer ledger and is bounded physically by onshoring feasibility ($\Delta \omega_L \le m_M$); we defer it to future work.

![Policy counterfactuals at the canonical US calibration: each lever's effect on $\gamma_C$, together with the unchanged baseline $\gamma_C$ reference. Reinstatement and automation tax deliver the largest raw reductions; onshoring is bounded.](../figures/fig3_policy_counterfactuals.png){ width=85% }

## 6.2 Dynamic AI capex boom offset

Under constant $i_{AI}$, front-loaded AI capex $I_a(\alpha) = I_{a,0} + i_{AI} \alpha Y_0$ can temporarily sustain realized output $y^*$ against the consumption-side contraction. Under the open-economy identity $y^* = C + I_N + NX$, a positive change in realized net output requires $\Delta I_N > -\Delta C - \Delta NX$ — the $\Delta NX$ term matters here because $NX_{AI} = -m_M p_{AI} \alpha$ is simultaneously falling. For baseline $i_{AI} = 0.08$, the offset partly masks the paradox under scenarios with sustained AI capex; the exact timing is scenario-dependent and left for dynamic extensions.

## 6.3 Extensions and robustness

- **Endogenous wages** (Appendix A.3): downward wage flexibility $\eta_w$ *worsens* the contraction via $\gamma_C^{wage}(\eta_w) = \gamma_C^{base} + \eta_w(c_\ell/c_k - 1)$ (Keynes 1936, Ch. 19; Kalecki 1954).
- **Diminishing returns to AI** (Appendix A.4): $\gamma(\alpha) = \gamma_0(1 - \phi\alpha)$ with $\phi \in [0,1]$ (easy tasks replaced first) makes thresholds implicit; numerical solution lowers effective paradox width.
- **Fix A alternative** (Appendix B): marginal labor value $a \cdot w_0$ with $a \in [1, 1/s]$. At the Fix A limit ($a = 1/s$), $\gamma_C$ rises by $(1/s - 1)(1-\beta)$ — the main-text baseline $\gamma = 1$ crosses the output threshold, placing even the US economy in Joint Contraction at baseline parameters. The empirical identification of $a$ is a first-order WP1 priority.

## 6.4 What falsifies the paradox

Three empirical conditions would weaken or invalidate the paradox claim:

1. **Evidence that reinstatement is faster than $\beta = 0.3$ in the short run** — if displaced workers are reabsorbed within 1–2 years into AI-complementary tasks at firm or sector level, the paradox window collapses toward the long-run benchmark.
2. **Threshold elimination condition $\gamma_C \le 1$ at $\gamma = 1$:** the exact inequality is $(1-\beta)(c_\ell/c_k) + [m - \omega_L(c_{AI}/c_k - 1)] \, p_{AI} \le 1$. At the canonical US scenario ($m=0.45$, $p_{AI}=0.50$), the Post-Keynesian MPC range $c_\ell/c_k \in [1.8, 2.5]$ yields $\gamma_C \in [1.41, 1.83] > 1$: the paradox *survives* that entire range. Eliminating the paradox at $\gamma = 1$ holding all other parameters at the baseline requires either $c_\ell/c_k \le 1.125$ (at $c_{AI} = c_\ell$) or $\beta \ge 0.80$ (exact crossing $\approx 0.7982$), or a joint combination satisfying the inequality above.
3. **Evidence that $\omega_L^{\text{AI-sector}}$ exceeds $\omega_L^*$** — if domestic AI supply chains absorb enough displaced wage flow to dominate the leakage, the paradox is self-correcting through industrial policy alone.

Ongoing empirical extraction from Eurostat FIGARO, OECD TiVA, and INS Romania is directly designed to produce the empirical bounds needed to evaluate conditions (1)–(3).

## 6.5 Scope limitations

Four honest limitations:

**(i) Static shock, not dynamics.** The parameters $(\alpha, \beta, \gamma, p_{AI})$ are treated as comparative-static alternatives, not trajectories in time. Dynamic extensions require $(\dot\beta, \dot w, \dot p_{AI})$ equations and transition-path analysis — left for future dynamic work.

**(ii) No monetary policy.** The model omits interest-rate channels and the Zero Lower Bound. Incorporating a Taylor-rule closure or HANK-type monetary transmission (Kaplan, Moll and Violante 2018; Auclert 2019) would partially offset the demand contraction through investment.

**(iii) Government sector omitted.** Fiscal policy is modeled only through policy counterfactuals (UBI, automation tax); automatic stabilizers and public consumption $G$ are not in the baseline.

**(iv) International capital flows omitted.** The open-economy closure handles AI-imported intermediate goods, but not portfolio/capital-account flows that would affect $r_0 K_0$ or $\Pi_N$ in response to AI-sector profits.

Each of these is a candidate extension; none invalidates the core paradox mechanism, which is robust within the stated short-to-medium-run regime.

# 7. Conclusion

We have developed a canonical Post-Keynesian open-economy framework in which AI adoption can simultaneously raise an economy's potential output and contract realized aggregate consumption. The mechanism rests on four empirically measurable asymmetries: (i) MPC heterogeneity between labor and capital income, (ii) import-sensitive AI operating costs, (iii) imperfect short-run labor-market reinstatement, and (iv) AI-sector labor income concentrated in top-decile households.

The paradox is quantitatively most severe in chip-importing economies — EU27 and especially Romania — where open-economy sensitivity $\partial\gamma_C / \partial p_{AI}$ reaches $+0.59$ compared to $+0.15$ in the United States. Under baseline AI productivity $\gamma = 1$, Romania and EU27 sit in **Joint Contraction** regime (both potential output and consumption falling), while the US sits in the **Viable Paradox** zone.

The policy implications are directional and concrete: reinstatement subsidies and AI-sector onshoring (CHIPS Act / European Chips Act) have differentiated effectiveness depending on which margin the economy sits on. For small open economies with high import dependency, industrial policy alone cannot dissolve the paradox — a reinstatement subsidy or targeted redistribution is required. For AI-vendor-heavy large economies, industrial policy is less effective but also less needed.

Read as a macroeconomic policy architecture, the four-lever portfolio specifies the conditions under which a transition toward the centaur economy becomes demand-sustainable — that is, the conditions under which firm-level human–AI complementarity (Channel B) translates into expanding aggregate consumption rather than redistribution-driven contraction. The paradox window identifies when such a transition contracts aggregate demand; the policy levers identify the institutional margins at which reinstatement, domestic sourcing, and redistribution can shift the consumption threshold back under the stated calibrations and feasibility constraints.

The framework is **jurisdiction-neutral**: the same formal structure produces materially different threshold predictions for US, EU, and Romania when calibrated to local input-output data. This makes the model directly applicable to national AI transition strategy, European Chips Act impact assessment, and UEFISCDI / Horizon Europe research grant evaluations.

Three empirical priorities follow from this work: (i) direct extraction of $(\omega_L, \omega_K, m_M, m_D)$ from Eurostat FIGARO and OECD ICIO for US, EU27, and Romania; (ii) measurement of the marginal labor value $a$ in Fix A/Fix B nesting; and (iii) bounding $c_\ell / c_k$ under transition-regime liquidity constraints. All three are tractable with existing national-accounts data and remain priorities for future empirical work.

# References

- Acemoglu, D. (2025). The simple macroeconomics of AI. *Economic Policy*, 40(121). DOI: 10.1093/epolic/eiae042
- Acemoglu, D. and Restrepo, P. (2019). Automation and new tasks: How technology displaces and reinstates labor. *Journal of Economic Perspectives*, 33(2), 3–30. DOI: 10.1257/jep.33.2.3
- Acemoglu, D. and Restrepo, P. (2020). Robots and jobs: Evidence from US labor markets. *Journal of Political Economy*, 128(6), 2188–2244. DOI: 10.1086/705716
- Auclert, A. (2019). Monetary policy and the redistribution channel. *American Economic Review*, 109(6), 2333–2367. DOI: 10.1257/aer.20160137
- Autor, D. (2024). Applying AI to rebuild middle-class jobs. NBER WP 32140.
- Baldwin, R., Freeman, R., and Theodorakopoulos, A. (2023). Hidden Exposure: Measuring US Supply Chain Reliance. *Brookings Papers on Economic Activity*, 54(2), 79–134. DOI: 10.1353/eca.2023.a935416
- Barkai, S. (2020). Declining labor and capital shares. *Journal of Finance*, 75(5), 2421–2463. DOI: 10.1111/jofi.12909
- Bhaduri, A. and Marglin, S. (1990). Unemployment and the real wage: The economic basis for contesting political ideologies. *Cambridge Journal of Economics*, 14(4), 375–393.
- Cadestin, C., Jaax, A., Miroudot, S., and Zürcher, C. (2021). Multinational enterprises and intangible capital. OECD STI Policy Paper No. 118.
- Carvalho, L. and Rezai, A. (2016). Personal income inequality and aggregate demand. *Cambridge Journal of Economics*, 40(2), 491–505. DOI: 10.1093/cje/beu085
- Cui, Z., Demirer, M., Jaffe, S., Musolff, L., Peng, S., and Salz, T. (2026). The effects of generative AI on high-skilled work: Evidence from three field experiments with software developers. *Management Science* (online February 27, 2026). DOI: 10.1287/mnsc.2025.00535
- Dell'Acqua, F., McFowland, E., Mollick, E., Lifshitz-Assaf, H., Kellogg, K. C., Rajendran, S., Krayer, L., Candelon, F., and Lakhani, K. R. (2026). Navigating the jagged technological frontier: Field experimental evidence of the effects of AI on knowledge worker productivity and quality. *Organization Science*. DOI: 10.1287/orsc.2025.21838
- Di Maggio, M., Kermani, A., and Majlesi, K. (2020). Stock market returns and consumption. *Journal of Finance*, 75(6), 3175–3219.
- Draghi, M. (2024). The future of European competitiveness. European Commission Report.
- Fagereng, A., Holm, M. B., and Natvik, G. J. (2021). MPC heterogeneity and household balance sheets. *American Economic Journal: Macroeconomics*, 13(4), 1–54. DOI: 10.1257/mac.20190211
- Humlum, A. and Vestergaard, E. (2025, revised March 2026). Still Waters, Rapid Currents: Early Labor Market Transformation under Generative AI. NBER Working Paper 33777.
- Johnson, R. C. and Noguera, G. (2017). A portrait of trade in value-added over four decades. *Review of Economics and Statistics*, 99(5), 896–911.
- Kaldor, N. (1955). Alternative theories of distribution. *Review of Economic Studies*, 23(2), 83–100.
- Kalecki, M. (1954). *Theory of Economic Dynamics*. Allen & Unwin.
- Kaplan, G., Moll, B., and Violante, G. L. (2018). Monetary policy according to HANK. *American Economic Review*, 108(3), 697–743.
- Kaplan, G. and Violante, G. L. (2014). A model of the consumption response to fiscal stimulus payments. *Econometrica*, 82(4), 1199–1239.
- Karabarbounis, L. and Neiman, B. (2014). The global decline of the labor share. *Quarterly Journal of Economics*, 129(1), 61–103. DOI: 10.1093/qje/qjt032
- Keynes, J. M. (1936). *The General Theory of Employment, Interest and Money*. Palgrave Macmillan.
- Korinek, A. and Stiglitz, J. E. (2019). Artificial intelligence and its implications for income distribution and unemployment. In Agrawal, A., Gans, J., and Goldfarb, A. (eds.), *The Economics of Artificial Intelligence*, NBER / University of Chicago Press.
- Mian, A., Straub, L., and Sufi, A. (2021). Indebted demand. *Quarterly Journal of Economics*, 136(4), 2243–2307. DOI: 10.1093/qje/qjab007
- Noy, S. and Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. *Science*, 381(6654), 187–192. DOI: 10.1126/science.adh2586
- Onaran, Ö. and Galanis, G. (2014). Income distribution and growth: A global model. *Environment and Planning A*, 46(10), 2489–2513.
- Palley, T. I. (2016). Inequality, the financial crisis and stagnation: Competing stories and why they matter. *Real-World Economics Review*, 74, 1–18.
- Peng, S., Kalliamvakou, E., Cihon, P., and Demirer, M. (2023). The impact of AI on developer productivity: Evidence from GitHub Copilot. arXiv:2302.06590.
- Stockhammer, E. and Wildauer, R. (2016). Debt-driven growth? Wealth, distribution and demand in OECD countries. *Cambridge Journal of Economics*, 40(6), 1609–1634.
- Straub, L. (2019). Consumption, savings, and the distribution of permanent income. Working Paper, Harvard University.
- Timmer, M. P., Erumban, A. A., Los, B., Stehrer, R., and de Vries, G. J. (2014). Slicing up global value chains. *Journal of Economic Perspectives*, 28(2), 99–118. DOI: 10.1257/jep.28.2.99
- Tornoreanu, V. (2026). *The Centaur Economy: When AI Efficiency Kills Its Own Demand*. Baden bei Wien, Austria: AAD Intelligence Publishing. [Romanian edition: *Economia Centaurului: Când eficiența Inteligenței Artificiale își distruge propria cerere*, Timișoara, 2026.]
- UN Statistical Division (2025). *System of National Accounts 2025 (SNA 2025)*, especially §§2.55–2.56 and 22.19–22.20 on Consumption of Fixed Capital.


# Appendix A. Formal Propositions, Proofs, and Accounting Ledger

## A.0 Standing hypotheses (H1–H4)

- **(H1) Primitives & numéraire.** $w_0 = 1$, $L_0 = 1$, pre-AI labor share $s \in (0,1)$, $h_0 = 1 - s$, pre-AI output $Y_0 = 1/s$, pre-AI capital income $r_0 K_0 = (1-s)/s$.
- **(H2) MPC ordering.** $0 < c_k \le c_{AI} < c_\ell < 1$ (strict baseline $c_k < c_{AI} < c_\ell$).
- **(H3) AI cost simplex & profitable adoption.** $\alpha \in [0,1]$, $\beta \in [0,1)$, $p_{AI} > 0$, $\gamma \ge p_{AI}$, $\omega_L, \omega_K, m_M, m_D \ge 0$ with $m = m_M + m_D$ and $\omega_L + \omega_K + m = 1$. Let $N \equiv w_0 \alpha L_0 = \alpha$.
- **(H4) Static flows & admissibility.**
  $$W_{\text{use}}(\alpha) = 1 - \alpha(1-\beta),\quad W_{AI}(\alpha) = \omega_L p_{AI} \alpha,\quad \Pi_N(\alpha) = \tfrac{1-s}{s} + \alpha[\gamma - (\omega_L + m) p_{AI}]$$
  $$\bar Y_N(\alpha) = W_{\text{use}} + W_{AI} + \Pi_N,\qquad \bar Y_G(\alpha) = \bar Y_N(\alpha) + m_D p_{AI} \alpha$$
  Static potential consumption $J(\alpha) = c_\ell W_{\text{use}} + c_{AI} W_{AI} + c_k \Pi_N$, weighted MPC $\bar c(\alpha) = J/\bar Y_N$, profit share $h = \Pi_N/\bar Y_N$. Open-economy BM equilibrium:
  $$y^*_{\text{open}}(\alpha) = \frac{A(\alpha)}{D(\alpha)},\qquad A(\alpha) = C_a + I_{a,0} + i_{AI}\alpha Y_0 + i_h \bar Y_N (h - h_0) - m_M p_{AI} \alpha$$
  $$D(\alpha) = 1 - i_u - \bar c(\alpha),\qquad i_u, i_h, i_{AI} \ge 0$$
  Admissible domain $\mathcal{A}_+ = \{\alpha \in [0,1] : W_{\text{use}}, W_{AI}, \Pi_N \ge 0, \bar Y_N > 0\}$.

## A.1 Proposition 1 (viable paradox window & no strict inverted paradox)

Let $\gamma_{Y,N} = (1-\beta) + m p_{AI}$ and $\gamma_C = (1-\beta)\tfrac{c_\ell}{c_k} + [m - \omega_L(\tfrac{c_{AI}}{c_k} - 1)] p_{AI}$. Under (H1)–(H4):

1. The viable paradox zone $\mathcal{P}_N = (\max\{\gamma_{Y,N}, p_{AI}\}, \gamma_C)$ is non-empty iff **both** (i) $(1-\beta)(c_\ell - c_k) > \omega_L p_{AI}(c_{AI} - c_k)$ and (ii) $(1-\beta) c_\ell > (\omega_L c_{AI} + \omega_K c_k) p_{AI}$.
2. On viable adoption $\gamma \ge p_{AI}$, a **strictly inverted paradox** ($\partial\bar Y_N/\partial\alpha < 0$ *and* $\partial J/\partial\alpha > 0$) **cannot exist**.

*Proof sketch.* (1) $\gamma_C > \gamma_{Y,N} \iff c_k(\gamma_C - \gamma_{Y,N}) = (1-\beta)(c_\ell - c_k) - \omega_L p_{AI}(c_{AI} - c_k) > 0$. $\gamma_C > p_{AI} \iff (1-\beta)c_\ell > (\omega_L c_{AI} + \omega_K c_k) p_{AI}$ after algebra using $1 - m = \omega_L + \omega_K$. (2) Assume $\gamma \ge p_{AI}$ and $\partial\bar Y_N/\partial\alpha < 0$, i.e., $\gamma < (1-\beta) + m p_{AI}$. Then $p_{AI} < (1-\beta) + m p_{AI} \Rightarrow 1-\beta > (\omega_L + \omega_K) p_{AI} \ge \omega_L p_{AI}$. Substituting: $c_k(\gamma_C - \gamma_{Y,N}) > \omega_L p_{AI}(c_\ell - c_{AI}) \ge 0$, so $\gamma < \gamma_{Y,N} < \gamma_C$, hence $\partial J/\partial\alpha < 0$, contradicting the hypothesis. $\blacksquare$

## A.2 Proposition 2 (existence, uniqueness, dynamic stability)

Define $\bar\alpha = \inf\{\alpha \in \mathcal{A}_+ : D(\alpha) \le 0\}$. If $D(0) > 0$:

1. On $[0, \bar\alpha) \cap \mathcal{A}_+$, $y^*_{\text{open}}(\alpha) = A/D$ is unique, continuous, and $C^\infty$.
2. Under $\dot y = \kappa(A - Dy)$ with $\kappa > 0$ (fixed $\alpha$), $y^*_{\text{open}}$ is globally asymptotically stable with rate $\kappa D(\alpha) > 0$.
3. **Sufficient global bound.** If $i_u + c_\ell < 1$, then $D(\alpha) \ge 1 - i_u - c_\ell > 0$ on $\mathcal{A}_+$. Economic feasibility $0 < u \le 1$ iff $0 < A(\alpha) \le D(\alpha) \bar Y_N(\alpha)$.

*Proof sketch.* On $\mathcal{A}_+$ the weights $(W_{\text{use}}/\bar Y_N, W_{AI}/\bar Y_N, \Pi_N/\bar Y_N)$ are non-negative and sum to one, so $\bar c(\alpha) \in [c_k, c_\ell]$ is a convex combination. $J, \bar Y_N$ are affine in $\alpha$ with $\bar Y_N > 0$, so $\bar c, D$ are $C^\infty$ rational in $\alpha$. On $[0, \bar\alpha) \cap \mathcal{A}_+$, $D > 0$, so $A - Dy = 0$ has unique $C^\infty$ root $y^* = A/D$. $\dot y = -\kappa D(y - y^*)$ yields $y(t) - y^* = (y_0 - y^*) e^{-\kappa D t} \to 0$. The corrected A.2 multiplier derivative is:
$$D'(\alpha) = -(c_\ell - c_k)\frac{\partial(W_{\text{use}}/\bar Y_N)}{\partial\alpha} - (c_{AI} - c_k)\frac{\partial(W_{AI}/\bar Y_N)}{\partial\alpha}.\qquad \blacksquare$$

## A.3 Proposition 3 (signed cost sensitivity + simplex onshoring dominance)

1. $\partial\gamma_C/\partial p_{AI} = m - \omega_L(c_{AI}/c_k - 1)$, strictly positive iff $m > \omega_L(c_{AI}/c_k - 1)$.
2. Along the simplex $\omega_L + \omega_K + m = 1$: labor onshoring ($dm = -d\omega_L$) yields $d\gamma_C/d\omega_L = -(c_{AI}/c_k) p_{AI}$; capital onshoring ($dm = -d\omega_K$) yields $d\gamma_C/d\omega_K = -p_{AI}$. Labor dominates capital by factor $c_{AI}/c_k > 1$.

*Proof.* Direct partial of $\gamma_C$ in $p_{AI}$. Simplex total differentials: $dm = -d\omega_L$ gives $d\gamma_C = [-1 - (c_{AI}/c_k - 1)]p_{AI}\, d\omega_L = -(c_{AI}/c_k) p_{AI}\, d\omega_L$; $dm = -d\omega_K$ gives $d\gamma_C = -p_{AI}\, d\omega_K$. $\blacksquare$

## A.4 Proposition 4 (exact onshoring monotonicity on $y^*_{\text{open}}$)

Fix $(\alpha, \beta, \gamma, p_{AI}, \omega_L, m_D)$ with $\alpha p_{AI} > 0$ and vary $m_M$ with $d\omega_K = -dm_M$. On $\alpha \in \mathcal{A}_+$ with $D > 0$, $0 < u \le 1$:
$$\boxed{\frac{\partial y^*_{\text{open}}}{\partial m_M} = -\frac{\alpha p_{AI}}{D(\alpha)}\,\big[1 + i_h s - u(\alpha)(\bar c(\alpha) - c_k)\big] < 0.}$$

*Proof.* Let $b \equiv \alpha p_{AI} > 0$. Under $d\omega_K = -dm_M$ with other primitives fixed: $\partial W_{\text{use}}/\partial m_M = \partial W_{AI}/\partial m_M = 0$, $\partial\bar Y_N/\partial m_M = \partial\Pi_N/\partial m_M = -b$. Using $\bar Y_N(h - h_0) = s\bar Y_N - W$ with $W = W_{\text{use}} + W_{AI}$ invariant: $\partial A/\partial m_M = i_h s(-b) - b = -b(1 + i_h s)$. For $D = 1 - i_u - \bar c$: $\partial\bar c/\partial m_M = (c_k(-b)\bar Y_N - J(-b))/\bar Y_N^2 = b(\bar c - c_k)/\bar Y_N$, so $\partial D/\partial m_M = -b(\bar c - c_k)/\bar Y_N$. Quotient rule with $u = y^*_{\text{open}}/\bar Y_N$:
$$\frac{\partial y^*_{\text{open}}}{\partial m_M} = \frac{A' - y^*_{\text{open}} D'}{D} = -\frac{b}{D}\big[1 + i_h s - u(\bar c - c_k)\big].$$
Strict negativity: $\bar c \le c_\ell < 1 \Rightarrow \bar c - c_k < 1$; with $0 < u \le 1$ and $i_h s \ge 0$: $u(\bar c - c_k) < 1 \le 1 + i_h s$. $\blacksquare$

*Numerical verification.* Central finite differences at step $\varepsilon = 10^{-6}$ match the formula to six decimals for all three scenarios:

| Country | $\partial y^*_{\text{open}}/\partial m_M$ (analytical) | Finite diff. |
|---------|-------------:|-------------:|
| United States | $-0.157777$ | $-0.157777$ |
| EU27 | $-0.154577$ | $-0.154577$ |
| Romania | $-0.158993$ | $-0.158993$ |

## A.5 SNA 2025 production and expenditure ledger

Under UN SNA 2025 (§§2.55–2.56, 22.19–22.20), the AI-adoption flows map to national accounts as follows:

- **Resident Consumption of Fixed Capital (CFC).** The quantity $m_D p_{AI} \alpha$ records depreciation of produced AI assets held by a resident economic owner (including a resident foreign-owned affiliate operating domestic hardware). CFC bridges gross and net domestic product ($\bar Y_G = \bar Y_N + m_D p_{AI} \alpha$) and gross and net capital formation ($I_G = I_N + m_D p_{AI} \alpha$). It does **not** enter net exports.
- **Imported intermediate services ($NX_{AI}$).** The quantity $m_M p_{AI} \alpha$ records the value of imported cloud/compute/licensing services. It enters $NX_{AI} = -m_M p_{AI} \alpha$. Depreciation of nonresident hardware owned by a foreign cloud supplier is embedded in the invoice's export price and lands entirely in $m_M$; it is not separately recorded in the domestic accounts.
- **Domestic AI-sector labor and capital ($\omega_L, \omega_K$).** These are standard primary income flows recorded under compensation of employees and gross operating surplus, respectively.

The decomposition is therefore "four-component in cost, three in domestic income": two domestic income shares ($\omega_L$, $\omega_K$) and two non-income leakages ($m_M$, $m_D$).

# Appendix B. Fix A / Fix B production-primitive nesting

**Fix B (main-text baseline, $a = 1$).** Marginal product of labor $= w_0$; legacy capital $K_0$ preserved. Each displaced-and-not-reinstated worker reduces domestic value added by exactly $w_0$.

**Fix A ($a = 1/s$).** Marginal labor value equals the pre-AI average productivity $w_0/s$; the displaced worker contributes a larger share of value added, so adoption reduces $\bar Y_N$ more steeply and the output threshold rises.

**General nesting ($a \in [1, 1/s]$).** With marginal labor value $a w_0$:

- $\bar Y_N^a(\alpha) = \bar Y_N(\alpha) - (a-1)(1-\beta)\alpha$
- $\Pi_N^a(\alpha) = \Pi_N(\alpha) - (a-1)(1-\beta)\alpha$
- $W^a(\alpha) = W(\alpha)$ (labor income unchanged)
- $\gamma_{Y,N}^a = a(1-\beta) + m p_{AI}$
- $\gamma_C^a = \gamma_C^{a=1} + (a-1)(1-\beta)$
- Firm participation: $\gamma \ge p_{AI} + (a-1)(1-\beta)$

**Critical boundary $a^*$.** The value $a^*$ at which $\gamma_{Y,N}^{a^*} = 1$ (assuming $\gamma = 1$) solves $a(1-\beta) + m p_{AI} = 1$, hence $a^* = (1 - m p_{AI})/(1-\beta)$. At the canonical US scenario ($m = 0.45$, $p_{AI} = 0.50$, $\beta = 0.30$): $a^* = 1.1071$. For $a < a^*$ the US scenario remains in the viable paradox zone; for $a > a^*$ it crosses into Joint Contraction in net product.

Empirical identification of $a$ via labor-productivity decomposition is a first-order priority for future empirical work.