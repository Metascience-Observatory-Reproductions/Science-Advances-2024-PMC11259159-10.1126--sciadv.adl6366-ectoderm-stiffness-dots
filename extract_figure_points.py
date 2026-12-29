"""Read the plotted dots of the stiffness and YAP-ratio panels out of the two open-access PDFs.

Needs PyMuPDF (`pip install pymupdf`) and two files from the PMC Open Access bucket, saved under
sources/ (they are not redistributed with this repository):

  sources/10.1126--sciadv.adl6366.pdf   the article        (PMC11259159.1/PMC11259159.1.pdf)
  sources/sciadv.adl6366_sm.pdf         the supplement     (PMC11259159.1/sciadv.adl6366_sm.pdf)

Writes the two CSV files every other script reads:

  box_lines.csv  the red line drawn across each box (PDF y and the value it marks)
  axes.csv     the labelled ticks of each panel's value axis (PDF coordinate and tick label)
  <name>.csv   one row per plotted dot: figure, group, dot number (drawing order within the
               group), PDF x and y (pt), the value axis, the value read off it, and pt per unit

How it works. Every dot of these MATLAB box plots is a filled ring (eight Bezier curves; 1.55 pt
wide in fig. S1D, 1.14 pt in figs. S5A and S6D, 1.8 pt in fig. S11C). The dots of Fig. 4C and 4F
are filled discs (four curves, 1.3 pt) coloured black, green and red. The centre of a dot is the
centre of its bounding box. Dots are kept in the order the PDF draws them, which is the order of
the plotted data. Groups are told apart by their x position (box plots) or colour (Fig. 4). Each
value axis is calibrated from its own tick marks and tick labels: value = a + b * coordinate,
fitted over the labelled ticks (the largest tick residual is printed). Nothing is fitted to the
dots.

Run:  python extract_figure_points.py
"""

import csv
import sys
from pathlib import Path

import fitz  # PyMuPDF
import numpy as np

import fetch_sources

fetch_sources.fetch()   # downloads what this script reads into sources/, if it is not there

HERE = Path(__file__).resolve().parent
ART = HERE / "sources" / "10.1126--sciadv.adl6366.pdf"
SUP = HERE / "sources" / "sciadv.adl6366_sm.pdf"
OUT = HERE / "Science-Advances-2024-PMC11259159-10.1126--sciadv.adl6366-ectoderm-stiffness-dots.csv"
AXES = HERE / "axes.csv"
MEDIANS = HERE / "box_lines.csv"

PCX_E = "pCX-NLS:Cre;mTmG 21 som. ectoderm"
PCX_M = "pCX-NLS:Cre;mTmG 21 som. mesoderm"
FN_E = "T:Cre;Fnf/f;mTmG 20 som. ectoderm"
FN_M = "T:Cre;Fnf/f;mTmG 20 som. mesoderm"
R26_E = "T:Cre;R26-Fn-mScarlet;mTmG 21 som. ectoderm"
R26_M = "T:Cre;R26-Fn-mScarlet;mTmG 21 som. mesoderm"

# Box-plot panels: (figure, pdf, page, ring width, x range of the panel, value-axis tick marks
# (x range, y range), tick labels from bottom to top, groups as (x from, x to, name)).
BOX = [
    ("fig. S1D", "sup", 2, 1.55, (270, 340), ((256, 258), (180, 280)),
     [0, 5e-4, 1e-3, 1.5e-3, 2e-3, 2.5e-3], [(270, 290, PCX_E), (310, 340, PCX_M)]),
    ("fig. S5A", "sup", 6, 1.14, (150, 236), ((132, 134), (75, 190)),
     [0, 5e-4, 1e-3, 1.5e-3, 2e-3, 2.5e-3],
     [(150, 162, PCX_E), (170, 190, PCX_M), (198, 210, FN_E), (220, 236, FN_M)]),
    ("fig. S6D", "sup", 7, 1.14, (160, 246), ((142, 144), (220, 335)),
     [0, 5e-4, 1e-3, 1.5e-3, 2e-3, 2.5e-3],
     [(160, 172, PCX_E), (180, 200, PCX_M), (208, 220, R26_E), (228, 246, R26_M)]),
    ("fig. S11C", "sup", 12, 1.8, (465, 548), ((455, 457), (50, 145)),
     [0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0],
     [(465, 485, "Wnt5a+/- 20~21 som. ant."), (490, 506, "Wnt5a+/- 20~21 som. post."),
      (512, 526, "Wnt5a-/- 20~21 som. ant."), (532, 548, "Wnt5a-/- 20~21 som. post.")]),
]
# Fig. 4 scatter panels (article page 8): x = effective stiffness. (figure, colour, group, x range
# of the panel's x-axis ticks, y range of those ticks)
SCATTER = [
    ("Fig. 4C", (0.0, 0.0, 0.0), PCX_M, (350, 475), (314, 318)),
    ("Fig. 4F", (0.0, 1.0, 0.0), FN_M, (135, 260), (560, 600)),
    ("Fig. 4F", (1.0, 0.0, 0.0), R26_M, (135, 260), (560, 600)),
]
X_TICKS_4 = [0.6e-3, 0.8e-3, 1.0e-3, 1.2e-3, 1.4e-3, 1.6e-3, 1.8e-3, 2.0e-3]


