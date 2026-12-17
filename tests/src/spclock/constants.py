"""Neutral shared numbers of the suite (package ``spclock``).

Constants only: every value here is stated by the manuscript or by the
delivered script ``penrose_torre_demostraciones.py`` — cited by its
script line — more than one claim test needs it, and nothing here
computes a claim or asserts: the claim tests own the assertions
(``docs/style-guide.md`` §13.1, defect D2).

Sections: the tower's neutral numbers, the physical constants of the
round, the figures two claims share (reconciliation rule 1: one owner
per claim, but exactly one copy of the shared number), the four seeds
of the round, and the tolerances.

The tolerance budget is two (``docs/style-guide.md`` §13.3, defect D7;
the family's "tolerance budget is two"):

1. **printed precision** — the width of the last digit the manuscript
   prints for the figure under assertion, computed from the printed
   string by ``spclock.harness.printed_precision``; no site types a
   decimal tolerance of its own;
2. **a declared slack** — one tolerance the delivered script's own
   check declares, inherited verbatim and named below with the script
   line that declares it.

A third literal typed at a test site is the defect.
"""
from __future__ import annotations

import numpy as np

# --- The tower (penrose_torre_demostraciones.py lines 65-71) -----------------
# S(σ) = π φ^σ, ε(σ) = ε₀ φ^σ, τ(σ) = M_PCF φ^(−σ): the neutral numbers
# of every level, used by the law tests of every round.
PHI = (1 + 5 ** 0.5) / 2                      # golden ratio (:65)
EPS0 = float(np.log(PHI) / (6 * np.sqrt(3)))  # ε₀ (:66)
M_PCF = float(6 * np.sqrt(3) * np.pi / np.log(PHI))  # M_PCF (:67)
# Area-law saturation, z = ½: σ_sat = −1.4404 — read by R6.1 (:262) and
# by D2 (:374), the two claims that meet at the threshold.
S_SAT = float(-np.log(2) / np.log(PHI))       # (:71)

# --- Physical constants of the round (lines 73-79) ---------------------------
HBAR = 1.054571817e-34                       # ħ (:73)
CL = 2.99792458e8                            # c (:73)
GN = 6.67430e-11                             # G (:73)
KB = 1.380649e-23                            # k_B (:73)
EV = 1.602176634e-19                         # eV in J (:74)
LP = float(np.sqrt(HBAR * GN / CL ** 3))     # Planck length (:75)
MP = float(np.sqrt(HBAR * CL / GN))          # Planck mass (:76)
U_EV = 4.626e6                               # the mass unit u of art. 9 (:77)
M_EV = 313.84e6                              # M = M_PCF·u, eV (:78)
E_BIT_U = U_EV / M_PCF * EV                  # energy per bit read in u, J (:79)

# --- Figures two claims share (reconciliation rule 1) ------------------------
# One copy each; the claim that owns the assertion cites this name.
# Silica ball R = 1 μm: read by R6.3 (:270), R8.1 (:302), D1 (:357) and
# D6 (:492).
MLUMP_SILICA = 2200 * 4 / 3 * np.pi * 1e-18  # (:245)
# The clock-level offset c of R3.5 (:209), read again by N1 (:541).
CST_CLOCK = float(np.log(3 / (5 * np.sqrt(2) * EPS0)) / np.log(PHI))
# The unit shift of V3 (:241 = 101.78), read again by D6 (:496) and by
# N1 (:541): the shared number lives once here.
SHIFT_LEVELS = 101.78
# The observer's level σ_obs = 583.789 of V3b (:242), read again by N1
# (:542) and by E2/E3 (:577).
SIGMA_OBS = 583.789

# --- Seeds of the round (kept exactly; determinism rule) ---------------------
SEED_I4B = 1                                 # I.4b Monte Carlo (:145)
SEED_V1 = 20261210                           # V1 spin-star (:218)
SEED_U = 7                                   # U1-U4 (:429)
SEED_PG1 = 13                                # PG1 Page simulation (:315)

# --- Tolerances: the budget is two ------------------------------------------
# (1) printed precision: spclock.harness.printed_precision(figure) —
#     never a literal at a site.
# (2) the declared slacks below: penrose_torre_demostraciones.py's own
#     check, inherited verbatim with the script line that declares it.
# Every name here is the round's rule, never re-derived.

