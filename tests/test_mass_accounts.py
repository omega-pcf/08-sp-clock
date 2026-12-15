"""The two mass accounts — modes against area, temperature per bit, delta S.

Plan section 2, rows 45, 49, 57 and 58: ids ``D1``, ``D4``, ``D5`` and
``D6`` (``penrose_torre_demostraciones.py`` lines 354-361, 391-394,
488-491 and 492-498). All four are style A: each anchors a figure
``main.tex`` prints.

Site lines are of the current manuscript — 1238 (``m_x = 6.7\\times10^{10}``
kg in ``eq:counts``), 1241-1242 (``7\\times10^{24}`` for the 1 um ball,
``10^{-14}`` for the Earth, and the cite of D1), 870 (``93.737+8.044``,
repeated at 1224, and the cite of D4 at 1244), 516 (``u/M_PCF = 68.18``
keV), 1160 (``Delta S = 6\\times10^{-19}`` bits), 908 (``sigma*_u =
-89.5``), with D5 and D6 cited together at 1020 — and move with a prose
edit: the wave that touches the sentence updates the pattern in the same
pass (reconciliation rule 5).

Tolerance is the budget of two (``docs/style-guide.md`` §13.3, defect
D7): the printed precision of the asserted figure, and only a slack the
script's own check declares, named in ``spclock.constants`` and cited by
script line (``SLACK_D1_RATIO``, ``SLACK_D4_LOG``, ``SLACK_D4_REL``,
``SLACK_D5_TU``, ``SLACK_D5_IDENTITY``, ``SLACK_D6_RATIO``,
``SLACK_D6_SIGMA``).

Reported gaps — declared slacks whose center the manuscript does not
print, so no site literal retypes it (the precedent of
``test_record_rates.py`` for N1): ``SLACK_D1_MX`` and ``SLACK_D1_R1``
center on 6.74e10 and 7.3e24 while the manuscript prints
``6.7\\times10^{10}`` and ``7\\times10^{24}``; ``SLACK_D6_BITS``
centers on 6.2e-19 while the manuscript prints ``6\\times10^{-19}``.
Those figures assert at their printed precision instead; the round's
three relatives pass when evaluated (measured: 3.6e-4, 1.5e-3, 4.2e-3)
and are stated here, not asserted against a figure that does not exist.

Reconciliation (plan section 6.1): ``M = 313.84`` MeV of main.tex:533 is
asserted by R6.3 (``test_half_cell.py``) and is not repeated here — D5
reads the temperature ``u/M_PCF`` alone; the unit shift ``101.78`` of
main.tex:865 is V3's figure (``test_decoherence_and_units.py``), and D6
does not assert it — see that test's docstring for why the round's own
identity cannot run against the printed constant.
"""
from __future__ import annotations

import numpy as np

from spclock.constants import (
    CL,
    EPS0,
    EV,
    GN,
    HBAR,
    LP,
    M_EV,
    M_PCF,
    MP,
    PHI,
    U_EV,
    MLUMP_SILICA,
    SLACK_D1_RATIO,
    SLACK_D4_LOG,
    SLACK_D4_REL,
    SLACK_D5_IDENTITY,
    SLACK_D5_TU,
    SLACK_D6_RATIO,
    SLACK_D6_SIGMA,
)
from spclock.harness import S, anchor, figure_value, printed_precision, read_manuscript

# The Earth mass (script :357): a number one claim needs lives in that
# claim's module, citing the script line, not in spclock.constants.
EARTH_MASS = 5.972e24



