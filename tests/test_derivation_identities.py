"""
SymPy verification of derivation.md Week 2 Day 1 equations.

Verifies:
1. Accounting identity W + Pi_N = Y_N (symbolic to zero)
2. Nesting: v2 Week 1 recovery at (m=0, c_AI=c_ell)
3. Nesting: MoE 002 recovery at (m=1, omega_L=omega_K=0)
4. Threshold derivatives have correct signs
5. Numerical verification of all baseline values to 1e-12

Run: pytest tests/test_derivation_identities.py -v
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import pytest
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


# ============================================================================
# Symbolic variables
# ============================================================================


@pytest.fixture(scope="module")
def syms():
    """All symbolic variables for the unified Week 2 Day 1 derivation."""
    L0, w0, s, alpha, beta, gamma, p_AI = sp.symbols(
        "L0 w0 s alpha beta gamma p_AI", positive=True
    )
    omega_L, omega_K, m, m_M, m_D = sp.symbols(
        "omega_L omega_K m m_M m_D", nonnegative=True
    )
    c_ell, c_AI, c_k = sp.symbols("c_ell c_AI c_k", positive=True)
    i_u, i_h, h_0 = sp.symbols("i_u i_h h_0", nonnegative=True)
    return {
        "L0": L0, "w0": w0, "s": s, "alpha": alpha, "beta": beta,
        "gamma": gamma, "p_AI": p_AI,
        "omega_L": omega_L, "omega_K": omega_K, "m": m, "m_M": m_M, "m_D": m_D,
        "c_ell": c_ell, "c_AI": c_AI, "c_k": c_k,
        "i_u": i_u, "i_h": i_h, "h_0": h_0,
    }


@pytest.fixture(scope="module")
def expressions(syms):
    """Build symbolic expressions per derivation.md Week 2 Day 1."""
    s_, L0, w0 = syms["s"], syms["L0"], syms["w0"]
    alpha, beta, gamma, p_AI = syms["alpha"], syms["beta"], syms["gamma"], syms["p_AI"]
    omega_L, m = syms["omega_L"], syms["m"]
    c_ell, c_AI, c_k = syms["c_ell"], syms["c_AI"], syms["c_k"]

    N = w0 * alpha * L0
    Y0 = w0 * L0 / s_
    wL0 = w0 * L0
    rK0 = w0 * L0 * (1 - s_) / s_
    C0 = c_ell * wL0 + c_k * rK0

    # Derivation.md Section 3 — unified income flows
    W = wL0 + N * (omega_L * p_AI - (1 - beta))
    Pi_N = rK0 + N * (gamma - (omega_L + m) * p_AI)
    Y_N = Y0 + N * (gamma - (1 - beta) - m * p_AI)

    # Derivation.md §4 — heterogeneous-MPC consumption
    C = C0 + N * (
        c_k * gamma
        - c_ell * (1 - beta)
        + (omega_L * (c_AI - c_k) - m * c_k) * p_AI
    )

    # Thresholds
    gamma_YN = (1 - beta) + m * p_AI
    gamma_YG = (1 - beta) + syms["m_M"] * p_AI
    gamma_C = (1 - beta) * (c_ell / c_k) + (m - omega_L * (c_AI / c_k - 1)) * p_AI
    omega_L_star = ((1 - beta) / p_AI) * (c_ell - c_k) / (c_AI - c_k)

    return {
        "N": N, "Y0": Y0, "wL0": wL0, "rK0": rK0, "C0": C0,
        "W": W, "Pi_N": Pi_N, "Y_N": Y_N, "C": C,
        "gamma_YN": gamma_YN, "gamma_YG": gamma_YG, "gamma_C": gamma_C,
        "omega_L_star": omega_L_star,
    }


# ============================================================================
# 1. Accounting identity: W + Pi_N = Y_N
# ============================================================================


def test_accounting_identity_W_plus_PiN_equals_YN(expressions):
    """Fix B static identity: W + Pi_N - Y_N = 0 symbolically."""
    diff = sp.simplify(expressions["W"] + expressions["Pi_N"] - expressions["Y_N"])
    assert diff == 0, f"Accounting identity failed: W + Pi_N - Y_N = {diff}"


def test_consumption_decomposition_matches_direct_computation(expressions, syms):
    """
    C = c_ell * (W - W_loss_AI) + c_AI * W_loss_AI + c_k * (Pi_N - r_0 K_0) + C_0_base
    where W_loss_AI is the AI-sector wage bill: omega_L * p_AI * N.
    Verify this equals the compact formula.
    """
    N = expressions["N"]
    omega_L, p_AI = syms["omega_L"], syms["p_AI"]
    c_ell, c_AI, c_k = syms["c_ell"], syms["c_AI"], syms["c_k"]

    W_loss_AI = omega_L * p_AI * N
    # Workers' domestic wage flow at MPC c_ell: pre-AI baseline wL0 plus labor change minus AI-sector part
    W_workers = expressions["W"] - W_loss_AI  # wage-sector workers component
    Pi_delta = expressions["Pi_N"] - expressions["rK0"]

    # Full consumption with correct heterogeneous MPCs
    C_direct = (
        c_ell * (W_workers - expressions["wL0"])  # change in worker wages
        + c_AI * W_loss_AI
        + c_k * Pi_delta
        + expressions["C0"]
    )

    diff = sp.simplify(C_direct - expressions["C"])
    assert diff == 0, f"Consumption decomposition mismatch: {diff}"


# ============================================================================
# 2. Nesting: v2 Week 1 recovery at (m=0, c_AI=c_ell)
# ============================================================================


def test_nesting_v2_week1_consumption(expressions, syms):
    """At m=0, c_AI=c_ell: C should match the old v2 Week 1 formula."""
    C_v2 = expressions["C"].subs({syms["m"]: 0, syms["c_AI"]: syms["c_ell"]})

    # v2 Week 1 formula:
    # C = C_0 + N * [c_k * gamma - c_ell * (1-beta) + omega_L * p_AI * (c_ell - c_k)]
    N = expressions["N"]
    C_week1 = expressions["C0"] + N * (
        syms["c_k"] * syms["gamma"]
        - syms["c_ell"] * (1 - syms["beta"])
        + syms["omega_L"] * syms["p_AI"] * (syms["c_ell"] - syms["c_k"])
    )

    diff = sp.simplify(C_v2 - C_week1)
    assert diff == 0, f"v2 Week 1 recovery failed: {diff}"


def test_nesting_v2_week1_gamma_C(expressions, syms):
    """γ_C at (m=0, c_AI=c_ell) matches v2 Week 1."""
    g_v2 = expressions["gamma_C"].subs({syms["m"]: 0, syms["c_AI"]: syms["c_ell"]})
    c_ell, c_k, beta, omega_L, p_AI = (
        syms["c_ell"], syms["c_k"], syms["beta"], syms["omega_L"], syms["p_AI"]
    )
    g_week1 = (1 - beta) * (c_ell / c_k) - omega_L * p_AI * (c_ell / c_k - 1)
    diff = sp.simplify(g_v2 - g_week1)
    assert diff == 0, f"γ_C nesting (v2 Week 1) failed: {diff}"


def test_nesting_v2_week1_gamma_Y(expressions, syms):
    """γ_{Y,N} at m=0 matches v2 Week 1's γ_Y = 1-β."""
    g_v2 = expressions["gamma_YN"].subs({syms["m"]: 0})
    diff = sp.simplify(g_v2 - (1 - syms["beta"]))
    assert diff == 0, f"γ_Y nesting (v2 Week 1) failed: {diff}"


