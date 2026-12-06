---
title: "AI-Consumption Threshold Model — v2, Week 1 Build Report"
subtitle: "Companion formal paper to SSRN 6631838"
author: "Virgil Tornoreanu"
date: "December 2, 2026"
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
---

# Executive summary

This document reports Week 1 of a 6-week rewrite of the companion formal paper to SSRN 6631838 after the academic pre-review MoE session (002-academic-review-formal, Dec 2026) found v1.0 UNSOUND.

**Week 1 deliverables:** core mathematical derivation with Fix B architecture, explicit AI operating cost $p_{AI}$, novel $\omega_L$ (AI-cost labor flow) extension, Bhaduri–Marglin $Y = C + I$ macro closure, Python implementation with 122-test pytest suite (all passing), and 5 generated figures.

**Target journal:** *Review of Keynesian Economics* (ROKE). Honest acceptance probability per MoE consensus: 30–40%.

**Baseline (transition regime, 1–5 years):**
- $\gamma_Y = 0.700$ (output threshold)
- $\gamma_C = 2.850$ (consumption threshold)
- **Paradox window width: 2.15** — output rises, consumption falls
- Wage-led regime ($c_\ell > c_k + i_\pi$)
- Baseline $(\beta=0.30, \gamma=1.0)$ sits inside paradox zone

**Policy ranking (γ_C reduction):**
1. Reinstatement subsidy (Δβ=+0.30): **−48%**
2. UBI (τ_k=0.15): −34%
3. Automation tax (τ_AI=0.30): −22%
4. CHIPS Act / industrial policy (ω_L: 0.20→0.35): −9%

---

# Part I — Mathematical Derivation

## 1. Primitives

Pre-AI economy:
- $L_0$ labor force (normalized), $w_0 \equiv 1$ wage numéraire
- $s \in (0,1)$ labor share: $s = w_0 L_0 / Y_0$, so $Y_0 = w_0 L_0 / s$
- $r_0 K_0 = w_0 L_0 (1-s)/s$ pre-AI capital income (**preserved under Fix B**)

**Transition-regime preference calibration:**
- $c_\ell \in [0.45, 0.60]$ MPC out of labor income
- $c_k \in [0.05, 0.20]$ MPC out of capital income

## 2. AI shock parameters

$$\text{AI shock} = (\alpha, \beta, \gamma, p_{AI}, \omega_L)$$

| Param | Range | Meaning |
|-------|-------|---------|
| $\alpha$ | $[0,1]$ | Fraction of $L_0$ displaced |
| $\beta$ | $[0,1]$ | Reinstatement rate (same firm) |
| $\gamma$ | $[0,\infty)$ | AI gross output premium (wage units) |
| $p_{AI}$ | $[0,\infty)$ | AI operating cost per replaced worker (wage units) |
| $\omega_L$ | $[0,1]$ | Fraction of $p_{AI}$ flowing to **labor** |

The $\omega_L$ parameter is the **novel contribution** of v2 vs. both v1.0 and Gemini's simple constant-$p_{AI}$ formulation. It splits AI operating cost between chip/electricity labor (US estimate: $\omega_L \approx 0.20$) and AI vendor capital, generating a new policy lever: industrial policy that raises $\omega_L$ (CHIPS Act, onshoring).

## 3. Income flows (Fix B)

$$wL(\alpha) = w_0 L_0 \big[1 + \alpha(\omega_L p_{AI} - (1-\beta))\big]$$

$$Y(\alpha) = Y_0 + w_0 \alpha L_0 (\gamma - (1-\beta))$$

$$rK(\alpha) = r_0 K_0 + w_0 \alpha L_0 (\gamma - \omega_L p_{AI})$$

**Verified identity (unit-tested on 60-point grid):** $Y(\alpha) = wL(\alpha) + rK(\alpha)$.

## 4. Consumption and thresholds

