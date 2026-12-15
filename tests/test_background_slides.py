r"""Part I of the round — the background slides of Penrose: ids I.1a,
I.1b, I.1c, I.2, I.3 (two cases) and I.6 (mapping rows 1-6 and 11 of
the port plan).

Assertion styles (plan §2):

* **B** (pure value/identity) — I.1a, I.1b, I.1c, I.2, I.3: the citing
  sentence carries no standalone arabic figure, so each test asserts
  the round's own rule with no tex parse (the four symbolic [S] checks
  and the numeric [N] overlap check);
* **A** (parse-the-manuscript anchor) — I.6: the figure ``67.846`` is
  regexed out of ``main.tex`` at run time and the recomputed value is
  asserted against it at the figure's printed precision.

Manuscript sites covered (line numbers of the current ``main.tex``,
refreshed against the file at the time of writing):

* ``main.tex:687-688`` — the two slide rules of I.1c;
* ``main.tex:692`` — "Both steps are verified symbolically (results
  I.1 and I.2)" (I.1a, I.1b and I.2; the limit of ``eq:clockphase``
  itself is at ``main.tex:681``);
* ``main.tex:770`` (``eq:tau``, ``tau = pi hbar / E_G``) and
  ``main.tex:776`` — "(results I.3 and C2)" (I.3);
* ``main.tex:172`` and ``main.tex:494`` — the printed ``67.846`` (I.6).

No test here imports the delivered script: every computation is the
round's own formula, ported literally (reconciliation rule 2). The
tolerance budget is two (printed precision + a slack named in
``spclock.constants``); where the round declares neither, the test
asserts an exact identity or a bound derived from the round's own
fixture — never a decimal literal typed at the site (rule 4).
"""
from __future__ import annotations

import re

import numpy as np
import pytest
import sympy as sp

from spclock.constants import EPS0, M_PCF, SLACK_I3_OVERLAP, SLACK_I3_TIME, SLACK_I6
from spclock.harness import printed_precision, read_manuscript

# A-style anchor (I.6): both printed occurrences of M_PCF carry the
# definition "6\sqrt3\,\pi/\log\golden=" followed by the figure
# (main.tex:172 in the notation table, main.tex:494 in imp:tower).
_MPCF_FIGURE = re.compile(r"6\\sqrt3\\,\\pi/\\log\\golden=(\d+\.\d+)")


def test_free_falling_frame_wave_solves_free_schrodinger():
    """I.1a (script line 108), style B, symbolic [S].

    The free wave packet of the falling frame,
    ``Psi(Z,T) = exp(-Z^2/(2 s0^2 a)) / sqrt(a)`` with
    ``a = 1 + i hbar T/(m s0^2)``, solves the free Schrodinger
    equation: the residual ``i hbar d_T Psi + hbar^2/(2m) d_ZZ Psi``
    simplifies to zero (the round's own symbolic rule, script line 104).

    Manuscript site: ``main.tex:692`` ("Both steps are verified
    symbolically (results I.1 and I.2)").
    """
    m, hb, s0 = sp.symbols("m hbar s", positive=True)
    Zs, Ts = sp.symbols("Z T")
    a = 1 + sp.I * hb * Ts / (m * s0 ** 2)
    psi_free = sp.exp(-Zs ** 2 / (2 * s0 ** 2 * a)) / sp.sqrt(a)
    residual = sp.simplify(
        sp.I * hb * sp.diff(psi_free, Ts)
        + hb ** 2 / (2 * m) * sp.diff(psi_free, Zs, 2)
    )
    assert residual == 0


def test_newton_potential_wave_solves_the_drifting_equation():
    """I.1b (script line 109), style B, symbolic [S].

    ``psi = Lambda^{-1} Psi(z - g t^2/2, t)`` with the slide phase
    ``phi = (m/hbar)(g^2 t^3/6 - g t z)`` solves the Newtonian
    equation ``i hbar psi_t = -hbar^2/(2m) psi_zz - m g z psi`` (z
    downwards): the residual divided by ``psi`` simplifies to zero
    (the round's own symbolic rule, script lines 105-107).

    Manuscript site: ``main.tex:692`` ("results I.1 and I.2").
    """
    z, t, g, m, hb, s0 = sp.symbols("z t g m hbar s", positive=True)
    Zs, Ts = sp.symbols("Z T")
    a = 1 + sp.I * hb * Ts / (m * s0 ** 2)
    psi_free = sp.exp(-Zs ** 2 / (2 * s0 ** 2 * a)) / sp.sqrt(a)
    phase = (m / hb) * (g ** 2 * t ** 3 / 6 - g * t * z)
    psi = sp.exp(-sp.I * phase) * psi_free.subs({Zs: z - g * t ** 2 / 2, Ts: t})
    residual = sp.simplify(
        (
            sp.I * hb * sp.diff(psi, t)
            + hb ** 2 / (2 * m) * sp.diff(psi, z, 2)
            + m * g * z * psi
        )
        / psi
    )
    assert residual == 0


def test_phase_derivatives_give_the_two_slide_rules():
    """I.1c (script lines 110-112), style B, symbolic [S].

    The two proof rules of the slide, read off the phase
    ``phi = (m/hbar)(g^2 t^3/6 - g t z)``:
    ``hbar d phi/dt = -m g z + m (g t)^2 / 2`` and
    ``hbar d phi/dz = -m g t`` — the identities the proof of
    ``main.tex:687-688`` uses, asserted exactly as the round asserts
    them (simplified difference ``== 0``, script line 112).

    Manuscript site: ``main.tex:687-688`` (the proof rules).
    """
    z, t, g, m, hb = sp.symbols("z t g m hbar", positive=True)
    phase = (m / hb) * (g ** 2 * t ** 3 / 6 - g * t * z)
    dphi_t = sp.simplify(hb * sp.diff(phase, t))
    dphi_z = sp.simplify(hb * sp.diff(phase, z))
    assert sp.simplify(dphi_t - (-m * g * z + m * g ** 2 * t ** 2 / 2)) == 0
    assert sp.simplify(dphi_z + m * g * t) == 0


