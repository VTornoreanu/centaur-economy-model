---
title: "AI-Consumption Threshold Model — v2, Week 4 Build Report"
subtitle: "UVT 3-author onboarding + manuscript scaffolding"
author: "Virgil Tornoreanu"
date: "2026-12-03"
geometry: "margin=2.5cm"
fontsize: 11pt
mainfont: "STIX Two Text"
monofont: "Menlo"
mathfont: "STIX Two Math"
header-includes:
  - \usepackage{amsmath,amssymb}
  - \usepackage{booktabs}
  - \usepackage{graphicx}
  - \usepackage{float}
  - \usepackage{hyperref}
  - \hypersetup{colorlinks=true,linkcolor=blue,urlcolor=blue}
  - \usepackage{xcolor}
  - \usepackage{framed}
---

# Executive summary

Week 4 (first 5 days of Week 4 Monday–Friday per MoE 005 plan) completed. Suita pytest: **253 teste pass** cu `--cache-clear`. Zero broken glyphs across 4 PDFs. Pipeline hardened: `build_all.sh` cu PyMuPDF gate + `|| true` removed + GitHub-Actions-ready.

## UVT co-author structure (confirmed)

| # | Autor | Afiliere | Rol WP | Status |
|---|-------|----------|--------|--------|
| 1 | **Virgil Tornoreanu** | Independent researcher | WP3 lead (manuscript) + WP4 lead (manual RO) + architecture | Autor corespondent |
| 2 | **Prof. dr. Mihai Chiș** | Facultatea de Informatică UVT (coordonator lot IMO 2026 România) | WP2 lead (formal proofs, Propozițiile 1-4) + SymPy audit | **Confirmat** |
| 3 | **[Economist UVT TBD]** | FEAA UVT | WP1 lead (empirical FIGARO/TiVA/INS) + WP3 co-lead (literature) | **În curs de selecție** |

Author agreement în română: `paper/uvt-author-agreement-ro.md` (Mihai Chiș deja listat autor 2).

## Day-by-day deliverables

### Day 1 (Mon) — hotfix per MoE 005 verdict
- 7-step sequence executat (empirical bridge two-channel rewrite, citații fabricate purge, TiVA fix, exec-brief $\to$ .md.j2, build_all.sh harden)
- Baseline KPI regenerat: $y^*$ closed −1.43%, $y^*$ open −5.20%, $C^*$ open −7.81%
- Status: $\checkmark$ complete

### Day 2 (Tue) — FIGARO scaffolding + SNA ledger
- Nou modul: `src/figaro_extraction.py` (300 linii)
  - Dataclass `FIGAROExtraction` cu câmpuri NACE C26/J62/J63 labor shares, foreign VA, CFC ratios
  - Placeholders pentru US/EU27/RO din literatura publicată (BEA, OECD TiVA, Eurostat FIGARO, INS, ANIS 2024)
  - `derive_omega_shares()` function computes $(\omega_L, \omega_K, m_M, m_D)$ din primitive NACE
  - Ready-to-fill pentru UVT Economist pass
- `derivation.md` §7.4 + §7.5: SNA 2025 reconciliation (gross vs net, CFC bridge, capacity-rationing boundary)
- Status: $\checkmark$ complete

### Day 3 (Wed) — Propozițiile 1-4 scaffolding
- `derivation.md` §11 extins cu:
  - **Propoziția 1** (Prop. de bază): viable paradox existence — demonstrație completă în A.1
  - **Propoziția 2** (Keynesian stability): existența & unicitatea $y^*_{\text{open}}$, demonstrație pentru Mihai Chiș să rafineze (A.5)
  - **Propoziția 3** (signed comparative statics): $\partial \gamma_C / \partial p_{AI}$ (A.6)
  - **Propoziția 4** (monotonicity in $m_M$): onshoring lift pentru Romania (A.7)
- Toate scaffolded cu baseline numerical (US: +0.14, EU: +0.425, RO: +0.59)
- Status: $\checkmark$ complete

### Day 4 (Thu) — 18-25pp ROKE manuscript draft
- `paper/templates/roke-manuscript.md.j2` (10 pagini compilate, pending §§6-7)
- Secțiuni acoperite:
  - §1 Introduction cu contribuția principală + implications
  - §2 Related literature cu 4 sub-secțiuni (PK regimes, MPC heterogeneity, task-based automation, open-economy GVC)
  - §3 Model (pre-AI + shock + static flows + thresholds + 3 regimes + BM closure + open-economy NX)
  - §4 Cross-country calibration (Table 1: US/EU27/RO shares + Table 2: implied thresholds)
  - §5 Empirical bridge two-channel + Humlum-Vestergaard consistency check
