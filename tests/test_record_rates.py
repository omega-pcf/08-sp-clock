"""Record and rates — the times of tab:records and the figures of the text.

Ids served (plan section 2, rows 30, 31, 39, 47 and 62): ``R5.1`` and
``R5.2`` (script lines 249, 255), ``R8.1`` (line 305), ``D3`` (line 379)
and ``N1`` (line 547). The two registered ids of this group, ``C4``
(:296) and ``R8.2`` (:307), get no test by design (literature/reading
claims, class (c)): their rows live in ``tests/README.md``.

Ownership of ``tab:records`` is split by row (plan §6.1): this module
asserts the photon rows through R5.2, the dilation rows through R8.1 and
the two lifetime rows through N1 — never two tests on one row.

Site lines are of the current manuscript — 1126 (``4×10⁻¹⁰`` s), 1151-
1152 (``6.4×10⁻¹²``, ``1.5×10⁷``), 1153-1154 (``1.8×10²``, ``1.4×10⁴``),
1149-1150 (``0.084``, ``0.049``), 908 (``-168.0``), 1140
(``2.2×10⁻³⁰``), 1041 (``1.3×10⁻⁴``, ``2×10⁻¹⁰``), 1135 (result D3) —
and move with a prose edit: the wave that touches the sentence updates
the pattern in the same pass (reconciliation rule 5).

Tolerance is the budget of two (``docs/style-guide.md`` §13.3): the
printed precision of the asserted figure, and only a slack the script's
own check declares, named in ``spclock.constants`` (R5.1's band,
R5.2's two relatives, N1's four whose center the manuscript prints).
The script's 0.01 relatives behind R8.1 are *not* named there — one of
their centers (``1.356e4``) is a figure the manuscript does not print,
so those sites stay at printed precision per the N1 precedent — but its
ratio sub-check ``|τ(4 K)/τ(300 K) − T(300 K)/T(4 K)| < 1e-9`` (:305)
is named as ``SLACK_R8_1_RATIO`` and asserted, its center taken from
the bath temperatures the same two table rows print, never typed.
"""
from __future__ import annotations

import re

import numpy as np
import sympy as sp
from scipy.special import zeta

from spclock.constants import (
    CL,
    CST_CLOCK,
    GN,
    HBAR,
    KB,
    LP,
    MLUMP_SILICA,
    PHI,
    SHIFT_LEVELS,
    SIGMA_OBS,
    SLACK_N1_D34,
    SLACK_N1_SNU,
    SLACK_N1_TGH,
    SLACK_N1_TW,
    SLACK_R5_1_HI,
    SLACK_R5_1_LO,
    SLACK_R5_2_TCMB,
    SLACK_R5_2_T300,
    SLACK_R8_1_RATIO,
)
from spclock.harness import S, anchor, figure_value, printed_precision, read_manuscript, row, zlev



def _cell_figure(cells: list[str] | None) -> str:
    """The figure a ``tab:records`` cell prints, its ``$...$`` kept raw.

    ``None`` (no such row) and a cell without a figure raise
    ``ValueError``; the caller decides. Never asserts, never prints.
    """
    if cells is None:
        raise ValueError("main.tex: no such row in tab:records")
    match = re.search(r"\$([^$]+)\$", cells[1])
    if match is None:
        raise ValueError(f"tab:records cell carries no figure: {cells[1]!r}")
    return match.group(1)



def test_rubidium_phase_is_not_a_record():
    """R5.1 (script :249): πħ/mgd for rubidium at 54 cm is a phase, not a record.

    Style A (plan row 30): main.tex:1126 prints ``4\\times10^{-10}``~s
    for πħ/mgd. The round's own rule (:250) is the band
    ``SLACK_R5_1_LO < x < SLACK_R5_1_HI``; the anchor additionally holds
    at the figure's printed precision (1e-10), so both admissible
    tolerances are asserted and both are named in constants.
    """
    tex = read_manuscript()
    figure = anchor(r"would be \$([\d.]+\\times10\^\{-?\d+\})\$~s", tex).group(1)

    d_e_rb = 87 * 1.66054e-27 * 9.81 * 0.54  # Rb-87 atom, 54 cm, g (:249)
    phase = np.pi * HBAR / d_e_rb

    assert SLACK_R5_1_LO < phase < SLACK_R5_1_HI
    assert abs(phase - figure_value(figure)) <= printed_precision(figure)


