r"""The throat and the bulk — propositions 9 and 10 (ids H1, H2, H3, D7).

Plan section 2, rows 50, 51, 59 and 61 of the port plan: the bulk
count of proposition 9, the Einstein condition of the throat, its
constant curvature and finite affine reach, and the four-dimensional
agreement of the patch and throat constants
(``penrose_torre_demostraciones.py`` lines 398-404, 407-426, 501-517
and 529-532).

Assertion styles (plan section 2):

* **A** (parse-the-manuscript anchor) — H1 (the printed mode count
  ``3,8,16,29,50,84,140``), H3 (the printed Kretschmann ``40``) and
  D7 (the two printed ``=6`` constants and ``G_N = 1/2``);
* **B** (pure value/identity) — H2: main.tex:1099-1100 cites
  "(results H2 and H3)" and carries no standalone arabic figure for
  the Einstein condition, so the round's own symbolic rule asserts
  itself (sympy, as the plan's ``sy`` column marks rows 51 and 59).

Manuscript sites covered (line numbers of the current ``main.tex``,
refreshed against the file at the time of writing):

* ``main.tex:1072`` (the telescoping equation), ``main.tex:1078``
  ("(result H1)") and ``main.tex:1084`` (the figure ``3,8,16,29,50,
  84,140``) — H1;
* ``main.tex:1089`` (the proposition's ``R_AB t^A t^B = 4``) and
  ``main.tex:1099-1100`` ("(results H2 and H3)") — H2;
* ``main.tex:335`` (``eq:intro-r7``) and ``main.tex:1091`` — both
  printed occurrences of ``R_{ABCD}R^{ABCD}=40`` — H3;
* ``main.tex:600`` (both ``=6`` figures), ``main.tex:601``
  (``G_N=\tfrac12``, "(result D7)") and ``main.tex:1115-1116`` (the
  second site of the claim, which repeats the two expressions without
  a figure) — D7. The plan's site note ``d=4`` has no literal in
  main.tex (measured: zero matches): the manuscript writes "four
  dimensions" in prose, so the uniqueness of the dimension is asserted
  computationally by the round's own sweep (:529), never parsed from a
  sentence.

No test here imports the delivered script: every computation is the
round's own formula, ported literally (reconciliation rule 2).

Tolerance is the budget of two (``docs/style-guide.md`` section 13.3,
defect D7): the printed precision of the asserted figure and only a
slack the round declares, named in ``spclock.constants`` — here
``SLACK_H1`` (relative, the site never types the product) and
``SLACK_D7`` on ``|3/G_N - 6|``. Every other figure this module
asserts is an integer the manuscript prints as exact, and an exact
figure is asserted with equality (``printed_precision``'s own rule);
no decimal literal is typed at any site.

No ``slow`` marker: the plan's measurement (section 3) puts H2 at
0.06 s and H3 at 0.18 s, and the marker follows the measurement.

Reconciliation (plan section 6.1): the mode count of main.tex:1084 is
asserted only here (H1 owns it), the ``=6`` constants of main.tex:600
only here (D7 owns them), and the Kretschmann figure of main.tex:335
and :1051 only here (H3 owns it); no other module asserts any of
these numbers.
"""
from __future__ import annotations

import re

import numpy as np
import sympy as sp

from spclock.constants import SLACK_D7, SLACK_H1
from spclock.harness import S, anchor, read_manuscript

# Both printed occurrences of the Kretschmann figure (main.tex:335 in
# eq:intro-r7 and main.tex:1091 in the proof of prop:converge).
_KRETSCHMANN = re.compile(r"R_\{ABCD\}R\^\{ABCD\}=(\d+)")


def test_bulk_below_a_level_fits_the_area_count():
    """H1 (script :403): the bulk below a level sums to S(k+2) - S(1).

    Style A (plan row 50). Anchor: main.tex:1084 prints the accumulated
    modes of matter ``3,8,16,29,50,84,140`` up to level 6 — the round's
    own count (:401) asserted against it with equality, the list being
    exact integers the manuscript prints as such. The identity of
    :399-400 (the sum of the first k+1 level entropies equals
    ``S(k+2) - S(1)``, the area count of level k+2) asserts at the slack
    the round declares for this id, ``SLACK_H1`` relative to ``S(k+2)``
    (:400) — the site never types the product. Manuscript sites:
    main.tex:1072 (the equation), main.tex:1078 ("(result H1)").
    """
    tex = read_manuscript()
    modes_figure = anchor(r"modes of matter are \$([\d,]+)\$", tex).group(1)
    printed_modes = [int(value) for value in modes_figure.split(",")]

    modes = [int(np.floor(S(j))) for j in range(7)]      # bits of levels 0..6 (:401)
    accumulated = np.cumsum(modes).tolist()

    assert accumulated == printed_modes

    for k in range(13):
        bulk = sum(S(j) for j in range(0, k + 1))        # bits of levels 0..k (:399)
        assert abs(bulk - (S(k + 2) - S(1))) <= SLACK_H1 * S(k + 2), k


