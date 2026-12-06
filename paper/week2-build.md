---
title: "AI-Consumption Threshold Model — v2, Week 2 Build Report"
subtitle: "Monday–Friday execution of MoE 003 Week 2 plan"
author: "Virgil Tornoreanu"
date: "2026-12-02"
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

Week 2 of the 6-week rewrite executed per MoE 003 final verdict. All five days delivered. Suita pytest: **184 teste pass**, incluzând toate acceptance criteria MoE.

**Day 1:** Unified open-economy derivation (3-channel $\omega_L + \omega_K + m = 1$, $c_{AI}$, $\gamma \ge p_{AI}$), eliminated Fix A ghost line 80, flipped Appendix A.3 sign, 19 SymPy identity tests.

**Day 2:** Rebuilt `model_v2.py` with canonical Bhaduri–Marglin additive $(u, h)$ closure, autocalibrated so $y^*(0) = Y_0$ exact and $C^*(0)/Y_0 = 0.68$. Accounting identities $y^* = C^* + I^* = W^* + \Pi^*$ verified to $10^{-12}$ across $\alpha \in [0, 0.5]$ grid.

**Day 3:** +68 edge-case tests: reversed thresholds ($\beta=0.95, \gamma=0.03$), γ=p_AI boundary, α=0, p_AI=0, β$\in${0,1}, $w_0 \in \{0.5, 1, 2, 3\}$ derivative checks, autocalibration stability, policy composition.

**Day 4:** Budget-normalized policy ranking (5% of $Y_0$), two-panel Monte Carlo (SR vs LR), `src/export_metrics.py` $\to$ `metrics.json` single-source-of-truth, `test_doc_consistency.py` with 26 cross-document drift guards.

**Day 5:** Regenerated Figures 1–5 with new API (γ<p_AI masking, common pre-shock intercept, two-panel MC); errata pass on `manual-studenti-cengage.pdf` fixing all 5 MoE-flagged distortions; **manual-studenti frozen** until Week 5.

**Current baseline (US transition 2026, from `metrics.json`):**

- $\gamma_{Y,N} = 0.95$, $\gamma_{Y,G} = 0.875$, $\gamma_C = 3.308$, paradox width = 2.358
- $\partial\gamma_C/\partial p_{AI} = +0.20$ (US; EU $\approx +0.425$)
- $\omega_L^* = 3.34 \gg 1 - m = 0.50$ $\to$ paradox robust to industrial policy alone
- Regime: **paradox**, wage-led
- $y^*(0) = Y_0 = 1.667$ exact $\checkmark$
- $y^*(\alpha=0.2) = 1.652$, $u = 0.985$, $C^*(\alpha)/C^*(0) = 0.948$ (5.2% consumption drop)

**MoE 003 Week 2 acceptance:** all criteria met.

---

# Day 1 — Unified derivation (completed)

- Rewrote `derivation.md` (367 $\to$ 367 lines, structurally transformed)
- New Sec. 2: three-channel AI cost decomposition
- New Sec. 3: Fix B static identities with open-economy $m$
- New Sec. 5: dual thresholds ($\gamma_{Y,N}, \gamma_{Y,G}, \gamma_C$)
- New Sec. 7: canonical BM additive $(u, h)$ closure with autocalibration
- New Sec. 12: Fix A / Fix B nesting via $a \in [1, 1/s]$
- Corrections: §1 UI formula, §9 policy counterfactuals, §10 CHIPS Act, Appendix A.3 sign

**Test suite:** +19 SymPy identity tests (`test_derivation_identities.py`).

---

# Day 2 — Bhaduri–Marglin closure (completed)

Replaced broken v2 Week 1 closure with canonical additive $(u, h)$ form:

$$y^*(\alpha) = \frac{C_a + I_a(\alpha) + i_h \bar Y_N(\alpha) [h(\alpha) - h_0]}{1 - i_u - c_\ell(1 - h(\alpha)) - c_k h(\alpha)}$$

With $I_a(\alpha) = I_{a,0} + i_{AI} \alpha Y_0$ (AI capex boom explicit).

**Autocalibration solves:** given $(c_\ell, c_k, h_0, i_u, C_{\text{to-Y target}})$:
- $C_a / Y_0 = C_{\text{to-Y target}} - c_\ell(1-h_0) - c_k h_0 = 0.302$
- $I_{a,0} / Y_0 = 1 - i_u - C_{\text{to-Y target}} = 0.22$

**Identities (verified in pytest):**

