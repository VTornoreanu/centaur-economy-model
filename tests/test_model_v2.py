"""
Test suite for AI-Consumption Threshold Model v2 Week 2 Day 2.

Verifies:
1. Fix B accounting identity Y_N = W + Pi_N (static)
2. Bhaduri-Marglin equilibrium identities y* = W* + Pi* = C* + I*
3. Pre-shock equilibrium: y*(0) = Y_0 exactly
4. Keynesian stability denominator > 0
5. Capacity bound 0 < y* ≤ Y_N
6. Threshold formulas match derivation.md
7. Policy counterfactual monotonicity
8. w_0 numéraire homogeneity
9. Nesting: v2 Week 1 recovery at (m=0, c_AI=c_ell)
10. Monte Carlo probabilities sum to 1

Run with: pytest tests/test_model_v2.py -v
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from dataclasses import replace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import model_v2 as mv  # noqa: E402


# ============================================================================
# Fixtures
# ============================================================================


@pytest.fixture
def base():
    return mv.baseline()


@pytest.fixture
def prim():
    return mv.Primitives()


@pytest.fixture
def shock():
    return mv.AIShock()


@pytest.fixture
def macro(prim):
    raw = mv.MacroClosure(i_u=0.10, i_h=0.15, i_AI=0.08, C_to_Y_target=0.68)
    return mv.autocalibrate_macro(prim, raw)


# ============================================================================
# 1. Fix B accounting identity: Y_N = W + Pi_N
# ============================================================================


def test_fix_B_static_identity(base):
    prim, shock, _ = base
    Y_N = mv.output_net(prim, shock)
    W = mv.labor_income(prim, shock)
    Pi_N = mv.capital_income_net(prim, shock)
    assert math.isclose(Y_N, W + Pi_N, rel_tol=1e-12, abs_tol=1e-14)


@pytest.mark.parametrize("alpha", [0.0, 0.05, 0.15, 0.30, 0.50])
@pytest.mark.parametrize("beta", [0.0, 0.3, 0.6, 0.9])
def test_fix_B_identity_grid(prim, alpha, beta):
    # Use a valid cost decomposition that sums to 1
    shock = mv.AIShock(alpha=alpha, beta=beta, gamma=1.5, p_AI=0.5,
                       omega_L=0.20, omega_K=0.30, m_M=0.35, m_D=0.15)
    Y_N = mv.output_net(prim, shock)
    W = mv.labor_income(prim, shock)
    Pi_N = mv.capital_income_net(prim, shock)
    assert math.isclose(Y_N, W + Pi_N, rel_tol=1e-12, abs_tol=1e-14)


def test_gross_minus_net_equals_depreciation(prim):
    shock = mv.AIShock(alpha=0.3, beta=0.2, gamma=1.5, p_AI=0.6,
                       omega_L=0.15, omega_K=0.25, m_M=0.4, m_D=0.2)
    Y_G = mv.output_gross(prim, shock)
    Y_N = mv.output_net(prim, shock)
    N = mv.N_shock(prim, shock)
    expected = N * shock.m_D * shock.p_AI
    assert math.isclose(Y_G - Y_N, expected, rel_tol=1e-12, abs_tol=1e-14)


# ============================================================================
# 2. Bhaduri-Marglin equilibrium identities
# ============================================================================


def test_BM_identity_y_equals_C_plus_I(base):
    """At equilibrium, y* = C* + I* to 1e-12."""
    prim, shock, macro = base
    y_star = mv.equilibrium_output(prim, shock, macro)
    C_star = mv.realized_consumption(prim, macro, shock, y_star)
    I_star = mv.realized_investment(prim, shock, macro, y_star)
    assert math.isclose(y_star, C_star + I_star, rel_tol=1e-10, abs_tol=1e-12)


def test_BM_identity_y_equals_W_plus_Pi(base):
    """At equilibrium, y* = W* + Pi* by construction."""
    prim, shock, macro = base
    y_star = mv.equilibrium_output(prim, shock, macro)
    W_star = mv.realized_labor_income(prim, shock, y_star)
    Pi_star = mv.realized_capital_income(prim, shock, y_star)
    assert math.isclose(y_star, W_star + Pi_star, rel_tol=1e-12, abs_tol=1e-14)


@pytest.mark.parametrize("alpha", [0.0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5])
def test_BM_identities_hold_across_alpha_grid(prim, macro, alpha):
    """Simultaneously verify y* = W* + Pi* = C* + I* across α ∈ [0, 0.5]."""
    shock = mv.AIShock(alpha=alpha, beta=0.3, gamma=1.5, p_AI=0.5,
                       omega_L=0.20, omega_K=0.30, m_M=0.35, m_D=0.15)
    y_star = mv.equilibrium_output(prim, shock, macro)
    W_star = mv.realized_labor_income(prim, shock, y_star)
    Pi_star = mv.realized_capital_income(prim, shock, y_star)
    C_star = mv.realized_consumption(prim, macro, shock, y_star)
    I_star = mv.realized_investment(prim, shock, macro, y_star)
    assert math.isclose(y_star, W_star + Pi_star, rel_tol=1e-10, abs_tol=1e-12)
    assert math.isclose(y_star, C_star + I_star, rel_tol=1e-10, abs_tol=1e-12)


# ============================================================================
# 3. Pre-shock equilibrium: y*(0) = Y_0 exactly (fix of v2 Week 1 40% gap)
# ============================================================================


def test_y_star_at_alpha_zero_equals_Y_0(base):
    prim, shock, macro = base
    shock_zero = mv.no_shock(prim, shock)
    y_star_0 = mv.equilibrium_output(prim, shock_zero, macro)
    assert math.isclose(y_star_0, prim.Y_0, rel_tol=1e-12, abs_tol=1e-14), (
        f"y*(0) = {y_star_0}, Y_0 = {prim.Y_0}"
    )


def test_C_to_Y_ratio_at_alpha_zero(base):
    prim, shock, macro = base
    shock_zero = mv.no_shock(prim, shock)
    y_star_0 = mv.equilibrium_output(prim, shock_zero, macro)
    C_at_zero = mv.realized_consumption(prim, macro, shock_zero, y_star_0)
    ratio = C_at_zero / y_star_0
    assert math.isclose(ratio, macro.C_to_Y_target, rel_tol=1e-10, abs_tol=1e-12), (
        f"C/Y at α=0 = {ratio}, target = {macro.C_to_Y_target}"
    )


# ============================================================================
# 4. Keynesian stability
# ============================================================================


def test_denominator_positive_at_baseline(base):
    prim, shock, macro = base
    d = mv._bm_denominator(prim, macro, shock)
    assert d > 0, f"Denominator = {d} ≤ 0"


@pytest.mark.parametrize("alpha", [0.0, 0.1, 0.2, 0.3, 0.4, 0.5])
def test_stability_across_alpha_grid(prim, macro, alpha):
    shock = mv.AIShock(alpha=alpha, beta=0.3, gamma=1.5, p_AI=0.5,
                       omega_L=0.20, omega_K=0.30, m_M=0.35, m_D=0.15)
    d = mv._bm_denominator(prim, macro, shock)
    assert d > 0, f"Stability violated at α={alpha}: D = {d}"


def test_weighted_MPC_collapses_at_alpha_zero(base):
    """At α=0: c_bar(0) = c_ell·(1-h_0) + c_k·h_0 (W_AI vanishes)."""
    prim, shock_full, _ = base
    shock_zero = mv.no_shock(prim, shock_full)
    c_bar = mv.weighted_MPC(prim, shock_zero)
    expected = prim.c_ell * (1 - prim.h_0) + prim.c_k * prim.h_0
    assert math.isclose(c_bar, expected, rel_tol=1e-12)


def test_weighted_MPC_lies_between_c_k_and_c_ell(base):
    prim, shock, _ = base
    c_bar = mv.weighted_MPC(prim, shock)
    assert prim.c_k < c_bar < prim.c_ell


# ============================================================================
# 5. Threshold formulas
# ============================================================================


def test_gamma_Y_net_formula(shock):
    expected = (1 - shock.beta) + shock.m * shock.p_AI
    assert math.isclose(mv.gamma_Y_net(shock), expected, rel_tol=1e-15)


def test_gamma_Y_gross_formula(shock):
    expected = (1 - shock.beta) + shock.m_M * shock.p_AI
    assert math.isclose(mv.gamma_Y_gross(shock), expected, rel_tol=1e-15)


def test_gamma_C_formula(prim, shock):
    ratio_ell = prim.c_ell / prim.c_k
    ratio_AI = prim.c_AI / prim.c_k
    expected = (1 - shock.beta) * ratio_ell + (
        shock.m - shock.omega_L * (ratio_AI - 1)
    ) * shock.p_AI
    assert math.isclose(mv.gamma_C(prim, shock), expected, rel_tol=1e-15)


def test_baseline_gamma_YN_canonical(base):
    """Canonical US baseline per MoE 006: γ_Y_N = (1-β) + m·p_AI = 0.70 + 0.225 = 0.925."""
    prim, shock, _ = base
    assert math.isclose(mv.gamma_Y_net(shock), 0.925, abs_tol=1e-12)


def test_baseline_gamma_C_canonical(base):
    """Canonical US baseline per MoE 006: m=0.45 → γ_C = 0.70·(c_ell/c_k) + [0.45 - 0.20·(c_AI/c_k - 1)]·p_AI."""
    prim, shock, _ = base
    expected = (0.70 * (0.55/0.12)) + (0.45 - 0.20 * (0.30/0.12 - 1)) * 0.50
    assert math.isclose(mv.gamma_C(prim, shock), expected, abs_tol=1e-10)


# ============================================================================
# 6. Threshold sensitivity (signs)
# ============================================================================


def test_dgamma_C_dpAI_signed_at_EU_calibration(prim):
    """EU-like (high m): ∂γ_C/∂p_AI > 0 — higher AI costs hurt demand."""
    shock_eu = mv.AIShock(alpha=0.20, beta=0.30, gamma=1.0, p_AI=0.50,
                          omega_L=0.15, omega_K=0.20, m_M=0.50, m_D=0.15)
    d = mv.dgamma_C_dpAI(prim, shock_eu)
    assert d > 0, f"EU ∂γ_C/∂p_AI should be > 0, got {d}"


def test_gamma_C_decreases_with_beta(prim):
    s1 = mv.AIShock(alpha=0.2, beta=0.30, gamma=1.0, p_AI=0.5,
                    omega_L=0.20, omega_K=0.30, m_M=0.35, m_D=0.15)
    s2 = mv.AIShock(alpha=0.2, beta=0.50, gamma=1.0, p_AI=0.5,
                    omega_L=0.20, omega_K=0.30, m_M=0.35, m_D=0.15)
    assert mv.gamma_C(prim, s2) < mv.gamma_C(prim, s1)


def test_gamma_Y_net_increases_with_m(prim):
    """Higher import/depreciation leakage raises output threshold."""
    s_low = mv.AIShock(alpha=0.2, beta=0.3, gamma=1.0, p_AI=0.5,
                       omega_L=0.3, omega_K=0.5, m_M=0.15, m_D=0.05)
    s_high = mv.AIShock(alpha=0.2, beta=0.3, gamma=1.0, p_AI=0.5,
                        omega_L=0.1, omega_K=0.2, m_M=0.5, m_D=0.2)
    assert mv.gamma_Y_net(s_high) > mv.gamma_Y_net(s_low)


# ============================================================================
# 7. Regime classification
# ============================================================================


def test_baseline_is_paradox(base):
    prim, shock, _ = base
    assert mv.regime(prim, shock) == "paradox"


def test_unprofitable_adoption_detected(prim):
    """γ < p_AI → unprofitable."""
    shock = mv.AIShock(alpha=0.2, beta=0.3, gamma=0.3, p_AI=0.5,
                       omega_L=0.20, omega_K=0.30, m_M=0.35, m_D=0.15)
    assert mv.regime(prim, shock) == "unprofitable_adoption"


def test_high_gamma_is_joint_expansion(prim):
    shock = mv.AIShock(alpha=0.2, beta=0.3, gamma=5.0, p_AI=0.5,
                       omega_L=0.20, omega_K=0.30, m_M=0.35, m_D=0.15)
    assert mv.regime(prim, shock) == "joint_expansion"


# ============================================================================
# 8. w_0 numéraire homogeneity
# ============================================================================


def test_w_0_homogeneity_doubles_nominal_quantities():
    """Scaling w_0 by λ scales all nominal flows by λ; dimensionless γ_C invariant."""
    shock = mv.AIShock(alpha=0.2, beta=0.3, gamma=1.0, p_AI=0.5,
                       omega_L=0.20, omega_K=0.30, m_M=0.35, m_D=0.15)
    p1 = mv.Primitives(L_0=1.0, w_0=1.0, s=0.60, c_ell=0.55, c_AI=0.30, c_k=0.12)
    p2 = mv.Primitives(L_0=1.0, w_0=2.0, s=0.60, c_ell=0.55, c_AI=0.30, c_k=0.12)

    assert math.isclose(mv.output_net(p2, shock), 2.0 * mv.output_net(p1, shock),
                        rel_tol=1e-12)
    assert math.isclose(mv.labor_income(p2, shock), 2.0 * mv.labor_income(p1, shock),
                        rel_tol=1e-12)
    assert math.isclose(mv.consumption_potential(p2, shock),
                        2.0 * mv.consumption_potential(p1, shock), rel_tol=1e-12)
    # Thresholds (dimensionless in wage units) invariant
    assert math.isclose(mv.gamma_Y_net(shock), mv.gamma_Y_net(shock), rel_tol=1e-15)
    assert math.isclose(mv.gamma_C(p1, shock), mv.gamma_C(p2, shock), rel_tol=1e-15)


# ============================================================================
# 9. Policy counterfactuals (corrected)
# ============================================================================


def test_UBI_lowers_threshold(base):
    prim, shock, _ = base
    g_base = mv.gamma_C(prim, shock)
    g_ubi = mv.gamma_C_UBI(prim, shock, tau_k=0.15)
    assert g_ubi < g_base


def test_UBI_at_zero_equals_baseline(base):
    prim, shock, _ = base
    assert math.isclose(mv.gamma_C_UBI(prim, shock, 0.0), mv.gamma_C(prim, shock),
                        rel_tol=1e-12)


def test_auto_tax_no_subsidy_on_losses(prim):
    """If γ < p_AI, auto_tax must return baseline (no tax = no subsidy)."""
    shock = mv.AIShock(alpha=0.2, beta=0.3, gamma=0.3, p_AI=0.5,
                       omega_L=0.20, omega_K=0.30, m_M=0.35, m_D=0.15)
    assert math.isclose(mv.gamma_C_auto_tax(prim, shock, 0.30),
                        mv.gamma_C(prim, shock), rel_tol=1e-12)


def test_reinstatement_lowers_threshold(base):
    prim, shock, _ = base
    assert mv.gamma_C_reinstatement(prim, shock, 0.2) < mv.gamma_C(prim, shock)


def test_chips_act_lowers_threshold(base):
    """CHIPS Act: raise ω_L, lower m. Both effects lower γ_C."""
    prim, shock, _ = base
    g_base = mv.gamma_C(prim, shock)
    g_chips = mv.gamma_C_chips_act(prim, shock, omega_L_new=0.35)
    assert g_chips < g_base


# ============================================================================
# 10. Nesting: v2 Week 1 recovery at (m=0, c_AI=c_ell)
# ============================================================================


def test_nesting_v2_week1_consumption():
    """At m=0 (closed economy) and c_AI=c_ell, formulas match v2 Week 1."""
    prim_v2 = mv.Primitives(c_ell=0.55, c_AI=0.55, c_k=0.12)
    shock_v2 = mv.AIShock(alpha=0.2, beta=0.3, gamma=1.0, p_AI=0.5,
                           omega_L=0.2, omega_K=0.8, m_M=0.0, m_D=0.0)

    C_new = mv.consumption_potential(prim_v2, shock_v2)
    N = mv.N_shock(prim_v2, shock_v2)

    # v2 Week 1 formula
    C_v2 = prim_v2.C_0 + N * (
        prim_v2.c_k * shock_v2.gamma
        - prim_v2.c_ell * (1 - shock_v2.beta)
        + shock_v2.omega_L * shock_v2.p_AI * (prim_v2.c_ell - prim_v2.c_k)
    )
    assert math.isclose(C_new, C_v2, rel_tol=1e-12)


def test_nesting_v2_week1_gamma_Y():
    """γ_{Y,N} at m=0 matches v2 Week 1's γ_Y = 1 - β."""
    shock = mv.AIShock(alpha=0.2, beta=0.3, gamma=1.0, p_AI=0.5,
                       omega_L=0.2, omega_K=0.8, m_M=0.0, m_D=0.0)
    assert math.isclose(mv.gamma_Y_net(shock), 1 - shock.beta, rel_tol=1e-12)


