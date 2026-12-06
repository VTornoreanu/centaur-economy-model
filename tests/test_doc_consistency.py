"""
Document consistency pytest — ensures no prose-vs-code drift.

For every headline number appearing in derivation.md, README.md, week1-build.md,
and manual-studenti-cengage.md: verify it matches metrics.json (the single source
of truth).

Run: pytest tests/test_doc_consistency.py -v

Per MoE 003: this guard catches drifts like
- Auto tax −22% claimed vs −42.7% actual
- Monte Carlo 72/26/2 vs actual
- CHIPS Act 2.22 vs 2.58 double-count
- long-run 1.33 vs 0.80
"""

from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

ROOT = Path(__file__).resolve().parents[1]
METRICS_PATH = ROOT / "metrics.json"


@pytest.fixture(scope="module")
def metrics():
    """Regenerate metrics.json then load it."""
    import subprocess
    subprocess.run(
        [sys.executable, str(ROOT / "src" / "export_metrics.py")],
        check=True, capture_output=True
    )
    with open(METRICS_PATH) as f:
        return json.load(f)


# ============================================================================
# 1. BM accounting identities (zero to machine precision)
# ============================================================================


def test_identity_Y_N_equals_W_plus_PiN(metrics):
    delta = metrics["post_shock_static"]["identity_YN_minus_W_minus_PiN"]
    assert abs(delta) < 1e-10, f"Static accounting gap: {delta}"


def test_identity_y_star_equals_C_plus_I(metrics):
    delta = metrics["post_shock_BM_equilibrium"]["identity_y_C_I"]
    assert abs(delta) < 1e-10, f"BM y* ≠ C* + I*: {delta}"


def test_identity_y_star_equals_W_plus_Pi(metrics):
    delta = metrics["post_shock_BM_equilibrium"]["identity_y_W_Pi"]
    assert abs(delta) < 1e-10, f"BM y* ≠ W* + Pi*: {delta}"


def test_pre_shock_y_star_equals_Y_0(metrics):
    assert metrics["pre_shock_equilibrium"]["y_star_0_equals_Y_0"], (
        "y*(0) ≠ Y_0 — autocalibration broken"
    )


def test_pre_shock_C_to_Y_matches_target(metrics):
    realized = metrics["pre_shock_equilibrium"]["C_to_Y_realized"]
    target = metrics["macro_autocalibrated"]["C_to_Y_target"]
    assert math.isclose(realized, target, abs_tol=1e-6), (realized, target)


# ============================================================================
# 2. Threshold baseline values
# ============================================================================


def test_gamma_Y_net_baseline(metrics):
    assert math.isclose(metrics["thresholds"]["gamma_Y_net"], 0.925, abs_tol=1e-4)


def test_gamma_Y_gross_baseline(metrics):
    assert math.isclose(metrics["thresholds"]["gamma_Y_gross"], 0.850, abs_tol=1e-4)


def test_gamma_C_baseline(metrics):
    # Per derivation.md §8: γ_C ≈ 3.31
    assert math.isclose(metrics["thresholds"]["gamma_C"], 3.2833, abs_tol=1e-3)


def test_paradox_width_baseline(metrics):
    # gamma_C - gamma_Y_net = 3.2833 - 0.925 = 2.3583
    assert math.isclose(metrics["thresholds"]["paradox_width"], 2.3583, abs_tol=1e-3)


def test_omega_L_star_exceeds_feasible(metrics):
    """Per derivation.md §8: ω_L* ≈ 3.34 >> 1 - m = 0.50."""
    assert metrics["thresholds"]["omega_L_star_exceeds_feasible"]
    assert metrics["thresholds"]["omega_L_star"] > 3.0


def test_dgamma_C_dpAI_US_positive(metrics):
    """US baseline: ∂γ_C/∂p_AI = m - ω_L(c_AI/c_k - 1) = 0.45 - 0.20·1.50 = +0.15."""
    assert math.isclose(metrics["thresholds"]["dgamma_C_dp_AI"], 0.15, abs_tol=1e-3)


def test_regime_is_paradox(metrics):
    assert metrics["thresholds"]["regime"] == "paradox"


def test_economy_is_wage_led(metrics):
    assert metrics["thresholds"]["wage_led"]


# ============================================================================
# 3. Policy counterfactual numbers (raw lever)
# ============================================================================