def test_throat_metric_satisfies_the_einstein_condition():
    """H2 (script :425): the throat obeys R_AB = -4 g_AB with R(t,t) = 4.

    Style B (plan row 51): main.tex:1099-1100 cites "(results H2 and
    H3)" and prints no standalone arabic figure for the condition, so
    the round's own symbolic rule (:407-426) asserts itself, exactly
    (sympy, as the plan's ``sy`` column marks this row): for the AdS5
    throat ``ds^2 = dw^2 + e^{2A}(-dt^2 + dx^2)``, ``A = -w``
    (radius 1, ``Lambda_5 = -6``), the Ricci tensor of the metric
    satisfies ``R + 4g = 0``, the unit timelike direction gives
    ``R(t,t) = 4 > 0`` (the temporal convergence Penrose's theorem
    needs) and the null direction ``R(k,k) = 0``.

    Manuscript sites: main.tex:1089 (the proposition: ``R_AB t^A t^B
    = 4``) and main.tex:1099-1100 (the cite).
    """
    w, t_, x1, x2, x3 = sp.symbols("w t x1 x2 x3", real=True)
    coords = [w, t_, x1, x2, x3]
    warp = -w                                             # A(w) = -w (:409)
    g = sp.diag(
        1,
        -sp.exp(2 * warp),
        sp.exp(2 * warp),
        sp.exp(2 * warp),
        sp.exp(2 * warp),
    )
    inverse = g.inv()

    def gamma(i, j, k):
        """Christoffel symbol of the first kind's raised form (:413)."""
        return sum(
            inverse[i, d]
            * (
                sp.diff(g[d, j], coords[k])
                + sp.diff(g[d, k], coords[j])
                - sp.diff(g[j, k], coords[d])
            )
            for d in range(5)
        ) / 2

    christoffel = [
        [[sp.simplify(gamma(i, j, k)) for k in range(5)] for j in range(5)]
        for i in range(5)
    ]

    def ricci(b, c):
        """Ricci component from the Christoffels (:416-418)."""
        return sp.simplify(
            sum(
                sp.diff(christoffel[i][b][c], coords[i])
                - sp.diff(christoffel[i][b][i], coords[c])
                + sum(
                    christoffel[i][i][d] * christoffel[d][b][c]
                    - christoffel[i][c][d] * christoffel[d][b][i]
                    for d in range(5)
                )
                for i in range(5)
            )
        )

    ricci_matrix = sp.Matrix(5, 5, lambda b, c: ricci(b, c))
    t_vec = sp.Matrix([0, sp.exp(-warp), 0, 0, 0])       # unit timelike (:421)
    k_vec = sp.Matrix([0, sp.exp(-warp), sp.exp(-warp), 0, 0])  # null (:422)
    r_tt = sp.simplify((t_vec.T * ricci_matrix * t_vec)[0])
    r_kk = sp.simplify((k_vec.T * ricci_matrix * k_vec)[0])

    assert sp.simplify(ricci_matrix + 4 * g) == sp.zeros(5, 5)
    assert r_tt == 4
    assert r_kk == 0


