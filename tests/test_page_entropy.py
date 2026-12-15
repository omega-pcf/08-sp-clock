"""Page entropy — the smaller system, the half threshold, the colour gap.

Plan section 2, rows 41-44 and 48: ids ``PG1``-``PG5``
(``penrose_torre_demostraciones.py`` lines 315-351 and 383-390). Styles:
PG3 and PG5 anchor a figure ``main.tex`` prints (A); PG1, PG2 and PG4
assert the round's own rule (B) — their citing sentences carry no
standalone arabic figure.

Site lines are of the current manuscript — 1025 (Page's formula
``log d_A - d_A/2d_B``, the figure PG1 backs), 1027 (the half-threshold
equivalence, PG2 — the id is not named in the prose, the class-(d) audit
of plan section 2), 1037 (``0.625`` at ``tau_A``, ``0.693 = log 2`` at
``2 tau_A``, in the cluster ``results PG1--PG3``: those figures are
PG3's), 928-931 (``eq:gapratio``, the display behind PG4 and PG5, with
``2.397`` at line 930 and its repeat at 1322) — and move with a prose
edit: the wave that touches the sentence updates the pattern in the same
pass (reconciliation rule 5).

Tolerance is the budget of two (``docs/style-guide.md`` §13.3, defect
D7): the printed precision of the asserted figure, and only a slack the
script's own check declares, named in ``spclock.constants`` and cited by
script line (``SLACK_PG1``, ``SLACK_PG3_ENT``, ``SLACK_PG3_LOG2``,
``SLACK_PG5_RATIO``). PG4 asserts ``np.allclose`` at numpy's own
defaults, exactly as ``constants.py`` records for :351, and types no
literal. PG5's third slack (``SLACK_PG5_HIGUCHI``, center ``0.0727``) is
NOT asserted: ``main.tex`` prints no 0.0727 (line 933 carries the ratio
only symbolically), so its center would be a retyped figure — the gap is
reported, and the Higuchi side of the claim still runs through
``SLACK_PG5_RATIO`` (``r_gap`` against the value read back from the
Higuchi ratio).

Determinism: PG1 keeps the round's seed 13 (``SEED_PG1``); PG2, PG3 and
PG4 are deterministic computations. One owner per claim (plan section
6.1): the ``2.397`` of ``eq:gapratio`` is asserted here by PG5 alone —
PG4 shares the display but asserts only the level-independence.
"""
from __future__ import annotations

import numpy as np

from spclock.constants import (
    M_PCF,
    PHI,
    SEED_PG1,
    SLACK_PG1,
    SLACK_PG3_ENT,
    SLACK_PG3_LOG2,
    SLACK_PG5_RATIO,
)
from spclock.harness import S, anchor, printed_precision, read_manuscript


def test_page_entropy_matches_the_exact_formula():
    """PG1 (script :315-330): the simulated mean entropy is Page's exact value.

    Style B (plan row 41): main.tex:1025 prints the formula
    ``log d_A - d_A/2d_B`` and main.tex:1037 cites the id in the cluster
    ``results PG1--PG3``, but the manuscript prints no simulated value —
    so no tex is parsed and the round's own rule (:329) asserts itself:
    for each of the five pairs the round sweeps, the SVD simulation
    (seed ``SEED_PG1``, 400 draws, the rng consumed in the round's pair
    order) stays within ``SLACK_PG1`` of the exact Page sum. The
    manuscript's own hedge — ``up to terms of higher order in 1/d_B`` —
    is not checked by the round and gets no site literal here.
    """
    rng = np.random.default_rng(SEED_PG1)

    def page_exact(d_a, d_b):
        """Page 1993 exact entropy of the smaller, d_a <= d_b (script :316-317)."""
        return sum(1.0 / k for k in range(d_b + 1, d_a * d_b + 1)) - (
            d_a - 1
        ) / (2 * d_b)

    def page_sim(d_a, d_b, n=400):
        """Mean entropy of n random pure states, natural log (script :318-324)."""
        out = []
        for _ in range(n):
            psi = rng.normal(size=(d_a, d_b)) + 1j * rng.normal(size=(d_a, d_b))
            psi /= np.linalg.norm(psi)
            p = np.linalg.svd(psi, compute_uv=False) ** 2
            out.append(-(p * np.log(p)).sum())
        return np.mean(out)

    for d_a, d_b in [(2, 2), (2, 8), (4, 16), (8, 8), (8, 64)]:
        simulated = page_sim(d_a, d_b)
        exact = page_exact(d_a, d_b)
        assert abs(simulated - exact) <= SLACK_PG1, (
            f"d_A={d_a}, d_B={d_b}: simulated {simulated!r} vs exact {exact!r}"
        )


def test_page_condition_is_the_half_threshold():
    """PG2 (script :331-332): d_A <= d_B iff f_A = S_A/(S_A+S_B) <= 1/2.

    Style B (plan row 42): main.tex:1027 states the equivalence
    symbolically and does not name the id (the class-(d) audit of plan
    section 2), so no tex is parsed and the round's own rule asserts
    itself: over the round's 40x40 level grid, the ordering of the two
    tower entropies and the half-threshold of their fraction agree —
    a boolean equivalence, asserted exactly, no tolerance involved.
    """
    grid = np.linspace(-3, 20, 40)
    assert all(
        ((S(a) <= S(b)) == (S(a) / (S(a) + S(b)) <= 0.5))
        for a in grid
        for b in grid
    )