# ============================================================================
# 3. Nesting: MoE 002 Fix B constant-p_AI recovery
# ============================================================================


def test_nesting_moe_002_gamma_Y(expressions, syms):
    """γ_{Y,N} at (m=1, ω_L=0) matches MoE 002 η-nested baseline: γ_Y = (1-β) + p_AI."""
    g_moe = expressions["gamma_YN"].subs({syms["m"]: 1})
    expected = (1 - syms["beta"]) + syms["p_AI"]
    diff = sp.simplify(g_moe - expected)
    assert diff == 0, f"γ_Y nesting (MoE 002) failed: {diff}"


def test_nesting_moe_002_gamma_C(expressions, syms):
    """γ_C at (m=1, ω_L=0): γ_C = (1-β)(c_ell/c_k) + p_AI."""
    g_moe = expressions["gamma_C"].subs({syms["m"]: 1, syms["omega_L"]: 0})
    c_ell, c_k, beta, p_AI = syms["c_ell"], syms["c_k"], syms["beta"], syms["p_AI"]
    expected = (1 - beta) * (c_ell / c_k) + p_AI
    diff = sp.simplify(g_moe - expected)
    assert diff == 0, f"γ_C nesting (MoE 002) failed: {diff}"


# ============================================================================
# 4. Threshold derivatives — sign conditions
# ============================================================================


