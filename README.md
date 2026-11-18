# Reproducing data in "Rapid multi-directed cholinergic transmission in the central nervous system" with a random number generator

**Summary**

- Two columns of Source Data sheet "Supp Fig 8c" (`41467_2021_21680_MOESM4_ESM.xlsx`), `trial#1` and `trial#2`, 8 values each, 16 cells in all, are reproduced exactly (at the 9 decimals stored) by MATLAB's default random stream: `0.06 + 0.005*randn` and `0.07 + 0.006*randn`, taken from consecutive positions after 164 unpublished draws.
- The sheet gives the ACh3.0 signal amplitude of each of 8 stimulus directions for three trials and their average. The paper presents it as imaging data; it does not say the values were simulated or generated.
- The third trial (`trial#3`) and the `avg` column are not reproduced. `avg` is the mean of the three published trial values, bit for bit, so it inherits both generated columns.
- The sheet is the Source Data for Supplementary Fig. 8c, which the text cites for the statement that the ACh signals "were also non-directional".

## Paper

Sethuramanujam S, Matsumoto A, deRosenroll G, Murphy-Baum B, Grosman C, McIntosh JM, Jing M, Li Y, Berson D, Yonehara K, Awatramani GB. "Rapid multi-directed cholinergic transmission in the central nervous system." *Nature Communications* 12, 1374 (2021).
DOI: [10.1038/s41467-021-21680-9](https://doi.org/10.1038/s41467-021-21680-9) · Europe PMC: [PMC7925691](https://europepmc.org/article/PMC/PMC7925691)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The values are in the Source Data workbook (`41467_2021_21680_MOESM4_ESM.xlsx`), sheet "Supp Fig 8c", titled "directional tuning": a header row `angle(degree), trial#1, trial#2, trial#3, avg` and eight rows (0, 45, ..., 315 degrees). `supp_fig_8c.csv` is a transcription of the sheet, with the numbers as stored.

What the paper says about them:

- Supplementary Fig. 8 caption (Supplementary Information, `MOESM1`): "b. ACh responses measured across the entire dendritic arbor of the FOV shown in a (3 sets of 8 directions). ... c. The average response measured in b does not show a bias towards the DSGC's preferred direction (i.e. nasal direction). Individual trials are shown in gray and the average is shown in black. Source data are provided as a Source Data file for Supplementary fig. 8c."
- Main text (Results, "ACh is locally, but not globally, tuned for direction"): "Furthermore, the average peak amplitudes of the ACh signals across the dendritic tree were also non-directional (Supplementary Fig. 8)."
- Methods, Imaging data analysis: "For analyzing the direction-selective properties of the ACh3.0 signals, regions of interest (ROIs) were determined by customized programs in MATLAB." Methods: "To measure the directional tuning, we used a spot (300-µm diameter, 2-s duration) moving in 8 directions (at 800–1200 µm/s) with a 50% contrast."
- Data availability: "Source data are provided with this paper." Code availability: "The custom codes used for sEPSC and NND analysis have been deposited in GitHub" (reference 63); "The codes for data acquisition are available upon request."

The article, its Methods, captions and the sentences mentioning random or illustrative material do not describe these values as simulated, generated or illustrative. ("Random distribution" in the text describes the observed preferred directions of ROIs, in Fig. 7.)

## Finding

In MATLAB's default generator (a fresh session, or `rng('default')`, the Mersenne Twister seeded with 5489; `rng(0)` is the same):

```matlab
rng('default');
randn(164,1);                         % 164 normal draws, not published
trial1 = 0.06 + 0.005*randn(8,1);     % column 'trial#1', one value per angle
trial2 = 0.07 + 0.006*randn(8,1);     % column 'trial#2', the next 8 draws
```

- `trial#1` is draws 165-172 and `trial#2` is draws 173-180 of one stream: the second block starts where the first ends. The first 164 draws are not in the sheet.
- Each published value is the generated value rounded to 9 decimals (trailing zeros are not stored: 0.05567266 is 0.055672660). The largest difference between published and unrounded generated is 4.9e-10.
- The means (0.06, 0.07) and standard deviations (0.005, 0.006) are the roundest parameters that reproduce every value. The 16 standardised draws range from -2.33 to +1.66.
- The screen's own estimate of the chance of a match this close anywhere in its search is about 10^-12 (not recomputed here).

`python replay.py` reads MATLAB's exported `randn` values and writes `compare.csv`. It prints:

```
16 of 16 published cells (columns trial#1 and trial#2) reproduced exactly at 9 decimals.
```

`octave --no-gui --quiet replay.m` prints `16 of 16 published cells (columns trial#1 and trial#2) reproduced at 9 decimals.` In MATLAB, `replay.m` computes `randn` itself and checks it against the export.

## Published vs generated values

Generated values are rounded to the 9 decimals stored. All 16 cells are equal. The unrounded values and the differences are in `compare.csv`.

<table>
<tr><th rowspan="2">angle(degree)</th><th colspan="2">trial#1</th><th colspan="2">trial#2</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>0</td><td>0.068277488</td><td>0.068277488</td><td>0.061305416</td><td>0.061305416</td></tr>
<tr><td>45</td><td>0.061537676</td><td>0.061537676</td><td>0.072001065</td><td>0.072001065</td></tr>
<tr><td>90</td><td>0.053714408</td><td>0.053714408</td><td>0.072348122</td><td>0.072348122</td></tr>
<tr><td>135</td><td>0.05567266</td><td>0.055672660</td><td>0.072710077</td><td>0.072710077</td></tr>
<tr><td>180</td><td>0.059117329</td><td>0.059117329</td><td>0.069218292</td><td>0.069218292</td></tr>
<tr><td>225</td><td>0.06395708</td><td>0.063957080</td><td>0.071102135</td><td>0.071102135</td></tr>
<tr><td>270</td><td>0.053339978</td><td>0.053339978</td><td>0.067143082</td><td>0.067143082</td></tr>
<tr><td>315</td><td>0.048350664</td><td>0.048350664</td><td>0.07517213</td><td>0.075172130</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Same precision everywhere.** All 24 trial values (including the unreproduced `trial#3`) have at most 9 decimals; every `trial#1` and `trial#2` value is a 9-decimal rounding of a generated value.
2. **`avg` is the mean of the published trial values.** `avg` equals (`trial#1` + `trial#2` + `trial#3`)/3 of the published (rounded) values bit for bit in 8 of 8 rows. Computed with the unrounded generated values instead, it differs by up to 2.1e-10, so the average was formed after rounding.
3. **No directional bias in the sheet.** The vector-sum index |Σ r·e^{iθ}|/Σ r is 0.010 (`trial#1`), 0.012 (`trial#2`), 0.039 (`trial#3`) and 0.019 (`avg`). The caption says the average "does not show a bias towards the DSGC's preferred direction". Draws of a random generator would show no preferred direction either, so this does not separate the two readings.
4. **Standardised values.** Standardised with the recipe's mean and SD, the 8 values of `trial#1` have mean -0.40 and SD 1.30, and those of `trial#2` have mean +0.02 and SD 0.72.
5. **`trial#3` is not on the same stream.** Among all 8-draw windows of the first 200 values, none is close to an affine image of `trial#3` (best |r| = 0.84 at draws 70-77; the window directly after `trial#2`, draws 181-188, gives r = -0.75; the reproduced columns have r = 1). The detector, run on all four numeric columns of the sheet (`screen/`, CPU, full index without `--deep`), reports hits for `trial#1` and `trial#2` only.

## Not explained

- **`trial#3` (8 cells)** is not reproduced by any generator in the detector's main index. It may come from a generator or seed that is not indexed, from different processing, or from measurements.
- **`avg` (8 cells)** is a derived column; it is the mean of the three published trial columns and so depends on `trial#3`.
- **The 164 draws before `trial#1`** are not in the sheet. Where they went, and why the values have means 0.06 and 0.07 and SDs 0.005 and 0.006, is not explained.
- **The `angle(degree)` column** is the stimulus angle; it is not random.
- **How these values relate to the paper's measurements.** The sheet states no units, no number of cells or ROIs and no standard deviation. The Supplementary Fig. 8 caption gives "76 ROIs" for panel a's field of view and "In total, 10 such FOVs were imaged in 3 DSGCs", but this repository does not tie the sheet's values to those counts.

## Open checks

- Compare Supplementary Fig. 8c in `MOESM1` (read here as text only; the plotted points were not extracted) with the sheet, to see whether the gray and black curves are these numbers.
- Ask the authors (not done) whether the sheet was made by a script, and where `trial#3` came from.
- The other 28 sheets of the workbook were screened in the original run (5,974 sequences); only this sheet gave a hit. This repository did not rerun that screen.

## Technical notes

- MATLAB maps seed 0 to Mersenne Twister seed 5489, so `rng(0)`, `rng('default')` and a fresh session give one stream. The detector lists it as `matlab:normal`, seed 0, stream positions 164-171 and 172-179 (0-based; 165-172 and 173-180 in MATLAB's 1-based counting).
- MATLAB's `randn` is a ziggurat transform of the Mersenne Twister stream. It has no NumPy equivalent and Octave's `randn` is a different transform, so `matlab_randn_seed0.csv` holds the first 200 values of `rng('default'); randn(200,1)` exported from MATLAB R2026b Update 1. `replay.py` and Octave read it; MATLAB recomputes and checks it. `randn` consumes a variable number of 32-bit words per value, so positions are counted in draws.
- `mt19937_seed5489_state.txt` is the Mersenne Twister state for Octave's `rand` (not needed for `randn`).
- The kit under `rngdetect_replay_kit/` lists the 16 cells (`published_values.csv`, sheet cells B5:B12 and C5:C12) but does not replay MATLAB streams, so it reports no reproduced values; `replay.py` and `replay.m` above are the replay. The kit names the first block's column 'Suppl Fig 8c' (the sheet's title cell above it); it is `trial#1`.
- The `trial#3`, `avg` and `angle(degree)` columns are in `supp_fig_8c.csv` but not in `compare.csv`.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-14).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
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
| F1B1 | 41467_2021_21680_MOESM4_ESM.xlsx [Supp Fig 8c], column 'Suppl Fig 8c' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 164–171 | — of 8 |
| F1B2 | 41467_2021_21680_MOESM4_ESM.xlsx [Supp Fig 8c], column 'trial#2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 172–179 | — of 8 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `supp_fig_8c.csv` | sheet "Supp Fig 8c" of `41467_2021_21680_MOESM4_ESM.xlsx`, transcribed |
| `replay.py` | regenerates `trial#1` and `trial#2` (NumPy plus the exported `randn` values), writes `compare.csv`, exits non-zero on any mismatch |
| `replay.m` | the same recipe in MATLAB; also runs in GNU Octave |
| `matlab_randn_seed0.csv` | first 200 values of MATLAB `rng('default'); randn(200,1)` (R2026b Update 1) |
| `mt19937_seed5489_state.txt` | `rng('default')` Mersenne Twister state for Octave |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | published, generated and difference for every reproduced cell |
| `screen/` | the detector's saved output for all four numeric columns of the sheet |
| `requirements.txt` | `numpy` |
| `sources/` | downloaded Supplementary Information PDF (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This work was supported by grants awarded to A.M. (VELUX FONDEN Postdoctoral Ophthalmology Research Fellowship:27786); C.G (R01-NS042169); J.M.M. (NIH GM136430 and GM103801); Y.L.L. (General Research Program of National Natural Science Foundation of China (project 31671118), the NIH BRAIN Initiative (grant U01NS103558), the Beijing Brian Initiative of Beijing Municipal Science & Technology Commission (Z181100001518004), the Junior Thousand Talent Program of China, and by grants from the Peking-Tsinghua Center for Life Sciences and the State Key Laboratory of Membrane Biology at Peking University School of Life Science); D.B. (RO1 EY012793-19); K.Y. (Lundbeck Foundation: DANDRITE-R248-2016-2518; R252-2017-1060, Novo Nordisk Foundation, NNF15OC0017252, Carlsberg Foundation, CF17-0085, and European Research Council Starting, 638730) and G.B.A. (CIHR 159444)."
