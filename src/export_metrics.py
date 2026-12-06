"""
Export baseline metrics to metrics.json (single source of truth for all documents).

Every headline number appearing in derivation.md, README.md, week1-build.md, and
manual-studenti*.md MUST pull from here. tests/test_doc_consistency.py verifies
cross-document consistency.

Run: python src/export_metrics.py
Output: metrics.json in project root.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import model_v2 as mv


def round_or_nan(x, ndigits: int = 4):
    """Return rounded float, or None if non-finite (so strict JSON serializes as null)."""
    try:
        v = float(x)
        if not math.isfinite(v):
            return None
        return round(v, ndigits)
    except (ValueError, TypeError):
        return None


def build_metrics() -> dict:
    """Compute all baseline metrics and return as serializable dict."""
    prim, shock, macro = mv.baseline()

    # Pre-shock quantities
    shock_zero = mv.no_shock(prim, shock)
    y_star_0 = mv.equilibrium_output(prim, shock_zero, macro)
    C_star_0 = mv.realized_consumption(prim, macro, shock_zero, y_star_0)
    I_star_0 = mv.realized_investment(prim, shock_zero, macro, y_star_0)

    # Post-shock static potential
    Y_N = mv.output_net(prim, shock)
    Y_G = mv.output_gross(prim, shock)
    W = mv.labor_income(prim, shock)
    Pi_N = mv.capital_income_net(prim, shock)
    C_pot = mv.consumption_potential(prim, shock)
    h_alpha = mv.profit_share(prim, shock)

    # Post-shock BM equilibrium
    y_star = mv.equilibrium_output(prim, shock, macro)
    C_star = mv.realized_consumption(prim, macro, shock, y_star)
    I_star = mv.realized_investment(prim, shock, macro, y_star)
    W_star = mv.realized_labor_income(prim, shock, y_star)
    Pi_star = mv.realized_capital_income(prim, shock, y_star)

    # Thresholds
    gY_N = mv.gamma_Y_net(shock)
    gY_G = mv.gamma_Y_gross(shock)
    gC = mv.gamma_C(prim, shock)
    omega_L_star = mv.omega_L_critical(prim, shock)

    # Policy counterfactuals — raw lever
    g_UBI = mv.gamma_C_UBI(prim, shock, 0.15)
    g_auto = mv.gamma_C_auto_tax(prim, shock, 0.30)
    g_reinst = mv.gamma_C_reinstatement(prim, shock, 0.30)
    g_chips = mv.gamma_C_chips_act(prim, shock, 0.35)

    # Budget-normalized ranking (5% of Y_0)
    budget_ranking = mv.budget_normalized_ranking(prim, shock, 0.05)

    # Monte Carlo at γ=1.0 for both regimes
    sr_mc = mv.monte_carlo_paradox_probability(1.0, mv.short_run_ranges(), 10_000, 42)
    lr_mc = mv.monte_carlo_paradox_probability(1.0, mv.long_run_ranges(), 10_000, 42)

    # Empirical bridge (Week 3 Day 1, rewritten Week 4 Day 1 two-channel)
    import empirical_bridge as eb
    empirical_table = eb.build_empirical_table()

    # Cross-country I/O calibration (Week 3 Day 2)
    import calibration_IO as cio
    cross_country = cio.build_cross_country_table()

    # Open-economy BM equilibrium (Week 3 Day 3-4)
    y_star_open = mv.equilibrium_output_open(prim, shock, macro)
    C_star_open = mv.realized_consumption(prim, macro, shock, y_star_open)
    I_star_open = mv.realized_investment(prim, shock, macro, y_star_open)
    W_star_open = mv.realized_labor_income(prim, shock, y_star_open)
    Pi_star_open = mv.realized_capital_income(prim, shock, y_star_open)
    NX_AI = mv.net_exports_AI(prim, shock)

    # Pre-shock C_star_0 for percent-change math
    pre_shock_C_star_0_val = C_star_0

    # Pytest verification count (structured)
    import subprocess
    pytest_result = subprocess.run(
        ["python3", "-m", "pytest", "tests/", "--collect-only", "-q"],
        capture_output=True, text=True, cwd=str(Path(__file__).resolve().parents[1])
    )
    tests_collected = 0
    for line in pytest_result.stdout.splitlines():
        if "test" in line and "collected" in line:
            try:
                tests_collected = int(line.split()[0])
            except (ValueError, IndexError):
                pass

    metrics = {
        "schema_version": "week2-day4",
        "generated_at": "2026-12-02",
        "primitives": {
            "L_0": prim.L_0, "w_0": prim.w_0, "s": prim.s,
            "c_ell": prim.c_ell, "c_AI": prim.c_AI, "c_k": prim.c_k,
            "Y_0": round_or_nan(prim.Y_0),
            "wL_0": round_or_nan(prim.wL_0),
            "rK_0": round_or_nan(prim.rK_0),
            "C_0_static": round_or_nan(prim.C_0),
            "h_0": round_or_nan(prim.h_0),
        },
        "shock_baseline": {
            "alpha": shock.alpha, "beta": shock.beta, "gamma": shock.gamma,
            "p_AI": shock.p_AI,
            "omega_L": shock.omega_L, "omega_K": shock.omega_K,
            "m_M": shock.m_M, "m_D": shock.m_D, "m": shock.m,
            "is_profitable": shock.is_profitable,
        },
        "macro_autocalibrated": {
            "i_u": macro.i_u, "i_h": macro.i_h, "i_AI": macro.i_AI,
            "C_to_Y_target": macro.C_to_Y_target,
            "C_a_ratio": round_or_nan(macro.C_a_ratio),
            "I_a_0_ratio": round_or_nan(macro.I_a_0_ratio),
        },
        "pre_shock_equilibrium": {
            "y_star_0": round_or_nan(y_star_0),
            "y_star_0_equals_Y_0": abs(y_star_0 - prim.Y_0) < 1e-10,
            "C_star_0": round_or_nan(C_star_0),
            "I_star_0": round_or_nan(I_star_0),
            "C_to_Y_realized": round_or_nan(C_star_0 / y_star_0),
        },
        "post_shock_static": {
            "Y_N": round_or_nan(Y_N),
            "Y_G": round_or_nan(Y_G),
            "W": round_or_nan(W),
            "Pi_N": round_or_nan(Pi_N),
            "C_potential": round_or_nan(C_pot),
            "h_alpha": round_or_nan(h_alpha),
            "identity_YN_minus_W_minus_PiN": round_or_nan(Y_N - W - Pi_N, 14),
        },
        "post_shock_BM_equilibrium": {
            "y_star": round_or_nan(y_star),
            "u_capacity_utilization": round_or_nan(y_star / Y_N),
            "C_star": round_or_nan(C_star),
            "I_star": round_or_nan(I_star),
            "W_star": round_or_nan(W_star),
            "Pi_star": round_or_nan(Pi_star),
            "identity_y_C_I": round_or_nan(y_star - C_star - I_star, 14),
            "identity_y_W_Pi": round_or_nan(y_star - W_star - Pi_star, 14),
        },
        "thresholds": {
            "gamma_Y_net": round_or_nan(gY_N),
            "gamma_Y_gross": round_or_nan(gY_G),
            "gamma_C": round_or_nan(gC),
            "paradox_width": round_or_nan(gC - gY_N),
            "omega_L_star": round_or_nan(omega_L_star),
            "omega_L_star_exceeds_feasible": omega_L_star > (1 - shock.m),
            "dgamma_C_dp_AI": round_or_nan(mv.dgamma_C_dpAI(prim, shock)),
            "regime": mv.regime(prim, shock),
            "wage_led": mv.is_wage_led(prim, macro),
        },
        "policies_raw_lever": {
            "baseline_gamma_C": round_or_nan(gC),
            "UBI_tau_k_0.15": {
                "gamma_C": round_or_nan(g_UBI),
                "reduction_pct": round_or_nan((g_UBI - gC) / gC * 100, 2),
            },
            "AutoTax_tau_AI_0.30": {
                "gamma_C": round_or_nan(g_auto),
                "reduction_pct": round_or_nan((g_auto - gC) / gC * 100, 2),
            },
            "Reinstatement_delta_beta_0.30": {
                "gamma_C": round_or_nan(g_reinst),
                "reduction_pct": round_or_nan((g_reinst - gC) / gC * 100, 2),
            },
            "CHIPS_omega_L_0.35": {
                "gamma_C": round_or_nan(g_chips),
                "reduction_pct": round_or_nan((g_chips - gC) / gC * 100, 2),
            },
        },
        "policies_budget_normalized_5pct_Y0": {
            name: {
                "lever_value": round_or_nan(lever, 4),
                "delta_gamma_C": round_or_nan(d_gC),
                "feasible": feas,
            }
            for name, (lever, d_gC, feas) in budget_ranking.items()
        },
        "post_shock_open_equilibrium": {
            "y_star_open": round_or_nan(y_star_open),
            "C_star_open": round_or_nan(C_star_open),
            "I_star_open": round_or_nan(I_star_open),
            "W_star_open": round_or_nan(W_star_open),
            "Pi_star_open": round_or_nan(Pi_star_open),
            "NX_AI": round_or_nan(NX_AI),
            "delta_y_pct_closed_vs_open": round_or_nan(
                (y_star_open - y_star) / y_star * 100, 4),
            "delta_y_pct_from_Y_0": round_or_nan(
                (y_star_open - prim.Y_0) / prim.Y_0 * 100, 4),
            "delta_C_pct_from_C_0": round_or_nan(
                (C_star_open - pre_shock_C_star_0_val) / pre_shock_C_star_0_val * 100, 4),
            "identity_y_C_I_NX": round_or_nan(
                y_star_open - C_star_open - I_star_open - NX_AI, 14),
        },
        "cross_country_IO_week3_day2": cross_country,
        "empirical_bridge_week3_day1": empirical_table,
        "verification": {
            "tests_collected": int(tests_collected),
            "test_status": "run `pytest tests/ --cache-clear -q` to verify pass count",
        },
        "monte_carlo_gamma_1": {
            "short_run_transition": {
                "n_samples": sr_mc["n_valid_samples"],
                "p_unprofitable": round_or_nan(sr_mc["p_unprofitable"], 4),
                "p_joint_contraction": round_or_nan(sr_mc["p_joint_contraction"], 4),
                "p_paradox": round_or_nan(sr_mc["p_paradox"], 4),
                "p_joint_expansion": round_or_nan(sr_mc["p_joint_expansion"], 4),
                "p_inverted_paradox": round_or_nan(sr_mc["p_inverted_paradox"], 4),
                "mean_gamma_C": round_or_nan(sr_mc["mean_gamma_C"]),
            },
            "long_run_adjustment": {
                "n_samples": lr_mc["n_valid_samples"],
                "p_unprofitable": round_or_nan(lr_mc["p_unprofitable"], 4),
                "p_joint_contraction": round_or_nan(lr_mc["p_joint_contraction"], 4),
                "p_paradox": round_or_nan(lr_mc["p_paradox"], 4),
                "p_joint_expansion": round_or_nan(lr_mc["p_joint_expansion"], 4),
                "p_inverted_paradox": round_or_nan(lr_mc["p_inverted_paradox"], 4),
                "mean_gamma_C": round_or_nan(lr_mc["mean_gamma_C"]),
            },
        },
    }
    return metrics


def write_metrics(path: Path) -> None:
    metrics = build_metrics()
    # Strict JSON: no NaN / Infinity in output (RFC 8259 compliant)
    path.write_text(json.dumps(metrics, indent=2, allow_nan=False))
    print(f"Wrote {path}")
    # Print a short summary
    print(f"Baseline γ_Y_net = {metrics['thresholds']['gamma_Y_net']}")
    print(f"Baseline γ_C     = {metrics['thresholds']['gamma_C']}")
    print(f"Paradox width    = {metrics['thresholds']['paradox_width']}")
    print(f"Regime           = {metrics['thresholds']['regime']}")
    print(f"SR MC P(paradox) = {metrics['monte_carlo_gamma_1']['short_run_transition']['p_paradox']}")
    print(f"LR MC P(paradox) = {metrics['monte_carlo_gamma_1']['long_run_adjustment']['p_paradox']}")


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "metrics.json"
    write_metrics(out)
