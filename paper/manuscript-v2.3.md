---
title: "The AI Productivity Paradox: An Open-Economy Framework for Measuring Transition-Period Demand Risk"
author: |
  | Virgil Tornoreanu, BBA, MSc. DS & BA
  | *Independent researcher, Timișoara, Romania*
  |
  | Dr. Mihai Chiș
  | *Faculty of Physics and Mathematics, West University of Timișoara, Romania*
  |
  | Dr. Cristian Gabriel Bîzoi
  | *Faculty of Economics and Business Administration, West University of Timișoara, Romania*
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
  Python/SymPy pipeline with 273+ automated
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

Yet these empirical measurements are of **augmentation** under assisted conditions with largely preserved quality. Following Tornoreanu (2026), we term the resulting economic configuration — in which human workers and AI operate as a complementary team on the same task bundle — the **centaur economy**, by analogy with the post-1997 human–machine "centaur" chess teams. The macroeconomic question — whether a transition toward a centaur economy can simultaneously expand productive capacity and depress household consumption and aggregate demand — has been raised before in several forms (Section 2.5), but it has not been given an open-economy treatment with separate closed-form thresholds for output and consumption. This paper provides one.

**Our contribution.** We develop a Post-Keynesian framework in the tradition of Bhaduri and Marglin (1990), Kalecki (1954), and Kaldor (1955), augmented by a novel open-economy decomposition of the AI operating cost flow. Our core analytical result is a pair of closed-form thresholds — one for potential output, one for consumption — that identify when an economy enters the *viable paradox zone*: a region of parameter space where AI adoption raises potential net domestic product while contracting realized aggregate consumption. The paradox is strongest in economies with (i) high MPC asymmetry $c_\ell / c_k$ (characteristic of transition periods with limited household saving smoothing), (ii) low reinstatement rate $\beta$ (short-run before labor markets reconfigure), and (iii) high import leakage $m_M$ for AI capital goods (characteristic of chip-importing economies). A single signed sensitivity, $\partial \gamma_C / \partial p_{AI} = m - \omega_L(c_{AI}/c_k - 1)$, summarizes the open-economy exposure.

**Implications.** The framework predicts that short-run AI transition risks are concentrated in the European Union — where chip import dependency reaches 60% (Draghi, 2024) — and especially in peripheral EU economies such as Romania. These are precisely the economies for which the European Chips Act, CHIPS Act onshoring, and targeted reinstatement subsidies are macroeconomically rationalized. At the same time, in autarkic or AI-vendor-heavy economies (notably the United States), the paradox resolves more readily through domestic labor recycling.

**Structure.** Section 2 reviews the relevant literatures on wage-led vs. profit-led demand regimes, MPC heterogeneity, task-based automation, and earlier work linking AI to aggregate demand. Section 3 develops the unified open-economy model. Section 4 calibrates the model to input-output data for the United States, European Union (EU27), and Romania via Eurostat FIGARO, OECD TiVA/ICIO, and national statistical sources. Section 5 presents the empirical bridge from published task-level AI speedups to macro parameters, following Acemoglu-Hulten task-cost aggregation. Section 6 discusses policy counterfactuals and robustness. Section 7 concludes.

# 2. Related literature

## 2.1 Post-Keynesian demand regimes

The theoretical backbone of this paper is the Bhaduri–Marglin (1990) classification of demand regimes into wage-led and profit-led configurations, with the former characterized by $c_\ell - c_k > i_h$ (consumption out of wages dominates profit-driven investment response) and the latter by the reverse. Empirical evaluations have been mixed: Onaran and Galanis (2014) found most mature economies to be wage-led in isolation but profit-led when open-economy trade channels are included; Stockhammer and Wildauer (2016) survey wage-led growth evidence across a broader cross-section. Carvalho and Rezai (2016) and Palley (2016) sharpen the distribution–demand connection by showing that *personal* (rather than only functional) income inequality systematically depresses aggregate demand, consistent with the compositional MPC redistribution channel we isolate here. Our paper contributes to this literature by (i) introducing an AI-specific cost incidence channel that interacts with the demand regime, (ii) formalizing a signed open-economy threshold-sensitivity result, and (iii) connecting the regime boundary to empirically measurable I/O shares.

## 2.2 MPC heterogeneity and the two-agent approach

Kaplan and Violante (2014) establish that aggregate MPC estimates mask substantial household heterogeneity: wealthy hand-to-mouth households exhibit MPCs close to permanent-income consumers on wealth shocks but respond strongly to liquidity shocks. Di Maggio, Kermani and Majlesi (2020, *Journal of Finance*) distinguish MPCs out of unrealized capital gains (~0.03–0.05) from dividend distributions (~0.25–0.35), providing the empirical foundation for our capital-MPC calibration $c_k$. Fagereng, Holm and Natvik (2021, *AEJ: Macroeconomics*) exploit Norwegian lottery data to document strong MPC heterogeneity, with top-decile households exhibiting MPCs in the 0.20–0.40 range — our calibration point for $c_{AI}$ (AI-sector workers in the top-decile income distribution). Mian, Straub and Sufi (2021, *QJE*) show that persistent redistribution toward high-savers depresses aggregate demand via an "indebted demand" mechanism, which maps directly onto the compositional shift from $c_\ell$ to $c_k$ that drives our paradox window. Kaplan, Moll and Violante (2018, *AER*) extend the heterogeneous-agent framework to monetary policy; Auclert (2019, *AER*) decomposes monetary transmission through MPC heterogeneity channels. Straub (2019) emphasizes permanent-income smoothing, which we incorporate in our long-run counterfactual.

## 2.3 Task-based automation and AI productivity

Acemoglu and Restrepo (2019, *JEP*; 2020, *JPE*) formalize the displacement–reinstatement task framework that we adopt for the $\alpha$–$\beta$ structure. Acemoglu (2025, *Economic Policy*) applies Hulten-style aggregation to task-level cost savings, deriving the $+0.53\%$–$+0.66\%$ ten-year TFP uplift from AI. Autor (2024) distinguishes between the labor-share and task-content effects of automation. The empirical AI-task-speedup studies we draw on are Noy and Zhang (2023, *Science*), Peng et al. (2023) on Copilot, Dell'Acqua et al. (2026, *Organization Science*) on BCG consultants, and Cui et al. (2026, *Management Science*) covering three enterprise field experiments. Humlum and Vestergaard (2025) provide Danish field evidence that early AI deployment produces only small wage and hours effects — a finding we interpret as consistent with Channel A (replacement) proceeding slowly while Channel B (augmentation-driven consolidation) proceeds faster. Channel B formalizes the firm-level mechanism that would operate during a transition toward the centaur economy: with output held fixed, the model maps the human–AI productivity gain to a reduction in required labor input rather than to higher output per worker.

