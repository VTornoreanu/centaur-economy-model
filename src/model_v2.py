"""
AI-Consumption Threshold Model — v2 Week 2 Day 2
==================================================

Unified open-economy specification per MoE 003 final verdict:
- Three-channel AI cost decomposition: omega_L + omega_K + m = 1, m = m_M + m_D
- Heterogeneous MPC: c_AI distinct from c_ell
- Firm adoption constraint: gamma >= p_AI
- Dual output thresholds: gamma_Y_net (with m) vs gamma_Y_gross (with m_M)
- Canonical Bhaduri-Marglin (1990) additive (u, h) macro closure
- Autocalibrated so y*(0) = Y_0 and C_0/Y_0 ≈ 0.68 (US PCE/GDP)

Nests v2 Week 1 (m=0, c_AI=c_ell) and MoE 002 Fix B (m=1, omega_L=omega_K=0).

Author: Virgil Tornoreanu
License: MIT
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional
import math

import numpy as np


# ============================================================================
# Core parameters
# ============================================================================


@dataclass(frozen=True)
class Primitives:
    """Pre-AI economy primitives (invariant to AI shock)."""

    L_0: float = 1.0
    w_0: float = 1.0
    s: float = 0.60
    c_ell: float = 0.55       # MPC of displaced/retained workers
    c_AI: float = 0.30        # MPC of domestic AI-sector labor (top-decile)
    c_k: float = 0.12         # MPC of capital income

    def __post_init__(self):
        for name, v in [("s", self.s), ("c_ell", self.c_ell),
                        ("c_AI", self.c_AI), ("c_k", self.c_k)]:
            if not 0.0 < v < 1.0:
                raise ValueError(f"{name} must be in (0,1), got {v}")
        # Paradox-generating MPC order: c_ell > c_k (strict);
        # c_AI in [c_k, c_ell] (allowing equality for v2 Week 1 nesting).
        if not (self.c_ell >= self.c_AI >= self.c_k):
            raise ValueError(
                f"Require c_ell >= c_AI >= c_k (MPC ordering): "
                f"c_ell={self.c_ell}, c_AI={self.c_AI}, c_k={self.c_k}"
            )
        if self.c_ell <= self.c_k:
            raise ValueError(
                f"Require c_ell > c_k (paradox-generating MPC asymmetry): "
                f"c_ell={self.c_ell}, c_k={self.c_k}"
            )

    @property
    def Y_0(self) -> float:
        return self.w_0 * self.L_0 / self.s

    @property
    def wL_0(self) -> float:
        return self.w_0 * self.L_0

    @property
    def rK_0(self) -> float:
        return self.w_0 * self.L_0 * (1 - self.s) / self.s

    @property
    def C_0(self) -> float:
        return self.c_ell * self.wL_0 + self.c_k * self.rK_0

    @property
    def h_0(self) -> float:
        """Pre-shock profit share = 1 - s."""
        return 1.0 - self.s


@dataclass(frozen=True)
class AIShock:
    """AI shock parameters with three-channel cost decomposition."""

    alpha: float = 0.20
    beta: float = 0.30
    gamma: float = 1.00
    p_AI: float = 0.50
    omega_L: float = 0.20      # Domestic AI-sector labor share of p_AI
    omega_K: float = 0.30      # Domestic AI-vendor capital share of p_AI
    m_M: float = 0.35          # Import leakage share of p_AI
    m_D: float = 0.15          # Depreciation (non-income) share of p_AI

    def __post_init__(self):
        for name, v in [("alpha", self.alpha), ("beta", self.beta),
                        ("omega_L", self.omega_L), ("omega_K", self.omega_K),
                        ("m_M", self.m_M), ("m_D", self.m_D)]:
            if not 0.0 <= v <= 1.0:
                raise ValueError(f"{name} must be in [0,1], got {v}")
        if self.gamma < 0.0 or self.p_AI < 0.0:
            raise ValueError("gamma, p_AI must be >=0")
        total = self.omega_L + self.omega_K + self.m_M + self.m_D
        if not math.isclose(total, 1.0, abs_tol=1e-9):
            raise ValueError(
                f"Accounting identity failed: omega_L + omega_K + m_M + m_D = {total} ≠ 1"
            )

    @property
    def m(self) -> float:
        """Total non-domestic leakage: m = m_M + m_D."""
        return self.m_M + self.m_D

    @property
    def is_profitable(self) -> bool:
        """Firm adoption constraint: gamma >= p_AI."""
        return self.gamma >= self.p_AI


@dataclass(frozen=True)
class MacroClosure:
    """
    Canonical Bhaduri-Marglin (1990) additive (u, h) investment specification.

    I(α) = I_a(α) + i_u·y* + i_h·Y_N(α)·[h(α) - h_0]
    I_a(α) = I_a_0 + i_AI·α·Y_0

    autocalibrate=True: C_a_ratio and I_a_0_ratio are computed from Primitives so
    that C_0/Y_0 ≈ C_to_Y_target and y*(0) = Y_0 exactly.
    """

    i_u: float = 0.10
    i_h: float = 0.15
    i_AI: float = 0.08
    C_to_Y_target: float = 0.68
    # Autocalibrated fields (filled in by autocalibrate_macro)
    C_a_ratio: Optional[float] = None       # C_a = C_a_ratio * Y_0
    I_a_0_ratio: Optional[float] = None     # I_a_0 = I_a_0_ratio * Y_0

    def __post_init__(self):
        if self.i_u >= 1.0 or self.i_u < 0.0:
            raise ValueError(f"i_u must be in [0,1), got {self.i_u}")
        if self.i_h < 0.0 or self.i_AI < 0.0:
            raise ValueError("i_h, i_AI must be >=0")


def autocalibrate_macro(prim: Primitives, macro_raw: MacroClosure) -> MacroClosure:
    """
    Compute C_a_ratio and I_a_0_ratio so that:
        (1) C(α=0) / Y_0 = C_to_Y_target
        (2) y*(α=0) = Y_0  (unity pre-shock utilization)

    At α=0: h = h_0, so investment correction term vanishes:
        y*(0) = (C_a + I_a_0) / (1 - i_u - c_ell·(1-h_0) - c_k·h_0)

    Condition (2) ⟹ C_a + I_a_0 = Y_0 · [1 - i_u - c_ell·(1-h_0) - c_k·h_0]
    Condition (1) ⟹ C_a = (C_to_Y_target - c_ell·(1-h_0) - c_k·h_0) · Y_0
    Hence I_a_0 = Y_0·(1 - i_u) - C_to_Y_target·Y_0
                = Y_0 · (1 - i_u - C_to_Y_target).
    """
    c_mix = prim.c_ell * (1 - prim.h_0) + prim.c_k * prim.h_0
    C_a_ratio = macro_raw.C_to_Y_target - c_mix
    I_a_0_ratio = 1.0 - macro_raw.i_u - macro_raw.C_to_Y_target

    if C_a_ratio < 0:
        raise ValueError(
            f"C_a_ratio={C_a_ratio} < 0: C_to_Y_target={macro_raw.C_to_Y_target} "
            f"is below endogenous share {c_mix}"
        )
    if I_a_0_ratio < 0:
        raise ValueError(
            f"I_a_0_ratio={I_a_0_ratio} < 0: investment autocalibration infeasible"
        )

    return MacroClosure(
        i_u=macro_raw.i_u,
        i_h=macro_raw.i_h,
        i_AI=macro_raw.i_AI,
        C_to_Y_target=macro_raw.C_to_Y_target,
        C_a_ratio=C_a_ratio,
        I_a_0_ratio=I_a_0_ratio,
    )


# ============================================================================
# Static potential income flows (Fix B, unified open-economy)
# ============================================================================


def N_shock(prim: Primitives, shock: AIShock) -> float:
    """Shock scale N = w_0 · α · L_0."""
    return prim.w_0 * shock.alpha * prim.L_0


def labor_income(prim: Primitives, shock: AIShock) -> float:
    """
    Potential labor income (static, pre-endogenous-output):
    W(α) = w_0·L_0 + N·[omega_L·p_AI - (1-β)]
    """
    N = N_shock(prim, shock)
    return prim.wL_0 + N * (shock.omega_L * shock.p_AI - (1 - shock.beta))


def capital_income_net(prim: Primitives, shock: AIShock) -> float:
    """
    Potential net domestic capital income (static):
    Pi_N(α) = r_0 K_0 + N·[γ - (omega_L + m)·p_AI]
    """
    N = N_shock(prim, shock)
    return prim.rK_0 + N * (shock.gamma - (shock.omega_L + shock.m) * shock.p_AI)


def output_net(prim: Primitives, shock: AIShock) -> float:
    """
    Potential net domestic product:
    Y_N(α) = Y_0 + N·[γ - (1-β) - m·p_AI]
    Identity: Y_N = W + Pi_N (verified in tests).
    """
    N = N_shock(prim, shock)
    return prim.Y_0 + N * (shock.gamma - (1 - shock.beta) - shock.m * shock.p_AI)


def output_gross(prim: Primitives, shock: AIShock) -> float:
    """
    Potential gross domestic product (adds back depreciation m_D·p_AI·N):
    Y_G(α) = Y_0 + N·[γ - (1-β) - m_M·p_AI]
    """
    N = N_shock(prim, shock)
    return prim.Y_0 + N * (shock.gamma - (1 - shock.beta) - shock.m_M * shock.p_AI)


def profit_share(prim: Primitives, shock: AIShock) -> float:
    """
    Potential profit share h(α) = Pi_N(α) / Y_N(α).
    """
    Y_N = output_net(prim, shock)
    if Y_N <= 0:
        raise ValueError(f"Y_N={Y_N} ≤ 0 — model out of feasible domain")
    return capital_income_net(prim, shock) / Y_N


def consumption_potential(prim: Primitives, shock: AIShock) -> float:
    """
    Potential consumption (static, with heterogeneous MPC):
    C(α) = C_0 + N·[c_k·γ - c_ell·(1-β) + (omega_L·(c_AI-c_k) - m·c_k)·p_AI]
    """
    N = N_shock(prim, shock)
    bracket = (
        prim.c_k * shock.gamma
        - prim.c_ell * (1 - shock.beta)
        + (shock.omega_L * (prim.c_AI - prim.c_k) - shock.m * prim.c_k) * shock.p_AI
    )
    return prim.C_0 + N * bracket


# ============================================================================
# Thresholds — unified open-economy form
# ============================================================================


def gamma_Y_net(shock: AIShock) -> float:
    """Net output threshold: γ_{Y,N} = (1-β) + m·p_AI."""
    return (1 - shock.beta) + shock.m * shock.p_AI


def gamma_Y_gross(shock: AIShock) -> float:
    """Gross output threshold: γ_{Y,G} = (1-β) + m_M·p_AI."""
    return (1 - shock.beta) + shock.m_M * shock.p_AI


def gamma_C(prim: Primitives, shock: AIShock) -> float:
    """
    Consumption threshold: γ_C = (1-β)(c_ell/c_k) + [m - omega_L(c_AI/c_k - 1)]·p_AI.
    """
    ratio_ell = prim.c_ell / prim.c_k
    ratio_AI = prim.c_AI / prim.c_k
    return (1 - shock.beta) * ratio_ell + (shock.m - shock.omega_L * (ratio_AI - 1)) * shock.p_AI


def dgamma_C_dpAI(prim: Primitives, shock: AIShock) -> float:
    """Signed sensitivity: ∂γ_C/∂p_AI = m - omega_L(c_AI/c_k - 1)."""
    return shock.m - shock.omega_L * (prim.c_AI / prim.c_k - 1)


def omega_L_critical(prim: Primitives, shock: AIShock) -> float:
    """
    Critical ω_L*: γ_C > γ_{Y,N} iff ω_L < ω_L*.
    ω_L* = ((1-β)/p_AI) · (c_ell - c_k)/(c_AI - c_k)
    """
    if shock.p_AI <= 0 or prim.c_AI <= prim.c_k:
        return float("inf")
    return ((1 - shock.beta) / shock.p_AI) * (prim.c_ell - prim.c_k) / (prim.c_AI - prim.c_k)


def paradox_window_width(prim: Primitives, shock: AIShock) -> float:
    """γ_C - γ_{Y,N} = (1-β)(c_ell/c_k - 1) - omega_L·p_AI·(c_AI/c_k - 1)."""
    return gamma_C(prim, shock) - gamma_Y_net(shock)


def viable_paradox_exists(prim: Primitives, shock: AIShock) -> bool:
    """
    Proposition 1: viable paradox zone non-empty iff BOTH:
    (i)  γ_C > γ_{Y,N}  (threshold ordering)
    (ii) γ_C > p_AI     (profitable adoption + consumption fall)
    """
    return gamma_C(prim, shock) > max(gamma_Y_net(shock), shock.p_AI)


def regime(prim: Primitives, shock: AIShock) -> str:
    """
    Classify (β, γ, m, ...) into one of four regimes.
    Robust classification via SIGNS of (∂Y_N/∂α, ∂C/∂α), not threshold inequalities
    (handles γ_C < γ_Y case).
    """
    # Firm participation
    if not shock.is_profitable:
        return "unprofitable_adoption"

    dY_dalpha = prim.w_0 * prim.L_0 * (shock.gamma - (1 - shock.beta) - shock.m * shock.p_AI)
    bracket = (
        prim.c_k * shock.gamma
        - prim.c_ell * (1 - shock.beta)
        + (shock.omega_L * (prim.c_AI - prim.c_k) - shock.m * prim.c_k) * shock.p_AI
    )
    dC_dalpha = prim.w_0 * prim.L_0 * bracket

    if dY_dalpha <= 0 and dC_dalpha <= 0:
        return "joint_contraction"
    if dY_dalpha > 0 and dC_dalpha < 0:
        return "paradox"
    if dY_dalpha > 0 and dC_dalpha > 0:
        return "joint_expansion"
    # dY <= 0 and dC > 0 — inverted paradox (rare, large m case)
    return "inverted_paradox"


# ============================================================================
# Canonical Bhaduri-Marglin (1990) macro closure — additive (u, h)
# ============================================================================


def autonomous_investment(prim: Primitives, shock: AIShock, macro: MacroClosure) -> float:
    """
    I_a(α) = I_a_0 + i_AI · α · Y_0
    Requires autocalibrated macro (C_a_ratio, I_a_0_ratio).
    """
    if macro.I_a_0_ratio is None:
        raise ValueError("MacroClosure not autocalibrated; call autocalibrate_macro() first.")
    return macro.I_a_0_ratio * prim.Y_0 + macro.i_AI * shock.alpha * prim.Y_0


def C_a(prim: Primitives, macro: MacroClosure) -> float:
    """Autonomous consumption C_a = C_a_ratio · Y_0."""
    if macro.C_a_ratio is None:
        raise ValueError("MacroClosure not autocalibrated; call autocalibrate_macro() first.")
    return macro.C_a_ratio * prim.Y_0


def weighted_MPC(prim: Primitives, shock: AIShock) -> float:
    """
    Three-income weighted MPC c_bar(α) = (c_ell·W_use + c_AI·W_AI + c_k·Pi_N) / Y_N.

    Fixes MoE 004 bug: macro closure must weight AI-sector wages at c_AI, not c_ell.
    Collapses to c_ell(1-h_0) + c_k·h_0 at α=0 (preserving pre-shock calibration).
    """
    N = N_shock(prim, shock)
    # W_use = w_0·L_use = w_0·L_0·(1 - α(1-β))
    W_use = prim.w_0 * prim.L_0 * (1 - shock.alpha * (1 - shock.beta))
    # W_AI = ω_L · p_AI · N
    W_AI = shock.omega_L * shock.p_AI * N
    # Pi_N already computed
    Pi_N = capital_income_net(prim, shock)
    Y_N = output_net(prim, shock)
    if Y_N <= 0:
        raise ValueError(f"Y_N={Y_N} ≤ 0 — model out of feasible domain")
    return (prim.c_ell * W_use + prim.c_AI * W_AI + prim.c_k * Pi_N) / Y_N


def _bm_denominator(prim: Primitives, macro: MacroClosure, shock: AIShock) -> float:
    """
    Keynesian stability denominator D(α) = 1 - i_u - c_bar(α).
    Uses three-income weighted MPC (Fix per MoE 004 Bug #4).
    """
    c_bar = weighted_MPC(prim, shock)
    return 1 - macro.i_u - c_bar


def equilibrium_output(prim: Primitives, shock: AIShock, macro: MacroClosure) -> float:
    """
    Canonical Bhaduri-Marglin (1990) additive (u, h) equilibrium with
    three-income weighted MPC:
      y*(α) = [C_a + I_a(α) + i_h · Y_N(α) · (h(α) - h_0)] / D(α)
    where D(α) = 1 - i_u - c_bar(α) and c_bar(α) weights W_use at c_ell,
    W_AI at c_AI, and Pi_N at c_k.
    """
    Y_N = output_net(prim, shock)
    h_alpha = profit_share(prim, shock)
    denom = _bm_denominator(prim, macro, shock)
    if denom <= 0:
        raise ValueError(
            f"Keynesian stability violated: D(α={shock.alpha:.4f}) = {denom:.4f} ≤ 0"
        )
    numerator = (
        C_a(prim, macro)
        + autonomous_investment(prim, shock, macro)
        + macro.i_h * Y_N * (h_alpha - prim.h_0)
    )
    return numerator / denom


def realized_investment(prim: Primitives, shock: AIShock, macro: MacroClosure,
                        y_star: float) -> float:
    """I(α)* = I_a(α) + i_u · y* + i_h · Y_N(α) · (h(α) - h_0)."""
    Y_N = output_net(prim, shock)
    h_alpha = profit_share(prim, shock)
    return (
        autonomous_investment(prim, shock, macro)
        + macro.i_u * y_star
        + macro.i_h * Y_N * (h_alpha - prim.h_0)
    )


def realized_consumption(prim: Primitives, macro: MacroClosure, shock: AIShock,
                         y_star: float) -> float:
    """C(α)* = C_a + c_bar(α) · y* (three-income weighted MPC)."""
    c_bar = weighted_MPC(prim, shock)
    return C_a(prim, macro) + c_bar * y_star


def realized_labor_income(prim: Primitives, shock: AIShock, y_star: float) -> float:
    """W*(α) = (1 - h(α)) · y*(α)."""
    h_alpha = profit_share(prim, shock)
    return (1 - h_alpha) * y_star


def realized_capital_income(prim: Primitives, shock: AIShock, y_star: float) -> float:
    """Pi*(α) = h(α) · y*(α)."""
    return profit_share(prim, shock) * y_star


def is_wage_led(prim: Primitives, macro: MacroClosure) -> bool:
    """Economy is wage-led iff c_ell - c_k > i_h (local sensitivity at u*=1)."""
    return (prim.c_ell - prim.c_k) > macro.i_h


def net_exports_AI(prim: Primitives, shock: AIShock) -> float:
    """
    Open-economy AI import drag: NX_AI = -m_M · p_AI · N.

    This is the net-export component attributable to the AI operating-cost
    import leakage. Negative (net import). Per MoE 004 Bug #5 and Week 3 Day 3
    deliverable.

    Omitted from the closed-economy benchmark (y* = C + I); included in
    open-economy equilibrium (y* = C + I + NX).
    """
    N = N_shock(prim, shock)
    return -shock.m_M * shock.p_AI * N


def equilibrium_output_open(prim: Primitives, shock: AIShock,
                            macro: MacroClosure) -> float:
    """
    Open-economy Bhaduri-Marglin equilibrium with explicit AI import NX:
        y*_open(α) = [C_a + I_a(α) + i_h·Y_N·(h-h_0) + NX_AI(α)] / D(α)

    Reduces to the closed-economy benchmark when m_M = 0.
    """
    Y_N = output_net(prim, shock)
    h_alpha = profit_share(prim, shock)
    denom = _bm_denominator(prim, macro, shock)
    if denom <= 0:
        raise ValueError(
            f"Keynesian stability violated: D(α={shock.alpha:.4f}) = {denom:.4f} ≤ 0"
        )
    numerator = (
        C_a(prim, macro)
        + autonomous_investment(prim, shock, macro)
        + macro.i_h * Y_N * (h_alpha - prim.h_0)
        + net_exports_AI(prim, shock)
    )
    return numerator / denom


def check_capacity_bound(prim: Primitives, shock: AIShock,
                        macro: MacroClosure) -> dict:
    """
    Return diagnostics: y*(α), Y_N(α), ratio u = y*/Y_N, capacity-binding flag.
    """
    y_star = equilibrium_output(prim, shock, macro)
    Y_N = output_net(prim, shock)
    u = y_star / Y_N if Y_N > 0 else float("nan")
    return {
        "y_star": y_star,
        "Y_N": Y_N,
        "u": u,
        "capacity_binding": y_star > Y_N,
        "feasible": 0 < y_star <= Y_N,
    }


# ============================================================================
# Policy counterfactuals (corrected)
# ============================================================================


def gamma_C_UBI(prim: Primitives, shock: AIShock, tau_k: float) -> float:
    """UBI: capital tax rate tau_k redistributed to workers at MPC c_ell."""
    if not 0.0 <= tau_k <= 1.0:
        raise ValueError(f"tau_k must be in [0,1], got {tau_k}")
    c_k_tilde = prim.c_k + tau_k * (prim.c_ell - prim.c_k)
    ratio_ell = prim.c_ell / c_k_tilde
    ratio_AI = prim.c_AI / c_k_tilde
    return (1 - shock.beta) * ratio_ell + (shock.m - shock.omega_L * (ratio_AI - 1)) * shock.p_AI


def gamma_C_auto_tax(prim: Primitives, shock: AIShock, tau_AI: float) -> float:
    """
    Automation tax on max(0, γ - p_AI) AI net margin, redistributed to workers.
    Returns baseline if gamma < p_AI (no margin to tax).
    """
    if not 0.0 <= tau_AI <= 1.0:
        raise ValueError(f"tau_AI must be in [0,1], got {tau_AI}")
    if shock.gamma < shock.p_AI:
        return gamma_C(prim, shock)
    # The AI margin component is c_k; after tax redistribution it becomes
    # c_AI_tilde = c_k + tau_AI(c_ell - c_k).
    c_AI_margin_tilde = prim.c_k + tau_AI * (prim.c_ell - prim.c_k)
    # Solve for γ where ∂C/∂α = 0 with the AI margin's MPC lifted.
    # Setting the derivative to zero gives the margin-tax-adjusted threshold.
    bracket_nonmargin = (
        -prim.c_ell * (1 - shock.beta)
        + (shock.omega_L * (prim.c_AI - prim.c_k) - shock.m * prim.c_k) * shock.p_AI
    )
    # New threshold: γ s.t. c_AI_margin_tilde · (γ - p_AI) + c_k · p_AI + bracket_nonmargin = 0
    # (the term c_k · p_AI accounts for the fact that without AI margin, pure p_AI cost
    # is still booked at c_k)
    return shock.p_AI - (prim.c_k * shock.p_AI + bracket_nonmargin) / c_AI_margin_tilde


def gamma_C_reinstatement(prim: Primitives, shock: AIShock, delta_beta: float) -> float:
    """Reinstatement subsidy raising β by Δβ."""
    if not 0.0 <= delta_beta <= 1.0 - shock.beta:
        raise ValueError(f"delta_beta must be in [0, 1-β]={1-shock.beta}, got {delta_beta}")
    ratio_ell = prim.c_ell / prim.c_k
    ratio_AI = prim.c_AI / prim.c_k
    return (1 - shock.beta - delta_beta) * ratio_ell + (
        shock.m - shock.omega_L * (ratio_AI - 1)
    ) * shock.p_AI


def fiscal_cost_UBI(prim: Primitives, shock: AIShock, tau_k: float) -> float:
    """Fiscal cost of UBI: τ_k · Pi_N(α)."""
    return tau_k * capital_income_net(prim, shock)


def fiscal_cost_auto_tax(prim: Primitives, shock: AIShock, tau_AI: float) -> float:
    """Fiscal cost of automation tax: τ_AI · max(0, γ-p_AI) · α · L_0 · w_0."""
    margin = max(0.0, shock.gamma - shock.p_AI)
    return tau_AI * margin * shock.alpha * prim.L_0 * prim.w_0


def fiscal_cost_reinstatement(prim: Primitives, shock: AIShock, delta_beta: float) -> float:
    """
    Fiscal cost of reinstatement subsidy: subsidizes additional Δβ·α·L_0 workers' wages.
    Cost ≈ Δβ · α · L_0 · w_0 (full wage replacement).
    """
    return delta_beta * shock.alpha * prim.L_0 * prim.w_0


def fiscal_cost_chips_act(prim: Primitives, shock: AIShock, omega_L_new: float) -> float:
    """
    Fiscal cost of CHIPS Act / onshoring: subsidize the shift of m_M → ω_L.
    Cost ≈ (Δω_L) · p_AI · α · L_0 · w_0 (subsidize the domestic production markup).
    """
    delta_omega_L = max(0.0, omega_L_new - shock.omega_L)
    return delta_omega_L * shock.p_AI * shock.alpha * prim.L_0 * prim.w_0


def budget_normalized_ranking(prim: Primitives, shock: AIShock,
                              fiscal_budget_pct_Y0: float = 0.05,
                              financing: str = "capital_tax") -> dict:
    """
    Rank policies by Δγ_C achievable at a fixed fiscal budget.

    Each policy's lever is scaled so its fiscal cost = fiscal_budget_pct_Y0 · Y_0.

    financing: "capital_tax" (balanced-budget — all policies capital-tax-financed)
               or "unfunded" (subsidies assumed debt-financed, no tax drag)

    Returns dict mapping policy name → (lever_value, Δγ_C, feasible_flag).

    Note (per MoE 004): balanced-budget mode puts all four policies on an exact
    apples-to-apples footing by financing Reinstatement and CHIPS also via a
    capital tax of the same fiscal cost as UBI/AutoTax, lifting the capital MPC
    uniformly via c_k_tilde = c_k + tau_k*(c_ell - c_k).
    """
    if financing not in ("capital_tax", "unfunded"):
        raise ValueError(f"financing must be 'capital_tax' or 'unfunded', got {financing}")

    budget = fiscal_budget_pct_Y0 * prim.Y_0
    g_base = gamma_C(prim, shock)
    Pi_N = capital_income_net(prim, shock)
    margin = max(0.0, shock.gamma - shock.p_AI)
    labor_cost_unit = shock.alpha * prim.L_0 * prim.w_0
    chips_cost_unit = shock.p_AI * shock.alpha * prim.L_0 * prim.w_0

    results = {}

    # UBI: solve τ_k · Pi_N = budget ⟹ τ_k = budget / Pi_N
    tau_k_ubi = budget / Pi_N if Pi_N > 0 else float("inf")
    if 0.0 <= tau_k_ubi <= 1.0:
        g_ubi = gamma_C_UBI(prim, shock, tau_k_ubi)
        results["UBI"] = (tau_k_ubi, g_ubi - g_base, True)
    else:
        results["UBI"] = (tau_k_ubi, None, False)

    # Automation tax on net AI margin
    if margin > 0:
        tau_AI = budget / (margin * labor_cost_unit) if labor_cost_unit > 0 else float("inf")
        if 0.0 <= tau_AI <= 1.0:
            g_auto = gamma_C_auto_tax(prim, shock, tau_AI)
            results["AutoTax"] = (tau_AI, g_auto - g_base, True)
        else:
            results["AutoTax"] = (tau_AI, None, False)
    else:
        results["AutoTax"] = (0.0, 0.0, False)

    # Reinstatement subsidy. In balanced-budget mode, the subsidy is funded by
    # an auxiliary capital tax of the SAME fiscal cost that also modifies c_k_tilde.
    delta_beta = budget / labor_cost_unit if labor_cost_unit > 0 else float("inf")
    if 0.0 <= delta_beta <= 1.0 - shock.beta:
        if financing == "capital_tax":
            # Combined effect: higher β AND lifted c_k_tilde via the same tax
            # tau_k_reinst = budget / Pi_N (same as UBI)
            tau_k_reinst = budget / Pi_N if Pi_N > 0 else 0.0
            c_k_tilde = prim.c_k + tau_k_reinst * (prim.c_ell - prim.c_k)
            ratio_ell = prim.c_ell / c_k_tilde
            ratio_AI = prim.c_AI / c_k_tilde
            g_reinst = (1 - shock.beta - delta_beta) * ratio_ell + (
                shock.m - shock.omega_L * (ratio_AI - 1)
            ) * shock.p_AI
        else:
            g_reinst = gamma_C_reinstatement(prim, shock, delta_beta)
        results["Reinstatement"] = (delta_beta, g_reinst - g_base, True)
    else:
        results["Reinstatement"] = (delta_beta, None, False)

    # CHIPS Act: onshoring substitutes m_M → ω_L. Feasibility bound is m_M, not 1-m.
    # (Can't substitute more imports than currently exist.)
    if chips_cost_unit > 0:
        delta_omega_L = budget / chips_cost_unit
        max_feasible_delta = shock.m_M  # can only onshore up to current import share
        if delta_omega_L <= max_feasible_delta:
            omega_L_new = shock.omega_L + delta_omega_L
            m_M_new = max(0.0, shock.m_M - delta_omega_L)
            if financing == "capital_tax":
                tau_k_chips = budget / Pi_N if Pi_N > 0 else 0.0
                c_k_tilde = prim.c_k + tau_k_chips * (prim.c_ell - prim.c_k)
                ratio_ell = prim.c_ell / c_k_tilde
                ratio_AI = prim.c_AI / c_k_tilde
                m_new = m_M_new + shock.m_D
                g_chips = (1 - shock.beta) * ratio_ell + (
                    m_new - omega_L_new * (ratio_AI - 1)
                ) * shock.p_AI
            else:
                g_chips = gamma_C_chips_act(prim, shock, omega_L_new, m_new=m_M_new + shock.m_D)
            results["CHIPS"] = (omega_L_new, g_chips - g_base, True)
        else:
            results["CHIPS"] = (shock.omega_L + delta_omega_L, None, False)
    else:
        results["CHIPS"] = (shock.omega_L, 0.0, False)

    return results


def gamma_C_chips_act(prim: Primitives, shock: AIShock, omega_L_new: float,
                     m_new: Optional[float] = None) -> float:
    """
    CHIPS Act / onshoring: raise ω_L, lower m (imports leak less). If m_new is None,
    reduce m by the same amount as the increase in omega_L (treating omega_K fixed).
    """
    if not 0.0 <= omega_L_new <= 1.0:
        raise ValueError(f"omega_L_new must be in [0,1], got {omega_L_new}")
    delta_omega_L = omega_L_new - shock.omega_L
    if m_new is None:
        m_new = max(0.0, shock.m - delta_omega_L)
    ratio_ell = prim.c_ell / prim.c_k
    ratio_AI = prim.c_AI / prim.c_k
    return (1 - shock.beta) * ratio_ell + (
        m_new - omega_L_new * (ratio_AI - 1)
    ) * shock.p_AI


# ============================================================================
# Monte Carlo (basic, full redesign in Day 4)
# ============================================================================


@dataclass
class ParameterRanges:
    """Sampling ranges for Monte Carlo sensitivity analysis."""

    c_ell: tuple = (0.45, 0.60)
    c_AI: tuple = (0.20, 0.50)
    c_k: tuple = (0.10, 0.35)      # widened per MoE 003
    beta: tuple = (0.10, 0.40)
    p_AI: tuple = (0.20, 0.60)
    omega_L: tuple = (0.10, 0.30)
    omega_K: tuple = (0.15, 0.40)
    m_M: tuple = (0.10, 0.50)
    m_D: tuple = (0.05, 0.25)


def monte_carlo_paradox_probability(
    gamma_fixed: float,
    ranges: ParameterRanges,
    n_samples: int = 10_000,
    seed: int = 42,
    max_attempts_multiplier: int = 50,
) -> dict:
    """
    Bounded-simplex rejection sampling.

    Draws (c_ell, c_AI, c_k, beta, p_AI, omega_L, omega_K, m_M) uniformly in their
    declared boxes; derives m_D = 1 - omega_L - omega_K - m_M; ACCEPTS only draws
    where m_D is inside ranges.m_D AND m_D >= 0 AND c_ell >= c_AI >= c_k.

    Collects n_samples valid draws using batched rejection with an attempt budget.
    """
    rng = np.random.default_rng(seed)
    collected = []
    attempts_used = 0
    max_attempts = n_samples * max_attempts_multiplier
    batch = max(10_000, n_samples)

    while len(collected) < n_samples and attempts_used < max_attempts:
        remaining = n_samples - len(collected)
        this_batch = min(batch, remaining * 5)
        attempts_used += this_batch

        c_ell = rng.uniform(*ranges.c_ell, this_batch)
        c_AI = rng.uniform(*ranges.c_AI, this_batch)
        c_k = rng.uniform(*ranges.c_k, this_batch)
        beta = rng.uniform(*ranges.beta, this_batch)
        p_AI = rng.uniform(*ranges.p_AI, this_batch)
        omega_L = rng.uniform(*ranges.omega_L, this_batch)
        omega_K = rng.uniform(*ranges.omega_K, this_batch)
        m_M = rng.uniform(*ranges.m_M, this_batch)
        m_D = 1.0 - omega_L - omega_K - m_M

        valid = (
            (m_D >= ranges.m_D[0]) & (m_D <= ranges.m_D[1])
            & (c_ell >= c_AI) & (c_AI >= c_k)
            & (c_ell > c_k)  # strict for paradox mechanism
        )
        if valid.any():
            idx = np.nonzero(valid)[0]
            for j in idx[: remaining]:
                collected.append((
                    c_ell[j], c_AI[j], c_k[j], beta[j], p_AI[j],
                    omega_L[j], omega_K[j], m_M[j], m_D[j],
                ))
                if len(collected) >= n_samples:
                    break

    if len(collected) < n_samples:
        raise RuntimeError(
            f"MC bounded-simplex sampler failed: only {len(collected)}/{n_samples} "
            f"valid draws in {attempts_used} attempts. Widen `ranges` or raise "
            f"max_attempts_multiplier."
        )

    arr = np.asarray(collected)
    c_ell, c_AI, c_k = arr[:, 0], arr[:, 1], arr[:, 2]
    beta, p_AI = arr[:, 3], arr[:, 4]
    omega_L, omega_K = arr[:, 5], arr[:, 6]
    m_M, m_D = arr[:, 7], arr[:, 8]
    m = m_M + m_D

    # Compute thresholds and regime at gamma_fixed
    gY_N = (1 - beta) + m * p_AI
    gC = (1 - beta) * (c_ell / c_k) + (m - omega_L * (c_AI / c_k - 1)) * p_AI

    profitable = gamma_fixed >= p_AI
    dY = gamma_fixed - gY_N
    dC_sign_term = (
        c_k * gamma_fixed - c_ell * (1 - beta)
        + (omega_L * (c_AI - c_k) - m * c_k) * p_AI
    )

    joint_contraction = profitable & (dY <= 0) & (dC_sign_term <= 0)
    paradox = profitable & (dY > 0) & (dC_sign_term < 0)
    joint_expansion = profitable & (dY > 0) & (dC_sign_term > 0)
    # Note: viable inverted paradox is empirically impossible under c_ell >= c_AI >= c_k
    # (see derivation.md Prop 1 + ChatGPT R2 proof). Keep slot for diagnostics only.
    inverted = profitable & (dY <= 0) & (dC_sign_term > 0)

    return {
        "n_valid_samples": int(n_samples),
        "n_attempts_used": int(attempts_used),
        "acceptance_rate": float(n_samples / attempts_used),
        "p_unprofitable": float(np.mean(~profitable)),
        "p_joint_contraction": float(np.mean(joint_contraction)),
        "p_paradox": float(np.mean(paradox)),
        "p_joint_expansion": float(np.mean(joint_expansion)),
        "p_inverted_paradox": float(np.mean(inverted)),
        "mean_gamma_Y_net": float(gY_N.mean()),
        "mean_gamma_C": float(gC.mean()),
        "std_gamma_C": float(gC.std()),
    }


# ============================================================================
# Convenience factories
# ============================================================================


def short_run_ranges() -> "ParameterRanges":
    """Short-Run Transition (1–5 years): sticky wages, lagged reinstatement, wide MPC gap."""
    return ParameterRanges(
        c_ell=(0.45, 0.60), c_AI=(0.20, 0.50), c_k=(0.10, 0.20),
        beta=(0.10, 0.40),
        p_AI=(0.20, 0.60),
        omega_L=(0.10, 0.30), omega_K=(0.15, 0.40),
        m_M=(0.20, 0.50), m_D=(0.05, 0.25),
    )


def long_run_ranges() -> "ParameterRanges":
    """Long-Run Adjustment (10+ years): narrower MPC gap, full reinstatement maturity."""
    return ParameterRanges(
        c_ell=(0.30, 0.45), c_AI=(0.20, 0.40), c_k=(0.15, 0.35),  # narrower MPC gap
        beta=(0.40, 0.80),                                         # full reinstatement
        p_AI=(0.10, 0.40),                                         # AI costs decline
        omega_L=(0.15, 0.40), omega_K=(0.15, 0.35),
        m_M=(0.15, 0.40), m_D=(0.05, 0.20),
    )


def baseline() -> tuple[Primitives, AIShock, MacroClosure]:
    """
    US baseline (transition regime, 2026) — autocalibrated.
    HARMONIZED per MoE 006 verdict: adopts calibration_IO.py canonical US values
    (ω_K=0.35, m_M=0.30, m=0.45). Legacy (m=0.50) demoted to labeled sensitivity.
    """
    prim = Primitives(L_0=1.0, w_0=1.0, s=0.60, c_ell=0.55, c_AI=0.30, c_k=0.12)
    shock = AIShock(alpha=0.20, beta=0.30, gamma=1.00, p_AI=0.50,
                    omega_L=0.20, omega_K=0.35, m_M=0.30, m_D=0.15)
    macro_raw = MacroClosure(i_u=0.10, i_h=0.15, i_AI=0.08, C_to_Y_target=0.68)
    macro = autocalibrate_macro(prim, macro_raw)
    return prim, shock, macro


def eu_baseline() -> tuple[Primitives, AIShock, MacroClosure]:
    """EU baseline (higher import dependency)."""
    prim = Primitives(L_0=1.0, w_0=1.0, s=0.60, c_ell=0.55, c_AI=0.30, c_k=0.12)
    shock = AIShock(alpha=0.20, beta=0.30, gamma=1.00, p_AI=0.50,
                    omega_L=0.15, omega_K=0.20, m_M=0.50, m_D=0.15)
    macro_raw = MacroClosure(i_u=0.10, i_h=0.15, i_AI=0.08, C_to_Y_target=0.68)
    macro = autocalibrate_macro(prim, macro_raw)
    return prim, shock, macro


def no_shock(prim: Primitives, shock: AIShock) -> AIShock:
    """Return a copy of shock with alpha=0 for pre-shock queries."""
    from dataclasses import replace
    return replace(shock, alpha=0.0)


# ============================================================================
# CLI entry — baseline summary
# ============================================================================


def _summary():
    prim, shock, macro = baseline()
    print("=" * 72)
    print("AI-Consumption Threshold Model v2 Week 2 — US Baseline (autocalibrated)")
    print("=" * 72)
    print(f"Primitives : s={prim.s}, c_ell={prim.c_ell}, c_AI={prim.c_AI}, c_k={prim.c_k}")
    print(f"Shock      : α={shock.alpha}, β={shock.beta}, γ={shock.gamma}, "
          f"p_AI={shock.p_AI}")
    print(f"              ω_L={shock.omega_L}, ω_K={shock.omega_K}, "
          f"m_M={shock.m_M}, m_D={shock.m_D} (m={shock.m:.2f})")
    print(f"Macro      : i_u={macro.i_u}, i_h={macro.i_h}, i_AI={macro.i_AI}, "
          f"C_to_Y={macro.C_to_Y_target}")
    print(f"              C_a_ratio={macro.C_a_ratio:.4f}, I_a_0_ratio={macro.I_a_0_ratio:.4f}")
    print()
    print(f"Pre-shock Y_0       = {prim.Y_0:.4f}")
    print(f"Pre-shock C_0       = {prim.C_0:.4f}  (C_0/Y_0 = {prim.C_0/prim.Y_0:.4f} internal)")
    print()
    print("--- Static potential (no endogenous output) ---")
    print(f"Y_N(α={shock.alpha}) = {output_net(prim, shock):.4f}")
    print(f"Y_G(α={shock.alpha}) = {output_gross(prim, shock):.4f}")
    print(f"W(α={shock.alpha})   = {labor_income(prim, shock):.4f}")
    print(f"Pi_N(α={shock.alpha})= {capital_income_net(prim, shock):.4f}")
    print(f"C_pot(α={shock.alpha})={consumption_potential(prim, shock):.4f}")
    print(f"h(α={shock.alpha})   = {profit_share(prim, shock):.4f}")
    print(f"Identity Y_N = W + Pi_N: "
          f"{output_net(prim, shock) - (labor_income(prim, shock) + capital_income_net(prim, shock)):.2e}")
    print()
    print("--- Bhaduri-Marglin equilibrium (endogenous y*) ---")
    diag = check_capacity_bound(prim, shock, macro)
    y_star = diag["y_star"]
    print(f"y*(α={shock.alpha})   = {y_star:.4f}")
    print(f"y*(α=0)      = {equilibrium_output(prim, no_shock(prim, shock), macro):.4f}  "
          f"(should equal Y_0={prim.Y_0:.4f})")
    print(f"u = y*/Y_N   = {diag['u']:.4f}")
    print(f"W*(α)        = {realized_labor_income(prim, shock, y_star):.4f}")
    print(f"Pi*(α)       = {realized_capital_income(prim, shock, y_star):.4f}")
    print(f"C*(α)        = {realized_consumption(prim, macro, shock, y_star):.4f}")
    print(f"I*(α)        = {realized_investment(prim, shock, macro, y_star):.4f}")
    print(f"Identity y* = C* + I*: "
          f"{y_star - (realized_consumption(prim, macro, shock, y_star) + realized_investment(prim, shock, macro, y_star)):.2e}")
    print(f"Identity y* = W* + Pi*: "
          f"{y_star - (realized_labor_income(prim, shock, y_star) + realized_capital_income(prim, shock, y_star)):.2e}")
    print()
    print("--- Thresholds (unified open-economy) ---")
    print(f"γ_Y_net     = {gamma_Y_net(shock):.4f}")
    print(f"γ_Y_gross   = {gamma_Y_gross(shock):.4f}")
    print(f"γ_C         = {gamma_C(prim, shock):.4f}")
    print(f"∂γ_C/∂p_AI  = {dgamma_C_dpAI(prim, shock):.4f}")
    print(f"ω_L*        = {omega_L_critical(prim, shock):.4f}  "
          f"(feasible max 1-m = {1-shock.m:.4f})")
    print(f"Regime      = {regime(prim, shock)}")
    print(f"Paradox viable? {viable_paradox_exists(prim, shock)}")
    print(f"Wage-led?   = {is_wage_led(prim, macro)}")
    print()
    print("--- Policy counterfactuals (γ_C reduction) ---")
    g_base = gamma_C(prim, shock)
    print(f"Baseline γ_C         : {g_base:.4f}")
    g_ubi = gamma_C_UBI(prim, shock, 0.15)
    print(f"UBI (τ_k=0.15)       : γ_C = {g_ubi:.4f} ({(g_ubi-g_base)/g_base*100:+.1f}%)")
    g_auto = gamma_C_auto_tax(prim, shock, 0.30)
    print(f"Auto tax (τ_AI=0.30) : γ_C = {g_auto:.4f} ({(g_auto-g_base)/g_base*100:+.1f}%)")
    g_reinst = gamma_C_reinstatement(prim, shock, 0.30)
    print(f"Reinstatement (Δβ=0.3): γ_C = {g_reinst:.4f} ({(g_reinst-g_base)/g_base*100:+.1f}%)")
    g_chips = gamma_C_chips_act(prim, shock, 0.35)
    print(f"CHIPS (ω_L→0.35)     : γ_C = {g_chips:.4f} ({(g_chips-g_base)/g_base*100:+.1f}%)")


if __name__ == "__main__":
    _summary()
