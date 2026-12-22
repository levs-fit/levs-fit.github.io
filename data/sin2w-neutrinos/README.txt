LEvS-fit data release
Low-energy weak mixing angle from neutrino data
================================================

Reference
  M. Atzori Corona, M. Cadeddu, N. Cargioli, F. Dordei, L. Ferro, C. Giunti,
  R. Pavarani, M. Sestu, "A consistent neutrino determination of the
  low-energy weak mixing angle", arXiv:2610.31254.

  If you use these data, please cite both this paper and the LEvS-fit website:
  LEvS-fit group (M. Atzori Corona et al.), updated results and plots
  available at https://levs-fit.github.io/

Web page
  https://levs-fit.github.io/data.html#sin2w-neutrinos

Content
  Delta chi^2 profiles of the low-energy weak mixing angle sin^2(theta_W)^low
  (Table II of the paper):

  File                     Data combination                        sin^2(theta_W)^low (1 sigma)
  sin2w_nuES_dchi2.txt     all neutrino-electron scattering data   0.233 +/- 0.008
  sin2w_CEvNS_dchi2.txt    all CEvNS data                          0.230 +/- 0.011
  sin2w_global_dchi2.txt   all neutrino data (global fit)          0.232 +/- 0.006

Format
  Plain text. Lines starting with "#" are comments.
  Two columns, separated by spaces:
    1. sin^2(theta_W)^low, from 0.15 to 0.30 in steps of 0.0015 (101 points)
    2. Delta chi^2 with respect to the best fit
  The best-fit value lies between grid points, so the smallest tabulated
  Delta chi^2 is close to, but not exactly, zero.
  The 1 sigma intervals above correspond to Delta chi^2 = 1.

Individual experiments
  The Delta chi^2 profiles of the individual experiments are not included.
  They are available from the authors upon reasonable request:
  levs-fit@lists.ca.infn.it
