r"""Decoherence and units — the spin star, the pair, the shift and the shell.

Ids served (plan section 2, rows 26-29, 36 and 37): ``V1``, ``V2``,
``V3``, ``V3b`` (script lines 231, 238, 241, 242) and ``C2``, ``C3``
(:285, :292). Styles: the four V ids parse the figure ``main.tex``
prints for them (A); C2 and C3 assert the round's own rule with no tex
read (B — neither sentence carries a standalone arabic figure).

Site lines are of the current manuscript — 1002 (``0.23\%``), 1003-1004
(``1.282, 1.632, 3.334`` against ``1.272, 1.618, 3.330``), 853 and 865
(``101.78``, ``203.56``), 881-882 (``583.79``, ``1.62\times10^{26}``),
776 (results I.3 and C2), 617-618 (the thin-shell law) — and move with
a prose edit: the wave that touches the sentence updates the pattern in
the same pass (reconciliation rule 5).

Tolerance is the budget of two (``docs/style-guide.md`` §13.3, defect
D7): the printed precision of the asserted figure, and only a slack the
script's own check declares, named in ``spclock.constants``
(``SLACK_V1``, ``SLACK_V2``, ``SLACK_V3``, ``SLACK_V3B``, ``SLACK_C2``,
``SLACK_C3``). Every slack this group needs is named there, so this
module reports no tolerance gap.

Seeds: V1 runs on ``SEED_V1`` (20261210, :218); V2, C2 and C3 read no
random state.

Reconciliation (rule 1): ``SHIFT_LEVELS`` (``101.78``) is the one copy
of the unit shift, read again by D6 and N1 — this module owns the
assertion that the manuscript's figure and that constant agree.
``SIGMA_OBS`` (``583.789``) is the one copy of the observer's level,
read again by N1 and by E2/E3 — the ``583.79`` and ``1.62\times10^{26}``
figures belong to V3b alone (N1 asserts the Hawking temperature that
follows from the radius, not the radius).
"""
from __future__ import annotations

import warnings

import numpy as np
import pytest
from scipy import integrate

from spclock.constants import (
    CL,
    EV,
    HBAR,
    LP,
    PHI,
    SEED_V1,
    SHIFT_LEVELS,
    SIGMA_OBS,
    SLACK_C2,
    SLACK_C3,
    SLACK_V1,
    SLACK_V2,
    SLACK_V3,
    SLACK_V3B,
    U_EV,
)
from spclock.harness import S, anchor, printed_precision, read_manuscript

# --- The round's fixtures (each cited to the script line that sets it) -------

# V1 (script :222): 400 couplings, the dephasing grid of 4000 times.
N_SPIN = 400
N_TIME = 4000

# V2 (script :232-233): the coupling, the tau grid and the level pairs.
PAIR_COUPLING = 0.01
N_PAIR_TIME = 200000
PAIRS = ((5, 6), (5, 7), (8, 13))

# C3 (script :290-291): the shell placements at d = 6R (R = 1, so the
# two shells sit at zz = -3 and zz = + 3) and the quadrature's cutoff L.
SHELL_HALF_GAP = 3.0
SHELL_CUT = 80.0


def gauss_tau(times, coherence):
    """tau_F of the round (script :219-221): the fit of -log|Gamma|^2.

    Shared by V1 and V2 — a pure helper that never asserts and never
    prints (defect D2); it fits ``-log(G2)`` against ``t^2`` over the
    window where the coherence still carries information.
    """
    mask = (coherence > 0.2) & (coherence < 0.98)
    return 1 / np.sqrt(np.polyfit(times[mask] ** 2, -np.log(coherence[mask]), 1)[0])


