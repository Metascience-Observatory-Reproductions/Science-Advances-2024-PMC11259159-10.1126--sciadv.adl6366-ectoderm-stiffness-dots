"""Regenerate the plotted stiffness and YAP-ratio values of Zhu et al. 2024 (Sci. Adv. 10, eadl6366)
from MATLAB's default random stream, and compare them dot by dot with the published figures.

NumPy only. np.random.RandomState(5489).random_sample() is bit-identical to MATLAB's rand after
rng('default') (or in a fresh MATLAB session): the Mersenne Twister seeded with 5489.

Reads the dot values extracted from the PDFs (<name>.csv, written by extract_figure_points.py) and
writes compare.csv: one row per plotted dot, with the stream position ("draw", 0-based; MATLAB's
index is draw + 1), the recipe, the published value, the generated value and their difference.
A dot counts as reproduced when |published - generated| is within 0.002 pt on the page, converted
to axis units with the panel's own tick calibration. Exits non-zero if any dot that this script
claims (every dot of a matched group except those listed in NOT_CLAIMED) is not reproduced.

Run:  python replay.py
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NAME = "Science-Advances-2024-PMC11259159-10.1126--sciadv.adl6366-ectoderm-stiffness-dots"
TOL_PT = 0.002

PCX_E = "pCX-NLS:Cre;mTmG 21 som. ectoderm"
PCX_M = "pCX-NLS:Cre;mTmG 21 som. mesoderm"
FN_E = "T:Cre;Fnf/f;mTmG 20 som. ectoderm"
FN_M = "T:Cre;Fnf/f;mTmG 20 som. mesoderm"
YAP_A = "Wnt5a+/- 20~21 som. ant."
YAP_P = "Wnt5a+/- 20~21 som. post."

# ---------------------------------------------------------------------------------------------
# Run 1, the effective stiffness values (Pa*m): one fresh MATLAB session, rand drawn in order.
# ---------------------------------------------------------------------------------------------
u = np.random.RandomState(5489).random_sample(490)

S = [1.146475e-3, 1.07663e-3, 1.17699e-3]   # one factor per block of T:Cre;Fnf/f dots


def fn_e_factor(dot):                        # ectoderm dots 1-9, 10-18, 19-29
    return S[0] if dot <= 9 else S[1] if dot <= 18 else S[2]


def fn_m_factor(dot):                        # mesoderm dots 1-19, 20-57, 58-86
    return S[0] if dot <= 19 else S[1] if dot <= 57 else S[2]


# T:Cre;Fnf/f ectoderm, 29 dots, draws 30-58: factor * (0.43 + 0.36 u)
FN_E_DRAW = {dot: 29 + dot for dot in range(1, 30)}
FN_E_DRAW[25] = 59                           # the draw after the block
# T:Cre;Fnf/f mesoderm, 86 dots, draws 60-145: factor * (0.70 + 0.30 u)
FN_M_DRAW = {dot: 59 + dot for dot in range(1, 87)}
FN_M_DRAW.update({5: 79, 6: 80, 20: 64, 21: 65,          # dots 5, 6 and 20, 21 trade draws
                  27: 90, 28: 91, 31: 86, 32: 87,        # dots 27, 28 and 31, 32 trade draws
                  42: 105, 46: 101,                      # dots 42 and 46 trade draws
                  11: 146, 12: 147, 13: 148, 14: 149})   # the four draws after the block
# pCX-NLS:Cre;mTmG ectoderm, 36 dots, draws 158-193: 0.52e-3 + 0.38e-3 u
PCX_E_DRAW = {dot: 157 + dot for dot in range(1, 37)}
# pCX-NLS:Cre;mTmG mesoderm, 140 dots, draws 350-489: (0.02 + 0.05 k) * 1e-3 + 0.58e-3 u, with a
# level k for every dot (one of ten whole numbers; read from fig. S5A, not generated)
LEVEL = [17, 13, 28, 21, 20, 16, 24, 17, 17, 13, 16, 20, 20, 24, 24, 24, 17, 24, 24, 20,
         20, 17, 16, 20, 16, 28, 17, 16, 24, 21, 16, 17, 28, 20, 17, 16, 20, 28, 21, 21,
         26, 27, 17, 24, 16, 17, 24, 16, 20, 16, 20, 20, 24, 20, 17, 17, 24, 20, 17, 17,
         24, 20, 24, 24, 20, 24, 20, 24, 17, 13, 24, 20, 17, 20, 20, 16, 24, 17, 24, 17,
         24, 17, 24, 17, 24, 24, 24, 20, 20, 24, 20, 20, 20, 20, 24, 24, 17, 24, 24, 24,
         16, 20, 24, 17, 24, 20, 17, 20, 20, 24, 17, 24, 20, 20, 16, 20, 24, 16, 20, 20,
         20, 20, 16, 20, 16, 16, 20, 20, 20, 20, 16, 16, 13, 20, 16, 20, 16, 20, 14, 20]
PCX_M_DRAW = {dot: 349 + dot for dot in range(1, 141)}
# fig. S1D plots the same mesoderm values in another order: these dots carry other draws
PCX_M_DRAW_S1D = dict(PCX_M_DRAW)
PCX_M_DRAW_S1D.update({4: 408, 59: 353, 9: 371, 22: 358, 14: 380, 31: 363, 46: 427, 78: 395,
                       55: 431, 82: 404, 69: 457, 108: 418, 13: 414, 65: 362, 26: 390, 41: 375,
                       10: 446, 97: 366, 17: 359, 15: 401, 52: 387, 38: 364})


def gen_stiffness(group, dot, figure):
    """(draw, recipe, generated value) of one plotted stiffness dot."""
    if group == FN_E:
        j = FN_E_DRAW[dot]
        f = fn_e_factor(dot)
        return j, f"{f * 1e3:.6g}e-3*(0.43+0.36u)", f * (0.43 + 0.36 * u[j])
    if group == FN_M:
        j = FN_M_DRAW[dot]
        f = fn_m_factor(dot)
        return j, f"{f * 1e3:.6g}e-3*(0.70+0.30u)", f * (0.70 + 0.30 * u[j])
    if group == PCX_E:
        j = PCX_E_DRAW[dot]
        return j, "0.52e-3+0.38e-3u", 0.52e-3 + 0.38e-3 * u[j]
    if group == PCX_M:
        j = (PCX_M_DRAW_S1D if figure == "fig. S1D" else PCX_M_DRAW)[dot]
        k = LEVEL[j - 350]
        return j, f"({0.02 + 0.05 * k:.2f}+0.58u)e-3", (0.02 + 0.05 * k) * 1e-3 + 0.58e-3 * u[j]
    return None


# ---------------------------------------------------------------------------------------------
# Run 2, the YAP nuclear/cytoplasmic ratios of fig. S11C: a second fresh session, same stream.
# ---------------------------------------------------------------------------------------------
w = np.random.RandomState(5489).random_sample(200)
YAP_A_DRAW = {dot: 99 + dot for dot in range(1, 38)}    # draws 100-136: 0.5 + 0.4 u
YAP_A_DRAW.update({7: 176, 12: 160, 15: 178, 19: 182, 21: 168, 23: 184, 29: 167, 34: 177, 36: 199})
YAP_P_DRAW = {dot: 136 + dot for dot in range(1, 38)}   # draws 137-173: 0.5 + 0.4 u
YAP_P_DRAW.update({21: 145, 30: 133, 31: 179, 32: 186})


def gen_yap(group, dot):
    j = (YAP_A_DRAW if group == YAP_A else YAP_P_DRAW)[dot]
    return j, "0.5+0.4u", 0.5 + 0.4 * w[j]


# Dots of the matched groups that this script does not claim, with what they are instead
# (checks.py verifies each "generated + c" and "factor" statement).
NOT_CLAIMED = {
    ("fig. S5A", FN_E, 2): "not explained", ("fig. S5A", FN_E, 4): "not explained",
    ("fig. S5A", FN_E, 6): "generated - 0.2e-3", ("fig. S5A", FN_E, 9): "generated - 0.1e-3",
    ("fig. S5A", FN_E, 19): "generated - 0.1e-3", ("fig. S5A", FN_E, 20): "generated - 0.2e-3",
    ("fig. S5A", FN_E, 27): "generated - 0.1e-3",
    ("fig. S5A", FN_M, 16): "equals the block's factor 1.146475e-3",
    ("fig. S5A", FN_M, 49): "equals the block's factor 1.07663e-3",
    ("fig. S5A", FN_M, 63): "equals the block's factor 1.17699e-3",
    ("fig. S5A", FN_M, 81): "not explained",
    ("fig. S1D", PCX_M, 28): "generated + 0.6e-3",
    ("fig. S1D", PCX_M, 42): "not explained", ("fig. S5A", PCX_M, 42): "not explained",
    ("fig. S6D", PCX_M, 42): "not explained",
    ("fig. S11C", YAP_A, 1): "generated + 0.15", ("fig. S11C", YAP_A, 3): "generated + 0.10",
    ("fig. S11C", YAP_A, 5): "not explained", ("fig. S11C", YAP_A, 18): "generated - 0.02",
    ("fig. S11C", YAP_A, 20): "generated + 0.06", ("fig. S11C", YAP_A, 22): "generated - 0.20",
    ("fig. S11C", YAP_A, 26): "not explained", ("fig. S11C", YAP_A, 31): "generated + 0.05",
    ("fig. S11C", YAP_A, 32): "generated - 0.10", ("fig. S11C", YAP_A, 33): "generated + 0.10",
    ("fig. S11C", YAP_A, 35): "generated + 0.20", ("fig. S11C", YAP_A, 37): "generated - 0.10",
    ("fig. S11C", YAP_P, 9): "not explained", ("fig. S11C", YAP_P, 17): "generated - 0.12",
    ("fig. S11C", YAP_P, 24): "not explained",
}
# Fig. 4F (green) plots the fig. S5A Fnf/f mesoderm values dot for dot: same claims
for (fig, grp, dot), why in list(NOT_CLAIMED.items()):
    if fig == "fig. S5A" and grp == FN_M:
        NOT_CLAIMED[("Fig. 4F", grp, dot)] = why


def main():
    pts = list(csv.DictReader(open(HERE / f"{NAME}.csv", encoding="utf-8")))
    # Fig. 4C plots the mesoderm values sorted by size: pair each dot with the generated value
    # (draws 350-489 in fig. S5A order) that lies nearest to it, each value used once.
    pool = {}
    for dot in range(1, 141):
        if ("fig. S5A", PCX_M, dot) not in NOT_CLAIMED:
            pool[dot] = gen_stiffness(PCX_M, dot, "fig. S5A")
    out, n_claim, n_ok, worst = [], 0, 0, {}
    for r in pts:
        fig, grp, dot = r["figure"], r["group"], int(r["dot"])
        pub, ppu = float(r["value"]), float(r["pt_per_unit"])
        tol = TOL_PT / ppu
        g = None
        if grp in (YAP_A, YAP_P):
            g = gen_yap(grp, dot)
        elif fig == "Fig. 4C":
            best = min(pool, key=lambda k: abs(pool[k][2] - pub))
            if abs(pool[best][2] - pub) <= tol:
                g = pool.pop(best)
            else:
                g = (None, "", None)
        elif grp in (FN_E, FN_M, PCX_E, PCX_M):
            g = gen_stiffness(grp, dot, fig)
        row = {"figure": fig, "group": grp, "dot": dot, "value_axis": r["value_axis"],
               "draw": "", "recipe": "", "published": repr(pub), "generated": "", "diff": "",
               "diff_pt": "", "note": ""}
        if g is None:
            row["note"] = "no generator match found (screened)"
        else:
            j, recipe, val = g
            if val is not None:
                d = pub - val
                row.update(draw=j, recipe=recipe, generated=repr(float(val)),
                           diff="0" if d == 0 else f"{d:.2e}", diff_pt=f"{d * ppu:.2e}")
            claimed = (fig, grp, dot) not in NOT_CLAIMED and val is not None
            if not claimed:
                row["note"] = NOT_CLAIMED.get((fig, grp, dot), "no generated value within 0.002 pt")
            else:
                n_claim += 1
                ok = abs(pub - val) <= tol
                n_ok += ok
                key = (fig, grp)
                worst[key] = max(worst.get(key, 0.0), abs(pub - val) * ppu)
                if not ok:
                    print(f"NOT REPRODUCED: {fig} {grp} dot {dot}: {pub!r} vs {val!r}")
        out.append(row)
    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(out[0]))
        wr.writeheader()
        wr.writerows(out)
    print("first draws of the stream: " + " ".join(f"{x:.4f}" for x in u[:4]) +
          "  (MATLAB rng('default'); rand: 0.8147 0.9058 0.1270 0.9134)")
    print(f"{'figure':10s} {'group':36s} {'dots':>5s} {'claimed':>8s} {'largest |diff| (pt)':>20s}")
    for (fig, grp), wpt in worst.items():
        n = sum(1 for r in out if r["figure"] == fig and r["group"] == grp)
        c = sum(1 for r in out if r["figure"] == fig and r["group"] == grp and not r["note"])
        print(f"{fig:10s} {grp:36s} {n:5d} {c:8d} {wpt:20.1e}")
    print(f"wrote compare.csv ({len(out)} plotted dots; tolerance {TOL_PT} pt)")
    print(f"{n_ok} of {n_claim} claimed plotted values reproduced by MATLAB's default stream "
          f"(Mersenne Twister, seed 5489)")
    return 0 if n_ok == n_claim else 1


if __name__ == "__main__":
    sys.exit(main())
