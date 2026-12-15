r"""R1.1-R1.6 — the Penrose law on the tower (delivered script lines 175-186).

The six laws of the round's first Part-II round, every one style B
(pure value): the manuscript names only R1.4 and R1.5, at the proof of
the nested-diamonds proposition ("(results R1.4 and R2.1)") and at the
sentence "at small displacement ``E_G ~ 2\lambda^2 Gm^2/R`` ...
(result R1.5)", and neither sentence carries a standalone arabic figure
to parse out of the tex, so each test asserts the round's own rule with
no manuscript read (plan §2, style B; R1.1-R1.3 and R1.6 are not named
in the prose at all — class (d) audit).

What each backs:

* R1.1 (:176) ``eps(sigma)·tau(sigma) = pi`` at every level — the
  closure of the tower on the round's grid ``linspace(-5, 60, 14)``;
* R1.2 (:177) ``eps(sigma)/S(sigma) = 1/M_PCF`` — one energy per bit,
  constant along the tower;
* R1.3 (:178) ``S(sigma)·tau(sigma) = pi·M_PCF`` — time-scale
  conjugacy (CW6);
* R1.4 (:181) ``E_G`` of separated branches = ``(3/5)·T_R·S_BH`` with
  ``T_R = 1/(2 pi R)`` and ``S_BH = 4 pi G m^2``;
* R1.5 (:183) ``E_G/(2 lambda^2 G m^2/R) -> 1`` at small displacement;
* R1.6 (:186) the Penrose time falls as ``m^-2`` at fixed R — the
  slope of ``log(1/E_G)`` against ``log(m)`` over the round's mass grid.

Tolerances (budget of two, ``docs/style-guide.md`` §13.3, defect D7):

* R1.1-R1.3 assert with the round's own comparison — ``np.allclose``
  with numpy's defaults, exactly as the script's ``ok`` writes it (the
  form the plan declares admissible for PG4: numpy's own defaults, no
  constant and no site literal);
* R1.4 and R1.5 use the slacks the round declares and ``constants.py``
  names: ``SLACK_R1_4`` (:181) and ``SLACK_R1_5`` (:183);
* R1.6's round declares ``|slope + 2| < 1e-9`` (:186), which
  ``constants.py`` does NOT name — reported, not repaired: the site
  types no literal and uses ``np.isclose``'s numpy defaults instead
  (measured ``slope + 2 = 8.9e-16`` on this machine, so the claim
  ``m^-2`` is enforced with many orders of margin either way).

Reconciliation (rule 1): no other module owns any of these six ids;
R1.2's grid also covers the levels {0, 10, 40} that R2.2's record
re-checks, so the energy-per-bit copy lives only in R1.2.
"""
from __future__ import annotations

import numpy as np

from spclock.constants import M_PCF, SLACK_R1_4, SLACK_R1_5
from spclock.harness import EG_sphere, S, eps, tau

# The round's grid of levels (script :175): sig = np.linspace(-5, 60, 14),
# shared by R1.1, R1.2 and R1.3 (step 5, so it also holds 0, 10, 40).
LEVELS = np.linspace(-5, 60, 14)

# R1.4's separation fixture (script :179-180): G, m, R of the two
# placements, with lam = 1e12 far beyond the unit displacement so
# EG_sphere takes the separated-branches (outer) form.
G_SEPARATED = 0.5
M_SEPARATED = 3.0
R_SEPARATED = 2.0
LAM_SEPARATED = 1e12

# R1.5's small displacement (script :182).
LAM_SMALL = 1e-3


def test_epsilon_tau_is_pi_at_every_level():
    """R1.1 (:176): eps(sigma)·tau(sigma) = pi at every level.

    ``eps0·M_PCF = pi`` exactly by construction (constants :66-67), so
    the product carries only the rounding of the two constants: the
    round's own rule is ``np.allclose(eps(sig)*tau(sig), np.pi)`` over
    its grid, asserted here verbatim. Style B — the id is not named in
    the prose (class (d) audit).
    """
    assert np.allclose(eps(LEVELS) * tau(LEVELS), np.pi), (
        "eps(sigma)·tau(sigma) left pi on the round's level grid"
    )


def test_energy_per_bit_is_constant():
    """R1.2 (:177): eps(sigma)/S(sigma) = 1/M_PCF along the tower.

    The energy per bit is one inverse Planck-level mass whatever the
    level; the round's own rule is ``np.allclose(eps(sig)/S(sig),
    1/M_PCF)``. Style B, id not named in the prose.

    Reconciliation (rule 1): this test owns the claim, and R2.2's
    record re-checks it at sigma in {0, 10, 40} — levels this grid
    (step 5) contains — so the copy is absorbed here and dropped there.
    """
    assert np.allclose(eps(LEVELS) / S(LEVELS), 1 / M_PCF), (
        "energy per bit is not 1/M_PCF along the tower"
    )


