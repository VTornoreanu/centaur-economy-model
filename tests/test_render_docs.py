"""
Tests for the Jinja2 render_docs pipeline (Week 3 Day 5).

Verifies:
1. metrics.json loads under strict JSON (no NaN)
2. Template substitution works
3. Rendered output has no raw {{ placeholders }} (strict undefined)
4. Baseline-snapshot template renders successfully
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import render_docs as rd


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def metrics():
    # Ensure fresh metrics.json
    import subprocess
    subprocess.run(
        [sys.executable, str(ROOT / "src" / "export_metrics.py")],
        check=True, capture_output=True
    )
    return rd.load_metrics()


# ============================================================================
# 1. metrics.json strict JSON compliance
# ============================================================================


def test_metrics_json_parses_strict():
    """metrics.json must be RFC 8259 strict (no NaN/Infinity)."""
    with open(rd.METRICS_PATH) as f:
        raw = f.read()
    # json.loads with parse_constant raising on special values
    def reject(v):
        raise ValueError(f"Invalid constant {v}")
    _ = json.loads(raw, parse_constant=reject)


def test_load_metrics_returns_dict(metrics):
    assert isinstance(metrics, dict)
    assert "thresholds" in metrics
    assert "empirical_bridge_week3_day1" in metrics


# ============================================================================
# 2. Template rendering
# ============================================================================


def test_render_baseline_snapshot_template(metrics, tmp_path):
    tpl = rd.TEMPLATE_DIR / "baseline-snapshot.md.j2"
    if not tpl.exists():
        pytest.skip("baseline-snapshot template not present")
    out = tmp_path / "rendered.md"
    rendered = rd.render_template(tpl, metrics, out)
    # No remaining Jinja2 placeholders (allow `}}` in LaTeX e.g. \gamma_{\max}^{\text{task}})
    assert not re.search(r"\{\{\s*\w[\w.]*\s*\}\}", rendered), (
        "Rendered output contains unresolved Jinja2 placeholders"
    )
    # Contains known numeric values from metrics
    assert str(metrics["thresholds"]["gamma_C"]) in rendered


def test_rendered_output_strict_undefined_raises(tmp_path):
    """
    If a template references a missing field, Jinja2 StrictUndefined must raise.
    """
    import jinja2
    bad_tpl = tmp_path / "bad.md.j2"
    bad_tpl.write_text("Value: {{ nonexistent.field }}")
    with pytest.raises(jinja2.UndefinedError):
        rd.render_template(bad_tpl, {"other": "data"}, tmp_path / "out.md")


# ============================================================================
# 3. Full render_all pipeline
# ============================================================================


def test_render_all_processes_templates():
    results = rd.render_all()
    # We created baseline-snapshot.md.j2; at minimum that must render
    if rd.TEMPLATE_DIR.exists() and any(rd.TEMPLATE_DIR.glob("*.md.j2")):
        assert len(results) >= 1
        for name, info in results.items():
            assert Path(info["out"]).exists()
            assert info["chars"] > 100


def test_rendered_baseline_snapshot_output_exists():
    rd.render_all()
    out = rd.OUTPUT_DIR / "baseline-snapshot.md"
    assert out.exists()
    content = out.read_text()
    assert "Baseline numerical snapshot" in content
    # No raw Jinja2 placeholders (allow LaTeX with legitimate `}}`)
    assert not re.search(r"\{\{\s*\w[\w.]*\s*\}\}", content), (
        "Rendered output contains unresolved Jinja2 placeholders"
    )


# ============================================================================
# 4. Pipeline idempotency
# ============================================================================


def test_render_pipeline_is_idempotent():
    """Running the render twice produces identical output."""
    rd.render_all()
    out = rd.OUTPUT_DIR / "baseline-snapshot.md"
    content1 = out.read_text()
    rd.render_all()
    content2 = out.read_text()
    assert content1 == content2
