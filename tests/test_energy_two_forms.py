r"""Part I, "the error, integrated over space": the two forms of E_G —
ids I.4a (three cases, ``slow``) and I.4b (mapping rows 7-10 of the
port plan).

Assertion styles (plan §2): both tests are **B** — the citing sentence
(``main.tex:615-616``, "results I.4" with the two ``\testref``s; the
script reference that sentence used to carry was deleted with the port)
carries no standalone arabic figure, so each test asserts the round's
own rule with no tex parse: the space quadrature and the Monte Carlo
estimate against the closed form ``EG_sphere``, at the slacks the
round's own check declared — ``SLACK_I4A`` (script line 144) and
``SLACK_I4B`` (script line 155), both named in ``spclock.constants``.

The ``slow`` marker sits on
``test_field_quadrature_matches_the_closed_form`` (plan §3: the three
``dblquad`` cases measured 9.88 s + 6.51 s + 2.82 s ≈ 19.2 s together,
> 10 s); the Monte Carlo of I.4b measured 0.69 s and stays in the fast
gate.

The quadrature settings (``L = 60``, ``epsabs = 1e-7``, ``epsrel =
1e-6``, script lines 137-139) and the sample count (``n = 2_000_000``,
``d = 1.0``, line 149) are part of the round's *computation*, copied
verbatim so the shipped number reproduces; they are not assertion
tolerances — the only tolerances here are ``SLACK_I4A`` and
``SLACK_I4B`` (rule 4).

No test here imports the delivered script (reconciliation rule 2);
the field/shell integrators are used by exactly one test, so they live
in this module (plan §1).
"""
from __future__ import annotations

import numpy as np
import pytest
from scipy import integrate

from spclock.constants import SEED_I4B, SLACK_I4A, SLACK_I4B
from spclock.harness import EG_sphere

# The round's computation settings (penrose_torre_demostraciones.py):
# the integration half-box L (:137), the dblquad accuracy request
# (:139), the Monte Carlo sample count and the branch separation
# d = 1.0 = 2 R lambda with lambda = 0.5 and R = 1 (:149). Fixture of
# the computation, never an assertion tolerance.
_HALF_BOX = 60.0
_QUAD_EPSABS = 1e-7
_QUAD_EPSREL = 1e-6
_SAMPLES = 2_000_000
_BRANCH_GAP = 1.0


def _field_sphere(x, y, zz, R=1.0, m=1.0, G=1.0):
    """Newtonian field of a uniform sphere at the point (x, y, zz).

    Script lines 132-135: linear inside (``-G m r / R^3``), inverse
    square outside. No assert, no print.
    """
    r = np.sqrt(x * x + y * y + zz * zz)
    field = np.where(
        r < R,
        -G * m * r / R ** 3,
        -G * m / np.maximum(r, 1e-300) ** 2,
    )
    return field * np.array([x, y, zz]) / np.maximum(r, 1e-300)


def _eg_field(d, L=_HALF_BOX):
    """``(1/8 pi G) ∫ (a - a')^2`` for branch separation ``d``.

    Direct space quadrature of the first form of E_G over the box of
    half-width ``L`` (script lines 137-140, verbatim: the integrand
    samples the field of each displaced sphere on the rho-z half-plane
    and the dblquad accuracy request is the round's own). No assert,
    no print.
    """

    def integrand(rho, zz):
        delta = _field_sphere(rho, 0, zz - d / 2) - _field_sphere(
            rho, 0, zz + d / 2
        )
        return (delta ** 2).sum() * 2 * np.pi * rho

    value, _ = integrate.dblquad(
        integrand, -L, L, 0, L, epsabs=_QUAD_EPSABS, epsrel=_QUAD_EPSREL
    )
    return value / (8 * np.pi)


@pytest.mark.slow
def test_field_quadrature_matches_the_closed_form():
    """I.4a (script line 144), the three cases lambda in (0.25, 0.5, 1.0)
    — mapping rows 7, 8 and 9 live inside this one loop, so the node
    stays unbracketed (a citable test is ONE node). Style B, numeric [N].

    The direct space integral of the first form,
    ``(1/8 pi G) ∫ (a - a')^2``, is compared with the closed form
    ``EG_sphere(lambda)`` at each lambda; the script's own check
    declares the slack ``SLACK_I4A`` (line 144), inherited verbatim.

    Manuscript site: ``main.tex:615-616`` ("results I.4").

    Measured ≈ 19.2 s for the three cases together → ``slow`` (plan §3;
    re-measured after the port).
    """
    for lam in (0.25, 0.5, 1.0):
        field = _eg_field(2 * lam)
        closed = float(EG_sphere(lam))
        assert abs(field - closed) < SLACK_I4A, lam


def test_monte_carlo_energy_matches_the_closed_form():
    """I.4b (script line 154), style B, numeric [N], seed ``SEED_I4B`` = 1.

    ``(G/2) ∬ [rho - rho'] [rho - rho'] / |r - r'|`` by Monte Carlo
    sampling of two uniform balls at unit branch separation, against
    the closed form ``EG_sphere(0.5)`` (lambda = d/2R = 0.5); the
    script's own check declares the slack ``SLACK_I4B`` (line 155),
    inherited verbatim. The draw order of the round (ball A, ball B,
    ball A2) and the seeded stream are kept exactly, so the estimate
    reproduces the shipped number (determinism rule).

    Manuscript site: ``main.tex:615-616`` ("results I.4"). Measured
    0.69 s — not slow.
    """
    rng = np.random.default_rng(SEED_I4B)

    def ball(n):
        v = rng.normal(size=(n, 3))
        v /= np.linalg.norm(v, axis=1)[:, None]
        return v * rng.random(n)[:, None] ** (1 / 3)

    a, b = ball(_SAMPLES), ball(_SAMPLES)
    a2 = ball(_SAMPLES)
    self_term = np.mean(1 / np.linalg.norm(a - a2, axis=1))
    cross_term = np.mean(
        1 / np.linalg.norm(a - (b + np.array([0, 0, _BRANCH_GAP])), axis=1)
    )
    estimate = 0.5 * 2 * (self_term - cross_term)
    assert abs(estimate - float(EG_sphere(0.5))) < SLACK_I4B
