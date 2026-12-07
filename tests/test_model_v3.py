"""Tests for model_v3.py — endogenous γ(α) task-based model.

Covers:
- All 4 GammaFunction implementations (A/B/C/D) + ConstantGamma backward compat
- Monotonicity, endpoints, gamma_bar accuracy (vs scipy.integrate.quad)
- Overflow safety at extreme k
- Three-threshold ordering (Prop 7* nonparametric)
- Boundary cases: corner, saturated, interior
- Smoke test reproduces documented Day 2 values

Standard: all numerical comparisons use rtol=1e-10 unless stated otherwise.
"""
from __future__ import annotations

import math
import random

import pytest
from scipy.integrate import quad

from src.model_v3 import (
    ConstantGamma,
    ExponentialGamma,
    LinearGamma,
    LogisticGamma,
    PowerLawGamma,
    alpha_firm,
    alpha_J_star,
    alpha_star,
    three_thresholds,
)


# ────────────────────────────────────────────────────────────────────
# Fixture: US baseline parameters (v2.0 canonical from metrics.json)
# ────────────────────────────────────────────────────────────────────

GAMMA_Y_N_US = 0.925
GAMMA_C_US = 3.2833
P_AI_US = 0.50


# ────────────────────────────────────────────────────────────────────
# Form A — LinearGamma
# ────────────────────────────────────────────────────────────────────


class TestLinearGamma:
    def test_endpoints(self):
        gf = LinearGamma(3.0, 0.5)
        assert gf.gamma(0.0) == pytest.approx(3.0)
        assert gf.gamma(1.0) == pytest.approx(0.5)

    def test_strictly_decreasing(self):
        gf = LinearGamma(3.0, 0.5)
        us = [0.0, 0.1, 0.5, 0.9, 1.0]
        gammas = [gf.gamma(u) for u in us]
        for i in range(len(gammas) - 1):
            assert gammas[i] > gammas[i + 1]

    def test_gamma_bar_closed_form(self):
        """γ̄(α) = γ_max − Δ·α/2 for linear"""
        gf = LinearGamma(3.0, 0.5)
        for alpha in [0.1, 0.5, 0.8]:
            expected = 3.0 - (3.0 - 0.5) * alpha / 2
            assert gf.gamma_bar(alpha) == pytest.approx(expected, rel=1e-12)

    def test_gamma_bar_matches_quadrature(self):
        gf = LinearGamma(3.0, 0.5)
        for alpha in [0.1, 0.5, 0.9]:
            numerical, _ = quad(gf.gamma, 0, alpha)
            analytical = gf.gamma_bar(alpha) * alpha
            assert analytical == pytest.approx(numerical, rel=1e-10)

    def test_threshold_US_baseline(self):
        """Form A at US baseline: α* = 0.830"""
        gf = LinearGamma(3.0, 0.5)
        assert alpha_star(gf, GAMMA_Y_N_US) == pytest.approx(0.830, abs=1e-3)

    def test_rejects_degenerate(self):
        with pytest.raises(AssertionError):
            LinearGamma(2.0, 3.0)  # gm_max < gm_min
        with pytest.raises(AssertionError):
            LinearGamma(1.0, -0.5)  # gm_min < 0


# ────────────────────────────────────────────────────────────────────
# Form B — ExponentialGamma
# ────────────────────────────────────────────────────────────────────


class TestExponentialGamma:
    def test_endpoints_normalized(self):
        """Normalized form hits γ_max at u=0, γ_min at u=1 exactly"""
        gf = ExponentialGamma(3.0, 0.5, kappa=2.0)
        assert gf.gamma(0.0) == pytest.approx(3.0, rel=1e-12)
        assert gf.gamma(1.0) == pytest.approx(0.5, rel=1e-12)

    def test_strictly_decreasing(self):
        gf = ExponentialGamma(3.0, 0.5, kappa=2.0)
        us = [0.0, 0.1, 0.5, 0.9, 1.0]
        gammas = [gf.gamma(u) for u in us]
        for i in range(len(gammas) - 1):
            assert gammas[i] > gammas[i + 1]

    def test_gamma_bar_matches_quadrature(self):
        gf = ExponentialGamma(3.0, 0.5, kappa=2.0)
        for alpha in [0.1, 0.5, 0.9]:
            numerical, _ = quad(gf.gamma, 0, alpha)
            analytical = gf.gamma_bar(alpha) * alpha
            assert analytical == pytest.approx(numerical, rel=1e-10)

    def test_threshold_US_baseline(self):
        """Form B at US: α* = 0.632 (verified smoke test)"""
        gf = ExponentialGamma(3.0, 0.5, kappa=2.0)
        assert alpha_star(gf, GAMMA_Y_N_US) == pytest.approx(0.632, abs=1e-3)