def test_the_two_mass_accounts_agree_at_one_mass():
    """D1 (script :354-361): the mode count and the area count agree at m_x.

    Style A (plan row 45). Anchors: main.tex:1238 (``eq:counts``) prints
    ``m_x = 6.7\\times10^{10}`` kg, main.tex:1241-1242 prints
    ``7\\times10^{24}`` for the 1 um ball and ``10^{-14}`` for the
    Earth. Each figure asserts at its printed precision — 1e9, 1e24 and
    1e-14, the width of the last digit the manuscript prints (the
    ``10^{-14}`` form is read as its exponent and handed to
    ``printed_precision`` in Python notation, which it accepts). The
    round's own rule (:361) additionally asserts ``SLACK_D1_RATIO``, the
    identity that the ball's N/S_BH equals ``m_x/m`` — its two sides are
    computed quantities, so no literal is typed. ``SLACK_D1_MX`` and
    ``SLACK_D1_R1`` are reported, not asserted: their centers 6.74e10
    and 7.3e24 are figures the manuscript does not print (see the module
    docstring).
    """
    tex = read_manuscript()
    cross_figure = anchor(
        r"m_\\times=\\frac\{m_P\^2\}\{4\\pi M\}=([\d.]+\\times10\^\{\d+\})", tex
    ).group(1)
    ball_figure = anchor(r"larger by \$([\d.]+\\times10\^\{\d+\})\$", tex).group(1)
    earth_match = anchor(r"Earth the\s+smaller by \$10\^\{(-\d+)\}\$", tex)

    m_kg = M_EV * EV / CL ** 2                 # M in kg (script :354)
    m_cross = MP ** 2 / (4 * np.pi * m_kg)     # m_x = m_P^2/(4 pi M) (:355)
    ball_ratio = (MLUMP_SILICA / m_kg) / (     # N/S_BH of the 1 um ball (:359)
        4 * np.pi * GN * MLUMP_SILICA ** 2 / (HBAR * CL)
    )
    earth_ratio = m_cross / EARTH_MASS         # the Earth's N/S_BH (:358)

    assert abs(m_cross - figure_value(cross_figure)) <= printed_precision(
        cross_figure
    )
    assert abs(ball_ratio - figure_value(ball_figure)) <= printed_precision(
        ball_figure
    )
    earth_value = 10.0 ** int(earth_match.group(1))
    earth_figure = f"1e{earth_match.group(1)}"
    assert abs(earth_ratio - earth_value) <= printed_precision(earth_figure)
    assert abs(ball_ratio / (m_cross / MLUMP_SILICA) - 1) <= SLACK_D1_RATIO


def test_coincidence_mass_is_planck_times_the_cell_number():
    """D4 (script :391-394): m_x = m_P (M_Pl/M)/4 pi — the open cell number.

    Style A (plan row 49). Anchors: main.tex:870 prints the shift split
    ``93.737+8.044``, whose first term is ``log_phi(M_Pl/M)``, the
    number of cells this claim is about (repeated standalone at 1224;
    the cite of D4 is at 1244). The round's own rule (:394) is asserted
    with both of its declared tolerances against the parsed figure:
    ``SLACK_D4_LOG`` (2e-3, the round's bound) and the figure's printed
    precision (1e-3), plus ``SLACK_D4_REL`` on the coincidence itself —
    the relative bound multiplied by the site's own left-hand side, the
    product never typed (the ``constants.py`` comment for :394).
    """
    tex = read_manuscript()
    cells_figure = anchor(r"\\sqrt2\)=([\d.]+)\+", tex).group(1)

    m_kg = M_EV * EV / CL ** 2                 # M in kg (script :354)
    m_cross = MP ** 2 / (4 * np.pi * m_kg)     # the coincidence mass (:355)
    ratio_cells = MP / m_kg                    # M_Pl/M, the cells (:391)
    log_cells = np.log(ratio_cells) / np.log(PHI)

    assert abs(log_cells - float(cells_figure)) <= printed_precision(cells_figure)
    assert abs(log_cells - float(cells_figure)) <= SLACK_D4_LOG
    lhs = m_cross / MP
    assert abs(lhs - ratio_cells / (4 * np.pi)) <= SLACK_D4_REL * lhs