def test_thermal_photon_times_match_table_records():
    """R5.2 (script :255): the photon rows of tab:records.

    Style A (plan row 31): main.tex:1151-1152 print ``6.4\\times10^{-12}``~s
    (300 K) and ``1.5\\times10^{7}``~s (2.725 K) — the photon rows this
    test owns (plan §6.1: N1 owns the lifetime rows, R8.1 the dilation
    rows). The round's own rule (:256) is the two relative slacks named
    in constants, asserted against the parsed figures; the printed-
    precision anchor is asserted too (each slack is tighter, so the
    pair is the round's rule plus the manuscript's own width).
    """
    t300_figure = _cell_figure(row("tab:records", "Thermal photons"))
    cmb_figure = _cell_figure(row("tab:records", "Cosmic background"))

    def decay_rate(a_, temperature):
        """Λ(a, T) of eq:bb, dielectric factor 1 (script :253)."""
        return (
            40320
            * 8
            * zeta(9)
            * CL
            * a_ ** 6
            / (9 * np.pi)
            * (KB * temperature / (HBAR * CL)) ** 9
        )

    t300 = 1.0 / (decay_rate(1e-6, 300.0) * 4e-12)
    cmb = 1.0 / (decay_rate(1e-6, 2.725) * 4e-12)

    assert abs(t300 / figure_value(t300_figure) - 1) <= SLACK_R5_2_T300
    assert abs(cmb / figure_value(cmb_figure) - 1) <= SLACK_R5_2_TCMB
    assert abs(t300 - figure_value(t300_figure)) <= printed_precision(t300_figure)
    assert abs(cmb - figure_value(cmb_figure)) <= printed_precision(cmb_figure)


def test_time_dilation_times_match_table_records():
    """R8.1 (script :305): the dilation rows of tab:records.

    Style A (plan row 39): main.tex:1153-1154 print ``1.8\\times10^{2}``~s
    (300 K) and ``1.4\\times10^{4}``~s (4 K) — the dilation rows this
    test owns (plan §6.1). Both figures assert at their printed
    precision (10 s and 10³ s), and the round's ratio sub-check
    ``|τ(4 K)/τ(300 K) − 75| < 1e-9`` (:305) asserts at the slack
    ``constants.py`` names as ``SLACK_R8_1_RATIO``. The ratio's center
    is ``T(300 K)/T(4 K)`` — the bath temperatures parsed out of the
    label cells of these very rows — because the manuscript prints 300
    and 4 but never prints 75 (a center the manuscript does not print
    is never typed; the two 0.01 relatives of :305 are left alone for
    the same reason, one of their centers ``1.356e4`` being unprinted).
    """
    room_row = row("tab:records", r"Time dilation.*300")
    cold_row = row("tab:records", r"Time dilation.*4")
    t300_figure = _cell_figure(room_row)
    t4_figure = _cell_figure(cold_row)
    # The bath temperatures the same two rows print: "$300$~K" and "$4$~K".
    t_room = float(anchor(r"\$([\d.]+)\$~K", room_row[0]).group(1))
    t_cold = float(anchor(r"\$([\d.]+)\$~K", cold_row[0]).group(1))

    def dilation_time(mass, dx, temperature):
        """τ of eq:pik (script :299-301), 20 u per molecule."""
        molecules = 3 * mass / (20.0 * 1.66054e-27)
        return (
            np.sqrt(2)
            * HBAR
            * CL ** 2
            / (np.sqrt(molecules) * KB * temperature * 9.81 * dx)
        )

    t300 = dilation_time(MLUMP_SILICA, 2e-6, t_room)
    t4 = dilation_time(MLUMP_SILICA, 2e-6, t_cold)

    assert abs(t300 - figure_value(t300_figure)) <= printed_precision(t300_figure)
    assert abs(t4 - figure_value(t4_figure)) <= printed_precision(t4_figure)

    # The round's own ratio sub-check (:305): tau is proportional to 1/T,
    # so the two times read in the ratio of their bath temperatures.
    ratio = t4 / t300
    assert abs(ratio - t_room / t_cold) < SLACK_R8_1_RATIO, (
        f"tau(4 K)/tau(300 K) = {ratio!r} against T(300 K)/T(4 K) = "
        f"{t_room / t_cold!r}, outside the round's slack {SLACK_R8_1_RATIO}"
    )


def test_relative_dilation_phase_is_the_clock_term():
    """D3 (script :379): the relative dilation phase is the clock's gtz term.

    Style B (plan row 47): main.tex:1135 cites the result and prints no
    standalone arabic figure, so no tex is parsed and the round's own
    rule (:379) asserts itself — with ``mc² -> E_int`` the difference of
    the two clock phases simplifies to ``E_int g Δx t /(ħ c²)``, exactly
    (sympy, as the plan's ``sy`` column marks this row).
    """
    m, g, t, c, hb, energy, z1, z2 = sp.symbols(
        "m g t c hbar E z1 z2", positive=True
    )

    def clock_phase(zz):
        """The phase of the mass clock, Proposition 1 (script :377)."""
        return (m / hb) * (g ** 2 * t ** 3 / 6 + g * t * zz)

    relative = sp.simplify((clock_phase(z1) - clock_phase(z2)).subs(m, energy / c ** 2))
    dilation_term = energy * g * (z1 - z2) * t / (hb * c ** 2)

    assert sp.simplify(relative - dilation_term) == 0


