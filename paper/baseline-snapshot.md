---
title: "Baseline Snapshot — Auto-Generated"
subtitle: "Rendered from metrics.json via render_docs.py"
date: "2026-12-02"
---

# Baseline numerical snapshot (auto-rendered — DO NOT EDIT MANUALLY)

This document is rendered from `metrics.json`. All numbers below are guaranteed consistent with the current `model_v2.py` state. Regenerate via `bash scripts/build_all.sh`.

## Thresholds (unified open-economy, US baseline)

| Quantity | Value |
|---|---:|
| $\gamma_{Y,N}$ (net output threshold) | 0.925 |
| $\gamma_{Y,G}$ (gross output threshold) | 0.85 |
| $\gamma_C$ (consumption threshold) | 3.2833 |
| Paradox width | 2.3583 |
| $\omega_L^*$ (critical labor-flow) | 3.3444 |
| $\partial \gamma_C / \partial p_{AI}$ | 0.15 |
| Regime at $\gamma=1$ | paradox |
| Wage-led? | True |

## Pre-shock equilibrium

| Quantity | Value |
|---|---:|
| $Y_0$ | 1.6667 |
| $y^*(0)$ | 1.6667 |
| Match $y^*(0) = Y_0$? | True |
| $C^*(0)/Y_0$ realized | 0.68 |
| $C^*(0)/Y_0$ target | 0.68 |

## Post-shock BM equilibrium (US, $\alpha = 0.2$)

| Quantity | Value |
|---|---:|
| $y^*(\alpha)$ | 1.6417 |
| $u$ (capacity utilization) | 0.9763 |
| $W^*$ | 0.8591 |
| $\Pi^*$ | 0.7826 |
| $C^*$ | 1.0649 |
| $I^*$ | 0.5769 |
| Identity $y^* = W^* + \Pi^*$ residual | 0.0 |
| Identity $y^* = C^* + I^*$ residual | -0.0 |

## Monte Carlo at $\gamma = 1$

### Short-run transition
- P(paradox) = 0.6408
- P(joint contraction) = 0.3592
- P(joint expansion) = 0.0

### Long-run adjustment
- P(paradox) = 0.2182
- P(joint contraction) = 0.0
- P(joint expansion) = 0.7818

## Empirical bridge (Week 3 Day 1 + Week 4 Day 1 two-channel rewrite)

**Realization scalings:** $\psi$ optimistic = 0.532, central = 0.27, pessimistic = 0.102

**Channel A (replacement):** γ = q · 1.0 (quality-adjusted, requires separate field evidence).
**Channel B (augmentation, fixed-output):** γ_equiv ≡ 1.0 for every S > 1; empirical studies change α (headcount consolidation), not γ.

| Study | $t$ | $S_{\max} = 1/(1-t)$ | α_opt (B) | α_central (B) | γ_A (q=0.9) |
|---|---:|---:|---:|---:|---:|
| Noy-Zhang 2023 | 0.4 | 1.667 | 0.2618 | 0.1525 | 0.9 |
| Peng 2023 (Copilot) | 0.558 | 2.262 | 0.4018 | 0.2542 | 0.9 |
| Dell'Acqua et al. 2026 (BCG) | 0.251 | 1.335 | 0.1513 | 0.083 | 0.9 |
| Cui et al. 2025 (Microsoft) | 0.206 | 1.259 | 0.1213 | 0.0655 | 0.9 |

---

*Auto-rendered by `src/render_docs.py`. Schema version: week2-day4.*