def centre(r):
    return (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2


def fit_axis(coords, labels, fig):
    b, a = np.polyfit(coords, labels, 1)
    res = np.abs(a + b * np.asarray(coords) - labels).max()
    print(f"{fig}: value = {a:.6g} + {b:.6g} * coordinate over {len(labels)} ticks, "
          f"largest tick residual {res:.2g}")
    return a, b


def main():
    for p in (ART, SUP):
        if not p.exists():
            sys.exit(f"missing {p}: save the open-access PDF there first (see the docstring)")
    pdf = {"art": fitz.open(str(ART)), "sup": fitz.open(str(SUP))}
    rows, axes, medians = [], [], []
    for fig, which, pno, width, (px0, px1), ((tx0, tx1), (ty0, ty1)), labels, groups in BOX:
        page = pdf[which][pno - 1]
        drawings = page.get_drawings()
        ticks = sorted({round(d["rect"].y0, 4) for d in drawings
                        if d["type"] == "s" and d["rect"].height < 0.01 and d["rect"].width < 2
                        and tx0 < d["rect"].x0 < tx1 and ty0 < d["rect"].y0 < ty1}, reverse=True)
        assert len(ticks) == len(labels), (fig, ticks)
        a, b = fit_axis(ticks, labels, fig)
        for t, lab in zip(ticks, labels):
            axes.append({"figure": fig, "pdf": which, "page": pno, "axis": "y",
                         "tick_pt": f"{t:.4f}", "tick_label": f"{lab:g}"})
        dots = [centre(d["rect"]) for d in drawings
                if d["type"] == "f" and [it[0] for it in d["items"]] == ["c"] * 8
                and abs(d["rect"].width - width) < 0.1 and px0 < d["rect"].x0 < px1]
        for d in drawings:
            r = d["rect"]
            if (d["type"] == "s" and d.get("color") and d["color"][0] > 0.9 and d["color"][1] < 0.1
                    and r.height < 0.01 and px0 < r.x0 < px1):
                xc = (r.x0 + r.x1) / 2
                name = [g for gx0, gx1, g in groups if gx0 < xc < gx1][0]
                medians.append({"figure": fig, "group": name, "y_pt": f"{r.y0:.4f}",
                                "value": repr(float(a + b * r.y0))})
        for gx0, gx1, name in groups:
            k = 0
            for x, y in dots:
                if gx0 < x < gx1:
                    k += 1
                    rows.append({"figure": fig, "group": name, "dot": k, "pdf": which, "page": pno,
                                 "x_pt": f"{x:.4f}", "y_pt": f"{y:.4f}", "value_axis": "y",
                                 "value": repr(float(a + b * y)), "pt_per_unit": repr(float(abs(1 / b)))})
    page = pdf["art"][7]
    drawings = page.get_drawings()
    for fig, colour, name, (tx0, tx1), (ty0, ty1) in SCATTER:
        ticks = sorted((d["rect"].x0 + d["rect"].x1) / 2 for d in drawings
                       if d["type"] == "f" and [it[0] for it in d["items"]] in (["re"], ["l", "l", "l"])
                       and d["rect"].width < 0.5 and 1.4 < d["rect"].height < 1.7
                       and tx0 < d["rect"].x0 < tx1 and ty0 < d["rect"].y0 < ty1)
        assert len(ticks) == len(X_TICKS_4), (fig, ticks)
        a, b = fit_axis(ticks, X_TICKS_4, f"{fig} ({name})")
        if not any(r["figure"] == fig for r in axes):
            for t, lab in zip(ticks, X_TICKS_4):
                axes.append({"figure": fig, "pdf": "art", "page": 8, "axis": "x",
                             "tick_pt": f"{t:.4f}", "tick_label": f"{lab:g}"})
        k = 0
        for d in drawings:
            if (d["type"] == "f" and [it[0] for it in d["items"]] == ["c"] * 4
                    and abs(d["rect"].width - 1.3) < 0.06
                    and tuple(round(c, 2) for c in d["fill"]) == colour):
                x, y = centre(d["rect"])
                k += 1
                rows.append({"figure": fig, "group": name, "dot": k, "pdf": "art", "page": 8,
                             "x_pt": f"{x:.4f}", "y_pt": f"{y:.4f}", "value_axis": "x",
                             "value": repr(float(a + b * x)), "pt_per_unit": repr(float(abs(1 / b)))})
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    with open(AXES, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(axes[0]))
        w.writeheader()
        w.writerows(axes)
    with open(MEDIANS, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(medians[0]))
        w.writeheader()
        w.writerows(medians)
    counts = {}
    for r in rows:
        counts[(r["figure"], r["group"])] = counts.get((r["figure"], r["group"]), 0) + 1
    for (fig, g), n in counts.items():
        print(f"  {fig:10s} {g:48s} {n:4d} dots")
    print(f"wrote {OUT.name}: {len(rows)} dots in {len(counts)} groups; wrote {AXES.name} and "
          f"{MEDIANS.name} ({len(medians)} red box lines)")


if __name__ == "__main__":
    main()