def test_text_figures_match_their_recomputations():
    """N1 (script :547): every figure the prose prints for the text.

    Style A (plan row 62). Anchors: the two lifetime rows of
    tab:records (main.tex:1149-1150, ``0.084`` and ``0.049`` — the rows
    this test owns, plan §6.1), the nucleon level main.tex:908
    (``-168.0``), main.tex:1140 (``2.2\\times10^{-30}``) and
    main.tex:1041 (``1.3\\times10^{-4}``, ``2\\times10^{-10}``). Every
    figure asserts at its printed precision; the round's own rule
    (:548-549) additionally asserts the four slacks whose center the
    manuscript prints. ``SLACK_N1_TC`` and ``SLACK_N1_D35`` are not
    asserted: the script centers them on 0.0835 and 2.2e-10, which
    nothing prints (main.tex:1149 prints 0.084, main.tex:1041 prints
    2e-10 — both anchored above at printed precision), and retyping an
    unprinted figure is what the parse rule exists to prevent.
    """
    tex = read_manuscript()
    contact_figure = _cell_figure(row("tab:records", "branches at contact"))
    wide_figure = _cell_figure(row("tab:records", "widely separated"))
    nucleon_figure = anchor(r"and a nucleon, \$(-?[\d.]+)\$", tex).group(1)
    tgh_figure = anchor(
        r"T_\{\\mathrm\{GH\}\}=([\d.]+\\times10\^\{-?\d+\})", tex
    ).group(1)
    d34_figure = anchor(r"deficit is \$([\d.]+\\times10\^\{-?\d+\})\$", tex).group(1)
    d35_figure = anchor(
        r"for \$3\$ and \$5\$, \$([\d.]+\\times10\^\{-?\d+\})\$", tex
    ).group(1)

    ball = MLUMP_SILICA                       # 1 μm silica ball (:535)
    t_wide = np.pi * HBAR / (1.2 * GN * ball ** 2 / 1e-6)    # widely separated (:536)
    t_contact = np.pi * HBAR / (0.7 * GN * ball ** 2 / 1e-6)  # at contact (:537)
    unit = np.sqrt(2) * LP                    # the length unit ℓ (:538)
    m_n, r_n = 1.6726e-27, 0.84e-15           # nucleon mass and radius (:539)
    sigma_nu = (
        zlev(2 * GN * m_n / CL ** 2 / unit) - zlev(r_n / unit) / 2 + CST_CLOCK + SHIFT_LEVELS
    )
    horizon = LP * PHI ** (SIGMA_OBS / 2)     # the observer's horizon radius (:542)
    t_gh = HBAR * CL / (2 * np.pi * KB * horizon)          # its Hawking temperature (:543)
    deficit_34 = 0.5 * np.exp(S(3) - S(4))    # Page deficit, levels 3 and 4 (:544)
    deficit_35 = 0.5 * np.exp(S(3) - S(5))    # levels 3 and 5 (:544)

    # Style A: every figure recomputed at the width main.tex prints it.
    assert abs(t_contact - figure_value(contact_figure)) <= printed_precision(contact_figure)
    assert abs(t_wide - figure_value(wide_figure)) <= printed_precision(wide_figure)
    assert abs(sigma_nu - figure_value(nucleon_figure)) <= printed_precision(nucleon_figure)
    assert abs(t_gh - figure_value(tgh_figure)) <= printed_precision(tgh_figure)
    assert abs(deficit_34 - figure_value(d34_figure)) <= printed_precision(d34_figure)
    assert abs(deficit_35 - figure_value(d35_figure)) <= printed_precision(d35_figure)

    # The round's own rule (:548-549): the four slacks whose center the
    # manuscript prints, asserted against those parsed figures. The
    # other two (SLACK_N1_TC, SLACK_N1_D35) center on figures nothing
    # prints and are reported, not asserted.
    assert abs(t_wide - figure_value(wide_figure)) <= SLACK_N1_TW
    assert abs(sigma_nu - figure_value(nucleon_figure)) <= SLACK_N1_SNU
    assert abs(t_gh / figure_value(tgh_figure) - 1) <= SLACK_N1_TGH
    assert abs(deficit_34 / figure_value(d34_figure) - 1) <= SLACK_N1_D34
