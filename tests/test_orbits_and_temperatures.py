r"""Orbits and temperatures — §4.1, §4.2 and §4.3 (ids E1-E8).

Plan section 2, rows 63-70: the two frames of Penrose as two orbits
of one boost group, the accelerated observer's temperatures and level
shift, the Rindler/KMS interval, the two phase terms, the clock
reading difference, the energy in temperature form and the shared
slicing of static observers
(``penrose_torre_demostraciones.py`` lines 552-557, 558-576, 583-585,
588-598, 602-603, 606-608, 611-620 and 623-627).

Assertion styles (plan section 2):

* **A** (parse-the-manuscript anchor) — E3 (six printed figures of
  main.tex:744-746) and E8 (the printed lag and proper time of
  main.tex:777-778);
* **B** (pure value/identity) — E1, E2, E4, E5, E6 and E7: the citing
  sentences carry no standalone arabic figure, so each test asserts
  the round's own rule with no tex parse (sympy, as the plan's ``sy``
  column marks rows 63, 64, 66, 67, 69 and 70).

Manuscript sites covered (line numbers of the current ``main.tex``,
refreshed against the file at the time of writing):

* ``main.tex:731`` ("(result E1)") — E1;
* ``main.tex:714`` and ``main.tex:1198`` ("(result E2)") — E2;
* ``main.tex:744-746`` (``1.8\times10^{10}``, ``5.6\times10^{-11}``,
  ``-98.1``, ``9.2\times10^{15}``, ``4.0\times10^{-20}``,
  ``2.2\times10^{-30}``) — E3;
* ``main.tex:708`` and ``main.tex:1198`` ("(result E4)") — E4;
* ``main.tex:700`` ("(result E7)") — E7;
* ``main.tex:777-778`` (``2.1\times10^{-20}``~s, ``\tau=0.049``~s) — E8;
* ``main.tex:831`` ("(result E5)") — E5;
* ``main.tex:1278`` ("(result E6)") — E6.

No test here imports the delivered script: every computation is the
round's own formula, ported literally (reconciliation rule 2).

Tolerance is the budget of two (``docs/style-guide.md`` section 13.3,
defect D7): the printed precision of the asserted figure and only a
slack the round declares, named in ``spclock.constants`` — here
``SLACK_E3_DSIG``, ``SLACK_E3_MATCH``, ``SLACK_E3_DIST`` (:584-585)
and ``SLACK_E8`` (:608). **``SLACK_E3_REL`` is declared but not
asserted**: :584 centres it on the script's own ``.2e`` output
(``1.77e10``, ``5.64e-11``, ``3.98e-20``, ``2.24e-30``) — figures
neither main.tex (which prints ``1.8e10``, ``5.6e-11``, ``4.0e-20``,
``2.2e-30``) nor the record statement prints — and retyping an
unprinted figure is what the parse rule exists to prevent (the same
report as ``SLACK_N1_TC`` in ``test_record_rates``). Each affected
figure instead asserts at its printed precision, and the recomputed
values sit inside both bands (measured from the round's own run:
a/H = 1.77e10, χ = 5.640e-11, T_Unruh = 3.98e-20, T_GH = 2.24e-30).

Local helper: ``figure_value`` converts a printed figure — plain or
TeX-scientific — to a float. It is used by two tests of this module
(E3 and E8); each claim module keeps its own copy rather than
importing across test modules, and the orchestrator's closing pass
consolidates such duplicates into ``harness.py`` if a second module
needs them.

No ``slow`` marker: the plan's measurement (section 3) puts every
sympy id of this group at ≤ 0.48 s (E2 0.48, E4 0.22, E1, E5 ≤ 0.05),
and the marker follows the measurement.

Reconciliation (plan section 6.1): ``2.2\times10^{-30}`` is also
printed at main.tex:1140 for N1 — different claims (N1 owns the text
figures of that site, this module anchors the figure of E3's own
sentence at main.tex:746), each test parses its own site and keeps its
own assertion; the same holds for ``0.049``~s (E8's input at
main.tex:778, N1's lifetime row at main.tex:1150). The shared numbers
themselves (``SIGMA_OBS``) live once in ``spclock.constants``.
"""
from __future__ import annotations

import numpy as np
import sympy as sp