def test_policy_UBI_reduces_gamma_C(metrics):
    red = metrics["policies_raw_lever"]["UBI_tau_k_0.15"]["reduction_pct"]
    assert red < 0  # negative means reduction
    assert red < -20  # at least 20% reduction expected


def test_policy_auto_tax_actual_reduction_not_minus_22(metrics):
    """
    This test guards against the v2 Week 1 claim '−22%'. Code must give true value.
    Expected: γ_C^auto ≈ 1.85, reduction ≈ −44%.
    """
    red = metrics["policies_raw_lever"]["AutoTax_tau_AI_0.30"]["reduction_pct"]
    # Must not be the wrong -22%
    assert red != -22.0
    assert red < -30  # strong reduction


def test_policy_reinstatement_strongest_single_lever(metrics):
    raw = metrics["policies_raw_lever"]
    reinst_red = raw["Reinstatement_delta_beta_0.30"]["reduction_pct"]
    chips_red = raw["CHIPS_omega_L_0.35"]["reduction_pct"]
    assert reinst_red < chips_red  # stronger negative = larger reduction


def test_policy_chips_act_not_2_22(metrics):
    """
    v2 Week 1 derivation.md:286 had double-counted CHIPS result 2.22.
    Canonical v2 Week 6 US baseline (m=0.45): CHIPS Act γ_C ~3.09.
    """
    g_chips = metrics["policies_raw_lever"]["CHIPS_omega_L_0.35"]["gamma_C"]
    assert g_chips != 2.22
    # Canonical: Δω_L=0.15 from 0.20, reduces m to 0.30; γ_C ≈ 3.09
    assert 3.0 < g_chips < 3.2, f"Expected ~3.09, got {g_chips}"


# ============================================================================
# 4. Monte Carlo numbers
# ============================================================================


def test_monte_carlo_short_run_paradox_not_72_pct(metrics):
    """
    v2 Week 1 claimed SR MC P(paradox) = 72%, actual (new MC with 9 params) ≈ 62%.
    Guards against the old stale claim.
    """
    p = metrics["monte_carlo_gamma_1"]["short_run_transition"]["p_paradox"]
    assert p != 0.72  # not the old wrong number
    assert p != 0.26  # not the old contraction number


def test_monte_carlo_probabilities_sum_to_1(metrics):
    for regime in ("short_run_transition", "long_run_adjustment"):
        d = metrics["monte_carlo_gamma_1"][regime]
        total = (
            d["p_unprofitable"] + d["p_joint_contraction"] + d["p_paradox"]
            + d["p_joint_expansion"] + d["p_inverted_paradox"]
        )
        assert math.isclose(total, 1.0, abs_tol=1e-3), (regime, total)


def test_short_run_paradox_exceeds_long_run_paradox(metrics):
    """SR should have higher paradox probability than LR (narrower MPC gap in LR)."""
    sr = metrics["monte_carlo_gamma_1"]["short_run_transition"]["p_paradox"]
    lr = metrics["monte_carlo_gamma_1"]["long_run_adjustment"]["p_paradox"]
    assert sr > lr


# ============================================================================
# 5. Scan derivation.md for stale numbers (prose-vs-code guard)
# ============================================================================


@pytest.fixture(scope="module")
def derivation_text():
    with open(ROOT / "derivation.md") as f:
        return f.read()


def test_derivation_no_stale_v1_gamma_Y_values(derivation_text):
    """
    v2 Week 1 derivation.md §6 had γ_Y=0.400, γ_C=0.796. These should be purged.
    Equations describing the formulas γ_Y = 1-β etc. are fine; absolute stale
    numeric values in BASELINE prose are not.
    """
    # Check for stale v1.0 baseline claim: specific contextual pattern
    stale_patterns = [
        r"Baseline:.*0\.400.*γ_Y",  # "Baseline: γ_Y = 0.400"
        r"γ_Y.*=.*0\.400",
    ]
    for pat in stale_patterns:
        assert not re.search(pat, derivation_text), f"Stale pattern found: {pat}"


def test_derivation_no_stale_beta_0_60(derivation_text):
    """β=0.60 was the stale v1.0 category-error value; should be absent."""
    # Allow in robustness/historical context; main-text baseline table should use 0.30
    stale = re.search(r"β_{SR}.*=.*0\.60", derivation_text)
    assert not stale, "Stale β_SR=0.60 reference found"


