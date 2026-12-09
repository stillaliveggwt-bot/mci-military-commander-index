# Military Commander Index (MCI-v4.1) — Methods Preprint & Reproducible Validation Package

[![DOI](https://zenodo.org/badge/github/1490416156.svg)](https://doi.org/10.5281/zenodo.25023731)
[![Reproducibility](https://img.shields.io/badge/Python-3.9%2B%20Stdlib%20Only-blue)](reproduce_all.py)
[![License: MIT / CC-BY-4.0](https://img.shields.io/badge/License-MIT%20%2F%20CC--BY--4.0-green)](LICENSE)

A formative, behaviorally anchored 100-point composite rating index for historical military commanders designed to address tactical reductionism, volume bias, and context blindness in cumulative battle-count WAR models—developed through adversarial multi-agent & cross-lab peer review and evaluated across three independent frontier LLMs (**Gemini 4 Neon Extra High**, **Claude Fable 5.2 Max**, and **GPT-6.2 Astra Extra High**) in fresh-chat sessions blinded to other raters' scores.

---

## Headline Results

| Study Phase | Rubric | Cases | $\text{ICC}(2,1)$ [95% CI] | $\text{ICC}(2,3)$ | Mean Pairwise MAE | Key Finding |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Phase 1 Pilot** *(Overall)* | v4.0 | 10 Legends | `0.949` $[0.834, 0.987]$ | `0.982` | `2.07 pts` | Kendall's $W = 0.952$; Genghis Khan spread `0.4` pts across all 3 labs |
| **Phase 2 Pre-Registered** *(All 8 Obs.)* | v4.1 | 4 Synth + 4 Real | **`0.980`** $[0.937, 0.996]$ | **`0.993`** | `2.23 pts` | **5 / 5 Pre-Registered Hypotheses (H1–H5) PASSED** |
| └ *Phase 2 Synthetic Only* | v4.1 | 4 Controlled | `0.999` $[0.994, 1.000]$ | `1.000` | `0.75 pts` | Exact `50.0` baseline (`Doric`); `0.0` spillover (`Kaelen` vs `Varen`) |
| └ *Phase 2 Real Historical Only* | v4.1 | 4 Non-Canonical | `0.957` $[0.786, 0.997]$ | `0.985` | `3.70 pts` | `McClellan` (spread `13.23`) accounts for `49.5%` of Phase 2 error |

---

## Repository Structure

```text
mci-military-commander-index/
├── MCI_v4.1_Methods_Preprint.pdf    # Typeset publication-ready PDF with all 4 embedded figures
├── MCI_v4.1_Methods_Preprint.md     # Full academic English Methods Preprint manuscript
├── SUMMARY_TH.md                    # Executive summary in Thai + publishing guide
├── reproduce_all.py                 # Single zero-dependency script reproducing ALL tables & SVGs
├── data/
│   ├── phase1_raw.json              # Raw 3-lab inputs for Phase 1 (10 commanders)
│   └── phase2_raw.json              # Raw 3-lab inputs for Phase 2 (8 cases)
├── prompts/
│   ├── phase1_prompt_v40.txt        # Verbatim Phase 1 blind prompt (MCI-v4.0)
│   └── phase2_prompt_v41.txt        # Verbatim Phase 2 blind prompt (MCI-v4.1)
├── preregistration/
│   └── phase2_preregistration.md    # Pre-registered H1–H5 pass/fail criteria
├── figures/
│   ├── fig1_phase1_agreement.{svg,png}
│   ├── fig2_phase2_validation.{svg,png}
│   ├── fig3_mcclellan_decomposition.{svg,png}
│   └── fig4_mae_comparison.{svg,png}
├── outputs/
│   └── summary_metrics.json         # Machine-readable unrounded audit outputs
└── LICENSE                          # MIT (code) / CC-BY-4.0 (manuscript & data)
```

---

## Quick Reproduction (Zero External Dependencies)

Requires only **Python 3.9+** (standard library only—no `pip install` needed):

```bash
python reproduce_all.py
```

This single script recomputes all tables, exact analytical 95% ICC confidence intervals (McGraw & Wong, 1996), Real vs. Synthetic breakdowns, the exact George B. McClellan log-decomposition (residual error $< 10^{-15}$), OECD/JRC sensitivity analyses, and regenerates all four vector SVG figures in `figures/`.

---

## Publishing on GitHub + Zenodo (Free Official DOI)

1. Push this directory to a public GitHub repository (e.g., `mci-military-commander-index`).
2. Sign in to [Zenodo](https://zenodo.org) with your GitHub account, enable the repository under **GitHub Settings**, and create a GitHub **Release** (e.g., `v4.1.0-preprint`).
3. Zenodo automatically archives the release and mints a permanent citable **DOI** within minutes.
4. Optionally cross-post `MCI_v4.1_Methods_Preprint.md` (exported as PDF) to [OSF Preprints](https://osf.io/preprints) or [SSRN](https://www.ssrn.com).

## Suggested Citation

> Still. (2026). *Beyond Military WAR: Design and Three-Lab Blind Inter-Rater Validation of the Military Commander Index (MCI-v4.1)* (Version v4.1.1). Zenodo. https://doi.org/10.5281/zenodo.25023731 *(Version-specific DOI: https://doi.org/10.5281/zenodo.25023732)*

```bibtex
@misc{still2026mci,
  author       = {Still},
  title        = {{Beyond Military WAR: Design and Three-Lab Blind Inter-Rater Validation of the Military Commander Index (MCI-v4.1)}},
  month        = dec,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {v4.1.1},
  doi          = {10.5281/zenodo.25023731},
  url          = {https://doi.org/10.5281/zenodo.25023731}
}
```