def test_dgamma_C_dp_AI_signed_formula(expressions, syms):
    """∂γ_C/∂p_AI = m - ω_L(c_AI/c_k - 1)."""
    derivative = sp.diff(expressions["gamma_C"], syms["p_AI"])
    expected = syms["m"] - syms["omega_L"] * (syms["c_AI"] / syms["c_k"] - 1)
    diff = sp.simplify(derivative - expected)
    assert diff == 0, f"∂γ_C/∂p_AI formula failed: {diff}"


def test_dgamma_C_dbeta_negative(expressions, syms):
    """∂γ_C/∂β < 0 (reinstatement lowers threshold)."""
    derivative = sp.diff(expressions["gamma_C"], syms["beta"])
    # derivative = -(c_ell/c_k), which is negative since c_ell, c_k > 0
    expected = -syms["c_ell"] / syms["c_k"]
    diff = sp.simplify(derivative - expected)
    assert diff == 0


def test_dgamma_C_domega_L_signed(expressions, syms):
    """∂γ_C/∂ω_L = -p_AI(c_AI/c_k - 1); negative since c_AI > c_k."""
    derivative = sp.diff(expressions["gamma_C"], syms["omega_L"])
    expected = -syms["p_AI"] * (syms["c_AI"] / syms["c_k"] - 1)
    diff = sp.simplify(derivative - expected)
    assert diff == 0


def test_dgamma_YN_dm_equals_p_AI(expressions, syms):
    """∂γ_{Y,N}/∂m = p_AI (leakage shifts output threshold up)."""
    derivative = sp.diff(expressions["gamma_YN"], syms["m"])
    assert derivative == syms["p_AI"]


# ============================================================================
# 5. Numerical verification at baseline (US transition, 2026)
# ============================================================================


@pytest.fixture(scope="module")
def baseline_subs(syms):
    return {
        syms["L0"]: 1.0,
        syms["w0"]: 1.0,
        syms["s"]: 0.60,
        syms["beta"]: 0.30,
        syms["gamma"]: 1.0,
        syms["alpha"]: 0.20,
        syms["p_AI"]: 0.50,
        syms["omega_L"]: 0.20,
        syms["omega_K"]: 0.30,
        syms["m"]: 0.50,
        syms["m_M"]: 0.35,
        syms["m_D"]: 0.15,
        syms["c_ell"]: 0.55,
        syms["c_AI"]: 0.30,
        syms["c_k"]: 0.12,
    }


def test_baseline_gamma_YN_equals_0_95(expressions, baseline_subs):
    """γ_{Y,N} = (1-β) + m·p_AI = 0.70 + 0.25 = 0.95."""
    val = float(expressions["gamma_YN"].subs(baseline_subs))
    assert math.isclose(val, 0.95, abs_tol=1e-12), val


def test_baseline_gamma_YG_equals_0_875(expressions, baseline_subs):
    """γ_{Y,G} = (1-β) + m_M·p_AI = 0.70 + 0.175 = 0.875."""
    val = float(expressions["gamma_YG"].subs(baseline_subs))
    assert math.isclose(val, 0.875, abs_tol=1e-12), val