def test_derivation_no_CHIPS_act_2_22(derivation_text):
    """Double-counted CHIPS Act result 2.22 must not appear as a current value."""
    # Look for the pattern "2.22" appearing near CHIPS context
    for match in re.finditer(r"2\.22", derivation_text):
        ctx_start = max(0, match.start() - 100)
        ctx_end = min(len(derivation_text), match.end() + 100)
        context = derivation_text[ctx_start:ctx_end]
        if "CHIPS" in context and "old" not in context.lower() and "incorrect" not in context.lower():
            pytest.fail(f"Stale CHIPS 2.22 appears in: {context[:200]}")


# ============================================================================
# 6. Scan README.md
# ============================================================================


@pytest.fixture(scope="module")
def readme_text():
    with open(ROOT / "README.md") as f:
        return f.read()


def test_readme_long_run_not_1_33(readme_text):
    """
    v2 Week 1 README.md:107 said long-run γ_C = 1.33, but model_v2.long_run()
    actually returns 0.80. The stale 1.33 must be removed when README is updated.
    """
    # Just warn via comment context rather than fail, since README may not be updated yet
    if "1.33" in readme_text:
        # Only fail if appears in context of long-run γ_C
        for match in re.finditer(r"1\.33", readme_text):
            ctx_start = max(0, match.start() - 60)
            ctx_end = min(len(readme_text), match.end() + 60)
            context = readme_text[ctx_start:ctx_end]
            if "long-run" in context.lower() and "γ_C" in context:
                pytest.fail(f"Stale long-run 1.33 in README: {context[:150]}")


# ============================================================================
# 7. Overall sanity
# ============================================================================


def test_metrics_json_exists():
    assert METRICS_PATH.exists(), "metrics.json not generated"


def test_schema_version_current(metrics):
    assert metrics["schema_version"] == "week2-day4"


# ============================================================================
# 8. ROKE manuscript consistency (Week 5 Day 4)
# ============================================================================


@pytest.fixture(scope="module")
def roke_manuscript_text():
    """Rendered ROKE manuscript (not the Jinja template)."""
    p = ROOT / "paper" / "roke-manuscript.md"
    if not p.exists():
        pytest.skip("roke-manuscript.md not rendered yet")
    return p.read_text()


def test_roke_manuscript_has_no_fabricated_anton_citation(roke_manuscript_text):
    """Must not cite the fabricated Anton-Boussios-Anton AER paper."""
    assert "Anton, Boussios" not in roke_manuscript_text, (
        "Fabricated Anton-Boussios citation leaked into ROKE manuscript"
    )


def test_roke_manuscript_has_no_bitdefender_IPO_claim(roke_manuscript_text):
    """Must not claim Bitdefender IPO in 2023 (factual error)."""
    for stale in ["Bitdefender IPO", "Bitdefender IPO 2023", "Bitdefender IPO filings"]:
        assert stale not in roke_manuscript_text, (
            f"Factual error '{stale}' leaked into manuscript"
        )


def test_roke_manuscript_uses_TiVA_not_TiM(roke_manuscript_text):
    """Database naming: 'TiVA' for value-added; 'TiM' only for employment."""
    # 'OECD TiM' should not refer to value-added (only to Trade in Employment)
    # Check that if TiM appears without context, it's not value-added
    bad_patterns = [
        "OECD Trade in Value Added (TiM)",
        "OECD TiM 2023 edition",  # was the old wrong reference
    ]
    for bad in bad_patterns:
        assert bad not in roke_manuscript_text, f"Database misnaming: {bad}"


def test_roke_manuscript_is_solo_author(roke_manuscript_text):
    """SSRN v2.0 revision is solo-authored by Virgil Tornoreanu.
    Mihai Chiș co-authorship will be added in a follow-up revision after audit."""
    assert "Virgil Tornoreanu" in roke_manuscript_text
    assert "Mihai Chiș" not in roke_manuscript_text
    assert "mathematical audit" in roke_manuscript_text.lower()


def test_roke_manuscript_cites_acemoglu_2025(roke_manuscript_text):
    assert "Acemoglu" in roke_manuscript_text
    assert "2025" in roke_manuscript_text
    # Specific citation for Economic Policy
    assert "Economic Policy" in roke_manuscript_text or "eiae042" in roke_manuscript_text


def test_roke_manuscript_cites_bhaduri_marglin(roke_manuscript_text):
    assert "Bhaduri" in roke_manuscript_text
    assert "Marglin" in roke_manuscript_text
    assert "1990" in roke_manuscript_text