def test_smaller_mode_reaches_maximal_mixedness():
    """PG3 (script :337-344): a mode of the smaller reaches log 2 by 2 tau_A.

    Style A (plan row 43): main.tex:1037 prints ``0.625`` at ``tau_A``
    and ``0.693 = log 2`` at ``2 tau_A`` (the cluster ``results
    PG1--PG3`` — the sentence's figures are PG3's). The round's own rule
    (:344) is the two slacks named in constants, asserted against the
    parsed figures: ``SLACK_PG3_ENT`` on the entropy at ``tau_A`` (its
    center 0.625 is the printed figure, and the figure's printed
    precision, 1e-3, is asserted too) and ``SLACK_PG3_LOG2`` against
    ``log 2`` — which the manuscript prints itself as the identity
    ``0.693 = \\log2`` — plus the printed precision of 0.693 (1e-3).
    The mutual-pair model of the round runs unmodified: g_c = 0.01,
    N_B = int(S(6)) modes, the four record times scaled by
    g_c sqrt(2 N_B).
    """
    tex = read_manuscript()
    tau_a_figure = anchor(r"\$([\d.]+)\$ at \$\\tau_A\$", tex).group(1)
    two_tau_figure = anchor(r"\$([\d.]+)=\\log2\$ at \$2\\tau_A\$", tex).group(1)

    gc, nb = 0.01, int(S(6))                     # pair model (script :337)
    times = np.array([0.5, 1, 2, 4]) / (gc * np.sqrt(2 * nb))
    entropy = {}
    for t_ in times:
        coherence = abs(np.cos(2 * gc * t_)) ** nb
        weights = np.array([(1 + coherence) / 2, (1 - coherence) / 2])
        weights = weights[weights > 0]
        entropy[round(t_ * gc * np.sqrt(2 * nb), 1)] = -(
            weights * np.log(weights)
        ).sum()

    at_tau, at_two_tau = entropy[1.0], entropy[2.0]
    assert abs(at_tau - float(tau_a_figure)) <= SLACK_PG3_ENT
    assert abs(at_tau - float(tau_a_figure)) <= printed_precision(tau_a_figure)
    assert abs(at_two_tau - np.log(2)) <= SLACK_PG3_LOG2
    assert abs(at_two_tau - float(two_tau_figure)) <= printed_precision(
        two_tau_figure
    )


def test_colour_gap_over_temperature_is_level_independent():
    """PG4 (script :347-351): Delta_colour/T_GH is the same at every level.

    Style B (plan row 44): main.tex:928-931 (``eq:gapratio``) is
    symbolic for this half of the claim — its ``2.397`` belongs to PG5
    (plan section 6.1, one owner per claim) — so no tex is parsed and
    the round's own rule (:351) asserts itself: the ratio over the
    nine-level grid ``sigma = 0..40`` equals the level-free constant.
    ``np.allclose`` runs at numpy's own defaults, exactly as
    ``constants.py`` records for :351: no constant and no site literal
    exists on this test.
    """
    c_gap = 2 * np.sqrt(2) * np.pi ** 2.5 / np.sqrt(M_PCF)  # level-free (:347)
    levels = np.linspace(0, 40, 9)
    ratio_gap = (
        2 * np.pi ** 1.5 / np.sqrt(M_PCF) * PHI ** (-levels / 2)
    ) / (np.sqrt(2) * PHI ** (-levels / 2) / (2 * np.pi))

    assert np.allclose(ratio_gap, c_gap)


def test_gap_ratio_equals_two_pi_squared_over_root_mpcf():
    """PG5 (script :383-390): with q^2 = 2 pi the gap ratio is 2 pi^2/sqrt(M_PCF).

    Style A (plan row 48). Anchors: main.tex:930 (``eq:gapratio``)
    prints ``=2.397`` and main.tex:1322 repeats
    ``2\\pi^2/\\sqrt{\\Mpcf}=2.397`` — both printed copies of the one
    figure assert at their printed precision (1e-3). The round's own
    rule (:390) additionally asserts ``SLACK_PG5_RATIO`` twice, on the
    two sides whose centers are computed quantities: ``r_gap`` against
    ``2 pi^2/sqrt(M_PCF)`` and against the value read back from the
    Higuchi ratio of dS (``2 pi sqrt(2 higuchi)``). The third check of
    :390, ``|higuchi - 0.0727| < 5e-5``, centers on a figure nothing in
    the manuscript prints (main.tex:933 has ``\\pi^3/(q^2\\Mpcf)`` only):
    ``SLACK_PG5_HIGUCHI`` is reported, not asserted — retyping an
    unprinted figure is what the parse rule exists to prevent — while
    the Higuchi side itself is exercised through ``r_from_higuchi``.
    """
    tex = read_manuscript()
    equation_figure = anchor(
        r"\\frac\{2\\pi\^\{2\}\}\{\\sqrt\{\\Mpcf\}\}=([\d.]+)", tex
    ).group(1)
    summary_figure = anchor(r"2\\pi\^2/\\sqrt\{\\Mpcf\}=([\d.]+)", tex).group(1)

    q2 = 2 * np.pi                                        # self-dual charge (:383)
    r_gap = 2 * np.sqrt(2) * np.pi ** 2.5 / (np.sqrt(q2) * np.sqrt(M_PCF))
    higuchi = np.pi ** 3 / (q2 * M_PCF)                    # dS ratio (:385)
    r_from_higuchi = 2 * np.pi * np.sqrt(2 * higuchi)      # read with T_GH=H/2pi

    assert abs(r_gap - float(equation_figure)) <= printed_precision(equation_figure)
    assert abs(r_gap - float(summary_figure)) <= printed_precision(summary_figure)
    assert abs(r_gap - 2 * np.pi ** 2 / np.sqrt(M_PCF)) <= SLACK_PG5_RATIO
    assert abs(r_gap - r_from_higuchi) <= SLACK_PG5_RATIO
