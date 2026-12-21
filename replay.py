"""Regenerate the two ablation columns of Supplementary Table S2 from np.random.seed(42).

Paper: "DeepEGFR a graph neural network for bioactivity classification of EGFR inhibitors",
Scientific Reports 15, 38236 (2025). https://doi.org/10.1038/s41598-025-22126-8

Supplementary Table S2 (file 41598_2025_22126_MOESM1_ESM.pdf, pages 4-8; transcribed in
table_s2_ablation.csv) lists 150 rows (epochs 1-50 x classes active, inactive, intermediate)
and three F1-score columns. One seeded stream produces, in this order:
  1. "DeepEGFR (SMILES only)":       np.random.uniform(0.78, 0.82, 150)   draws   0-149
  2. "DeepEGFR (Klekota-Roth only)": np.random.uniform(0.74, 0.81, 150)   draws 150-299
each rounded to 6 decimals. The rows are filled in table order (epoch 1 active, epoch 1 inactive,
epoch 1 intermediate, epoch 2 active, ...).

Run:  python replay.py      (numpy only; writes compare.csv; exits non-zero on any mismatch)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SMILES = "DeepEGFR (SMILES only) F1-Score"
KR = "DeepEGFR (Klekota-Roth only) F1-Score"

# ============================ the generating recipe ============================
np.random.seed(42)                                   # seeded once
generated = {
    SMILES: np.random.uniform(0.78, 0.82, 150),      # draws 0-149
    KR: np.random.uniform(0.74, 0.81, 150),          # draws 150-299
}

# ====================== compare with the published table ======================
published = list(csv.DictReader(open(HERE / "table_s2_ablation.csv", encoding="utf-8")))
assert len(published) == 150

out_rows = []
counts = {SMILES: 0, KR: 0}
text_counts = {SMILES: 0, KR: 0}
max_diff = 0.0
for i, row in enumerate(published):
    out = {"row": i + 1, "Epoch": row["Epoch"], "Class": row["Class"]}
    for col, short in [(SMILES, "smiles_only"), (KR, "klekota_roth_only")]:
        g = float(generated[col][i])
        p_text = row[col]
        p = float(p_text)
        # reproduced at the printed precision: the generated value rounded to 6 decimals
        if round(g, 6) == p:
            counts[col] += 1
        # the printed text is also exactly Python's repr of the rounded value (trailing zeros dropped)
        if repr(round(g, 6)) == p_text:
            text_counts[col] += 1
        d = p - g
        max_diff = max(max_diff, abs(d))
        out[f"{short}_published"] = p_text
        out[f"{short}_generated"] = repr(g)
        out[f"{short}_diff"] = "0" if d == 0 else f"{d:.2e}"
    out_rows.append(out)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
    w.writeheader()
    w.writerows(out_rows)

total = sum(counts.values())
print("Supplementary Table S2, np.random.seed(42):")
print(f"  DeepEGFR (SMILES only):       uniform(0.78, 0.82), draws   0-149: "
      f"{counts[SMILES]} of 150 cells reproduced to 6 decimals")
print(f"  DeepEGFR (Klekota-Roth only): uniform(0.74, 0.81), draws 150-299: "
      f"{counts[KR]} of 150 cells reproduced to 6 decimals")
print(f"  printed text equal to repr(round(value, 6)): {sum(text_counts.values())} of 300 cells")
print(f"  largest |published - generated|: {max_diff:.2e} (half the last printed digit: 5.0e-07)")
print(f"{total} of 300 cells reproduced.")
sys.exit(0 if total == 300 else 1)
