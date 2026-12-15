r"""Fisher redundancy — the maximum, the Kiely form, the half and the partition.

Ids served (plan section 2, rows 52-56): ``U1``, ``U2``, ``U3``, ``U4``
and ``U5`` (script lines 432, 441, 460, 476, 481). Styles: U1-U4 assert
the round's own rule with no tex read (B — their sentences carry no
standalone arabic figure); U5 parses the two crossing times the
manuscript prints (A).

Site lines are of the current manuscript — 1015-1016 (result U1), 992-993
(result U2), 1011-1012 (result U3), 994-995 (result U4), 1006-1008
(``0.8995``, ``1.1441``, result U5) — and move with a prose edit: the
wave that touches the sentence updates the pattern in the same pass
(reconciliation rule 5).

Tolerance is the budget of two (``docs/style-guide.md`` §13.3, defect
D7): the printed precision of the asserted figure, and only a slack the
script's own check declares, named in ``spclock.constants``. Named and
asserted here: ``SLACK_U3`` (:459), ``SLACK_U5`` (:482), U1's three
bounds (:433, ``SLACK_U1_ARGMAX``, ``SLACK_U1_MAX``,
``SLACK_U1_CRAMER``) and U2's tail threshold (:442,
``SLACK_U2_TAIL``); U4's rule is an exact integer equality, no
tolerance at all.

Seeds: the round draws U2, U3 and U4 from ONE generator seeded
``SEED_U`` (7, :429), so each of those tests replays the stream up to
its own draws and recomputes exactly the instance the delivered run
verified. U1 and U5 read no random state.

Reconciliation (rule 1): every U id is owned by this module; the
``4p(1-p)E^2/hbar^2`` of main.tex:1015 backs U1's maximum here, while
C2's temporal-Fisher identity lives in
``test_decoherence_and_units.py`` — two claims, one assertion each.
"""
from __future__ import annotations

import numpy as np

from spclock.constants import (
    PHI,
    SEED_U,
    SLACK_U1_ARGMAX,
    SLACK_U1_CRAMER,
    SLACK_U1_MAX,
    SLACK_U2_TAIL,
    SLACK_U3,
    SLACK_U5,
)
from spclock.harness import anchor, printed_precision, read_manuscript

# --- The round's fixtures (each cited to the script line that sets it) -------

# U2/U3 (script :436-439): 400 couplings, the tau grid of 301 times.
N_U = 400
N_U2_TIME = 301

# U3 (script :447): the grid on which the crossing is taken.
N_U3_TIME = 40001

# U4 (script :463, :470): the redundancy sweep's couplings and times.
N_U4 = 4000
U4_TIMES = (1.05, 1.5, 2.1, 3.05)

# The cut of the record (script :446, :463): F >= 4(1 - e^-1).
RECORD_CUT = 4 * (1 - np.exp(-1.0))


def tau_d_of(couplings):
    """Decoherence time of the couplings (script :450): ``1/sqrt(2 sum g^2)``.

    Shared by U3 and U4 — a pure helper that never asserts and never
    prints (defect D2).
    """
    return 1 / np.sqrt(2 * np.sum(couplings ** 2))


def test_fisher_maximum_is_one_at_equal_weights():
    """U1 (script :432): ``4p(1-p) <= 1`` with equality only at ``p = 1/2``.

    Style B (plan row 52): main.tex:1015-1016 cites the result beside the
    formula ``4p(1-p)E^2/hbar^2`` and prints no standalone arabic
    figure, so the round's own rule asserts itself on its grid of
    100001 weights: the argmax sits at ``p = 1/2``, the maximum is 1,
    and the bound's two sides (``1/4`` and ``mu^2 = 1/4``) agree.

    Tolerance: the round's check declares three bounds (:433, ``1e-9``
    on the argmax, ``1e-12`` on the maximum, ``1e-15`` on the
    Cramer-Rao pair), named in ``spclock.constants`` as
    ``SLACK_U1_ARGMAX``, ``SLACK_U1_MAX`` and ``SLACK_U1_CRAMER`` and
    asserted here in place of the ``np.isclose`` defaults the site
    held while they went unnamed — each several orders tighter. All
    three differences are exactly ``0.0`` on this machine, so the
    round's bounds hold with any margin.
    """
    weights = np.linspace(0, 1, 100001)
    fisher = 4 * weights * (1 - weights)

    argmax = weights[np.argmax(fisher)]
    assert abs(argmax - 0.5) < SLACK_U1_ARGMAX, (
        f"the maximum sits at p = {argmax!r}, outside the round's slack "
        f"{SLACK_U1_ARGMAX}"
    )
    assert abs(fisher.max() - 1.0) < SLACK_U1_MAX, (
        f"max 4p(1-p) = {fisher.max()!r}, outside the round's slack "
        f"{SLACK_U1_MAX}"
    )
    assert abs(1 / 4 - 0.5 ** 2) < SLACK_U1_CRAMER, (
        "the Cramer-Rao bound's 1/4 and the modulus squared 1/2^2 differ "
        f"outside the round's slack {SLACK_U1_CRAMER}"
    )