# ============================================================================
# 11. Parameter validation
# ============================================================================


def test_c_ell_must_be_at_least_c_AI():
    with pytest.raises(ValueError):
        mv.Primitives(c_ell=0.3, c_AI=0.4, c_k=0.1)


def test_c_AI_must_be_at_least_c_k():
    with pytest.raises(ValueError):
        mv.Primitives(c_ell=0.55, c_AI=0.10, c_k=0.12)


def test_c_ell_must_strictly_exceed_c_k():
    """For paradox mechanism, c_ell > c_k strictly required."""
    with pytest.raises(ValueError):
        mv.Primitives(c_ell=0.12, c_AI=0.12, c_k=0.12)


def test_cost_shares_must_sum_to_one():
    with pytest.raises(ValueError):
        mv.AIShock(omega_L=0.5, omega_K=0.3, m_M=0.1, m_D=0.2)  # sum = 1.1


def test_i_u_must_be_less_than_one():
    with pytest.raises(ValueError):
        mv.MacroClosure(i_u=1.5)


# ============================================================================
# 12. Monte Carlo smoke tests
# ============================================================================


def test_monte_carlo_probabilities_sum_to_one():
    r = mv.monte_carlo_paradox_probability(
        gamma_fixed=1.0, ranges=mv.ParameterRanges(), n_samples=1000, seed=42
    )
    total = (
        r["p_unprofitable"]
        + r["p_joint_contraction"]
        + r["p_paradox"]
        + r["p_joint_expansion"]
        + r["p_inverted_paradox"]
    )
    assert math.isclose(total, 1.0, abs_tol=1e-9)


