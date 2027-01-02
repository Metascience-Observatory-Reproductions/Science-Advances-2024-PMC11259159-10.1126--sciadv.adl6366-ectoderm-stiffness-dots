"""Reproduce the sideways (x) positions of the box-plot dots in figs. S1D, S5A, S6D and S11C.

These positions carry no data and are not an issue: they only keep dots of similar height from
overlapping. They follow a fixed rule and use no random numbers. Each box is cut into rows of
equal height. The n dots of a row are spaced evenly, left to right in drawing order, over a width of
0.48*(1 - exp(-0.1*(n-1))) times the distance between neighbouring boxes.

The bottom of the first row and the row height of each box (ROWS) were fitted to the figures.
The rule is applied to the published y values.

Run:  python check_x_spacing.py
"""

import csv
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NAME = "Science-Advances-2024-PMC11259159-10.1126--sciadv.adl6366-ectoderm-stiffness-dots"
TOL_PT = 0.002
WIDTH = 0.48
PCX_E, PCX_M = "pCX-NLS:Cre;mTmG 21 som. ectoderm", "pCX-NLS:Cre;mTmG 21 som. mesoderm"
# group: (bottom of the first row, row height), in units of the y axis
ROWS = {
    PCX_E: (0.512e-3, 0.0376e-3),
    PCX_M: (0.701e-3, 0.1199e-3),
    "T:Cre;Fnf/f;mTmG 20 som. ectoderm": (0.451e-3, 0.0368e-3),
    "T:Cre;Fnf/f;mTmG 20 som. mesoderm": (0.719e-3, 0.0462e-3),
    "T:Cre;R26-Fn-mScarlet;mTmG 21 som. ectoderm": (0.571e-3, 0.0385e-3),
    "T:Cre;R26-Fn-mScarlet;mTmG 21 som. mesoderm": (1.321e-3, 0.0668e-3),
    "Wnt5a+/- 20~21 som. ant.": (0.508, 0.0384),
    "Wnt5a+/- 20~21 som. post.": (0.480, 0.0394),
    "Wnt5a-/- 20~21 som. ant.": (0.482, 0.0374),
    "Wnt5a-/- 20~21 som. post.": (0.480, 0.0348),
}


def spread(y, start, height):
    """Offsets from the middle of the box, in units of the distance between boxes."""
    row = np.floor((y - start) / height).astype(int)
    x = np.zeros(len(y))
    for r in set(row):
        dots = np.where(row == r)[0]
        n = len(dots)
        if n > 1:
            x[dots] = WIDTH * (1 - np.exp(-0.1 * (n - 1))) * np.linspace(-0.5, 0.5, n)
    return x


def main():
    boxes = defaultdict(lambda: defaultdict(list))
    with open(HERE / f"{NAME}.csv", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["value_axis"] == "y":
                boxes[r["figure"]][r["group"]].append((float(r["x_pt"]), float(r["value"])))
    n_ok = n_all = 0
    print(f"{'figure':10s} {'group':44s} {'dots':>5s} {'match':>6s} {'largest |diff| (pt)':>20s}")
    for fig, groups in boxes.items():
        mid = {g: (min(p)[0] + max(p)[0]) / 2 for g, p in groups.items()}
        m = sorted(mid.values())
        gap = (m[-1] - m[0]) / (len(m) - 1)
        for g, p in groups.items():
            x, y = np.array(p).T
            e = np.abs(x - mid[g] - gap * spread(y, *ROWS[g]))
            ok = int((e <= TOL_PT).sum())
            n_ok, n_all = n_ok + ok, n_all + len(x)
            print(f"{fig:10s} {g:44s} {len(x):5d} {ok:6d} {e.max():20.1e}")
    print(f"{n_ok} of {n_all} x positions reproduced by the spacing rule (tolerance {TOL_PT} pt).")
    return 0 if n_ok == n_all else 1


if __name__ == "__main__":
    sys.exit(main())
