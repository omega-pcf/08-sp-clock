r"""R2.1-R2.2 — the lump with two levels (delivered script lines 190-198).

The size level and the horizon level of one lump, both style B (pure
value): R2.1 is named in the manuscript at the proof of the
nested-diamonds proposition ("(results R1.4 and R2.1)") but that proof
carries no standalone arabic figure, and R2.2 is not named in the prose
at all (class (d) audit) — so each test asserts the round's own rule
with no manuscript read (plan §2, style B).

What each backs:

* R2.1 (:191-195) ``E_G = (3/5)·T_GH(sigma_R)·S(sigma_m)`` in the
  unit ``ell`` with ``G = ell_P = 1``, over the round's three lumps
  ``(m, R) = (1e-3, 1), (0.2, 5), (3, 40)`` with ``r_s = 2m`` — the
  size level read from the area law;
* R2.2 (:196-198) the two temperatures of the corpus differ:
  ``T_GH(sigma) = H(sigma)/2 pi = sqrt(2) phi^(-sigma/2)/(2 pi)`` falls
  with the level while ``T = 1/M_PCF`` is the level's temperature.

Tolerances (budget of two, ``docs/style-guide.md`` §13.3, defect D7):

* R2.1 uses the slack the round declares and ``constants.py`` names as
  ``SLACK_R2_1`` (:194), multiplied by ``max(1, lhs)`` exactly as the
  round's rule writes it — the site never types the product;
* R2.2 uses the lower bound its round declares, ``SLACK_R2_2`` (:198,
  ``|T_GH(0) - T_GH(10)| > 1e-3``), asserted exactly as the record
  writes it — tighter than the bare ``T_GH(0) > T_GH(10)`` the site
  held while the bound went unnamed — plus the round's own law as the
  ratio ``T_GH(0)/T_GH(10) = phi^5`` compared at ``np.isclose``'s
  numpy defaults (measured gap 0.2048, ratio off ``phi^5`` by 2e-15).

Reconciliation (rule 1): R2.2's record carries a second conjunct,
``eps(s)/S(s) = 1/M_PCF`` at ``s`` in {0, 10, 40}; that is R1.2's
claim and R1.2's grid holds all three levels, so the copy is absorbed
by ``test_energy_per_bit_is_constant`` and dropped here.
"""
from __future__ import annotations

import numpy as np

from spclock.constants import PHI, SLACK_R2_1, SLACK_R2_2
from spclock.harness import EG_sphere

# The round's three lumps (m, R), script :191, with r_s = 2m (:192).
LUMPS: tuple[tuple[float, float], ...] = (
    (1e-3, 1.0),
    (0.2, 5.0),
    (3.0, 40.0),
)

# Beyond the unit displacement the round evaluates the separated
# branches of E_G (script :193).
LAM_SEPARATED = 1e12


def t_gh(sigma: float) -> float:
    """Temperature of the size level, ``T_GH(sigma) = H(sigma)/2 pi``.

    The round's own law (script :196): ``sqrt(2) phi^(-sigma/2)/(2 pi)``.
    A pure helper — it never asserts and never prints (defect D2).
    """
    return float(np.sqrt(2) * PHI ** (-sigma / 2) / (2 * np.pi))


def test_size_level_energy_is_three_fifths_tgh_s():
    """R2.1 (:195): ``E_G = (3/5)·T_GH(sigma_R)·S(sigma_m)`` per lump.

    In the unit ``ell`` with ``G = ell_P = 1``, the energy of the
    displaced sphere equals three fifths of the temperature of the
    level of the size times the entropy of the level of the mass, with
    the size level read from the area law (``r_s = 2m`` and the round's
    own right-hand side of :193). The round loops its three lumps and
    ``and``s the three checks; this test asserts inside the same loop,
    at the slack ``constants.py`` names as ``SLACK_R2_1`` (:194)
    multiplied by ``max(1, lhs)`` — the round's own scaling, the site
    never types the product. Style B: the manuscript's
    "(results R1.4 and R2.1)" proof prints no standalone figure.
    """
    for mass, radius in LUMPS:
        r_s = 2 * mass
        lhs = float(EG_sphere(LAM_SEPARATED, 1.0, mass, radius))
        rhs = (
            3
            / 5
            * (r_s / radius) ** 2
            * (1 / (2 * np.pi * radius))
            * np.pi
            * radius ** 2
        )
        assert abs(lhs - rhs) < SLACK_R2_1 * max(1.0, lhs), (
            f"lump (m, R) = ({mass}, {radius}): E_G = {lhs!r} vs "
            f"(3/5)·T_GH·S = {rhs!r}"
        )


def test_the_two_temperatures_of_the_tower_differ():
    """R2.2 (:198): the two temperatures of the corpus differ.

    ``T_GH(sigma)`` (the temperature of the level of the size, script
    :196) falls as ``phi^(-sigma/2)`` while ``T = 1/M_PCF`` is the
    level's temperature, so at sigma 0 against sigma 10 the two read
    apart by the factor ``phi^5 = 11.09...`` — not float noise. Style
    B, id not named in the prose (class (d) audit).

    Tolerance: the round's check writes ``|T_GH(0) - T_GH(10)| > 1e-3``
    (:198), the bound ``constants.py`` names as ``SLACK_R2_2`` and this
    site asserts verbatim — the claim stated at the round's own
    magnitude, not just as a bare ordering — and the ratio against
    ``phi^5`` (the round's own law, compared at ``np.isclose``'s numpy
    defaults) pins the size of the gap. Measured: difference 0.2048,
    ratio off ``phi^5`` by 2e-15.

    The record's second conjunct (``eps(s)/S(s) = 1/M_PCF`` at
    s in {0, 10, 40}) is R1.2's claim, absorbed there — see the module
    docstring.
    """
    at_zero = t_gh(0.0)
    at_ten = t_gh(10.0)
    assert abs(at_zero - at_ten) > SLACK_R2_2, (
        f"T_GH(0) - T_GH(10) = {at_zero - at_ten!r}, inside the round's "
        f"declared separation {SLACK_R2_2}"
    )
    assert np.isclose(at_zero / at_ten, PHI ** 5), (
        f"T_GH(0)/T_GH(10) = {at_zero / at_ten!r}, expected the factor "
        f"phi^5 = {PHI ** 5!r}"
    )