from spclock.constants import (
    CL,
    HBAR,
    KB,
    LP,
    PHI,
    SIGMA_OBS,
    SLACK_E3_DIST,
    SLACK_E3_DSIG,
    SLACK_E3_MATCH,
    SLACK_E8,
)
from spclock.harness import anchor, figure_value, printed_precision, read_manuscript

# Acceleration of gravity of the Earth (script :577): read by E3 and
# E8 of this module only, so the number lives with the claims that use
# it (a number one claim needs lives in that claim's module).
G_EARTH = 9.80665



def test_time_translation_keeps_the_static_radius():
    """E1 (script :557): the observer's time translation is the patch's dilatation.

    Style B (plan row 63): main.tex:731 cites "(result E1)" and carries
    no standalone arabic figure, so the round's own symbolic rule
    (:552-556) asserts itself, exactly (sympy, as the plan's ``sy``
    column marks this row): in the planar slicing of the patch
    ``ds^2 = -dt^2 + e^{2Ht} dx^2`` the substitution
    ``t -> t + Delta, x -> e^{-H Delta} x`` leaves the static radius
    ``r = e^{Ht} x`` fixed and advances the static time
    ``t_s = t - log(1 - H^2 r^2)/(2H)`` by exactly ``Delta``.
    """
    t, x, hubble, delta = sp.symbols("t x H Delta", positive=True)
    radius = sp.exp(hubble * t) * x
    static_time = t - sp.log(1 - hubble ** 2 * radius ** 2) / (2 * hubble)
    substitution = {t: t + delta, x: sp.exp(-hubble * delta) * x}

    moved_radius = radius.subs(substitution, simultaneous=True)
    moved_time = static_time.subs(substitution, simultaneous=True)

    assert sp.simplify(moved_radius - radius) == 0
    assert sp.simplify(moved_time - static_time - delta) == 0


def test_accelerated_orbit_is_the_boost_orbit_of_the_patch():
    """E2 (script :576): the constant-acceleration orbit is the patch's boost orbit.

    Style B (plan row 64): main.tex:714 (and main.tex:1198) cite
    "(result E2)" with no standalone figure, so the round's own rule
    (:558-576) asserts itself, exactly (sympy): for the helix of
    constant acceleration ``a`` on the sphere of radius ``R`` the four
    identities ``V.V = -1``, ``X.X = R^2``,
    ``a^2 = 1/rho^2 - 1/R^2`` and ``(1/rho)^2 = a^2 + 1/R^2``; and for
    the static patch the orbit at radius ``r`` is the flow of its boost
    generator (``dX/dt = B X / R``), the rescaled four-velocity is unit
    timelike, and the proper acceleration is
    ``a^2 = r^2/(R^2 (R^2 - r^2)) = 1/(R chi)^2 - 1/R^2`` with
    ``chi = sqrt(1 - r^2/R^2)``.
    """
    s, rho, big_r = sp.symbols("s rho R", positive=True)
    eta = sp.diag(-1, 1, 1, 1, 1)

    def dot(u, v):
        return (u.T * eta * v)[0]

    helix = sp.Matrix(
        [
            rho * sp.sinh(s / rho),
            rho * sp.cosh(s / rho),
            0,
            0,
            sp.sqrt(big_r ** 2 - rho ** 2),
        ]
    )
    velocity = helix.diff(s)
    acceleration = velocity.diff(s)
    four_acceleration = acceleration - dot(acceleration, helix) * helix / big_r ** 2
    a2 = sp.simplify(dot(four_acceleration, four_acceleration))

    assert sp.simplify(dot(velocity, velocity) + 1) == 0
    assert sp.simplify(dot(helix, helix) - big_r ** 2) == 0
    assert sp.simplify(a2 - (1 / rho ** 2 - 1 / big_r ** 2)) == 0
    assert sp.simplify((1 / rho) ** 2 - (a2 + 1 / big_r ** 2)) == 0

    t, r = sp.symbols("t r", positive=True)
    chi = sp.sqrt(1 - r ** 2 / big_r ** 2)
    static_orbit = sp.Matrix(
        [
            big_r * chi * sp.sinh(t / big_r),
            big_r * chi * sp.cosh(t / big_r),
            r,
            0,
            0,
        ]
    )
    boost = sp.Matrix([[0, 1, 0, 0, 0], [1, 0, 0, 0, 0], [0] * 5, [0] * 5, [0] * 5])
    proper_velocity = static_orbit.diff(t) / chi
    proper_acceleration = proper_velocity.diff(t) / chi
    accel_4 = (
        proper_acceleration - dot(proper_acceleration, static_orbit) * static_orbit / big_r ** 2
    )
    a2_static = sp.simplify(dot(accel_4, accel_4))

    assert sp.simplify(static_orbit.diff(t) - boost * static_orbit / big_r) == sp.zeros(5, 1)
    assert sp.simplify(dot(proper_velocity, proper_velocity) + 1) == 0
    assert sp.simplify(a2_static - r ** 2 / (big_r ** 2 * (big_r ** 2 - r ** 2))) == 0
    assert sp.simplify((1 / big_r ** 2 + a2_static) - 1 / (big_r * chi) ** 2) == 0