def test_spin_star_tau_matches_tau_d_over_root_2f():
    """V1 (script :231): ``tau_F = tau_D/sqrt(2f)`` for the spin star.

    Style A (plan row 26): main.tex:1002 states the agreement "to
    $0.23\\%$ at $f=\\tfrac12$, $1/\\golden$, $1/\\golden^2$ and $0.9$
    (result V1)" and this test parses the figure out of that sentence —
    the anchor ``to \\$([\\d.]+)\\\\%`` is figure-agnostic, so it needed no
    edit when the prose figure gained its decimals; the parsed string
    itself drives ``printed_precision``, which is what tightens.
    The round recomputes the four dephasing times on ``SEED_V1``
    (:218): 400 couplings drawn once, then one permutation of them per
    fraction — exactly the stream the delivered run used (its printed
    pairs: 0.7055/0.7066, 0.6192/0.6201, 0.7861/0.7879, 0.5131/0.5136).
    Each relative deviation asserts against the round's declared slack
    ``SLACK_V1`` (:230, ``|tau_F/pred - 1| < 0.01``); the largest
    deviation is then asserted against the parsed figure at its printed
    precision — the figure is a percentage, so the deviation is read in
    percent: measured 0.2347 % against the printed 0.23 %, whose last
    digit is 0.01 wide (the operator's ruling: the prose figure carries
    the decimals the test computes, so the agreement it claims is the
    one the recomputation supports at printed precision).
    """
    figure = anchor(r"to \$([\d.]+)\\%", read_manuscript()).group(1)

    rng = np.random.default_rng(SEED_V1)
    couplings = rng.normal(0, 1, N_SPIN) / np.sqrt(N_SPIN)
    times = np.linspace(1e-4, 1.2, N_TIME)
    tau_d = 1 / np.sqrt(2 * np.sum(couplings ** 2))

    deviations = []
    for fraction in (0.5, 1 / PHI, 1 / PHI ** 2, 0.9):
        picked = rng.permutation(N_SPIN)[: int(round(fraction * N_SPIN))]
        coherence = (
            np.prod(np.cos(2 * np.outer(times, couplings[picked])), axis=1) ** 2
        )
        tau_f = gauss_tau(times, coherence)
        f_eff = np.sum(couplings[picked] ** 2) / np.sum(couplings ** 2)
        predicted = tau_d / np.sqrt(2 * f_eff)
        deviation = tau_f / predicted - 1
        assert abs(deviation) < SLACK_V1, (
            f"f = {fraction}: tau_F/predicted - 1 = {deviation!r}, "
            f"outside the round's slack {SLACK_V1}"
        )
        deviations.append(abs(deviation))

    agreement = 100 * max(deviations)  # the manuscript prints the figure in percent
    assert abs(agreement - float(figure)) <= printed_precision(figure), (
        f"largest deviation {agreement!r} % against the printed {figure} % "
        f"at its printed precision {printed_precision(figure)}"
    )


def test_mutual_pair_ratio_matches_phi_power_d_over_2():
    """V2 (script :238): the pair ratio is ``sqrt(N_B/N_A) ~ phi^(d/2)``.

    Style A (plan row 27): main.tex:1434-1436 prints the three simulated
    ratios "``1.282``, ``1.632`` and ``3.334``" against "``1.272``,
    ``1.618`` and ``3.330``" for the level pairs (5,6), (5,7), (8,13) —
    both triples parsed out of that sentence, each recomputed value
    asserted at the figure's printed precision (1e-3). The round's own
    rule (:236) additionally asserts ``|r/sqrt(N_B/N_A) - 1| < 0.01``
    with the slack ``constants.py`` names as ``SLACK_V2``. No random
    state: the tau fit is deterministic (measured ratios 1.2816, 1.6324,
    3.3336 — the round's printed values; rule residuals -1.4e-3, -2.2e-3,
    -7.5e-4).
    """
    tex = read_manuscript()
    ratios = anchor(
        r"ratio~\\eqref\{eq:pair\} is \$([\d.]+)\$, \$([\d.]+)\$ "
        r"and \$([\d.]+)\$",
        tex,
    ).groups()
    theories = anchor(
        r"\\golden\^\{d/2\}=([\d.]+)\$, \$([\d.]+)\$ and \$([\d.]+)\$ "
        r"\(result V2,",
        tex,
    ).groups()

    times = np.linspace(1e-4, 30, N_PAIR_TIME)
    for (s_a, s_b), ratio_figure, theory_figure in zip(PAIRS, ratios, theories):
        n_a, n_b = int(S(s_a)), int(S(s_b))
        tau_a = gauss_tau(times, np.cos(2 * PAIR_COUPLING * times) ** (2 * n_a))
        tau_b = gauss_tau(times, np.cos(2 * PAIR_COUPLING * times) ** (2 * n_b))
        ratio = tau_a / tau_b
        assert abs(ratio / np.sqrt(n_b / n_a) - 1) < SLACK_V2, (
            f"levels ({s_a}, {s_b}): r/sqrt(N_B/N_A) - 1 = "
            f"{ratio / np.sqrt(n_b / n_a) - 1!r}, outside the round's "
            f"slack {SLACK_V2}"
        )
        assert abs(ratio - float(ratio_figure)) <= printed_precision(ratio_figure), (
            f"levels ({s_a}, {s_b}): ratio {ratio!r} against the printed "
            f"{ratio_figure} at {printed_precision(ratio_figure)}"
        )
        theory = PHI ** ((s_b - s_a) / 2)
        assert abs(theory - float(theory_figure)) <= printed_precision(
            theory_figure
        ), (
            f"levels ({s_a}, {s_b}): phi^(d/2) = {theory!r} against the "
            f"printed {theory_figure} at {printed_precision(theory_figure)}"
        )