## 2.4 Open-economy value chains and input-output decomposition

Our open-economy calibration builds on the global value chain literature. Timmer, Erumban, Los, Stehrer and de Vries (2014, *JEP*) develop the WIOD methodology for decomposing final demand into domestic and foreign value added. Johnson and Noguera (2017, *REStat*) refine the TiVA aggregation. Baldwin, Freeman and Theodorakopoulos (2023, *BPEA* / NBER WP 31820) document hidden foreign value-added exposure in ICT and semiconductor supply chains — the empirical grounding for our $m_M$ calibration. Cadestin, Jaax, Miroudot and Zürcher (2021, OECD STI Policy Paper 118) separate intangible capital flows in electronics GVCs. Karabarbounis and Neiman (2014, *QJE*) and Barkai (2020, *Journal of Finance*) provide the labor-share and pure-profit decomposition framework for capital-income calibration. Korinek and Stiglitz (2019) frame the overall AI distribution question.

## 2.5 AI, automation and aggregate demand

The proposition that automation can erode the demand on which it depends has clear antecedents, and our framework should be read as an extension of that line of work rather than as its origin. Ford (2009) gives an early non-formal statement: workers displaced by automation are also the consumers whose spending sustains the firms that automate. Gries and Naudé (2018) provide the first formal treatment we are aware of in the AI context, incorporating AI-facilitated automation into a product-variety growth model modified to allow for demand-side constraints. Gries and Naudé (2020, published 2024) abandon the representative-household assumption in a semi-endogenous growth model and show that AI automation can lower the labor income share whatever the elasticity of substitution between AI and labor, and that when this elasticity is high AI reduces aggregate demand and slows GDP growth despite the positive technology shock. Brynjolfsson (2022) argues that the *direction* of AI development --- human-like automation versus augmentation --- determines how the gains are distributed, which is the microeconomic premise behind the centaur configuration discussed in Section 1.

Three recent contributions are closest to ours. Hemenway Falk and Tsoukalas (2026) model a demand externality in a closed one-sector game: each firm captures the full cost saving from automation but bears only a fraction of the resulting demand loss, so competitive firms automate beyond the cooperative optimum, and a Pigouvian automation tax restores it. Fornaro and Wolf (2026) obtain the same qualitative tension in a closed economy with nominal rigidities and non-homothetic preferences in the spirit of Mian, Straub and Sufi (2021): automation raises productivity and potential output but lowers the income share of workers, who have a high propensity to consume, so that advances in AI may depress aggregate demand and produce a slump. They show that monetary policy alone may be constrained by a worsened inflation--employment trade-off and by the zero lower bound, and that employment subsidies or cuts in labor taxes can complement it --- an instrument close in spirit to the reinstatement lever $\beta$ examined in Section 6. Mitu (2026) proposes, in a conceptual review, a *distributional absorption threshold*, defined as the point at which AI-related productivity growth outpaces the growth of broadly distributed real purchasing power and household consumption; the threshold is presented as an analytical construct, without a formal model or calibration.

Our framework differs from this literature in three respects. First, it is an **open-economy** framework: the AI operating cost is split into a four-component simplex with an explicit import leakage $m_M$, so the same technology shock with the same productivity places economies in different regimes depending on where AI payments flow. Hemenway Falk and Tsoukalas (2026) and Fornaro and Wolf (2026) work explicitly in a closed sector and a closed economy respectively, with automation services purchased domestically; the Gries--Naudé models contain no trade block; and Mitu (2026) discusses external demand only as a possible absorption channel. Second, it delivers **two separate closed-form thresholds** --- $\gamma_{Y,N}$ for potential net output and $\gamma_C$ for consumption --- whose gap defines the paradox window, under a Post-Keynesian Bhaduri--Marglin closure rather than a growth-model, New Keynesian or strategic-interaction setting. Third, the thresholds are expressed in **input-output shares** that can be extracted from national accounts, which makes the regime boundary an empirical object.

The wedge between private and social adoption in Section 4.4 (Propositions 7* and 8C) is related to the over-automation result of Hemenway Falk and Tsoukalas (2026), and both lead to a Pigouvian instrument. The mechanisms are distinct: theirs arises from strategic interaction among firms sharing a demand pool, ours from aggregate MPC asymmetry and import leakage. The open-economy term $m_M p_{AI}/c_k$ in Proposition 8* has no counterpart in a closed-sector setting.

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

Target length: ~5 pages (manuscript). Appendix C draft follows separately.

---

## 4.4 Endogenous AI productivity γ(α)

Sections 3–4.3 treat the AI productivity multiplier γ as a scalar exogenous parameter. Under that assumption, Propositions 1–4 yield two **productivity thresholds** (γ_Y,N and γ_C) that are invariant to the adoption share α. This isolates the comparative statics but ignores a central empirical pattern documented in the task-based automation literature: productivity gains from AI are heterogeneous across tasks (Acemoglu and Restrepo, 2018, 2022; Autor, 2022), and firms rationally automate the most productive tasks first (Zeira, 1998).

This section extends the framework by allowing γ to depend on α through a **task continuum with diminishing returns**. The result is a transformation of the paradox window from a vertical strip in (γ, α) space to a bounded region in α space alone — with three new interpretive gains:

1. **Social and private adoption optima become distinct.** Replacing scalar γ with an endogenous γ(α) yields three adoption thresholds (α_J*, α*, α_firm) that correspond to three distinct welfare criteria. Under empirically plausible conditions these are strictly ordered and the gaps between them quantify three distinct market failures.

2. **The paradox window has an upper bound.** Under scalar γ, the paradox regime holds for all α where γ $\in$ (γ_Y,N, γ_C). Under endogenous γ(α), the regime bounds turn into bounded intervals of α itself. For US baseline calibrations, the consumption-reducing regime holds across the entire adoption range (α_J* = 0 corner), not merely in a window.

3. **The impact-demand gap between social and firm adoption decomposes cleanly.** The static impact-demand gap L_D between α^opt and α_firm splits exactly into two terms (Prop 8B, §4.4.6): a consumption contribution L_J from MPC asymmetry and an import contribution L_NX from foreign leakage.

### 4.4.1 Setup: task continuum with Hardy–Littlewood reparameterization

Let x $\in$ [0, 1] index tasks in descending order of AI productivity advantage, with task-level AI productivity γ(x) in wage units. Let f(x) be the task-weight density. Firms rationally adopt AI on tasks x $\in$ [0, α] (cheapest-to-replace first).