def test_kiely_fisher_is_four_times_distinguishability():
    """U2 (script :441): ``F_K = 4(1 - |r_K|^2)`` — the Kiely Fisher form.

    Style B (plan row 53): main.tex:992-993 states the identity beside
    "(result U2)" and prints no standalone figure, so the round's own
    rule (:442) asserts itself verbatim — ``np.allclose`` of the
    fragment's Fisher information against ``4(1 - r_K^2)`` with the
    model's overlap ``r_K`` (numpy's own defaults: no constant, no site
    literal — the PG4 form), on the round's first ``SEED_U`` draw
    (:429, :437: 400 couplings, the 301-time grid out to ``3 tau_D``).

    Tolerance: the round's second conjunct ``F_K[-1] > 3.99`` (:442)
    is the threshold ``constants.py`` names as ``SLACK_U2_TAIL``,
    asserted here verbatim — ``np.isclose`` against ``F_max = 4`` could
    never stand in for it (measured tail 3.9989873, gap 1.01e-3, orders
    above numpy's rtol=1e-5).
    """
    rng = np.random.default_rng(SEED_U)
    couplings = rng.normal(0, 1, N_U) / np.sqrt(N_U)
    tau_d = 1 / np.sqrt(2 * np.sum(couplings ** 2))
    times = np.linspace(0, 3 * tau_d, N_U2_TIME)
    fragment = couplings[: N_U // 2]

    def overlap(g, t):
        """``r_K`` of eq:overlap (script :435): the product of cosines."""
        return np.prod(np.cos(2 * np.outer(t, g)), axis=1)

    fisher = 4 * (1 - np.prod(np.cos(2 * np.outer(times, fragment)) ** 2, axis=1))
    assert np.allclose(fisher, 4 * (1 - overlap(fragment, times) ** 2)), (
        "the fragment's F_K left the 4(1 - |r_K|^2) form of Kiely et al."
    )
    assert fisher[-1] > SLACK_U2_TAIL, (
        f"F_K at the end of the grid is {fisher[-1]!r}, below the round's "
        f"declared tail bound {SLACK_U2_TAIL}"
    )


def test_half_the_environment_records_at_tau_d():
    """U3 (script :460): the half of the environment holds the record at ``tau_D``.

    Style B (plan row 54): main.tex:1011-1012 cites the simulation — "as
    the simulation confirms for Gaussian, uniform and exponential
    couplings (result U3)" — and prints no standalone figure, so the
    round's own rule (:459) asserts itself: for each of the three
    coupling distributions, the crossing ``t_cross(g, 1/2)/tau_D``
    equals ``1/sqrt(2 f_eff)`` within the slack ``constants.py`` names
    as ``SLACK_U3`` (measured -1.2e-3, -5.4e-4, -2.5e-3).

    Seed: the round draws U2, U3 and U4 from ONE generator seeded
    ``SEED_U`` (:429), so this test replays the stream — U2's 400
    normals first, then the three distributions and the three
    permutations the round's loop draws (:452-454) — and recomputes
    exactly the instance the delivered run verified (printed
    ``t/tau_D`` 1.0135, 1.0064, 1.0389 against predictions 1.0147,
    1.0069, 1.0414).
    """
    rng = np.random.default_rng(SEED_U)
    rng.normal(0, 1, N_U)  # U2's draw: the stream position the round runs from
    draws = [
        rng.normal(0, 1, N_U),
        rng.uniform(0.5, 1.5, N_U),
        rng.exponential(1, N_U),
    ]

    def crossing(g, frac):
        """``t_cross`` of the round (script :444-449): first t with F at the cut."""
        k = int(round(frac * len(g)))
        ts = np.linspace(0, 4 * tau_d_of(g), N_U3_TIME)
        fisher = 4 * (1 - np.prod(np.cos(2 * np.outer(ts, g[:k])) ** 2, axis=1))
        return ts[np.argmax(fisher >= RECORD_CUT)]

    for draw in draws:
        couplings = draw / np.sqrt(N_U) * 0.3
        couplings = rng.permutation(couplings)
        ratio = crossing(couplings, 0.5) / tau_d_of(couplings)
        f_eff = np.sum(couplings[: N_U // 2] ** 2) / np.sum(couplings ** 2)
        predicted = 1 / np.sqrt(2 * f_eff)
        assert abs(ratio - predicted) < SLACK_U3, (
            f"t(f=1/2)/tau_D = {ratio!r} against the prediction "
            f"{predicted!r}, outside the round's slack {SLACK_U3}"
        )


def test_redundancy_is_floor_of_2t2_over_tau_d2():
    """U4 (script :476): ``R(t) = floor(2 (t/tau_D)^2)`` disjoint fragments.

    Style B (plan row 55): main.tex:994-995 states the bound and its
    attainment ("there are at most $2t^2/\\tau_D^2$ of them, and
    fragments of equal fraction reach that number (result U4)") with no
    standalone figure, so the round's own rule asserts itself: at each
    of the four times the round picks (``x`` = 1.05, 1.5, 2.1, 3.05 in
    units of ``tau_D``, :470), the largest bin count whose equal-weight
    bins all hold the record is exactly ``floor(2 x^2)`` — an exact
    integer equality, no tolerance involved (measured 2, 4, 8, 18, the
    round's printed values).

    Seed: the same replay as U3 — one generator seeded ``SEED_U``
    (:429) runs U2's draw, U3's three distributions and three
    permutations (:437, :452-454), then this test's 4000 couplings
    (:463) — so the bin packing is exactly the instance the delivered
    run verified.
    """
    rng = np.random.default_rng(SEED_U)
    rng.normal(0, 1, N_U)                                # U2's draw (:437)
    rng.normal(0, 1, N_U)                                # U3's three draws
    rng.uniform(0.5, 1.5, N_U)                           # (:452, evaluated
    rng.exponential(1, N_U)                              #  when the list is built)
    for _ in range(3):
        rng.permutation(np.zeros(N_U))                   # U3's permutations (:454)
    couplings = rng.normal(0, 1, N_U4) / np.sqrt(N_U4) * 0.3   # this test (:463)
    tau_d = tau_d_of(couplings)

    def equal_weight_bins(g, m):
        """The ``m`` bins of equal squared weight, biggest first (:464-468)."""
        bins = [[] for _ in range(m)]
        load = np.zeros(m)
        for value in sorted(g, key=lambda v: -v * v):
            i = int(np.argmin(load))
            bins[i].append(value)
            load[i] += value * value
        return [np.array(b) for b in bins]

    for x in U4_TIMES:
        t = x * tau_d
        best = 1
        for m in range(1, 40):
            if all(
                4 * (1 - np.prod(np.cos(2 * t * pk) ** 2)) >= RECORD_CUT
                for pk in equal_weight_bins(couplings, m)
            ):
                best = m
        expected = int(np.floor(2 * x * x))
        assert best == expected, (
            f"t = {x} tau_D: {best} equal-weight fragments hold the record, "
            f"expected {expected}"
        )


def test_golden_partition_gives_the_record_to_the_larger():
    """U5 (script :481): the golden partition — only the larger is before ``tau_D``.

    Style A (plan row 56): main.tex:1006-1008 prints the two crossing
    times — the larger "at $0.8995\\,\\tau_D$" and the smaller "at
    $1.1441\\,\\tau_D$" — both parsed out of that sentence and the
    recomputed crossings asserted at their printed precision (1e-4;
    measured 0.899454 and 1.144123). The round's own rule (:482)
    additionally asserts the ordering ``tau_a < 1 < tau_b`` (only the
    level above the half holds the record in time) and the ratio against
    ``phi^(1/2)`` with the slack ``constants.py`` names as
    ``SLACK_U5`` (measured 2.2e-16).
    """
    tex = read_manuscript()
    larger_figure = anchor(
        r"before the decoherence time, at \$([\d.]+)\\,\\tau_D", tex
    ).group(1)
    smaller_figure = anchor(
        r"and the smaller\s+after it, at \$([\d.]+)\\,\\tau_D", tex
    ).group(1)

    fraction_larger, fraction_smaller = 1 / PHI, 1 / PHI ** 2   # the partition (:478)
    tau_larger = 1 / np.sqrt(2 * fraction_larger)               # the crossings (:479)
    tau_smaller = 1 / np.sqrt(2 * fraction_smaller)

    assert tau_larger < 1 < tau_smaller, (
        f"crossings {tau_larger!r} and {tau_smaller!r} do not straddle tau_D "
        "with the larger first"
    )
    assert abs(tau_larger - float(larger_figure)) <= printed_precision(
        larger_figure
    ), (
        f"the larger's crossing {tau_larger!r} against the printed "
        f"{larger_figure} at {printed_precision(larger_figure)}"
    )
    assert abs(tau_smaller - float(smaller_figure)) <= printed_precision(
        smaller_figure
    ), (
        f"the smaller's crossing {tau_smaller!r} against the printed "
        f"{smaller_figure} at {printed_precision(smaller_figure)}"
    )
    ratio = tau_smaller / tau_larger
    assert abs(ratio - PHI ** 0.5) < SLACK_U5, (
        f"ratio of the crossings {ratio!r} against phi^(1/2) = {PHI ** 0.5!r}, "
        f"outside the round's slack {SLACK_U5}"
    )
