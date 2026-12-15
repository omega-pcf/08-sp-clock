"""The half cell — the capacity limit of the area law (ids R6.1-R6.4, D2).

Plan section 2, rows 32-35 and 46: the four rounds of the half-cell
claim (``penrose_torre_demostraciones.py`` lines 261-276) and the
discussion saturation (line 374). Styles: R6.1, R6.3 and D2 anchor a
figure ``main.tex`` prints (A); R6.2 and R6.4 assert the round's own
identity (B).

Site lines are of the current manuscript — 890 (``eq:halfcell``), 894
(``7.69`` μg, ``r_s >= ℓ/2``), 898-899 (the proof cites R6.1 and R6.2),
910-911 (``312.76``, ``0.34``%), 533 (``M = 313.84``), 1138 (result
R6.4), 598-599 (``-1.4404``, ``S = π/2``, ``z = ϱ = ½``) — and move with
a prose edit: the wave that touches the sentence updates the pattern in
the same pass (reconciliation rule 5).

Tolerance is the budget of two (``docs/style-guide.md`` §13.3, defect
D7): the printed precision of the asserted figure, and only a slack the
script's own check declares, named in ``spclock.constants``
(``SLACK_R6_1_*``, ``SLACK_R6_2``, ``SLACK_R6_3``, ``SLACK_D2``).
The 1e-12 checks behind R6.2 (:263) and D2 (:374) are named there too
and asserted at both sites, alongside the exact identities they follow
from — exactness implies the bound, but the round's own rule is stated
at the site that owns it.

Reconciliation (plan §6.1): the ``-1.4404`` of main.tex:598 is asserted
here once, by R6.1 (the threshold claim); D2 repeats no decimal anchor
and keeps only its own ``z = ϱ = ½`` figure.
"""
from __future__ import annotations

import re

import numpy as np
import sympy as sp

from spclock.constants import (
    CL,
    EPS0,
    GN,
    LP,
    M_EV,
    M_PCF,
    MP,
    PHI,
    S_SAT,
    SLACK_D2,
    SLACK_R6_1_RS,
    SLACK_R6_1_UG,
    SLACK_R6_1_Z,
    SLACK_R6_2,
    SLACK_R6_3,
)
from spclock.harness import anchor, printed_precision, read_manuscript, zlev

# The proton mass in MeV (script :269), read by R6.3 alone: a number one
# claim needs lives in that claim's module, not in spclock.constants.
M_PROTON_MEV = 938.272



def test_horizon_saturates_the_area_law_at_planck_over_2sqrt2():
    """R6.1 (script :261): the horizon sits on the saturation iff m >= m_P/2√2.

    Style A (plan row 32). Anchors: main.tex:894 prints the threshold
    mass ``7.69`` μg and the bound ``r_s >= ℓ/2``; main.tex:598 prints
    ``σ_sat = -1.4404`` (this test owns that decimal — plan §6.1, D2
    does not repeat it). The round's own rule is the three slacks of
    :262 named in constants: ``SLACK_R6_1_UG`` on the mass,
    ``SLACK_R6_1_RS`` on ``r_s = 1/2`` and ``SLACK_R6_1_Z`` on the
    level; the saturation figure asserts at its printed precision, the
    width of ``-1.4404`` (1e-4).
    """
    tex = read_manuscript()
    mass_figure = anchor(r"m\\ge m_P/2\\sqrt2=([\d.]+)", tex).group(1)
    half = 1.0 / float(anchor(r"r_s\\ge\\ell/(\d+)", tex).group(1))
    sat_figure = anchor(
        r"\\sigma_\{\\mathrm\{sat\}\}=-\\log_\\golden2=(-?[\d.]+)", tex
    ).group(1)

    m_thr = MP / (2 * np.sqrt(2))                       # threshold mass (:261)
    r_s = 2 * GN * m_thr / CL ** 2 / (np.sqrt(2) * LP)  # r_s in the unit ℓ (:261)

    assert abs(m_thr * 1e9 - float(mass_figure)) <= SLACK_R6_1_UG
    assert abs(r_s - half) <= SLACK_R6_1_RS
    assert abs(zlev(r_s) - S_SAT) <= SLACK_R6_1_Z
    assert abs(S_SAT - float(sat_figure)) <= printed_precision(sat_figure)


def test_half_cell_threshold_is_pi_over_two_bits():
    """R6.2 (script :263): ΔS >= M_PCF·ε0/2 = π/2 — the half cell.

    Style B (plan row 33): main.tex:890 (``ΔS >= M_PCF ε0/2 = π/2``) and
    main.tex:598 (``S = π/2``) carry no standalone arabic figure, so no
    tex is parsed and the round's own rule (:263) asserts itself:
    ``M_PCF·ε0/2`` and ``π/2`` are the same float here (difference
    0.0), inside the script's declared ``|diff| < 1e-12`` (:263), now
    named in ``spclock.constants`` as ``SLACK_R6_2`` and asserted
    here: the exact equality above implies it, and the round's own
    bound is stated at the site that owns it.
    """
    assert M_PCF * EPS0 / 2 == np.pi / 2
    difference = M_PCF * EPS0 / 2 - np.pi / 2
    assert abs(difference) < SLACK_R6_2, (
        f"M_PCF·ε0/2 − π/2 = {difference!r}, outside the round's slack "
        f"{SLACK_R6_2}"
    )