def test_accelerated_observer_temperatures_and_shift():
    """E3 (script :583): the Earth-accelerated orbit's temperatures and level shift.

    Style A (plan row 65). Anchors (main.tex:744-746): ``1.8\\times
    10^{10}`` (a/H), ``5.6\\times10^{-11}`` (χ), ``-98.1`` (Δσ),
    ``9.2\\times10^{15}``~m (c²/g), ``4.0\\times10^{-20}``~K (Unruh)
    and ``2.2\\times10^{-30}``~K (Gibbons-Hawking of the geodesic
    observer). Every figure asserts at its printed precision — the
    width main.tex prints it — and Δσ additionally at the round's
    declared ``SLACK_E3_DSIG`` (:584), which centres on the same
    printed ``-98.1``; the two identities of :585 assert at
    ``SLACK_E3_MATCH`` (the two forms of Δσ agree) and
    ``SLACK_E3_DIST`` (the proper distance to the horizon equals
    ``c^2/g``). ``SLACK_E3_REL`` is not asserted — see the module
    docstring for the measured reason.

    Recomputations (round's own formulas, :577-585): the observer's
    horizon ``R_dS = lP phi^(sigma_obs/2)`` from ``SIGMA_OBS``,
    ``H = c/R_dS``, ``a/H = g/(cH)``, ``Delta sigma = -log(1+a^2/H^2)
    / log phi``, ``T_U = hbar g/(2 pi c k_B)``,
    ``T_GH = hbar H/(2 pi k_B)``, ``chi = 1/sqrt(1+a^2/H^2)`` and the
    proper distance ``R_dS arcsin chi``.
    """
    tex = read_manuscript()
    ah_figure = anchor(r"\$a/H=([\d.]+\\times10\^\{\d+\})\$", tex).group(1)
    chi_figure = anchor(r"\\chi=([\d.]+\\times10\^\{-\d+\})\$", tex).group(1)
    shift_figure = anchor(r"and \$\\Delta\\sigma=(-?[\d.]+)\$", tex).group(1)
    horizon_figure = anchor(r"c\^2/g=([\d.]+\\times10\^\{\d+\})\$", tex).group(1)
    unruh_figure = anchor(r"Unruh is \$([\d.]+\\times10\^\{-\d+\})\$", tex).group(1)
    gh_figure = anchor(
        r"\$([\d.]+\\times10\^\{-\d+\})\$~K of the geodesic observer", tex
    ).group(1)

    horizon = LP * PHI ** (SIGMA_OBS / 2)               # R_dS of the observer's patch (:577)
    rate = CL / horizon                                 # H (:577)
    a_over_h = G_EARTH / (CL * rate)                    # a/H (:578)
    delta_sigma = -np.log(1 + a_over_h ** 2) / np.log(PHI)      # (:578)
    t_unruh = HBAR * G_EARTH / (2 * np.pi * CL * KB)    # (:579)
    t_gh = HBAR * rate / (2 * np.pi * KB)               # (:579)
    chi = 1 / np.sqrt(1 + a_over_h ** 2)                # (:581)
    distance = horizon * np.arcsin(chi)                 # proper distance (:581)
    delta_sigma_chi = 2 * np.log(chi) / np.log(PHI)     # (:581)
    c2_over_g = CL ** 2 / G_EARTH                       # (:585)

    assert abs(a_over_h - figure_value(ah_figure)) <= printed_precision(ah_figure)
    assert abs(chi - figure_value(chi_figure)) <= printed_precision(chi_figure)
    assert abs(delta_sigma - float(shift_figure)) <= SLACK_E3_DSIG
    assert abs(delta_sigma - float(shift_figure)) <= printed_precision(shift_figure)
    assert abs(c2_over_g - figure_value(horizon_figure)) <= printed_precision(horizon_figure)
    assert abs(t_unruh - figure_value(unruh_figure)) <= printed_precision(unruh_figure)
    assert abs(t_gh - figure_value(gh_figure)) <= printed_precision(gh_figure)
    assert abs(delta_sigma_chi - delta_sigma) <= SLACK_E3_MATCH
    assert abs(distance / c2_over_g - 1) <= SLACK_E3_DIST