# I.3 (:128): |t_argmin − pi| < 1e-4 and |overlap − |1 − 2p|| < 1e-6
SLACK_I3_TIME = 1e-4
SLACK_I3_OVERLAP = 1e-6
# I.4a (:144): |field quadrature − closed form| < 1e-4
SLACK_I4A = 1e-4
# I.4b (:155): |Monte Carlo − closed form| < 5e-3
SLACK_I4B = 5e-3
# I.6 (:164): |eps0·M_PCF − pi| < 1e-14
SLACK_I6 = 1e-14
# R1.4 (:181): |ratio − 3/5| < 1e-9
SLACK_R1_4 = 1e-9
# R1.5 (:183): |E_G/(2λ²Gm²/R) − 1| < 1e-3
SLACK_R1_5 = 1e-3
# R1.6 (:186): |fitted slope + 2| < 1e-9
SLACK_R1_6 = 1e-9
# R2.1 (:194): |lhs − rhs| < 1e-12·max(1, lhs) — the rule multiplies
# this slack by max(1, lhs); the site never types the product.
SLACK_R2_1 = 1e-12
# R2.2 (:198): the two temperatures read apart by more than 1e-3 —
# a lower bound the round declares, asserted as the record writes it.
SLACK_R2_2 = 1e-3
# R3.1 (:203): cocycle and round-trip differences < 1e-12
SLACK_R3_1 = 1e-12
# R3.2 (:204): |T(9,2) − (M_PCF+S9)/(M_PCF+S2)| < 1e-12
SLACK_R3_2 = 1e-12
# R3.3 (:206): |T(60,58) − φ²| < 1e-6
SLACK_R3_3 = 1e-6
# R3.4 (:208): |φ/(1+φ) − 1/φ| < 1e-12
SLACK_R3_4 = 1e-12
# R3.5 (:213): |ε(σ*) − E_G| < 1e-10
SLACK_R3_5 = 1e-10
# C2 (:284): |4·Var − 4p(1−p)| < 1e-12
SLACK_C2 = 1e-12
# C3 (:292): |E_G(d=6R) − 5/6| < 1e-3
SLACK_C3 = 1e-3
# V1 (:230): |τ_F/pred − 1| < 0.01
SLACK_V1 = 0.01
# V2 (:236): |r/√(N_B/N_A) − 1| < 0.01
SLACK_V2 = 0.01
# V3 (:241): |shift − 101.78| < 0.01
SLACK_V3 = 0.01
# V3b (:242): |R_dS/1.62e26 − 1| < 0.01
SLACK_V3B = 0.01
# R5.1 (:250): the band 3.5e-10 < πħ/mgd < 4.5e-10 (rubidium)
SLACK_R5_1_LO = 3.5e-10
SLACK_R5_1_HI = 4.5e-10
# R5.2 (:256): |t300/6.4e-12 − 1| < 0.01 and |tcmb/1.5e7 − 1| < 0.02
SLACK_R5_2_T300 = 0.01
SLACK_R5_2_TCMB = 0.02
# R6.1 (:262): |r_s − ½| < 1e-9, |zlev(r_s) − σ_sat| < 1e-9,
# |m_thr·1e9 − 7.69| < 0.01
SLACK_R6_1_RS = 1e-9
SLACK_R6_1_Z = 1e-9
SLACK_R6_1_UG = 0.01
# R6.2 (:263): |M_PCF·ε0/2 − π/2| < 1e-12
SLACK_R6_2 = 1e-12
# R6.3 (:269): |%deviation − 0.34| < 0.01
SLACK_R6_3 = 0.01
# R8.1 (:305): |τ(4 K)/τ(300 K) − T(300 K)/T(4 K)| < 1e-9 — the ratio
# sub-check of the dilation rows; its center is the ratio of the two
# bath temperatures the same table rows print, never a typed 75.
SLACK_R8_1_RATIO = 1e-9
# PG1 (:329): |simulated − exact Page| < 0.02
SLACK_PG1 = 0.02
# PG3 (:344): |S(τ_A) − 0.625| < 0.002 and |S(2τ_A) − log 2| < 1e-3
SLACK_PG3_ENT = 0.002
SLACK_PG3_LOG2 = 1e-3
# PG4 (:351): np.allclose(ratio_gap, c_gap) — numpy's own defaults
# (rtol=1e-5, atol=1e-8); no constant and no site literal.
# PG5 (:390): two ratios < 1e-12 and |higuchi − 0.0727| < 5e-5
SLACK_PG5_RATIO = 1e-12
SLACK_PG5_HIGUCHI = 5e-5
# D1 (:361): |m_cross/6.74e10 − 1| < 0.01, |ratio − 1| < 1e-9,
# |r1/7.3e24 − 1| < 0.01
SLACK_D1_MX = 0.01
SLACK_D1_RATIO = 1e-9
SLACK_D1_R1 = 0.01
# D2 (:374): |φ^σ_sat − ½| < 1e-12 and |φ^(σ_sat/2)/√2 − ½| < 1e-12
SLACK_D2 = 1e-12
# D4 (:394): relative 1e-6 on the coincidence, |log_φ(cells) − 93.737| < 2e-3
SLACK_D4_REL = 1e-6
SLACK_D4_LOG = 2e-3
# D5 (:491): |T/1e3 − 68.18| < 0.01 and |M·T/u² − 1| < 1e-12
SLACK_D5_TU = 0.01
SLACK_D5_IDENTITY = 1e-12
# D6 (:498): |ΔS/S(σ*+101.78) − 1| < 1e-9, |ΔS/6.2e-19 − 1| < 0.01,
# |σ*_u + 89.5| < 0.1
SLACK_D6_RATIO = 1e-9
SLACK_D6_BITS = 0.01
SLACK_D6_SIGMA = 0.1
# B1 (:526): |S(σ×) − M_PCF| < 1e-9 at the crossover
SLACK_B1_CROSS = 1e-9
# D7 (:532): |3/G_N − 6| < 1e-15
SLACK_D7 = 1e-15
# U1 (:433): |p_argmax − ½| < 1e-9, |max 4p(1−p) − 1| < 1e-12 and
# |¼ − (½)²| < 1e-15
SLACK_U1_ARGMAX = 1e-9
SLACK_U1_MAX = 1e-12
SLACK_U1_CRAMER = 1e-15
# U2 (:442): the tail of the Kiely curve stays above 3.99 — the
# round's declared bound, asserted as the record writes it (a bound,
# not a width: it is a threshold the site compares against).
SLACK_U2_TAIL = 3.99
# U3 (:459): |t_cross/τ_D − 1/√(2f_eff)| < 0.005
SLACK_U3 = 0.005
# U5 (:482): |τ_b/τ_a − φ^(1/2)| < 1e-12
SLACK_U5 = 1e-12
# H1 (:400): |bulk − (S(k+2) − S(1))| < 1e-9·S(k+2) — relative, the
# site never types the product.
SLACK_H1 = 1e-9
# E3 (:584-585): relative 0.01 (a/H, T_Unruh, T_GH, χ), |Δσ + 98.1| <
# 0.05, |2log_φχ − Δσ| < 1e-9, |horizon/(c²/g) − 1| < 1e-6
SLACK_E3_REL = 0.01
SLACK_E3_DSIG = 0.05
SLACK_E3_MATCH = 1e-9
SLACK_E3_DIST = 1e-6
# E8 (:608): |g²τ³/6c² / 2.10e-20 − 1| < 0.01
SLACK_E8 = 0.01
# N1 (:548-549): |contact − 0.0835| < 0.0005, |separated − 0.049| <
# 0.001, |σ*_u + 168.0| < 0.1, |T_GH/2.2e-30 − 1| < 0.03,
# |deficit/1.3e-4 − 1| < 0.04, |deficit/2.2e-10 − 1| < 0.02
SLACK_N1_TC = 0.0005
SLACK_N1_TW = 0.001
SLACK_N1_SNU = 0.1
SLACK_N1_TGH = 0.03
SLACK_N1_D34 = 0.04
SLACK_N1_D35 = 0.02

