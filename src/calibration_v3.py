"""Day 7 — Rerun US/EU27/Romania calibration with endogenous γ(α).

Compares v3.0 endogenous results (Form A fit from empirical anchors) with
v2.0 constant-γ baseline. Produces a JSON for paper v2.2 Section 4.5.

Output: calibration_v3_results.json
"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from model_v3 import (
    LinearGamma,
    alpha_firm,
    alpha_J_star,
    alpha_star,
)
from onet_calibration import anchor_arrays, fit_linear


# ────────────────────────────────────────────────────────────────────
# v2.0 cross-country calibration (from metrics.json)
# ────────────────────────────────────────────────────────────────────

# MoE 015 B5 fix: Romania MPCs were hardcoded as US values (c_k=0.12). v2.0 Table 1
# canonical Romania has c_ell=0.60, c_AI=0.35, c_k=0.15. Also compute gamma_C from
# primitives (not hardcoded) so this bug cannot recur.
COUNTRIES = {
    "US": {
        "name": "United States",
        "omega_L": 0.20, "omega_K": 0.35, "m_M": 0.30, "m_D": 0.15,
        "m": 0.45, "beta": 0.30, "p_AI": 0.50,
        "c_ell": 0.55, "c_AI": 0.30, "c_k": 0.12,
        "gamma_Y_N": 0.925,  # computed: (1-β) + m·p_AI = 0.70 + 0.225 = 0.925
    },
    "EU27": {
        "name": "European Union (EU27)",
        "omega_L": 0.15, "omega_K": 0.20, "m_M": 0.50, "m_D": 0.15,
        "m": 0.65, "beta": 0.30, "p_AI": 0.50,
        "c_ell": 0.55, "c_AI": 0.30, "c_k": 0.12,
        "gamma_Y_N": 1.025,
    },
    "RO": {
        "name": "Romania",
        "omega_L": 0.12, "omega_K": 0.13, "m_M": 0.60, "m_D": 0.15,
        "m": 0.75, "beta": 0.30, "p_AI": 0.50,
        "c_ell": 0.60, "c_AI": 0.35, "c_k": 0.15,  # Romania canonical MPCs (v2.0 Table 1)
        "gamma_Y_N": 1.075,
    },
}


def compute_gamma_C(c: dict) -> float:
    """γ_C computed from primitives per v2.0 formula (no hardcoding)."""
    return (
        c["c_ell"] * (1 - c["beta"])
        - (c["omega_L"] * (c["c_AI"] - c["c_k"]) - c["m"] * c["c_k"]) * c["p_AI"]
    ) / c["c_k"]


def gamma_C_open(c: dict) -> float:
    """γ_C,open per Prop 8* formula (W.4)."""
    return c["gamma_C"] + c["m_M"] * c["p_AI"] / c["c_k"]


def beta_safe(c: dict, gamma_max: float) -> float:
    """β_safe policy threshold: reintegration rate at which safe window opens."""
    numerator = (
        gamma_max * c["c_k"]
        + (c["omega_L"] * (c["c_AI"] - c["c_k"]) - c["m"] * c["c_k"]) * c["p_AI"]
    )
    return 1 - numerator / c["c_ell"]


# ────────────────────────────────────────────────────────────────────
# Run calibration
# ────────────────────────────────────────────────────────────────────


def run_calibration():
    # Empirical γ(α) fit (Day 4)
    us, gammas = anchor_arrays()
    gf = fit_linear(us, gammas)
    gm_max = gf.gm_max
    gm_min = gf.gm_min

    results = {
        "metadata": {
            "day": "v3.0 Day 7",
            "description": "US/EU27/Romania calibration under endogenous γ(α)",
            "gamma_form": "A Linear (fit to 5 empirical anchors)",
            "gamma_max": round(gm_max, 4),
            "gamma_min": round(gm_min, 4),
            "n_anchors": len(us),
            "comparison": "v2.0 constant γ=1.0 as reference",
        },
        "countries": {},
    }

    for code, c in COUNTRIES.items():
        # Compute gamma_C from primitives (B5 fix — no more hardcoded Romania=3.095 with US MPCs)
        c["gamma_C"] = compute_gamma_C(c)
        aS = alpha_star(gf, c["gamma_Y_N"])
        aJ = alpha_J_star(gf, c["gamma_C"])
        aF = alpha_firm(gf, c["p_AI"])
        gC_open = gamma_C_open(c)
        a_opt = alpha_star(gf, gC_open)  # social optimum per Prop 8*

        # β_safe for gamma_max=2.5 scenario
        b_safe_25 = beta_safe(c, 2.5)
        # β_safe for empirical γ_max
        b_safe_emp = beta_safe(c, gm_max)

        # Market failure gap
        market_fail_gap = aF - aS
        # Prudence gap (clamped: 0 if α_J*=0 corner)
        prudence_gap = aS - aJ
        # Social-vs-firm gap (4-threshold ordering span)
        opt_firm_gap = aF - a_opt

        results["countries"][code] = {
            "name": c["name"],
            "exogenous_parameters": {
                "beta": c["beta"],
                "m_M": c["m_M"],
                "m_D": c["m_D"],
                "m_total": c["m"],
                "p_AI": c["p_AI"],
                "omega_L": c["omega_L"],
                "omega_K": c["omega_K"],
            },
            "exogenous_thresholds": {
                "gamma_Y_N": c["gamma_Y_N"],
                "gamma_C": c["gamma_C"],
                "gamma_C_open": round(gC_open, 4),
            },
            "endogenous_v3_adoption_thresholds": {
                "alpha_J_star": round(aJ, 4),
                "alpha_star": round(aS, 4),
                "alpha_firm": round(aF, 4),
                "alpha_opt_social": round(a_opt, 4),
            },
            "gaps": {
                "market_failure_gap": round(market_fail_gap, 4),
                "prudence_gap": round(prudence_gap, 4),
                "social_vs_firm_gap": round(opt_firm_gap, 4),
            },
            "beta_safe": {
                "gamma_max_2.5": round(b_safe_25, 4),
                f"gamma_max_{gm_max:.2f}_empirical": round(b_safe_emp, 4),
            },
        }

    return results


def compare_v2_vs_v3(results: dict) -> str:
    """Build a human-readable comparison text."""
    lines = []
    lines.append("")
    lines.append("v2.0 (constant γ=1.0) vs v3.0 (endogenous γ(α))")
    lines.append("=" * 80)
    lines.append(f"{'Country':<10} γ_Y,N    γ_C    γ_C,open  α_J*   α*    α_firm  α_opt  Mkt-Fail")
    lines.append("-" * 80)
    for code, r in results["countries"].items():
        e = r["endogenous_v3_adoption_thresholds"]
        t = r["exogenous_thresholds"]
        gaps = r["gaps"]
        lines.append(
            f"{code:<10} "
            f"{t['gamma_Y_N']:<7.3f} "
            f"{t['gamma_C']:<6.3f} "
            f"{t['gamma_C_open']:<8.3f} "
            f"{e['alpha_J_star']:<6.3f} "
            f"{e['alpha_star']:<5.3f} "
            f"{e['alpha_firm']:<6.3f} "
            f"{e['alpha_opt_social']:<6.3f} "
            f"{gaps['market_failure_gap']:<6.3f}"
        )
    lines.append("")
    lines.append("Key findings (v3.0 vs v2.0):")
    lines.append(f"  • Empirical γ_max = {results['metadata']['gamma_max']:.2f}, γ_min = {results['metadata']['gamma_min']:.2f}")
    for code, r in results["countries"].items():
        e = r["endogenous_v3_adoption_thresholds"]
        if e["alpha_J_star"] == 0:
            lines.append(f"  • {code}: α_J* = 0 (corner — consumption falls from first adoption)")
        if e["alpha_opt_social"] == 0:
            lines.append(f"  • {code}: α_opt = 0 (impact-demand social optimum is zero adoption)")
    lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    results = run_calibration()
    out_path = Path(__file__).parent.parent / "metrics_v3.json"
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"✓ metrics_v3.json saved ({out_path})")
    print(compare_v2_vs_v3(results))
