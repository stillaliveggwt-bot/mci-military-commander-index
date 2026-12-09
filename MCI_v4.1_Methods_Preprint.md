# Beyond Military WAR: Design and Three-Lab Blind Inter-Rater Validation of the Military Commander Index (MCI-v4.1)

**Author:** Still (`stillaliveggwt-bot`)  
**Type:** Working Paper / Methods Preprint (v4.1.1)  
**Date:** December 2026  
**DOI (Zenodo):** https://doi.org/10.5281/zenodo.25023731 (Version v4.1.1: https://doi.org/10.5281/zenodo.25023732)  
**Repository:** https://github.com/stillaliveggwt-bot/mci-military-commander-index  
**Code, Raw Data, Prompts & Pre-Registration:** Included in repository (`reproduce_all.py`, `data/`, `prompts/`, `preregistration/`)

---

## Abstract

Quantitative attempts to evaluate historical military commanders—most notably cumulative Wins Above Replacement (WAR) models derived from battle tallies—suffer from tactical reductionism, volume bias, and blindness to operational logistics, grand strategy, and resource asymmetry. This methods preprint introduces the **Military Commander Index (MCI-v4.1)**, a formative 100-point composite rating framework combining Behaviorally Anchored Rating Scales (BARS), weighted geometric aggregation across six core dimensions, a bounded multiplicative context adjustment, and explicit separation between *Observed Career Performance* and *Sample-Size Shrinkage-Adjusted Overall* estimates.

The index was refined iteratively through multi-agent adversarial review and two rounds of external frontier-model peer review, then evaluated by three independent frontier Large Language Models—**Gemini 4 Neon (Extra High)**, **Claude Fable 5.2 (Max)**, and **GPT-6.2 Astra (Extra High)**—operating in fresh-chat sessions blinded to other raters' scores. In a Phase 1 pilot of 10 historical commanders (MCI-v4.0), three-lab absolute agreement reached $\text{ICC}(2,1) = 0.949$ (95% CI $[0.834, 0.987]$) and Kendall's $W = 0.952$ on Shrinkage-Adjusted Overall scores. Following rubric revisions adding explicit behavioral anchors for force preservation (`x1b`), crisis control (`x6a`), and an Anti-Spillover evidence rule, a **pre-registered Phase 2 validation** (8 cases: 4 synthetic counterfactual dossiers and 4 non-canonical real commanders spanning land and long-career naval domains) passed all five pre-registered criteria (H1–H5). Across all 8 Phase 2 cases, three-lab absolute agreement on Observed Performance reached $\text{ICC}(2,1) = 0.980$ (95% CI $[0.937, 0.996]$) and $\text{ICC}(2,3) = 0.993$; mean pairwise MAE was **0.75 points** on controlled synthetic cases and **3.70 points** on real historical commanders ($\text{ICC}(2,1) = 0.957$), with a single polarizing real case (George B. McClellan, spread 13.23 points) accounting for 49.5% of all Phase 2 pairwise error. Results support MCI-v4.1 as a transparent, reproducible framework for structuring and comparing multi-dimensional military assessments, while establishing human-historian validation and broader non-Western case coverage as essential next steps.

---

## 1. Introduction & Critique of Existing Quantitative Models

Quantitative assessment of historical military leadership has historically polarized into two traditions:

