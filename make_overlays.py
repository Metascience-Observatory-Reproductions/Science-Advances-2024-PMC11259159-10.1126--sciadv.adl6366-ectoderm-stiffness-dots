"""Overlay the generated values on the published figures (figs. S1D, S5A, S6D, S11C and Fig. 4C/4F).

For each figure: left, the panel as published; right, the same panel with
  - every dot that replay.py reproduces circled in red,
  - the generated value drawn as a black + at the dot's own position on the other axis and at the
    generated value's position on the value axis (same tick calibration as the extraction),
  - every other plotted dot of the panel circled in grey,
  - each reproduced group labelled with its stream positions and recipe.

Writes overlays/figure_S1_overlay.png, figure_S5_overlay.png, figure_S6_overlay.png,
figure_S11_overlay.png and figure_4_overlay.png (Fig. 4: panels C and F, one row each).
Needs PyMuPDF, NumPy and matplotlib, and the two PDFs under sources/ (see extract_figure_points.py).
Run replay.py first: it writes compare.csv.
"""
import csv
from pathlib import Path

import fitz
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

import fetch_sources

fetch_sources.fetch()   # downloads what this script reads into sources/, if it is not there

HERE = Path(__file__).resolve().parent
NAME = "Science-Advances-2024-PMC11259159-10.1126--sciadv.adl6366-ectoderm-stiffness-dots"
PDF = {"art": HERE / "sources" / "10.1126--sciadv.adl6366.pdf",
       "sup": HERE / "sources" / "sciadv.adl6366_sm.pdf"}
OUT = HERE / "overlays"
ZOOM = 6          # render scale (pixels per pt)
TOL_PT = 0.002

# output file -> list of (figure in the CSV, pdf, page, crop rectangle in pt)
FIGURES = {
    "figure_S1": [("fig. S1D", "sup", 2, (206, 180, 352, 308))],
    "figure_S5": [("fig. S5A", "sup", 6, (52, 72, 250, 222))],
    "figure_S6": [("fig. S6D", "sup", 7, (52, 224, 292, 368))],
    "figure_S11": [("fig. S11C", "sup", 12, (428, 48, 556, 162))],
    "figure_4": [("Fig. 4C", "art", 8, (318, 212, 486, 334)), ("Fig. 4F", "art", 8, (112, 486, 290, 610))],
}
TITLE = {"figure_S1": "Fig. S1D", "figure_S5": "Fig. S5A", "figure_S6": "Fig. S6D",
         "figure_S11": "Fig. S11C", "figure_4": "Fig. 4C and 4F"}
# label positions (pt) for the groups whose values are on the x axis (Fig. 4): empty plot areas
LABEL_AT = {"Fig. 4C": (448, 262), "Fig. 4F": (178, 531)}


def label(rows):
    """Stream positions and recipe of a reproduced group, from compare.csv."""
    draws = sorted(int(r["draw"]) for r in rows)
    recipes = sorted({r["recipe"] for r in rows})
    if any(r["recipe"].startswith("(") for r in rows):          # pCX mesoderm: level + 0.58 u
        recipes = ["(level + 0.58u)e-3"]
    elif len(recipes) > 1:                                      # one factor per block
        recipes = [recipes[0].split("*", 1)[1].replace("(", "f*(", 1)]
    return f"draws {draws[0]}-{draws[-1]}\n{recipes[0]}"


def render(page, clip):
    pix = page.get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM), clip=clip)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w, pix.n)[..., :3]


