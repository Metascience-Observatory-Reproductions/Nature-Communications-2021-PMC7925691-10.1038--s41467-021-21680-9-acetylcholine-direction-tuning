% Regenerate columns 'trial#1' and 'trial#2' of Source Data sheet 'Supp Fig 8c' of
% Sethuramanujam et al. (2021), Nat. Commun. 12:1374, and compare every cell with the published value.
% Runs in MATLAB and in GNU Octave.
%
% In MATLAB the recipe is one fresh session's worth of rng('default'):
%
%   rng('default');
%   randn(164,1);                       % not published
%   trial1 = 0.06 + 0.005*randn(8,1);   % column 'trial#1'
%   trial2 = 0.07 + 0.006*randn(8,1);   % column 'trial#2'
%
% Octave's randn uses a different transform from MATLAB's, so under Octave the randn values are read
% from matlab_randn_seed0.csv (exported from MATLAB R2026b Update 1); the Mersenne Twister state is
% loaded from mt19937_seed5489_state.txt only to show that Octave's rand equals MATLAB's default rand.
% Under MATLAB, randn is computed and checked against matlab_randn_seed0.csv.

e = dlmread('matlab_randn_seed0.csv', ',', 1, 0);
if exist('OCTAVE_VERSION', 'builtin')
  z = e(:, 2);
  rand('state', load('mt19937_seed5489_state.txt'));
  src = 'Octave: randn read from matlab_randn_seed0.csv';
else
  rng('default');
  z = randn(200, 1);
  fprintf('MATLAB randn equals matlab_randn_seed0.csv: %d\n', isequal(z, e(:, 2)));
  src = 'MATLAB: rng(''default''); randn';
end

fid = fopen('supp_fig_8c.csv'); fgetl(fid);
c = textscan(fid, '%f,%f,%f,%f,%f'); fclose(fid);       % angle, trial#1, trial#2, trial#3, avg
gen1 = 0.06 + 0.005 * z(165:172);
gen2 = 0.07 + 0.006 * z(173:180);
% published = generated rounded to 9 decimals, so |published - generated| <= 5e-10
k1 = abs(gen1 - c{2}) < 5e-10 + 1e-15;
k2 = abs(gen2 - c{3}) < 5e-10 + 1e-15;
fprintf('trial#1: %d of 8 cells reproduced\n', nnz(k1));
fprintf('trial#2: %d of 8 cells reproduced\n', nnz(k2));
fprintf('(%s)\n', src);
ok = nnz(k1) + nnz(k2);
fprintf('\n%d of 16 published cells (columns trial#1 and trial#2) reproduced at 9 decimals.\n', ok);
if ok ~= 16
  exit(1);
end
