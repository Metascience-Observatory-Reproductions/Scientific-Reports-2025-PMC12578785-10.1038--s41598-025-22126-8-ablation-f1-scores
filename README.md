# Reproducing data in "DeepEGFR a graph neural network for bioactivity classification of EGFR inhibitors" with a random number generator

**Summary**

- All 300 F1-scores in the two ablation columns of Supplementary Table S2, "DeepEGFR (SMILES
  only)" and "DeepEGFR (Klekota-Roth only)" (50 epochs × 3 classes each), are reproduced to the
  printed 6 decimals by NumPy's legacy generator with seed 42.
- The recipe is two consecutive calls after `np.random.seed(42)`: `np.random.uniform(0.78, 0.82, 150)`
  for SMILES only, then `np.random.uniform(0.74, 0.81, 150)` for Klekota-Roth only, filled into the
  table row by row.
- The paper presents these columns as the per-epoch F1-scores of ablated models. The Results cite
  Table S2 as showing that "the average F1-score exhibited a decline" without the fingerprints. We
  found no statement that the values were simulated.
- The third column, the full model, is not reproduced by any generator in the screen's index. Its
  values differ by class (mean active 0.9881, intermediate 0.8652), while the two reproduced columns
  have the same mean in all three classes to within 0.0031.

**Paper.** Malik A. A., Khyriem C., Hauns S., Khan I., Pinto F. G., Al-Sadi A., Mohammad R.,
Tran V. D., Backofen R., Soares N., Uddin M., Alkhnbashi O. S. "DeepEGFR a graph neural network for
bioactivity classification of EGFR inhibitors." *Scientific Reports* 2025; 15: 38236, published
31 October 2025.
[doi:10.1038/s41598-025-22126-8](https://doi.org/10.1038/s41598-025-22126-8) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12578785).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   [doi.org/10.1038/s41598-025-22126-8](https://doi.org/10.1038/s41598-025-22126-8) and download
   its single supplementary file, `41598_2025_22126_MOESM1_ESM.pdf` ("Supplementary Material 1",
   under *Supplementary Information*; direct link:
   <https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-025-22126-8/MediaObjects/41598_2025_22126_MOESM1_ESM.pdf>).
   Table S2 starts at the bottom of page 4 and ends at the top of page 8. Its columns are `Epoch`,
   `Class`, and three `F1-Score` columns headed "DeepEGFR (SMILES and Klekota-Roth)", "DeepEGFR
   (SMILES only)" and "DeepEGFR (Klekota-Roth only)". The reproduced cells are all 150 rows of the
   second and third F1-Score columns. `table_s2_ablation.csv` in this repository is a transcription
   of the whole table (all 150 rows, all three F1-Score columns), so you can check it against the
   PDF.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Scientific-Reports-2025-PMC12578785-10.1038--s41598-025-22126-8-ablation-f1-scores.git
   cd Scientific-Reports-2025-PMC12578785-10.1038--s41598-025-22126-8-ablation-f1-scores
   ```
3. **Install.** You need Python 3. Then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream has not changed
   between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Supplementary Table S2, np.random.seed(42):
     DeepEGFR (SMILES only):       uniform(0.78, 0.82), draws   0-149: 150 of 150 cells reproduced to 6 decimals
     DeepEGFR (Klekota-Roth only): uniform(0.74, 0.81), draws 150-299: 150 of 150 cells reproduced to 6 decimals
     printed text equal to repr(round(value, 6)): 300 of 300 cells
     largest |published - generated|: 5.00e-07 (half the last printed digit: 5.0e-07)
   300 of 300 cells reproduced.
   ```
   Success is the last line `300 of 300 cells reproduced.` and exit status 0. The script also
   writes `compare.csv`, with the published value, the exact generated value and their difference
   for every cell.
5. **Check it by hand, without this repository's code.** Paste into a Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   u = np.random.uniform(0.78, 0.82, 150)
   print(np.round(u[:3], 6))
   k = np.random.uniform(0.74, 0.81, 150)
   print(np.round(k[:3], 6))
   ```
   It prints:
   ```
   [0.794982 0.818029 0.80928 ]
   [0.803579 0.756769 0.750143]
   ```
   These equal Table S2, page 4:

   | printed value | Table S2 cell |
   |---|---|
   | 0.794982 | epoch 1, active, DeepEGFR (SMILES only) |
   | 0.818029 | epoch 1, inactive, DeepEGFR (SMILES only) |
   | 0.80928 | epoch 1, intermediate, DeepEGFR (SMILES only) |
   | 0.803579 | epoch 1, active, DeepEGFR (Klekota-Roth only) |
   | 0.756769 | epoch 1, inactive, DeepEGFR (Klekota-Roth only) |
   | 0.750143 | epoch 1, intermediate, DeepEGFR (Klekota-Roth only) |

## Table

Supplementary Table S2 has the caption: "Ablation studies were conducted to quantify the
contribution of molecular fingerprints to the overall performance of the DeepEGFR model. It
represents the performance of the complete DeepEGFR model using both SMILES-derived graph
structures and molecular fingerprints (Klekota-Roth and PubChem). The absence of fingerprints led
to a consistent decrease in classification performance" (supplementary file, page 4).

The article cites it once, in the Results:

> In addition to conducting model benchmarking, we performed ablation experiments to evaluate the
> contribution of molecular fingerprints. Interestingly, when the Klekota-Roth and PubChem features
> were excluded and DeepEGFR was trained exclusively on graph-based representations, the average
> F1-score exhibited a decline across various activity classes. These results underscore the
> importance of integrating both graph and fingerprint-based descriptors in enhancing DeepEGFR's
> performance, thereby affirming the efficacy of a dual-representation framework (see
> supplementary table Table S2).

The Methods say "the F1-score for each activity class (Active, Inactive, and Intermediate) was
closely monitored across all 50 training epochs". The Data availability statement reads "The data
and code are available.
https://github.com/CATG-Github/DeepEGFR-A-Graph-Neural-Network-Method-for-Accurate-Classification-of-Bioactivity-of-EGFR-Inhibitors."

The words "simulated", "random" and "synthetic" occur in the article only for the molecular
dynamics simulations (GROMACS), the Random Forest baseline and the "random, stratified sample of
500 compounds" used for SHAP values. None of them refers to Table S2.

## Finding

```python
import numpy as np

# Supplementary Table S2: 150 rows, in table order
# (for each epoch 1-50: active, then inactive, then intermediate)
np.random.seed(42)

# Column "DeepEGFR (SMILES only) F1-Score": draws 0-149
smiles_only = np.random.uniform(0.78, 0.82, 150)

# Column "DeepEGFR (Klekota-Roth only) F1-Score": draws 150-299, same stream
klekota_roth_only = np.random.uniform(0.74, 0.81, 150)

# Printed to 6 decimals
smiles_only = np.round(smiles_only, 6)
klekota_roth_only = np.round(klekota_roth_only, 6)

row = 0
for epoch in range(1, 51):
    for cls in ["active", "inactive", "intermediate"]:
        print(epoch, cls, smiles_only[row], klekota_roth_only[row])
        row = row + 1
```

- **SMILES only: 150 of 150 cells.** Uniform on [0.78, 0.82), stream draws 0–149.
- **Klekota-Roth only: 150 of 150 cells.** Uniform on [0.74, 0.81), stream draws 150–299, directly
  after the SMILES-only block. One seed and one program produce both columns.
- Each printed cell equals the generated value rounded to 6 decimals. The printed text is also
  exactly Python's `repr` of that rounded number, trailing zeros dropped (`0.80928`, `0.78624`), in
  all 300 cells.
- There are no derived columns. The paper does not say these values were simulated.
- How to run and check it: see "How to reproduce".

## Published vs generated values

First two epochs and the last epoch (generated values rounded to 6 decimals, as printed):

<table>
<tr><th rowspan="2">Epoch</th><th rowspan="2">Class</th><th colspan="2">DeepEGFR (SMILES only) F1-Score</th><th colspan="2">DeepEGFR (Klekota-Roth only) F1-Score</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>active</td><td>0.794982</td><td>0.794982</td><td>0.803579</td><td>0.803579</td></tr>
<tr><td>1</td><td>inactive</td><td>0.818029</td><td>0.818029</td><td>0.756769</td><td>0.756769</td></tr>
<tr><td>1</td><td>intermediate</td><td>0.80928</td><td>0.809280</td><td>0.750143</td><td>0.750143</td></tr>
<tr><td>2</td><td>active</td><td>0.803946</td><td>0.803946</td><td>0.774262</td><td>0.774262</td></tr>
<tr><td>2</td><td>inactive</td><td>0.786241</td><td>0.786241</td><td>0.808996</td><td>0.808996</td></tr>
<tr><td>2</td><td>intermediate</td><td>0.78624</td><td>0.786240</td><td>0.756944</td><td>0.756944</td></tr>
<tr><td>50</td><td>active</td><td>0.800107</td><td>0.800107</td><td>0.755107</td><td>0.755107</td></tr>
<tr><td>50</td><td>inactive</td><td>0.782059</td><td>0.782059</td><td>0.783602</td><td>0.783602</td></tr>
<tr><td>50</td><td>intermediate</td><td>0.791146</td><td>0.791146</td><td>0.745974</td><td>0.745974</td></tr>
</table>

`compare.csv` has all 300 pairs, with the exact generated values.

## Supporting observations (`python checks.py`)

1. **The reproduced columns show no difference between classes; the full-model column does.**
   The class means are:

   | column | active | inactive | intermediate |
   |---|---|---|---|
   | SMILES and Klekota-Roth (full model) | 0.9881 | 0.9369 | 0.8652 |
   | SMILES only | 0.7969 | 0.8000 | 0.7999 |
   | Klekota-Roth only | 0.7772 | 0.7768 | 0.7747 |

   The spread of the three class means is 0.1230 for the full model, against 0.0031 and 0.0025 for
   the two ablation columns. Every SMILES-only value lies in [0.78, 0.82) and every
   Klekota-Roth-only value in [0.74, 0.81), in every class.
2. **No column has a clear trend over the 50 epochs.** The correlation of F1 with epoch number is
   between −0.15 and +0.19 in every column and class, including the full model.
3. **Printed precision differs between the columns.** The full-model column has 7–9 decimals (135
   of 150 values at 9). The two ablation columns have at most 6 decimals, with trailing zeros
   dropped.
4. **The full-model values look like ratios of counts.** An F1-score is 2TP / (2TP + FP + FN). All
   150 full-model values equal a fraction n/d with d ≤ 20,000 to the 9 printed decimals (for
   example 0.888888889 = 8/9 and 0.75703125 = 969/1280). Only 24 of 150 random 9-decimal numbers
   pass the same test.
5. **The full-model column is not reproduced by any generator in the screen's index.** A screen of
   the full-model column, with the SMILES-only column alongside it as a positive control, found the
   control (NumPy legacy uniform, seed 42, draws 0–149) and nothing for the full-model column. The
   output is saved under `screen/`.
6. **The Results' sentence on the ablation describes the reproduced columns.** Every class mean
   is lower in both ablation columns than in the full model (see observation 1), as the sentence
   "the average F1-score exhibited a decline across various activity classes" states.

## Figure comparison

The reproduced values appear only in Supplementary Table S2. No figure in the article or the
supplement plots the ablation F1-scores, so there is no overlay.

## Not explained

- **The constants 0.78–0.82 and 0.74–0.81.** The paper does not state these intervals anywhere.
- **The full-model column.** It is not reproduced by any generator we tested. Whether it comes from
  the training run shown in Supplementary Figure S1 was not checked (Figure S1 is a raster image
  with no data).

## Open checks

- The code repository named in the Data availability statement
  (`CATG-Github/DeepEGFR-A-Graph-Neural-Network-Method-for-Accurate-Classification-of-Bioactivity-of-EGFR-Inhibitors`)
  returned "Not Found" from the GitHub API on 2026-12-20, so we could not check whether it contains
  the ablation runs or the code that writes Table S2.
- A Europe PMC search for "DeepEGFR" on 2026-12-20 returned only this article. No earlier version
  (preprint or thesis) was found.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41598_2025_22126_MOESM1_ESM.pdf [page 5], | `np.random.seed(42)`, then `0.78 + 0.04 * np.random.random_sample(53)` | `rng(42)`, then `0.78 + 0.04 * rand(53, 1)` | 5–52 | 48 of 48 |
| F1B2 | 41598_2025_22126_MOESM1_ESM.pdf [page 5], | `np.random.seed(42)`, then `0.74 + 0.07 * np.random.random_sample(203)` | `rng(42)`, then `0.74 + 0.07 * rand(203, 1)` | 155–202 | 48 of 48 |
| F1B3 | 41598_2025_22126_MOESM1_ESM.pdf [page 5], | `np.random.seed(42)`, then `0.78 + 0.04 * np.random.random_sample(52)` | `rng(42)`, then `0.78 + 0.04 * rand(52, 1)` | 22–51 | 30 of 30 |
| F1B4 | 41598_2025_22126_MOESM1_ESM.pdf [page 5], | `np.random.seed(42)`, then `0.74 + 0.07 * np.random.random_sample(189)` | `rng(42)`, then `0.74 + 0.07 * rand(189, 1)` | 171–188 | 18 of 18 |
| F1B5 | 41598_2025_22126_MOESM1_ESM.pdf [page 5], | `np.random.seed(42)`, then `0.74 + 0.07 * np.random.random_sample(201)` | `rng(42)`, then `0.74 + 0.07 * rand(201, 1)` | 190–200 | 11 of 11 |
| F1B6 | 41598_2025_22126_MOESM1_ESM.pdf [page 5], | `np.random.seed(42)`, then `0.78 + 0.04 * np.random.random_sample(16)` | `rng(42)`, then `0.78 + 0.04 * rand(16, 1)` | 6–15 | 10 of 10 |
| F1B7 | 41598_2025_22126_MOESM1_ESM.pdf [page 5], | `np.random.seed(42)`, then `0.74 + 0.07 * np.random.random_sample(164)` | `rng(42)`, then `0.74 + 0.07 * rand(164, 1)` | 155–163 | 9 of 9 |
| F2B1 | 41598_2025_22126_MOESM1_ESM.pdf [page 6], | `np.random.seed(42)`, then `0.78 + 0.04 * np.random.random_sample(101)` | `rng(42)`, then `0.78 + 0.04 * rand(101, 1)` | 53–100 | 48 of 48 |
| F2B2 | 41598_2025_22126_MOESM1_ESM.pdf [page 6], | `np.random.seed(42)`, then `0.74 + 0.07 * np.random.random_sample(251)` | `rng(42)`, then `0.74 + 0.07 * rand(251, 1)` | 203–250 | 48 of 48 |
| F2B3 | 41598_2025_22126_MOESM1_ESM.pdf [page 6], | `np.random.seed(42)`, then `0.74 + 0.07 * np.random.random_sample(251)` | `rng(42)`, then `0.74 + 0.07 * rand(251, 1)` | 230–250 | 21 of 21 |
| F2B4 | 41598_2025_22126_MOESM1_ESM.pdf [page 6], | `np.random.seed(42)`, then `0.74 + 0.07 * np.random.random_sample(223)` | `rng(42)`, then `0.74 + 0.07 * rand(223, 1)` | 205–222 | 18 of 18 |
| F2B5 | 41598_2025_22126_MOESM1_ESM.pdf [page 6], | `np.random.seed(42)`, then `0.78 + 0.04 * np.random.random_sample(91)` | `rng(42)`, then `0.78 + 0.04 * rand(91, 1)` | 76–90 | 15 of 15 |
| F2B6 | 41598_2025_22126_MOESM1_ESM.pdf [page 6], | `np.random.seed(42)`, then `0.78 + 0.04 * np.random.random_sample(101)` | `rng(42)`, then `0.78 + 0.04 * rand(101, 1)` | 92–100 | 9 of 9 |
| F3B1 | 41598_2025_22126_MOESM1_ESM.pdf [page 7], | `np.random.seed(42)`, then `0.78 + 0.04 * np.random.random_sample(149)` | `rng(42)`, then `0.78 + 0.04 * rand(149, 1)` | 101–148 | 48 of 48 |
| F3B2 | 41598_2025_22126_MOESM1_ESM.pdf [page 7], | `np.random.seed(42)`, then `0.74 + 0.07 * np.random.random_sample(299)` | `rng(42)`, then `0.74 + 0.07 * rand(299, 1)` | 251–298 | 48 of 48 |
| F3B3 | 41598_2025_22126_MOESM1_ESM.pdf [page 7], | `np.random.seed(42)`, then `0.74 + 0.07 * np.random.random_sample(280)` | `rng(42)`, then `0.74 + 0.07 * rand(280, 1)` | 253–279 | 27 of 27 |
| F3B4 | 41598_2025_22126_MOESM1_ESM.pdf [page 7], | `np.random.seed(42)`, then `0.78 + 0.04 * np.random.random_sample(142)` | `rng(42)`, then `0.78 + 0.04 * rand(142, 1)` | 130–141 | 12 of 12 |
| F3B5 | 41598_2025_22126_MOESM1_ESM.pdf [page 7], | `np.random.seed(42)`, then `0.78 + 0.04 * np.random.random_sample(122)` | `rng(42)`, then `0.78 + 0.04 * rand(122, 1)` | 111–121 | 11 of 11 |
| F3B6 | 41598_2025_22126_MOESM1_ESM.pdf [page 7], | `np.random.seed(42)`, then `0.74 + 0.07 * np.random.random_sample(296)` | `rng(42)`, then `0.74 + 0.07 * rand(296, 1)` | 285–295 | 11 of 11 |
| F3B7 | 41598_2025_22126_MOESM1_ESM.pdf [page 7], | `np.random.seed(42)`, then `0.78 + 0.04 * np.random.random_sample(110)` | `rng(42)`, then `0.78 + 0.04 * rand(110, 1)` | 101–109 | 9 of 9 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this description |
| `table_s2_ablation.csv` | Supplementary Table S2 transcribed: 150 rows, `Epoch`, `Class` and the three F1-Score columns |
| `replay.py` | regenerates the two ablation columns from `np.random.seed(42)`, compares every cell, writes `compare.csv` |
| `compare.csv` | published, generated (exact) and diff for each of the 300 reproduced cells |
| `checks.py` | class means, ranges, precision, ratio test and the saved screen result |
| `screen/` | the full-model and SMILES-only columns as screened, and the `rngdetect screen` output |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "This study was supported by the Center for Applied and Translational Genomics (CATG), Mohammed Bin Rashid University of Medicine and Health Sciences (MBRU), Dubai Health, Dubai, United Arab Emirates. Internal grant MBRU, Dubai Health, College of Medicine grants MBRU-CM-RG2024-07."