def test_time_scale_conjugacy_is_pi_mpcf():
    """R1.3 (:178): S(sigma)·tau(sigma) = pi·M_PCF (CW6 conjugacy).

    The round's own rule is ``np.allclose(S(sig)*tau(sig),
    np.pi*M_PCF)`` — the product of the level's entropy and its
    lifetime is level-independent. Style B, id not named in the prose.
    """
    assert np.allclose(S(LEVELS) * tau(LEVELS), np.pi * M_PCF), (
        "S(sigma)·tau(sigma) left pi·M_PCF on the round's level grid"
    )


def test_separated_branches_energy_is_three_fifths_tr_sbh():
    """R1.4 (:181): E_G of separated branches = (3/5)·T_R·S_BH.

    Two placements at lam = 1e12 (the outer branch of ``EG_sphere``),
    temperature of the level of the size ``T_R = 1/(2 pi R)`` and
    entropy of the horizon ``S_BH = 4 pi G m^2``: the round divides
    the energy by that product and reads ``3/5`` — the factor of the
    uniform ball. The manuscript's proof of the nested-diamonds
    proposition ("(results R1.4 and R2.1)") carries no standalone
    figure, so style B: the round's own rule
    ``|ratio - 3/5| < 1e-9`` with the slack ``constants.py`` names as
    ``SLACK_R1_4`` (script line cited there).
    """
    energy = float(
        EG_sphere(LAM_SEPARATED, G_SEPARATED, M_SEPARATED, R_SEPARATED)
    )
    t_r = 1 / (2 * np.pi * R_SEPARATED)
    s_bh = 4 * np.pi * G_SEPARATED * M_SEPARATED ** 2
    ratio = energy / (t_r * s_bh)
    assert abs(ratio - 3 / 5) < SLACK_R1_4, (
        f"E_G/(T_R·S_BH) = {ratio!r}, expected 3/5 within {SLACK_R1_4}"
    )


def test_energy_is_quadratic_at_small_displacement():
    """R1.5 (:183): E_G/(2 lambda^2 G m^2/R) -> 1 at small displacement.

    At ``lambda = 1e-3`` (script :182) the inner polynomial of
    ``EG_sphere`` gives ``2 lambda^2 - 1.5 lambda^3 + 0.2 lambda^5``,
    so the ratio sits one linear term away from 1 — measured
    ``-7.5e-4``. Style B: the manuscript's sentence "(result R1.5)"
    prints no figure; the round's own rule
    ``|ratio - 1| < 1e-3`` uses the slack ``constants.py`` names as
    ``SLACK_R1_5`` (script line cited there).
    """
    lam = LAM_SMALL
    energy = float(EG_sphere(lam))  # G = m = R = 1, the round's defaults
    ratio = energy / (2 * lam ** 2)
    assert abs(ratio - 1) < SLACK_R1_5, (
        f"E_G/(2 lambda^2) = {ratio!r}, expected 1 within {SLACK_R1_5}"
    )


def test_penrose_time_falls_as_m_minus_two():
    """R1.6 (:186): the Penrose time falls as m^-2 at fixed R.

    The round fits ``log(1/E_G)`` against ``log(m)`` over
    ``ms = logspace(0, 3, 20)`` with ``G = R = 1`` and ``lam = 10``
    (the outer branch) and reads the slope: ``E_G`` is proportional to
    ``m^2`` there, so ``tau = 1/E_G`` falls as ``m^-2`` and the slope
    is ``-2`` (measured ``-1.9999999999999991``). Style B, id not
    named in the prose (class (d) audit).

    Tolerance, reported gap: the round's own check declares
    ``|slope + 2| < 1e-9`` (script :186) but ``constants.py`` does not
    name that slack (the plan's §3 list omits it too), and this worker
    may not edit the foundation — so the site types no literal and
    compares with ``np.isclose``'s numpy defaults (rtol=1e-5, atol=1e-8,
    the PG4 form). The orchestrator should name the round's slack and
    this assertion can then tighten to it; measured deviation today is
    8.9e-16, far inside either rule.
    """
    masses = np.logspace(0, 3, 20)
    slope = np.polyfit(
        np.log(masses), np.log(1 / EG_sphere(10.0, 1.0, masses, 1.0)), 1
    )[0]
    assert np.isclose(slope, -2.0), (
        f"the fitted exponent of the Penrose time is {slope!r}, not -2"
    )
