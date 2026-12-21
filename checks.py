"""Consistency checks on Supplementary Table S2 that need no random-number generator.

Reads table_s2_ablation.csv (the transcribed table) and the saved rngdetect screen output under
screen/. Prints numbered observations.

Run:  python checks.py      (numpy only)
"""

import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
FULL = "DeepEGFR (SMILES and Klekota-Roth) F1-Score"
SMILES = "DeepEGFR (SMILES only) F1-Score"
KR = "DeepEGFR (Klekota-Roth only) F1-Score"
CLASSES = ["active", "inactive", "intermediate"]

rows = list(csv.DictReader(open(HERE / "table_s2_ablation.csv", encoding="utf-8")))
col = {c: np.array([float(r[c]) for r in rows]) for c in (FULL, SMILES, KR)}
cls = np.array([r["Class"] for r in rows])

# 1. Table layout
epochs = sorted({int(r["Epoch"]) for r in rows})
print(f"1. Table S2 has {len(rows)} rows: epochs {epochs[0]}-{epochs[-1]} x "
      f"{len(CLASSES)} classes, in order epoch, then active/inactive/intermediate.")

# 2. Ranges and per-class means
print("2. Range and per-class mean of each column:")
for c in (FULL, SMILES, KR):
    v = col[c]
    means = ", ".join(f"{k} {v[cls == k].mean():.4f}" for k in CLASSES)
    print(f"   {c}: min {v.min():.6f}, max {v.max():.6f}; mean {means}; all rows {v.mean():.4f}")

# 3. The two ablation columns stay inside the recipe's interval in every class;
#    the full-model column has a class structure.
s_in = np.all((col[SMILES] >= 0.78) & (col[SMILES] < 0.82))
k_in = np.all((col[KR] >= 0.74) & (col[KR] < 0.81))
print(f"3. Every SMILES-only value lies in [0.78, 0.82): {s_in}; every Klekota-Roth-only value "
      f"lies in [0.74, 0.81): {k_in}.")
spread = {c: max(col[c][cls == k].mean() for k in CLASSES) - min(col[c][cls == k].mean() for k in CLASSES)
          for c in (FULL, SMILES, KR)}
print(f"   Spread of the three class means: full model {spread[FULL]:.4f}, "
      f"SMILES only {spread[SMILES]:.4f}, Klekota-Roth only {spread[KR]:.4f}.")
low_full = int(np.sum(col[FULL] < 0.78))
print(f"   Full-model rows below 0.78: {low_full} (classes: "
      f"{', '.join(f'{k} {int(np.sum((col[FULL] < 0.78) & (cls == k)))}' for k in CLASSES)}).")

# 4. Epoch trend: a training curve usually changes over epochs; correlation with epoch number
ep = np.array([int(r["Epoch"]) for r in rows])
for c in (FULL, SMILES, KR):
    rs = ", ".join(f"{k} {np.corrcoef(ep[cls == k], col[c][cls == k])[0, 1]:+.2f}" for k in CLASSES)
    print(f"4. Correlation of F1 with epoch number, {c}: {rs}")

# 5. Printed precision
def decimals(s):
    return len(s.split(".")[1]) if "." in s else 0
for c in (FULL, SMILES, KR):
    d = [decimals(r[c]) for r in rows]
    print(f"5. {c}: printed with {min(d)}-{max(d)} decimals "
          f"({sum(x == max(d) for x in d)} of {len(d)} at {max(d)}).")
print("   The ablation columns are 6-decimal values with trailing zeros dropped "
      "(e.g. 0.78624, 0.80928); the full-model column has up to 9 decimals.")

# 6. Full-model values as ratios of whole numbers (an F1-score is 2TP / (2TP + FP + FN))
def smallest_denominator(v, tol, dmax=20000):
    for d in range(1, dmax + 1):
        if abs(v - round(v * d) / d) <= tol:
            return d
    return None

tol9 = 5e-10 * 1.001
full_d = [smallest_denominator(v, tol9) for v in col[FULL]]
n_full = sum(d is not None for d in full_d)
small = sorted(d for d in full_d if d)
ctrl = np.round(np.random.RandomState(0).uniform(0.70, 1.00, 150), 9)   # control: random 9-digit values
ctrl_d = [smallest_denominator(v, tol9) for v in ctrl]
n_ctrl = sum(d is not None for d in ctrl_d)
print(f"6. Full-model column: {n_full} of 150 values equal a fraction n/d with d <= 20,000 to the "
      f"9 printed decimals (median d {int(np.median(small))}; e.g. 0.888888889 = 8/9, "
      f"0.75703125 = 969/1280). Control, 150 random 9-decimal values in [0.70, 1.00): {n_ctrl} of 150.")

# 7. Full-model column against every generator and seed of the screen's index (saved output)
hits = []
for f in sorted((HERE / "screen" / "table_s2_columns").glob("*.json")):
    d = json.load(open(f))
    hits += [(h["family"], h["generator"], h["seed"], h["offset"], h["n"]) for h in d["hits"]]
print(f"7. rngdetect screen of screen/table_s2_columns.csv (full-model column, plus the SMILES-only "
      f"column as a positive control): hits {hits}. "
      f"Hits for full_model_f1: {sum(h[0] == 'full_model_f1' for h in hits)}.")

# 8. The Results' statement about the ablation
print("8. Results: 'the average F1-score exhibited a decline across various activity classes'.")
for k in CLASSES:
    m = {c: col[c][cls == k].mean() for c in (FULL, SMILES, KR)}
    print(f"   {k}: full {m[FULL]:.4f}, SMILES only {m[SMILES]:.4f}, Klekota-Roth only {m[KR]:.4f}")
