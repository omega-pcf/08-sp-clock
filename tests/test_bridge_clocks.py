r"""R3.1-R3.5 and B1 — the bridge and the clocks (delivered script lines 200-214, 519-526).

The drag round: the ER=EPR bridge ratio and the clock level of a lump.
R3.1-R3.4 are style B (pure value — not named in the prose, class (d)
audit); R3.5 and B1 are style A (parse-the-manuscript anchor): their
figures are printed by ``main.tex`` and each test reads the figure out
of the sentence it backs and asserts the recomputed value at the
figure's printed precision (``spclock.harness.printed_precision``, the
D7 default — no tolerance is typed at either site).

What each backs:

* R3.1 (:202-203) the bridge ratio is a cocycle and a round trip:
  ``T(1,4)T(4,7) = T(1,7)`` and ``T(9,2)T(2,9) = 1``;
* R3.2 (:204) in bits ``T(sigma_1,sigma_2) = (M_PCF+S(sigma_1)) /
  (M_PCF+S(sigma_2))`` — the entropy sum (``eq:bridgebits``);
* R3.3 (:205-206) at high levels the bridge is the clock ratio:
  ``T(60,58) = phi^2``;
* R3.4 (:207-208) consecutive levels are golden fragments:
  ``f = phi/(1+phi) = 1/phi``;
* R3.5 (:209-214) the clock level of a lump, ``E_G = eps(sigma*)``
  with ``sigma* = sigma_m - sigma_R/2 + c`` — style A: the manuscript
  prints ``c_∘ = 4.6032`` in ``eq:sigmastar`` and the test parses that
  figure, while the three lumps assert the energy at the slack
  ``constants.py`` names as ``SLACK_R3_5`` (:213);
* B1 (:519-526) the bridge carries the clock ratio from
  ``sigma = 6.39`` on — style A: the sentence ending "(result B1)"
  prints ``0.20/0.51/0.95/0.999`` at ``sigma = 3/6/12/20`` and the
  crossover ``6.39``, each parsed and asserted at its printed
  precision.
* ``R3.6`` (:215) is registered — a reading claim (the frame carries
  no heating term), no test and no ``\testref``; it gets a row in
  ``tests/README.md`` only (reconciliation rule 8).

Tolerances (budget of two, ``docs/style-guide.md`` §13.3, defect D7):

* R3.1 and R3.2 use the slacks ``constants.py`` names as
  ``SLACK_R3_1`` (:203) and ``SLACK_R3_2`` (:204);
* R3.3 uses ``SLACK_R3_3`` (:206, ``|T(60,58) - phi^2| < 1e-6``) and
  R3.4 ``SLACK_R3_4`` (:208, ``|f - 1/phi| < 1e-12``) — the round's
  own bounds, each several orders tighter than the ``np.isclose``
  defaults the site compared at while they went unnamed (measured
  -2.6e-11 and 1.1e-16);
* B1 asserts every figure at its printed precision (the D7 default),
  and the crossover additionally at the slack its record declares,
  ``SLACK_B1_CROSS`` (:526, ``|S(sigma_x) - M_PCF| < 1e-9``, measured
  -1.4e-14) in place of the ``np.isclose`` defaults it held before.

Reconciliation (rule 1): ``CST_CLOCK`` in ``constants.py`` is the one
copy of the R3.5 offset (read again by N1), and the ``101.78`` shift
printed next to it belongs to V3/D6 — not asserted here.
"""
from __future__ import annotations

import re

import numpy as np

from spclock.constants import (
    CST_CLOCK,
    M_PCF,
    PHI,
    SLACK_B1_CROSS,
    SLACK_R3_1,
    SLACK_R3_2,
    SLACK_R3_3,
    SLACK_R3_4,
    SLACK_R3_5,
)
from spclock.harness import (
    EG_sphere,
    S,
    eps,
    printed_precision,
    read_manuscript,
    zlev,
)

# The round's bridge (script :201): T(s1, s2) = (1 + eps(s1)) / (1 + eps(s2)).
def bridge(sigma_1: float, sigma_2: float) -> float:
    """The bridge ratio of the round (script :201).

    A pure helper — it never asserts and never prints (defect D2).
    """
    return float((1 + eps(sigma_1)) / (1 + eps(sigma_2)))


# --- The style-A anchors of main.tex ------------------------------------------
# Both regexes read the printed figure out of the sentence that carries
# it; a rephrased sentence moves the anchor and fails here, which is
# the point (plan §2, style A; reconciliation rule 5).

# eq:sigmastar, "c_\circ=\log_\golden\frac{3}{5\sqrt2\,\epsz}=4.6032".
_C_CLOCK_FIGURE = re.compile(r"c_\\circ=[^=]*=(\d+\.\d+)")