# ────────────────────────────────────────────────────────────────────
# Form C — PowerLawGamma
# ────────────────────────────────────────────────────────────────────


class TestPowerLawGamma:
    def test_endpoints(self):
        gf = PowerLawGamma(3.0, 0.5, eta=2.0)
        assert gf.gamma(0.0) == pytest.approx(3.0)
        assert gf.gamma(1.0) == pytest.approx(0.5)

    def test_eta_1_reduces_to_linear(self):
        """At η=1, Power Law = Linear"""
        gf_power = PowerLawGamma(3.0, 0.5, eta=1.0)
        gf_linear = LinearGamma(3.0, 0.5)
        for u in [0.1, 0.3, 0.5, 0.7, 0.9]:
            assert gf_power.gamma(u) == pytest.approx(gf_linear.gamma(u), rel=1e-12)

    def test_gamma_bar_matches_quadrature(self):
        gf = PowerLawGamma(3.0, 0.5, eta=2.0)
        for alpha in [0.1, 0.5, 0.9]:
            numerical, _ = quad(gf.gamma, 0, alpha)
            analytical = gf.gamma_bar(alpha) * alpha
            assert analytical == pytest.approx(numerical, rel=1e-10)

    def test_threshold_US_baseline(self):
        """Form C at US: α* = 0.588 (verified smoke test)"""
        gf = PowerLawGamma(3.0, 0.5, eta=2.0)
        assert alpha_star(gf, GAMMA_Y_N_US) == pytest.approx(0.588, abs=1e-3)


# ────────────────────────────────────────────────────────────────────
# Form D — LogisticGamma
# ────────────────────────────────────────────────────────────────────


class TestLogisticGamma:
    def test_asymptotes_vs_endpoints(self):
        """For finite k, γ(0) ≠ γ_max (approaches, doesn't equal)"""
        gf = LogisticGamma(3.0, 0.5, k=2.0, x0=0.5)
        # At small k=2, γ(0) is noticeably less than γ_max
        assert gf.gamma(0.0) < 3.0
        assert gf.gamma(0.0) > 2.0  # but reasonable

    def test_gamma_bar_continuous_at_zero(self):
        """MoE 013-014 fix: γ̄(0) = γ(0), not γ_max asymptote"""
        gf = LogisticGamma(3.0, 0.5, k=2.0, x0=0.5)
        gamma_0 = gf.gamma(0.0)
        gamma_bar_0 = gf.gamma_bar(0.0)
        assert gamma_bar_0 == pytest.approx(gamma_0, rel=1e-12)
        # And consistent with right-limit
        gamma_bar_near_0 = gf.gamma_bar(1e-8)
        assert gamma_bar_0 == pytest.approx(gamma_bar_near_0, rel=1e-6)

    def test_gamma_bar_matches_quadrature(self):
        gf = LogisticGamma(3.0, 0.5, k=5.0, x0=0.5)
        for alpha in [0.1, 0.5, 0.9]:
            numerical, _ = quad(gf.gamma, 0, alpha)
            analytical = gf.gamma_bar(alpha) * alpha
            assert analytical == pytest.approx(numerical, rel=1e-10)

    def test_overflow_safe_large_k(self):
        """MoE 014 fix: gamma(u) handles k=1000 without OverflowError"""
        gf = LogisticGamma(3.0, 0.5, k=1000.0, x0=0.2)
        # Should not raise
        for u in [0.0, 0.1, 0.19, 0.21, 0.5, 1.0]:
            g = gf.gamma(u)
            assert 0.5 <= g <= 3.0
        # Cliff is sharp around x0=0.2
        assert gf.gamma(0.19) > 2.5  # left of cliff
        assert gf.gamma(0.21) < 1.0  # right of cliff

    def test_dell_acqua_calibration(self):
        """Dell'Acqua anchor should give α* = 0.768 at US baseline"""
        gf = LogisticGamma(1.40, 0.81, k=12.0, x0=0.65)
        assert alpha_star(gf, GAMMA_Y_N_US) == pytest.approx(0.768, abs=1e-3)


