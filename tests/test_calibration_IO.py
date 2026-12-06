"""
Tests for cross-country I/O calibration (Week 3 Day 2).
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import calibration_IO as cio
import model_v2 as mv


# ============================================================================
# 1. Cost-share accounting identity
# ============================================================================


@pytest.mark.parametrize("country_key", list(cio.ALL_COUNTRIES.keys()))
def test_cost_shares_sum_to_one(country_key):
    c = cio.ALL_COUNTRIES[country_key]
    total = c.omega_L + c.omega_K + c.m_M + c.m_D
    assert math.isclose(total, 1.0, abs_tol=1e-9), (country_key, total)


@pytest.mark.parametrize("country_key", list(cio.ALL_COUNTRIES.keys()))
def test_m_equals_m_M_plus_m_D(country_key):
    c = cio.ALL_COUNTRIES[country_key]
    assert math.isclose(c.m, c.m_M + c.m_D, abs_tol=1e-12)


# ============================================================================
# 2. MPC ordering per country
# ============================================================================


@pytest.mark.parametrize("country_key", list(cio.ALL_COUNTRIES.keys()))
def test_MPC_ordering(country_key):
    c = cio.ALL_COUNTRIES[country_key]
    assert c.c_ell > c.c_AI >= c.c_k > 0


# ============================================================================
# 3. Cross-country import asymmetry
# ============================================================================


def test_EU_higher_import_share_than_US():
    """Confirms stylized fact: EU more chip-import-dependent than US."""
    assert cio.EUROPEAN_UNION.m_M > cio.UNITED_STATES.m_M


def test_RO_highest_import_share():
    """Romania has highest import dependency among US/EU/RO."""
    assert cio.ROMANIA.m_M >= cio.EUROPEAN_UNION.m_M > cio.UNITED_STATES.m_M


def test_US_highest_omega_K_domestic():
    """US has largest domestic AI-vendor capital share (NVIDIA, big cloud)."""
    assert cio.UNITED_STATES.omega_K > cio.EUROPEAN_UNION.omega_K
    assert cio.UNITED_STATES.omega_K > cio.ROMANIA.omega_K


# ============================================================================
# 4. Signed sensitivity ∂γ_C/∂p_AI is positive and increases with m
# ============================================================================


def test_dgamma_C_dp_AI_positive_for_all_countries():
    """All three economies have positive open-economy sensitivity."""
    for name, c in cio.ALL_COUNTRIES.items():
        row = cio.gamma_C_for_country(c)
        assert row["dgamma_C_dp_AI"] > 0, (name, row["dgamma_C_dp_AI"])


def test_dgamma_C_dp_AI_increases_with_m():
    """Monotone: higher import leakage → steeper ∂γ_C/∂p_AI."""
    sorted_by_m = sorted(
        cio.ALL_COUNTRIES.values(), key=lambda c: c.m
    )
    rows = [cio.gamma_C_for_country(c) for c in sorted_by_m]
    sensitivities = [r["dgamma_C_dp_AI"] for r in rows]
    for a, b in zip(sensitivities[:-1], sensitivities[1:]):
        assert b > a, sensitivities


# ============================================================================
# 5. Threshold ordering across countries at baseline γ = 1
# ============================================================================


def test_romania_in_joint_contraction_at_baseline_gamma():
    """
    At β=0.30, p_AI=0.50, γ=1.0 Romania sits BELOW γ_Y_N = 1.075 → Joint Contraction.
    This is a first-order finding: chip-importing small economies face
    simultaneous output + consumption contraction, not just paradox.
    """
    row = cio.gamma_C_for_country(cio.ROMANIA)
    assert row["gamma_Y_N"] > 1.0


def test_us_in_paradox_at_baseline_gamma():
    """US baseline: γ=1 above γ_Y_N=0.925 → Paradox zone."""
    row = cio.gamma_C_for_country(cio.UNITED_STATES)
    assert row["gamma_Y_N"] < 1.0 < row["gamma_C"]


def test_eu_borderline_joint_contraction():
    """EU: γ_Y_N = 1.025 just above baseline γ=1 — borderline Joint Contraction."""
    row = cio.gamma_C_for_country(cio.EUROPEAN_UNION)
    assert 1.0 < row["gamma_Y_N"] < 1.05


# ============================================================================
# 6. Ranges contain point estimates
# ============================================================================


@pytest.mark.parametrize("country_key", list(cio.ALL_COUNTRIES.keys()))
def test_point_estimates_inside_ranges(country_key):
    c = cio.ALL_COUNTRIES[country_key]
    for name, val, rng in [
        ("omega_L", c.omega_L, c.omega_L_range),
        ("omega_K", c.omega_K, c.omega_K_range),
        ("m_M", c.m_M, c.m_M_range),
        ("m_D", c.m_D, c.m_D_range),
    ]:
        assert rng[0] <= val <= rng[1], (country_key, name, val, rng)


# ============================================================================
# 7. Omega_L_star infeasible for all countries (paradox cannot be dissolved
#    by industrial policy alone)
# ============================================================================


def test_omega_L_star_infeasible_all_countries():
    """ω_L* ≫ 1-m for all three countries at baseline shock."""
    for country_key, c in cio.ALL_COUNTRIES.items():
        row = cio.gamma_C_for_country(c)
        assert row["omega_L_star_feasible"] is False, country_key


# ============================================================================
# 8. Table builder structural tests
# ============================================================================


def test_cross_country_table_structure():
    tbl = cio.build_cross_country_table()
    assert "countries" in tbl
    assert set(tbl["countries"].keys()) == {"US", "EU", "RO"}
    for name, row in tbl["countries"].items():
        for field in ("gamma_Y_N", "gamma_Y_G", "gamma_C", "dgamma_C_dp_AI"):
            assert field in row


def test_cross_country_table_json_strict():
    import json
    tbl = cio.build_cross_country_table()
    s = json.dumps(tbl, allow_nan=False, indent=2)
    assert len(s) > 500


# ============================================================================
# 9. Consistency with main model
# ============================================================================


def test_US_calibration_matches_main_baseline_closely():
    """
    US I/O-based calibration (ω_L=0.20, ω_K=0.35, m_M=0.30, m_D=0.15)
    gives slightly different γ_C than main model baseline (0.20, 0.30, 0.35, 0.15)
    because ω_K and m_M are swapped (I/O-based says US has more domestic capital,
    less imports than current model). This is an EMPIRICAL REFINEMENT.
    """
    from dataclasses import replace
    us = cio.UNITED_STATES
    shock_us = mv.AIShock(
        alpha=0.20, beta=0.30, gamma=1.0, p_AI=0.50,
        omega_L=us.omega_L, omega_K=us.omega_K,
        m_M=us.m_M, m_D=us.m_D,
    )
    prim = mv.Primitives(c_ell=us.c_ell, c_AI=us.c_AI, c_k=us.c_k)
    row_direct = cio.gamma_C_for_country(us)
    model_gamma_C = mv.gamma_C(prim, shock_us)
    assert math.isclose(model_gamma_C, row_direct["gamma_C"], abs_tol=0.01)
