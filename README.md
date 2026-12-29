# Reproducing data in "A fibronectin gradient remodels mixed-phase mesoderm" with a random number generator

**Summary**

- 907 plotted dots in seven box-plot and scatter panels (figs. S1D, S5A, S6D, S11C and Fig. 4C, 4F) sit exactly where MATLAB's default random stream (`rng('default')`, the Mersenne Twister seeded with 5489) puts them: 338 distinct values, several of them drawn in more than one figure. The largest difference is 8.2e-4 pt on the page.
- The effective stiffness dots of four groups are simple functions of `rand` draws, mostly consecutive (the program under "Finding" lists the dots that take draws out of order or from outside their block): for example `0.52e-3 + 0.38e-3*u` for all 36 pCX-NLS:Cre;mTmG ectoderm dots (draws 158-193), and `f*(0.70 + 0.30*u)` with one factor `f` per block of dots for the T:Cre;Fn<sup>f/f</sup> mesoderm. The fig. S11C YAP nuclear/cytoplasmic ratios of the two Wnt5a<sup>+/-</sup> groups are `0.5 + 0.4*u` from a second start of the same stream.
- The paper presents these dots as measurements: "Effective stiffness values of data shown in Fig. 1B" (fig. S1 legend), from bead displacements "fitted using a Zener model with a serial dashpot in MATLAB to extract the stiffness value" (Materials and Methods), with t-tests reported on them. It does not say that any values were simulated.
- The red line across each box is the mean of exactly these plotted dots (to 0.000 pt), and Fig. 4F plots the fig. S5A mesoderm values dot for dot as the stiffness of each cell.

## Paper

