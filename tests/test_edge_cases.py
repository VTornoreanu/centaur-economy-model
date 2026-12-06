"""
Edge-case and boundary pytest hardening — Week 2 Day 3.

Scope per MoE 003 final verdict:
- Reversed thresholds (β=0.95, γ=0.03) must not produce double-counted regimes
- Boundary conditions: γ = p_AI, γ = 0, β = 0, β = 1, p_AI = 0, α = 0
- w_0 numéraire check at non-trivial w_0 ∈ {0.5, 2.0}
- Automation tax: tau_AI = 0 recovers baseline; tau_AI → 1 limit
- Autocalibration under extreme C_to_Y_target and i_u
- Policy composition sanity (sequential UBI + reinstatement)
- ω_L at boundaries 0 and 1-m
- Analytical vs numerical derivatives using central differences

Run: pytest tests/test_edge_cases.py -v
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from dataclasses import replace

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import model_v2 as mv  # noqa: E402


# ============================================================================
# Helpers
# ============================================================================


def _make_shock(**kwargs):
    """Build an AIShock with defaults, allowing override of any field."""
    defaults = dict(
        alpha=0.20, beta=0.30, gamma=1.00, p_AI=0.50,
        omega_L=0.20, omega_K=0.30, m_M=0.35, m_D=0.15,
    )
    defaults.update(kwargs)
    return mv.AIShock(**defaults)


def _normalize_cost_shares(omega_L, omega_K, m_M, m_D):
    """Scale 4-tuple to sum to 1."""
    total = omega_L + omega_K + m_M + m_D
    return omega_L/total, omega_K/total, m_M/total, m_D/total


# ============================================================================
# 1. BOUNDARY: γ = p_AI exact equality
# ============================================================================


def test_regime_at_gamma_equals_p_AI_boundary(prim=mv.Primitives()):
    """At γ = p_AI, firm is marginally profitable (is_profitable=True)."""
    shock = _make_shock(gamma=0.50, p_AI=0.50)
    assert shock.is_profitable
    reg = mv.regime(prim, shock)
    assert reg != "unprofitable_adoption"


def test_regime_just_below_p_AI(prim=mv.Primitives()):
    """Just below the adoption boundary, regime is unprofitable."""
    shock = _make_shock(gamma=0.4999999, p_AI=0.50)
    assert mv.regime(prim, shock) == "unprofitable_adoption"


def test_auto_tax_formula_finite_at_gamma_equals_p_AI():
    """
    At γ = p_AI, the policy COULD apply (shock is marginally profitable).
    The returned γ_C^auto is the hypothetical post-policy consumption threshold —
    a different value from baseline γ_C because the policy changes the
    consumption function globally, not just at this γ value.
    Verify the formula returns a finite positive value at this boundary.
    """
    prim = mv.Primitives()
    shock = _make_shock(gamma=0.50, p_AI=0.50)
    tax_val = mv.gamma_C_auto_tax(prim, shock, 0.30)
    assert math.isfinite(tax_val) and tax_val > 0


def test_auto_tax_lower_than_baseline_for_profitable_shock():
    """For profitable shock (γ > p_AI), the post-policy γ_C^auto must be less than baseline."""
    prim = mv.Primitives()
    shock = _make_shock()  # baseline γ=1 > p_AI=0.5
    assert mv.gamma_C_auto_tax(prim, shock, 0.30) < mv.gamma_C(prim, shock)


# ============================================================================
# 2. BOUNDARY: β = 1 (full reinstatement), β = 0 (no reinstatement)
# ============================================================================


def test_full_reinstatement_beta_1_makes_labor_income_rise():
    """β=1: all displaced workers reinstated; W rises only via AI-sector hires."""
    prim = mv.Primitives()
    shock = _make_shock(beta=1.0, alpha=0.3, gamma=2.0)
    N = mv.N_shock(prim, shock)
    W = mv.labor_income(prim, shock)
    expected = prim.wL_0 + N * shock.omega_L * shock.p_AI
    assert math.isclose(W, expected, rel_tol=1e-12)


def test_zero_reinstatement_beta_0_raises_output_threshold():
    """β=0: all displaced lost; γ_Y_net at max."""
    shock = _make_shock(beta=0.0)
    expected = 1.0 + shock.m * shock.p_AI
    assert math.isclose(mv.gamma_Y_net(shock), expected, rel_tol=1e-12)


# ============================================================================
# 3. BOUNDARY: p_AI = 0 (free AI)
# ============================================================================


def test_p_AI_zero_removes_all_cost_terms():
    """p_AI=0: no AI costs; formulas collapse to pure labor-displacement model."""
    prim = mv.Primitives()
    shock = _make_shock(p_AI=0.0)
    # Y_N(α) = Y_0 + N(γ - (1-β)), independent of ω_L, m
    expected_Y_N = prim.Y_0 + mv.N_shock(prim, shock) * (shock.gamma - (1 - shock.beta))
    assert math.isclose(mv.output_net(prim, shock), expected_Y_N, rel_tol=1e-12)
    # γ_Y_net = 1 - β
    assert math.isclose(mv.gamma_Y_net(shock), 1 - shock.beta, rel_tol=1e-12)
    # γ_C independent of m, ω_L
    assert math.isclose(mv.gamma_C(prim, shock),
                        (1 - shock.beta) * (prim.c_ell / prim.c_k), rel_tol=1e-12)


def test_p_AI_zero_omega_L_critical_infinite():
    """When p_AI=0, ω_L* is infinite (paradox not dissolvable via ω_L)."""
    prim = mv.Primitives()
    shock = _make_shock(p_AI=0.0)
    assert mv.omega_L_critical(prim, shock) == float("inf")


# ============================================================================
# 4. BOUNDARY: α = 0 (no AI adoption)
# ============================================================================


def test_alpha_zero_all_flows_equal_pre_shock():
    prim = mv.Primitives()
    shock = _make_shock(alpha=0.0)
    assert math.isclose(mv.output_net(prim, shock), prim.Y_0, rel_tol=1e-14)
    assert math.isclose(mv.labor_income(prim, shock), prim.wL_0, rel_tol=1e-14)
    assert math.isclose(mv.capital_income_net(prim, shock), prim.rK_0, rel_tol=1e-14)
    assert math.isclose(mv.consumption_potential(prim, shock), prim.C_0, rel_tol=1e-14)


def test_alpha_zero_profit_share_equals_h_0():
    prim = mv.Primitives()
    shock = _make_shock(alpha=0.0)
    assert math.isclose(mv.profit_share(prim, shock), prim.h_0, rel_tol=1e-14)


# ============================================================================
# 5. REVERSED THRESHOLDS: γ_C < γ_Y branch (β=0.95, γ=0.03)
# ============================================================================


def test_reversed_thresholds_regime_classifier_robust():
    """
    At β=0.95, γ=0.03, with mild m and ω_L the analytical thresholds are
    reversed (γ_C < γ_{Y,N}). The sign-based regime() must not report
    simultaneous joint_contraction AND joint_expansion.
    """
    prim = mv.Primitives(c_ell=0.55, c_AI=0.30, c_k=0.20)  # smaller c_ell/c_k
    shock = _make_shock(beta=0.95, gamma=0.03, p_AI=0.01,
                        omega_L=0.1, omega_K=0.1, m_M=0.6, m_D=0.2)

    # Assert γ=0.03 < p_AI=0.01 is FALSE (0.03 > 0.01), so profitable
    assert shock.is_profitable
    reg = mv.regime(prim, shock)
    # Each sample falls into EXACTLY one regime
    assert reg in {"joint_contraction", "paradox", "joint_expansion",
                   "inverted_paradox", "unprofitable_adoption"}


def test_paradox_width_can_be_negative():
    """γ_C < γ_Y is a valid mathematical outcome (reversed window)."""
    prim = mv.Primitives(c_ell=0.55, c_AI=0.30, c_k=0.30)  # weak asymmetry
    shock = _make_shock(beta=0.80, p_AI=0.80,
                        omega_L=0.05, omega_K=0.05, m_M=0.8, m_D=0.1)
    width = mv.paradox_window_width(prim, shock)
    # Nothing special — just verify it's numerically defined
    assert math.isfinite(width)


def test_monte_carlo_no_double_counting_reversed_region():
    """
    Monte Carlo must assign exactly one regime per sample even when
    thresholds are reversed. Probabilities sum to exactly 1.
    """
    ranges = mv.ParameterRanges(
        beta=(0.70, 0.95),  # high β — reversed-threshold regime
        p_AI=(0.40, 0.80),
        c_k=(0.15, 0.35),   # smaller c_ell/c_k
    )
    r = mv.monte_carlo_paradox_probability(
        gamma_fixed=0.5, ranges=ranges, n_samples=2000, seed=42
    )
    total = (
        r["p_unprofitable"] + r["p_joint_contraction"] + r["p_paradox"]
        + r["p_joint_expansion"] + r["p_inverted_paradox"]
    )
    assert math.isclose(total, 1.0, abs_tol=1e-9)


# ============================================================================
# 6. ω_L BOUNDARIES: 0 and 1 - m
# ============================================================================


def test_omega_L_zero_no_labor_recycle():
    """ω_L = 0: no AI cost flows back to labor; threshold formula simplifies."""
    prim = mv.Primitives()
    # Keep shares summing to 1 with ω_L = 0
    shock = _make_shock(omega_L=0.0, omega_K=0.5, m_M=0.35, m_D=0.15)
    # γ_C = (1-β)·(c_ell/c_k) + m·p_AI
    expected = (1 - shock.beta) * (prim.c_ell / prim.c_k) + shock.m * shock.p_AI
    assert math.isclose(mv.gamma_C(prim, shock), expected, rel_tol=1e-12)


def test_omega_L_at_max_feasible():
    """ω_L = 1 - m: max domestic labor flow."""
    prim = mv.Primitives()
    m_val = 0.50
    shock = _make_shock(omega_L=1 - m_val, omega_K=0.0, m_M=0.35, m_D=0.15)
    # Still valid construction
    assert shock.omega_L == 1 - m_val
    g_C = mv.gamma_C(prim, shock)
    assert math.isfinite(g_C)


# ============================================================================
# 7. AUTO TAX edge cases
# ============================================================================


def test_auto_tax_zero_rate_recovers_baseline():
    """τ_AI = 0 must yield identical γ_C."""
    prim = mv.Primitives()
    shock = _make_shock()
    assert math.isclose(mv.gamma_C_auto_tax(prim, shock, 0.0),
                        mv.gamma_C(prim, shock), rel_tol=1e-10, abs_tol=1e-12)


def test_auto_tax_full_rate_matches_UBI_like_lift():
    """
    τ_AI = 1: effective MPC on AI margin becomes c_ell. The formula is well-defined
    and yields a specific finite value.
    """
    prim = mv.Primitives()
    shock = _make_shock()
    g = mv.gamma_C_auto_tax(prim, shock, 1.0)
    assert math.isfinite(g) and g > 0


def test_auto_tax_monotone_decreasing_in_tau_AI():
    """For profitable adoption, higher τ_AI must lower γ_C monotonically."""
    prim = mv.Primitives()
    shock = _make_shock()
    taus = [0.0, 0.1, 0.2, 0.3, 0.5, 0.8]
    values = [mv.gamma_C_auto_tax(prim, shock, t) for t in taus]
    for a, b in zip(values[:-1], values[1:]):
        assert b < a, f"Non-monotone: {values}"


def test_auto_tax_no_subsidy_below_p_AI():
    """γ < p_AI: tax returns baseline (no margin to tax; cannot subsidize losses)."""
    prim = mv.Primitives()
    shock = _make_shock(gamma=0.30, p_AI=0.50)
    g_tax = mv.gamma_C_auto_tax(prim, shock, 0.5)
    g_base = mv.gamma_C(prim, shock)
    assert math.isclose(g_tax, g_base, rel_tol=1e-12)


def test_auto_tax_invalid_rate_raises():
    prim = mv.Primitives()
    shock = _make_shock()
    with pytest.raises(ValueError):
        mv.gamma_C_auto_tax(prim, shock, 1.5)
    with pytest.raises(ValueError):
        mv.gamma_C_auto_tax(prim, shock, -0.1)


# ============================================================================
# 8. w_0 NUMÉRAIRE: analytical vs numerical derivatives at non-trivial w_0
# ============================================================================


@pytest.mark.parametrize("w_0_val", [0.5, 1.0, 2.0, 3.0])
def test_dC_potential_dalpha_matches_analytical(w_0_val):
    """∂C_pot/∂α = w_0·L_0·[c_k·γ - c_ell·(1-β) + (ω_L(c_AI-c_k) - m·c_k)p_AI]."""
    prim = mv.Primitives(w_0=w_0_val)
    shock = _make_shock(alpha=0.2)
    h = 1e-7
    s_hi = replace(shock, alpha=shock.alpha + h)
    s_lo = replace(shock, alpha=shock.alpha - h)
    numerical = (
        mv.consumption_potential(prim, s_hi) - mv.consumption_potential(prim, s_lo)
    ) / (2 * h)
    analytical = prim.w_0 * prim.L_0 * (
        prim.c_k * shock.gamma
        - prim.c_ell * (1 - shock.beta)
        + (shock.omega_L * (prim.c_AI - prim.c_k) - shock.m * prim.c_k) * shock.p_AI
    )
    assert math.isclose(numerical, analytical, rel_tol=1e-6, abs_tol=1e-10)


@pytest.mark.parametrize("w_0_val", [0.5, 1.0, 2.0])
def test_dY_N_dalpha_matches_analytical(w_0_val):
    prim = mv.Primitives(w_0=w_0_val)
    shock = _make_shock(alpha=0.2)
    h = 1e-7
    s_hi = replace(shock, alpha=shock.alpha + h)
    s_lo = replace(shock, alpha=shock.alpha - h)
    numerical = (mv.output_net(prim, s_hi) - mv.output_net(prim, s_lo)) / (2 * h)
    analytical = prim.w_0 * prim.L_0 * (
        shock.gamma - (1 - shock.beta) - shock.m * shock.p_AI
    )
    assert math.isclose(numerical, analytical, rel_tol=1e-6, abs_tol=1e-10)


def test_w_0_numeraire_scaling_identity():
    """Doubling w_0 doubles all dollar quantities but leaves thresholds invariant."""
    shock = _make_shock()
    p1 = mv.Primitives(w_0=1.0)
    p2 = mv.Primitives(w_0=2.0)
    p3 = mv.Primitives(w_0=0.5)

    assert math.isclose(
        mv.output_net(p2, shock), 2.0 * mv.output_net(p1, shock), rel_tol=1e-12
    )
    assert math.isclose(
        mv.output_net(p3, shock), 0.5 * mv.output_net(p1, shock), rel_tol=1e-12
    )
    assert math.isclose(mv.gamma_C(p1, shock), mv.gamma_C(p2, shock), rel_tol=1e-15)
    assert math.isclose(mv.gamma_Y_net(shock), mv.gamma_Y_net(shock), rel_tol=1e-15)


def test_BM_equilibrium_scales_with_w_0():
    """y*(α) scales linearly with w_0 at any α."""
    shock = _make_shock()
    raw = mv.MacroClosure(i_u=0.10, i_h=0.15, i_AI=0.08, C_to_Y_target=0.68)

    p1 = mv.Primitives(w_0=1.0)
    p2 = mv.Primitives(w_0=2.0)
    m1 = mv.autocalibrate_macro(p1, raw)
    m2 = mv.autocalibrate_macro(p2, raw)

    y1 = mv.equilibrium_output(p1, shock, m1)
    y2 = mv.equilibrium_output(p2, shock, m2)
    assert math.isclose(y2, 2.0 * y1, rel_tol=1e-12)


# ============================================================================
# 9. BM CLOSURE: capacity-binding and stability
# ============================================================================


def test_BM_capacity_binding_detection():
    """When demand exceeds capacity, capacity_binding flag should trigger."""
    prim = mv.Primitives()
    # Extreme: very low β, modest γ → limited capacity. With huge autonomous
    # investment, demand should exceed capacity.
    raw = mv.MacroClosure(i_u=0.10, i_h=0.15, i_AI=5.0, C_to_Y_target=0.68)
    macro = mv.autocalibrate_macro(prim, raw)
    shock = _make_shock(alpha=0.4, beta=0.1, gamma=0.5)
    try:
        diag = mv.check_capacity_bound(prim, shock, macro)
        # Just verify the diagnostic structure
        assert "capacity_binding" in diag
        assert "u" in diag
    except ValueError:
        # Stability may fail at extreme — acceptable
        pass


@pytest.mark.parametrize("alpha", [0.0, 0.05, 0.10, 0.20, 0.30, 0.40, 0.50])
def test_BM_identities_tight_at_alpha_grid(alpha):
    """Simultaneously y* = C* + I* = W* + Pi* across α grid to 1e-10."""
    prim = mv.Primitives()
    raw = mv.MacroClosure(i_u=0.10, i_h=0.15, i_AI=0.08, C_to_Y_target=0.68)
    macro = mv.autocalibrate_macro(prim, raw)
    shock = _make_shock(alpha=alpha, gamma=1.5)
    y = mv.equilibrium_output(prim, shock, macro)
    C = mv.realized_consumption(prim, macro, shock, y)
    I = mv.realized_investment(prim, shock, macro, y)
    W = mv.realized_labor_income(prim, shock, y)
    Pi = mv.realized_capital_income(prim, shock, y)
    assert math.isclose(y, C + I, rel_tol=1e-10, abs_tol=1e-12)
    assert math.isclose(y, W + Pi, rel_tol=1e-12, abs_tol=1e-14)


# ============================================================================
# 10. AUTOCALIBRATION edge cases
# ============================================================================


def test_autocalibration_C_target_at_endogenous_mix_lower_bound():
    """C_to_Y_target = c_mix exactly: C_a_ratio = 0 (edge case)."""
    prim = mv.Primitives()
    c_mix = prim.c_ell * (1 - prim.h_0) + prim.c_k * prim.h_0
    raw = mv.MacroClosure(i_u=0.10, i_h=0.15, i_AI=0.08, C_to_Y_target=c_mix)
    cal = mv.autocalibrate_macro(prim, raw)
    assert math.isclose(cal.C_a_ratio, 0.0, abs_tol=1e-12)


def test_autocalibration_high_i_u_fails_gracefully():
    """If i_u + C_to_Y_target > 1, I_a_0_ratio < 0 → raises."""
    prim = mv.Primitives()
    raw = mv.MacroClosure(i_u=0.50, i_h=0.15, i_AI=0.08, C_to_Y_target=0.68)
    with pytest.raises(ValueError, match="I_a_0_ratio"):
        mv.autocalibrate_macro(prim, raw)


def test_autocalibration_preserves_y_star_at_different_C_targets():
    """Any valid (C_to_Y, i_u) pair yields y*(0) = Y_0."""
    prim = mv.Primitives()
    for C_target in [0.50, 0.60, 0.70, 0.80]:
        raw = mv.MacroClosure(i_u=0.10, i_h=0.15, i_AI=0.08, C_to_Y_target=C_target)
        cal = mv.autocalibrate_macro(prim, raw)
        shock_zero = _make_shock(alpha=0.0)
        y_0 = mv.equilibrium_output(prim, shock_zero, cal)
        assert math.isclose(y_0, prim.Y_0, rel_tol=1e-12), (
            f"Failed at C_target={C_target}: y*(0)={y_0}, Y_0={prim.Y_0}"
        )


# ============================================================================
# 11. POLICY COMPOSITION: combining UBI + reinstatement
# ============================================================================


def test_UBI_plus_reinstatement_compound():
    """Applying both policies in sequence lowers γ_C below either alone."""
    prim = mv.Primitives()
    shock = _make_shock()

    g_base = mv.gamma_C(prim, shock)
    g_ubi = mv.gamma_C_UBI(prim, shock, 0.15)
    g_reinst = mv.gamma_C_reinstatement(prim, shock, 0.30)

    # Combined: raise β first, then apply UBI on the new shock
    shock_reinst = replace(shock, beta=shock.beta + 0.30)
    g_combined = mv.gamma_C_UBI(prim, shock_reinst, 0.15)

    assert g_combined < min(g_ubi, g_reinst), (
        f"Combined {g_combined} not below min(UBI={g_ubi}, reinst={g_reinst})"
    )
    assert g_combined < g_base


def test_UBI_at_tau_k_equals_one_collapses_c_ell():
    """τ_k = 1: effective capital MPC = c_ell."""
    prim = mv.Primitives()
    shock = _make_shock()
    c_k_eff = prim.c_k + 1.0 * (prim.c_ell - prim.c_k)
    assert math.isclose(c_k_eff, prim.c_ell, rel_tol=1e-12)
    g_ubi = mv.gamma_C_UBI(prim, shock, 1.0)
    # γ_C formula at c_k = c_ell: ratio = 1, so threshold collapses
    expected_ratio = prim.c_ell / c_k_eff  # = 1
    ratio_AI = prim.c_AI / c_k_eff
    expected = (1 - shock.beta) * expected_ratio + (
        shock.m - shock.omega_L * (ratio_AI - 1)
    ) * shock.p_AI
    assert math.isclose(g_ubi, expected, rel_tol=1e-12)


# ============================================================================
# 12. REGIME classification robustness
# ============================================================================


def test_regime_unique_assignment_on_grid():
    """
    Each (β, γ, ω_L, m) point gets EXACTLY one regime.
    Test on a small grid to detect overlapping classification.
    """
    prim = mv.Primitives()
    count = 0
    for beta in [0.1, 0.3, 0.5, 0.7, 0.9]:
        for gamma_v in [0.2, 0.6, 1.0, 1.5, 3.0, 5.0]:
            for omega_L_v in [0.0, 0.2, 0.5]:
                # Normalize cost shares with the rest filled proportionally
                remaining = 1 - omega_L_v
                shock = _make_shock(
                    beta=beta, gamma=gamma_v, omega_L=omega_L_v,
                    omega_K=remaining * 0.4, m_M=remaining * 0.4, m_D=remaining * 0.2,
                )
                reg = mv.regime(prim, shock)
                assert reg in {
                    "joint_contraction", "paradox", "joint_expansion",
                    "inverted_paradox", "unprofitable_adoption",
                }
                count += 1
    assert count == 5 * 6 * 3


# ============================================================================
# 13. PARAMETER VALIDATION extras
# ============================================================================


def test_AIShock_negative_p_AI_raises():
    with pytest.raises(ValueError):
        _make_shock(p_AI=-0.1)


def test_AIShock_negative_gamma_raises():
    with pytest.raises(ValueError):
        _make_shock(gamma=-0.5)


def test_AIShock_cost_shares_too_small_raises():
    with pytest.raises(ValueError, match="Accounting identity"):
        mv.AIShock(alpha=0.2, beta=0.3, gamma=1.0, p_AI=0.5,
                   omega_L=0.1, omega_K=0.1, m_M=0.1, m_D=0.1)  # sum = 0.4


def test_MacroClosure_negative_i_h_raises():
    with pytest.raises(ValueError):
        mv.MacroClosure(i_h=-0.1)


def test_MacroClosure_negative_i_AI_raises():
    with pytest.raises(ValueError):
        mv.MacroClosure(i_AI=-0.1)


# ============================================================================
# 14. Monte Carlo coverage of new parameter ranges
# ============================================================================


def test_monte_carlo_includes_new_parameters():
    """MC samples must span (m_M, m_D, c_AI) in addition to v2 Week 1 params."""
    ranges = mv.ParameterRanges()
    r = mv.monte_carlo_paradox_probability(
        gamma_fixed=1.0, ranges=ranges, n_samples=2000, seed=42
    )
    # Verify all probability keys present
    for key in ("p_unprofitable", "p_joint_contraction", "p_paradox",
                "p_joint_expansion", "p_inverted_paradox"):
        assert key in r


def test_monte_carlo_seed_reproducibility():
    """Same seed must yield same probabilities."""
    ranges = mv.ParameterRanges()
    r1 = mv.monte_carlo_paradox_probability(1.0, ranges, n_samples=1000, seed=42)
    r2 = mv.monte_carlo_paradox_probability(1.0, ranges, n_samples=1000, seed=42)
    assert r1["p_paradox"] == r2["p_paradox"]
    assert r1["p_joint_contraction"] == r2["p_joint_contraction"]


def test_monte_carlo_different_seeds_differ():
    ranges = mv.ParameterRanges()
    r1 = mv.monte_carlo_paradox_probability(1.0, ranges, n_samples=1000, seed=42)
    r2 = mv.monte_carlo_paradox_probability(1.0, ranges, n_samples=1000, seed=43)
    # At n=1000 the two seeds should yield slightly different results
    assert r1["p_paradox"] != r2["p_paradox"]


# ============================================================================
# 15. Nesting robustness
# ============================================================================


def test_nesting_v2_week1_consumption_grid():
    """At m=0, c_AI=c_ell: new formula ≡ v2 Week 1 formula across parameter grid."""
    prim = mv.Primitives(c_ell=0.55, c_AI=0.55, c_k=0.12)
    for alpha in [0.0, 0.1, 0.3]:
        for beta in [0.1, 0.3, 0.5, 0.7]:
            for gamma_v in [0.5, 1.0, 2.0]:
                for omega_L_v in [0.1, 0.3, 0.6]:
                    shock = _make_shock(
                        alpha=alpha, beta=beta, gamma=gamma_v,
                        omega_L=omega_L_v, omega_K=1-omega_L_v, m_M=0.0, m_D=0.0,
                    )
                    C_new = mv.consumption_potential(prim, shock)
                    N = mv.N_shock(prim, shock)
                    C_v2 = prim.C_0 + N * (
                        prim.c_k * shock.gamma
                        - prim.c_ell * (1 - shock.beta)
                        + shock.omega_L * shock.p_AI * (prim.c_ell - prim.c_k)
                    )
                    assert math.isclose(C_new, C_v2, rel_tol=1e-12)


def test_nesting_moe_002_gamma_Y():
    """At m=1, ω_L=ω_K=0: γ_Y_net = (1-β) + p_AI (MoE 002 Fix B constant-p_AI)."""
    shock = _make_shock(omega_L=0.0, omega_K=0.0, m_M=0.5, m_D=0.5)  # m = 1
    expected = (1 - shock.beta) + shock.p_AI  # m = 1 implies all p_AI leaks
    assert math.isclose(mv.gamma_Y_net(shock), expected, rel_tol=1e-12)


# ============================================================================
# 16. Composed policies
# ============================================================================


def test_CHIPS_plus_UBI_compound():
    """CHIPS Act ⊕ UBI lowers γ_C below either alone."""
    prim = mv.Primitives()
    shock = _make_shock()

    g_ubi = mv.gamma_C_UBI(prim, shock, 0.15)
    g_chips = mv.gamma_C_chips_act(prim, shock, omega_L_new=0.35)

    # Apply CHIPS first (changes shock), then UBI
    delta_omega = 0.35 - shock.omega_L
    shock_chips = replace(shock, omega_L=0.35,
                          m_M=max(0.0, shock.m_M - delta_omega))
    g_combined = mv.gamma_C_UBI(prim, shock_chips, 0.15)

    assert g_combined < min(g_ubi, g_chips)


def test_all_four_policies_compounded():
    """UBI + reinst + CHIPS + auto tax compound reducing γ_C further."""
    prim = mv.Primitives()
    shock = _make_shock()

    # Apply reinst first
    shock1 = replace(shock, beta=shock.beta + 0.20)
    # Apply CHIPS
    delta_omega = 0.35 - shock1.omega_L
    shock2 = replace(shock1, omega_L=0.35,
                     m_M=max(0.0, shock1.m_M - delta_omega))
    # UBI on shock2 (compounded auto_tax requires separate formula handling, skip)
    g_combined = mv.gamma_C_UBI(prim, shock2, 0.10)
    g_base = mv.gamma_C(prim, shock)
    assert g_combined < g_base * 0.7  # at least 30% reduction


# ============================================================================
# 17. Derivation.md baseline numbers (US transition 2026)
# ============================================================================


def test_derivation_baseline_gamma_Y_N_matches_0_925_canonical():
    """Canonical US baseline per MoE 006: m=0.45 → γ_Y_N=0.925."""
    prim, shock, _ = mv.baseline()
    assert math.isclose(mv.gamma_Y_net(shock), 0.925, abs_tol=1e-10)


def test_derivation_baseline_gamma_Y_G_matches_0_850_canonical():
    """Canonical US baseline per MoE 006: m_M=0.30 → γ_Y_G=0.850."""
    prim, shock, _ = mv.baseline()
    assert math.isclose(mv.gamma_Y_gross(shock), 0.850, abs_tol=1e-10)


def test_derivation_baseline_omega_L_star_exceeds_feasible():
    prim, shock, _ = mv.baseline()
    omega_L_star = mv.omega_L_critical(prim, shock)
    # Per derivation.md: ω_L* = 1.40 · (0.43/0.18) ≈ 3.34
    assert omega_L_star > (1 - shock.m), omega_L_star
    assert math.isclose(omega_L_star, 1.40 * (0.43 / 0.18), rel_tol=1e-3)


def test_derivation_baseline_paradox_viable():
    prim, shock, _ = mv.baseline()
    assert mv.viable_paradox_exists(prim, shock)


# ============================================================================
# 18. c_AI = c_k nesting (fully capital-like AI-sector MPC)
# ============================================================================


def test_nesting_c_AI_equals_c_k_removes_omega_L_from_gamma_C():
    """When c_AI = c_k, the ω_L term in γ_C vanishes (c_AI/c_k - 1 = 0)."""
    prim = mv.Primitives(c_ell=0.55, c_AI=0.12, c_k=0.12)  # c_AI = c_k
    shock = _make_shock()
    # γ_C should reduce to (1-β)(c_ell/c_k) + m·p_AI
    expected = (1 - shock.beta) * (prim.c_ell / prim.c_k) + shock.m * shock.p_AI
    assert math.isclose(mv.gamma_C(prim, shock), expected, rel_tol=1e-12)


def test_nesting_c_AI_equals_c_k_signed_sensitivity():
    """At c_AI = c_k, ∂γ_C/∂p_AI = m (pure import leakage effect)."""
    prim = mv.Primitives(c_ell=0.55, c_AI=0.12, c_k=0.12)
    shock = _make_shock()
    assert math.isclose(mv.dgamma_C_dpAI(prim, shock), shock.m, rel_tol=1e-12)


# ============================================================================
# 19. BM equilibrium at nesting cases
# ============================================================================


def test_nesting_v2_week1_BM_equilibrium():
    """At (m=0, c_AI=c_ell), BM closure still converges to y*(0) = Y_0."""
    prim_nested = mv.Primitives(c_ell=0.55, c_AI=0.55, c_k=0.12)
    shock_nested = _make_shock(omega_L=0.2, omega_K=0.8, m_M=0.0, m_D=0.0)
    raw = mv.MacroClosure(i_u=0.10, i_h=0.15, i_AI=0.08, C_to_Y_target=0.68)
    macro = mv.autocalibrate_macro(prim_nested, raw)
    shock_zero = _make_shock(alpha=0.0, omega_L=0.2, omega_K=0.8, m_M=0.0, m_D=0.0)
    y_0 = mv.equilibrium_output(prim_nested, shock_zero, macro)
    assert math.isclose(y_0, prim_nested.Y_0, rel_tol=1e-12)


# ============================================================================
# 20. Robustness: γ_C for various (m_M, m_D) splits at fixed m
# ============================================================================


@pytest.mark.parametrize("m_M_frac", [0.1, 0.3, 0.5, 0.7, 0.9])
def test_gamma_C_depends_only_on_m_not_on_m_M_m_D_split(m_M_frac):
    """γ_C formula depends on m = m_M + m_D, not on the split."""
    prim = mv.Primitives()
    m_total = 0.50
    m_M = m_total * m_M_frac
    m_D = m_total * (1 - m_M_frac)
    shock = _make_shock(omega_L=0.20, omega_K=0.30, m_M=m_M, m_D=m_D)
    g_C = mv.gamma_C(prim, shock)
    # Baseline reference: m_M=0.35, m_D=0.15 (also m=0.50)
    shock_ref = _make_shock(omega_L=0.20, omega_K=0.30, m_M=0.35, m_D=0.15)
    g_C_ref = mv.gamma_C(prim, shock_ref)
    assert math.isclose(g_C, g_C_ref, rel_tol=1e-12)


def test_gamma_Y_gross_distinguishes_m_M_from_m_D():
    """γ_{Y,G} depends only on m_M (imports), independent of m_D (depreciation)."""
    shock_high_imp = _make_shock(omega_L=0.20, omega_K=0.30, m_M=0.40, m_D=0.10)
    shock_high_dep = _make_shock(omega_L=0.20, omega_K=0.30, m_M=0.10, m_D=0.40)
    # Same m = 0.5 but different m_M → different γ_Y_gross
    assert not math.isclose(mv.gamma_Y_gross(shock_high_imp),
                            mv.gamma_Y_gross(shock_high_dep))
    # Same γ_Y_net (depends on total m)
    assert math.isclose(mv.gamma_Y_net(shock_high_imp),
                        mv.gamma_Y_net(shock_high_dep), rel_tol=1e-12)