def test_interval_is_rindler_and_two_point_is_periodic():
    """E4 (script :597): the interval along the orbit and its KMS period.

    Style B (plan row 66): main.tex:708 (and main.tex:1198) cite
    "(result E4)" with no standalone figure, so the round's own rule
    (:588-598) asserts itself, exactly (sympy): along the boosted orbit
    the interval between points of proper time ``s`` apart is
    ``-4 rho^2 sinh^2(s/2rho)`` — the Rindler form with ``rho = 1/g``
    and the de Sitter form with ``rho = R chi`` — and the two-point
    function of that interval is periodic in imaginary proper time,
    ``W(-s - 2 pi i rho) = W(s)``.
    """
    a, s, tau = sp.symbols("a s tau", positive=True)

    def rindler(t):
        return sp.Matrix([sp.sinh(a * t) / a, sp.cosh(a * t) / a])

    delta_rindler = rindler(tau + s) - rindler(tau)
    assert (
        sp.simplify(
            (
                -delta_rindler[0] ** 2
                + delta_rindler[1] ** 2
                + 4 / a ** 2 * sp.sinh(a * s / 2) ** 2
            ).rewrite(sp.exp)
        )
        == 0
    )

    rho, big_r = sp.symbols("rho R", positive=True)
    eta = sp.diag(-1, 1, 1, 1, 1)

    def dot(u, v):
        return (u.T * eta * v)[0]

    def de_sitter(t):
        return sp.Matrix(
            [
                rho * sp.sinh(t / rho),
                rho * sp.cosh(t / rho),
                0,
                0,
                sp.sqrt(big_r ** 2 - rho ** 2),
            ]
        )

    delta_static = de_sitter(tau + s) - de_sitter(tau)
    assert (
        sp.simplify(
            (dot(delta_static, delta_static) + 4 * rho ** 2 * sp.sinh(s / (2 * rho)) ** 2).rewrite(sp.exp)
        )
        == 0
    )

    def two_point(x):
        """The two-point function of the state as a function of the interval (:595)."""
        return 1 / sp.sinh(x / (2 * rho)) ** 2

    assert sp.simplify((two_point(-s - 2 * sp.pi * sp.I * rho) - two_point(s)).rewrite(sp.exp)) == 0


def test_phase_terms_are_dilation_and_height_shift():
    """E7 (script :602): the cubic phase term is the dilation g^2 t^3/6c^2.

    Style B (plan row 67): main.tex:700 cites "(result E7)" with no
    standalone figure, so the round's own rule (:602-603) asserts
    itself, exactly (sympy): integrating the squared velocity over the
    clock ``int_0^t (g t')^2/2c^2 dt'`` gives ``g^2 t^3/6c^2``, the
    dilation term of the phase (the linear ``gz/c^2`` term of the same
    sentence is the height shift and carries no integral here).
    """
    g, t, c = sp.symbols("g T c", positive=True)
    dilation = sp.integrate((g * t) ** 2 / (2 * c ** 2), (t, 0, t))

    assert sp.simplify(dilation - g ** 2 * t ** 3 / (6 * c ** 2)) == 0


def test_clock_reading_difference_is_g2_tau3_over_6c2():
    """E8 (script :608): the laboratory/falling-frame reading difference g^2 t^3/6c^2.

    Style A (plan row 68): main.tex:777-778 print ``2.1\\times10^{-20}``~s
    for ``\\tau=0.049``~s. The proper time is the round's input (:606
    uses 0.049 s) — parsed from the sentence here, never retyped — and
    the recomputed difference asserts against the printed lag at the
    round's declared ``SLACK_E8`` (:608, relative 0.01) and at the
    figure's printed precision (the manuscript's own width, 1e-21).
    """
    tex = read_manuscript()
    lag_figure, tau_figure = anchor(
        r"\$([\d.]+\\times10\^\{-\d+\})\$~s for \$\\tau=([\d.]+)\$", tex
    ).groups()

    tau = float(tau_figure)                              # the printed proper time (:606)
    lag = G_EARTH ** 2 * tau ** 3 / (6 * CL ** 2)        # g^2 tau^3/6c^2 (:606)

    assert abs(lag / figure_value(lag_figure) - 1) <= SLACK_E8
    assert abs(lag - figure_value(lag_figure)) <= printed_precision(lag_figure)