def test_bit_mass_is_the_constituent_mass():
    """R6.3 (script :268): the mass of a bit is the constituent mass m_p/3.

    Style A (plan row 34). Anchors: main.tex:910 prints ``m_p/3 =
    312.76`` MeV, main.tex:911 prints ``0.34``% and main.tex:533 prints
    ``M = 313.84`` MeV. The round's own rule (:269) is ``SLACK_R6_3``
    on the percentage deviation, asserted against the parsed figure; the
    two mass figures assert at their printed precision (0.01 MeV).
    """
    tex = read_manuscript()
    m_figure = anchor(r"\$M=([\d.]+)\$", tex).group(1)
    third_figure = anchor(r"m_p/3=([\d.]+)", tex).group(1)
    percent_figure = anchor(r"to\s+\$([\d.]+)\\%", tex).group(1)

    m_bit = M_EV / 1e6                 # the mass one bit carries, MeV (:78)
    constituent = M_PROTON_MEV / 3     # the constituent mass, MeV (:269)
    deviation = 100 * (m_bit - constituent) / m_bit

    assert abs(m_bit - float(m_figure)) <= printed_precision(m_figure)
    assert abs(constituent - float(third_figure)) <= printed_precision(third_figure)
    assert abs(deviation - float(percent_figure)) <= SLACK_R6_3


def test_newtonian_hamiltonian_separates_the_centre_of_mass():
    """R6.4 (script :276): the Newtonian H separates the centre of mass.

    Style B (plan row 35): main.tex:1138 cites the result and prints no
    figure, so the round's own rule (:276) is asserted directly — the
    internal Hamiltonian, rewritten around the centre of mass, equals
    ``P²/4m + p_r²/m + k r²/2`` (sympy, exact).
    """
    m, kk = sp.symbols("m k", positive=True)
    x1, x2, p1, p2 = sp.symbols("x1 x2 p1 p2", positive=True)
    X, r_, P, pr = sp.symbols("X r P p_r")

    internal = p1 ** 2 / (2 * m) + p2 ** 2 / (2 * m) + kk * (x1 - x2) ** 2 / 2
    hamiltonian = sp.expand(
        sp.simplify(
            internal.subs(
                {p1: P / 2 + pr, p2: P / 2 - pr, x1: X + r_ / 2, x2: X - r_ / 2}
            )
        )
    )
    separated = sp.expand(P ** 2 / (4 * m) + pr ** 2 / m + kk * r_ ** 2 / 2)

    assert hamiltonian == separated


def test_area_law_saturates_at_z_one_half():
    """D2 (script :374): 2πz² >= πz iff z >= 1/2, and z = ϱ = 1/2 at σ_sat.

    Style A (plan row 46): main.tex:599 prints ``z = ϱ = ½`` — the
    figure this test parses and the two radii are asserted against,
    exactly, the way the script's own :374 solve does (sympy, as the
    plan's ``sy`` column marks this row). The ``-1.4404`` of
    main.tex:598 belongs to R6.1 (plan §6.1, one owner per claim), so no
    decimal is asserted twice here. The script's 1e-12 bounds behind
    :374 are named in ``spclock.constants`` as ``SLACK_D2`` and
    asserted against the half this test parses out of the manuscript:
    the exact identities imply them, and the round's own bound is
    stated at the site that owns it (the center is the printed ``½``,
    never a typed decimal).
    """
    tex = read_manuscript()
    half_match = anchor(r"z=\\varrho=\\tfrac(\d)(\d)", tex)
    half = sp.Rational(int(half_match.group(1)), int(half_match.group(2)))

    z = sp.symbols("z", positive=True)
    assert sp.solve(sp.Eq(2 * sp.pi * z ** 2, sp.pi * z), z) == [half]

    phi = sp.symbols("phi", positive=True)
    sigma_sat = -sp.log(2) / sp.log(phi)
    assert sp.simplify(phi ** sigma_sat) == half
    assert sp.simplify(phi ** (sigma_sat / 2) / sp.sqrt(2)) == half

    # The round's own float check of the same two radii (:375), against
    # the half parsed above rather than a decimal typed at the site.
    level = -np.log(2) / np.log(PHI)
    ring = PHI ** level
    rho = PHI ** (level / 2) / np.sqrt(2)
    assert abs(ring - float(half)) < SLACK_D2, (
        f"z = {ring!r} at sigma_sat, outside the round's slack {SLACK_D2}"
    )
    assert abs(rho - float(half)) < SLACK_D2, (
        f"ϱ = {rho!r} at sigma_sat, outside the round's slack {SLACK_D2}"
    )
