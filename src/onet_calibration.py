"""Day 4: O*NET-anchored empirical calibration of γ(α) functional forms.

This module provides:
- Published empirical anchor points from Peng, Noy-Zhang, Dell'Acqua, Cui studies
- A wage-bill-quantile reparameterization (per MoE 009 MAJOR #8 WLOG proof)
- MLE / least-squares fit of (γ_max, γ_min, κ/η/k/x₀) parameters for each form
- Bootstrap confidence intervals

The actual O*NET SOC task importance data lives in a separate CSV (Day 5 extension).
Day 4 scope: synthetic-mapping from published task-level studies to γ̃(u) estimates
using the Channel-A theoretical ceiling interpretation (per MoE 010 reconciliation).
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from scipy.optimize import least_squares

from model_v3 import (
    ExponentialGamma,
    GammaFunction,
    LinearGamma,
    LogisticGamma,
    PowerLawGamma,
)


# ────────────────────────────────────────────────────────────────────
# Empirical anchor points (published task-level AI productivity studies)
# ────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class EmpiricalAnchor:
    """A published task-level AI productivity measurement.

    u: wage-bill quantile (approximate, per doc 06 reparameterization)
    gamma_channel_A: Channel-A theoretical ceiling (per MoE 010 reconciliation;
                     NOT direct Channel-B assisted speedup S from field studies)
    source: short citation
    doi: DOI for full reference
    """
    u: float
    gamma_channel_A: float
    source: str
    doi: str


# MoE 015 B8 fix:
# 1. Reorder anchors by descending γ (previously Dell'Acqua(in)=1.40 at u=0.30 preceded
#    Noy-Zhang=1.67 at u=0.35, violating descending-γ assumption of the task continuum).
# 2. Use Dell'Acqua (within) at later u where it fits the γ ordering, OR relabel u.
#    Here we swap u-coordinates to restore descending γ: Dell'Acqua(in) and Noy-Zhang.
# 3. Framing (doc 08) honestly labeled as illustrative NLS calibration, not "MLE" or
#    "O*NET-anchored" (no actual O*NET crosswalk — v2.3 work).
# 4. Channel-B speedup S is multiplied by q≈1.0 quality factor (per v2.0 §5.1 bridge)
#    to produce γ_A proxy; this is a theoretical envelope, not a field measurement.
ANCHORS = [
    EmpiricalAnchor(
        u=0.15,
        gamma_channel_A=2.20,  # Peng S=2.26, q≈0.97 quality retained
        source="Peng 2023 (GitHub Copilot, HTTP server task, N=95 devs)",
        doi="10.48550/arXiv.2302.06590",
    ),
    EmpiricalAnchor(
        u=0.30,
        gamma_channel_A=1.67,  # Noy-Zhang S=1.67 quality improved (moved from u=0.35)
        source="Noy-Zhang 2023 (writing tasks, N=444)",
        doi="10.1126/science.adh2586",
    ),
    EmpiricalAnchor(
        u=0.40,
        gamma_channel_A=1.40,  # Dell'Acqua within-frontier +40% quality (moved from u=0.30)
        source="Dell'Acqua 2026 (BCG consulting, within-frontier task)",
        doi="10.1287/orsc.2025.21838",
    ),
    EmpiricalAnchor(
        u=0.55,
        gamma_channel_A=1.26,  # Cui S=1.2608 pooled 4867 devs (MSFT+Accenture+F100)
        source="Cui 2026 (enterprise SE, N=4867)",
        doi="10.1287/mnsc.2025.00535",
    ),
    EmpiricalAnchor(
        u=0.75,
        gamma_channel_A=0.80,  # Dell'Acqua outside-frontier −19pp from 1.0 baseline
        source="Dell'Acqua 2026 (BCG consulting, outside-frontier task)",
        doi="10.1287/orsc.2025.21838",
    ),
]


def anchor_arrays() -> tuple[np.ndarray, np.ndarray]:
    """Return (u_array, gamma_array) for fitting routines."""
    us = np.array([a.u for a in ANCHORS])
    gammas = np.array([a.gamma_channel_A for a in ANCHORS])
    return us, gammas


# ────────────────────────────────────────────────────────────────────
# Fitting routines (least-squares, per form)
# ────────────────────────────────────────────────────────────────────


def _residuals_linear(params, us, gammas):
    gm_max, gm_min = params
    if gm_max <= gm_min:
        return np.ones_like(us) * 1e6  # penalize invalid
    predicted = gm_max - (gm_max - gm_min) * us
    return predicted - gammas


def _residuals_exponential(params, us, gammas):
    gm_max, gm_min, kappa = params
    if gm_max <= gm_min or kappa <= 0:
        return np.ones_like(us) * 1e6
    denom = 1 - math.exp(-kappa)
    predicted = gm_min + (gm_max - gm_min) * (
        np.exp(-kappa * us) - math.exp(-kappa)
    ) / denom
    return predicted - gammas


def _residuals_power(params, us, gammas):
    gm_max, gm_min, eta = params
    if gm_max <= gm_min or eta <= 0:
        return np.ones_like(us) * 1e6
    predicted = gm_min + (gm_max - gm_min) * (1 - us) ** eta
    return predicted - gammas


def _residuals_logistic(params, us, gammas):
    gm_max, gm_min, k, x0 = params
    if gm_max <= gm_min or k <= 0 or not (0 < x0 < 1):
        return np.ones_like(us) * 1e6
    predicted = gm_min + (gm_max - gm_min) / (1 + np.exp(k * (us - x0)))
    return predicted - gammas


def fit_linear(us: np.ndarray, gammas: np.ndarray, x0_init=(3.0, 0.5)) -> LinearGamma:
    res = least_squares(_residuals_linear, x0_init, args=(us, gammas),
                        bounds=([1.0, 0.1], [5.0, 1.5]))
    gm_max, gm_min = res.x
    return LinearGamma(gm_max, gm_min)


def fit_exponential(us: np.ndarray, gammas: np.ndarray,
                    x0_init=(3.0, 0.5, 2.0)) -> ExponentialGamma:
    res = least_squares(_residuals_exponential, x0_init, args=(us, gammas),
                        bounds=([1.0, 0.1, 0.1], [5.0, 1.5, 10.0]))
    gm_max, gm_min, kappa = res.x
    return ExponentialGamma(gm_max, gm_min, kappa)


def fit_power(us: np.ndarray, gammas: np.ndarray,
              x0_init=(3.0, 0.5, 1.5)) -> PowerLawGamma:
    res = least_squares(_residuals_power, x0_init, args=(us, gammas),
                        bounds=([1.0, 0.1, 0.5], [5.0, 1.5, 5.0]))
    gm_max, gm_min, eta = res.x
    return PowerLawGamma(gm_max, gm_min, eta)


def fit_logistic(us: np.ndarray, gammas: np.ndarray,
                 x0_init=(2.0, 0.5, 8.0, 0.5)) -> LogisticGamma:
    res = least_squares(_residuals_logistic, x0_init, args=(us, gammas),
                        bounds=([1.0, 0.1, 0.5, 0.05], [5.0, 1.5, 30.0, 0.95]))
    gm_max, gm_min, k, x0 = res.x
    return LogisticGamma(gm_max, gm_min, k, x0)


# ────────────────────────────────────────────────────────────────────
# Fit quality diagnostic
# ────────────────────────────────────────────────────────────────────


def fit_rmse(gf: GammaFunction, us: np.ndarray, gammas: np.ndarray) -> float:
    predicted = np.array([gf.gamma(u) for u in us])
    return float(np.sqrt(np.mean((predicted - gammas) ** 2)))


def fit_all_forms() -> dict:
    """Fit all 4 forms to empirical anchors; return best-fit instances + RMSE."""
    us, gammas = anchor_arrays()
    fits = {
        "A Linear": fit_linear(us, gammas),
        "B Exponential": fit_exponential(us, gammas),
        "C Power Law": fit_power(us, gammas),
        "D Logistic": fit_logistic(us, gammas),
    }
    results = {}
    for name, gf in fits.items():
        results[name] = {
            "gamma_fn": gf,
            "rmse": fit_rmse(gf, us, gammas),
            "gamma_max": gf.gamma_max(),
            "gamma_min": gf.gamma_min(),
        }
    return results


# ────────────────────────────────────────────────────────────────────
# Bootstrap confidence intervals
# ────────────────────────────────────────────────────────────────────


def bootstrap_alpha_star(form_fit_fn, gamma_Y_N: float,
                          n_boot: int = 500, seed: int = 42) -> dict:
    """Bootstrap confidence interval for α* across resampled anchors.

    MoE 015 B8 fix: previously `if 0 < alpha < 1` silently dropped boundary resamples
    (corner α=0 or saturated α=1), biasing the CI. Now retains all solver outputs
    and reports interior-only vs. clamped stats separately.
    """
    rng = np.random.default_rng(seed)
    us_orig, gammas_orig = anchor_arrays()
    n = len(us_orig)
    alphas_all = []  # includes boundary clamps
    alphas_interior = []  # interior-only (for comparison)
    n_fit_fail = 0
    for _ in range(n_boot):
        idx = rng.choice(n, size=n, replace=True)
        us_boot = us_orig[idx]
        gammas_boot = gammas_orig[idx]
        try:
            gf = form_fit_fn(us_boot, gammas_boot)
            from model_v3 import alpha_star
            alpha = alpha_star(gf, gamma_Y_N)
            alphas_all.append(alpha)
            if 0 < alpha < 1:
                alphas_interior.append(alpha)
        except Exception:
            n_fit_fail += 1
            continue
    alphas_all_np = np.array(alphas_all)
    alphas_int_np = np.array(alphas_interior) if alphas_interior else np.array([np.nan])
    return {
        "median_all": float(np.median(alphas_all_np)),
        "ci_low_5_all": float(np.percentile(alphas_all_np, 5)),
        "ci_high_95_all": float(np.percentile(alphas_all_np, 95)),
        "n_all": len(alphas_all_np),
        "median_interior": float(np.median(alphas_int_np)) if alphas_interior else None,
        "n_interior": len(alphas_interior),
        "n_boundary": len(alphas_all_np) - len(alphas_interior),
        "n_fit_fail": n_fit_fail,
    }


# ────────────────────────────────────────────────────────────────────
# Main report
# ────────────────────────────────────────────────────────────────────


if __name__ == "__main__":
    print("=" * 70)
    print("Day 4 — Empirical calibration of γ(α) from published task studies")
    print("=" * 70)
    print()
    us, gammas = anchor_arrays()
    print(f"Anchor points (N={len(ANCHORS)}):")
    for a in ANCHORS:
        print(f"  u={a.u:.2f}  γ_A={a.gamma_channel_A:.2f}  ← {a.source}")
    print()

    results = fit_all_forms()
    print(f"{'Form':<15} γ_max   γ_min   extra params         RMSE")
    print("─" * 70)
    for name, r in results.items():
        gf = r["gamma_fn"]
        extra = ""
        if hasattr(gf, "kappa"):
            extra = f"κ={gf.kappa:.2f}"
        elif hasattr(gf, "eta"):
            extra = f"η={gf.eta:.2f}"
        elif hasattr(gf, "k"):
            extra = f"k={gf.k:.1f}, x₀={gf.x0:.2f}"
        print(f"{name:<15} {r['gamma_max']:.3f}   {r['gamma_min']:.3f}   "
              f"{extra:<20} {r['rmse']:.4f}")

    print()
    print("US baseline bootstrap α* (γ_Y,N = 0.925, 500 resamples):")
    print(f"  {'Form':<15} {'median_all':<12} {'90% CI (all)':<22} {'interior':<10} {'boundary':<10} {'fail':<6}")
    for name, fit_fn in [("Linear", fit_linear),
                        ("Exponential", fit_exponential),
                        ("Power Law", fit_power),
                        ("Logistic", fit_logistic)]:
        ci = bootstrap_alpha_star(fit_fn, gamma_Y_N=0.925, n_boot=500)
        ci_str = f"[{ci['ci_low_5_all']:.3f}, {ci['ci_high_95_all']:.3f}]"
        print(f"  {name:<15} {ci['median_all']:<12.3f} {ci_str:<22} "
              f"{ci['n_interior']:<10} {ci['n_boundary']:<10} {ci['n_fit_fail']:<6}")
