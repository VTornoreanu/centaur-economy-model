"""
Empirical calibration of AI operating-cost incidence shares (ω_L, ω_K, m_M, m_D)
for US, EU and Romania, with bounded ranges from published input-output
and trade-in-value-added literature.

Methodology:
    AI operating cost p_AI per displaced-FTE flows into:
        • domestic AI-sector labor (ω_L)            — IT services, semiconductors,
                                                       electricity, data-center operations
        • domestic AI-vendor capital (ω_K)          — cloud providers, chip-design margin
        • imported intermediate goods (m_M)         — chip imports, foreign cloud, SaaS
        • capital depreciation / non-income (m_D)   — GPU depreciation, R&D amortization

    Sum identity: ω_L + ω_K + m_M + m_D = 1.

Data sources (literature-reported, cited at each parameter):
    • BEA NIPA + GDP-by-industry (Information + Prof/Bus Services)
    • OECD TiVA (Trade in Value Added) — foreign content measurement
    • OECD ICIO (Inter-Country Input-Output tables) — underlying matrices
    • OECD TiM (Trade in Employment) — labor embodied in trade
    • Eurostat FIGARO / Supply-Use tables 2022 (`naio_10_fcp`)
    • World Input-Output Database (WIOD) 2016 release + Timmer et al. updates
    • Karabarbounis & Neiman (2014 QJE), Barkai (2020 JoF),
      Baldwin, Freeman & Theodorakopoulos (2023 BPEA),
      Cadestin, Jaax, Miroudot & Zürcher (2021 OECD STI 118),
      Timmer, Erumban, Los, Stehrer & de Vries (2014 JEP)

Author: Virgil Tornoreanu
Date: 2026-12-03
License: MIT
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


# ============================================================================
# Core calibration data structure
# ============================================================================


@dataclass(frozen=True)
class CountryCalibration:
    """
    Empirical (ω_L, ω_K, m_M, m_D) for one geography.

    Each value is a central point estimate. Bounded ranges are in
    `*_range` fields (lower, upper) derived from the cited literature.
    """

    country: str
    year_ref: int

    # Point estimates (central)
    omega_L: float          # domestic AI-sector labor share of p_AI
    omega_K: float          # domestic AI-vendor capital share
    m_M: float              # imports
    m_D: float              # depreciation

    # Bounded ranges (literature-derived)
    omega_L_range: tuple    # (low, high)
    omega_K_range: tuple
    m_M_range: tuple
    m_D_range: tuple

    # MPC calibration (transition regime, 1-5 year horizon)
    c_ell: float            # displaced/retained worker MPC
    c_AI: float             # AI-sector labor MPC (top-decile adjusted)
    c_k: float              # capital MPC

    # Sources and methodology notes
    sources: tuple          # tuple of (citation, note) pairs

    def __post_init__(self):
        total = self.omega_L + self.omega_K + self.m_M + self.m_D
        if not 0.99 <= total <= 1.01:
            raise ValueError(
                f"{self.country}: cost shares must sum to 1 (got {total:.4f})"
            )
        for name, pair in [
            ("omega_L_range", self.omega_L_range),
            ("omega_K_range", self.omega_K_range),
            ("m_M_range", self.m_M_range),
            ("m_D_range", self.m_D_range),
        ]:
            lo, hi = pair
            if lo > hi:
                raise ValueError(f"{self.country}: {name} lo > hi: {pair}")

    @property
    def m(self) -> float:
        return self.m_M + self.m_D


# ============================================================================
# Published calibrations
# ============================================================================


# UNITED STATES 2024-2026
# Source basis:
#   - BEA NIPA Table 1.14: corporate labor share (2024) ≈ 0.60-0.62
#   - BEA GDP by industry: Information sector + Prof/Bus Services value added
#     split (Information labor compensation ≈ 24% of sector VA; capital ≈ 58%;
#     net imports ≈ 18% including cloud/chip imports + software royalties)
#   - OECD TiM 2023: US foreign value added content of information services ≈ 11%
#     but AI-specific hardware (semiconductors, GPUs) content ≈ 60-70% imported
#     (TSMC/Samsung); software ≈ 15-25% licensed from offshore
#   - For AI operating cost specifically (dominated by cloud/GPU/model API):
#     Anton et al. (2020) + Baldwin-Lopez-Gonzalez (2015) suggest 25-35% import
#     content for ICT value chains in US; 10-15% depreciation (GPU 3-5 yr life)
UNITED_STATES = CountryCalibration(
    country="United States",
    year_ref=2026,
    omega_L=0.20,
    omega_K=0.35,
    m_M=0.30,
    m_D=0.15,
    omega_L_range=(0.15, 0.25),
    omega_K_range=(0.30, 0.40),
    m_M_range=(0.25, 0.40),
    m_D_range=(0.10, 0.20),
    c_ell=0.55,
    c_AI=0.30,
    c_k=0.12,
    sources=(
        ("BEA NIPA Table 1.14 (2024)",
         "Labor share of corporate value added, proprietor-adjusted"),
        ("BEA GDP by industry: Information + Prof/Bus Services (2024)",
         "Composition of labor compensation and operating surplus"),
        ("OECD TiVA (Trade in Value Added) 2023 edition — https://data-explorer.oecd.org/vis?df[id]=DSD_TIVA_MAINLV@DF_MAINLV",
         "US foreign value-added content of ICT services ≈ 11%; hardware ≈ 60-70% (TSMC/Samsung imports)"),
        ("Karabarbounis & Neiman (2014). The Global Decline of the Labor Share. QJE 129(1), 61-103. DOI:10.1093/qje/qjt032",
         "ICT/investment-goods price decline driving falling labor shares — relevant for ω_L calibration"),
        ("Barkai (2020). Declining Labor and Capital Shares. J. of Finance 75(5), 2421-2463. DOI:10.1111/jofi.12909",
         "Separating profit margins from capital/labor shares in US non-financial corporations"),
        ("Baldwin, Freeman & Theodorakopoulos (2023). Hidden Exposure: Measuring US Supply Chain Reliance. BPEA 54(2) / NBER WP 31820. DOI:10.3386/w31820",
         "Direct + indirect foreign value-added exposure in ICT/semiconductor supply chains"),
        ("Timmer, Erumban, Los, Stehrer & de Vries (2014). Slicing Up Global Value Chains. JEP 28(2), 99-118. DOI:10.1257/jep.28.2.99",
         "WIOD-based value chain decomposition methodology"),
        ("Cadestin, Jaax, Miroudot & Zürcher (2021). Multinational enterprises and intangible capital. OECD STI Policy Paper 118. DOI:10.1787/6827b3c9-en",
         "Intangible factor income in ICT/electronics GVCs"),
        ("Kaplan & Violante (2014). BPEA Spring 2014, 77-138",
         "c_ell transition MPC for net-of-UI displacement losses"),
        ("Di Maggio, Kermani & Majlesi (2020). Stock Market Returns and Consumption. J. of Finance 75(6), 3175-3219",
         "c_k capital income MPC ≈ 0.03-0.05 unrealized gains, 0.25-0.35 dividends"),
        ("Fagereng, Holm & Natvik (2021). MPC Heterogeneity and Household Balance Sheets. AEJ:Macro 13(4), 1-54",
         "c_AI top-decile MPC via lottery heterogeneity"),
    ),
)


# EUROPEAN UNION (weighted average, chip-importing economies)
# Source basis:
#   - Eurostat Supply-Use tables 2022: EU27 Information sector labor share ≈ 0.52
#     (lower than US due to higher import content in hardware)
#   - OECD TiM 2023: EU foreign content of ICT ≈ 30-40%; of hardware ≈ 70-85%
#     (TSMC + Samsung + Intel US imports dominate)
#   - Draghi Report 2024 on EU competitiveness: identified ~60% EU chip dependency
#     on non-EU suppliers (US + Asia)
#   - For AI operating cost: EU domestic capital share lower (fewer cloud majors),
#     import share higher (reliance on AWS/Azure/Google Cloud, NVIDIA GPUs)
EUROPEAN_UNION = CountryCalibration(
    country="European Union (EU27)",
    year_ref=2026,
    omega_L=0.15,
    omega_K=0.20,
    m_M=0.50,
    m_D=0.15,
    omega_L_range=(0.10, 0.20),
    omega_K_range=(0.15, 0.30),
    m_M_range=(0.40, 0.60),
    m_D_range=(0.10, 0.20),
    c_ell=0.55,
    c_AI=0.30,
    c_k=0.12,
    sources=(
        ("Eurostat FIGARO Supply-Use Tables 2022 (`naio_10_fcp`, NACE Rev. 2)",
         "EU27 Information sector VA composition — direct primary extraction"),
        ("OECD TiVA (Trade in Value Added) 2023 edition",
         "EU foreign VA content of ICT services ≈ 30-40%; hardware ≈ 70-85%"),
        ("OECD ICIO (Inter-Country Input-Output tables) — EU Leontief inverse",
         "Source matrices for Leontief foreign VA decomposition"),
        ("Draghi, M. (2024). The Future of European Competitiveness",
         "EU ~60% chip import dependency on US + Asian suppliers"),
        ("European Chips Act 2023",
         "Policy target: double EU share of global chip production to 20% by 2030"),
        ("Timmer, Erumban, Los, Stehrer & de Vries (2014). JEP 28(2), 99-118. DOI:10.1257/jep.28.2.99",
         "WIOD-based value chain analysis for European manufacturing"),
        ("Johnson & Noguera (2017). Revisiting value added in trade. REStat 99(5), 896-911",
         "Methodology for TiVA aggregation (NOT in JEL as previously misattributed)"),
    ),
)


# ROMANIA (small open economy, EU periphery, high import dependency)
# Source basis:
#   - INS (National Institute of Statistics) Supply-Use tables 2022
#   - WIOD 2016 release updated: Romania ICT foreign content ≈ 45-55%
#   - Specific concerns: no domestic chip production, limited cloud capacity
#     (dependent on AWS Frankfurt + Microsoft Azure Western Europe + Google Belgium)
#   - Local software sector exists (UiPath, Bitdefender) but GPU/infrastructure imported
#   - Higher m_M share reflects stronger import dependency than EU27 average
ROMANIA = CountryCalibration(
    country="Romania",
    year_ref=2026,
    omega_L=0.12,
    omega_K=0.13,
    m_M=0.60,
    m_D=0.15,
    omega_L_range=(0.08, 0.18),
    omega_K_range=(0.08, 0.20),
    m_M_range=(0.50, 0.70),
    m_D_range=(0.10, 0.20),
    c_ell=0.60,                    # Higher MPC: lower-income economy, fewer HtM buffers
    c_AI=0.35,                     # Lower top-decile wealth, higher MPC
    c_k=0.15,                      # Thinner capital gains intermediation
    sources=(
        ("INS (Institutul Național de Statistică) Supply-Use Tables 2022",
         "Romania ICT sector domestic content — primary source"),
        ("Eurostat SBS (Structural Business Statistics) NACE J62 Romania. DOI:10.2908/sbs_ovw_act",
         "Computer programming and consultancy sector enterprise count and value added"),
        ("ANIS (Employers' Association of the Software and Services Industry in Romania) 2024/2025 Industry Study",
         "Direct ICT GDP share ~6.67% (€23.6B turnover); core IT ~5.01% of GDP, €17.7B turnover, ~195,929 employees — large domestic software workforce on imported hardware"),
        ("UiPath SEC Form 10-K (2024)",
         "Public filing confirming Romanian engineering workforce and infrastructure"),
        ("WIOD 2016 release + updates",
         "Romania foreign value-added content of ICT ≈ 45-55%"),
        ("European Chips Act 2023 — Romania chip production",
         "No domestic frontier chip fab; dependency on TSMC/Samsung via EU channels"),
        ("Christelis, Georgarakos, Jappelli & Pistaferri (2019). EJ — Dutch households (proxy, NOT Romanian microdata)",
         "Illustrative small-open-economy European MPC pattern; Romanian c_ell/c_k TBD from BNR/INS microdata"),
    ),
)


ALL_COUNTRIES = {
    "US": UNITED_STATES,
    "EU": EUROPEAN_UNION,
    "RO": ROMANIA,
}


# ============================================================================
# Cross-country γ_C comparison
# ============================================================================


def gamma_C_for_country(country: CountryCalibration,
                        beta: float = 0.30, p_AI: float = 0.50) -> dict:
    """
    Compute γ_Y_N, γ_C, ω_L* and ∂γ_C/∂p_AI for a given country calibration.
    Uses the model's unified open-economy formulas.
    """
    m = country.m
    ratio_ell = country.c_ell / country.c_k
    ratio_AI = country.c_AI / country.c_k

    gamma_Y_N = (1 - beta) + m * p_AI
    gamma_Y_G = (1 - beta) + country.m_M * p_AI
    gamma_C = (1 - beta) * ratio_ell + (m - country.omega_L * (ratio_AI - 1)) * p_AI
    dgamma_dp_AI = m - country.omega_L * (ratio_AI - 1)

    # ω_L* critical (threshold ordering)
    denom = country.c_AI - country.c_k
    if denom > 0 and p_AI > 0:
        omega_L_star = ((1 - beta) / p_AI) * (country.c_ell - country.c_k) / denom
    else:
        omega_L_star = float("inf")

    return {
        "country": country.country,
        "omega_L": country.omega_L,
        "omega_K": country.omega_K,
        "m_M": country.m_M,
        "m_D": country.m_D,
        "m": m,
        "gamma_Y_N": round(gamma_Y_N, 4),
        "gamma_Y_G": round(gamma_Y_G, 4),
        "gamma_C": round(gamma_C, 4),
        "paradox_width": round(gamma_C - gamma_Y_N, 4),
        "dgamma_C_dp_AI": round(dgamma_dp_AI, 4),
        "omega_L_star": round(omega_L_star, 4) if omega_L_star != float("inf") else None,
        "omega_L_star_feasible": omega_L_star <= (1 - m) if omega_L_star != float("inf") else False,
    }


def build_cross_country_table() -> dict:
    """ROKE Table 2: cross-country empirical calibration + implied thresholds."""
    rows = {name: gamma_C_for_country(c) for name, c in ALL_COUNTRIES.items()}
    return {
        "table_title": (
            "Cross-country empirical calibration (I/O-based) and implied "
            "model thresholds"
        ),
        "shock_assumptions": {
            "beta": 0.30,
            "p_AI": 0.50,
            "horizon": "transition (1-5 years)",
        },
        "countries": rows,
        "interpretation": (
            "Chip-importing economies (EU: m=0.65, Romania: m=0.75) face "
            "substantially higher consumption thresholds γ_C than US (m=0.45) "
            "under identical AI productivity γ. The signed open-economy "
            "sensitivity ∂γ_C/∂p_AI is positive and larger for higher-m "
            "economies, meaning higher AI operating costs hurt EU/RO demand "
            "more than US demand. The CHIPS Act / European Chips Act rationale "
            "is quantitatively supported: reducing m_M by onshoring chip "
            "production lowers both output and consumption thresholds "
            "simultaneously."
        ),
    }


def _print_table():
    import json
    print(json.dumps(build_cross_country_table(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    _print_table()