def test_unit_shift_is_101_78_levels():
    """V3 (script :241): the unit shift is 101.78 levels, half of 203.56.

    Style A (plan row 28): main.tex:853 (the proposition) prints
    ``$\\sigma^*_u=\\sigma^*+101.78$`` and main.tex:865 (the proof)
    repeats it — "which is $101.78$, half of the $203.56$ levels".
    The shift is recomputed from the physical constants
    (``E_l = hbar c/(sqrt(2) lP)`` in eV, ``log(E_l/u)/log(phi)``,
    :239-240) and asserted against the parsed figure both at the
    round's declared slack ``SLACK_V3`` (:241, ``|shift - 101.78| <
    0.01``) and at the figure's printed precision (0.01); the doubling
    ``203.56`` asserts at its own printed precision (0.01), and the
    second site's copy of the figure asserts too (measured shift
    101.780928, twice it 203.561856). ``SHIFT_LEVELS`` — the one copy
    of the number D6 and N1 consume (reconciliation rule 1) — is
    asserted against the same parsed figure, so the shared constant
    cannot drift from the manuscript while this claim stays green.
    """
    tex = read_manuscript()
    shift_figure = anchor(r"\\sigma\^\*_u=\\sigma\^\*\+([\d.]+)", tex).group(1)
    second_figure, whole_figure = anchor(
        r"which is \$([\d.]+)\$, half of the \$([\d.]+)\$", tex
    ).groups()

    energy_ell = HBAR * CL / (np.sqrt(2) * LP) / EV   # E_l in eV (:239)
    shift = np.log(energy_ell / U_EV) / np.log(PHI)   # the shift in levels (:240)

    assert abs(shift - float(shift_figure)) < SLACK_V3, (
        f"unit shift {shift!r} outside the round's slack {SLACK_V3} "
        f"around the printed {shift_figure}"
    )
    assert abs(shift - float(shift_figure)) <= printed_precision(shift_figure), (
        f"unit shift {shift!r} against the printed {shift_figure} at "
        f"{printed_precision(shift_figure)}"
    )
    assert abs(2 * shift - float(whole_figure)) <= printed_precision(whole_figure), (
        f"twice the shift {2 * shift!r} against the printed {whole_figure} "
        f"at {printed_precision(whole_figure)}"
    )
    assert abs(shift - float(second_figure)) <= printed_precision(second_figure), (
        f"unit shift {shift!r} against the proof's printed {second_figure} "
        f"at {printed_precision(second_figure)}"
    )
    assert abs(SHIFT_LEVELS - float(shift_figure)) <= printed_precision(
        shift_figure
    ), (
        f"SHIFT_LEVELS {SHIFT_LEVELS!r} against the printed {shift_figure} "
        f"at {printed_precision(shift_figure)}"
    )


def test_observer_radius_from_the_printed_shift():
    """V3b (script :242): ``sigma_obs = 583.79`` gives ``R_dS = 1.62e26`` m.

    Style A (plan row 29): main.tex:881-882 states "the radius of
    de~Sitter space at the level of the observer, $583.79$, comes out
    as $1.62\\times10^{26}$~m" — both figures parsed out of that
    sentence. The level asserts against the shared ``SIGMA_OBS``
    constant (583.789) at the printed precision of ``583.79`` (0.001;
    measured gap 9.99999999976e-4), and the radius ``lP phi^(sigma/2)``
    asserts against the parsed scientific figure both at the round's
    declared slack ``SLACK_V3B`` (:242, ``|R/1.62e26 - 1| < 0.01``,
    measured 3.09e-3) and at the figure's printed precision (1e24,
    measured 5.0e23 below it — the round's own run prints 1.625e26).
    """
    tex = read_manuscript()
    level_figure = anchor(
        r"the radius of de~Sitter space at the level of the observer, "
        r"\$([\d.]+)\$",
        tex,
    ).group(1)
    mantissa, exponent = anchor(
        r"comes out as\s+\$([\d.]+)\\times10\^\{(\d+)\}\$", tex
    ).groups()
    radius_figure = f"{mantissa}\\times10^{{{exponent}}}"
    radius_printed = float(mantissa) * 10.0 ** int(exponent)

    radius = LP * PHI ** (SIGMA_OBS / 2)   # R_dS at the observer's level (:242)

    assert abs(SIGMA_OBS - float(level_figure)) <= printed_precision(level_figure), (
        f"SIGMA_OBS {SIGMA_OBS!r} against the printed {level_figure} at "
        f"{printed_precision(level_figure)}"
    )
    assert abs(radius / radius_printed - 1) < SLACK_V3B, (
        f"R_dS {radius!r} outside the round's slack {SLACK_V3B} around "
        f"the printed {radius_printed!r}"
    )
    assert abs(radius - radius_printed) <= printed_precision(radius_figure), (
        f"R_dS {radius!r} against the printed {radius_figure} at "
        f"{printed_precision(radius_figure)}"
    )


