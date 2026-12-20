# The Centaur Economy — Open-Economy Framework (v2.3)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24908407.svg)](https://doi.org/10.5281/zenodo.24908407)
[![SSRN](https://img.shields.io/badge/SSRN-6631838-brightgreen)](https://ssrn.com/abstract=6631838)
[![CI](https://github.com/VTornoreanu/centaur-economy-model/actions/workflows/ci.yml/badge.svg)](https://github.com/VTornoreanu/centaur-economy-model/actions/workflows/ci.yml)
[![Code: MIT](https://img.shields.io/badge/Code-MIT-blue)](LICENSE)
[![Docs: CC BY-NC-ND 4.0](https://img.shields.io/badge/Docs-CC%20BY--NC--ND%204.0-orange)](LICENSE-CONTENT.md)

Formal Post-Keynesian open-economy framework for **The AI Productivity Paradox**. Companion code and materials to SSRN 6631838 v2.3 (December 2026 revision).

**Authors:** Virgil Tornoreanu (independent researcher, Timișoara) · Dr. Mihai Chiș (Faculty of Physics and Mathematics, West University of Timișoara) · Dr. Cristian Gabriel Bîzoi (Faculty of Economics and Business Administration, West University of Timișoara)

- **Paper (SSRN):** [10.2139/ssrn.6631838](https://ssrn.com/abstract=6631838) — v2.3 live (extends the author team; adds §2.5 on prior work linking AI to aggregate demand; model and results unchanged from v2.2, which added §4.4 endogenous γ(α) + Appendix C)
- **Software DOI (v2.0.0, latest release):** [10.5281/zenodo.24908407](https://doi.org/10.5281/zenodo.24908407)
- **Concept DOI (always-latest):** [10.5281/zenodo.24908406](https://doi.org/10.5281/zenodo.24908406)
- **Book:** *The Centaur Economy: When AI Efficiency Kills Its Own Demand* (AAD Intelligence Publishing, 2026)

## What this repo contains

A reproducible pipeline that derives a two-threshold open-economy accounting identity for the AI productivity paradox, calibrates it for three economies (US, EU27, Romania), extends the model with endogenous task-productivity γ(α), and generates the manuscript, figures, and audit materials from a single source of truth (`metrics.json` + `metrics_v3.json`).

- Propositions 1–4 with formal proofs (Appendix A) — scalar γ baseline
- Fix A / Fix B production-primitive nesting (Appendix B)
- Open-economy Bhaduri–Marglin closure (closed vs open, wage-led vs profit-led)
- SNA 2025 treatment of resident Consumption of Fixed Capital
- Three regimes: Expansion · Paradox window · Joint Contraction
- **v2.2 extension (§4.4 + Appendix C):** endogenous γ(α) task continuum with 4 fitted forms (Linear, Exponential, Power Law, Logistic) calibrated on 5 anchors from 4 published AI-productivity studies; 4 new propositions (5*–8C) — social output/consumption peaks, three-threshold ordering α_J* ≤ α* ≤ α_firm, static open-economy social optimum γ(α^opt) = γ_C + m_M·p_AI/c_k with three-case closed form, exact two-term L_D = L_J + L_NX impact-demand loss decomposition, and first-best Pigouvian τ_AI*. Three-country calibration confirms a universal corner α^opt = 0 under current cloud-import dependencies.

## Reproducibility

```bash
# From v2/ directory

# 1. Install deps
pip install numpy scipy matplotlib pytest jinja2 pymupdf

# 2. Run full 307-test suite (273 v2.0 + 34 v2.2 endogenous-γ tests)
python3 -m pytest tests/ --cache-clear -q

# 3. Full build pipeline (metrics → figures → PDFs → QA gate)
bash scripts/build_all.sh

# 4. (v2.2) Regenerate endogenous-γ metrics + figures
python3 src/calibration_v3.py   # writes metrics_v3.json
python3 src/plots_v3.py         # writes figures/fig7.png, fig8.png, fig9.png
```

CI runs this on every push (`.github/workflows/ci.yml`).

## Repository layout

```
v2/
├── metrics.json                          # v2.0 source of truth (scalar γ)
├── metrics_v3.json                       # v2.2 endogenous-γ(α) calibration (US/EU27/RO)
├── src/
│   ├── model_v2.py                       # core model + Bhaduri-Marglin closure
│   ├── calibration_IO.py                 # Input-Output-based calibration (US/EU27/RO)
│   ├── empirical_bridge.py               # Cui/Noy/Peng/Dell'Acqua productivity studies
│   ├── export_metrics.py                 # computes metrics.json
│   ├── render_docs.py                    # Jinja2 renderer (strict undefined)
│   ├── plots_v2.py                       # 6 v2.0 publication figures
│   ├── model_v3.py                       # (v2.2) endogenous γ(α): 4 functional forms + α_J*, α*, α_firm, α^opt
│   ├── onet_calibration.py               # (v2.2) 5-anchor empirical fit + bootstrap CI
│   ├── calibration_v3.py                 # (v2.2) three-country calibration → metrics_v3.json
│   └── plots_v3.py                       # (v2.2) 3 new figures (fig7 fit, fig8 paradox, fig9 Romania)
├── tests/                                # 307 pytest tests (273 v2.0 + 34 v2.2)
├── paper/
│   ├── manuscript-v2.0.pdf               # v2.0 manuscript (18 pages, historical)
│   ├── manuscript-v2.3.md/.pdf           # v2.3 manuscript (current): v2.2 + §2.5 related work on AI and aggregate demand
│   ├── manuscript-v2.2.md/.pdf           # v2.2 manuscript (historical) with §4.4 + Appendix C
│   ├── manual-pedagogic-ro-v2.pdf        # Romanian pedagogical manual (36 pages, incl. Capitol 9)
│   ├── exec-brief.pdf                    # Executive brief (6 pages)
│   └── templates/                        # Jinja2 sources
├── figures/                              # 9 generated PNGs (6 v2.0 + 3 v2.2)
├── derivation.md                         # full mathematical derivation (v2.0)
├── scripts/build_all.sh                  # one-shot build + QA gate
└── .github/workflows/ci.yml              # CI pipeline
```

## Citing

**Paper (preferred for the ideas):**
> Tornoreanu, V., Chiș, M., & Bîzoi, C. G. (2026). *The AI Productivity Paradox: An Open-Economy Framework for Measuring Transition-Period Demand Risk.* SSRN Working Paper 6631838 (v2.3). https://doi.org/10.2139/ssrn.6631838

**Software (for the reproducible pipeline):**
> Tornoreanu, V. (2026). *VTornoreanu/centaur-economy-model: v2.0.0 — Open-Economy Framework (Centaur Economy)* (Version v2.0.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.24908407

## AI-use disclosure

The intellectual framework originates in the author's book *The Centaur Economy* (Tornoreanu 2026) and prior SSRN v1.0 (April 2026). Large-language-model tools were used instrumentally during preparation: Claude (Anthropic) for software implementation under author specifications, with independent audit via ChatGPT (OpenAI) and Gemini (Google) across four MoE review cycles for v2.0 (citation accuracy, numerical consistency with `metrics.json`, mathematical rigor) and a further eight MoE 015 Heavy rounds for the v2.2 endogenous γ(α) extension (Section 4.4 + Appendix C) covering derivative formulas, static-scope qualifications, policy-channel framing, and manuscript consistency. The author directed every design decision, verified all derivations against primary sources, and takes full scholarly responsibility.

## Licensing

- **Code** (`src/`, `tests/`, `scripts/`, `.github/`): [MIT License](LICENSE)
- **Documents / compiled PDFs / `derivation.md` / `metrics.json`**: [CC BY-NC-ND 4.0](LICENSE-CONTENT.md)

The split reflects the different roles: the code is tooling you can freely fork, adapt, and redistribute; the paper, manual, and derived figures carry the author's scholarly voice and are distributed under Creative Commons Attribution–NonCommercial–NoDerivatives.

## Authors and contributions

From v2.3 the paper is co-authored. V.T.: conceptualization, model, software, calibration, original draft. M.C.: formal analysis; independent verification of the propositions and proofs, in progress at the date of v2.3. C.G.B.: empirical calibration for Romania, literature positioning. In v2.3, Claude and ChatGPT were additionally used to identify related prior work and to draft the literature-positioning text of Section 2.5, which the authors reviewed against the cited sources.

## Companion materials

- **Interactive explorer** (live): https://centaureconomy.com/laborator/explorer.html
- **Book homepage**: https://centaureconomy.com
- **Earlier working paper (v1.0, Romanian)**: SSRN 6321578

---

*Virgil Tornoreanu, BBA, MSc. DS & BA*