Rather than specify f(x) empirically (which would require micro-data on task-level wage shares), we adopt the **wage-bill quantile reparameterization** (per the Hardy–Littlewood decreasing rearrangement): let u $\in$ [0, 1] be the pre-AI wage-bill quantile. Under this reparameterization, f(u) $\equiv$ 1 holds exactly without loss of generality — heterogeneous task weights are absorbed into the curvature of the rearranged γ̃(u). The adoption parameter α is then literally the fraction of pre-AI wage bill displaced, which coincides with v2.0's N = $w_0 \alpha L_0$ scaling for homogeneous-wage tasks.

We maintain v2.0's linear-task fixed-price aggregation assumption (consistent with Kaleckian Post-Keynesian tradition; Lavoie, 2014, Ch. 4), noting that Acemoglu and Restrepo's CES task aggregator with σ < $\infty$ would introduce task complementarity and is left as a robustness check.

The aggregate productivity under adoption α is:

$$\bar\gamma(\alpha) = \frac{1}{\alpha}\int_0^\alpha \gamma(u)\,du.$$

### 4.4.2 Three adoption thresholds

Replacing scalar γ in the v2.0 derivatives with endogenous γ̄(α) yields:

$$\frac{\partial Y_N}{\partial \alpha} = w_0 L_0 \left[\gamma(\alpha) - \gamma_{Y,N}\right], \qquad \frac{\partial C}{\partial \alpha} = w_0 L_0 c_k \left[\gamma(\alpha) - \gamma_C\right].$$

The marginal productivity γ(α) is strictly decreasing in α (by the task-ordering convention). The signs of these derivatives change at the α values solving γ(α) = γ_Y,N and γ(α) = γ_C respectively.

**Proposition 5*** (nonparametric; proof in Appendix C.1): Under continuous and strictly decreasing γ(x) with γ(0) > γ_Y,N > γ(1), there exists a unique α* $\in$ (0, 1) satisfying γ(α*) = γ_Y,N. Potential net output Y_N(α) attains its global maximum at α*.

**Proposition 6*** (nonparametric, clamped; proof in Appendix C.2): The social consumption optimum α_J* = clip($\gamma^{-1}$(γ_C), 0, 1) is strictly less than α* whenever γ_C > γ_Y,N and both roots are interior. If γ_C $\ge$ γ(0) the clamp binds at 0 (consumption falls from the first unit of adoption).

**Proposition 7*** (three-threshold ordering; proof in Appendix C.3): Define the private equilibrium adoption α_firm = clip($\gamma^{-1}$(p_AI), 0, 1). Under the standard condition γ_C > γ_Y,N > p_AI, the three thresholds are weakly ordered:

$$\alpha_J^* \leq \alpha^* \leq \alpha_{\text{firm}},$$

with the inequalities strict whenever at least one of the corresponding roots is interior in (0, 1). The **market failure gap** α_firm − α* > 0 corresponds to the **net-output / leakage externality** (γ_Y,N − p_AI = (1−β) − (1−m)p_AI): firms ignore wage reinstatement failure and foreign leakage when computing their private marginal return. The **prudence gap** α* − α_J* $\ge$ 0 corresponds to the **consumption-MPC externality** (γ_C − γ_Y,N): even at the social output peak, the MPC asymmetry between displaced workers and AI-shareholder recipients means aggregate consumption already falls.

### 4.4.3 Empirical calibration