def test_minkowski_time_limit_is_the_penrose_phase():
    """I.2 (script lines 114-120), style B, symbolic [S].

    The Minkowski time of the falling frame,
    ``T = (c^2/g + z)/c * sinh(g t/c)``, gives
    ``lim_{c->oo} m c^2 (T - t)/hbar = (m/hbar)(g^2 t^3/6 + g t z)`` —
    the Penrose phase with z upwards (the slide phase with ``z -> -z``),
    asserted as a simplified difference ``== 0`` (script line 120).

    Manuscript sites: ``main.tex:681`` (``eq:clockphase``, the limit)
    and ``main.tex:692`` ("results I.1 and I.2").
    """
    z, t, g, m, hb = sp.symbols("z t g m hbar", positive=True)
    c_ = sp.symbols("c", positive=True)
    t_fall = (c_ ** 2 / g + z) / c_ * sp.sinh(g * t / c_)
    clock = sp.limit(m * c_ ** 2 * (t_fall - t) / hb, c_, sp.oo)
    penrose = (m / hb) * (g ** 2 * t ** 3 / 6 - g * t * (-z))
    assert sp.simplify(clock - penrose) == 0


def test_orthogonalisation_time_is_pi_hbar_over_gap():
    """I.3 (script lines 122-129), BOTH cases p in (0.5, 0.3) — mapping
    rows 5 and 6 live inside this one loop, so the node stays
    unbracketed (a citable test is ONE node). Style B, numeric [N].

    Two weights (1-p, p) with energy gap E = 1 in the round's units
    (hbar = 1, so the minimum time t = pi is exactly the Mandelstam–Tamm
    bound ``tau = pi hbar / E_G`` of ``main.tex:770``): the overlap
    ``|(1-p) + p e^{-i t}|`` sampled on the round's own grid (400001
    points on [0, 2 pi], script line 124) has its minimum at the grid
    point nearest ``t = pi``, and the minimum value is ``|1 - 2p|`` —
    only the equal superposition reaches zero overlap (the claim of
    ``main.tex:775-776``: "Only the superposition of equal weights
    reaches a distinguishable state, and it does so in that time
    (results I.3 and C2)").

    Tolerance (budget of two): the round's own check for this id
    declares 1e-4 on the time and 1e-6 on the overlap (script line
    128), now named in ``spclock.constants`` as ``SLACK_I3_TIME`` and
    ``SLACK_I3_OVERLAP`` and both asserted here. The discretisation
    bound of the round's own grid is asserted alongside them: the
    overlap ``t -> |(1-p) + p e^{-it}|`` is strictly decreasing on
    [0, pi] and strictly increasing on [pi, 2 pi], so the argmin is the
    grid point nearest ``pi`` (within half a step) — the tighter of the
    two on the time — and the overlap is p-Lipschitz in t (p <= 1), so
    its deviation from ``|1 - 2p|`` is at most ``p * step / 2``, which
    the round's 1e-6 tightens on the overlap. Nothing is weakened: the
    realised deviations are at machine precision (~1e-16).
    """
    for p in (0.5, 0.3):
        tt = np.linspace(0, 2 * np.pi, 400001)
        step = tt[1] - tt[0]
        ov = np.abs((1 - p) + p * np.exp(-1j * tt))
        i = int(np.argmin(ov))
        assert abs(tt[i] - np.pi) <= step / 2, p
        assert abs(ov[i] - abs(1 - 2 * p)) <= p * step / 2, p
        assert abs(tt[i] - np.pi) < SLACK_I3_TIME, p
        assert abs(ov[i] - abs(1 - 2 * p)) < SLACK_I3_OVERLAP, p


def test_mpcf_is_67846_and_epsilon_zero_times_mpcf_is_pi():
    """I.6 (script line 164), style A: the figure is parsed out of main.tex.

    ``M_PCF = 6 sqrt(3) pi / log phi`` is printed by the manuscript as
    ``67.846`` at ``main.tex:172`` (notation table) and
    ``main.tex:494`` (imported statement ``imp:tower``); every printed
    occurrence is asserted against the recomputed value of
    ``spclock.constants`` at the figure's printed precision (width of
    the last printed digit, read by ``printed_precision`` — no decimal
    tolerance typed here).

    The identity of the same record, ``eps0 * M_PCF = pi``, is exact in
    the round's constants (the float product is bit-for-bit pi on this
    machine), so it is asserted with no tolerance at all; the slack the
    script's own check declares for it (``< 1e-14``, script line 164)
    is named in ``spclock.constants`` as ``SLACK_I6`` and asserted
    too, so the round's rule is visible at this site — the exact
    identity above implies it, and neither assertion weakens the other.

    Manuscript sites: ``main.tex:172`` and ``main.tex:494``.
    """
    figures = _MPCF_FIGURE.findall(read_manuscript())
    assert figures, r"main.tex no longer prints M_PCF = 6\sqrt3\,\pi/\log\golden=<figure>"
    for figure in figures:
        assert M_PCF == pytest.approx(float(figure), abs=printed_precision(figure)), figure
    assert EPS0 * M_PCF == np.pi
    assert abs(EPS0 * M_PCF - np.pi) < SLACK_I6