def test_throat_has_constant_curvature_and_finite_affine_reach():
    """H3 (script :516): constant curvature (Kretschmann 40), affine 1/E.

    Style A (plan row 59). Anchors: main.tex:335 (``eq:intro-r7``) and
    main.tex:1091 both print ``R_{ABCD}R^{ABCD}=40`` — every printed
    occurrence is asserted against the round's Kretschmann of :512,
    ``2n(n-1)`` at ``n = 5``, with equality: the manuscript prints an
    exact integer and exactness is asserted exactly (no tolerance, no
    decimal typed at the site). The curvature identity of :510-511
    (``R_ABCD = -(g_AC g_BD - g_AD g_BC)`` for every index quadruple)
    and the two integrals of :513-514 (a radial null geodesic reaches
    the centre at affine ``1/E`` while the proper distance diverges)
    assert exactly in sympy, as the plan's ``sy`` column marks this
    row. Manuscript site of the cite: main.tex:1099-1100.
    """
    tex = read_manuscript()
    kretschmann_figures = _KRETSCHMANN.findall(tex)
    assert kretschmann_figures, r"main.tex no longer prints R_{ABCD}R^{ABCD}=<figure>"

    w, t_, y1, y2, y3 = sp.symbols("w t y1 y2 y3", real=True)
    coords = [w, t_, y1, y2, y3]
    n = 5
    g = sp.diag(1, -sp.exp(-2 * w), sp.exp(-2 * w), sp.exp(-2 * w), sp.exp(-2 * w))
    inverse = sp.diag(*[1 / g[i, i] for i in range(n)])

    christoffel = [
        [
            [
                sum(
                    inverse[a, d]
                    * (
                        sp.diff(g[d, b], coords[c])
                        + sp.diff(g[d, c], coords[b])
                        - sp.diff(g[b, c], coords[d])
                    )
                    for d in range(n)
                )
                / 2
                for c in range(n)
            ]
            for b in range(n)
        ]
        for a in range(n)
    ]

    def riemann_low(i, j, k, ell):
        """R_ijkell with the first index lowered by the diagonal metric (:506-509)."""
        up = (
            sp.diff(christoffel[i][j][ell], coords[k])
            - sp.diff(christoffel[i][j][k], coords[ell])
            + sum(
                christoffel[i][k][e] * christoffel[e][j][ell]
                - christoffel[i][ell][e] * christoffel[e][j][k]
                for e in range(n)
            )
        )
        return sp.simplify(g[i, i] * up)

    constant_curvature = all(
        sp.simplify(
            riemann_low(i, j, k, ell) + (g[i, k] * g[j, ell] - g[i, ell] * g[j, k])
        )
        == 0
        for i in range(n)
        for j in range(n)
        for k in range(n)
        for ell in range(n)
        if i < j and k < ell
    )
    kretschmann = 2 * n * (n - 1)                        # (:512), curvature -1 in n dims
    affine_to_centre = sp.integrate(sp.exp(-w), (w, 0, sp.oo))   # (:513)
    proper_distance = sp.integrate(1, (w, 0, sp.oo))             # (:514)

    assert constant_curvature
    for figure in kretschmann_figures:
        assert kretschmann == int(figure)
    assert affine_to_centre == 1
    assert proper_distance == sp.oo


def test_patch_and_throat_constants_agree_only_in_four_dimensions():
    r"""D7 (script :531): Lambda(0) = 3/G_N = 6 and |Lambda_5| = 6 only at d = 4.

    Style A (plan row 61). Anchors: main.tex:600 prints both constants
    as ``=6`` (the patch ``\Lambda(0)=3/G_N=6`` and the throat
    ``|\Lambda_5|=d(d-1)/2=6``), main.tex:601 prints ``G_N=\tfrac12``
    — the value the recomputation reads, never retyped — and
    main.tex:1115-1116 is the second site of the claim (result D7),
    which repeats the expressions without a figure. The round's own
    rule (:532) is ``SLACK_D7`` on ``|3/G_N - 6|``; the combinatorial
    figure and the agreement of the two constants are exact integer
    arithmetic, asserted with equality. The uniqueness of the dimension
    is the sweep of :529 (``dims == [4]``): main.tex carries the prose
    "four dimensions" but no ``d=4`` literal (measured), so nothing
    prose-shaped is asserted.
    """
    tex = read_manuscript()
    patch_figure = anchor(r"\\Lambda\(0\)=3/G_N=(\d+)", tex).group(1)
    throat_figure = anchor(r"\|\\Lambda_5\|=d\(d-1\)/2=(\d+)", tex).group(1)
    g_n_match = anchor(r"G_N=\\tfrac(\d)(\d)", tex)
    g_n = sp.Rational(int(g_n_match.group(1)), int(g_n_match.group(2)))

    dimensions = [d for d in range(2, 30) if d * (d - 1) // 2 == 6]  # (:529)
    patch_constant = 3 / float(g_n)                      # Lambda(0) = 3/G_N (:530)

    assert dimensions == [4]
    assert abs(patch_constant - float(patch_figure)) <= SLACK_D7
    assert patch_constant == dimensions[0] * (dimensions[0] - 1) // 2
    assert dimensions[0] * (dimensions[0] - 1) // 2 == int(throat_figure)
