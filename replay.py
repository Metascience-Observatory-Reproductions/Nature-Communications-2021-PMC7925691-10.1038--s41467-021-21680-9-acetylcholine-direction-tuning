"""Regenerate two columns of Source Data sheet 'Supp Fig 8c' of Sethuramanujam et al. (2021),
Nat. Commun. 12:1374, from MATLAB's default random stream, and compare every cell.

The sheet (``supp_fig_8c.csv``, transcribed from 41467_2021_21680_MOESM4_ESM.xlsx) lists the ACh3.0
signal amplitude at 8 stimulus angles for three trials and their average. The recipe is MATLAB's
default generator (a fresh session, or rng('default'), i.e. Mersenne Twister seed 5489):

    rng('default');
    randn(164,1);                       % 164 draws, not published
    trial1 = 0.06 + 0.005*randn(8,1);   % column 'trial#1'  (draws 165-172)
    trial2 = 0.07 + 0.006*randn(8,1);   % column 'trial#2'  (draws 173-180)

Each published value equals the generated one rounded to 9 decimals.

MATLAB's `randn` is a ziggurat transform of the Mersenne Twister stream that has no NumPy
equivalent, so its first 200 values are read from ``matlab_randn_seed0.csv`` (exported from MATLAB
R2026b Update 1 with ``rng('default'); randn(200,1)``). `replay.m` regenerates them in MATLAB.

Run:  python replay.py      (needs only numpy; writes compare.csv; exits non-zero on any mismatch)
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"      # published minus generated

z = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv"))])
assert len(z) == 200

# (column, mean, sd, first draw, 0-based) -- MATLAB: mu + sd*randn(8,1) after 164 earlier draws
RECIPE = [("trial#1", 0.06, 0.005, 164), ("trial#2", 0.07, 0.006, 172)]
rows = list(csv.DictReader(open(HERE / "supp_fig_8c.csv")))

out = [{"angle(degree)": r["angle(degree)"], "sheet_row": 5 + i} for i, r in enumerate(rows)]
n_ok = n = 0
for col, mu, sd, start in RECIPE:
    gen = mu + sd * z[start:start + 8]
    for i, r in enumerate(rows):
        pub = float(r[col])
        ok = round(float(gen[i]), 9) == pub        # printed to 9 decimals
        n_ok += ok
        n += 1
        out[i][f"{col}_published"] = r[col]
        out[i][f"{col}_generated"] = repr(float(gen[i]))
        out[i][f"{col}_diff"] = sci(pub - float(gen[i]))
    k = sum(round(float(g), 9) == float(r[col]) for g, r in zip(gen, rows))
    print(f"{col}: {mu} + {sd}*randn, draws {start + 1}-{start + 8}: {k} of 8 cells reproduced")

with open(HERE / "compare.csv", "w", newline="") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"\n{n_ok} of {n} published cells (columns trial#1 and trial#2) reproduced exactly at 9 decimals.")
sys.exit(0 if n_ok == n else 1)