def test_fisher_information_of_two_branches_is_4p1_minus_p():
    """C2 (script :285): the two branches carry ``F_t = 4p(1-p)``.

    Style B (plan row 36): main.tex:776 cites the result beside the
    display ``E_G = hbar sqrt(F_t) at p = 1/2`` and prints no
    standalone arabic figure, so the round's own rule asserts itself:
    for each weight the round checks (``p`` = 1/2, 0.3, 0.1, :282),
    the temporal Fisher information ``4 (Var - <H>^2)`` of the two-level
    observable equals ``4p(1-p)`` within the slack ``constants.py``
    names as ``SLACK_C2`` (:284, ``1e-12``; measured 0.0, -1.1e-16,
    -5.6e-17 — floating-point noise on an identity that holds exactly).
    """
    for p in (0.5, 0.3, 0.1):
        observable = np.diag([0.0, 1.0])
        state = np.sqrt([1 - p, p])
        fisher = 4 * (
            state @ observable @ observable @ state - (state @ observable @ state) ** 2
        )
        difference = fisher - 4 * p * (1 - p)
        assert abs(difference) < SLACK_C2, (
            f"p = {p}: 4(Var - <H>^2) - 4p(1-p) = {difference!r}, outside "
            f"the round's slack {SLACK_C2}"
        )


@pytest.mark.slow
def test_thin_shell_energy_is_the_israel_jump():
    """C3 (script :292): the thin shell's ``E_G(d=6R)`` is the Israel jump.

    Style B (plan row 37): main.tex:617-618 states the thin-shell law
    "$\\EG=Gm^2/R-Gm^2/d$ for $d\\ge2R$" with no standalone figure, so
    no tex is parsed: the round's own rule asserts itself — the same
    shell integral the round runs (``dblquad`` over [-L, L] x [0, L]
    with ``L = 80``, the shells at ``zz = -3`` and ``+3`` so that
    ``d = 6R`` with ``R = 1``) against ``Gm^2/R - Gm^2/d = 5/6`` at the
    slack ``constants.py`` names as ``SLACK_C3`` (:292, ``1e-3``;
    measured 0.83332, residual -1.6e-5).

    ``slow``: this integral measured 12.60 s in the round's timing run
    (plan §3) — the marker follows that measurement. The quadrature
    raises scipy's subdivision warning exactly as the delivered run
    does (the script suppresses all warnings globally, :47); it is
    suppressed here for the same reason and no assertion depends on it.
    """

    def field_shell(x, y, zz, R=1.0):
        """The shell's field: zero inside, -1/r^2 outside (script :286-289)."""
        rr = np.sqrt(x * x + y * y + zz * zz)
        f = np.where(rr < R, 0.0, -1 / np.maximum(rr, 1e-300) ** 2)
        return f * np.array([x, y, zz]) / np.maximum(rr, 1e-300)

    def integrand(rho, zz):
        """|a - a'|^2 of the two shell placements with the 2 pi rho measure."""
        gap = SHELL_HALF_GAP
        return (
            (field_shell(rho, 0, zz - gap) - field_shell(rho, 0, zz + gap)) ** 2
        ).sum() * 2 * np.pi * rho

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")   # the round's own :47 suppression
        integral, _ = integrate.dblquad(
            integrand,
            -SHELL_CUT,
            SHELL_CUT,
            0,
            SHELL_CUT,
            epsabs=1e-7,   # the round's quadrature settings (:291)
            epsrel=1e-6,
        )
    energy = integral / (8 * np.pi)
    difference = energy - 5 / 6   # Gm^2/R - Gm^2/d with d = 6R (:292)
    assert abs(difference) < SLACK_C3, (
        f"E_G(d=6R) = {energy!r} against 5/6, difference {difference!r}, "
        f"outside the round's slack {SLACK_C3}"
    )