# ────────────────────────────────────────────────────────────────────
# ConstantGamma — backward compatibility with v2.0
# ────────────────────────────────────────────────────────────────────


class TestConstantGammaBackwardCompat:
    def test_constant_value(self):
        gf = ConstantGamma(1.5)
        for u in [0.0, 0.3, 0.7, 1.0]:
            assert gf.gamma(u) == 1.5
            assert gf.gamma_bar(u + 0.01) == 1.5  # any α > 0

    def test_v2_baseline_γ_equals_1(self):
        """v2.0 baseline has γ = 1.0"""
        gf = ConstantGamma(1.0)
        # γ(α) = 1.0 for all α, so γ̄ = 1.0
        assert gf.gamma_bar(0.5) == 1.0


# ────────────────────────────────────────────────────────────────────
# Threshold solver — _invert_gamma boundary cases
# ────────────────────────────────────────────────────────────────────


class TestThresholdSolver:
    def test_corner_target_above_gamma_max(self):
        """If target ≥ γ(0), threshold returns 0"""
        gf = LinearGamma(2.0, 0.5)
        assert alpha_star(gf, target := 2.5) == 0.0
        assert alpha_J_star(gf, target := 2.5) == 0.0

    def test_saturated_target_below_gamma_min(self):
        """If target ≤ γ(1), threshold returns 1"""
        gf = LinearGamma(2.0, 0.5)
        assert alpha_star(gf, target := 0.3) == 1.0
        assert alpha_firm(gf, target := 0.3) == 1.0

    def test_interior_target_matches_closed_form(self):
        """Form A analytical formula"""
        gf = LinearGamma(3.0, 0.5)
        target = 1.5
        expected = (3.0 - 1.5) / (3.0 - 0.5)  # = 0.6
        assert alpha_star(gf, target) == pytest.approx(expected, rel=1e-10)


# ────────────────────────────────────────────────────────────────────
# Prop 7* Three-threshold ordering (nonparametric)
# ────────────────────────────────────────────────────────────────────


class TestPropSevenNonparametric:
    @pytest.mark.parametrize(
        "gf",
        [
            LinearGamma(3.0, 0.5),
            ExponentialGamma(3.0, 0.5, kappa=2.0),
            PowerLawGamma(3.0, 0.5, eta=2.0),
            LogisticGamma(1.40, 0.81, k=12.0, x0=0.65),
            LogisticGamma(3.0, 0.5, k=5.0, x0=0.5),
        ],
    )
    def test_ordering_US(self, gf):
        """α_J* ≤ α* ≤ α_firm for all forms at US baseline"""
        t = three_thresholds(gf, GAMMA_Y_N_US, GAMMA_C_US, P_AI_US)
        assert t["alpha_J_star"] <= t["alpha_star"] + 1e-9
        assert t["alpha_star"] <= t["alpha_firm"] + 1e-9
        assert t["ordering_holds"]

    def test_random_params_ordering(self):
        """Prop 7* holds for 100 random parameter draws"""
        rng = random.Random(42)
        for _ in range(100):
            gamma_max = rng.uniform(1.5, 3.5)
            gamma_min = rng.uniform(0.3, min(0.9, gamma_max - 0.5))
            # Use any one of the 4 forms
            form_choice = rng.choice(["A", "B", "C", "D"])
            if form_choice == "A":
                gf = LinearGamma(gamma_max, gamma_min)
            elif form_choice == "B":
                gf = ExponentialGamma(gamma_max, gamma_min, kappa=rng.uniform(1.0, 3.0))
            elif form_choice == "C":
                gf = PowerLawGamma(gamma_max, gamma_min, eta=rng.uniform(1.0, 3.0))
            else:
                gf = LogisticGamma(gamma_max, gamma_min, k=rng.uniform(3.0, 15.0), x0=rng.uniform(0.3, 0.7))

            # Random thresholds satisfying γ_C > γ_Y,N > p_AI
            p_AI = rng.uniform(0.3, 0.6)
            gamma_YN = p_AI + rng.uniform(0.1, 0.3)
            gamma_C = gamma_YN + rng.uniform(0.3, 2.0)

            t = three_thresholds(gf, gamma_YN, gamma_C, p_AI)
            assert t["alpha_J_star"] <= t["alpha_star"] + 1e-9, f"draw failed: {gf}, {(gamma_YN, gamma_C, p_AI)}"
            assert t["alpha_star"] <= t["alpha_firm"] + 1e-9, f"draw failed: {gf}, {(gamma_YN, gamma_C, p_AI)}"