Min Zhu, Bin Gu, Evan C. Thomas, Yunyun Huang, Yun-Kyo Kim, Hirotaka Tao, Theodora M. Yung, Xin Chen, Kaiwen Zhang, Elizabeth K. Woolaver, Mikaela R. Nevin, Xi Huang, Rudolph Winklbauer, Janet Rossant, Yu Sun, Sevan Hopyan. "A fibronectin gradient remodels mixed-phase mesoderm". *Science Advances* 10(29), eadl6366 (2024). DOI [10.1126/sciadv.adl6366](https://doi.org/10.1126/sciadv.adl6366); Europe PMC [PMC11259159](https://europepmc.org/article/PMC/PMC11259159).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** They are the positions of plotted dots in vector figures.
   - The supplementary PDF `sciadv.adl6366_sm.pdf` ("Figs. S1 to S11"), linked from the article page at [doi.org/10.1126/sciadv.adl6366](https://doi.org/10.1126/sciadv.adl6366) and in the PMC Open Access bucket at `https://pmc-oa-opendata.s3.amazonaws.com/PMC11259159.1/sciadv.adl6366_sm.pdf`: fig. S1D (page 2), fig. S5A (page 6), fig. S6D (page 7) and fig. S11C (page 12), the heights of the dots in each box.
   - The article PDF (`https://pmc-oa-opendata.s3.amazonaws.com/PMC11259159.1/PMC11259159.1.pdf`), page 8: Fig. 4C (black dots) and Fig. 4F (green and red dots), the horizontal positions (effective stiffness).
   - `Science-Advances-2024-PMC11259159-10.1126--sciadv.adl6366-ectoderm-stiffness-dots.csv` in this repository lists all 1,307 dots of these panels (figure, group, dot number in drawing order, page coordinates and the value read off the axis). `extract_figure_points.py` writes it from the two PDFs, calibrating each axis from its own tick marks, so you can check it against the originals.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Science-Advances-2024-PMC11259159-10.1126--sciadv.adl6366-ectoderm-stiffness-dots.git
   cd Science-Advances-2024-PMC11259159-10.1126--sciadv.adl6366-ectoderm-stiffness-dots
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState(5489)`, whose `random_sample()` stream is bit-identical to MATLAB's `rand` after `rng('default')` and has not changed between NumPy versions. `replay.m` runs the same recipe in GNU Octave (or MATLAB).
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
first draws of the stream: 0.8147 0.9058 0.1270 0.9134  (MATLAB rng('default'); rand: 0.8147 0.9058 0.1270 0.9134)
figure     group                                 dots  claimed  largest |diff| (pt)
fig. S1D   pCX-NLS:Cre;mTmG 21 som. ectoderm       36       36              2.5e-04
fig. S1D   pCX-NLS:Cre;mTmG 21 som. mesoderm      140      138              2.6e-04
fig. S5A   pCX-NLS:Cre;mTmG 21 som. ectoderm       36       36              1.8e-04
fig. S5A   pCX-NLS:Cre;mTmG 21 som. mesoderm      140      139              1.8e-04
fig. S5A   T:Cre;Fnf/f;mTmG 20 som. ectoderm       29       22              7.1e-05
fig. S5A   T:Cre;Fnf/f;mTmG 20 som. mesoderm       86       82              1.5e-04
fig. S6D   pCX-NLS:Cre;mTmG 21 som. ectoderm       36       36              1.5e-04
fig. S6D   pCX-NLS:Cre;mTmG 21 som. mesoderm      140      139              1.7e-04
fig. S11C  Wnt5a+/- 20~21 som. ant.                37       25              1.9e-04
fig. S11C  Wnt5a+/- 20~21 som. post.               37       34              1.8e-04
Fig. 4C    pCX-NLS:Cre;mTmG 21 som. mesoderm      140      138              8.2e-04
Fig. 4F    T:Cre;Fnf/f;mTmG 20 som. mesoderm       86       82              4.8e-04
wrote compare.csv (1307 plotted dots; tolerance 0.002 pt)
907 of 907 claimed plotted values reproduced by MATLAB's default stream (Mersenne Twister, seed 5489)
   ```
   Success is the last line `907 of 907 ...` and exit status 0. It writes `compare.csv`: for every one of the 1,307 dots the stream position, recipe, published value, generated value and difference (in axis units and in pt).
5. **Check it by hand, without this repository's code.** In a plain Python session:
   ```python
   import numpy as np
   u = np.random.RandomState(5489).random_sample(194)   # MATLAB: rng('default'); u = rand(1, 194);
   print(0.52e-3 + 0.38e-3 * u[158:163])                # fig. S5A, pCX ectoderm, dots 1-5
   ```
   prints `[0.00066031 0.00056226 0.0008165  0.0006681  0.00061184]`. The first five dots of the pCX-NLS:Cre;mTmG 21 som. ectoderm box of fig. S5A (in drawing order) are at 0.66031e-3, 0.56226e-3, 0.81650e-3, 0.66810e-3 and 0.61184e-3 Pa·m on the figure's axis (rows `dot` 1-5 of that group in the points CSV).
6. **The other language.** `octave --no-gui --quiet replay.m` ends with `907 of 907 claimed plotted values reproduced in MATLAB/Octave.`

## Dataset

The stiffness panels are box plots, one box per genotype and tissue, with every measurement drawn as a dot jittered sideways; the value is the dot's height on the axis "Effective stiffness (Pa·m)". The fig. S1, S5, S6 and S11 legends below are quoted from the supplementary PDF `sciadv.adl6366_sm.pdf`, which is not part of the article XML.

- fig. S1 legend: "(D) Effective stiffness values of data shown in Fig. 1B (two-tailed unpaired Student's t-test, ****P < 0.0001)." Fig. 1 caption: "(B) Slice views of the 20 somite (som.) stage pCX-NLS:Cre;mTmG limb bud stiffness map (n = 5)."
- fig. S5 legend: "(A) Effective stiffness values of data shown in in Fig. 1B and Fig. 2A (two-tailed unpaired Student's t-test, ****P < 0.0001)." fig. S6 legend: "(D) Effective stiffness values of data shown in Fig. 1B and Fig. 3A (two-tailed unpaired Student's t-test, ****P < 0.0001)."
- fig. S11 legend: "(C) YAP nuclear/cytoplasmic ratio of 20~21 som. Wnt5a+/- (n=3) vs. Wnt5a-/- (n=3) embryos at forelimb anterior and posterior regions (two-tailed unpaired Student's t-test, ****P < 0.0001)."
- Fig. 4 caption: "(C) Cell diffusivity as a function of tissue stiffness." and "(F and G) T:Cre;Fnf/f;H2B-miRFP703 and T:Cre;R26-Fn-mScarlet;H2B-miRFP703 limb bud mesodermal cell diffusivities follow the prediction of the stiffness-phase transition model (two-tailed paired Student's t test, ****P < 0.0001)."
- Results: "we confirmed that the 21 somite (som., ~E9.25) mouse limb bud exhibited an anteroproximally biased mesodermal stiffness gradient (Fig. 1B and fig. S1D)"; "Compared to controls, conditional mutants exhibited softer mesoderm that lacked a spatial stiffness bias (Fig. 2A and fig. S5A)."
- Materials and Methods (3D tissue stiffness mapping): "Bead displacements (in the direction of the magnetic force) were tracked with subpixel resolution and fitted using a Zener model with a serial dashpot in MATLAB to extract the stiffness value."
- Data and materials availability: "All data needed to evaluate the conclusions in the paper are present in the paper and/or the Supplementary Materials." The linked figshare record (21779333) lists Adobe Illustrator files of the figures; the linked code (Zenodo 10951812 and GitHub MinZhuUOTSickKids/Fibronectin) is a cell-migration analysis script, `Cell_Migration_Analysis.py`, with no random-number calls.

## Finding

Every reproduced value comes from this program (MATLAB; it also runs in GNU Octave, where `rng('default')` is a different state, so the numbers match only in MATLAB or with `replay.m`'s state file):

```matlab
% Run 1: the effective stiffness values (Pa*m) of figs. S1D, S5A, S6D and Fig. 4C, 4F
rng('default');                     % a fresh MATLAB session: Mersenne Twister, seed 5489
u = rand(1, 490);                   % u(1) is stream position 0

% T:Cre;Fnf/f;mTmG ectoderm (fig. S5A): 29 dots from draws u(31:59),
% one factor for dots 1-9, one for dots 10-18 and one for dots 19-29
f = [1.146475e-3*ones(1, 9), 1.07663e-3*ones(1, 9), 1.17699e-3*ones(1, 11)];
d = 31:59;
d(25) = 60;                         % dot 25 takes the draw after the block
fn_ecto = f .* (0.43 + 0.36*u(d));

% T:Cre;Fnf/f;mTmG mesoderm (fig. S5A, and the x positions of Fig. 4F, green):
% 86 dots from draws u(61:146), factors for dots 1-19, 20-57 and 58-86
f = [1.146475e-3*ones(1, 19), 1.07663e-3*ones(1, 38), 1.17699e-3*ones(1, 29)];
d = 61:146;
d([5 6 20 21]) = d([20 21 5 6]);    % dots 5, 6 and 20, 21 trade draws
d([27 28 31 32]) = d([31 32 27 28]);% dots 27, 28 and 31, 32 trade draws
d([42 46]) = d([46 42]);            % dots 42 and 46 trade draws
d(11:14) = 147:150;                 % dots 11-14 take the four draws after the block
fn_meso = f .* (0.70 + 0.30*u(d));

% pCX-NLS:Cre;mTmG ectoderm (figs. S1D, S5A, S6D): 36 dots from draws u(159:194)
pcx_ecto = 0.52e-3 + 0.38e-3*u(159:194);

% pCX-NLS:Cre;mTmG mesoderm (figs. S5A, S6D): 140 dots from draws u(351:490),
% each on its own level (0.02 + 0.05*k)*1e-3; the levels k are read from fig. S5A
k = [17 13 28 21 20 16 24 17 17 13 16 20 20 24 24 24 17 24 24 20 ...
     20 17 16 20 16 28 17 16 24 21 16 17 28 20 17 16 20 28 21 21 ...
     26 27 17 24 16 17 24 16 20 16 20 20 24 20 17 17 24 20 17 17 ...
     24 20 24 24 20 24 20 24 17 13 24 20 17 20 20 16 24 17 24 17 ...
     24 17 24 17 24 24 24 20 20 24 20 20 20 20 24 24 17 24 24 24 ...
     16 20 24 17 24 20 17 20 20 24 17 24 20 20 16 20 24 16 20 20 ...
     20 20 16 20 16 16 20 20 20 20 16 16 13 20 16 20 16 20 14 20];
pcx_meso = (0.02 + 0.05*k)*1e-3 + 0.58e-3*u(351:490);

% fig. S1D plots the same mesoderm values with 22 dots in another order
s1d = 1:140;
s1d([4 59 9 22 14 31 46 78 55 82 69 108 13 65 26 41 10 97 17 15 52 38]) = ...
    [59 4 22 9 31 14 78 46 82 55 108 69 65 13 41 26 97 17 10 52 38 15];
pcx_meso_s1d = pcx_meso(s1d);

% Fig. 4C (x positions, black): the mesoderm values sorted by size; 138 of these 140 are
% Fig. 4C dots, which have 1.5512e-3 (fig. S1D dot 28) in place of 0.9512e-3 and
% 1.8830e-3 in place of 1.8802e-3
fig4c = sort(pcx_meso);

% Run 2: the YAP nuclear/cytoplasmic ratios of fig. S11C, a second fresh session
rng('default');
w = rand(1, 200);
d = 101:137;                        % Wnt5a+/- anterior: 37 dots
d([7 12 15 19 21 23 29 34 36]) = [177 161 179 183 169 185 168 178 200];
yap_ant = 0.5 + 0.4*w(d);
d = 138:174;                        % Wnt5a+/- posterior: 37 dots
d([21 30 31 32]) = [146 134 180 187];
yap_post = 0.5 + 0.4*w(d);
```

- **Ranges.** pCX ectoderm: uniform between 0.52e-3 and 0.90e-3 Pa·m. pCX mesoderm: one of nine levels {0.67, 0.72, 0.82, 0.87, 1.02, 1.07, 1.22, 1.32, 1.42}e-3 plus a uniform 0-0.58e-3. T:Cre;Fn<sup>f/f</sup> ectoderm and mesoderm: 43-79 % and 70-100 % of a factor `f` (1.146475e-3, 1.07663e-3 or 1.17699e-3, one per block of consecutive dots: 9/9/11 ectoderm dots, 19/38/29 mesoderm dots). YAP ratios: uniform between 0.5 and 0.9.
- **Stream positions** (0-based, MATLAB index + 1): Fn<sup>f/f</sup> ectoderm 30-59, Fn<sup>f/f</sup> mesoderm 60-149, pCX ectoderm 158-193, pCX mesoderm 350-489, all from one start of the stream; the YAP ratios use positions 100-199 of a second start.
- **Repeated values.** The pCX groups are the same values in figs. S1D, S5A and S6D; fig. S1D draws 22 of the mesoderm dots in another order. Fig. 4C's x positions are the mesoderm values sorted, except for 1.5512e-3 (observation 2) and 1.8830e-3 (pCX mesoderm dot 42, under "Not explained"); Fig. 4F's green x positions are the fig. S5A Fn<sup>f/f</sup> mesoderm values in the same order.
- **Levels.** The mesoderm level is not generated by this stream: it is read from each dot as published − 0.58e-3·u. For 139 of the 140 dots it falls on the grid (0.02 + 0.05k)e-3 to within 0.002 pt; a dot that did not come from this recipe would land on the grid (spacing 1.98 pt in fig. S5A) only about 1 time in 500.
- The paper does not say that any of these values were simulated.

See "How to reproduce" for running and checking it.

## Published vs generated values

The first two and the last reproduced dot of each group of fig. S5A and fig. S11C, from `compare.csv` (stiffness in Pa·m, YAP ratio unitless; "draw" is the 0-based stream position). All 907 claimed dots, and the 400 others, are in `compare.csv`.

<table>
  <thead><tr><th>figure</th><th>group</th><th>dot</th><th>draw</th><th>recipe</th><th>published</th><th>generated</th></tr></thead>
  <tbody>
    <tr><td>fig. S5A</td><td>pCX-NLS:Cre;mTmG 21 som. ectoderm</td><td>1</td><td>158</td><td>0.52e-3+0.38e-3u</td><td>0.6603e-3</td><td>0.6603e-3</td></tr>
    <tr><td>fig. S5A</td><td>pCX-NLS:Cre;mTmG 21 som. ectoderm</td><td>2</td><td>159</td><td>0.52e-3+0.38e-3u</td><td>0.5623e-3</td><td>0.5623e-3</td></tr>
    <tr><td colspan="7" align="center">(33 more)</td></tr>
    <tr><td>fig. S5A</td><td>pCX-NLS:Cre;mTmG 21 som. ectoderm</td><td>36</td><td>193</td><td>0.52e-3+0.38e-3u</td><td>0.6856e-3</td><td>0.6856e-3</td></tr>
    <tr><td>fig. S5A</td><td>pCX-NLS:Cre;mTmG 21 som. mesoderm</td><td>1</td><td>350</td><td>(0.87+0.58u)e-3</td><td>1.0448e-3</td><td>1.0448e-3</td></tr>
    <tr><td>fig. S5A</td><td>pCX-NLS:Cre;mTmG 21 som. mesoderm</td><td>2</td><td>351</td><td>(0.67+0.58u)e-3</td><td>1.0766e-3</td><td>1.0766e-3</td></tr>
    <tr><td colspan="7" align="center">(136 more)</td></tr>
    <tr><td>fig. S5A</td><td>pCX-NLS:Cre;mTmG 21 som. mesoderm</td><td>140</td><td>489</td><td>(1.02+0.58u)e-3</td><td>1.2811e-3</td><td>1.2811e-3</td></tr>
    <tr><td>fig. S5A</td><td>T:Cre;Fnf/f;mTmG 20 som. ectoderm</td><td>1</td><td>30</td><td>1.14648e-3*(0.43+0.36u)</td><td>0.7844e-3</td><td>0.7844e-3</td></tr>
    <tr><td>fig. S5A</td><td>T:Cre;Fnf/f;mTmG 20 som. ectoderm</td><td>3</td><td>32</td><td>1.14648e-3*(0.43+0.36u)</td><td>0.6073e-3</td><td>0.6073e-3</td></tr>
    <tr><td colspan="7" align="center">(19 more)</td></tr>
    <tr><td>fig. S5A</td><td>T:Cre;Fnf/f;mTmG 20 som. ectoderm</td><td>29</td><td>58</td><td>1.17699e-3*(0.43+0.36u)</td><td>0.7541e-3</td><td>0.7541e-3</td></tr>
    <tr><td>fig. S5A</td><td>T:Cre;Fnf/f;mTmG 20 som. mesoderm</td><td>1</td><td>60</td><td>1.14648e-3*(0.70+0.30u)</td><td>1.0609e-3</td><td>1.0609e-3</td></tr>
    <tr><td>fig. S5A</td><td>T:Cre;Fnf/f;mTmG 20 som. mesoderm</td><td>2</td><td>61</td><td>1.14648e-3*(0.70+0.30u)</td><td>0.8903e-3</td><td>0.8903e-3</td></tr>
    <tr><td colspan="7" align="center">(79 more)</td></tr>
    <tr><td>fig. S5A</td><td>T:Cre;Fnf/f;mTmG 20 som. mesoderm</td><td>86</td><td>145</td><td>1.17699e-3*(0.70+0.30u)</td><td>0.8507e-3</td><td>0.8507e-3</td></tr>
    <tr><td>fig. S11C</td><td>Wnt5a+/- 20~21 som. ant.</td><td>2</td><td>101</td><td>0.5+0.4u</td><td>0.8177</td><td>0.8177</td></tr>
    <tr><td>fig. S11C</td><td>Wnt5a+/- 20~21 som. ant.</td><td>4</td><td>103</td><td>0.5+0.4u</td><td>0.7114</td><td>0.7114</td></tr>
    <tr><td colspan="7" align="center">(22 more)</td></tr>
    <tr><td>fig. S11C</td><td>Wnt5a+/- 20~21 som. ant.</td><td>36</td><td>199</td><td>0.5+0.4u</td><td>0.8179</td><td>0.8179</td></tr>
    <tr><td>fig. S11C</td><td>Wnt5a+/- 20~21 som. post.</td><td>1</td><td>137</td><td>0.5+0.4u</td><td>0.7319</td><td>0.7319</td></tr>
    <tr><td>fig. S11C</td><td>Wnt5a+/- 20~21 som. post.</td><td>2</td><td>138</td><td>0.5+0.4u</td><td>0.7199</td><td>0.7199</td></tr>
    <tr><td colspan="7" align="center">(31 more)</td></tr>
    <tr><td>fig. S11C</td><td>Wnt5a+/- 20~21 som. post.</td><td>37</td><td>173</td><td>0.5+0.4u</td><td>0.5062</td><td>0.5062</td></tr>
  </tbody>
</table>

## Figure overlays

Red ring: a published dot that `replay.py` reproduces; black +: the generated value, at the dot's own position on the other axis; grey ring: a plotted dot of the panel that is not reproduced.

![Figure S1: 174 of 176 points reproduced](overlays/figure_S1_overlay.png)

Fig. S1D of Zhu et al. 2024 (CC BY-NC 4.0), with markers added.

![Figure S5: 279 of 291 points reproduced](overlays/figure_S5_overlay.png)

Fig. S5A of Zhu et al. 2024 (CC BY-NC 4.0), with markers added.

![Figure S6: 175 of 338 points reproduced](overlays/figure_S6_overlay.png)

Fig. S6D of Zhu et al. 2024 (CC BY-NC 4.0), with markers added.

![Figure S11: 59 of 148 points reproduced](overlays/figure_S11_overlay.png)

Fig. S11C of Zhu et al. 2024 (CC BY-NC 4.0), with markers added.

![Figure 4: 220 of 354 points reproduced](overlays/figure_4_overlay.png)

Fig. 4C and 4F of Zhu et al. 2024 (CC BY-NC 4.0), with markers added.

## Supporting observations

`python checks.py` prints these (numbers from its output):

1. **Same values in three supplementary figures.** The 36 pCX ectoderm dots are identical in figs. S1D, S5A and S6D (largest difference 3.9e-4 pt). The 140 mesoderm dots of fig. S5A and fig. S6D are identical in the same order; fig. S1D has 22 of them in other positions and one (dot 28) equal to the fig. S5A value plus exactly 0.6000e-3.
2. **Fig. 4 reuses them as each cell's stiffness.** Fig. 4F's 86 green dots have the fig. S5A Fn<sup>f/f</sup> mesoderm values as x, in the same order; its 128 red dots have the fig. S6D T:Cre;R26-Fn-mScarlet mesoderm values (not reproduced by any generator). Fig. 4C's 140 black dots are drawn in ascending x order; 139 equal a distinct fig. S5A mesoderm value and the 140th, 1.5512e-3, is fig. S5A's 0.9512e-3 plus 0.6000e-3, the same value as fig. S1D dot 28.
3. **The boxes summarise these dots.** The red line across each of the 14 boxes is the mean of that group's plotted dots (0.000 pt apart in every box; the medians are 0.45-2.39 pt away).
4. **The reported tests.** Two-tailed unpaired t-tests on the plotted dots give P = 1.4e-33 (fig. S1D, ectoderm vs mesoderm), 1.6e-23 (fig. S5A, Fn<sup>f/f</sup> ectoderm vs mesoderm), 1.1e-28 (fig. S5A, pCX vs Fn<sup>f/f</sup> mesoderm) and 2.1e-06 (fig. S11C, Wnt5a<sup>+/-</sup> anterior vs posterior), all consistent with the captions' ****P < 0.0001.
5. **Edits of a fixed size.** Six dots that are not claimed equal the generated value at their own position plus or minus a round amount: Fn<sup>f/f</sup> ectoderm dots 6 and 20 (−0.2e-3) and 9, 19 and 27 (−0.1e-3); fig. S1D mesoderm dot 28 (+0.6e-3). In fig. S11C, 11 Wnt5a<sup>+/-</sup> dots equal the generated value plus a two-decimal amount (anterior +0.15, +0.10 twice, −0.02, +0.06, −0.20, +0.05, −0.10 twice and +0.20; posterior −0.12). Three Fn<sup>f/f</sup> mesoderm dots (16, 49 and 63) equal their block's factor `f` itself.
6. **Stream use.** The stiffness dots use stream positions 30-149, 158-193 and 350-489; positions 0-29, 150-157 and 194-349 appear in no plotted dot. The YAP run reuses positions 100-199 of a fresh start.

## Not explained

- **Not reproduced dots in matched groups** (8 distinct values): Fn<sup>f/f</sup> ectoderm dots 2 and 4; Fn<sup>f/f</sup> mesoderm dot 81; pCX mesoderm dot 42 (1.8830e-3; with level 1.37e-3 the recipe gives 1.8802e-3, 0.11 pt away; it is also Fig. 4C's largest value); fig. S11C Wnt5a<sup>+/-</sup> anterior dots 5 and 26 and posterior dots 9 and 24. They are listed in `replay.py` (`NOT_CLAIMED`) and in `compare.csv` with the note "not explained". The fixed-size shifts and factor values of observation 5 are listed there too and are not counted as reproduced.
- **Groups with no generator match:** T:Cre;R26-Fn-mScarlet ectoderm (34 dots) and mesoderm (128 dots) of fig. S6D (and the same mesoderm values in Fig. 4F, red), the two Wnt5a<sup>-/-</sup> groups of fig. S11C, the Fig. 5B and 5C YAP dots, and the diffusivity (y) values of Fig. 4C and 4F. A CPU `rngdetect screen` of these 11 dot sequences found no generator, and a slope scan of the R26 groups and the Fig. 5 dots against the first 20,000 draws of seed 5489 found no run of draws.
- **The mesoderm levels.** Where the ten levels of the pCX mesoderm dots come from.
- **Reordered and extra draws.** Why some dots take draws from other positions (the trades and the draws after each block), why fig. S1D plots 22 mesoderm dots in another order, and why the stream positions 0-29, 150-157 and 194-349 appear in no dot. Possible explanations include edits of the plotted data after generation, or draws used by other code that are not plotted.

## Open checks

- The bioRxiv preprint of this work, "Durotaxis bridges phase transition as a function of tissue stiffness in vivo" (doi:10.1101/2023.01.05.522913, 6 January 2023, same first and senior authors), could not be downloaded here (bioRxiv refused the request). Its stiffness and YAP panels could be compared with the published ones.
- The figshare record 21779333 holds the authors' Illustrator files of every figure (Figure S1.ai 1.7 MB, Figure S5.ai 1.4 MB, Figure S6.ai 44 MB, Figure S11.ai 90 MB, Figure 4.ai 1.5 MB). They were not downloaded; they may contain the plotted data or the plotting layers.
- The main stiffness maps (Fig. 1B, 2A, 3D) are rendered 3D images; whether their colours follow the same values was not checked.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen of `sciadv.adl6366_sm.pdf`, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- **The kit's "0 of N".** The screen's kit (`rngdetect_replay_kit/`, next section) works in page coordinates (pt) and sets each value's tolerance to 1e-8 of it, below the precision of the PDF's stored coordinates, so its check reports "0 of N" even though every block fits to about 1e-4 pt. `replay.py` uses 0.002 pt, about ten times the largest difference it finds.
- **The kit's partial blocks.** Kit blocks F2B2-F2B5 (fig. S5A, positions 39-47, 92-100, 117-139 and 123-139) are the runs of T:Cre;Fn<sup>f/f</sup> dots that share one factor and one draw order; the recipe above explains them and the dots around them. The kit numbers the dots of a whole page in drawing order, so its block positions are offsets within the page, not dot numbers.
- **MATLAB and NumPy.** `rand` after `rng('default')` equals `np.random.RandomState(5489).random_sample()` draw for draw; MATLAB's `u(j+1)` is stream position `j`.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | sciadv.adl6366_sm.pdf [page 2], y 'p2-fam | `np.random.seed(5489)`, then `258.8220422368863 + -13.679959637320403 * np.random.random_sample(194)` | `rng('default')`, then `258.8220422368863 + -13.679959637320403 * rand(194, 1)` | 158–193 | 0 of 35 |
| F2B1 | sciadv.adl6366_sm.pdf [page 6], y 'p6-fam | `np.random.seed(5489)`, then `160.7910298014314 + -15.04803737445136 * np.random.random_sample(194)` | `rng('default')`, then `160.7910298014314 + -15.04803737445136 * rand(194, 1)` | 158–193 | 0 of 34 |
| F2B2 | sciadv.adl6366_sm.pdf [page 6], y 'p6-fam | `np.random.seed(5489)`, then `148.75687965819125 + -13.982559527641742 * np.random.random_sample(140)` | `rng('default')`, then `148.75687965819125 + -13.982559527641742 * rand(140, 1)` | 117–139 | 0 of 22 |
| F2B3 | sciadv.adl6366_sm.pdf [page 6], y 'p6-fam | `np.random.seed(5489)`, then `148.75689237161006 + -13.982586580123309 * np.random.random_sample(140)` | `rng('default')`, then `148.75689237161006 + -13.982586580123309 * rand(140, 1)` | 123–139 | 0 of 16 |
| F2B4 | sciadv.adl6366_sm.pdf [page 6], y 'p6-fam | `np.random.seed(5489)`, then `163.05023897957795 + -15.348421134695291 * np.random.random_sample(48)` | `rng('default')`, then `163.05023897957795 + -15.348421134695291 * rand(48, 1)` | 39–47 | 0 of 7 |
| F2B5 | sciadv.adl6366_sm.pdf [page 6], y 'p6-fam | `np.random.seed(5489)`, then `151.53891604763325 + -12.790201677754474 * np.random.random_sample(101)` | `rng('default')`, then `151.53891604763325 + -12.790201677754474 * rand(101, 1)` | 92–100 | 0 of 8 |
| F3B1 | sciadv.adl6366_sm.pdf [page 7], y 'p7-fam | `np.random.seed(5489)`, then `305.1471132400949 + -15.048007903916433 * np.random.random_sample(194)` | `rng('default')`, then `305.1471132400949 + -15.048007903916433 * rand(194, 1)` | 158–193 | 0 of 34 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this description |
| `Science-Advances-2024-PMC11259159-10.1126--sciadv.adl6366-ectoderm-stiffness-dots.csv` | the 1,307 plotted dots of the seven panels, with page coordinates and axis values |
| `axes.csv` | the tick marks used to calibrate each value axis |
| `box_lines.csv` | the red line drawn across each box, as a value |
| `extract_figure_points.py` | reads the dots, ticks and box lines from the two PDFs in `sources/` |
| `replay.py` | regenerates the values with NumPy and compares every dot; writes `compare.csv` |
| `replay.m`, `mt19937_seed5489_state.txt` | the same in MATLAB / GNU Octave |
| `compare.csv` | published, generated and difference for every dot |
| `checks.py` | cross-figure identities, the listed shifts, box means, t-tests, stream use |
| `make_overlays.py`, `overlays/` | the published panels with the reproduced dots marked |
| `fetch_sources.py` | downloads the published PDFs that the figure scripts read into `sources/` (public PMC Open Access copy, SHA-256 checked); the scripts call it themselves |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python extract_figure_points.py   # first downloads what it reads into sources/ (fetch_sources.py)
python replay.py
python checks.py
octave --no-gui --quiet replay.m
python make_overlays.py   # first downloads what it reads into sources/ (fetch_sources.py)
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgments). "This work was funded by the Canadian Institutes of Health Research (168992) to S.H. and Y.S. and the Canada First Research Excellence Fund/Medicine by Design (MbDGQ-2021-04) to S.H. and Y.S."
