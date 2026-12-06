"""
Tests for open-economy NX closure (Week 3 Day 3-4).

Verifies:
1. NX_AI = -m_M · p_AI · N identity
2. Open-economy equilibrium reduces to closed benchmark when m_M = 0
3. y*_open = C + I + NX accounting identity
4. m_M > 0 makes realized output lower than closed benchmark
"""

from __future__ import annotations

import math
import sys
from dataclasses import replace
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import model_v2 as mv


@pytest.fixture
def base():
    return mv.baseline()


# ============================================================================
# 1. NX_AI formula
# ============================================================================


def test_NX_AI_formula(base):
    prim, shock, _ = base
    nx = mv.net_exports_AI(prim, shock)
    N = mv.N_shock(prim, shock)
    expected = -shock.m_M * shock.p_AI * N
    assert math.isclose(nx, expected, rel_tol=1e-12)


def test_NX_AI_zero_when_mM_zero(base):
    prim, shock_base, _ = base
    shock_closed = replace(shock_base, m_M=0.0, m_D=0.5,
                           omega_L=0.20, omega_K=0.30)  # keep sum = 1
    # m_M=0 → NX = 0
    nx = mv.net_exports_AI(prim, shock_closed)
    assert math.isclose(nx, 0.0, abs_tol=1e-14)


def test_NX_AI_negative_at_baseline(base):
    """US baseline has m_M > 0, so NX < 0 (imports > exports in AI channel)."""
    prim, shock, _ = base
    assert mv.net_exports_AI(prim, shock) < 0


# ============================================================================
# 2. Closed vs open equilibrium
# ============================================================================


def test_open_reduces_to_closed_at_mM_zero(base):
    """At m_M = 0, open-economy y* = closed-economy y*."""
    prim, shock_base, macro = base
    shock_closed = replace(shock_base, m_M=0.0, m_D=0.5,
                           omega_L=0.20, omega_K=0.30)
    y_closed = mv.equilibrium_output(prim, shock_closed, macro)
    y_open = mv.equilibrium_output_open(prim, shock_closed, macro)
    assert math.isclose(y_open, y_closed, rel_tol=1e-12)


def test_open_lower_than_closed_when_mM_positive(base):
    """With m_M > 0, open-economy y* < closed-economy y* (import drag)."""
    prim, shock, macro = base
    y_closed = mv.equilibrium_output(prim, shock, macro)
    y_open = mv.equilibrium_output_open(prim, shock, macro)
    assert y_open < y_closed


def test_open_minus_closed_equals_NX_over_D(base):
    """
    Difference between open and closed equilibrium equals NX_AI / D(α).
    """
    prim, shock, macro = base
    y_closed = mv.equilibrium_output(prim, shock, macro)
    y_open = mv.equilibrium_output_open(prim, shock, macro)
    nx = mv.net_exports_AI(prim, shock)
    D = mv._bm_denominator(prim, macro, shock)
    expected_diff = nx / D
    actual_diff = y_open - y_closed
    assert math.isclose(actual_diff, expected_diff, rel_tol=1e-10)


# ============================================================================
# 3. Accounting identity y* = C + I + NX (open economy)
# ============================================================================


@pytest.mark.parametrize("alpha", [0.0, 0.05, 0.1, 0.2, 0.3])
def test_open_identity_y_equals_C_plus_I_plus_NX(alpha, base):
    """y*_open ≡ C* + I* + NX_AI to 1e-10."""
    prim, shock_base, macro = base
    shock = replace(shock_base, alpha=alpha)
    y_open = mv.equilibrium_output_open(prim, shock, macro)
    C = mv.realized_consumption(prim, macro, shock, y_open)
    I = mv.realized_investment(prim, shock, macro, y_open)
    NX = mv.net_exports_AI(prim, shock)
    assert math.isclose(y_open, C + I + NX, rel_tol=1e-10, abs_tol=1e-12)


def test_open_pre_shock_still_Y_0(base):
    """
    At α=0, NX_AI = 0 (no shock), so open equilibrium still = Y_0.
    """
    prim, shock_base, macro = base
    shock_zero = replace(shock_base, alpha=0.0)
    y0_open = mv.equilibrium_output_open(prim, shock_zero, macro)
    assert math.isclose(y0_open, prim.Y_0, rel_tol=1e-12)


# ============================================================================
# 4. Economic interpretation
# ============================================================================


def test_higher_mM_implies_worse_open_outcome(base):
    """For a wider import leakage, open-economy y* is further below closed."""
    prim, shock_base, macro = base
    # Low imports (keep ω_L, ω_K, adjust m_M/m_D)
    shock_low = replace(shock_base, m_M=0.15, m_D=0.15,
                        omega_L=0.35, omega_K=0.35)
    # High imports
    shock_high = replace(shock_base, m_M=0.55, m_D=0.15,
                         omega_L=0.15, omega_K=0.15)

    gap_low = mv.equilibrium_output(prim, shock_low, macro) - mv.equilibrium_output_open(prim, shock_low, macro)
    gap_high = mv.equilibrium_output(prim, shock_high, macro) - mv.equilibrium_output_open(prim, shock_high, macro)
    assert gap_high > gap_low