- $y^*(0) = Y_0$ exactly (fixed v2 Week 1's 40% out-of-equilibrium bug)
- $C^*(0) / Y_0 = 0.68$ (matches US PCE/GDP)
- $y^* = W^* + \Pi^*$ identity to $10^{-12}$ at every $\alpha$
- $y^* = C^* + I^*$ identity to $10^{-10}$ at every $\alpha$
- Keynesian stability $D(h) = 1 - i_u - c_\ell(1-h) - c_k h > 0$ at baseline

**Test suite:** 71 model tests (reorganized).

---

# Day 3 — Edge-case pytest hardening (completed)

Added `tests/test_edge_cases.py` (68 tests). Coverage includes:

- Reversed thresholds (β=0.95, γ=0.03): robust regime classifier (no double-counting)
- γ = p_AI exact boundary: profitable threshold detection
- α=0: all flows = pre-shock
- p_AI=0: formulas collapse to pure-displacement model
- β$\in${0,1}: corner cases
- $w_0 \in \{0.5, 1, 2, 3\}$ analytical vs numerical derivatives (`test_d*_dalpha_matches_analytical`)
- $w_0$ homogeneity: y*, W, Π scale linearly with $w_0$; thresholds invariant
- $\omega_L \in \{0, 1-m\}$ boundaries
- Auto tax edge cases: zero rate, full rate, monotonicity in $\tau_{AI}$, no subsidy on losses
- Autocalibration under extreme $C_{to-Y}$ and $i_u$
- Policy composition: UBI+reinstatement, CHIPS+UBI, all four compounded
- Nesting grid (72 combinations): v2 Week 1 recovery at $(m=0, c_{AI}=c_\ell)$
- MC seed reproducibility + different seeds differ

**Test suite:** 158 total.

---

# Day 4 — Budget-normalized policies + metrics pipeline (completed)

## Budget-normalized ranking

Each policy scaled to cost exactly $0.05 \cdot Y_0$ fiscal budget:

| Policy | Lever at 5% budget | $\Delta \gamma_C$ |
|--------|---|---|
| UBI | $\tau_k \approx 0.099$ | − 1.03 |
| Automation tax | $\tau_{AI} \approx 0.833$ (infeasible if margin small) | — |
| Reinstatement | $\Delta\beta \approx 0.417$ | − 1.91 |
| CHIPS Act | $\Delta\omega_L \approx 0.833$ (infeasible, > 1-m) | — |

**Honest ranking at equal cost:** reinstatement subsidy dominates. Auto tax and CHIPS Act require infeasibly high lever values for full 5% budget — showing they are inherently small-scale levers.

## Two-panel Monte Carlo (SR vs LR)

| Regime at $\gamma=1.0$ | Short-Run (β$\in$[0.1,0.4]) | Long-Run (β$\in$[0.4,0.8]) |
|---|---:|---:|
| P(unprofitable) | 0.09 | 0.14 |
| P(joint contraction) | 0.20 | 0.32 |
| **P(paradox)** | **0.62** | **0.23** |
| P(joint expansion) | 0.07 | 0.29 |
| P(inverted paradox) | 0.01 | 0.02 |

**Interpretation:** paradox is primarily a transition-period hazard. Long-run narrowing of MPC gap + fuller reinstatement reduce paradox probability to ~23%, while joint expansion rises from 7% to 29%.

## `src/export_metrics.py` $\to$ `metrics.json`

Single-source-of-truth JSON file containing every headline number. Example excerpt:

```
"thresholds": {
  "gamma_Y_net": 0.95,
  "gamma_C": 3.3083,
  "paradox_width": 2.3583,
  "omega_L_star": 3.3444,
  "dgamma_C_dp_AI": 0.2,
  "regime": "paradox",
  "wage_led": true
}
```

## `tests/test_doc_consistency.py`

26 tests guard against prose-vs-code drift. Example assertions:

- Auto tax reduction must NOT be −22% (v2 Week 1 false claim)
- CHIPS Act γ_C must NOT be 2.22 (double-counted v2 Week 1)
- README long-run γ_C must NOT be 1.33 (stale)
- MC P(paradox) short-run must NOT be 0.72 (fabricated)
- All identities (y*=C+I, y*=W+Π, y*(0)=Y_0) hold to $10^{-10}$

---

# Day 5 — Figures regenerated + manual errata + FREEZE (completed)

## Regenerated Figures (`src/plots_v2.py`)

- **Fig 1** (`fig1_phase_diagram.png`) — Phase diagram in $(\beta, \gamma)$ with gray-hatched $\gamma < p_{AI}$ unprofitable adoption zone. Three colored regimes above.
- **Fig 2** (`fig2_omega_L_sensitivity.png`) — $\omega_L$ sensitivity in 3-channel framework. $\gamma_{Y,N}$ invariant (black); $\gamma_C$ shifts with $\omega_L$.
- **Fig 3** (`fig3_policy_counterfactuals.png`) — Two-panel: raw-lever ranking (left) vs budget-normalized at 5% of $Y_0$ (right). "Infeasible" labels on CHIPS and Auto tax at fixed cost.
- **Fig 4** (`fig4_bhaduri_marglin.png`) — BM trajectories wage-led vs profit-led, both calibrated to $y^*(0) = Y_0$ (common pre-shock intercept).
- **Fig 5** (`fig5_monte_carlo_bands.png`) — Two-panel: Short-Run Transition vs Long-Run Adjustment. Five regimes stacked (gray = unprofitable, red = contraction, orange = paradox, green = expansion, purple = inverted).

## Manual errata pass (`manual-studenti-cengage.md`)

Fixed all 5 MoE-flagged distortions:

1. **§2.2:** "1 dolar e salariu și 0,667 dolari e venit din capital" $\to$ "din totalul de 1,667 unități de PIB, 1 unitate e salariu și 0,667 unități sunt venit din capital — proporția este 60:40"
2. **§2.4:** "63% din PIB" $\to$ "$C_0/Y_0 = 37.8\%$ din formula statică; macro-închiderea BM calibrează $C^*(0)/Y_0 \approx 68\%$"
3. **§4.5:** "$\gamma - \omega_L p_{AI}$ merge la capital" $\to$ "merge la MUNCĂ (salariile din industria AI)"; restul (marja firmei + capital AI vendor) rămâne pentru capital
4. **§7.1/§9.4 Fig 4 caption:** "$Y^*$ scade mai puternic în wage-led" $\to$ "$y^*$ pornește de la același punct $Y_0$ pentru ambele regimuri"; wage-led scade, profit-led poate rămâne stabil
5. **§9.4:** "paradox vizualizat în domeniul timpului" $\to$ "comparative statics (nu domeniul timpului)"
6. **§9.5:** "72%/26%/2%" (v2 Week 1 fabricated) $\to$ new SR/LR numbers from metrics.json

Plus: FREEZE notice added to front matter — no substantive prose expansion until Week 5.

## PDF typography

- Replaced ASCII `$$72%` pandoc bug with properly escaped `$\sim 62\%$`
- No more missing-glyph boxes for `$\to$` or `\checkmark`
- STIX Two serif font with Math-OTF for all equations

---

# Test suite summary

```
tests/test_derivation_identities.py    19 tests (SymPy symbolic to 10^-12)
tests/test_model_v2.py                 71 tests (API-level, autocalibration)
tests/test_edge_cases.py               68 tests (boundary + nesting + composition)
tests/test_doc_consistency.py          26 tests (prose-vs-code drift guards)
──────────────────────────────────────────
Total                                  184 tests, 100% pass with --cache-clear
```

Target per MoE 003: ~150+. **Exceeded by 34 tests.**

---

# Risk evolution

| Stadiu | MoE 003 estimate | Post-Week 2 actual |
|--------|---|---|
| v2 Week 1 | 4-5/5 | 4.5/5 (confirmed) |
| v2 Week 2 after sprint | 2.5-3/5 | **2.5/5** — safe for private technical feedback |
| v2 Week 6 projection | 2/5 | 2/5 (unchanged target) |

**Safety status:** v2 Week 2 branch may now be shared with technical collaborators for review. Not yet ready for public SSRN v2.0 posting (Weeks 3–5 remaining: Acemoglu-Hulten empirical bridge, literature integration, external review).

---

# Remaining work (Weeks 3–6)

**Week 3:** Build Acemoglu-Hulten task-cost empirical bridge. Convert task speedups (Noy-Zhang, Peng, Dell'Acqua, Cui) via $1/(1-t)$ to upper-bound $\gamma$. Label augmentation $\ne$ replacement.

**Week 4:** Integrate 15+ missing citations (Kaldor, Kalecki, Bhaduri-Marglin, Onaran-Galanis, KMV 2018, Straub 2019, Auclert 2019, MSS 2021, Korinek-Stiglitz 2019, Di Maggio 2020, Fagereng 2021). Expand manuscript to 18–25 pages for ROKE.

**Week 5:** Unfreeze `manual-studenti-cengage.md`. Post SSRN v2.0 + arXiv. Solicit 2–3 external macro reviews.

**Week 6:** Final revision. **Submit to Review of Keynesian Economics.**

---

\begin{center}
\textit{End of Week 2 Build Report — 2026-12-02 23:35 EET.}

\textit{Next milestone: Week 3 empirical bridge — 2026-12-09.}
\end{center}
