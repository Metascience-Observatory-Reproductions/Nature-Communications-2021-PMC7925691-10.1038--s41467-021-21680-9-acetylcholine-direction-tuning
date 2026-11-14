"""Consistency checks on Source Data sheet 'Supp Fig 8c' that need no generator (except 4-5, which
use the exported MATLAB randn values in matlab_randn_seed0.csv).  Run:  python checks.py"""
import csv
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "supp_fig_8c.csv")))
ang = np.array([float(r["angle(degree)"]) for r in rows])
col = lambda c: np.array([float(r[c]) for r in rows])
t1, t2, t3, avg = col("trial#1"), col("trial#2"), col("trial#3"), col("avg")
z = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv"))])

print("1. Decimals printed (digits after the point, trailing zeros are not stored)")
for c in ("trial#1", "trial#2", "trial#3"):
    dec = [len(r[c].split(".")[1]) for r in rows]
    print(f"   {c}: max {max(dec)} decimals; counts {dict(sorted({d: dec.count(d) for d in set(dec)}.items()))}")
print("   -> all 24 trial values are multiples of 1e-9, including trial#3, which is not reproduced")

print("2. 'avg' = mean of the three published trial values")
m = (t1 + t2 + t3) / 3
print(f"   max |avg - mean(published trials)| = {np.abs(avg - m).max():.2e}")
print(f"   avg equals the mean bit for bit in {int((avg == m).sum())} of 8 rows"
      f" (np.mean: {int((avg == np.mean([t1, t2, t3], axis=0)).sum())} of 8)")
g1, g2 = 0.06 + 0.005 * z[164:172], 0.07 + 0.006 * z[172:180]
mg = (g1 + g2 + t3) / 3
print(f"   with the unrounded generated trial#1, trial#2 instead: max |avg - mean| = {np.abs(avg - mg).max():.2e}"
      f" (published avg is built from the rounded published values)")

print("3. Per-trial summaries (the sheet shows no n or SD; these are the sheet's own numbers)")
for c, v in (("trial#1", t1), ("trial#2", t2), ("trial#3", t3), ("avg", avg)):
    print(f"   {c}: mean {v.mean():.6f}  sd {v.std(ddof=1):.6f}  min {v.min():.6f}  max {v.max():.6f}")

print("4. Is there directional tuning? vector-sum direction-selectivity index |sum r e^(i theta)| / sum r")
th = np.deg2rad(ang)
for c, v in (("trial#1", t1), ("trial#2", t2), ("trial#3", t3), ("avg", avg)):
    dsi = abs((v * np.exp(1j * th)).sum()) / v.sum()
    print(f"   {c}: {dsi:.3f}")
print("   (Supplementary Fig. 8c caption: 'does not show a bias towards the DSGC's preferred direction')")

print("5. Standardised draws behind each reproduced column: (published - a)/b equals the MATLAB randn values")
for c, v, a, b, s in (("trial#1", t1, 0.06, 0.005, 164), ("trial#2", t2, 0.07, 0.006, 172)):
    zz = (v - a) / b
    print(f"   {c}: max |(published-{a})/{b} - randn[{s + 1}..{s + 8}]| = {np.abs(zz - z[s:s + 8]).max():.1e}; "
          f"mean z {zz.mean():+.3f}, sd {zz.std(ddof=1):.3f}")

print("6. trial#3 against the same stream: best affine match over every 8-draw window of the first 200 randn values")
best = []
for s in range(0, 200 - 8 + 1):
    best.append((abs(np.corrcoef(z[s:s + 8], t3)[0, 1]), s))
best.sort(reverse=True)
r180 = np.corrcoef(z[180:188], t3)[0, 1]
print(f"   window at draws 181-188 (directly after trial#2): r = {r180:+.3f}")
print(f"   best window: draws {best[0][1] + 1}-{best[0][1] + 8}, |r| = {best[0][0]:.3f} (the reproduced columns have r = 1.000000)")
print("   -> no window of this stream matches trial#3; the full-index screen of all four columns is saved in screen/")
