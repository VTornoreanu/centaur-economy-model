# AI-Consumption Threshold Model — v2

Companion formal model to SSRN 6631838 "The AI Productivity Paradox: When Efficiency Kills Demand".

**Status:** Week 1 of 6-week rewrite (started 2026-12-01).
**Target journal:** *Review of Keynesian Economics* (ROKE).
**Pre-review verdict (v1.0):** UNSOUND. v2 implements the full MoE rewrite plan.

## Architecture

v2 fixes five fatal flaws flagged by the 002-academic-review-formal MoE session (Dec 2026):

| v1.0 flaw | v2 fix |
|---|---|
| Dimensional confusion (γ in wage vs worker-output units) | **Fix B**: γ strictly in wage units, no confusion. All dollar quantities scale with w_0. |
| Output destruction unnoted | **Two thresholds reported**: γ_Y (output) and γ_C (consumption). |
| UBI policy sign-flipped | Corrected: $\tilde c_k = c_k + \tau_k(c_\ell - c_k)$. |
| No macro closure | **Bhaduri–Marglin** $Y = C + I$ closure added. |
| 5-dot empirical overlay invalid | Dropped (Acemoglu-Hulten bridge in Week 3). |

**Novel contribution:** $\omega_L$ (AI-cost labor-flow fraction) splits $p_{AI}$ between labor and AI vendor capital. Generates the industrial-policy lever (CHIPS Act, onshoring) as a substitute for direct reinstatement subsidies.

## Key results

**Baseline (transition regime, 1–5 year horizon):**
- Output threshold: $\gamma_Y = 1-\beta = 0.700$
- Consumption threshold: $\gamma_C = (1-\beta)(c_\ell/c_k) - \omega_L p_{AI}(c_\ell/c_k - 1) = 2.850$
- **Paradox window width: 2.15** (vs v1.0 misreading of 0.53)
- Economy is wage-led: $c_\ell = 0.55 > c_k + i_\pi = 0.27$
- Baseline $(\beta=0.30, \gamma=1.0)$ sits **inside the paradox zone** → output rises, consumption falls.

**Policy effectiveness (γ_C reduction):**
1. Reinstatement subsidy (Δβ=+0.30): **−48%**
2. UBI (τ_k=0.15, capital tax to labor): −34%
3. Automation tax (τ_AI=0.30 on AI rent): −22%
4. CHIPS Act (ω_L: 0.20→0.35): −9%

**Critical $\omega_L$:**
$\omega_L^* = (1-\beta)/p_{AI} = 1.40$ — exceeding unity in baseline, so industrial policy alone cannot eliminate the paradox.

## Repository layout

```
v2/
├── README.md              # this file
├── derivation.md          # full mathematical derivation + proofs + calibration table
├── src/
│   ├── model_v2.py        # core model (income flows, thresholds, policy)
│   └── plots_v2.py        # figure generation
├── tests/
│   └── test_model_v2.py   # pytest suite (122 tests)
└── figures/               # generated PNGs (fig1–fig5)
```

## Running

```bash
# From v2/ directory:

# 1. Core model + baseline summary
python3 src/model_v2.py

# 2. Test suite (122 tests, all must pass)
python3 -m pytest tests/test_model_v2.py -v

# 3. Figures (5 PNGs in figures/)
python3 src/plots_v2.py
```

Dependencies: `numpy`, `matplotlib`, `pytest`.

## Mathematical summary

**Primitives:** $L_0$ (labor force), $w_0$ (wage numéraire), $s$ (labor share), $c_\ell$ (MPC labor), $c_k$ (MPC capital).

**AI shock parameters:** $\alpha$ (displacement fraction), $\beta$ (reinstatement rate), $\gamma$ (AI output premium in wage units), $p_{AI}$ (AI operating cost in wage units), $\omega_L$ (AI-cost labor flow).

**Income flows (Fix B):**
- $wL(\alpha) = w_0 L_0 [1 + \alpha(\omega_L p_{AI} - (1-\beta))]$
- $Y(\alpha) = Y_0 + w_0 \alpha L_0 (\gamma - (1-\beta))$
- $rK(\alpha) = r_0 K_0 + w_0 \alpha L_0 (\gamma - \omega_L p_{AI})$

**Consumption:**
$$C(\alpha) = C_0 + w_0 \alpha L_0 [c_k \gamma - c_\ell (1-\beta) + \omega_L p_{AI}(c_\ell - c_k)]$$

**Thresholds:**
- $\gamma_Y = 1 - \beta$ (output threshold, invariant to all MPCs)
- $\gamma_C = (1-\beta)\frac{c_\ell}{c_k} - \omega_L p_{AI}\left(\frac{c_\ell}{c_k} - 1\right)$
- Paradox exists iff $(1-\beta) > \omega_L p_{AI}$

**Macro closure (Bhaduri–Marglin):**
$$Y^*(\alpha) = \frac{c_\ell wL + (c_k + i_\pi) rK + I_0 Y_0}{1 - i_u}$$

Wage-led vs profit-led depends on sign of $c_\ell - (c_k + i_\pi)$.

## Baseline calibration (transition, 1–5 years)

| Parameter | Value | Source |
|---|---|---|
| $s$ | 0.60 | BEA NIPA Table 1.14 |
| $c_\ell$ | 0.55 | K&V (2014) + HtM-weighted, net UI replacement |
| $c_k$ | 0.12 | Di Maggio 2020; Fagereng 2021 (MPC on capital gains) |
| $\beta_{SR}$ | 0.30 | Acemoglu-Restrepo (2019) lagged reinstatement |
| $p_{AI}$ | 0.50 | 2026 frontier LLM API pricing / wage-equivalent |
| $\omega_L$ | 0.20 | US weighted avg across chip, electricity, AI engineering, data center ops |

Long-run counterfactual (Straub 2019; MSS 2021): with $c_\ell=0.30$, $c_k=0.15$, $\beta=0.55$, γ_C collapses to 1.33 — paradox narrows substantially in the long run, confirming the paradox is a **transition-period hazard**, not a steady-state prediction.

## Week-by-week plan

- **Week 1 (now, done)**: Core model + macro closure + corrected policies + unit tests + initial figures.
- **Week 2**: Recalibration refinements + Monte Carlo sensitivity + long-run counterfactual table.
- **Week 3**: Drop 5-dot overlay. Build Acemoglu-Hulten task-cost empirical bridge.
- **Week 4**: Literature integration (10+ missing citations) + §7.2 contradiction removal + Autor misattribution removal + manuscript expansion to ~18–25 pages.
- **Week 5**: SSRN/arXiv v2.0 posting + external macro feedback.
- **Week 6**: Final revision + **submit to Review of Keynesian Economics**.

## Confidence in current state

- **Mathematical correctness**: 10/10 (122 unit tests pass, including Fix B identity on 60-point parameter grid and analytical=numerical derivatives).
- **Economic interpretation**: 9/10 (two-threshold framing and ω_L extension validated by re-derivation; only concern is edge case at $\omega_L > \omega_L^*$ which is empirically unreachable).
- **Journal fit (ROKE)**: 30–40% acceptance probability per MoE consensus (gap between ChatGPT 20% and Gemini 45–55%).

## See also

- `/Users/virgil/Downloads/AI-Consumption-Model/` — v1.0 (do NOT distribute)
- `/Users/virgil/Documents/projects/temp/002-academic-review-formal/final-verdict.md` — academic pre-review verdict
- SSRN 6631838 — companion informal paper (English, published)
- SSRN 6321578 — companion informal paper (Romanian, published)