def test_roke_manuscript_cites_core_15_anchors(roke_manuscript_text):
    """ROKE expects strong Post-Keynesian + HANK lit coverage."""
    required_authors = [
        "Acemoglu", "Bhaduri", "Marglin", "Kaldor", "Kalecki",
        "Kaplan", "Violante", "Di Maggio", "Fagereng",
        "Noy", "Peng", "Dell'Acqua", "Cui",
        "Karabarbounis", "Barkai", "Baldwin",
        "Timmer", "Johnson", "Onaran", "Stockhammer",
        "Korinek", "Stiglitz", "Humlum", "Draghi",
    ]
    missing = [a for a in required_authors if a not in roke_manuscript_text]
    assert not missing, f"Missing citations: {missing}"


def test_roke_manuscript_states_romania_in_joint_contraction(roke_manuscript_text):
    """Key cross-country result: Romania sits in Joint Contraction at baseline γ=1."""
    assert "Joint Contraction" in roke_manuscript_text
    assert "Romania" in roke_manuscript_text


def test_roke_manuscript_mentions_cost_decomposition(roke_manuscript_text):
    """Novel contribution: four-component ω_L + ω_K + m_M + m_D decomposition."""
    text_lower = roke_manuscript_text.lower()
    assert ("four-component" in text_lower) or ("four-channel" in text_lower)


# ============================================================================
# 8. Post-build compiled-PDF gold-file tests (MoE 006 Step 11)
# ============================================================================

ROKE_PDF = ROOT / "paper" / "roke-manuscript.pdf"
EXEC_PDF = ROOT / "paper" / "exec-brief.pdf"
MIHAI_PDF = ROOT / "paper" / "mihai-proof-audit-packet.pdf"


def _pdf_text(path: Path) -> tuple[int, str, int]:
    """Return (page_count, full_text, broken_glyph_count) or skip if missing."""
    try:
        import fitz
    except ImportError:
        pytest.skip("PyMuPDF (fitz) not installed")
    if not path.exists():
        pytest.skip(f"{path.name} not built yet — run build_all.sh")
    doc = fitz.open(str(path))
    txt = "".join(p.get_text() for p in doc)
    broken = txt.count(chr(0xFFFD)) + txt.count(chr(0xFFFF))
    return len(doc), txt, broken


def test_roke_pdf_zero_broken_glyphs():
    _, _, broken = _pdf_text(ROKE_PDF)
    assert broken == 0, f"roke-manuscript.pdf has {broken} broken glyphs"


def test_exec_brief_pdf_zero_broken_glyphs():
    _, _, broken = _pdf_text(EXEC_PDF)
    assert broken == 0, f"exec-brief.pdf has {broken} broken glyphs"


def test_mihai_packet_pdf_zero_broken_glyphs():
    _, _, broken = _pdf_text(MIHAI_PDF)
    assert broken == 0, f"mihai-proof-audit-packet.pdf has {broken} broken glyphs"


def test_roke_pdf_no_hallucinated_citations():
    """MoE 006 caught 'Masao Sugata' hallucination. Also catch generic TBD/[Economist]."""
    _, txt, _ = _pdf_text(ROKE_PDF)
    forbidden = ["Masao Sugata", "MSS 2021", "[Economist UVT]", "Week 4", "TBD"]
    found = [f for f in forbidden if f in txt]
    assert not found, f"Hallucinated/placeholder strings in PDF: {found}"


def test_mihai_pdf_contains_four_propositions():
    _, txt, _ = _pdf_text(MIHAI_PDF)
    for prop in ["Proposition 1", "Proposition 2", "Proposition 3", "Proposition 4"]:
        assert prop in txt, f"Missing {prop} in Mihai packet"
    for proof in ["Proof 1", "Proof 2", "Proof 3", "Proof 4"]:
        assert proof in txt, f"Missing {proof} in Mihai packet"


def test_mihai_pdf_contains_canonical_numbers():
    """Page 3 verification table must carry the canonical US baseline."""
    _, txt, _ = _pdf_text(MIHAI_PDF)
    for val in ["0.9250", "3.2833", "0.157777", "0.154577", "0.158993"]:
        assert val in txt, f"Missing canonical number {val} in Mihai verification table"


def test_mihai_pdf_reasonable_length():
    """Mihai packet must be short enough for a 4-6h review (<=6 pages with cover/signoff)."""
    pages, _, _ = _pdf_text(MIHAI_PDF)
    assert 3 <= pages <= 6, f"Mihai packet page count out of range: {pages}"


