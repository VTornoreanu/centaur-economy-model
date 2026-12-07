# The Centaur Economy — Open-Economy Framework (v2.0)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24908407.svg)](https://doi.org/10.5281/zenodo.24908407)
[![SSRN](https://img.shields.io/badge/SSRN-6631838-brightgreen)](https://ssrn.com/abstract=6631838)
[![CI](https://github.com/VTornoreanu/centaur-economy-model/actions/workflows/ci.yml/badge.svg)](https://github.com/VTornoreanu/centaur-economy-model/actions/workflows/ci.yml)
[![Code: MIT](https://img.shields.io/badge/Code-MIT-blue)](LICENSE)
[![Docs: CC BY-NC-ND 4.0](https://img.shields.io/badge/Docs-CC%20BY--NC--ND%204.0-orange)](LICENSE-CONTENT.md)

Formal Post-Keynesian open-economy framework for **The AI Productivity Paradox**. Companion code and materials to SSRN 6631838 v2.0 (December 2026).

- **Paper (SSRN):** [10.2139/ssrn.6631838](https://ssrn.com/abstract=6631838)
- **Software DOI (v2.0.0):** [10.5281/zenodo.24908407](https://doi.org/10.5281/zenodo.24908407)
- **Concept DOI (always-latest):** [10.5281/zenodo.24908406](https://doi.org/10.5281/zenodo.24908406)
- **Book:** *The Centaur Economy: When AI Efficiency Kills Its Own Demand* (AAD Intelligence Publishing, 2026)

## What this repo contains

A reproducible pipeline that derives a two-threshold open-economy accounting identity for the AI productivity paradox, calibrates it for three economies (US, EU27, Romania), and generates the manuscript, figures, and audit materials from a single source of truth (`metrics.json`).

- Propositions 1–4 with formal proofs (Appendix A)
- Fix A / Fix B production-primitive nesting (Appendix B)
- Open-economy Bhaduri–Marglin closure (closed vs open, wage-led vs profit-led)
- SNA 2025 treatment of resident Consumption of Fixed Capital
- Three regimes: Expansion · Paradox window · Joint Contraction

## Reproducibility

```bash
# From v2/ directory

# 1. Install deps
pip install numpy matplotlib pytest jinja2 pymupdf

# 2. Run 273-test suite
python3 -m pytest tests/ --cache-clear -q

# 3. Full build pipeline (metrics → figures → PDFs → QA gate)
bash scripts/build_all.sh
```

CI runs this on every push (`.github/workflows/ci.yml`).

## Repository layout

```
v2/
├── metrics.json                          # single source of truth for all numbers
├── src/
│   ├── model_v2.py                       # core model + Bhaduri-Marglin closure
│   ├── calibration_IO.py                 # Input-Output-based calibration (US/EU27/RO)
│   ├── empirical_bridge.py               # Cui/Noy/Peng/Dell'Acqua productivity studies
│   ├── export_metrics.py                 # computes metrics.json
│   ├── render_docs.py                    # Jinja2 renderer (strict undefined)
│   └── plots_v2.py                       # 6 publication figures (Okabe-Ito, STIX Two)
├── tests/                                # 273 pytest tests
├── paper/
│   ├── roke-manuscript.pdf               # ROKE manuscript (18 pages)
│   ├── manual-pedagogic-ro-v2.pdf        # Romanian pedagogical manual (32 pages)
│   ├── exec-brief.pdf                    # Executive brief (6 pages)
│   ├── mihai-proof-audit-packet.pdf      # Independent audit packet (5 pages)
│   └── templates/                        # Jinja2 sources
├── figures/                              # 6 generated PNGs
├── derivation.md                         # full mathematical derivation
├── scripts/build_all.sh                  # one-shot build + QA gate
└── .github/workflows/ci.yml              # CI pipeline
```

## Citing

**Paper (preferred for the ideas):**
> Tornoreanu, V. (2026). *The AI Productivity Paradox: An Open-Economy Framework for Measuring Transition-Period Demand Risk.* SSRN Working Paper 6631838. https://doi.org/10.2139/ssrn.6631838

**Software (for the reproducible pipeline):**
> Tornoreanu, V. (2026). *VTornoreanu/centaur-economy-model: v2.0.0 — Open-Economy Framework (Centaur Economy)* (Version v2.0.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.24908407

## AI-use disclosure

The intellectual framework originates in the author's book *The Centaur Economy* (Tornoreanu 2026) and prior SSRN v1.0 (April 2026). Large-language-model tools were used instrumentally during v2.0 preparation: Claude (Anthropic) for software implementation under author specifications, with independent audit via ChatGPT (OpenAI) and Gemini (Google) across four MoE review cycles covering citation accuracy, numerical consistency with `metrics.json`, and mathematical rigor. The author directed every design decision, verified all derivations against primary sources, and takes full scholarly responsibility.

## Licensing

- **Code** (`src/`, `tests/`, `scripts/`, `.github/`): [MIT License](LICENSE)
- **Documents / compiled PDFs / `derivation.md` / `metrics.json`**: [CC BY-NC-ND 4.0](LICENSE-CONTENT.md)

The split reflects the different roles: the code is tooling you can freely fork, adapt, and redistribute; the paper, manual, audit packet, and derived figures carry the author's scholarly voice and are distributed under Creative Commons Attribution–NonCommercial–NoDerivatives.

## Co-author note

A mathematical audit of Propositions 1–4 is in progress with an independent external verifier from the Faculty of Informatics, West University of Timișoara (UVT). Co-authorship will be reflected in a follow-up SSRN revision prior to journal submission (target: *Review of Keynesian Economics*, February 2027).

## Companion materials

- **Interactive explorer** (live): https://centaureconomy.com/laborator/explorer.html
- **Book homepage**: https://centaureconomy.com
- **Earlier working paper (v1.0, Romanian)**: SSRN 6321578

---

*Virgil Tornoreanu, BBA, MSc. DS & BA*