# The B1 sentence: "$0.20$ at $\sigma=3$, ... $0.999$ at $\sigma=20$".
_B1_FIGURE_AT = re.compile(r"\$([\d.]+)\$ at \$\\sigma=(\d+)\$")
# Its tail: "at $\sigma=\log_\golden(\Mpcf/\pi)=6.39$ (result B1)".
_B1_CROSS_FIGURE = re.compile(r"=(\d+\.\d+)\$")
_B1_SENTENCE_START = "The bridge carries the ratio of the clocks"
_B1_SENTENCE_END = "(result B1"


def test_bridge_ratio_is_a_cocycle_and_round_trip():
    """R3.1 (:203): ``T(1,4)T(4,7) = T(1,7)`` and ``T(9,2)T(2,9) = 1``.

    The bridge composes along a chain of levels (cocycle) and inverts
    on the way back (round trip). The round's own rule is both
    differences below ``1e-12``, the slack ``constants.py`` names as
    ``SLACK_R3_1`` (:203). Style B — the id is not named in the prose
    (class (d) audit).
    """
    cocycle = bridge(1, 4) * bridge(4, 7) - bridge(1, 7)
    round_trip = bridge(9, 2) * bridge(2, 9) - 1
    assert abs(cocycle) < SLACK_R3_1, f"cocycle difference {cocycle!r}"
    assert abs(round_trip) < SLACK_R3_1, f"round-trip difference {round_trip!r}"


def test_bridge_ratio_in_bits_is_the_entropy_sum():
    """R3.2 (:204): ``T = (M_PCF + S(sigma_1))/(M_PCF + S(sigma_2))``.

    In bits the bridge is the ratio of the entropy sums
    (``eq:bridgebits``, proved from ``eps = S/M_PCF``): the round's
    own rule ``|T(9,2) - (M_PCF+S9)/(M_PCF+S2)| < 1e-12`` with the
    slack ``constants.py`` names as ``SLACK_R3_2`` (:204). Style B —
    the proposition carries no standalone figure and the id is not
    named (class (d) audit).
    """
    difference = bridge(9, 2) - (M_PCF + S(9)) / (M_PCF + S(2))
    assert abs(difference) < SLACK_R3_2, f"bits form difference {difference!r}"


def test_high_level_bridge_ratio_is_phi_squared():
    """R3.3 (:206): ``T(60,58) = phi^2`` at high levels.

    With ``1 + eps(sigma) ~ eps(sigma)`` the bridge collapses onto the
    clock ratio ``S(60)/S(58) = phi^2`` (measured 2.6e-11 below it at
    level 60). Style B, id not named in the prose (class (d) audit).

    Tolerance: the round's own check declares
    ``|T(60,58) - phi^2| < 1e-6`` (:206), named in
    ``spclock.constants`` as ``SLACK_R3_3`` — asserted here in place
    of the ``np.isclose`` defaults the site compared at while the slack
    went unnamed (measured -2.6e-11, six orders inside it).
    """
    difference = bridge(60, 58) - PHI ** 2
    assert abs(difference) < SLACK_R3_3, (
        f"T(60,58) - phi^2 = {difference!r}, outside the round's slack "
        f"{SLACK_R3_3}"
    )


def test_consecutive_levels_are_golden_fragments():
    """R3.4 (:208): consecutive levels are golden fragments, ``f = 1/phi``.

    The fraction of the clock ratio the bridge carries between
    consecutive levels is ``f = phi/(1+phi)``, the golden partition of
    the additive law (``1/phi + 1/phi^2 = 1``). Style B, id not named
    in the prose (class (d) audit).

    Tolerance: the round's own check declares ``|f - 1/phi| < 1e-12``
    (:208), named in ``spclock.constants`` as ``SLACK_R3_4`` and
    asserted here in place of the ``np.isclose`` defaults the site
    held while the slack went unnamed (measured difference 1.1e-16,
    six orders inside it).
    """
    fraction = PHI / (1 + PHI)
    difference = fraction - 1 / PHI
    assert abs(difference) < SLACK_R3_4, (
        f"phi/(1+phi) - 1/phi = {difference!r}, outside the round's "
        f"slack {SLACK_R3_4}"
    )