def test_monte_carlo_low_gamma_implies_contraction():
    r = mv.monte_carlo_paradox_probability(
        gamma_fixed=0.01, ranges=mv.ParameterRanges(), n_samples=500, seed=42
    )
    # At γ=0.01 < 0.20 (min p_AI), all firms unprofitable
    assert r["p_unprofitable"] > 0.9


def test_monte_carlo_high_gamma_implies_expansion():
    r = mv.monte_carlo_paradox_probability(
        gamma_fixed=50.0, ranges=mv.ParameterRanges(), n_samples=500, seed=42
    )
    assert r["p_joint_expansion"] > 0.95


# ============================================================================
# 13. Autocalibration integrity
# ============================================================================


def test_autocalibration_c_a_ratio_positive(prim):
    raw = mv.MacroClosure(i_u=0.10, i_h=0.15, i_AI=0.08, C_to_Y_target=0.68)
    cal = mv.autocalibrate_macro(prim, raw)
    assert cal.C_a_ratio > 0 and cal.I_a_0_ratio > 0


def test_autocalibration_too_low_C_target_raises(prim):
    """If C_to_Y_target is below the endogenous share, C_a_ratio would be < 0."""
    c_mix = prim.c_ell * (1 - prim.h_0) + prim.c_k * prim.h_0
    raw = mv.MacroClosure(i_u=0.10, i_h=0.15, i_AI=0.08,
                          C_to_Y_target=c_mix - 0.01)
    with pytest.raises(ValueError, match="C_a_ratio"):
        mv.autocalibrate_macro(prim, raw)


def test_autocalibration_fails_without_call(prim, shock):
    """Direct use of raw (non-autocalibrated) MacroClosure must raise."""
    raw = mv.MacroClosure()
    with pytest.raises(ValueError, match="autocalibrated"):
        mv.equilibrium_output(prim, shock, raw)


# ============================================================================
# 14. Capacity bound diagnostics
# ============================================================================


def test_capacity_diagnostics_returns_feasible_at_baseline(base):
    prim, shock, macro = base
    diag = mv.check_capacity_bound(prim, shock, macro)
    assert diag["feasible"]
    assert not diag["capacity_binding"]
    assert 0 < diag["u"] <= 1