$$C(\alpha) = C_0 + w_0 \alpha L_0 \big[c_k \gamma - c_\ell(1-\beta) + \omega_L p_{AI}(c_\ell - c_k)\big]$$

**Output threshold:**
$$\boxed{\gamma_Y = 1 - \beta}$$

**Consumption threshold:**
$$\boxed{\gamma_C = (1-\beta)\cdot\frac{c_\ell}{c_k} - \omega_L p_{AI}\cdot\left(\frac{c_\ell}{c_k} - 1\right)}$$

## 5. Proposition 1 (Paradox existence)

Paradox window $(\gamma_Y, \gamma_C)$ is non-empty iff
$$\boxed{(1-\beta) > \omega_L p_{AI}}$$

Equivalently, the **critical AI-labor-flow fraction**
$$\omega_L^* = \frac{1-\beta}{p_{AI}}$$
collapses the paradox when $\omega_L > \omega_L^*$.

**Baseline:** $\omega_L^* = 0.7/0.5 = 1.40$. Since $\omega_L^* > 1$ is empirically unreachable, the paradox is **robust at baseline**.

## 6. Bhaduri–Marglin macro closure

Investment: $I(\alpha) = I_0 Y_0 + i_u Y + i_\pi rK$.

Equilibrium output:
$$Y^*(\alpha) = \frac{c_\ell wL + (c_k + i_\pi) rK + I_0 Y_0}{1 - i_u}$$

**Wage-led vs profit-led** depends on sign of $c_\ell - (c_k + i_\pi)$. Baseline: wage-led ($0.55 > 0.27$).

## 7. Policy counterfactuals (corrected from v1.0)

**UBI** (capital tax $\tau_k$, redistributed): effective capital MPC rises to
$$\tilde c_k = c_k + \tau_k(c_\ell - c_k)$$

**Automation tax** (on AI net margin $\gamma - p_{AI}$): parallel redistribution
$$\tilde c_{AI} = c_k + \tau_{AI}(c_\ell - c_k)$$

**Reinstatement subsidy**: raises $\beta$ by $\Delta\beta$.

**Industrial policy**: raises $\omega_L$ (novel lever).

---

# Part II — Numerical results

## 8. Baseline calibration

| Parameter | Value | Source |
|---|---|---|
| $s$ | 0.60 | BEA NIPA Table 1.14 (corporate labor share, proprietor-adjusted) |
| $c_\ell$ | 0.55 | K&V (2014) transitory; net UI replacement b=0.5 |
| $c_k$ | 0.12 | Di Maggio 2020; Fagereng 2021 (MPC on capital gains) |
| $\beta_{SR}$ | 0.30 | Acemoglu-Restrepo (2019) lagged reinstatement |
| $p_{AI}$ | 0.50 | 2026 frontier LLM API pricing / wage-equivalent |
| $\omega_L$ | 0.20 | US weighted avg across chip, electricity, AI engineering, data center ops |
| $i_\pi$ | 0.15 | Post-Keynesian literature median |
| $i_u$ | 0.10 | Standard utilization sensitivity |

## 9. Headline numerical result

**At baseline parameters:**

| Quantity | Value |
|---|---|
| Pre-shock $Y_0$ | 1.667 |
| Pre-shock $C_0$ | 0.630 |
| Post-shock $Y(\alpha=0.2)$ | 1.727 (**up**) |
| Post-shock $C(\alpha=0.2)$ | 0.586 (**down**) |
| Equilibrium $Y^*(\alpha=0.2)$ | 0.977 (**down due to demand feedback**) |
| $\gamma_Y$ | 0.700 |
| $\gamma_C$ | 2.850 |
| Paradox width | **2.150** |
| $\omega_L^*$ | 1.400 |
| Regime at $\gamma=1.0$ | **paradox** |

## 10. Figures

### Figure 1 — Three-regime phase diagram

![Phase diagram in $(\beta,\gamma)$ space](../figures/fig1_phase_diagram.png){width=85%}