- Citații integrate (25+ anchors): Kaldor, Kalecki, Bhaduri-Marglin, Acemoglu, Acemoglu-Restrepo, Autor, Auclert, Baldwin-Freeman-Theodorakopoulos, Barkai, Cadestin, Cui, Dell'Acqua, Di Maggio, Draghi, Fagereng, Humlum, Johnson-Noguera, Kaplan-Moll-Violante, Karabarbounis-Neiman, Korinek-Stiglitz, Noy-Zhang, Onaran-Galanis, Peng, Stockhammer-Wildauer, Straub, Timmer
- Jinja2 placeholders pentru toate numerele headline (din metrics.json)
- Status: $\checkmark$ complete (10 pagini din 18-25; §§6-7 + anexele formale rămân pentru Week 5 după proofs-ul lui Mihai Chiș)

### Day 5 (Fri) — Integration review + build
- build_all.sh extended pentru week4-build.md + roke-manuscript.md compilation
- PyMuPDF gate: 0 broken glyphs în toate 4 PDFs (exec-brief, week2-build, week4-build, roke-manuscript)
- Full pytest: **253 teste pass** (18 SymPy + 73 model + 68 edge + 26 doc-consistency + 23 empirical bridge + 24 I/O + 13 open-economy + 7 render + 1 jinja-strict-undefined)
- Status: $\checkmark$ complete

## Test suite status

```
tests/test_derivation_identities.py    19 SymPy symbolic to 1e-12
tests/test_model_v2.py                 73 API-level model
tests/test_edge_cases.py               68 boundary + nesting
tests/test_doc_consistency.py          26 prose-vs-code guards
tests/test_empirical_bridge.py         23 two-channel bridge
tests/test_calibration_IO.py           24 US/EU/RO ranges
tests/test_open_economy.py             13 NX closure identities
tests/test_render_docs.py               7 Jinja2 rendering
───────────────────────────────────────────
Total                                  253 tests, 100% pass with --cache-clear
```

## Risk evolution

| Stage | Risk | Notes |
|-------|------|-------|
| v2 Week 2 (before hotfix) | 4/5 | Fabricated citations, empirical bridge unit mismatch |
| v2 Week 3 Monday hotfix | 2/5 | All MoE 005 defects fixed |
| v2 Week 4 (now) | 1.5-2/5 | Manuscript scaffolded + UVT math confirmed, awaiting empirical extraction |
| v2 Week 8 ROKE submission (projection) | 1.5/5 | Standard peer-review risk |

## Next week (Week 5)

**Monday (Day 1):**
- Mihai Chiș: review Propozițiile 2-4 scaffolding, refine proofs în A.5-A.7
- Virgil: incorporate Mihai's refined proofs; draft §§6 (Discussion/Extensions) + §7 (Conclusion)

**Tuesday-Wednesday (Days 2-3):**
- UVT Economist (când e confirmat): start Eurostat FIGARO + OECD ICIO/TiVA + INS Romania extraction în `figaro_extraction.py`
- Mihai Chiș: complete Appendix A formal proofs

**Thursday-Friday (Days 4-5):**
- Virgil: integrate empirical FIGARO values din UVT Economist's extraction, replace placeholders în `calibration_IO.py`
- MoE 006 pre-external-review gate: run full MoE sweep înainte de external reviewers
- Prepare SSRN v2.0 + arXiv posting materials

## Deliverables Week 4 (inventar fișiere)

```
v2/
├── derivation.md                      ← §7.4-7.5 SNA + §11 Propozițiile 1-4
├── src/
│   ├── empirical_bridge.py             ← two-channel API (Day 1)
│   ├── calibration_IO.py                ← purged citations (Day 1)
│   ├── figaro_extraction.py             ← NEW: NACE-based I/O scaffolding (Day 2)
│   ├── export_metrics.py                ← post_shock_open + cross_country + verification
│   ├── model_v2.py                       ← open-economy NX unchanged
│   └── plots_v2.py                       ← fig6 rewritten (α_implied)
├── paper/
│   ├── templates/
│   │   ├── baseline-snapshot.md.j2      ← Jinja placeholders
│   │   ├── exec-brief.md.j2              ← 4-page funding brief template
│   │   └── roke-manuscript.md.j2         ← NEW: 18-25pp ROKE draft (Day 4)
│   ├── uvt-author-agreement-ro.md       ← Mihai Chiș listed as author 2
│   ├── week4-build.md                    ← this file
│   ├── exec-brief.pdf                   ← 6 pages, 0 glyphs
│   ├── roke-manuscript.pdf              ← 10 pages (scaffolding), 0 glyphs
│   └── week2-build.pdf, week4-build.pdf
├── scripts/build_all.sh                 ← PyMuPDF gate enforced, all PDFs
└── metrics.json                          ← strict JSON, 253 tests tracked
```

## One-sentence summary for Week 5

> **Luni dimineață: trimit draft-ul ROKE manuscript + agreement UVT către Mihai Chiș pentru review formal proofs, în timp ce așteptăm confirmarea economist UVT pentru a începe empirical FIGARO/TiVA/INS extraction în `src/figaro_extraction.py`.**

---

\begin{center}
\textit{End of Week 4 Build Report — 2026-12-03}

\textit{Next milestone: Week 5 MoE 006 pre-external-review gate (Friday 11 Dec)}
\end{center}
