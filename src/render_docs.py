"""
Template-driven document renderer — Week 3 Day 5.

Eliminates prose-vs-code drift by construction. Markdown source files contain
Jinja2 placeholders like {{ thresholds.gamma_C }} that are replaced from
metrics.json at build time. The rendered .md files flow through Pandoc to PDF.

Usage:
    python src/render_docs.py [--template PATH] [--out PATH]

Default workflow:
    python src/export_metrics.py        # regenerate metrics.json
    python src/plots_v2.py              # regenerate figures
    python src/render_docs.py           # render all templates
    pandoc paper/exec-brief.md -o exec-brief.pdf --pdf-engine=xelatex

Or use the complete pipeline: bash scripts/build_all.sh
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import jinja2


ROOT = Path(__file__).resolve().parents[1]
METRICS_PATH = ROOT / "metrics.json"
TEMPLATE_DIR = ROOT / "paper" / "templates"
OUTPUT_DIR = ROOT / "paper"


def load_metrics(path: Path = METRICS_PATH) -> dict:
    """Load metrics.json as a dict. Strict JSON only (no NaN)."""
    with open(path) as f:
        return json.load(f, parse_constant=_reject_special)


def _reject_special(value):
    raise ValueError(f"Invalid JSON constant encountered: {value}")


def render_template(template_path: Path, metrics: dict,
                   out_path: Path | None = None) -> str:
    """
    Render a single Jinja2 template with the full metrics dict as context.

    Returns rendered string; optionally writes to out_path.
    """
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(template_path.parent),
        variable_start_string="{{",
        variable_end_string="}}",
        block_start_string="{%",
        block_end_string="%}",
        comment_start_string="{#",
        comment_end_string="#}",
        autoescape=False,
        undefined=jinja2.StrictUndefined,  # catch missing placeholders early
    )
    tpl = env.get_template(template_path.name)
    rendered = tpl.render(**metrics)

    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rendered)
        print(f"Rendered {template_path.name} → {out_path}")

    return rendered


def render_all() -> dict:
    """Render every *.md.j2 template under paper/templates/ into paper/*.md."""
    metrics = load_metrics()
    if not TEMPLATE_DIR.exists():
        print(f"No template directory at {TEMPLATE_DIR} — nothing to render.")
        return {}
    results = {}
    for tpl_path in sorted(TEMPLATE_DIR.glob("*.md.j2")):
        out_name = tpl_path.stem  # drop .j2 → something.md
        out_path = OUTPUT_DIR / out_name
        rendered = render_template(tpl_path, metrics, out_path)
        results[tpl_path.name] = {"out": str(out_path), "chars": len(rendered)}
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--template", type=Path, help="Single template to render")
    parser.add_argument("--out", type=Path, help="Output path (if --template given)")
    args = parser.parse_args()

    metrics = load_metrics()
    if args.template:
        if not args.out:
            print("--out required when --template given", file=sys.stderr)
            sys.exit(2)
        render_template(args.template, metrics, args.out)
    else:
        results = render_all()
        if not results:
            print("No templates found. Create files in paper/templates/*.md.j2")
        else:
            print(f"Rendered {len(results)} template(s).")


if __name__ == "__main__":
    main()