def main():
    OUT.mkdir(exist_ok=True)
    key = lambda r: (r["figure"], r["group"], r["dot"])
    cmp_ = {key(r): r for r in csv.DictReader(open(HERE / "compare.csv", encoding="utf-8"))}
    dots = []
    for r in csv.DictReader(open(HERE / f"{NAME}.csv", encoding="utf-8")):
        c = cmp_[key(r)]
        d = {"figure": r["figure"], "group": r["group"], "axis": r["value_axis"],
             "x": float(r["x_pt"]), "y": float(r["y_pt"]), "value": float(r["value"]),
             "ppu": float(r["pt_per_unit"]), "row": c,
             "gen": float(c["generated"]) if c["generated"] else None}
        d["ok"] = (d["gen"] is not None and not c["note"]
                   and abs(d["value"] - d["gen"]) * d["ppu"] <= TOL_PT)
        dots.append(d)
    # page coordinate of a generated value: the value is linear in the coordinate within a panel
    for fig in {d["figure"] for d in dots}:
        f = [d for d in dots if d["figure"] == fig]
        ax_ = f[0]["axis"]
        b, a = np.polyfit([d["value"] for d in f], [d[ax_] for d in f], 1)
        for d in f:
            d["gen_pos"] = a + b * d["gen"] if d["gen"] is not None else None

    docs = {k: fitz.open(str(p)) for k, p in PDF.items()}
    for out, panels in FIGURES.items():
        nrow = len(panels)
        sizes = [fitz.Rect(*c) for _, _, _, c in panels]
        w_in = 6.2
        h_in = sum(w_in * r.height / r.width for r in sizes) + 1.1 + 0.3 * nrow
        fig_, axes = plt.subplots(nrow, 2, figsize=(2 * w_in, h_in), dpi=170, squeeze=False,
                                  gridspec_kw={"height_ratios": [r.height / r.width for r in sizes]})
        n_ok = n_all = 0
        worst = []
        for k, (figname, which, pno, crop) in enumerate(panels):
            clip = fitz.Rect(*crop)
            img = render(docs[which][pno - 1], clip)
            ext = [clip.x0, clip.x1, clip.y1, clip.y0]
            f = [d for d in dots if d["figure"] == figname]
            ok = [d for d in f if d["ok"]]
            rest = [d for d in f if not d["ok"]]
            n_ok += len(ok)
            n_all += len(f)
            worst += [abs(d["value"] - d["gen"]) * d["ppu"] for d in ok]
            for ax in axes[k]:
                ax.imshow(img, extent=ext, interpolation="lanczos")
                ax.set_xlim(clip.x0, clip.x1)
                ax.set_ylim(clip.y1, clip.y0)
                ax.axis("off")
            axes[k][0].set_title(f"{figname} as published", fontsize=10)
            axes[k][1].set_title(f"{figname}: {len(ok)} of {len(f)} dots reproduced", fontsize=10)
            ax = axes[k][1]
            s_ring = 22 if figname.startswith("Fig. 4") else 13
            ax.scatter([d["x"] for d in rest], [d["y"] for d in rest], s=s_ring, facecolors="none",
                       edgecolors="0.55", linewidths=0.35)
            ax.scatter([d["x"] for d in ok], [d["y"] for d in ok], s=s_ring, facecolors="none",
                       edgecolors="#d62728", linewidths=0.45)
            gx = [d["gen_pos"] if d["axis"] == "x" else d["x"] for d in ok]
            gy = [d["gen_pos"] if d["axis"] == "y" else d["y"] for d in ok]
            ax.scatter(gx, gy, s=5, marker="+", color="black", linewidths=0.35)
            for grp in dict.fromkeys(d["group"] for d in ok):
                g = [d for d in ok if d["group"] == grp]
                lab = label([d["row"] for d in g])
                if g[0]["axis"] == "y":
                    pos = (np.mean([d["x"] for d in g]), max(d["y"] for d in f if d["group"] == grp) + 2)
                    va = "top"
                else:
                    pos, va = LABEL_AT[figname], "center"
                ax.annotate(lab, pos, ha="center", va=va, fontsize=5.5, color="#d62728",
                            bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="#d62728", lw=0.3,
                                      alpha=0.85))
        handles = [
            Line2D([], [], ls="", marker="o", mfc="none", mec="#d62728",
                   label="published dot, reproduced"),
            Line2D([], [], ls="", marker="+", color="black",
                   label="generated value (MATLAB rng('default'); rand)"),
            Line2D([], [], ls="", marker="o", mfc="none", mec="0.55",
                   label="published dot, not reproduced"),
        ]
        fig_.suptitle(f"{TITLE[out]}: {n_ok} of {n_all} dots reproduced by MATLAB rng('default'); rand",
                      fontsize=11)
        fig_.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.4 / h_in), ncol=3, fontsize=8, frameon=False)
        fig_.text(0.5, 0.25 / h_in, f"largest |published - generated| among reproduced dots: "
                  f"{max(worst):.1e} pt on the page", ha="center", fontsize=7.5, color="0.3")
        fig_.subplots_adjust(left=0.01, right=0.99, top=1 - 0.55 / h_in, bottom=0.75 / h_in,
                             wspace=0.03, hspace=0.12)
        fig_.savefig(OUT / f"{out}_overlay.png")
        plt.close(fig_)
        print(f"wrote overlays/{out}_overlay.png: {n_ok} of {n_all} dots reproduced")


if __name__ == "__main__":
    main()
