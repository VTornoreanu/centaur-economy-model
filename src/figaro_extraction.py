"""
Eurostat FIGARO + OECD ICIO / TiVA + INS Romania extraction scaffolding.

Week 4 Day 2 — prepared for UVT Economist's data pass. This module provides:
  1. A dataclass schema for I/O extraction rows that matches calibration_IO.CountryCalibration
  2. Offline placeholder values from published literature + working APIs
  3. API endpoint URLs and expected cell references for the UVT Economist to fill

HOW TO USE (UVT Economist workflow):
  1. Download FIGARO `naio_10_fcp` for 2021 or 2022 (latest release):
     https://ec.europa.eu/eurostat/web/products-datasets/-/naio_10_fcp
  2. For each country (US, EU27_2020, RO), extract the C26 (semiconductors) and
     J62 (software/computer services) columns for the Supply-Use matrix.
  3. Compute Leontief foreign VA shares via OECD ICIO (`OECD STAT → BTDiX`).
  4. Replace the placeholder dict below with real extracted values; re-run tests.

Author: Virgil Tornoreanu
Date: 2026-12-03 (Week 4 Day 2)
License: MIT
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


# ============================================================================
# Data schema
# ============================================================================


@dataclass(frozen=True)
class FIGAROExtraction:
    """
    One country's I/O-based decomposition of AI operating cost shares.

    Maps directly to CountryCalibration via:
        omega_L = labor_share_C26_J62 * domestic_content
        omega_K = (1 - labor_share_C26_J62) * domestic_content - m_D
        m_M    = foreign_VA_content_total * (1 - labor_abroad_content)
        m_D    = (CFC_C26_J62 + CFC_J63) / total_AI_operating_cost
    """

    country_code: str          # ISO 3166-1 alpha-2 or EU27_2020
    reference_year: int
    data_source: str

    # Primary extraction fields (UVT Economist fills from Eurostat/OECD)
    labor_share_C26: float            # NACE C26 labor compensation / VA
    labor_share_J62: float            # NACE J62 labor compensation / VA
    labor_share_J63: float            # NACE J63 info service activities / VA
    foreign_VA_content_C26: float     # TiVA: foreign VA share of final demand for C26
    foreign_VA_content_J62: float     # same for J62
    CFC_ratio_C26: float              # CFC / VA for C26 (depreciation intensity)
    CFC_ratio_J62: float              # CFC / VA for J62

    # Weights for AI operating cost bundle
    # (what fraction of AI p_AI goes to each NACE category)
    weight_C26: float = 0.40           # semiconductors / GPU share of AI op cost
    weight_J62: float = 0.35           # software / compute share
    weight_J63: float = 0.25           # info services / data/API share

    data_quality: str = "literature_placeholder"  # 'literature_placeholder' | 'official_extraction'

    def __post_init__(self):
        for name, v in [("labor_share_C26", self.labor_share_C26),
                        ("labor_share_J62", self.labor_share_J62),
                        ("labor_share_J63", self.labor_share_J63),
                        ("foreign_VA_content_C26", self.foreign_VA_content_C26),
                        ("foreign_VA_content_J62", self.foreign_VA_content_J62),
                        ("CFC_ratio_C26", self.CFC_ratio_C26),
                        ("CFC_ratio_J62", self.CFC_ratio_J62)]:
            if not 0.0 <= v <= 1.0:
                raise ValueError(f"{name} must be in [0,1], got {v}")
        total_weight = self.weight_C26 + self.weight_J62 + self.weight_J63
        if not 0.99 <= total_weight <= 1.01:
            raise ValueError(f"NACE weights must sum to 1: got {total_weight}")

    # J63 (data processing, hosting, cloud/API) — import+CFC priors per country
    # Per MoE 006: hardcoding J63 foreign_VA=0, CFC=0 flipped Prop 3 sign for US/EU27.
    # Literature priors (Baldwin-Freeman-Theodorakopoulos 2023, Cadestin et al. 2021):
    foreign_VA_content_J63: float = 0.25    # US default; EU27 ~0.55, RO ~0.70
    CFC_ratio_J63: float = 0.18             # GPU + server depreciation

    def derive_omega_shares(self) -> dict:
        """
        Compute (omega_L, omega_K, m_M, m_D) from FIGARO/TiVA extraction.

        Formulas (schematic — UVT Economist to refine with full Leontief inverse):
          omega_L = Σ_i w_i · labor_share_i · (1 - foreign_VA_i) · (1 - CFC_ratio_i)
          omega_K = Σ_i w_i · (1 - labor_share_i) · (1 - foreign_VA_i) · (1 - CFC_ratio_i)
          m_M    = Σ_i w_i · foreign_VA_i
          m_D    = Σ_i w_i · (1 - foreign_VA_i) · CFC_ratio_i

        FIXED per MoE 006: J63 now uses literature-bounded foreign_VA + CFC priors
        (was hardcoded to 0.0, 0.0 → flipped Prop 3 sign for US & EU27).
        """
        # Compute per NACE category
        comps = [
            (self.weight_C26, self.labor_share_C26,
             self.foreign_VA_content_C26, self.CFC_ratio_C26),
            (self.weight_J62, self.labor_share_J62,
             self.foreign_VA_content_J62, self.CFC_ratio_J62),
            (self.weight_J63, self.labor_share_J63,
             self.foreign_VA_content_J63, self.CFC_ratio_J63),
        ]
        omega_L = sum(w * ls * (1 - fv) * (1 - cfc) for w, ls, fv, cfc in comps)
        omega_K = sum(w * (1 - ls) * (1 - fv) * (1 - cfc) for w, ls, fv, cfc in comps)
        m_M = sum(w * fv for w, _, fv, _ in comps)
        m_D = sum(w * (1 - fv) * cfc for w, _, fv, cfc in comps)
        # Normalize to ensure sum = 1 (handles rounding)
        total = omega_L + omega_K + m_M + m_D
        if total <= 0:
            raise ValueError("Degenerate decomposition")
        return {
            "omega_L": round(omega_L / total, 4),
            "omega_K": round(omega_K / total, 4),
            "m_M": round(m_M / total, 4),
            "m_D": round(m_D / total, 4),
            "sum_raw": round(total, 6),
            "data_quality": self.data_quality,
        }


# ============================================================================
# Placeholder values (literature-informed, pre-UVT extraction)
# ============================================================================


# UNITED STATES — BEA GDP by industry + OECD TiVA 2023
#   C26 labor share ≈ 0.42 (NIPA 1.14 for Durable Goods / Computer & electronic products)
#   J62 labor share ≈ 0.62 (Information sector, software publishers subset)
#   J63 labor share ≈ 0.58 (Data processing / internet publishing)
#   Foreign VA content C26 ≈ 0.55 (heavy TSMC/Samsung inflow)
#   Foreign VA content J62 ≈ 0.12 (largely domestic SaaS)
#   CFC ratio C26 ≈ 0.18 (fast GPU depreciation)
#   CFC ratio J62 ≈ 0.08 (slower software amortization)
US_PLACEHOLDER = FIGAROExtraction(
    country_code="US", reference_year=2022,
    data_source="BEA GDP-by-industry + OECD TiVA 2023 (SCENARIO_SCAFFOLD_PRE_UVT_EXTRACTION)",
    labor_share_C26=0.42, labor_share_J62=0.62, labor_share_J63=0.58,
    foreign_VA_content_C26=0.55, foreign_VA_content_J62=0.12,
    foreign_VA_content_J63=0.25,   # US cloud infrastructure largely domestic
    CFC_ratio_C26=0.18, CFC_ratio_J62=0.08, CFC_ratio_J63=0.18,
    weight_C26=0.40, weight_J62=0.35, weight_J63=0.25,
    data_quality="SCENARIO_SCAFFOLD_PRE_UVT_EXTRACTION",
)


# EU27 — Eurostat FIGARO 2022 + OECD TiVA
#   C26 labor share ≈ 0.48 (higher labor intensity in EU)
#   J62 labor share ≈ 0.58
#   J63 labor share ≈ 0.52
#   Foreign VA content C26 ≈ 0.72 (very high chip import dependency)
#   Foreign VA content J62 ≈ 0.28 (mixed, dependent on US cloud)
#   CFC ratio C26 ≈ 0.20
#   CFC ratio J62 ≈ 0.08
EU27_PLACEHOLDER = FIGAROExtraction(
    country_code="EU27", reference_year=2022,
    data_source="Eurostat FIGARO naio_10_fcp 2022 + OECD TiVA 2023 (SCENARIO_SCAFFOLD_PRE_UVT_EXTRACTION)",
    labor_share_C26=0.48, labor_share_J62=0.58, labor_share_J63=0.52,
    foreign_VA_content_C26=0.72, foreign_VA_content_J62=0.28,
    foreign_VA_content_J63=0.55,   # EU heavily dependent on US cloud (AWS, Azure, GCP)
    CFC_ratio_C26=0.20, CFC_ratio_J62=0.08, CFC_ratio_J63=0.18,
    weight_C26=0.40, weight_J62=0.35, weight_J63=0.25,
    data_quality="SCENARIO_SCAFFOLD_PRE_UVT_EXTRACTION",
)


# ROMANIA — INS 2022 Supply-Use + ANIS 2024 Industry Study
#   C26 labor share ≈ 0.52 (small domestic electronics, labor-intensive)
#   J62 labor share ≈ 0.68 (ANIS: labor-dominated software services)
#   J63 labor share ≈ 0.55
#   Foreign VA content C26 ≈ 0.80 (almost full chip import)
#   Foreign VA content J62 ≈ 0.42 (dependent on EU cloud)
#   CFC ratio lower (less GPU infrastructure)
RO_PLACEHOLDER = FIGAROExtraction(
    country_code="RO", reference_year=2022,
    data_source="INS Supply-Use 2022 + ANIS 2024 + Eurostat FIGARO (SCENARIO_SCAFFOLD_PRE_UVT_EXTRACTION)",
    labor_share_C26=0.52, labor_share_J62=0.68, labor_share_J63=0.55,
    foreign_VA_content_C26=0.80, foreign_VA_content_J62=0.42,
    foreign_VA_content_J63=0.70,   # Romania largely dependent on EU + US cloud
    CFC_ratio_C26=0.15, CFC_ratio_J62=0.05, CFC_ratio_J63=0.18,
    weight_C26=0.40, weight_J62=0.35, weight_J63=0.25,
    data_quality="SCENARIO_SCAFFOLD_PRE_UVT_EXTRACTION",
)


ALL_PLACEHOLDERS = {
    "US": US_PLACEHOLDER,
    "EU27": EU27_PLACEHOLDER,
    "RO": RO_PLACEHOLDER,
}


# ============================================================================
# Reconciliation with calibration_IO
# ============================================================================


def build_extraction_table() -> dict:
    """
    Build the full placeholder table with derived omega shares.

    NOTE (MoE 006 clarification): The derived ω_L, ω_K, m_M, m_D from aggregated
    NACE C26/J62/J63 labor+foreign-VA shares differ from the Table 1 macro model
    parameters by construction (NACE sector-level vs macro AI-cost-bundle
    weighted). This is a SCAFFOLD for the UVT Economist's extraction. The
    canonical model baseline (US m=0.45) remains defined by calibration_IO.py
    until real Eurostat FIGARO + OECD ICIO Leontief inverse replaces it.
    """
    rows = {}
    for code, ext in ALL_PLACEHOLDERS.items():
        row = ext.derive_omega_shares()
        row["country_code"] = code
        row["reference_year"] = ext.reference_year
        row["data_source"] = ext.data_source
        row["weight_C26_J62_J63"] = (ext.weight_C26, ext.weight_J62, ext.weight_J63)
        rows[code] = row
    return {
        "table_title": (
            "I/O-derived AI cost incidence shares (placeholder, pre-UVT extraction)"
        ),
        "methodology": (
            "omega_L + omega_K + m_M + m_D = 1, computed from NACE C26 (semiconductors), "
            "J62 (software), J63 (info services) labor shares, foreign VA content "
            "(OECD TiVA), and CFC ratios (national accounts). AI operating cost bundle "
            "weights: C26 40%, J62 35%, J63 25%."
        ),
        "status": "PLACEHOLDER — awaiting UVT Economist extraction from FIGARO/TiVA/INS",
        "countries": rows,
    }


def _print():
    import json
    print(json.dumps(build_extraction_table(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    _print()