Red: joint contraction. Orange: paradox zone. Green: joint expansion. Baseline $(\beta=0.30, \gamma=1.0)$ sits well inside the paradox zone.

### Figure 2 — $\omega_L$ shrinks the paradox window

![$\omega_L$ comparative statics](../figures/fig2_omega_L_sensitivity.png){width=85%}

As $\omega_L$ rises from 0 to 1, the $\gamma_C$ curve rotates downward toward $\gamma_Y$, shrinking the paradox window. This visualizes the novel industrial-policy lever.

### Figure 3 — Policy counterfactuals

![Policy effectiveness comparison](../figures/fig3_policy_counterfactuals.png){width=85%}

Reinstatement subsidy dominates at −48% threshold reduction; UBI second at −34%. Industrial policy via $\omega_L$ (CHIPS Act) is the weakest single lever but useful as complement.

### Figure 4 — Bhaduri–Marglin equilibrium and consumption trajectory

![Equilibrium output under wage-led vs profit-led regimes + consumption falls](../figures/fig4_bhaduri_marglin.png){width=90%}

Left: $Y^*(\alpha)$ trajectories. Right: $C(\alpha)$ declines monotonically as $\alpha$ rises, confirming paradox.

### Figure 5 — Monte Carlo regime probability

![Monte Carlo over all 5 parameters](../figures/fig5_monte_carlo_bands.png){width=85%}

Joint-uniform sampling over all 5 parameters in their calibrated ranges. At baseline $\gamma=1.0$: $P(\text{paradox}) \approx 0.72$, $P(\text{contraction}) \approx 0.26$, $P(\text{expansion}) \approx 0.02$.

---

# Part III — Implementation and testing

## 11. Repository

```
v2/
├── derivation.md          # 367 lines — full math + proofs
├── src/
│   ├── model_v2.py        # 414 lines — core implementation
│   └── plots_v2.py        # 311 lines — figure generation
├── tests/
│   └── test_model_v2.py   # 360 lines — pytest suite
├── figures/               # 5 × ~250 KB PNGs
└── README.md              # architecture + Week 1-6 plan
```

## 12. Test suite results

**122 tests, 100% pass rate.** Coverage includes:

- **Fix B identity** $Y = wL + rK$ verified on 60-point parameter grid
- **Analytical vs numerical derivatives** $\partial C/\partial\alpha$ and $\partial Y/\partial\alpha$ (central differences, 12 parameter combinations)
- **Threshold formulas** $\gamma_Y, \gamma_C$ match closed-form expressions
- **Threshold sign conditions:** $\gamma_C$ decreases in $\beta$, $\omega_L$, $p_{AI}$ (when $\omega_L > 0$)
- **Invariance test:** $\gamma_C$ independent of $p_{AI}$ when $\omega_L = 0$ (collapses to v1.0 limit)
- **Regime classification** across all three zones
- **$w_0$ numéraire homogeneity** — nominal quantities scale, dimensionless thresholds invariant. *This test caught a bug in the first Y_0 implementation.*
- **Policy monotonicity:** UBI, reinstatement, CHIPS Act all lower $\gamma_C$; UBI at $\tau_k=0$ equals baseline
- **Bhaduri–Marglin identity:** $Y^* = C + I$ at equilibrium
- **Parameter validation:** raises on $c_\ell \leq c_k$, $\alpha \notin [0,1]$, $i_u \geq 1$
- **Monte Carlo smoke tests:** probabilities sum to 1; low $\gamma$ → contraction; high $\gamma$ → expansion

## 13. MoE flaws fixed from v1.0