1. **Cumulative Battle-Count Sabermetrics (e.g., Military WAR):** Arsht (2018) applied baseball's Wins Above Replacement (WAR) paradigm to Wikipedia's battle corpus, awarding positive or negative value based on tactical battle outcomes and force ratios. While innovative, cumulative WAR exhibits four structural distortions: (i) *tactical reductionism* (rewarding pitched-battle victories even when the commander lost the war strategically, e.g., Hannibal Barca), (ii) *volume bias* (rewarding engagement count over strategic efficiency), (iii) *omission of logistics, institutional reform, and civil-military navigation*, and (iv) *data quality skew* inherited from uneven Wikipedia battle logs.
2. **Tactical Combat Modeling (e.g., Dupuy's QJM):** Colonel Trevor N. Dupuy's Quantified Judgment Model (Dupuy, 1987) rigorously modeled 20th-century ground combat power ($P = S \times OE \times Q$) to infer unit Combat Effectiveness Values (CEVs). However, QJM targets battalion-to-corps tactical engagements in industrial warfare and is not designed for cross-era strategic evaluation of theater and supreme commanders.

Following the **OECD/JRC Handbook on Constructing Composite Indicators** (OECD, 2008), we treat military command quality as a **formative index**—a structured synthesis of distinct capabilities chosen by domain theory rather than a single latent psychometric trait. Our objective is not to claim an infallible ordinal ranking of history's "single greatest general," but to construct an auditable, domain-aware, sensitivity-tested instrument with explicit uncertainty reporting.

---

## 2. Methodology: The Military Commander Index (MCI-v4.1)

### 2.1 Iterative Adversarial Development (`v0 → v4.1`)

MCI-v4.1 emerged from four structured refinement cycles combining specialist subagents (Military Historian, Quantitative Rating Architect, Adversarial Red-Team Critic) and two external peer-review audits:

| Version | Core Structural Defect Identified | Resolution Adopted |
| :--- | :--- | :--- |
| `v0 → v1` | Pure additive scoring (`40/30/30`) allowed strategic losers with high handicaps to outscore war winners; score compression clustered legends in `81–87.5`. | Adopted calibrated BARS `1–10` (`5.0 = Baseline`), non-compensatory Weighted Geometric Mean, and bounded multiplicative context ($\pm 10\%$). |
| `v2 → v3.2` | Double-counting political friction inside both Civil-Military skill and Resource Handicap; "subordinate excuse" evading strategic caps; undocumented campaign counts ($N$). | Removed politics permanently from exogenous handicap; split `H_exo` 50/50 into initial quality vs. macro resources; enforced Senior Theater Objective caps and explicit Audit Ledgers. |
| `v3.2 → v4.0` | Uncapped campaign counts (`N/(N+2)`) rewarded 25–30 season pre-industrial warlords over 3–5 year industrial total wars; discrete blunder penalty (`b`) double-counted errors already penalized in `S`. | Standardized $N$ to *1 Theater × 1 Campaign Season (Army/Fleet-level+)*, removed separate blunder penalty `b` (single-channel deduction inside `S`), and capped effective shrinkage seasons at $N_{\text{eff}} = \min(N, 6)$. |
| `v4.0 → v4.1` | Ambiguity in `x1b` and `x6a` produced highest Phase 1 inter-rater MAE (`0.53` and `0.63`); single `Overall` score conflated observed performance with sample-size shrinkage; mislabeling career rate as "Peak". | Added explicit `5.0 / 7.0 / 9.0` behavioral anchors for `x1b` and `x6a` plus an Anti-Spillover evidence rule; promoted **`Observed Performance`** to primary metric alongside **`Shrinkage-Adjusted Overall`**. |

---

### 2.2 Mathematical Specification (Frozen MCI-v4.1)

#### Step 1: Behaviorally Anchored Rating Scales (BARS 1.0–10.0)
All eight skill sub-dimensions (`x1a` through `x6b`) are scored on a unified `1.0–10.0` scale using qualitative era- and domain-adjusted anchors (avoiding uncalibrated population percentile claims):
- **`2.0`** — Clearly substandard (repeated avoidable errors or command breakdown)
- **`5.0`** — **Baseline** (competent historical commander performing according to standard doctrine of their era and domain)
- **`7.0`** — Front-rank commander of their era (meaningfully above standard baseline)
- **`9.0`** — Generational standout (exceptional even among front-rank peers)
- **`10.0`** — Historical ceiling benchmark

#### Step 2: Core Military Skill ($S$) via Weighted Geometric Mean
Six orthogonal formative pillars aggregate via weighted geometric mean, with internal sub-geometric means on `x1` and `x6` to prevent tactical flashiness or personal courage from masking severe inefficiency or political self-destruction:

$$x_1 = \sqrt{x_{1a} \cdot x_{1b}}, \qquad x_6 = \sqrt{x_{6a} \cdot x_{6b}}$$

$$S = x_1^{0.20} \cdot x_2^{0.22} \cdot x_3^{0.20} \cdot x_4^{0.12} \cdot x_5^{0.13} \cdot x_6^{0.13}$$

Effective sub-weights in $\ln(S)$ are: `x1a` (`0.10`), `x1b` (`0.10`), `x2` (`0.22`), `x3` (`0.20`), `x4` (`0.12`), `x5` (`0.13`), `x6a` (`0.065`), and `x6b` (`0.065`).

**Dimension Definitions & Guardrails:**
- **`x1a` — Tactical Execution & Domain Mastery:** Battlefield/naval execution and environmental mastery. *Guardrail:* Theater commanders who never directly commanded tactical combat engagements (e.g., Eisenhower, Nimitz) are capped at `x1a ≤ 6.0`.
- **`x1b` — Force Preservation Relative to Mission (v4.1 Upgraded Anchor):** *"Given the mission, starting force and technology, and feasible alternatives, how well did the commander preserve friendly combat power while pursuing mission accomplishment?"* Avoiding casualties by abandoning the mission does not earn high scores.
  - `5.0`: Casualties and post-mission combat readiness within normal range for comparable era/domain peers.
  - `7.0`: Mission achieved with militarily meaningful lower losses than peers after accounting for technological advantage.
  - `9.0`: Exceptional force preservation even against front-rank peers undertaking comparably difficult missions.
- **`x2` — Operational Art, Sustainment & Intelligence:** Campaign design, logistics, supply lines, reconnaissance/intelligence, deception, and combined/joint operations.
- **`x3` — Strategic Alignment & War-Termination:** Achieving durable political/strategic war goals (role-adjusted for subordinate commanders to theater objectives within actual authority). *Guardrails:* Tier 1 Cap (`x3 ≤ 5.5`) for senior theater/war commanders who failed their theater's strategic objective and never won a major war; Durable End-State Anchor (`x3 ≤ 7.5`) for commanders who won major wars but ended their careers without durable strategic retention.
- **`x4` — Doctrinal Innovation, Force Reform & Adaptability:** Institutional/doctrinal creation, force reform, or rapid adaptation against enemy innovations.
- **`x5` — Command Architecture, Delegation & Cohesion:** Staff systems, delegation, training, discipline, and morale.
- **`x6a` — Crisis Prevention & Control (v4.1 Upgraded Anchor):** Coded explicitly via (i) signals knowable at the time, (ii) decisions within the commander's authority, and (iii) outcomes following action. Self-inflicted crises incur deductions without recovery bonuses.
  - `5.0`: Recognized and responded to threats within normal expected timeframes; maintained standard command cohesion.
  - `7.0`: Detected easily missed warnings or adapted rapidly to external shocks so primary missions continued.
  - `9.0`: Under severe external threat and time pressure, prevented documented collapse or restored command to execute decisive follow-on operations.
- **`x6b` — Role-Fair Civil-Military Navigation:** For sovereigns, career-average war mobilization + coalition diplomacy; for subordinates, maintaining combat effectiveness under state/court friction (not merely having a benevolent ruler).
- **Anti-Spillover Rule (v4.1):** A single disaster (e.g., Russia 1812 or Varen Season 7) may affect multiple dimensions *only* where distinct dimension-specific evidence exists; it must not mechanically degrade unaffected dimensions such as `x1a` or `x4`.
- **Missing Sub-Dimension Rule (Empirical Bayes Partial Shrinkage):** If a sub-dimension lacks sufficient historical evidence (`None`), it is imputed rather than guessed at ceiling or floored at 5.0:
  $$S_{\text{obs}} = \left(\prod_{j \in \text{obs}} x_j^{w_j}\right)^{1 / \sum_{j \in \text{obs}} w_j}, \qquad \hat{x}_{\text{miss}} = \min\!\left(7.0,\; \frac{5.0 + S_{\text{obs}}}{2}\right)$$

#### Step 3: Bounded Multiplicative Context Adjustment ($K \in [-2, +2]$, $\pm 10\%$)
Context variables are scored on `[-2.0, +2.0]` (`0.0 = balanced/standard`):
- **`F`** (50%): Opposition commander and institutional quality in the fought domain/rules of engagement.
- **`H_qual`** & **`H_res`** (30% combined via 50/50 split): Initial army/fleet quality disadvantage (`H_qual`) separated explicitly from macro manpower/fiscal/industrial disadvantage (`H_res`).
- **`C_era`** (20%): Era-normalized operational scope and multi-theater/joint complexity.

$$H_{\text{exo}} = \frac{H_{\text{qual}} + H_{\text{res}}}{2}, \qquad K = 0.50 F + 0.30 H_{\text{exo}} + 0.20 C_{\text{era}}, \qquad S_{\text{ctx}} = S \cdot (1 + 0.05 K)$$

#### Step 4: Dual Reporting — Observed Performance vs. Shrinkage-Adjusted Overall
To avoid conflating observed career efficiency with small-sample evidentiary uncertainty, MCI-v4.1 reports two distinct quantities alongside raw independent campaign seasons ($N$, defined as *1 Theater × 1 Campaign Season at Army/Fleet-level independent command or above*):

$$\text{Observed Performance (Primary)} = \min\!\big(100,\; 10 \cdot S_{\text{ctx}}\big)$$

$$\text{Shrinkage-Adjusted Overall (Secondary)} = 10 \cdot \left[5 + \frac{N_{\text{eff}}}{N_{\text{eff}} + 2}\big(S_{\text{ctx}} - 5\big)\right], \qquad N_{\text{eff}} = \min(N, 6)$$

Note that at $K = 0, S = 10, N \ge 6$, the shrinkage factor reaches $6/8 = 0.75$ (mapping to `87.5`, or up to `95.0` algebraically when $K = +2$ because shrinkage applies to unclipped $S_{\text{ctx}}$). Crucially, for $S_{\text{ctx}} < 5.0$, shrinkage pulls scores *upward* toward the 50.0 baseline.

#### Step 5: Explicit Multi-Rater Panel Aggregation
Because geometric aggregation is nonlinear, taking the median of raw inputs *before* scoring differs slightly from averaging or taking the median of final rater scores. All tables below therefore report **both**:
1. **`Score-Wise Mean`**: Arithmetic mean of the three raters' final scores—the exact estimator whose reliability is measured by $\text{ICC}(2,3)$ (Koo & Li, 2016).
2. **`Comp-Wise Median`**: MCI score computed from the component-wise median of each raw variable (`x1a..N`) across the three labs (resistant to single-rater dimension outliers).

All calculations, figures, and tables in this manuscript are generated from unrounded floats by a single zero-dependency script (`reproduce_all.py`).

---

## 3. Phase 1 Pilot Study: Fresh-Chat Three-Lab Agreement (10 Legends, MCI-v4.0)

Three frontier models—**Gemini 4 Neon (Extra High)**, **Claude Fable 5.2 (Max)**, and **GPT-6.2 Astra (Extra High)**—independently rated 10 historical commanders (8 Land, 2 Naval) in fresh chat sessions blinded to other raters' scores using the verbatim `prompts/phase1_prompt_v40.txt` (MCI-v4.0). No formulas or prior rankings were provided. All three labs independently classified all 10 commanders as Evidence Tier A.

### Table 1: Phase 1 Three-Lab Ratings (Standardized Order: Neon / Fable / Astra)

| Commander | Domain | Neon Ovr | Fable Ovr | Astra Ovr | **Score Mean (Ovr)** | **Comp Median (Ovr)** | Spread | Raw $N$ (N/F/A) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Genghis Khan** | Land | 86.6 | 86.4 | 86.1 | **86.3** | 86.2 | **0.4** | 16 / 20 / 24 |
| **Gustavus Adolphus** | Land | 79.9 | 78.1 | 80.2 | **79.4** | 79.3 | 2.1 | 13 / 15 / 15 |
| **Yi Sun-sin** | Naval | 78.5 | 79.5 | 80.2 | **79.4** | 79.7 | 1.7 | 5 / 5 / 7 |
| **Prince Eugene of Savoy** | Land | 79.3 | 77.1 | 79.1 | **78.5** | 78.6 | 2.2 | 17 / 18 / 18 |
| **Timur (Tamerlane)** | Land | 75.6 | 73.2 | 78.7 | **75.8** | 75.2 | 5.5 | 25 / 30 / 38 |
| **Julius Caesar** | Land | 73.9 | 73.8 | 76.9 | **74.9** | 74.6 | 3.1 | 15 / 16 / 21 |
| **Alexander Suvorov** | Land | 75.5 | 74.2 | 73.9 | **74.6** | 76.4 | 1.6 | 5 / 6 / 6 |
| **Napoleon Bonaparte** | Land | 70.0 | 70.3 | 74.0 | **71.4** | 71.3 | 4.0 | 14 / 14 / 15 |
| **Admiral Tōgō Heihachirō** | Naval | 66.9 | 65.8 | 71.2 | **68.0** | 66.6 | 5.4 | 2 / 2 / 3 |
| **Erwin Rommel** | Land | 53.2 | 58.1 | 57.2 | **56.2** | 55.1 | 5.0 | 4 / 4 / 5 |

![Figure 1: Phase 1 Three-Lab Blind Agreement](figures/fig1_phase1_agreement.png)

**Phase 1 Reliability Summary (GRRAS-Compliant):**
- **Shrinkage-Adjusted Overall:** $\text{ICC}(2,1) = \mathbf{0.9489}$ (95% CI $[0.8341, 0.9865]$); $\text{ICC}(2,3) = \mathbf{0.9824}$ (95% CI $[0.9378, 0.9955]$); Kendall's $W = 0.952$; Mean Pairwise MAE = `2.07` points.
- **Observed Performance (`min(100, 10·S_ctx)`):** $\text{ICC}(2,1) = \mathbf{0.9488}$ (95% CI $[0.8572, 0.9859]$); $\text{ICC}(2,3) = \mathbf{0.9823}$ (95% CI $[0.9474, 0.9952]$); Mean Pairwise MAE = `2.64` points.
- **Pairwise Observed Performance (Signed Bias = Rater 2 − Rater 1):**
  - `Fable − Neon`: $r = 0.9735$, $\text{MAE} = 2.37$, Bias = `-0.53`
  - `Astra − Neon`: $r = 0.9741$, $\text{MAE} = 2.59$, Bias = `+1.65`
  - `Astra − Fable`: $r = 0.9525$, $\text{MAE} = 2.95$, Bias = `+2.18`
- **Campaign Count ($N$) Agreement:** Mean Pairwise MAE across raw $N$ was `2.40` seasons (largest divergence on Timur: `25 / 30 / 38` and Genghis Khan: `16 / 20 / 24`, both absorbed by the $N_{\text{eff}} = 6$ cap).
- **Fresh-Chat Contamination Check (Exploratory):** Prior to running Neon in a fresh chat, an earlier Neon score generated inside the iterative development session had rated Napoleon at `82.2` (creating a 12.0-point spread against Fable `70.3`). Running Neon in a fresh chat blinded to prior sessions reduced Napoleon's spread to `4.0` points (`70.0 / 70.3 / 74.0`). While a single fresh run cannot formally separate chat-history contamination from run-to-run stochastic variance, it underscores the necessity of fresh-chat protocols for LLM-as-a-rater studies.
- **Diagnostic Weakness Identified:** Across all 12 scored dimensions, `x6a` (Mean Pairwise MAE = `0.633`) and `x1b` (`0.533`) showed the highest inter-rater error—motivating the explicit `5.0 / 7.0 / 9.0` behavioral anchors added in **MCI-v4.1**.

---

## 4. Phase 2 Pre-Registered Validation (MCI-v4.1)

To evaluate construct validity, baseline calibration, anti-spillover discipline, and mid-tier/long-career naval performance without overfitting to Phase 1, five hypotheses (**H1–H5**) with explicit pass/fail thresholds were pre-registered (`preregistration/phase2_preregistration.md`) prior to collecting any Phase 2 scores (Nosek et al., 2018). The 8-case Phase 2 battery (`prompts/phase2_prompt_v41.txt`) comprised:
- **4 Controlled Synthetic Dossiers** (zero historical reputation): `[S1] General Kaelen` (disciplined strategist), `[S2] General Varen` (counterfactual twin identical to S1 for 6 seasons, suffering an unforced 900 km winter logistics catastrophe in Season 7), `[S3] Marshal Doric` (textbook `5.0` baseline commander), and `[S4] Admiral Talis` (short-war `N = 2` naval commander with superior hull/gunnery `H_qual < 0` but 1:3 numerical inferiority `H_res > 0`).
- **4 Non-Canonical Real Historical Commanders** spanning wide performance and career-length ranges: **Michiel de Ruyter** (long-career Dutch Naval admiral), **Archduke Charles of Austria**, **André Masséna**, and **George B. McClellan** (real-world mixed/baseline profile).

### 4.1 Primary Results & Real vs. Synthetic Decomposition

### Table 2: Phase 2 Observed Performance & Shrinkage-Adjusted Overall (Standardized Order: Neon / Fable / Astra)

| Case | Type | Domain | Neon Obs | Fable Obs | Astra Obs | **Score Mean (Obs)** | **Comp Median (Obs)** | Spread | Score Mean (Ovr) | Raw $N$ (N/F/A) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Michiel de Ruyter** | Real | Naval | 92.8 | 91.1 | 93.3 | **92.4** | 93.2 | 2.1 | 81.8 | 11 / 10 / 17 |
| **[S1] General Kaelen** | Synth | Land | 87.5 | 86.1 | 87.3 | **87.0** | 87.2 | 1.4 | 77.7 | 6 / 6 / 6 |
| **[S4] Admiral Talis** | Synth | Naval | 76.6 | 76.0 | 75.2 | **76.0** | 76.0 | 1.4 | 63.0 | 2 / 2 / 2 |
| **Archduke Charles** | Real | Land | 73.1 | 70.3 | 75.2 | **72.9** | 72.7 | 4.9 | 66.6 | 5 / 5 / 7 |
| **André Masséna** | Real | Land | 65.2 | 67.1 | 66.3 | **66.2** | 66.3 | 2.0 | 62.1 | 6 / 6 / 7 |
| **George B. McClellan** | Real | Land | 44.5 | 49.9 | 57.8 | **50.7** | 50.0 | **13.2** | 50.4 | 3 / 3 / 3 |
| **[S3] Marshal Doric** | Synth | Land | 50.0 | 50.0 | 50.0 | **50.0** | 50.0 | **0.0** | 50.0 | 4 / 4 / 4 |
| **[S2] General Varen** | Synth | Land | 40.9 | 40.8 | 42.5 | **41.4** | 41.3 | 1.7 | 43.5 | 7 / 7 / 7 |

![Figure 2: Phase 2 Pre-Registered Validation](figures/fig2_phase2_validation.png)

### Table 3: Phase 2 Reliability Split — All 8 vs. Real-4 vs. Synthetic-4 (Post-Hoc Exploratory Stratification)

| Subset | $n$ | $\text{ICC}(2,1)$ [95% CI] | $\text{ICC}(2,3)$ [95% CI] | Mean Pairwise MAE (Obs) | Kendall's $W$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **All Phase 2 Cases** | 8 | **0.9801** $[0.9366, 0.9956]$ | **0.9933** $[0.9779, 0.9985]$ | **2.23 pts** | 0.980 |
| **Synthetic Dossiers Only** | 4 | **0.9989** $[0.9940, 0.9999]$ | **0.9996** $[0.9980, 1.0000]$ | **0.75 pts** | 1.000 |
| **Real Commanders Only** | 4 | **0.9574** $[0.7863, 0.9970]$ | **0.9854** $[0.9169, 0.9990]$ | **3.70 pts** | 1.000 |

- **Key Diagnostic Finding:** Pairwise MAE on real historical commanders (`3.70` pts) is **4.9× larger** than on structured synthetic dossiers (`0.75` pts), even though all three labs produced the exact same ordinal rank ordering across the 4 real commanders ($\text{Kendall's } W = 1.000$). Reporting only the pooled $\text{ICC}(2,1) = 0.980$ without stratifying real vs. synthetic cases would overstate real-world precision.
- **Pairwise Observed Performance (All 8, Signed Bias = Rater 2 − Rater 1):**
  - `Fable − Neon`: $r = 0.9939$, $\rho = 1.0000$, $\text{MAE} = 1.72$, Bias = `+0.12`
  - `Astra − Neon`: $r = 0.9744$, $\rho = 0.9524$, $\text{MAE} = 2.53$, Bias = `+2.14`
  - `Astra − Fable`: $r = 0.9864$, $\rho = 0.9524$, $\text{MAE} = 2.42$, Bias = `+2.02`
- **Campaign Count ($N$) Agreement (Phase 2):** Overall $N$ MAE was `0.83` seasons, but note **Michiel de Ruyter** (`N = 11 / 10 / 17`): a 7-season historical counting disagreement was completely masked in `Shrinkage-Adjusted Overall` because all three values exceeded $N_{\text{eff}} = 6$.

---

### 4.2 Pre-Registered Hypothesis Verdicts (H1–H5)

| ID | Pre-Registered Criterion | Observed Result | Verdict | Calibrated Scope of Inference |
| :---: | :--- | :--- | :---: | :--- |
| **H1** | `[S3] Doric` Panel Obs $\in [46.0, 54.0]$ | **`50.00`** (`50.0 / 50.0 / 50.0`) | **PASS** | Confirms zero grade-school inflation when an explicit baseline dossier is supplied (prompt included the 5.0 anchor definition). |
| **H2** | `S1 − S2 ≥ 10.0`, `dx1a, dx4 ≤ 0.8`, $\ge 3$ targeted drops $\ge 1.5$ | Gap **`45.92`**, **`dx1a = 0.0`**, **`dx4 = 0.0`**, targeted drops `x1b(-5.5), x2(-4.5), x3(-7.0), x6a(-5.2)` | **PASS** | Direct evidence that all three labs enforced the Anti-Spillover Rule in a controlled twin pair; individual anchor effects are bundled inside the multi-dimension perturbation. |
| **H3** | `[S4] Talis` `H_qual < 0` and `H_res ≥ +0.8` across all 3 labs | Neon `(-1.5, +1.5)`, Fable `(-1.5, +1.6)`, Astra `(-1.5, +2.0)` | **PASS** | Strong confirmation that raters cleanly separate opposing signs for starting equipment/training advantage vs. numerical inferiority. |
| **H4** | `McClellan ∈ [42.0, 62.0]` and `de Ruyter − McClellan ≥ 10.0` | McClellan **`50.00`**, de Ruyter **`93.18`**, Gap **`43.19`** | **PASS** | Demonstrates that a long-career naval commander achieves apex scores in MCI and real mixed commanders do not inflate above baseline; cross-domain comparisons remain confounded by era/mission. |
| **H5** | $\text{ICC}(2,1) \ge 0.85$, $\text{ICC}(2,3) \ge 0.94$, `MAE(x1b), MAE(x6a) < 0.80` | $\text{ICC}(2,1) = \mathbf{0.9801}$, $\text{ICC}(2,3) = \mathbf{0.9933}$, `MAE(x1b) = 0.392`, `MAE(x6a) = 0.333` | **PASS** | Meets all pre-registered reliability thresholds; causal attribution of MAE reduction specifically to v4.1 anchors requires future A/B testing on identical dossiers. |

---

### 4.3 Post-Hoc Case Study: Exact Log-Decomposition of George B. McClellan

George B. McClellan (`Neon 44.52` vs. `Fable 49.94` vs. `Astra 57.75`; spread `13.23` points) accounted for **49.5%** of all pairwise absolute error across the entire Phase 2 study. Furthermore, McClellan's `Comp-Wise Median` (`50.0`) coincided with Marshal Doric's (`50.0`) despite radically different inter-rater uncertainty (`44.5–57.8` vs. `50.0–50.0`), illustrating why individual rater distributions must always be reported alongside panel summaries.

Because neither score hit the 100-point ceiling, the exact log ratio $\ln(\text{Obs}_{\text{Astra}} / \text{Obs}_{\text{Neon}}) = +0.2602$ decomposes additively without residual (verification sum error $= 4.44 \times 10^{-16}$):

### Table 4: Exact Multiplicative Log-Decomposition of George B. McClellan (`Astra − Neon = +13.23 pts`)

| Component | Weight ($w_j$) | Neon | Astra | Log Contrib. | Share of Gap | Approx. Pts | Primary Cause of Divergence |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`x2`** (Ops/Logistics/Intel) | 0.220 | 4.50 | 5.80 | `+0.0558` | **21.5%** | **+2.84** | Same facts, different weighting: Neon penalized intelligence paranoia heavily; Astra credited amphibious logistics & reorganization. |
| **`x4`** (Force Reform/Innov.) | 0.120 | 5.00 | 7.50 | `+0.0487` | **18.7%** | **+2.47** | **Rubric boundary ambiguity:** Fable (`7.5`) and Astra (`7.5`) credited building the Army of the Potomac in *both* `x4` and `x5`; Neon placed it strictly in `x5`. |
| **`x6b`** (Civil-Military) | 0.065 | 2.00 | 3.50 | `+0.0364` | **14.0%** | **+1.85** | **Log-scale floor sensitivity:** Both agreed Lincoln friction was severe, yet `2.0` vs. `3.5` produces a large ratio (`1.75×`) under geometric aggregation. |
| **`x1a`** (Tactics) | 0.100 | 3.50 | 4.80 | `+0.0316` | **12.1%** | **+1.61** | Piecemeal Antietam execution (Neon `3.5`) vs. competent defensive withdrawals (Astra `4.8`). |
| **`x6a`** (Crisis Control) | 0.065 | 4.50 | 6.50 | `+0.0239` | 9.2% | +1.22 | Seven Days panic vs. post-Second Bull Run rally. |
| **`x3`** (Grand Strategy) | 0.200 | 4.00 | 4.50 | `+0.0236` | 9.1% | +1.20 | Stopping Lee's Maryland invasion weighed slightly higher by Astra. |
| **`x1b`** (Force Preservation) | 0.100 | 4.00 | 5.00 | `+0.0223` | 8.6% | +1.13 | Abandoning Richmond push penalized more sharply by Neon. |
| **`x5`** (Command/Cohesion) | 0.130 | 7.50 | 8.50 | `+0.0163` | 6.3% | +0.83 | High agreement that troop training & morale were strong. |
| **Context (`K`)** | — | +0.47 | +0.51 | `+0.0017` | **0.7%** | **+0.09** | Virtually identical strategic context assessment across labs. |

![Figure 3: Exact Log-Decomposition of George B. McClellan Disagreement](figures/fig3_mcclellan_decomposition.png)

This decomposition reveals two actionable improvements for future versions (`v4.2`): (1) explicitly partitioning **Army Creation/Training** (`x5`) from **Doctrinal/Tactical Innovation** (`x4`) so raters do not split credit inconsistently, and (2) adding explicit `2.0 / 3.5` low-end anchors because geometric aggregation magnifies absolute differences near the scale floor.

---

### 4.4 Per-Dimension Agreement Comparison & OECD Sensitivity Analysis

Across the two phases, mean pairwise MAE on the two targeted dimensions declined from `0.533` to `0.392` (`x1b`, −26%) and from `0.633` to `0.333` (`x6a`, −47%), while all 12 scored dimensions in Phase 2 remained within `0.117–0.625` MAE. Because Phase 1 and Phase 2 used distinct case sets (including 4 structured synthetic dossiers in Phase 2), this decline is reported as an **observational comparison** rather than causal proof of the anchors alone.

![Figure 4: Per-Dimension Mean Pairwise MAE Comparison](figures/fig4_mae_comparison.png)

### Table 5: OECD/JRC Sensitivity Analysis (Phase 2 Component-Wise Median, Unrounded Floats)

| Case | Main MCI-v4.1 | Equal Weights | Additive Linear | No Context (`K = 0`) | Notable Point Shift |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Michiel de Ruyter** | **93.18** | 92.71 | 93.21 | 87.62 | Removing context (`K = +1.27`) drops de Ruyter **−5.56 pts** |
| **[S1] General Kaelen** | **87.21** | 86.36 | 87.31 | 84.55 | Stable across all specifications (`±2.7`) |
| **[S4] Admiral Talis** | **76.00** | 74.24 | 76.50 | 75.44 | Equal weights drops `−1.76` (low `x4/x5` weighted higher) |
| **Archduke Charles** | **72.73** | 73.18 | 73.17 | 67.85 | Removing high opposition context (`F = +1.8`) drops **−4.88 pts** |
| **André Masséna** | **66.33** | 65.53 | 66.37 | 63.48 | Stable across weighting & functional form |
| **[S3] Marshal Doric** | **50.000** | 50.000 | 50.000 | 50.000 | Exact `50.000` invariant under all four models |
| **George B. McClellan** | **49.997** | 51.68 | 51.99 | 48.62 | Additive lifts McClellan `+2.00` (masks `x6b = 2.5` low outlier) |
| **[S2] General Varen** | **41.29** | 43.31 | 45.39 | 39.83 | **Additive lifts Varen `+4.10`**, proving geometric penalty bites on flawed profiles |
| **Spearman $\rho$ vs. Main** | `1.000` | **`0.976`** | **`0.976`** | **`1.000`** | Only 1 swap: Doric (`50.000`) vs. McClellan (`49.997` → `51.7–52.0`) |

---

## 5. Limitations & Phase 3 Research Roadmap

Consistent with transparent methods reporting (OECD, 2008; Kottner et al., 2011; Nosek et al., 2018), five major limitations bound the interpretation of this study:

1. **Absence of Human Historian Ground Truth:** All ratings in Phases 1–2 derive from frontier LLMs. High inter-LLM agreement ($\text{ICC}(2,1) = 0.949\text{–}0.980$) demonstrates convergent reliability across independent labs, *not* proven historical truth.
2. **Shared Pretraining Priors & Reputation Effects:** While models were blinded to each other's scores in fresh chats, real commanders' names remained visible. Independent labs trained on overlapping historical corpora may share historiographical biases across regions and eras (cf. HiST-LLM, NeurIPS 2024). Our synthetic counterfactuals (S1–S4) partially isolate evidence reading from reputation, but real-world cases exhibit ~5× higher disagreement (`MAE 3.70` vs. `0.75`).
3. **Regional & Era Coverage of Phase 2 Real Cases:** All four real commanders in Phase 2 came from modern European and American history (17th–19th centuries). Generalizability across ancient, Asian, African, and Middle Eastern primary-source environments requires dedicated testing.
4. **Fixed Model Selection & Non-Causal Phase Comparison:** The three models were purposively selected as top-tier reasoning systems; inference to smaller or future models is untested. Likewise, the Phase 1 → Phase 2 MAE reduction conflated rubric anchor upgrades with a new case set.
5. **Rubric Boundary & Low-End Sensitivity:** The McClellan log-decomposition exposed residual boundary overlap between `x4` and `x5` as well as heightened ratio sensitivity near the `2.0–3.5` floor.

**Recommended Phase 3 Confirmatory Design:** A fixed-dossier validation study curated by domain-specialist human historians featuring (a) named vs. anonymized dossier randomization (with name-identification rate reported), (b) ≥2 independent human historians scoring alongside the three LLM labs, (c) broad non-Western, ancient, and mediocre-commander representation, and (d) A/B testing of rubric versions on identical evidence dossiers.

---

## References

- Arsht, E. (2018). *Napoleon was the Best General Ever, and the Math Proves it*. Towards Data Science / Medium.
- Bland, J. M., & Altman, D. G. (1986). Statistical methods for assessing agreement between two methods of clinical measurement. *The Lancet*, 327(8476), 307–310.
- Dupuy, T. N. (1987). *Understanding War: History and Theory of Combat*. Paragon House.
- Koo, T. K., & Li, M. Y. (2016). A guideline of selecting and reporting intraclass correlation coefficients for reliability research. *Journal of Chiropractic Medicine*, 15(2), 155–163.
- Kottner, J., et al. (2011). Guidelines for Reporting Reliability and Agreement Studies (GRRAS) were proposed. *Journal of Clinical Epidemiology*, 64(1), 96–106.
- McGraw, K. O., & Wong, S. P. (1996). Forming inferences about some intraclass correlation coefficients. *Psychological Methods*, 1(1), 30–46.
- NeurIPS Datasets & Benchmarks Track (2024). *HiST-LLM: Evaluating Historical Knowledge and Regional Bias in Large Language Models*.
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C., & Mellor, D. T. (2018). The preregistration revolution. *Proceedings of the National Academy of Sciences*, 115(11), 2600–2606.
- OECD / European Union JRC (2008). *Handbook on Constructing Composite Indicators: Methodology and User Guide*. OECD Publishing.
