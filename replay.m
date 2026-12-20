% Regenerate the plotted stiffness and YAP-ratio values of Zhu et al. 2024 (Sci. Adv. 10, eadl6366)
% and compare them dot by dot with the values read from the PDFs (the points CSV written by
% extract_figure_points.py). Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave's rng('default') is a different state, so under Octave the same Mersenne
% Twister state is loaded from mt19937_seed5489_state.txt (624 state words plus the position word).
% Same claims and tolerance (0.002 pt on the page) as replay.py.

NAME = 'Science-Advances-2024-PMC11259159-10.1126--sciadv.adl6366-ectoderm-stiffness-dots';
TOL_PT = 0.002;

% ---- run 1: effective stiffness values (Pa*m) --------------------------------------------
if exist('OCTAVE_VERSION', 'builtin')        % a fresh MATLAB session = rng('default');
  rand('state', load('mt19937_seed5489_state.txt'));   % Octave: load the same state
else
  rng('default');
end
u = rand(1, 490);                               % u(j+1) is stream position j
fprintf('first draws: %.4f %.4f %.4f %.4f\n', u(1:4));
f = [1.146475e-3*ones(1, 9), 1.07663e-3*ones(1, 9), 1.17699e-3*ones(1, 11)];
d = 31:59;  d(25) = 60;
fn_ecto = f .* (0.43 + 0.36*u(d));
f = [1.146475e-3*ones(1, 19), 1.07663e-3*ones(1, 38), 1.17699e-3*ones(1, 29)];
d = 61:146;
d([5 6 20 21]) = d([20 21 5 6]);
d([27 28 31 32]) = d([31 32 27 28]);
d([42 46]) = d([46 42]);
d(11:14) = 147:150;
fn_meso = f .* (0.70 + 0.30*u(d));
pcx_ecto = 0.52e-3 + 0.38e-3*u(159:194);
k = [17 13 28 21 20 16 24 17 17 13 16 20 20 24 24 24 17 24 24 20 ...
     20 17 16 20 16 28 17 16 24 21 16 17 28 20 17 16 20 28 21 21 ...
     26 27 17 24 16 17 24 16 20 16 20 20 24 20 17 17 24 20 17 17 ...
     24 20 24 24 20 24 20 24 17 13 24 20 17 20 20 16 24 17 24 17 ...
     24 17 24 17 24 24 24 20 20 24 20 20 20 20 24 24 17 24 24 24 ...
     16 20 24 17 24 20 17 20 20 24 17 24 20 20 16 20 24 16 20 20 ...
     20 20 16 20 16 16 20 20 20 20 16 16 13 20 16 20 16 20 14 20];
pcx_meso = (0.02 + 0.05*k)*1e-3 + 0.58e-3*u(351:490);
s1d = 1:140;
s1d([4 59 9 22 14 31 46 78 55 82 69 108 13 65 26 41 10 97 17 15 52 38]) = ...
    [59 4 22 9 31 14 78 46 82 55 108 69 65 13 41 26 97 17 10 52 38 15];
pcx_meso_s1d = pcx_meso(s1d);

% ---- run 2: YAP nuclear/cytoplasmic ratios (fig. S11C) ------------------------------------
if exist('OCTAVE_VERSION', 'builtin')        % a fresh MATLAB session = rng('default');
  rand('state', load('mt19937_seed5489_state.txt'));   % Octave: load the same state
else
  rng('default');
end
w = rand(1, 200);
d = 101:137;  d([7 12 15 19 21 23 29 34 36]) = [177 161 179 183 169 185 168 178 200];
yap_ant = 0.5 + 0.4*w(d);
d = 138:174;  d([21 30 31 32]) = [146 134 180 187];
yap_post = 0.5 + 0.4*w(d);

% ---- dots not claimed (see replay.py: NOT_CLAIMED) ------------------------------------------
skip = {'fig. S5A', 'T:Cre;Fnf/f;mTmG 20 som. ectoderm', [2 4 6 9 19 20 27]; ...
        'fig. S5A', 'T:Cre;Fnf/f;mTmG 20 som. mesoderm', [16 49 63 81]; ...
        'Fig. 4F',  'T:Cre;Fnf/f;mTmG 20 som. mesoderm', [16 49 63 81]; ...
        'fig. S1D', 'pCX-NLS:Cre;mTmG 21 som. mesoderm', [28 42]; ...
        'fig. S5A', 'pCX-NLS:Cre;mTmG 21 som. mesoderm', 42; ...
        'fig. S6D', 'pCX-NLS:Cre;mTmG 21 som. mesoderm', 42; ...
        'fig. S11C', 'Wnt5a+/- 20~21 som. ant.', [1 3 5 18 20 22 26 31 32 33 35 37]; ...
        'fig. S11C', 'Wnt5a+/- 20~21 som. post.', [9 17 24]};

% ---- read the plotted values and compare ---------------------------------------------------
fid = fopen([NAME '.csv'], 'r');
fgetl(fid);
C = textscan(fid, '%s %s %f %s %f %f %f %s %f %f', 'Delimiter', ',');
fclose(fid);
[fig, grp, dot, val, ppu] = deal(C{1}, C{2}, C{3}, C{9}, C{10});
pool = pcx_meso;  pool(42) = NaN;               % Fig. 4C: sorted values, nearest-value pairing
n_claim = 0;  n_ok = 0;  worst = 0;
for i = 1:numel(val)
  g = NaN;
  switch grp{i}
    case 'T:Cre;Fnf/f;mTmG 20 som. ectoderm', g = fn_ecto(dot(i));
    case 'T:Cre;Fnf/f;mTmG 20 som. mesoderm', g = fn_meso(dot(i));
    case 'pCX-NLS:Cre;mTmG 21 som. ectoderm', g = pcx_ecto(dot(i));
    case 'pCX-NLS:Cre;mTmG 21 som. mesoderm'
      if strcmp(fig{i}, 'fig. S1D')
        g = pcx_meso_s1d(dot(i));
      elseif strcmp(fig{i}, 'Fig. 4C')
        [m, j] = min(abs(pool - val(i)));
        if m * ppu(i) <= TOL_PT, g = pool(j); pool(j) = NaN; else, continue; end
      else
        g = pcx_meso(dot(i));
      end
    case 'Wnt5a+/- 20~21 som. ant.', g = yap_ant(dot(i));
    case 'Wnt5a+/- 20~21 som. post.', g = yap_post(dot(i));
    otherwise, continue;                         % groups with no generator match
  end
  skipped = false;
  for s = 1:size(skip, 1)
    if strcmp(skip{s, 1}, fig{i}) && strcmp(skip{s, 2}, grp{i}) && any(skip{s, 3} == dot(i))
      skipped = true;
    end
  end
  if skipped, continue; end
  n_claim = n_claim + 1;
  e = abs(val(i) - g) * ppu(i);
  worst = max(worst, e);
  if e <= TOL_PT, n_ok = n_ok + 1;
  else, fprintf('NOT REPRODUCED: %s %s dot %d\n', fig{i}, grp{i}, dot(i)); end
end
fprintf('largest |published - generated| %.1e pt (tolerance %.3f pt)\n', worst, TOL_PT);
fprintf('%d of %d claimed plotted values reproduced in MATLAB/Octave.\n', n_ok, n_claim);
if n_ok ~= n_claim, exit(1); end