| # | v1.0 flaw | v2 fix | Status |
|---|---|---|---|
| 1 | Dimensional error (γ units) | Fix B: all wage-unit | \checkmark{} |
| 2 | Output destruction unnoted | Two thresholds reported | \checkmark{} |
| 3 | UBI sign-flipped | $\tilde c_k = c_k + \tau_k(c_\ell-c_k)$ | \checkmark{} |
| 4 | Automation tax missing term | Bifurcated MPC on AI margin + legacy K | \checkmark{} |
| 5 | $w_0 = 2$ numéraire bug | Caught by `test_numeraire_homogeneity` | \checkmark{} |
| 6 | Calibration miscites K&V | Transition-regime citation discipline | \checkmark{} |
| 7 | $\beta=0.60$ category error vs Humlum | $\beta_{SR}=0.30$ from AR (2019) | \checkmark{} |
| 8 | 5-dot empirical overlay invalid | Dropped in Week 3 | pending |
| 9 | No macro closure | Bhaduri–Marglin added | \checkmark{} |
| 10 | §7.2 logical contradiction | Will remove in Week 4 manuscript | pending |
| 11 | Autor (2024) misattribution | Will correct in Week 4 | pending |
| 12 | Missing citations (10+) | Will integrate Week 4 | pending |

## 14. What's novel vs. the MoE's architectural proposal

The MoE reviewers (ChatGPT, Gemini) agreed on Fix B with $p_{AI}$ as a *simple additive cost constant*. My v2 extends this with the $\omega_L$ parameter, which:

1. Decomposes $p_{AI}$ into labor-flow and capital-flow components.
2. Generates a new policy lever (industrial policy) orthogonal to UBI and reinstatement.
3. Produces the **critical $\omega_L^* = (1-\beta)/p_{AI}$** — a clean closed-form switch between paradox and no-paradox regimes.
4. Connects the formal model to contemporary industrial policy debates (CHIPS Act, European Chips Act, data center labor regs).

This makes the formal paper more publishable: ROKE values theoretical contributions, not just exposition of known mechanisms.

---

# Part IV — Week 2-6 plan

**Week 2:** Recalibration refinements, Monte Carlo deep-dive, long-run counterfactual table (Straub 2019; MSS 2021) showing paradox is transition-specific.

**Week 3:** Drop 5-dot empirical overlay. Build Acemoglu-Hulten task-cost empirical bridge: convert task speedups (Noy-Zhang 1.67, Dell'Acqua 1.34, Peng 2.26, Cui 26% PRs) via $1/(1-t)$ to upper-bound $\gamma$, label as augmentation NOT replacement.

**Week 4:** Integrate 10+ missing citations (Kaldor, Kalecki, Bhaduri-Marglin, KMV 2018, MSS 2021, MRR 2022, GRT 2022, Korinek-Stiglitz 2019, Straub 2019, Di Maggio 2020, Fagereng 2021, Cui 2024). Expand manuscript to 18–25 pages. Remove §7.2 contradiction and Autor misattribution.

**Week 5:** Post v2.0 on SSRN and arXiv (econ.GN). Solicit 2–3 external macroeconomist reviews.

**Week 6:** Final revision. Submit to Review of Keynesian Economics.

---

# Appendix A — Model API example

```python
import model_v2 as mv

prim, shock, macro = mv.baseline()

print(f"γ_Y = {mv.gamma_Y(shock):.3f}")        # 0.700
print(f"γ_C = {mv.gamma_C(prim, shock):.3f}")  # 2.850
print(f"Regime: {mv.regime(prim, shock)}")      # 'paradox'

# Policy counterfactual
new_gC = mv.gamma_C_reinstatement(prim, shock, delta_beta=0.30)
print(f"γ_C with reinstatement subsidy: {new_gC:.3f}")  # 1.475

# Monte Carlo
r = mv.monte_carlo_paradox_probability(
    gamma_fixed=1.0, ranges=mv.ParameterRanges(), n_samples=10_000
)
print(f"P(paradox at γ=1.0) = {r['p_paradox']:.2%}")
```

---

\begin{center}
\textit{End of Week 1 Build Report.}

\textit{Next update: Week 2 (recalibration + Monte Carlo) — 2026-12-09.}
\end{center}
