"""
Empirical bridge: map experimentally measured AI task-level speedups to macro
model parameters via two explicit channels.

Methodology: Acemoglu (2025) "The Simple Macroeconomics of AI" Hulten-style
task-cost aggregation, with Noy-Zhang (2023 Science), Peng et al. (2023 arXiv
Copilot), Dell'Acqua et al. (2026 Organization Science BCG), and Cui et al.
(2025 Management Science) as empirical inputs.

TWO-CHANNEL MAPPING (Week 4 Day 1 hotfix per MoE 005 verdict):

Channel A — AUTONOMOUS REPLACEMENT
    AI replaces a displaced FTE's tasks at quality-adjusted output parity
    γ = q · 1.0 ≤ 1.0. Adoption profitable iff γ ≥ p_AI.
    Task experiments bound capability but do NOT identify autonomous
    replacement without field layoff/output data.

Channel B — AUGMENTATION-DRIVEN HEADCOUNT CONSOLIDATION
    Human+AI speedup S = 1 + ψ · t/(1-t) enables headcount reduction
    α_implied = 1 - 1/S under constant output.
    Under constant demand: γ_equiv = 1.0 (cost-saving)
    Under demand expansion: γ_equiv = S

KEY INSIGHT (ChatGPT MoE 005 R2 proof): Under the fixed-output construction,
γ_equiv ≡ 1.0 for EVERY S > 1. The four published studies therefore change
α (headcount consolidation), NOT γ (output per displaced FTE). The paradox
claim is strengthened by EMPIRICAL α being large, not by γ being small.

Author: Virgil Tornoreanu
Date: 2026-12-03 (Week 4 Day 1 hotfix)
License: MIT
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal, Optional


# ============================================================================
# Published empirical studies: task speedups from randomized experiments
# ============================================================================


@dataclass(frozen=True)
class TaskStudy:
    """An empirical AI-assistance randomized experiment."""

    name: str
    year: int
    citation: str
    task_domain: str
    t_proportion_saved: float          # fraction of task time saved (empirical)
    speedup_factor: float              # 1/(1-t) — task-level speedup FACTOR (≥1.0)
    quality_effect: str                # "retained", "improved", "degraded"
    n_subjects: int
    doi: str

    @property
    def speedup_S_max(self) -> float:
        """Task-level speedup FACTOR S_max = 1/(1-t) ≥ 1.0 (total output level)."""
        return 1.0 / (1 - self.t_proportion_saved)

    # Legacy alias during migration; returns INCREMENTAL uplift (level - 1).
    # DO NOT compare directly against model γ (which is a total level).
    @property
    def gamma_max_task(self) -> float:
        """DEPRECATED: incremental uplift t/(1-t) = S_max − 1.
        Use speedup_S_max for level comparisons; use gamma_bound() for macro γ."""
        return self.t_proportion_saved / (1 - self.t_proportion_saved)


# Primary empirical anchors (published, peer-reviewed experimental studies)

NOY_ZHANG_2023 = TaskStudy(
    name="Noy-Zhang 2023",
    year=2023,
    citation="Noy, S. & Zhang, W. (2023). Science 381(6654), 187–192.",
    task_domain="Professional writing (college-educated)",
    t_proportion_saved=0.40,           # 40% time saving
    speedup_factor=1.67,
    quality_effect="improved",         # mean grader score +0.45 on 7-pt scale
    n_subjects=453,
    doi="10.1126/science.adh2586",
)

PENG_2023 = TaskStudy(
    name="Peng 2023 (Copilot)",
    year=2023,
    citation="Peng, S., Kalliamvakou, E., Cihon, P. & Demirer, M. (2023). The Impact of AI on Developer Productivity. arXiv:2302.06590",
    task_domain="Software engineering (HTTP server implementation)",
    t_proportion_saved=0.558,          # 55.8% time saving
    speedup_factor=2.26,
    quality_effect="retained",
    n_subjects=95,
    doi="10.48550/arXiv.2302.06590",
)

DELL_ACQUA_2026 = TaskStudy(
    name="Dell'Acqua et al. 2026 (BCG)",
    year=2026,
    citation="Dell'Acqua, F. et al. (2026). Navigating the Jagged Technological Frontier. Organization Science, published 2026.",
    task_domain="Management consulting (BCG consultants, within + outside AI frontier)",
    t_proportion_saved=0.251,          # 25.1% faster on within-frontier tasks
    speedup_factor=1.335,
    quality_effect="mixed_jagged_frontier",  # +40% within frontier; -19 pp accuracy outside
    n_subjects=758,
    doi="10.1287/orsc.2025.21838",
)

# Legacy alias during migration
DELL_ACQUA_2023 = DELL_ACQUA_2026

CUI_2025 = TaskStudy(
    name="Cui et al. 2025 (Microsoft)",
    year=2025,
    citation="Cui, Z. K., Demirer, M., Jaffe, S. et al. (2025). The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers. Management Science.",
    task_domain="Software engineering (3 field experiments, 4,867 developers)",
    t_proportion_saved=0.206,          # kept for aliasing; prefer completed-tasks uplift below
    speedup_factor=1.2608,              # 26.08% more completed tasks (SE 10.3 pp)
    quality_effect="retained",
    n_subjects=4867,
    doi="10.1287/mnsc.2025.00535",
)

# Legacy alias during migration
CUI_2024 = CUI_2025

PUBLISHED_STUDIES = [NOY_ZHANG_2023, PENG_2023, DELL_ACQUA_2023, CUI_2024]


# ============================================================================
# Bridge functions
# ============================================================================


@dataclass(frozen=True)
class RealizationScaling:
    """
    Four multiplicative scaling factors that bridge task-level augmentation
    upper bounds to realized macro γ.

    gamma_realized = exposure · quality · deployment · adoption_share · gamma_max_task
    """

    exposure_share: float = 0.50       # Fraction of worker's time on AI-automatable tasks
    quality_retention: float = 0.90    # Output quality after AI assistance (vs no-AI)
    deployment_realization: float = 0.60  # Fraction of theoretical speedup realized in practice
    adoption_depth: float = 1.00       # Fraction of workflow actually using AI

    def __post_init__(self):
        for name, v in [
            ("exposure_share", self.exposure_share),
            ("quality_retention", self.quality_retention),
            ("deployment_realization", self.deployment_realization),
            ("adoption_depth", self.adoption_depth),
        ]:
            if not 0.0 <= v <= 1.0:
                raise ValueError(f"{name} must be in [0,1], got {v}")

    @property
    def psi(self) -> float:
        """Composite scaling factor."""
        return (self.exposure_share * self.quality_retention
                * self.deployment_realization * self.adoption_depth)


def gamma_bound(
    study: TaskStudy,
    scaling: RealizationScaling,
    channel: Literal["replacement", "augmentation"] = "augmentation",
    p_AI: float = 0.50,
    expand_output: bool = False,
) -> dict:
    """
    Map empirical task speedup to macro model parameters via two explicit channels.

    Channel A (replacement):
        Pure autonomous FTE substitution at quality-adjusted output parity.
        γ = quality_retention · 1.0 ≤ 1.0, profitable iff γ ≥ p_AI.
        Note: Task experiments do NOT identify autonomous replacement — they
        measure assisted human performance.

    Channel B (augmentation):
        Human+AI speedup S = 1 + ψ·t/(1-t). Under constant demand, headcount
        consolidation α_implied = 1 - 1/S. Under fixed-output assumption,
        γ_equiv = 1.0 for every S > 1 (ChatGPT MoE 005 R2 proof).
        If expand_output = True, γ_equiv = S (demand expansion scenario).

    Returns dict with keys: channel, gamma, speedup_S, alpha_implied, profitable.
    """
    t = study.t_proportion_saved
    uplift = scaling.psi * (study.speedup_S_max - 1.0)  # ψ · t/(1-t)

    if channel not in ("replacement", "augmentation"):
        raise ValueError(f"channel must be 'replacement' or 'augmentation', got {channel!r}")

    if channel == "replacement":
        gamma_val = scaling.quality_retention * 1.0
        return {
            "channel": "replacement",
            "gamma": round(gamma_val, 4),
            "speedup_S": None,
            "alpha_implied": None,
            "profitable": gamma_val >= p_AI,
        }

    # Channel B: augmentation
    S = 1.0 + uplift
    if S <= 1.0:
        return {
            "channel": "augmentation",
            "gamma": None,
            "speedup_S": round(S, 4),
            "alpha_implied": 0.0,
            "profitable": False,
        }
    alpha_imp = 1.0 - (1.0 / S)
    gamma_eq = S if expand_output else 1.0
    return {
        "channel": "augmentation",
        "gamma": round(gamma_eq, 4),
        "speedup_S": round(S, 4),
        "alpha_implied": round(alpha_imp, 4),
        "profitable": gamma_eq >= p_AI,
    }


def gamma_hulten_aggregate(task_speedups_shares: list[tuple[float, float]]) -> float:
    """
    Hulten aggregation: γ_agg = Σ_i (share_i · t_i / (1 - t_i))
    where task_speedups_shares is a list of (t_proportion_saved, share) tuples.
    Weights should sum to 1.
    """
    total = sum(s for (_, s) in task_speedups_shares)
    if not 0.99 <= total <= 1.01:
        raise ValueError(f"Task shares must sum to 1 (got {total:.4f})")
    return sum(share * t / (1 - t) for (t, share) in task_speedups_shares if t < 1.0)


# ============================================================================
# Baseline realization scalings for 3 scenarios
# ============================================================================


OPTIMISTIC_REALIZATION = RealizationScaling(
    exposure_share=0.70, quality_retention=0.95,
    deployment_realization=0.80, adoption_depth=1.00,
)  # ψ = 0.532

CENTRAL_REALIZATION = RealizationScaling(
    exposure_share=0.50, quality_retention=0.90,
    deployment_realization=0.60, adoption_depth=1.00,
)  # ψ = 0.270

PESSIMISTIC_REALIZATION = RealizationScaling(
    exposure_share=0.30, quality_retention=0.85,
    deployment_realization=0.50, adoption_depth=0.80,
)  # ψ = 0.102


SCENARIOS = {
    "optimistic": OPTIMISTIC_REALIZATION,
    "central": CENTRAL_REALIZATION,
    "pessimistic": PESSIMISTIC_REALIZATION,
}


# ============================================================================
# Summary table for ROKE Table 1
# ============================================================================


def build_empirical_table() -> dict:
    """
    Produce the two-channel bridge table for derivation.md / brief.

    For each study, report:
      - Task-level speedup factor S_max = 1/(1-t)
      - Channel A (replacement): γ = q·1.0 at three quality levels
      - Channel B (augmentation): α_implied at three ψ scalings, γ_equiv = 1.0 fixed-output
    """
    rows = []
    for study in PUBLISHED_STUDIES:
        row = {
            "study": study.name,
            "domain": study.task_domain,
            "t_empirical": round(study.t_proportion_saved, 3),
            "speedup_S_max": round(study.speedup_S_max, 3),
            "quality": study.quality_effect,
            # Channel B (augmentation, fixed output): γ_equiv = 1.0 (ChatGPT MoE 005 proof)
            "alpha_implied_optimistic": gamma_bound(
                study, OPTIMISTIC_REALIZATION, channel="augmentation")["alpha_implied"],
            "alpha_implied_central": gamma_bound(
                study, CENTRAL_REALIZATION, channel="augmentation")["alpha_implied"],
            "alpha_implied_pessimistic": gamma_bound(
                study, PESSIMISTIC_REALIZATION, channel="augmentation")["alpha_implied"],
            # Channel A (replacement, quality-adjusted): γ = q · 1.0
            "gamma_replacement_q90": gamma_bound(
                study,
                RealizationScaling(exposure_share=1.0, quality_retention=0.90,
                                   deployment_realization=1.0, adoption_depth=1.0),
                channel="replacement")["gamma"],
            "doi": study.doi,
        }
        rows.append(row)
    return {
        "table_title": (
            "Empirical bridge (two-channel per MoE 005): published task speedups "
            "mapped to macro model parameters via Acemoglu (2025) Hulten-style "
            "task-cost aggregation"
        ),
        "channel_A_replacement": {
            "description": "γ = q·1.0 (quality-adjusted autonomous substitution); "
                           "profitable iff γ ≥ p_AI. Task experiments do NOT identify this."
        },
        "channel_B_augmentation": {
            "description": "Human+AI speedup S = 1 + ψ·t/(1-t); under fixed-output "
                           "assumption α_implied = 1 - 1/S and γ_equiv ≡ 1.0 "
                           "(ChatGPT MoE 005 R2 proof). Empirical studies change α, not γ."
        },
        "realization_scalings": {
            "optimistic_psi": round(OPTIMISTIC_REALIZATION.psi, 3),
            "central_psi": round(CENTRAL_REALIZATION.psi, 3),
            "pessimistic_psi": round(PESSIMISTIC_REALIZATION.psi, 3),
        },
        "rows": rows,
        "interpretation": (
            "The four published studies (Noy-Zhang 2023, Peng 2023, Dell'Acqua 2026, "
            "Cui 2026) directly measure augmented task-level effects and are naturally "
            "mapped to Channel B (α_implied up to 0.40 at Peng optimistic realization). Under "
            "fixed-output consolidation, γ_equiv = 1.0 for every S > 1 — so the "
            "paradox claim is strengthened by EMPIRICAL α being large, not by γ "
            "being small. Channel A (autonomous replacement) requires separate "
            "field evidence on displacement + output + cost; the task experiments "
            "DO NOT identify it."
        ),
    }


def _print_table():
    import json
    print(json.dumps(build_empirical_table(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    _print_table()