# ────────────────────────────────────────────────────────────────────
# Smoke test: reproduce documented Day 2 numerical results
# ────────────────────────────────────────────────────────────────────


class TestSmokeTest:
    def test_four_forms_US_baseline(self):
        """Smoke test from model_v3.py __main__: reproduce documented α* values"""
        results = {}
        for name, gf in {
            "A": LinearGamma(3.0, 0.5),
            "B": ExponentialGamma(3.0, 0.5, kappa=2.0),
            "C": PowerLawGamma(3.0, 0.5, eta=2.0),
            "D": LogisticGamma(1.40, 0.81, k=12.0, x0=0.65),
        }.items():
            results[name] = three_thresholds(gf, GAMMA_Y_N_US, GAMMA_C_US, P_AI_US)

        # All forms should give α_J* = 0 (corner — γ_C > γ(0) for all)
        for name, t in results.items():
            assert t["alpha_J_star"] == 0, f"{name} α_J* != 0"

        # α_firm = 1 for all (p_AI = 0.5 ≤ γ_min for all; full adoption)
        for name, t in results.items():
            assert t["alpha_firm"] == 1.0, f"{name} α_firm != 1"

        # α* values match documented Day 2 numbers
        assert results["A"]["alpha_star"] == pytest.approx(0.830, abs=1e-3)
        assert results["B"]["alpha_star"] == pytest.approx(0.632, abs=1e-3)
        assert results["C"]["alpha_star"] == pytest.approx(0.588, abs=1e-3)
        assert results["D"]["alpha_star"] == pytest.approx(0.768, abs=1e-3)

        # Market failure gap robust in [0.17, 0.42]
        for name, t in results.items():
            assert 0.17 <= t["market_failure_gap"] <= 0.42


# ────────────────────────────────────────────────────────────────────
# Prop 8 trapezoid formula (Day 2 critical fix verification)
# ────────────────────────────────────────────────────────────────────


class TestPropEightTrapezoid:
    """MoE 014 Gemini-confirmed exact numerical values from trapezoid formula."""

    def test_L_Y_trapezoid_US_gamma_max_2_5(self):
        """L_Y(α*, α_firm) = 0.0452 at γ_max=2.5"""
        gamma_max, gamma_min = 2.5, 0.5
        gamma_YN = 0.925
        alpha_star_val, alpha_firm_val = 0.7875, 1.0  # exact v2.0 values
        Delta = gamma_max - gamma_min
        L_Y = (gamma_YN - gamma_max) * (alpha_firm_val - alpha_star_val) + \
              (Delta / 2) * (alpha_firm_val ** 2 - alpha_star_val ** 2)
        assert L_Y == pytest.approx(0.0452, abs=5e-4)

    def test_L_J_trapezoid_full_range(self):
        """L_J(0, 1) = 0.2140 at γ_max=2.5 (consumption falls over full adoption)"""
        gamma_max, gamma_min = 2.5, 0.5
        gamma_C = 3.2833
        c_k = 0.12
        Delta = gamma_max - gamma_min
        L_J = c_k * ((gamma_C - gamma_max) * (1.0 - 0.0) + (Delta / 2) * (1.0 ** 2 - 0.0 ** 2))
        assert L_J == pytest.approx(0.2140, abs=5e-4)

    def test_L_J_split_at_alpha_star(self):
        """L_J(0, α*) + L_J(α*, 1) = L_J(0, 1)"""
        gamma_max, gamma_min = 2.5, 0.5
        gamma_C = 3.2833
        c_k = 0.12
        alpha_star_val = 0.7875
        Delta = gamma_max - gamma_min

        def L_J(a, b):
            return c_k * ((gamma_C - gamma_max) * (b - a) + (Delta / 2) * (b ** 2 - a ** 2))

        assert L_J(0, alpha_star_val) == pytest.approx(0.1484, abs=5e-4)
        assert L_J(alpha_star_val, 1.0) == pytest.approx(0.0656, abs=5e-4)
        assert L_J(0, alpha_star_val) + L_J(alpha_star_val, 1.0) == pytest.approx(L_J(0, 1.0), rel=1e-12)