def test_temperature_per_bit_is_6818_kev():
    """D5 (script :488-491): T = u/M_PCF = 68.18 keV and M T = u^2.

    Style A (plan row 57). Anchors: main.tex:516 prints
    ``u/M_PCF = 68.18`` keV (the cite of D5 and D6 is at 1020). The
    figure asserts at its printed precision (0.01) and the round's own
    rule (:491) asserts ``SLACK_D5_TU`` against the same parsed figure —
    the two bounds coincide here, as they do for N1's ``0.049`` row in
    ``test_record_rates.py`` — plus ``SLACK_D5_IDENTITY`` on the
    identity ``M T = u^2``, whose sides are all computed quantities.
    ``M = 313.84`` MeV of main.tex:533 belongs to R6.3
    (``test_half_cell.py``, plan section 6.1) and is not asserted here.
    """
    tex = read_manuscript()
    figure = anchor(r"u/\\Mpcf=([\d.]+)\$~keV", tex).group(1)

    t_u = U_EV / M_PCF                        # temperature per bit, eV (:488)

    assert abs(t_u / 1e3 - float(figure)) <= printed_precision(figure)
    assert abs(t_u / 1e3 - float(figure)) <= SLACK_D5_TU
    assert abs(M_PCF * U_EV * t_u / U_EV ** 2 - 1) <= SLACK_D5_IDENTITY


def test_delta_s_bits_match_the_shifted_level():
    """D6 (script :492-498): Delta S = E_G/T = S(sigma* + 101.78), -89.5.

    Style A (plan row 58). Anchors: main.tex:1160 prints
    ``Delta S = 6\\times10^{-19}`` bits and main.tex:908 prints
    ``sigma*_u = -89.5`` (D5 and D6 are cited together at 1020). The
    round's own rule (:498) is asserted on its computed sides:
    ``SLACK_D6_RATIO`` on the identity Delta S against the shifted level
    of the tower, and ``SLACK_D6_SIGMA`` against the parsed ``-89.5`` —
    equal here to the figure's printed precision (0.1), both asserted.
    The bits figure asserts at its printed precision (1e-19): the
    round's own center 6.2e-19 is not printed by the manuscript, so
    ``SLACK_D6_BITS`` is reported, never retyped (module docstring).

    The shift: the round checks the identity against the shift it
    computes at :240, ``log(E_l/u)/log(phi) = 101.7809`` — not against
    the printed ``101.78`` that ``spclock.constants.SHIFT_LEVELS``
    carries for V3 (whose figure this test does not assert, one owner
    per claim). Substituting the printed constant fails the round's own
    1e-9 identity (measured 4.5e-4), so the shift is recomputed here
    exactly as :240 does, and ``sig_ell`` as :495 does.
    """
    tex = read_manuscript()
    bits_figure = anchor(r"\\Delta S=([\d.]+\\times10\^\{-\d+\})", tex).group(1)
    sigma_figure = anchor(r"\\sigma\^\*_u=(-?[\d.]+)", tex).group(1)

    eg_ev = 1.2 * GN * MLUMP_SILICA ** 2 / 1e-6 / EV   # E_G of the ball, eV (:492)
    t_u = U_EV / M_PCF                                 # temperature per bit (:488)
    ds_bits = eg_ev / t_u                              # Delta S = E_G/T (:493)
    e_l_ev = HBAR * CL / (np.sqrt(2) * LP) / EV        # E_ell = hbar c/ell (:494)
    sigma_ell = np.log(eg_ev / e_l_ev / EPS0) / np.log(PHI)   # level in ell (:495)
    shift = np.log(e_l_ev / U_EV) / np.log(PHI)        # the unit shift (:240)

    assert abs(ds_bits / S(sigma_ell + shift) - 1) <= SLACK_D6_RATIO
    assert abs(ds_bits - figure_value(bits_figure)) <= printed_precision(
        bits_figure
    )
    assert abs(sigma_ell + shift - float(sigma_figure)) <= SLACK_D6_SIGMA
    assert abs(sigma_ell + shift - float(sigma_figure)) <= printed_precision(
        sigma_figure
    )