# --- G0-G7: gravity on the scale, the 2026-12-16 provenance (wave W6) --------
# The delivered script is OUTSIDE the tree by the operator's Q4 ruling
# (MRG-002 §3.2 S11): ``/home/aficio/Downloads/261216-superposition/
# penrose_torre_demostraciones (1).py``, sha256
# 97d4590f5d6e10cfb8afb869181bcea6dfd3470bae396aea7ca5bfed48be77dd
# (MRG-002 §0.2), whose G block is lines 635-746. The slacks below are
# its own checks, inherited verbatim with the line that declares them;
# the ids' tests live in ``tests/test_g_gravity.py``.
# G0 (:646): |log_phi(M_PCF^2/pi) - 15.149| < 0.002
SLACK_G0 = 0.002
# G1 (:663): |x/4.484e32 - 1| < 2e-3 for each of the four routes — the
# relative bound only; its center 4.484e32 is a figure the manuscript does
# not print, so no site types it (MRG-002 §4 W6).
SLACK_G1 = 2e-3
# G5 (:721): |sigma_P - 7.105| < 0.001 and |k(sigma_P) - sqrt2| < 1e-12
# (also on |S(sigma_P)/M_PCF - sqrt2|)
SLACK_G5_SP = 0.001
SLACK_G5_ROOT2 = 1e-12
# G5 (:722): |eps(sigma_P) E_ell / E_P - 1| < 1e-12
SLACK_G5_UNIT = 1e-12
# G5 (:723): |sigma_P|_u - 108.89| < 0.01
SLACK_G5_SPU = 0.01
# G5 (:724): |(sigma_P|_u - sigma_P|_M) - 15.149| < 0.002
SLACK_G5_DIFF = 0.002
# G5 (:724): |g(sigma_G) - 0.0073| < 1e-4. The m0 = M side of the same
# line is the bound 1e-39 < g < 1e-38, read from the manuscript's printed
# decade ("order of $10^{-39}$") at the test site, never retyped.
SLACK_G5_GG = 1e-4
# G6 (:737): |lhs/rhs - 1| < 1e-12 and |e^{-L^2/4t} - e^{-pi/N}| < 1e-15
SLACK_G6_POISSON = 1e-12
SLACK_G6_POISSON_EXP = 1e-15
# G6 (:742): |w(n) - figure| < 1e-3, the same declared tolerance on all
# four of w(1), w(2), H(1), H(2)
SLACK_G6_WH = 1e-3