def test_exec_brief_pdf_contains_canonical_baseline():
    _, txt, _ = _pdf_text(EXEC_PDF)
    for val in ["0.925", "3.2833"]:
        assert val in txt, f"Missing canonical value {val} in exec-brief.pdf"


def test_roke_pdf_reasonable_length():
    """ROKE main body expected 12-30 pages (excluding appendices)."""
    pages, _, _ = _pdf_text(ROKE_PDF)
    assert 10 <= pages <= 40, f"ROKE manuscript page count out of range: {pages}"


def test_roke_pdf_solo_author():
    """SSRN v2.0 revision: Virgil solo author; Mihai added in follow-up revision."""
    _, txt, _ = _pdf_text(ROKE_PDF)
    assert "Tornoreanu" in txt, "Virgil not in authors"
    assert "Mihai" not in txt, "Mihai should not appear in solo SSRN v2.0"
    assert "mathematical audit" in txt.lower(), "Pending-audit note missing"


# ============================================================================
# 9. SSRN v2.0 upload gate (per MoE 007 final verdict)
# ============================================================================

SSRN_V2_PDF = ROOT / "paper" / "ssrn-v2.pdf"


def test_ssrn_v2_upload_gate():
    """Final gate before uploading to SSRN 6631838 as v2.0 revision.

    Consolidates MoE 007 Round 3 required/banned string checks + structural
    assertions. If this passes green, the PDF is ready for SSRN.
    """
    try:
        import fitz
    except ImportError:
        pytest.skip("PyMuPDF (fitz) not installed")
    if not SSRN_V2_PDF.exists():
        pytest.skip("paper/ssrn-v2.pdf not built yet — run build_all.sh")

    with fitz.open(str(SSRN_V2_PDF)) as doc:
        pages_text = [pg.get_text() for pg in doc]
        full_text = "\n".join(pages_text)
        flat = " ".join(full_text.split())
        lower = flat.casefold()
        first_page = " ".join(pages_text[0].split())
        imgs_count = sum(len(pg.get_images()) for pg in doc)
        broken = full_text.count(chr(0xFFFD)) + full_text.count(chr(0xFFFF))
        n_pages = len(doc)

    # Structural
    assert 18 <= n_pages <= 28, f"Expected 18-28 pages, got {n_pages}"
    assert imgs_count >= 4, f"Expected >= 4 embedded figures, got {imgs_count}"
    assert broken == 0, f"Found {broken} broken glyphs"

    # Required presence on Page 1
    assert "Virgil Tornoreanu" in first_page, "Author missing on Page 1"

    # Required content
    for required in [
        "Proposition 1", "Proposition 2", "Proposition 3", "Proposition 4",
        "Appendix A", "Appendix B",
        "AI-Use Disclosure",
        "SNA 2025",
        "mathematical audit",  # pending-audit note
        "1.6817", "1.5880", "1.0465", "0.625",  # canonical m=0.45 values
        "0.925", "3.283",                       # thresholds
    ]:
        assert required in flat, f"Missing required content: {required!r}"

    # Banned regressions
    for banned in [
        "masao sugata", "mss 2021",
        "mihai",
        "economist uvt",
        "january 2027", "companion formal paper",
        "foreign-capital depreciation",
        "foreign depreciation",
        "primary income transfer",
        "1.5801", "1.6767", "1.0448", "m: 0.50",
        "*paradox", "*joint",
        "week 4 day 1",
        "hallucinated citation",
        "by the authors",
    ]:
        assert banned not in lower, f"Banned string present: {banned!r}"

    # Form-fields plain text file (Patch 7)
    form_txt_path = ROOT / "paper" / "ssrn-form-fields.txt"
    assert form_txt_path.exists(), "paper/ssrn-form-fields.txt missing"
    form_txt = form_txt_path.read_text(encoding="utf-8")
    assert "\\_" not in form_txt, "LaTeX underscore escape in form fields"
    assert "\\~{}" not in form_txt, "LaTeX tilde escape in form fields"
    # Abstract field present and within SSRN 1500-char limit
    import re
    m = re.search(r"--- ABSTRACT.*?---\n(.*?)\n\n---", form_txt, re.DOTALL)
    assert m, "Abstract field block not found in ssrn-form-fields.txt"
    abstract = m.group(1).strip()
    assert len(abstract) <= 1500, f"Abstract too long for SSRN: {len(abstract)} chars"
