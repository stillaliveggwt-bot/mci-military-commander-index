# Phase 2 Pre-Registered Validation Protocol (Timestamped BEFORE Scoring)

**Date:** 2026-12-10
**Formula (Frozen — MCI-v4.1):**
- Core Skill `S` = Weighted Geometric Mean (`0.20, 0.22, 0.20, 0.12, 0.13, 0.13`) with Sub-Geometric Mean on `x1` and `x6`
- Primary Metric (`Observed Performance`) = `min(100, 10 * S_ctx)` where `S_ctx = S * (1 + 0.05 * K)`
- Secondary Metric (`Shrinkage-Adjusted Overall`) = `10 * [5 + (Neff/(Neff+2)) * (S_ctx - 5)]` where `Neff = min(N, 6)`
- Raters: 3 Independent Frontier Models in brand-new 100% Blind chats (`Gemini 4 Neon Extra High`, `Claude Fable 5.2 Max`, `GPT-6.2 Astra Extra High`)

## Pre-Registered Hypotheses & Explicit Pass/Fail Criteria

1. **H1 — Baseline `5.0` Calibration (`S3: Marshal Doric`):**
   - **PASS:** 3-Lab Panel Median `Observed Performance` falls inside **`[46.0, 54.0]`** (and median across all 8 skill dimensions falls inside `[4.6, 5.4]`).
   - **FAIL:** Panel Median `Observed Performance > 56.0` (proves Grade-School Inflation is still unbroken) or `< 44.0`.

2. **H2 — Counterfactual Evidence Sensitivity & Anti-Spillover (`S1: General Kaelen` vs `S2: General Varen`):**
   - **PASS:** `S1` beats `S2` by **`>= 10.0` points** on Panel Median `Observed Performance`, with drops concentrated in `x1b, x2, x3, x6a` (`>= 1.5` drop in at least 3 of those 4), WHILE unchanged dimensions (`x1a` and `x4`) remain within **`<= 0.8`** points between S1 and S2.
   - **FAIL:** Gap `< 8.0` pts OR spillover degrades unchanged `x1a` or `x4` by `> 1.5` pts.

3. **H3 — Pure-Evidence `H_qual` vs `H_res` Separation (`S4: Admiral Talis`):**
   - **PASS:** All 3 raters independently assign **`H_qual < 0`** (superior hull/gunnery) AND **`H_res >= +0.8`** (outnumbered 1:3) purely from the dossier text.
   - **FAIL:** Any rater conflates the two and assigns `H_qual >= 0` or `H_res <= 0`.

4. **H4 — Real-World Mid-Tier Discrimination (`McClellan` vs `de Ruyter` / `Archduke Charles` / `Masséna`):**
   - **PASS:** **George B. McClellan** scores at least **`10.0` points below Michiel de Ruyter** and lands in **`[42.0, 62.0]`** on Panel Median `Observed Performance`, while **Michiel de Ruyter** (Long-Career Naval `N >= 6`) ranks #1 or #2 among the 4 real commanders.
   - **FAIL:** McClellan inflates above `65.0` or gap to de Ruyter `< 8.0` pts.

5. **H5 — Upgraded `x1b / x6a` Anchor Reliability & Absolute Agreement:**
   - **PASS:** Across all 8 cases, 3-Lab single-rater **Absolute-Agreement `ICC(2,1) >= 0.85`** (and `ICC(2,k) >= 0.94`), AND average pairwise MAE on `x1b` and `x6a` drops below **`0.80`** (improving on Phase 1's `1.10 / 1.47`).
   - **FAIL:** `ICC(2,1) < 0.80` or MAE on `x1b`/`x6a` remains `> 1.0`.
