"""Consistency checks that need no random-number generator.

Reads the plotted values (<name>.csv), the box medians (box_lines.csv), both written by
extract_figure_points.py, and compare.csv (written by replay.py) for the listed differences.
Prints numbered observations.

Run:  python checks.py
"""

import csv
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
NAME = "Science-Advances-2024-PMC11259159-10.1126--sciadv.adl6366-ectoderm-stiffness-dots"
PCX_E = "pCX-NLS:Cre;mTmG 21 som. ectoderm"
PCX_M = "pCX-NLS:Cre;mTmG 21 som. mesoderm"
FN_E = "T:Cre;Fnf/f;mTmG 20 som. ectoderm"
FN_M = "T:Cre;Fnf/f;mTmG 20 som. mesoderm"
R26_E = "T:Cre;R26-Fn-mScarlet;mTmG 21 som. ectoderm"
R26_M = "T:Cre;R26-Fn-mScarlet;mTmG 21 som. mesoderm"
YAP = ["Wnt5a+/- 20~21 som. ant.", "Wnt5a+/- 20~21 som. post.",
       "Wnt5a-/- 20~21 som. ant.", "Wnt5a-/- 20~21 som. post."]

pts = list(csv.DictReader(open(HERE / f"{NAME}.csv", encoding="utf-8")))
V, PPU = defaultdict(list), {}
for r in pts:
    V[(r["figure"], r["group"])].append(float(r["value"]))
    PPU[(r["figure"], r["group"])] = float(r["pt_per_unit"])
V = {k: np.array(v) for k, v in V.items()}
cmp_rows = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
med = {(r["figure"], r["group"]): float(r["value"]) for r in
       csv.DictReader(open(HERE / "box_lines.csv", encoding="utf-8"))}

n = 0


def obs(text):
    global n
    n += 1
    print(f"{n}. {text}")


def pt(diff, key):
    return np.abs(diff).max() * PPU[key]


# 1. The pCX groups are the same values in figs. S1D, S5A and S6D
a, b, c = V[("fig. S1D", PCX_E)], V[("fig. S5A", PCX_E)], V[("fig. S6D", PCX_E)]
obs(f"pCX ectoderm: the {len(b)} dots of fig. S5A equal those of fig. S6D dot for dot (largest "
    f"difference {pt(b - c, ('fig. S5A', PCX_E)):.1e} pt) and those of fig. S1D "
    f"({pt(a - b, ('fig. S5A', PCX_E)):.1e} pt).")
a, b, c = V[("fig. S1D", PCX_M)], V[("fig. S5A", PCX_M)], V[("fig. S6D", PCX_M)]
tol = 0.002 / PPU[("fig. S5A", PCX_M)]
moved = {i + 1: [int(j) + 1 for j in np.where(np.abs(b - x) < tol)[0]] for i, x in enumerate(a)}
other = {i: j for i, j in moved.items() if i not in j}
plus = {i: (a[i - 1] - b[i - 1]) * 1e3 for i, j in other.items() if not j}
obs(f"pCX mesoderm: fig. S5A and fig. S6D plot the same {len(b)} values in the same order "
    f"(largest difference {pt(b - c, ('fig. S5A', PCX_M)):.1e} pt). Fig. S1D plots them in another "
    f"order: {sum(1 for j in other.values() if j)} of its dots equal a fig. S5A dot with another "
    f"number ({', '.join(f'{i}<-{j[0]}' for i, j in other.items() if j)}); dot "
    f"{', '.join(str(i) for i in plus)} equals no fig. S5A value and is the fig. S5A value of the "
    f"same dot plus {', '.join(f'{d:.4f}e-3' for d in plus.values())}.")

# 2. Fig. 4 x positions
g, s5 = V[("Fig. 4F", FN_M)], V[("fig. S5A", FN_M)]
obs(f"Fig. 4F green dots (x, effective stiffness): the {len(g)} values equal the fig. S5A "
    f"T:Cre;Fnf/f mesoderm dots in the same order (largest difference "
    f"{np.abs(g - s5).max() * PPU[('Fig. 4F', FN_M)]:.1e} pt on Fig. 4F's axis).")
r4, r6 = V[("Fig. 4F", R26_M)], V[("fig. S6D", R26_M)]
obs(f"Fig. 4F red dots: the {len(r4)} values equal the fig. S6D T:Cre;R26-Fn-mScarlet mesoderm "
    f"dots in the same order (largest difference "
    f"{np.abs(r4 - r6).max() * PPU[('Fig. 4F', R26_M)]:.1e} pt). No generator reproduces this group.")
k4 = V[("Fig. 4C", PCX_M)]
tol4 = 0.002 / PPU[("Fig. 4C", PCX_M)]
in_order = bool(np.all(np.diff(k4) >= 0))
pool = list(V[("fig. S5A", PCX_M)])
unmatched = []
for x in k4:
    j = int(np.argmin(np.abs(np.array(pool) - x)))
    if abs(pool[j] - x) <= tol4:
        pool.pop(j)
    else:
        unmatched.append(x)