def test_clock_level_energy_equals_shifted_epsilon():
    """R3.5 (:214): the clock level of a lump, ``E_G = eps(sigma*)``.

    ``sigma* = sigma_m - sigma_R/2 + c`` with the offset ``c`` that
    ``eq:sigmastar`` prints as ``c_∘ = 4.6032`` — style A: the figure
    is parsed out of the display (never typed) and ``CST_CLOCK`` is
    asserted against it at the printed precision of the parsed string
    (``printed_precision('4.6032') = 1e-5``; measured offset
    4.6031996830...). The three lumps of the round (script :211, with
    ``G_N = 1/2`` in the unit ``ell``) then assert the energy identity
    at ``SLACK_R3_5`` (:213). The manuscript cites the result at
    "(results R3.5, V3 and D6)"; the ``101.78`` shift printed in the
    same display belongs to V3 and D6 and is not asserted here
    (reconciliation rule 1).
    """
    match = _C_CLOCK_FIGURE.search(read_manuscript())
    assert match is not None, (
        "the c_∘ = 4.6032 anchor of eq:sigmastar moved in main.tex"
    )
    figure = match.group(1)
    assert abs(CST_CLOCK - float(figure)) <= printed_precision(figure), (
        f"c_∘ = {CST_CLOCK!r} against the printed {figure} at its "
        f"printed precision {printed_precision(figure)}"
    )
    for r_s, radius in ((0.3, 4.0), (2.0, 50.0), (7.0, 7.0)):
        energy = float(EG_sphere(1e12, 0.5, r_s, radius))
        sigma_star = zlev(r_s) - zlev(radius) / 2 + CST_CLOCK
        difference = abs(float(eps(sigma_star)) - energy)
        assert difference < SLACK_R3_5, (
            f"lump (r_s, R) = ({r_s}, {radius}): eps(sigma*) - E_G = "
            f"{difference!r}"
        )


def test_bridge_carries_the_clock_ratio_from_sigma_639():
    r"""B1 (:526): the bridge carries the clock ratio from ``sigma = 6.39``.

    The sentence ending "(result B1)" states the fraction of the
    consecutive-level clock ratio the bridge already carries —
    ``0.20`` at ``sigma = 3``, ``0.51`` at ``6``, ``0.95`` at ``12``
    and ``0.999`` at ``20`` — and the crossover where
    ``S(sigma) = M_PCF``, at ``sigma = 6.39``. Style A: every figure
    is parsed out of that sentence (the four fractions by their
    ``"$fig$ at $\sigma=N$"`` form, pinned to the levels 3, 6, 12, 20,
    and the crossover by the first decimal figure after an ``=``) and
    the recomputed value is asserted against it at the figure's own
    printed precision — ``1e-2`` for ``0.20/0.51/0.95`` and ``6.39``,
    ``1e-3`` for ``0.999``. B1 is not in the plan's §3 slack list, so
    the D7 printed precision is its whole budget (measured residuals:
    6.1e-4, 3.8e-3, -5.0e-4, -1.3e-4, -5.1e-3).

    The record's last conjunct, ``|S(sigma_x) - M_PCF| < 1e-9`` at the
    crossover (:526), is now named in ``spclock.constants`` as
    ``SLACK_B1_CROSS`` and asserted here in place of the
    ``np.isclose`` defaults the site held while it went unnamed
    (measured -1.4e-14).
    """
    tex = read_manuscript()
    end = tex.find(_B1_SENTENCE_END)
    assert end >= 0, "the (result B1) citation moved in main.tex"
    start = tex.rfind(_B1_SENTENCE_START, 0, end)
    assert start >= 0, "the B1 sentence moved in main.tex"
    window = tex[start:end]

    pairs = _B1_FIGURE_AT.findall(window)
    assert [int(level) for _, level in pairs] == [3, 6, 12, 20], (
        f"the B1 figures no longer read 0.20/0.51/0.95/0.999 at "
        f"sigma 3/6/12/20: {pairs}"
    )
    for figure, level in pairs:
        carried = float(np.log(bridge(int(level) + 1, int(level))) / np.log(PHI))
        tolerance = printed_precision(figure)
        assert abs(carried - float(figure)) <= tolerance, (
            f"sigma = {level}: carried fraction {carried!r} against the "
            f"printed {figure} at {tolerance}"
        )

    cross_figure = _B1_CROSS_FIGURE.search(window)
    assert cross_figure is not None, "the crossover figure 6.39 moved"
    figure = cross_figure.group(1)
    crossover = float(np.log(M_PCF / np.pi) / np.log(PHI))
    tolerance = printed_precision(figure)
    assert abs(crossover - float(figure)) <= tolerance, (
        f"crossover {crossover!r} against the printed {figure} at {tolerance}"
    )
    difference = S(crossover) - M_PCF
    assert abs(difference) < SLACK_B1_CROSS, (
        f"S({crossover!r}) - M_PCF = {difference!r}, outside the round's "
        f"slack {SLACK_B1_CROSS}"
    )