def test_energy_equals_the_temperature_variance_form():
    """E5 (script :619): E_G in temperature form and the ball's 3/5 per branch.

    Style B (plan row 69): main.tex:831 cites "(result E5)" with no
    standalone arabic figure, so the round's own three rules
    (:611-620) assert themselves, exactly (sympy): the substitution
    ``a = 2 pi c k_B T/hbar`` turns the first form of E_G into
    ``(pi c^2 k_B^2/2G hbar^2) int|T-T'|^2``; the ball integral of the
    field gives ``3/5 Gm^2/R`` per branch and ``6/5 Gm^2/R`` for both;
    and in the units of the statement (``hbar = c = k_B = 1``,
    ``G = 1/2``) the temperature form reduces to ``pi (da/2pi)^2``.
    """
    g, hbar, c, k_b, d_a = sp.symbols("G hbar c k_B Delta_a", positive=True)
    temperature = hbar * d_a / (2 * sp.pi * c * k_b)     # T = hbar a/2 pi c k_B (:612)

    identity = (
        sp.simplify(
            d_a ** 2 / (8 * sp.pi * g)
            - sp.pi * c ** 2 * k_b ** 2 / (2 * g * hbar ** 2) * temperature ** 2
        )
        == 0
    )

    m, r_b, r = sp.symbols("m R_b r", positive=True)
    inside = sp.integrate((g * m * r / r_b ** 3) ** 2 * 4 * sp.pi * r ** 2, (r, 0, r_b))
    outside = sp.integrate((g * m / r ** 2) ** 2 * 4 * sp.pi * r ** 2, (r, r_b, sp.oo))
    one_ball = sp.simplify((inside + outside) / (8 * sp.pi * g))
    ball = (
        sp.simplify(one_ball - sp.Rational(3, 5) * g * m ** 2 / r_b) == 0
        and sp.simplify(2 * one_ball - sp.Rational(6, 5) * g * m ** 2 / r_b) == 0
    )

    units = (
        sp.simplify(
            (sp.pi * c ** 2 * k_b ** 2 / (2 * g * hbar ** 2) * temperature ** 2).subs(
                {hbar: 1, c: 1, k_b: 1, g: sp.Rational(1, 2)}
            )
            - sp.pi * (d_a / (2 * sp.pi)) ** 2
        )
        == 0
    )

    assert identity
    assert ball
    assert units


def test_static_observers_share_the_time_slicing():
    """E6 (script :627): static observers of a patch share its simultaneity.

    Style B (plan row 70): main.tex:1278 cites "(result E6)" with no
    standalone figure, so the round's own rule (:623-626) asserts
    itself, exactly (sympy): the four-velocity of every static observer
    at radius ``r`` — ``u = (1/chi, 0, 0, 0)`` in the static metric
    ``ds^2 = -chi^2 dt^2 + dr^2/chi^2 + r^2 dOmega^2`` — is orthogonal
    to the three directions of the constant-static-time slices and
    unit norm ``u.u = -1``.
    """
    theta = sp.symbols("theta")
    r, big_r = sp.symbols("r R", positive=True)
    chi = sp.sqrt(1 - r ** 2 / big_r ** 2)
    metric = sp.diag(
        -(1 - r ** 2 / big_r ** 2),
        1 / (1 - r ** 2 / big_r ** 2),
        r ** 2,
        r ** 2 * sp.sin(theta) ** 2,
    )
    four_velocity = sp.Matrix([1 / chi, 0, 0, 0])
    slice_directions = [
        sp.Matrix([0, 1, 0, 0]),
        sp.Matrix([0, 0, 1, 0]),
        sp.Matrix([0, 0, 0, 1]),
    ]

    assert all(
        sp.simplify((four_velocity.T * metric * direction)[0]) == 0
        for direction in slice_directions
    )
    assert sp.simplify((four_velocity.T * metric * four_velocity)[0] + 1) == 0