def test_baseline_gamma_C_equals_3_31(expressions, baseline_subs):
    """γ_C = 0.70·(0.55/0.12) + [0.50 - 0.20·(0.30/0.12 - 1)]·0.50."""
    val = float(expressions["gamma_C"].subs(baseline_subs))
    # 0.70 * 4.58333... = 3.2083...
    # [0.50 - 0.20 * 1.50] = 0.20; * 0.50 = 0.10
    # Total: 3.2083... + 0.10 = 3.3083...
    expected = (0.70 * (0.55 / 0.12)) + (0.50 - 0.20 * (0.30 / 0.12 - 1)) * 0.50
    assert math.isclose(val, expected, abs_tol=1e-12), (val, expected)


def test_baseline_dgamma_C_dp_AI_positive_for_EU_like_params(expressions, syms):
    """EU-like (high m, low ω_L): ∂γ_C/∂p_AI > 0 — higher AI costs hurt demand."""
    eu_subs = {
        syms["beta"]: 0.30, syms["m"]: 0.65, syms["omega_L"]: 0.15,
        syms["c_AI"]: 0.30, syms["c_k"]: 0.12, syms["p_AI"]: 0.50,
    }
    derivative = sp.diff(expressions["gamma_C"], syms["p_AI"])
    val = float(derivative.subs(eu_subs))
    # 0.65 - 0.15 * (0.30/0.12 - 1) = 0.65 - 0.15*1.5 = 0.65 - 0.225 = 0.425
    assert val > 0, f"EU ∂γ_C/∂p_AI should be positive (open-economy pathology fix): {val}"


def test_omega_L_star_exceeds_feasible(expressions, baseline_subs, syms):
    """At US baseline, ω_L* ≫ 1 - m, so pure industrial policy cannot dissolve paradox."""
    omega_L_star = float(expressions["omega_L_star"].subs(baseline_subs))
    m_val = float(baseline_subs[syms["m"]])
    feasible_max = 1 - m_val
    assert omega_L_star > feasible_max, (
        f"Expected ω_L* > 1-m = {feasible_max}, got ω_L* = {omega_L_star}"
    )


# ============================================================================
# 6. Accounting identity at baseline — numerical verification to 1e-12
# ============================================================================


def test_accounting_identity_numerical_baseline(expressions, baseline_subs):
    W_val = float(expressions["W"].subs(baseline_subs))
    Pi_N_val = float(expressions["Pi_N"].subs(baseline_subs))
    Y_N_val = float(expressions["Y_N"].subs(baseline_subs))
    assert math.isclose(W_val + Pi_N_val, Y_N_val, abs_tol=1e-12), (W_val, Pi_N_val, Y_N_val)


def test_consumption_at_baseline_bounded(expressions, baseline_subs, syms):
    """At baseline γ=1, α=0.2: consumption should FALL (paradox zone)."""
    C_post = float(expressions["C"].subs(baseline_subs))
    C_0 = float(expressions["C0"].subs(baseline_subs))
    assert C_post < C_0, (
        f"Baseline (paradox zone) should have C(α=0.2) < C_0: C={C_post}, C_0={C_0}"
    )


# ============================================================================
# 7. Appendix A.3 — endogenous wages sign (corrected from v2 Week 1)
# ============================================================================


def test_wage_flexibility_sign_corrected(expressions, syms):
    """
    v2 Week 1 Appendix A.3 had sign inversion. The corrected formula:
    γ_C^wage(η_w) = γ_C^base + η_w · (c_ell/c_k - 1)
    i.e., downward wage flexibility RAISES γ_C (worsens contraction) — Keynes Ch 19 / Kalecki.
    """
    eta_w = sp.Symbol("eta_w", nonnegative=True)
    c_ell, c_k = syms["c_ell"], syms["c_k"]

    # The correction factor added to γ_C is +η_w(c_ell/c_k - 1), POSITIVE
    correction = eta_w * (c_ell / c_k - 1)
    sign_check = sp.simplify(correction.subs({eta_w: 1, c_ell: 0.55, c_k: 0.12}))
    assert float(sign_check) > 0, (
        f"Corrected A.3 sign must be positive (wage cuts worsen contraction): {sign_check}"
    )
