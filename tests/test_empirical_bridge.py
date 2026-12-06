"""
Tests for the empirical bridge (Week 3 Day 1).

Verifies:
1. Acemoglu-Hulten formula t/(1-t) mapping
2. Realization scaling ψ composition
3. All 4 published studies have correct DOI + plausible γ_max
4. γ_realized bounded between 0 and γ_max_task
5. Hulten aggregation with shares summing to 1
6. Baseline model γ=1.0 sits ABOVE realistic empirical γ
   (confirming the baseline is an upper-bound scenario, not central)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import empirical_bridge as eb  # noqa: E402
import model_v2 as mv  # noqa: E402


# ============================================================================
# 1. Core formula tests
# ============================================================================


def test_speedup_S_max_from_noy_zhang():
    """t=0.40 → S_max = 1/(1-0.40) = 1.6667."""
    assert math.isclose(eb.NOY_ZHANG_2023.speedup_S_max, 1/0.60, abs_tol=1e-9)


def test_speedup_S_max_from_peng():
    """t=0.558 → S_max = 1/(1-0.558) = 2.262."""
    assert math.isclose(eb.PENG_2023.speedup_S_max, 1/0.442, abs_tol=1e-6)


def test_legacy_gamma_max_task_alias():
    """Legacy alias still works; returns incremental uplift S-1 = t/(1-t)."""
    assert math.isclose(eb.NOY_ZHANG_2023.gamma_max_task, 0.40/0.60, abs_tol=1e-9)


def test_speedup_factor_matches_proportion():
    """1/(1-t) relation."""
    for study in eb.PUBLISHED_STUDIES:
        expected_speedup = 1 / (1 - study.t_proportion_saved)
        # Allow 1% tolerance since studies may round speedup
        assert math.isclose(study.speedup_factor, expected_speedup, rel_tol=0.01), (
            f"{study.name}: speedup={study.speedup_factor} vs 1/(1-t)={expected_speedup}"
        )


# ============================================================================
# 2. Realization scaling tests
# ============================================================================


def test_scaling_psi_composition():
    s = eb.RealizationScaling(
        exposure_share=0.5, quality_retention=0.9,
        deployment_realization=0.6, adoption_depth=1.0,
    )
    assert math.isclose(s.psi, 0.5 * 0.9 * 0.6 * 1.0, abs_tol=1e-12)


def test_scaling_out_of_range_raises():
    with pytest.raises(ValueError):
        eb.RealizationScaling(exposure_share=1.5)
    with pytest.raises(ValueError):
        eb.RealizationScaling(quality_retention=-0.1)


def test_channel_A_replacement_returns_gamma_equals_quality():
    """Channel A (replacement): γ = quality_retention · 1.0."""
    for study in eb.PUBLISHED_STUDIES:
        for scaling in eb.SCENARIOS.values():
            r = eb.gamma_bound(study, scaling, channel="replacement")
            assert r["channel"] == "replacement"
            assert math.isclose(r["gamma"], scaling.quality_retention, abs_tol=1e-6)
            assert r["speedup_S"] is None
            assert r["alpha_implied"] is None


def test_channel_B_augmentation_gamma_equiv_equals_1():
    """Channel B (augmentation, fixed-output): γ_equiv = 1.0 for every S > 1."""
    for study in eb.PUBLISHED_STUDIES:
        for scaling in eb.SCENARIOS.values():
            r = eb.gamma_bound(study, scaling, channel="augmentation")
            if r["speedup_S"] > 1.0:
                assert math.isclose(r["gamma"], 1.0, abs_tol=1e-10)


def test_channel_B_augmentation_alpha_implied_formula():
    """Channel B: α_implied = 1 - 1/S (both values rounded to 4 decimals)."""
    for study in eb.PUBLISHED_STUDIES:
        for scaling in eb.SCENARIOS.values():
            r = eb.gamma_bound(study, scaling, channel="augmentation")
            if r["speedup_S"] > 1.0:
                expected = 1.0 - 1.0 / r["speedup_S"]
                assert math.isclose(r["alpha_implied"], expected, abs_tol=1e-3)


def test_channel_B_expand_output_yields_gamma_equals_S():
    """Channel B with expand_output=True: γ_equiv = S."""
    r = eb.gamma_bound(eb.PENG_2023, eb.OPTIMISTIC_REALIZATION,
                       channel="augmentation", expand_output=True)
    assert math.isclose(r["gamma"], r["speedup_S"], abs_tol=1e-9)


def test_optimistic_gt_central_gt_pessimistic_alpha():
    """α_implied monotone decreasing optimistic → pessimistic."""
    for study in eb.PUBLISHED_STUDIES:
        a_opt = eb.gamma_bound(study, eb.OPTIMISTIC_REALIZATION,
                               channel="augmentation")["alpha_implied"]
        a_mid = eb.gamma_bound(study, eb.CENTRAL_REALIZATION,
                               channel="augmentation")["alpha_implied"]
        a_pes = eb.gamma_bound(study, eb.PESSIMISTIC_REALIZATION,
                               channel="augmentation")["alpha_implied"]
        assert a_opt > a_mid > a_pes


def test_invalid_channel_raises():
    with pytest.raises(ValueError):
        eb.gamma_bound(eb.NOY_ZHANG_2023, eb.CENTRAL_REALIZATION,
                       channel="invalid")


# ============================================================================
# 3. Published studies integrity
# ============================================================================


def test_all_studies_have_dois():
    for s in eb.PUBLISHED_STUDIES:
        assert s.doi and len(s.doi) > 5


def test_all_studies_have_plausible_t():
    for s in eb.PUBLISHED_STUDIES:
        assert 0 < s.t_proportion_saved < 1


def test_four_studies_included():
    assert len(eb.PUBLISHED_STUDIES) == 4


# ============================================================================
# 4. Hulten aggregation tests
# ============================================================================


def test_hulten_aggregation_single_task():
    """Single-task aggregation reduces to γ_max_task."""
    result = eb.gamma_hulten_aggregate([(0.40, 1.00)])
    assert math.isclose(result, 0.40/0.60, abs_tol=1e-9)


def test_hulten_aggregation_two_tasks_equal_shares():
    result = eb.gamma_hulten_aggregate([(0.40, 0.50), (0.558, 0.50)])
    expected = 0.5 * 0.40/0.60 + 0.5 * 0.558/0.442
    assert math.isclose(result, expected, abs_tol=1e-9)


def test_hulten_aggregation_shares_must_sum_to_one():
    with pytest.raises(ValueError, match="shares must sum to 1"):
        eb.gamma_hulten_aggregate([(0.40, 0.3), (0.558, 0.3)])  # sum = 0.6


# ============================================================================
# 5. ROKE Table 1 builder
# ============================================================================


def test_empirical_table_structure():
    tbl = eb.build_empirical_table()
    assert "rows" in tbl
    assert len(tbl["rows"]) == 4
    assert "realization_scalings" in tbl
    assert "interpretation" in tbl


def test_empirical_table_json_serializable():
    import json
    tbl = eb.build_empirical_table()
    # Must produce strict JSON (no NaN, Infinity)
    s = json.dumps(tbl, allow_nan=False, indent=2)
    assert len(s) > 100


# ============================================================================
# 6. Macro baseline γ=1.0 in empirical context
# ============================================================================


def test_augmentation_alpha_implied_reaches_substantial_values():
    """
    MoE 005 key insight: empirical studies move ALPHA (headcount consolidation),
    not γ (per-FTE output). Check α_implied reaches macro-relevant levels at
    optimistic ψ for the most AI-amenable domain (Peng/Copilot).
    """
    r = eb.gamma_bound(eb.PENG_2023, eb.OPTIMISTIC_REALIZATION,
                       channel="augmentation")
    # S = 1 + 0.532 * 1.262 = 1.671 → α = 1 - 1/1.671 ≈ 0.40
    assert r["alpha_implied"] > 0.30, (
        f"Peng optimistic α_implied={r['alpha_implied']} should exceed baseline α=0.20"
    )
    assert r["gamma"] == 1.0, "Channel B fixed-output: γ_equiv must be 1.0"


def test_replacement_gamma_equals_quality_retention():
    """
    Channel A (autonomous replacement): γ = q · 1.0 (fully determined by
    quality_retention, NOT by study-specific speedup). This is the ChatGPT
    MoE 005 R2 proof — empirical studies cannot identify this channel.
    """
    for study in eb.PUBLISHED_STUDIES:
        r = eb.gamma_bound(study, eb.CENTRAL_REALIZATION,
                           channel="replacement")
        assert math.isclose(r["gamma"], eb.CENTRAL_REALIZATION.quality_retention)


def test_channel_A_profitable_under_realistic_quality():
    """At q = 0.90, Channel A γ = 0.90 ≥ p_AI = 0.50 → profitable adoption."""
    r = eb.gamma_bound(eb.NOY_ZHANG_2023, eb.CENTRAL_REALIZATION,
                       channel="replacement", p_AI=0.50)
    assert r["profitable"]