We calibrate γ(α) using **five anchor points from four published task-level AI productivity studies** (two from Dell'Acqua et al.'s within- and outside-frontier results), mapped to the Channel-A theoretical envelope via Section 5.1's bridge: Peng (2023), Noy and Zhang (2023), Cui et al. (2026), and Dell'Acqua et al. (2026, two points). We fit four functional forms by nonlinear least-squares (Linear, Exponential, Power law, Logistic). Anchors are ordered by descending AI productivity (Noy–Zhang at u=0.30 preceding Dell'Acqua within-frontier at u=0.40). The Linear form fits with RMSE **0.093**; all four forms yield γ(0) $\in$ [2.41, 2.78] and γ(1) $\in$ [0.21, 0.70] (Form B highest at γ(0) = 2.78; Logistic reports its asymptote γ_max = 4.54 and must be distinguished from its endpoint γ(0) = 2.65).

**Figure 7** displays the five empirical anchors and the four fitted curves. The bootstrap-estimated median α* at US baseline (γ_Y,N = 0.925) across the four forms is 0.68–0.70 (90% CI including boundary resamples: [0.56, 1.00]) — less than the firm equilibrium α_firm $\approx$ 0.87, implying a market failure gap of ~0.19 (19 percentage points).

### 4.4.4 Welfare functional and Proposition 8

**Proposition 8*** (static open-economy welfare; proof in Appendix C.4): Under the Kaleckian impact-demand criterion $D_{\text{open}}(\alpha) := J(\alpha) + I_a + NX(\alpha)$, with $\gamma_{C,\text{open}} := \gamma_C + m_M \cdot p_{AI}/c_k$ the **open-economy consumption threshold** adjusted for foreign leakage, the maximizer $\alpha^{\text{opt}}$ of $D_{\text{open}}$ on $[0,1]$ is

$$\alpha^{\text{opt}} = \begin{cases} 0 & \text{if } \gamma_{C,\text{open}} \ge \gamma(0), \\ \text{the unique interior root of } \gamma(\alpha) = \gamma_{C,\text{open}} & \text{if } \gamma(1) < \gamma_{C,\text{open}} < \gamma(0), \\ 1 & \text{if } \gamma_{C,\text{open}} \le \gamma(1). \end{cases}$$

The interior-root equality uses $dD_{\text{open}}/d\alpha = w_0 L_0 c_k \cdot [\gamma(\alpha) - \gamma_{C,\text{open}}]$; the two corners follow directly from the sign of this derivative on $[0,1]$. (Impact demand is the first-round demand injection; a full Bhaduri–Marglin realized-output numerical check is left for future work.)

**Proposition 8A** (four-threshold ordering; proof in Appendix C.5): Under standard conditions, the four thresholds are ordered:

$$\alpha^{\text{opt}} \leq \alpha_J^* \leq \alpha^* \leq \alpha_{\text{firm}}.$$

This extends Proposition 7* by adding the leakage-adjusted social optimum as the **most restrictive** threshold (most conservative social adoption level).

### 4.4.5 Three-country calibration (US, EU27, Romania)

Table 4a (below) reports the four thresholds under the empirical γ(α) calibration for all three economies. Across all four functional forms the endpoint satisfies γ(0) < 2.784 (the display [2.41, 2.78] is a two-decimal approximation). Since each country's γ_C $\ge$ 3.095 > 2.784 > γ(0), the sign of $J'(\alpha) = w_0 L_0 c_k [\gamma(\alpha) - \gamma_C]$ is negative on (0,1], hence α_J* = 0. Similarly, γ_{C,open} $\ge$ 4.533 > γ(0), so $D_{\text{open}}'(\alpha) = w_0 L_0 c_k [\gamma(\alpha) - \gamma_{C,\text{open}}]$ is negative on (0,1], hence α^opt = 0. In every case the corner is derived from the derivative sign, not from an interior root. The static impact-demand social optimum is **zero AI adoption** given current cloud-import dependencies and MPC asymmetry.

**Table 4a** — Cross-country adoption thresholds under empirical γ(α) (Form A fit, γ_max=2.411, γ_min=0.214). Romania uses its canonical v2.0 MPCs ($c_\ell$=0.60, c_AI=0.35, c_k=0.15), distinct from US/EU27 ($c_\ell$=0.55, c_AI=0.30, c_k=0.12). Values from `metrics_v3.json`; rounded from unrounded computations.

| Country | γ_Y,N | γ_C | γ_C,open | α_opt | α_J* | α* | α_firm | Market failure gap |
|---|---|---|---|---|---|---|---|---|
| United States | 0.925 | 3.283 | 4.533 | 0 | 0 | 0.676 | 0.870 | 0.194 |
| EU27 | 1.025 | 3.421 | 5.504 | 0 | 0 | 0.631 | 0.870 | 0.239 |
| Romania | 1.075 | 3.095 | **5.095** | 0 | 0 | 0.608 | 0.870 | 0.262 |

**Figure 8** shows how the paradox trajectory shifts from linear (v2.0 constant γ) to quadratic (v3.0 endogenous γ) under US baseline. **Figure 9** shows Romania's Paradox-regime evolution at α = 0.0, 0.3, 0.7 under endogenous γ (potential net output expands to α* = 0.608 while static consumption and impact demand contract across all α > 0).

### 4.4.6 Impact-demand loss and policy channels

**Proposition 8B** (exact two-term decomposition; proof in Appendix C.6): The impact-demand loss between $\alpha^{\text{opt}}$ and private adoption α_firm decomposes exactly as:

$$L_D = L_J + L_{NX},$$

where L_J is the consumption-MPC component (depending on c_k·$\int$[γ_C − γ(u)]du) and L_NX is the foreign-leakage component (m_M·p_AI·(α_firm − $\alpha^{\text{opt}}$)). 

For US at γ_max = 2.5 (stylized): **L_J = 0.2140 (58.8%) + L_NX = 0.1500 (41.2%) = L_D = 0.3640**·$w_0 L_0$. Under the empirical Form A fit (γ_max = 2.411, α_firm = 0.870), cross-country loss shares diverge:

| Country | L_J (consumption-MPC) | L_NX (leakage) | L_D total | Larger channel |
|---|---|---|---|---|
| US | 0.1908 (**59.4%**) | 0.1305 (40.6%) | 0.3213 | Consumption |
| EU27 | 0.2051 (48.5%) | 0.2174 (**51.5%**) | 0.4226 | Near 50/50, slight leakage edge |
| Romania | 0.2139 (45.0%) | 0.2609 (**55.0%**) | 0.4748 | Leakage |

The US remains consumption-larger, while EU27 and Romania are leakage-larger under the updated empirical calibration — reflecting their higher m_M (0.50 and 0.60 respectively, vs. US 0.30).

**Policy implication**: the larger loss-share channel **differs by country**: consumption-MPC asymmetry in the US, foreign leakage in EU27 and Romania. The loss shares characterize channel magnitudes only. They do not translate into a welfare ranking of policy instruments — one-percentage-point shifts in β and in m_M (reallocated to domestic capital) produce nearly identical impact-demand gains per $W_0 \alpha$ at the current private adoption rate (e.g., for the US, $\approx 0.0055$ from Δβ = +0.01 versus $\approx 0.0056$ from Δm_M = −0.01; for Romania, $\approx 0.0060$ versus $\approx 0.00575$), with the ordering occasionally reversing the one suggested by loss shares. The channels available to policy are:

1. **$\beta\uparrow$ (short-run labor reinstatement)** — a one-unit increase in β lowers γ_C by $c_\ell/c_k$ (equivalently, a one-percentage-point increase in β lowers γ_C by $0.01 \cdot c_\ell/c_k$), attacking the MPC-asymmetry channel
2. **$m_M\downarrow$ (sovereign cloud / CHIPS-equivalent policies)** — reallocating one unit of m_M to domestic capital (so m = m_M + m_D and the leakage term both fall) lowers γ_{C,open} by $p_{AI}(1 + 1/c_k)$ (equivalently, by $0.01 \cdot p_{AI}(1 + 1/c_k)$ per percentage point), attacking the leakage channel
3. **$\omega_L\uparrow$ (local labor share of AI cost)** — affects both γ_C and γ_Y,N
4. **Pigouvian τ_AI** — aligns α_firm with $\alpha^{\text{opt}}$ via Prop 8C but does not shift $\alpha^{\text{opt}}$ itself under the corner regime; complementary to $\beta\uparrow$

A full policy-instrument ranking would require specifying feasible reallocations and their implementation costs, which is beyond the scope of this static exercise.

**Policy threshold $\beta_{\text{safe}}$**: The reintegration rate at which a positive safe adoption window opens (γ_C(β) = γ_max) is $\beta_{\text{safe}}$. For US at γ_max = 2.5: **$\beta_{\text{safe}}$ = 0.471** (+17.1pp from baseline β = 0.30). For Romania at γ_max = 2.5: **$\beta_{\text{safe}}$ = 0.449** (+14.9pp; lower than US because Romania has lower $c_\ell / c_k$ = 4.00 vs. US 4.58 — a smaller MPC asymmetry to overcome). Across γ_max $\in$ [2.0, 3.0], $\beta_{\text{safe}}$ ranges in [36%, 58%] for US and [34%, 56%] for Romania.

**Proposition 8C** (first-best Pigouvian tax; proof in Appendix C.7): The tax τ_AI* that aligns private adoption with the social optimum is:

$$\tau_{AI}^* = (\gamma_C - p_{AI}) + \frac{m_M \cdot p_{AI}}{c_k}.$$

For US at hypothetical γ_max = 5.0 (where α_opt > 0): τ_AI* = **4.03** = 2.78 (consumption-MPC) + 1.25 (leakage). Consumption component is 69% of the tax, leakage 31% — consistent with Prop 8B's 58.8%/41.2% impact-demand loss share.

### 4.4.7 Robustness and limitations

- The empirical calibration uses five anchor points from four published studies with RMSE $\approx$ 0.06–0.09 across four functional forms, indicating reasonable fit across forms given the illustrative stylized u-coordinates. The calibration should be understood as **illustrative nonlinear least-squares** on stylized u-coordinates, not as a full O*NET-anchored structural estimate (an O*NET/BLS wage-bill-weighted calibration is planned for v2.3).
- The Channel-A autonomous-replacement interpretation relaxes v2.0 Section 5.1's fixed-output parity (γ = q $\le$ 1) and should be understood as a theoretical envelope rather than a direct empirical observation.
- The Kaleckian linear-task aggregation assumption (constant markup, perfectly substitutable task outputs) is a well-established post-Keynesian simplification (Lavoie 2014, Ch. 5). Extension to CES task aggregation (Acemoglu-Restrepo 2018) with finite elasticity of substitution σ is flagged as future work.
- The corner regime finding (α_J* = α_opt = 0 for all three economies) is robust across the four functional forms and the γ_max envelope [2.0, 3.0], but assumes current cloud-import structures. A future γ_max > γ_C,open (likely requiring breakthrough general-purpose AI) could open positive social adoption windows.

![Empirical γ(α) fit: five O*NET-anchored data points and four fitted functional forms (Linear, Exponential, Power Law, Logistic) across the task-productivity continuum.](../figures/fig7.png){ width=85% }

![Panel (a): paradox trajectory under v2.0 scalar γ (linear in α). Panel (b): v3.0 endogenous γ(α) with α_J*, α* and α_firm thresholds marked.](../figures/fig8.png){ width=95% }

![Romania Paradox-regime evolution under endogenous γ(α): potential net output expands up to α* = 0.608 while static consumption and impact demand contract across all α > 0.](../figures/fig9.png){ width=95% }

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

Five honest limitations:

**(i) Static shock, not dynamics.** The parameters $(\alpha, \beta, \gamma, p_{AI})$ are treated as comparative-static alternatives, not trajectories in time. Dynamic extensions require $(\dot\beta, \dot w, \dot p_{AI})$ equations and transition-path analysis — left for future dynamic work.

**(ii) No monetary policy.** The model omits interest-rate channels and the Zero Lower Bound. Incorporating a Taylor-rule closure or HANK-type monetary transmission (Kaplan, Moll and Violante 2018; Auclert 2019) would partially offset the demand contraction through investment. Fornaro and Wolf (2026) analyze exactly this margin in a closed economy and find that monetary policy alone may be insufficient.

**(iii) Government sector omitted.** Fiscal policy is modeled only through policy counterfactuals (UBI, automation tax); automatic stabilizers and public consumption $G$ are not in the baseline.

**(iv) International capital flows omitted.** The open-economy closure handles AI-imported intermediate goods, but not portfolio/capital-account flows that would affect $r_0 K_0$ or $\Pi_N$ in response to AI-sector profits.

**(v) Impact demand is not welfare.** The "social optimum" of Section 4.4 maximizes a Kaleckian impact-demand criterion. It is narrower than a welfare criterion: it places no value on leisure, product variety, quality improvements or long-run growth effects of AI. The corner result $\alpha^{\text{opt}} = 0$ should therefore be read as a statement about transition-period demand under current import dependencies, not as a claim that zero AI adoption is socially desirable.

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

**Additional references introduced in v2.2 (endogenous γ(α) extension):**

- Acemoglu, D., and P. Restrepo (2018). "The Race between Man and Machine: Implications of Technology for Growth, Factor Shares, and Employment." *American Economic Review* 108(6).
- Hardy, G. H., J. E. Littlewood, and G. Pólya (1934). *Inequalities*. Cambridge: Cambridge University Press. Chapter X (decreasing rearrangements).
- Lieb, E. H., and M. Loss (2001). *Analysis*, 2nd ed. Graduate Studies in Mathematics vol. 14. Providence: American Mathematical Society. Theorem 1.14 (rearrangement inequality).
- Acemoglu, D., and P. Restrepo (2022). "Tasks, Automation, and the Rise in U.S. Wage Inequality." *Econometrica* 90(5).
- Arrow, K. J. (1962). "The Economic Implications of Learning by Doing." *Review of Economic Studies* 29(3).
- Autor, D. (2022). "The Labor Market Impacts of Technological Change: From Unbridled Enthusiasm to Qualified Optimism to Vast Uncertainty." Hamilton Project / Brookings.
- Brynjolfsson, E., D. Li, and L. R. Raymond (2025). "Generative AI at Work." *Quarterly Journal of Economics* 140(2).
- Dell'Acqua, F. et al. (2026). "Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of AI on Knowledge Worker Productivity and Quality." *Organization Science*.
- Hein, E., and A. Tarassow (2010). "Distribution, aggregate demand and productivity growth." *Cambridge Journal of Economics* 34(4).
- Kaldor, N. (1966). *Causes of the Slow Rate of Economic Growth of the United Kingdom*. Cambridge: Cambridge University Press.
- Korinek, A., and D. Suh (2024). "Scenarios for the Transition to AGI." NBER Working Paper 32255.
- Noy, S., and W. Zhang (2023). "Experimental evidence on the productivity effects of generative artificial intelligence." *Science* 381.
- Peng, S. et al. (2023). "The Impact of AI on Developer Productivity: Evidence from GitHub Copilot." arXiv:2302.06590.
- Tavani, D., and L. Zamparelli (2017). "Endogenous Technical Change in Alternative Theories of Growth and Distribution." *Journal of Economic Surveys* 31(5).
- Verdoorn, P. J. (1949). "Fattori che regolano lo sviluppo della produttività del lavoro." *L'industria* 1 (English translation 2002).
- Zeira, J. (1998). "Workers, Machines, and Economic Growth." *Quarterly Journal of Economics* 113(4).


**Additional references introduced in v2.3 (prior work on AI and aggregate demand):**

- Brynjolfsson, E. (2022). "The Turing Trap: The Promise & Peril of Human-Like Artificial Intelligence." *Daedalus* 151(2), 272–287.
- Ford, M. (2009). *The Lights in the Tunnel: Automation, Accelerating Technology and the Economy of the Future*. Acculant Publishing.
- Fornaro, L., and M. Wolf (2026). "Macroeconomic Policies for AI." Universitat Pompeu Fabra, Economics Working Paper No. 1943 (April 2026); also CEPR Discussion Paper No. 21412.
- Gries, T., and W. Naudé (2018). "Artificial Intelligence, Jobs, Inequality and Productivity: Does Aggregate Demand Matter?" IZA Discussion Paper No. 12005.
- Gries, T., and W. Naudé (2020). "Artificial Intelligence, Income Distribution and Economic Growth." IZA Discussion Paper No. 13606. Published in W. Naudé, T. Gries, and N. Dimitri (eds.), *Artificial Intelligence: Economic Perspectives and Models*, Cambridge University Press, 2024.
- Hemenway Falk, B., and G. Tsoukalas (2026). "The AI Layoff Trap." arXiv:2603.20617 (v4, November 2026).
- Mitu, N. E. (2026). "Artificial Intelligence, Labour Income and Effective Demand: A Theoretical Framework for the Distributional Absorption Threshold of AI-Induced Productivity." *Encyclopedia* 6(7), 156. DOI: 10.3390/encyclopedia6070156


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

Empirical identification of $a$ via labor-productivity decomposition is a first-order priority for future empirical work.Target length: ~8 pages (manuscript). Formal theorem-proof style consistent with v2.0 Appendix A.

---

# Appendix C. Formal Proofs for Endogenous AI Productivity Model

This appendix provides the formal proofs for Propositions 5*–8* introduced in Section 4.4. Throughout, we assume:

- γ: [0, 1] $\to$ $\mathbb{R}_+$ is continuous and strictly decreasing (task-ordering convention)
- γ_Y,N, γ_C, p_AI > 0 are the thresholds defined in Section 4.1 (v2.0 notation preserved)
- The wage-bill quantile reparameterization is in force: f(u) $\equiv$ 1 (Hardy–Littlewood decreasing rearrangement; proof in C.0)
- Linear-task Kaleckian aggregation (CES extension deferred to robustness)

## C.0 Lemma (Hardy–Littlewood for f(u) $\equiv$ 1 WLOG)

Let the original task space I have a wage-bill probability measure μ_W normalized to μ_W(I) = 1 (equivalently, w_i / W_0 is the wage-bill share of task i, with Σ w_i / W_0 = 1). Define the decreasing rearrangement γ̃: [0, 1] $\to$ $\mathbb{R}_+$ by:

$$\tilde\gamma(u) := \inf\{g \geq 0 : \mu_W(\{i : \gamma_i > g\}) \leq u\}.$$

Then γ̃ is weakly decreasing on [0, 1] (strictly decreasing under atomless μ_W) and preserves the integral:

$$\int_0^\alpha \tilde\gamma(u)\,du = \text{(the maximum of)} \int_{A \subseteq I,\, \mu_W(A) = \alpha} \gamma_i\,d\mu_W(i)$$

over measurable subsets A of total wage-bill share α. Under atomless μ_W, this maximum is uniquely attained by the top-γ set, consistent with firms adopting cheapest-to-replace (highest-γ) tasks first.

**Proof**: Hardy, Littlewood & Pólya (1934, *Inequalities*, Cambridge University Press, Ch. X) decreasing rearrangement inequality applied to the pre-image wage-bill probability measure. See also Lieb & Loss (2001, *Analysis*, 2nd ed., AMS, Theorem 1.14) for a modern exposition in L^p framework.

**Corollary**: In u-coordinates the task-weight density f(u) $\equiv$ 1. Macroscopic equations use N(α) = $w_0$ $L_0$ α (consistent with v2.0 N definition for atomic task weights).

## C.1 Proposition 5* — Social output peak

**Statement**: Under C.0 setup with γ(0) > γ_Y,N > γ(1), there exists a unique α* $\in$ (0, 1) such that γ(α*) = γ_Y,N. The potential net output Y_N(α) attains its global interior maximum at α*.

**Proof**:

From Section 4.1 under endogenous γ(α):

$$Y_N(\alpha) = Y_0 + w_0 L_0 \int_0^\alpha [\gamma(u) - \gamma_{Y,N}]\,du.$$

Differentiating:

$$\frac{dY_N}{d\alpha} = w_0 L_0 \left[\gamma(\alpha) - \gamma_{Y,N}\right].$$

Since γ is continuous and strictly decreasing, γ(α) − γ_Y,N is continuous and strictly decreasing in α. By the hypothesis γ(0) > γ_Y,N > γ(1), the Intermediate Value Theorem yields a unique α* $\in$ (0, 1) where γ(α*) = γ_Y,N, hence dY_N/dα|_α* = 0. Strict monotonicity of γ gives:

- dY_N/dα > 0 for α < α* (Y_N strictly increasing)
- dY_N/dα < 0 for α > α* (Y_N strictly decreasing)

Therefore Y_N attains its unique interior maximum at α*. $\blacksquare$

**Boundary cases** (direct from strict monotonicity):
- γ(0) $\le$ γ_Y,N $\implies$ α* = 0 (Y_N is monotonically decreasing; no interior maximum)
- γ(1) $\ge$ γ_Y,N $\implies$ α* = 1 (Y_N is monotonically increasing; peak at full adoption)

## C.2 Proposition 6* — Social consumption peak (clamped)

**Statement**: Define α_J* := clip($\gamma^{-1}$(γ_C), 0, 1), where $\gamma^{-1}$ denotes the inverse of γ on its range [γ(1), γ(0)]. Under γ_C > γ_Y,N (standard; sufficient condition (1−β)($c_\ell$ − c_k) > ω_L(c_AI − c_k)·p_AI from v2.0 Prop 1(1)), three mutually exclusive cases hold:

- **Case A (interior)**: γ(1) < γ_C < γ(0) $\implies$ α_J* $\in$ (0, 1) is the unique interior root of γ(α) = γ_C
- **Case B (corner)**: γ_C $\ge$ γ(0) $\implies$ α_J* = 0 (consumption falls from the first unit adopted)
- **Case C (saturated)**: γ_C $\le$ γ(1) $\implies$ α_J* = 1 (consumption rises monotonically to full adoption)

**Proof**: Analogous to C.1, applied to the consumption derivative:

$$\frac{dC}{d\alpha} = w_0 L_0 c_k \left[\gamma(\alpha) - \gamma_C\right].$$

Since c_k > 0, the sign of dC/dα coincides with sign(γ(α) − γ_C). Apply IVT and strict monotonicity of γ. The clamp handles Cases B and C by returning the appropriate boundary. $\blacksquare$

**Corollary (Case A, prudence gap)**: If γ_C > γ_Y,N and both γ_C < γ(0) and γ_Y,N > γ(1) hold, then α_J* < α* strictly, and the prudence gap α* − α_J* > 0.

**Proof**: $\gamma^{-1}$ is strictly decreasing. From γ_C > γ_Y,N: $\gamma^{-1}$(γ_C) < $\gamma^{-1}$(γ_Y,N), i.e., α_J* < α*. $\blacksquare$

## C.3 Proposition 7* — Three-threshold ordering

**Statement**: Define α_firm := clip($\gamma^{-1}$(p_AI), 0, 1). Under γ_C > γ_Y,N > p_AI:

$$\alpha_J^* \leq \alpha^* \leq \alpha_{\text{firm}},$$

with strict inequalities whenever at least one corresponding root is interior.

**Proof**: From the strict monotonicity of $\gamma^{-1}$ on the interior range (γ(1), γ(0)):

$$\gamma_C > \gamma_{Y,N} > p_{AI} \implies \gamma^{-1}(\gamma_C) < \gamma^{-1}(\gamma_{Y,N}) < \gamma^{-1}(p_{AI}).$$

Clamping each to [0, 1] preserves the ordering (clip is order-preserving). Strict inequalities hold when the arguments map to interior values; equality can hold under clamping to the same boundary. $\blacksquare$

**Economic interpretation** (per Section 4.4.2):

| Threshold | Welfare criterion | Externality ignored |
|---|---|---|
| α_J* | Max static consumption J(α) | Import leakage NX(α) |
| α* | Max potential net output Y_N | Consumption/distribution MPC asymmetry |
| α_firm | Max firm-level profit | Wage-loss externality + consumption + leakage |

## C.4 Proposition 8* — Static open-economy impact demand

We frame the objective as **static open-economy impact demand** D_open(α), coinciding with the first-round demand injection *before* the Bhaduri–Marglin multiplier operates. This is exact (not approximate) and is the standard Kaleckian impact criterion (Lavoie, 2014, Ch. 5). A full BM realized-output extension (where y*_open depends on the $1 - i_u - \bar{c}(\alpha)$ denominator) is a natural follow-up for v2.3.

**Setup**. Define static open-economy impact demand:

$$D_{\text{open}}(\alpha) := J(\alpha) + I_a + NX(\alpha),$$

where J(α) is static potential consumption (v2.0 §3), I_a is autonomous investment (constant in this limit), and NX(α) = −$w_0 L_0 m_M p_{AI} \alpha$ is net exports (negative; imports grow linearly with adoption).

**Statement**: Under C.0 setup, define γ_C,open := γ_C + m_M·p_AI/c_k. Then the maximizer $\alpha^{\text{opt}}$ of D_open(α) on [0,1] is given by the three cases:

$$\alpha^{\text{opt}} = \begin{cases} 0 & \text{if } \gamma_{C,\text{open}} \ge \gamma(0), \\ \text{the unique interior root of } \gamma(\alpha) = \gamma_{C,\text{open}} & \text{if } \gamma(1) < \gamma_{C,\text{open}} < \gamma(0), \\ 1 & \text{if } \gamma_{C,\text{open}} \le \gamma(1). \end{cases}$$

**Proof**: Differentiating D_open(α):

$$\frac{dD_{\text{open}}}{d\alpha} = \frac{dJ}{d\alpha} + \frac{dNX}{d\alpha} = w_0 L_0 c_k [\gamma(\alpha) - \gamma_C] - w_0 L_0 m_M p_{AI} = w_0 L_0 c_k [\gamma(\alpha) - \gamma_{C,\text{open}}].$$

Since γ(·) is strictly decreasing, dD_open/dα is strictly decreasing in α as well. **Interior case** $\gamma(1) < \gamma_{C,\text{open}} < \gamma(0)$: the derivative vanishes at the unique interior root α^opt of $\gamma(\alpha) = \gamma_{C,\text{open}}$. **Left corner** $\gamma_{C,\text{open}} \ge \gamma(0)$: dD_open/dα $\le$ 0 on [0,1], so α^opt = 0. **Right corner** $\gamma_{C,\text{open}} \le \gamma(1)$: dD_open/dα $\ge$ 0 on [0,1], so α^opt = 1. The US/EU27/Romania calibrations of Section 4.4 all fall in the left-corner case: across the four fitted forms γ(0) < 2.784 and γ_{C,open} $\ge$ 4.533, hence γ_{C,open} > γ(0). $\blacksquare$

**Remark on BM realized output**: True BM realized output y*_open(α) = [C_a + I_a(α) + i_h·Y_N·(h − h_0) + NX(α)] / [1 − i_u − c̄(α)] has a more complex derivative involving d(c̄)/dα feedback. A full BM numerical check confirming that $\alpha^{*\text{opt}}$ for the BM closure is close to the static D_open optimum is a natural follow-up for v2.3. Section 4.4 states the static impact-demand result and flags the BM realization as an open extension.

## C.5 Proposition 8A — Four-threshold ordering

**Statement**: Under standard conditions γ_C,open > γ_C > γ_Y,N > p_AI:

$$\alpha^{\text{opt}} \leq \alpha_J^* \leq \alpha^* \leq \alpha_{\text{firm}}.$$

**Proof**: By (C.4), γ_C,open = γ_C + m_M·p_AI/c_k > γ_C whenever m_M·p_AI/c_k > 0 (satisfied under standard conditions m_M > 0, p_AI > 0, c_k > 0). By strict monotonicity of $\gamma^{-1}$:

$$\gamma^{-1}(\gamma_{C,\text{open}}) < \gamma^{-1}(\gamma_C) < \gamma^{-1}(\gamma_{Y,N}) < \gamma^{-1}(p_{AI}).$$

Clamping preserves ordering. The rest follows from Proposition 7*. $\blacksquare$

## C.6 Proposition 8B — Impact demand loss decomposition

We use the **exact two-term decomposition** following directly from C.4.

**Statement**: The impact-demand loss between $\alpha^{\text{opt}}$ and private adoption α_firm decomposes exactly into two externalities:

$$L_D(\alpha^{\text{opt}}, \alpha_{\text{firm}}) = L_J + L_{NX},$$

where:

$$L_J = w_0 L_0 c_k \int_{\alpha^{\text{opt}}}^{\alpha_{\text{firm}}} [\gamma_C - \gamma(u)]\,du \quad \text{(MPC-asymmetry / consumption externality)},$$

$$L_{NX} = w_0 L_0 m_M p_{AI} (\alpha_{\text{firm}} - \alpha^{\text{opt}}) \quad \text{(foreign-leakage externality)}.$$

**Proof**: From (C.4), $-dD_{\text{open}}/d\alpha = c_k[\gamma_C - \gamma(\alpha)]·w_0 L_0 + m_M p_{AI}·w_0 L_0$. Integrating from $\alpha^{\text{opt}}$ to α_firm:

$$L_D = \int_{\alpha^{\text{opt}}}^{\alpha_{\text{firm}}} \left(-\frac{dD_{\text{open}}}{d\alpha}\right) d\alpha = L_J + L_{NX}. \quad \square$$

**Three-term algebraic refinement**: Using the identity $\gamma_C = \gamma_{Y,N} + (\gamma_C - \gamma_{Y,N})$, $L_J$ splits into:

$$L_J = \underbrace{w_0 L_0 c_k (\gamma_C - \gamma_{Y,N})(\alpha_{\text{firm}} - \alpha^{\text{opt}})}_{\text{MPC-redistribution component}} + \underbrace{w_0 L_0 c_k \int_{\alpha^{\text{opt}}}^{\alpha_{\text{firm}}} [\gamma_{Y,N} - \gamma(u)]\,du}_{\text{net-output deviation component (= $c_k \cdot L_Y$)}}.$$

### Numerical US baseline (γ_max = 2.5, exact)

With γ_C = 3.2833, γ_Y,N = 0.925, c_k = 0.12, m_M = 0.30, p_AI = 0.50, $\alpha^{\text{opt}}$ = 0, α_firm = 1 (since γ_min = 0.5 $\ge$ p_AI):
- $L_J = 0.12 \cdot [(3.2833 - 2.5) \cdot 1 + (2/2)(1 - 0)] = 0.12 \cdot (0.7833 + 1.0) = 0.12 \cdot 1.7833 = 0.2140$
  - MPC-redistribution: $0.12 \cdot (3.2833 - 0.925) \cdot 1 = 0.2830$
  - Net-output component: $0.12 \cdot L_Y = 0.12 \cdot (-0.575) = -0.0690$ (net output actually **expanded** here)
  - Sum: $0.2830 - 0.0690 = 0.2140$ (consistency check passes)
- $L_{NX} = 1 \cdot 0.30 \cdot 0.50 \cdot 1 = 0.1500$
- **Total $L_D = 0.3640$ units of $w_0 L_0$**

**Share decomposition**:
- Consumption (MPC-asymmetry) = 0.2140 / 0.3640 = **58.8%**
- Foreign leakage = 0.1500 / 0.3640 = **41.2%**


### Policy implication

Consumption-MPC externality (58.8%) is the **larger** contributor to US impact-demand loss; foreign leakage contributes 41.2%. The loss shares describe channel magnitudes only and do not translate into a welfare ranking of instruments: at the current US private adoption rate, a one-percentage-point increase in β and a one-percentage-point reduction in m_M (reallocated to domestic capital) yield impact-demand gains per $W_0 \alpha$ of $\approx 0.0055$ and $\approx 0.0056$ respectively — nearly identical, and the second slightly larger despite the smaller loss-share of leakage. The channels available to policy are:

1. **$\beta\uparrow$ (short-run labor reinstatement)** — a one-unit increase in β lowers γ_C by $c_\ell/c_k$ (equivalently, $0.01 \cdot c_\ell/c_k$ per percentage point), attacking the MPC-asymmetry channel
2. **$m_M\downarrow$ (sovereign cloud)** — reallocating one unit of m_M to domestic capital (so m = m_M + m_D and the leakage term both fall) lowers γ_{C,open} by $p_{AI}(1 + 1/c_k)$ (equivalently, $0.01 \cdot p_{AI}(1 + 1/c_k)$ per percentage point), attacking the leakage channel
3. **$\omega_L\uparrow$ (local labor share)** — affects both γ_C and γ_Y,N
4. **Pigouvian τ_AI** — aligns α_firm with $\alpha^{\text{opt}}$ via Prop 8C; complements $\beta\uparrow$

A welfare-level ranking requires specifying feasible reallocations and implementation costs, which is beyond the scope of this static exercise.


## C.7 Proposition 8C — First-best Pigouvian tax

**Statement**: The Pigouvian tax τ_AI* on AI adoption that aligns α_firm with $\alpha^{\text{opt}}$ is:

$$\tau_{AI}^* = \gamma(\alpha^{\text{opt}}) - p_{AI}.$$

**Proof**: Firms face effective cost p_AI + τ_AI and adopt iff γ(α) $\ge$ p_AI + τ_AI. The marginal task at private equilibrium satisfies γ(α_firm(τ)) = p_AI + τ_AI. Setting α_firm(τ*) = $\alpha^{\text{opt}}$:

$$\gamma(\alpha^{\text{opt}}) = p_{AI} + \tau_{AI}^* \implies \tau_{AI}^* = \gamma(\alpha^{\text{opt}}) - p_{AI}.$$

Under (C.4), γ($\alpha^{\text{opt}}$) = γ_C + m_M·p_AI/c_k, so:

$$\tau_{AI}^* = \left(\gamma_C + \frac{m_M \cdot p_{AI}}{c_k}\right) - p_{AI} = (\gamma_C - p_{AI}) + \frac{m_M \cdot p_{AI}}{c_k}.$$

The two terms are clearly separated — (γ_C − p_AI) is the **consumption-MPC component**, and m_M·p_AI/c_k is the **leakage component**.

### Numerical US baseline (hypothetical γ_max = 5.0 for interior case)

- Consumption-MPC component: γ_C − p_AI = 3.2833 − 0.50 = **2.7833** (**69.0%** of total tax)
- Leakage component: m_M·p_AI/c_k = 0.30 · 0.50 / 0.12 = **1.2500** (**31.0%** of total tax)
- Total τ_AI* = 2.7833 + 1.2500 = **4.0333**

**Consumption-MPC dominates** (69% vs. 31%), consistent with Prop 8B share decomposition (58.8% consumption vs. 41.2% leakage in impact-demand loss) for the US baseline.

**Remark (incidence)**: The tax is a **domestic transfer** — τ_AI leaves γ_Y,N = (1−β) + m·p_AI unchanged (tax revenue recycled domestically), so α* does not shift. Interpreting τ_AI as a tariff on imported AI inputs would additionally raise the true p_AI in γ_Y,N, shifting α* leftward and complicating alignment.

---

## Numerical verification

All propositions are verified computationally in `tests/test_model_v3.py` (34 tests, all passing). Key verifications:

- **TestLinearGamma, TestExponentialGamma, TestPowerLawGamma, TestLogisticGamma**: endpoints, monotonicity, closed-form threshold values, quadrature match to 1e-10
- **TestPropSevenNonparametric**: three-threshold ordering (α_J* $\le$ α* $\le$ α_firm) on 100 random parameter draws + 5 fixed calibrations
- **TestPropEightTrapezoid**: numerical verification of L_Y and L_J closed-form expressions against trapezoidal integration (L_Y = 0.0452, L_J(0,1) = 0.2140)
- **TestLogisticGamma.test_overflow_safe_large_k**: verifies numerical stability for k up to 10000 (Dell'Acqua "jagged frontier" sharp-cliff limit)

The codebase (`src/model_v3.py`) implements all four functional forms with the GammaFunction protocol, plus Brent's method root-finding for the three thresholds. Reproducibility: `python3 -m pytest tests/test_model_v3.py -q` runs in 0.30 seconds.