s1d28 = V[("fig. S1D", PCX_M)][27]
obs(f"Fig. 4C black dots (x, effective stiffness) are drawn in ascending order: {in_order}. "
    f"{len(k4) - len(unmatched)} of {len(k4)} equal a distinct fig. S5A pCX mesoderm value "
    f"(within 0.002 pt). The remaining dot is at {unmatched[0] * 1e3:.4f}e-3, where fig. S5A has "
    f"{pool[0] * 1e3:.4f}e-3 (difference {(unmatched[0] - pool[0]) * 1e3:+.4f}e-3); fig. S1D dot 28 "
    f"is at {s1d28 * 1e3:.4f}e-3 ({abs(s1d28 - unmatched[0]) * PPU[('Fig. 4C', PCX_M)]:.1e} pt apart on "
    f"Fig. 4C's axis). The largest Fig. 4C value, {k4[-1] * 1e3:.4f}e-3, is the fig. S5A value of "
    f"dot 42, which no generator reproduces.")

# 3. Dots that replay.py does not claim, and what they are
groups = defaultdict(list)
for r in cmp_rows:
    if r["note"] and r["note"] != "no generator match found (screened)":
        groups[(r["figure"], r["group"], r["note"])].append(r)
lines = []
for (fig, grp, note), rs in groups.items():
    if note.startswith("generated"):
        c = float(note.split()[-1].replace("e-3", "")) * (1e-3 if "e-3" in note else 1)
        c = -c if " - " in note else c
        worst = max(abs(float(r["published"]) - float(r["generated"]) - c) *
                    PPU[(fig, grp)] for r in rs)
        lines.append(f"{fig} {grp}, dot(s) {', '.join(r['dot'] for r in rs)}: published = "
                     f"generated {note.split(' ', 1)[1]} (largest miss {worst:.1e} pt)")
    elif note.startswith("equals"):
        f = float(note.split()[-1])
        worst = max(abs(float(r["published"]) - f) * PPU[(fig, grp)] for r in rs)
        lines.append(f"{fig} {grp}, dot(s) {', '.join(r['dot'] for r in rs)}: published = {f:g} "
                     f"(largest miss {worst:.1e} pt)")
    else:
        lines.append(f"{fig} {grp}, dot(s) {', '.join(r['dot'] for r in rs)}: {note}")
obs("Dots of the matched groups that replay.py does not claim:\n   - " + "\n   - ".join(lines))

# 4. Draws used
draws = defaultdict(set)
for r in cmp_rows:
    if r["draw"] and not r["note"]:
        run = 2 if r["group"].startswith("Wnt5a") else 1
        draws[run].add(int(r["draw"]))


def ranges(s):
    s = sorted(s)
    out, start = [], s[0]
    for x, y in zip(s, s[1:] + [None]):
        if y != x + 1:
            out.append(f"{start}-{x}" if x > start else f"{start}")
            if y is not None:
                start = y
    return ", ".join(out)


obs(f"Stream positions (0-based) of the reproduced dots: stiffness run {ranges(draws[1])}; "
    f"YAP run {ranges(draws[2])}. Positions 0-29, 150-157 and 194-349 of the stiffness run are "
    f"not used by any plotted dot. The two runs overlap (100-173), so they are two separate starts "
    f"of the default stream.")

# 5. The red line drawn in each box
lines = []
for (fig, grp), m in med.items():
    v = V[(fig, grp)]
    lines.append(f"{fig} {grp}: red line {m:.5g}; mean of the {len(v)} dots {v.mean():.5g} "
                 f"({abs(m - v.mean()) * PPU[(fig, grp)]:.3f} pt apart); median {np.median(v):.5g} "
                 f"({abs(m - np.median(v)) * PPU[(fig, grp)]:.2f} pt apart)")
obs("The red line drawn across each box is the mean of the plotted dots of that group, not their "
    "median:\n   - " + "\n   - ".join(lines))

# 6. The t-tests the captions report
lines = []
for fig, x, y in [("fig. S1D", PCX_E, PCX_M), ("fig. S5A", PCX_E, PCX_M), ("fig. S5A", FN_E, FN_M),
                  ("fig. S5A", PCX_M, FN_M), ("fig. S6D", PCX_E, PCX_M), ("fig. S6D", R26_E, R26_M),
                  ("fig. S6D", PCX_M, R26_M), ("fig. S11C", YAP[0], YAP[1]),
                  ("fig. S11C", YAP[0], YAP[2]), ("fig. S11C", YAP[2], YAP[3]),
                  ("fig. S11C", YAP[1], YAP[3])]:
    t, p = stats.ttest_ind(V[(fig, x)], V[(fig, y)])
    lines.append(f"{fig}: {x} (n={len(V[(fig, x)])}, mean {V[(fig, x)].mean():.4g}) vs {y} "
                 f"(n={len(V[(fig, y)])}, mean {V[(fig, y)].mean():.4g}): t = {t:.2f}, P = {p:.2g}")
obs("Two-tailed unpaired Student's t-tests on the plotted dots (the captions report ****P < 0.0001 "
    "for the starred pairs):\n   - " + "\n   - ".join(lines))

# 7. Group sizes against the captions
obs(f"Dots per group: " + "; ".join(f"{f} {g} {len(v)}" for (f, g), v in V.items()
                                     if f in ("fig. S5A", "fig. S6D", "fig. S11C")) +
    ". The captions give embryo numbers (Fig. 1B n = 5, Fig. 2A n = 3, Fig. 3D n = 3, "
    "fig. S11C n = 3), not dot numbers.")
