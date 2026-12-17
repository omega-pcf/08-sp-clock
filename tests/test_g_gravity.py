r"""G0-G7 — gravity on the scale (the 2026-12-16 provenance, wave W6).

The eight results the incoming delivery added to the reproduce script's
block ``G. LA GRAVEDAD EN LA ESCALA`` (MRG-002 §1.2), re-implemented as
tests. The delivered script does **not** enter the tree — operator ruling
Q4 (MRG-002 §3.2 S11): ``/home/aficio/Downloads/261216-superposition/
penrose_torre_demostraciones (1).py``, 758 lines, sha256
``97d4590f5d6e10cfb8afb869181bcea6dfd3470bae396aea7ca5bfed48be77dd``
(MRG-002 §0.2), G block lines 635-746. Its formulas are copied here as
neutral mathematics, exactly as the first 70 results were (no import, no
open of the file — ``tests/test_contract.py`` sweeps both).

What each id backs, with the delivered script's line (``:NNN``) and the
site of the CURRENT ``main.tex`` (1902 lines; W1-W4 moved every line of
the old table, so these were re-measured for this module):

| id | script | manuscript site(s) |
| G0 | :642-646 | 906-907 (``15.15`` levels, the cite) |
| G1 | :648-663 | 1252 (the four-route equality of ``prop:local``), 1260 (the cite) |
| G2 | :665-677 | 1260 (the cite, with G1) |
| G3 | :679-687 | 1284-1286 (the cite) |
| G4 | :689-702 | 1302-1305 (the cite) |
| G5 | :704-724 | 1319 (``7.105``), 1322 (``S(\sigma_P)=\sqrt2\Mpcf``), 1329 (the cite), 1336 (``108.89``), 1670-1671 (the cite, ``0.0073`` and the ``10^{-39}`` decade) |
| G6 | :726-743 | 869-870 (the cite, ``0.301``/``0.632``/``1.112``/``0.874``), 1362 (the cite, ``L_0``) |
| G7 | :745-746 | 1277 (the cite) |

Styles (plan §2): G0 is style A (it anchors the printed ``15.15``); G1,
G2, G3, G4 are style B — their sites carry no standalone figure, so each
asserts the round's own rule with no manuscript read; G5 and G6 are style
A on the figures their sites print and style B on the rest.

Tolerance is the budget of two (``docs/style-guide.md`` §13.3, defect
D7): the printed precision of the asserted figure, read by
``spclock.harness.printed_precision``, and only a slack the delivered
script's own check declares, named in ``spclock.constants`` with its
script line (``SLACK_G0``, ``SLACK_G1``, ``SLACK_G5_*``, ``SLACK_G6_*``).
G7 declares no numeric check at all — the script registers it as class
``L`` literature — so its assertions use numpy's own defaults and
``np.linalg.matrix_rank``'s, the no-literal form the plan admits for PG4:
no figure, no declared slack, no typed tolerance.

Reported, not asserted — centers the manuscript does not print (MRG-002
§4 W6: *a center the manuscript does not print is never typed into an
assertion*): G1's ``4.484e32`` J and ``σ* = 118.88`` (script :661-663)
and G0's ``1465.21`` (script :644); G5's ``4.5e-39`` asserts against the
decade the manuscript prints (``10^{-39}``, main.tex:1671) instead.

Reconciliation (rule 1, one owner per claim): G0's factor identity
``M_PCF/ε0 = M_PCF²/π`` (:646) and G1's ``ε0 = π/M_PCF`` (:650) are the
identity I.6 already owns — node
``test_mpcf_is_67846_and_epsilon_zero_times_mpcf_is_pi`` — recorded here,
not re-asserted; G5's ``101.78`` shift (:722) is V3's figure (node
``test_unit_shift_is_101_78_levels``) and its ``93.737`` (:723) is D4's
(node ``test_coincidence_mass_is_planck_times_the_cell_number``) — both
enter G5 only as computed inputs of its own difference identity; the
``4.6032`` constant term of G1's ``σ*`` is ``spclock.constants.CST_CLOCK``,
R3.5's shared number (node ``test_clock_level_energy_equals_shifted_epsilon``).
G7's literature reading [Jac95, BW76] is not re-derived: what runs is the
group-theoretic content of the sentence — the little group of a point of
de Sitter, its transitivity on the null directions — not the citation.
"""
from __future__ import annotations

import numpy as np
import sympy as sp

from spclock.constants import (
    CL,
    CST_CLOCK,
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
    SLACK_G0,
    SLACK_G1,
    SLACK_G5_DIFF,
    SLACK_G5_GG,
    SLACK_G5_ROOT2,
    SLACK_G5_SP,
    SLACK_G5_SPU,
    SLACK_G5_UNIT,
    SLACK_G6_POISSON,
    SLACK_G6_POISSON_EXP,
    SLACK_G6_WH,
)
from spclock.harness import S, anchor, eps, printed_precision, read_manuscript, zlev

# G1's Earth inputs (script :652): one claim's fixture lives in its own
# module with the script line, the precedent of EARTH_MASS in
# test_mass_accounts.py — note this mass is 5.9722e24, the delivered
# script's own value, not D1's 5.972e24.
EARTH_MASS_G1 = 5.9722e24
EARTH_RADIUS_G1 = 6.371e6

# --- Shared computations of the block ----------------------------------------

def _log_phi(value) -> float:
    """log_phi of a positive quantity (script :637, ``_logphi``)."""
    return np.log(value) / np.log(PHI)


def _scale_normalisation_difference() -> float:
    """G0's figure: how far apart the two normalisations are, in levels
    (script :643, ``_dnorm = _logphi(M_PCF**2/np.pi)``)."""
    return _log_phi(M_PCF ** 2 / np.pi)


def _energy_in_ell() -> float:
    """The unit of energy in ell = sqrt2 ell_P, E_P/sqrt2 (script :638)."""
    return HBAR * CL / (np.sqrt(2) * LP)


# --- The tests ----------------------------------------------------------------


def test_scale_operator_normalisations_differ_by_15_15_levels():
    """G0 (script :642-646): m0 = eps0 and m0 = M differ by 15.15 levels.

    Style A: main.tex:906-907 prints ``by $15.15$ levels (result G0)``.
    The figure asserts at its printed precision (0.01) and at the round's
    declared slack ``SLACK_G0`` (:646, ``|dnorm - 15.149| < 0.002``), both
    against the parsed figure — the D4 pattern. Measured: 15.148748, so
    1.3e-3 off the printed center, inside both bounds.

    The other half of the round's check (``M_PCF/eps0 = M_PCF**2/pi``,
    :646) is the identity ``eps0*M_PCF = pi`` that I.6 owns — node
    ``test_mpcf_is_67846_and_epsilon_zero_times_mpcf_is_pi`` — recorded
    here, not re-asserted (one owner per claim). The script's printed
    factor ``1465.21`` (:644) is not printed by the manuscript and is
    reported, never typed.
    """
    figure = anchor(r"by \$([\d.]+)\$ levels \(result", read_manuscript()).group(1)
    levels = _scale_normalisation_difference()
    assert abs(levels - float(figure)) <= printed_precision(figure), (
        f"log_phi(M_PCF^2/pi) = {levels!r} misses the printed {figure}"
    )
    assert abs(levels - float(figure)) <= SLACK_G0, (
        f"log_phi(M_PCF^2/pi) = {levels!r} outside the round's slack {SLACK_G0}"
    )


def test_earth_energy_agrees_across_four_routes():
    """G1 (script :648-663): the Earth's E_G is one figure by four routes.

    Style B: main.tex:1260 cites ``(results G1 and G2)`` and the
    proposition it belongs to (main.tex:1252) states the equality
    ``E_G = T dS = k(sigma*) = 3/5 T_GH(sigma_R) S(sigma_m)`` with no
    figure, so the assertion is the round's own rule without a manuscript
    read. That rule (:663) is ``|x/4.484e32 - 1| < 2e-3`` for each route;
    the center it divides by is a figure the manuscript does not print, so
    it is never typed here (MRG-002 §4 W6). What survives dropping it is
    the pairwise form: two of the round's own values can differ by at most
    ``2 s/(1-s)`` with ``s = SLACK_G1`` (:663), asserted against route 1
    (``6/5 G m^2/R``, computed from first principles). Measured spread:
    1.1e-14, seven orders inside the bound.

    Route 4 (``T dS`` with ``T = u/M_PCF``, :660) is route 1's unit
    round-trip by construction, so it agrees to machine precision — the
    substance is routes 2 (``3/5 T_GH S``) and 3 (``k(sigma*)``), which
    are independent computations. ``sigma*``'s constant term is
    ``CST_CLOCK`` (4.6032), R3.5's shared number; its figure belongs to
    ``test_clock_level_energy_equals_shifted_epsilon`` and is not asserted
    here. The identity half (``eps0 = pi/M_PCF``, :650) is I.6's node
    ``test_mpcf_is_67846_and_epsilon_zero_times_mpcf_is_pi``.
    """
    e_ell = _energy_in_ell()
    eg1 = 1.2 * GN * EARTH_MASS_G1 ** 2 / EARTH_RADIUS_G1     # 6/5 G m^2/R (:653)
    r_sl = 2 * GN * EARTH_MASS_G1 / CL ** 2 / (np.sqrt(2) * LP)  # r_s in ell (:654)
    r_ell = EARTH_RADIUS_G1 / (np.sqrt(2) * LP)                 # R in ell (:654)
    sigma_m, sigma_r = zlev(r_sl), zlev(r_ell)                  # (:655)
    t_gh = np.sqrt(2) * PHI ** (-sigma_r / 2) / (2 * np.pi)     # T_GH(sigma_R) (:656)
    eg2 = 0.6 * t_gh * S(sigma_m) * e_ell                       # 3/5 T_GH S (:657)
    sigma_star = sigma_m - sigma_r / 2 + CST_CLOCK              # (:658)
    eg3 = eps(sigma_star) * e_ell                               # k(sigma*) (:659)
    delta_s = M_PCF * eg1 / (U_EV * EV)                         # T dS's bits (:660)
    eg4 = (U_EV * EV / M_PCF) * delta_s                         # T dS (:660)

    bound = 2 * SLACK_G1 / (1 - SLACK_G1)   # two of the round's own :663 values
    for name, route in (("3/5 T_GH S", eg2), ("k(sigma*)", eg3), ("T dS", eg4)):
        assert abs(route / eg1 - 1) <= bound, (
            f"the {name} route is {route!r}, {route / eg1 - 1!r} off 6/5 G m^2/R"
        )


def test_modular_temperature_is_the_rindler_acceleration():
    """G2 (script :665-677): B_s = T_a K with 2 pi T_a = H/chi.

    Style B — main.tex:1260 cites ``(results G1 and G2)`` and prints no
    figure. The claim is the round's exact symbolic check (:676-677),
    asserted in its three parts: ``2 pi T_a = H/chi`` from
    ``B_s = B_t/chi`` and ``K = (2pi/H) B_t`` (``_g2a``); the Rindler
    identity ``H^2 + a^2 = (H/chi)^2`` (``_g2b``); and the limit
    ``T_a -> a/2pi`` as ``a/H -> infinity`` (``_g2c``, ``_g2c`` is the
    limit the manuscript's ``eq:accT`` states). No slack: sympy's
    ``simplify(...) == 0`` is exact.
    """
    h, radius, r2, b_t = sp.symbols("H R r B_t", positive=True)
    chi = sp.sqrt(1 - r2 ** 2 / radius ** 2)               # (:667)
    generator = (2 * sp.pi / h) * b_t                      # K = (2pi/H) B_t (:669)
    b_s = b_t / chi                                        # s = chi t (:670)
    t_a = sp.simplify(b_s / generator)                     # B_s = T_a K (:671)
    a2 = r2 ** 2 / (radius ** 2 * (radius ** 2 - r2 ** 2))  # (:672)
    accel = sp.symbols("a", positive=True)

    assert sp.simplify(2 * sp.pi * t_a - h / chi) == 0, (
        "2 pi T_a left H/chi"
    )
    assert sp.simplify((1 / radius ** 2 + a2) - (1 / (radius * chi)) ** 2) == 0, (
        "H^2 + a^2 is not (H/chi)^2"
    )
    assert sp.limit(sp.sqrt(h ** 2 + accel ** 2) / accel, accel, sp.oo) == 1, (
        "T_a does not tend to a/2pi"
    )


def test_clausius_relation_holds_to_first_order():
    """G3 (script :679-687): delta A/4G + 2 pi delta E/H = 0 at first order.

    Style B — main.tex:1284-1286 cites ``(result G3)`` beside the
    relation ``delta A/4G_N + 2 pi delta E/H = 0`` with no figure. The
    round's check (:686-687) solves ``f(1/H + delta) = 0`` for
    ``f = 1 - 2Gm/r - H^2 r^2`` linearised in ``m`` — the first-order
    shift of the patch horizon, ``delta = -Gm`` — forms
    ``delta A = 8pi (1/H) delta`` and asserts both forms of the relation
    exactly (sympy, no slack).
    """
    big_g, mass, radial, h = sp.symbols("G m r H", positive=True)
    delta = sp.symbols("delta")
    f = 1 - 2 * big_g * mass / radial - h ** 2 * radial ** 2   # (:681)
    # f(1/H + delta) = 0 to first order in m: the shift of the horizon (:683)
    shift = sp.solve(
        sp.diff(f.subs(mass, 0), radial).subs(radial, 1 / h) * delta
        + f.subs(radial, 1 / h),
        delta,
    )[0]
    delta_a = sp.simplify(8 * sp.pi * (1 / h) * shift)         # (:684)

    assert sp.simplify(delta_a + 8 * sp.pi * big_g * mass / h) == 0, (
        "delta A is not -8 pi G delta E/H"
    )
    assert sp.simplify(delta_a / (4 * big_g) + 2 * sp.pi * mass / h) == 0, (
        "delta A/4G + 2 pi delta E/H did not cancel"
    )


def test_weak_field_ricci_is_the_laplacian():
    """G4 (script :689-702): R_00 = laplacian Phi and R_00 = 4 pi G rho.

    Style B — main.tex:1302-1305 cites ``(result G4)`` beside
    ``R_00 = nabla^2 Phi`` to first order and the trace-reversed
    ``R_00 = 4 pi G_N rho``, with no figure. The round's check (:689-702)
    builds the weak-field metric ``g = diag(-(1+2 eps Phi), 1-2 eps Phi
    x3)``, the Christoffel symbols, the ``00`` Ricci component, and
    differentiates it in ``eps`` at ``eps = 0`` — the linearised field
    equation — asserting it equals ``nabla^2 Phi`` exactly; the dust trace
    ``8 pi G (T_00 - 1/2 T g_00)`` with ``T = -rho`` is asserted to
    ``4 pi G rho`` exactly. Both are sympy identities, no slack.
    """
    coords = sp.symbols("t x y z")
    eps_field = sp.symbols("epsilon")
    phi_field = sp.Function("Phi")(*coords[1:])                      # (:691)
    metric = sp.diag(                                                # (:692)
        -(1 + 2 * eps_field * phi_field),
        1 - 2 * eps_field * phi_field,
        1 - 2 * eps_field * phi_field,
        1 - 2 * eps_field * phi_field,
    )
    inverse = metric.inv()                                           # (:693)

    def christoffel(a, b, c):                                        # (:694)
        return (
            sum(
                inverse[a, d]
                * (
                    sp.diff(metric[d, b], coords[c])
                    + sp.diff(metric[d, c], coords[b])
                    - sp.diff(metric[b, c], coords[d])
                )
                for d in range(4)
            )
            / 2
        )

    ricci_00 = sum(                                                  # (:695-696)
        sp.diff(christoffel(a, 0, 0), coords[a])
        - sp.diff(christoffel(a, 0, a), coords[0])
        for a in range(4)
    ) + sum(
        christoffel(a, a, b) * christoffel(b, 0, 0)
        - christoffel(a, 0, b) * christoffel(b, a, 0)
        for a in range(4)
        for b in range(4)
    )
    ricci_00_linear = sp.diff(sp.simplify(ricci_00), eps_field).subs(eps_field, 0)  # (:697)
    laplacian = sum(sp.diff(phi_field, v, 2) for v in coords[1:])    # (:698)

    assert sp.simplify(ricci_00_linear - laplacian) == 0, (
        "the linearised R_00 left nabla^2 Phi"
    )

    rho = sp.symbols("rho", positive=True)
    big_g = sp.symbols("G", positive=True)
    # 8 pi G (T_00 - 1/2 T g_00) for dust, T = -rho (script :700)
    trace_reversed = 8 * sp.pi * big_g * (rho - sp.Rational(1, 2) * (-rho) * (-1))
    assert sp.simplify(trace_reversed - 4 * sp.pi * big_g * rho) == 0, (
        "the trace-reversed 00 component is not 4 pi G rho"
    )


def test_couplings_run_and_the_planck_level_reads_one():
    """G5 (script :704-724): the running of k, g and lambda, sigma_P, sigma_G.

    Style A on the figures the sites print, style B on the rest:

    * ``7.105`` — main.tex:1319 (``prop:couplings`` (iv)); asserts at its
      printed precision (1e-3) and at ``SLACK_G5_SP`` (:721);
    * ``108.89`` — main.tex:1336; printed precision (0.01) and
      ``SLACK_G5_SPU`` (:723);
    * ``0.0073`` — main.tex:1670; printed precision (1e-4) and
      ``SLACK_G5_GG`` (:724);
    * the ``m0 = M`` coupling — main.tex:1671 prints the decade
      ``order of $10^{-39}$``; the round's own bound ``1e-39 < g <
      1e-38`` (:724) is asserted with the bounds read from that printed
      decade, never typed;
    * the four symbolic flows (:707-712) — ``Delta ln k = 2H Delta``,
      ``dg/d ln k = 2g`` (``eta_N = 0``), ``d lambda/d ln k = -3 lambda``
      with ``Lambda k = 6 eps0``, ``H^2 k = 2 eps0`` — exact sympy, style B;
    * ``k(sigma_P) = sqrt2`` and ``S(sigma_P)/M_PCF = sqrt2`` (:721,
      ``SLACK_G5_ROOT2``) and ``eps(sigma_P) E_ell / E_P = 1`` (:722,
      ``SLACK_G5_UNIT``) — computed sides against the manuscript's own
      ``sqrt2`` symbol (main.tex:1320, 1322, 1329);
    * the difference identity ``sigma_P|_u - sigma_P|_M = 15.149`` (:724,
      ``SLACK_G5_DIFF``) — G0's figure recomputed here, both sides
      computed, no literal.

    Not asserted here, by one owner per claim: the ``101.78`` shift
    (:722, V3's figure — node ``test_unit_shift_is_101_78_levels``) and
    ``93.737`` (:723, D4's figure — node
    ``test_coincidence_mass_is_planck_times_the_cell_number``). Both are
    computed as inputs of the difference identity above, which is G5's
    own check. Measured: sigma_P = 7.105160, sigma_P|_u = 108.886088,
    difference 15.148639 against G0's 15.148748, g(sigma_G) = 0.00734800,
    m0 = M coupling 4.53e-39.
    """
    tex = read_manuscript()
    sigma_p_figure = anchor(
        r"\\sigma_P=\\log_\\golden\(\\sqrt2/\\epsz\)=([\d.]+)", tex
    ).group(1)
    sigma_u_figure = anchor(
        r"\$\\sigma_P\$ of item \(iv\) is \$([\d.]+)\$", tex
    ).group(1)
    g_clock_figure = anchor(
        r"g\(\\sigma_G\)=\\tfrac12\\epsz\^2\\golden\^4=([\d.]+)", tex
    ).group(1)
    decade = int(anchor(r"order of \$10\^\{(-\d+)\}\$", tex).group(1))

    # --- the symbolic half (:705-712) ------------------------------------
    sigma, hubble = sp.symbols("sigma H", positive=True)
    delta = sp.symbols("Delta", positive=True)
    phi_s = (1 + sp.sqrt(5)) / 2
    eps0_s = sp.log(phi_s) / (6 * sp.sqrt(3))
    ln_k = lambda s: sp.log(eps0_s) + s * sp.log(phi_s)          # (:706)
    k_s = eps0_s * phi_s ** sigma
    g_s = sp.Rational(1, 2) * k_s ** 2
    lambda_s = 6 * phi_s ** (-sigma)
    d_ln_k = sp.diff(sp.log(k_s), sigma)

    assert sp.simplify(
        ln_k(sigma + 2 * hubble * delta / sp.log(phi_s)) - ln_k(sigma)
        - 2 * hubble * delta
    ) == 0, "Delta ln k is not 2 H Delta"
    assert sp.simplify(sp.diff(sp.log(g_s), sigma) / d_ln_k - 2) == 0, (
        "dg/d ln k is not 2g (eta_N is not 0)"
    )
    assert sp.simplify(sp.diff(sp.log(lambda_s / k_s ** 2), sigma) / d_ln_k + 3) == 0, (
        "d lambda/d ln k is not -3 lambda"
    )
    assert sp.simplify(lambda_s * k_s - 6 * eps0_s) == 0, "Lambda k is not 6 eps0"
    assert sp.simplify((lambda_s / 3) * k_s - 2 * eps0_s) == 0, (
        "H^2 k is not 2 eps0"
    )

    # --- the numeric half (:638-640, :713-716) ---------------------------
    e_ell = _energy_in_ell()
    e_p = MP * CL ** 2
    shift = _log_phi(e_ell / (U_EV * EV))                          # :640
    sigma_p = _log_phi(np.sqrt(2) / EPS0)                           # :713
    sigma_p_u = sigma_p + shift                                    # :714
    sigma_p_m = _log_phi(MP * CL ** 2 / (M_EV * EV))               # :714
    g_clock = 0.5 * EPS0 ** 2 * PHI ** 4                           # :715
    g_m = (M_EV * EV * PHI ** 2 / e_p) ** 2                        # :716
    levels = _scale_normalisation_difference()                     # :643

    assert abs(sigma_p - float(sigma_p_figure)) <= printed_precision(sigma_p_figure)
    assert abs(sigma_p - float(sigma_p_figure)) <= SLACK_G5_SP, (
        f"sigma_P = {sigma_p!r} outside the round's slack {SLACK_G5_SP}"
    )
    assert abs(eps(sigma_p) - np.sqrt(2)) <= SLACK_G5_ROOT2, (
        "k(sigma_P) is not sqrt2"
    )
    assert abs(S(sigma_p) / M_PCF - np.sqrt(2)) <= SLACK_G5_ROOT2, (
        "S(sigma_P)/M_PCF is not sqrt2"
    )
    assert abs(eps(sigma_p) * e_ell / e_p - 1) <= SLACK_G5_UNIT, (
        "eps(sigma_P) E_ell / E_P is not 1"
    )
    assert abs((sigma_p_u - sigma_p_m) - levels) <= SLACK_G5_DIFF, (
        "the two normalisations' level difference left G0's figure"
    )
    assert abs(sigma_p_u - float(sigma_u_figure)) <= printed_precision(sigma_u_figure)
    assert abs(sigma_p_u - float(sigma_u_figure)) <= SLACK_G5_SPU, (
        f"sigma_P read in u = {sigma_p_u!r} outside {SLACK_G5_SPU}"
    )
    assert abs(g_clock - float(g_clock_figure)) <= printed_precision(g_clock_figure)
    assert abs(g_clock - float(g_clock_figure)) <= SLACK_G5_GG, (
        f"g(sigma_G) = {g_clock!r} outside {SLACK_G5_GG}"
    )
    assert 10.0 ** decade <= g_m < 10.0 ** (decade + 1), (
        f"g(sigma_G) in the m0 = M normalisation is {g_m!r}, outside the "
        f"printed decade 10^{decade}"
    )


def test_gaussian_weight_unfolds_by_poisson_summation():
    """G6 (script :726-743): the Gaussian weight, its Poisson unfolding, L_0.

    Style A on the four figures main.tex:869-870 prints inside the proof
    of the imported statement (``0.301``, ``0.632``, ``1.112``, ``0.874``)
    — each asserts at its printed precision (1e-3) and at the round's
    declared ``SLACK_G6_WH`` (:742, the same 1e-3 on all four) — and
    style B on the rest:

    * the exact half (:728-732): ``c_b/24pi = ell/16 pi G`` gives
      ``G = 1/2`` for ``c_b = 3``, equal to the ring's ``A/4S``; and
      ``2 pi sqrt(c_b L_0/6) = pi phi^sigma`` solves to
      ``L_0 = phi^(2 sigma)/2`` — the figure main.tex:1362 states in the
      corollary's proof, asserted symbolically there (no decimal to parse);
    * the Poisson unfolding (:733-738): at ``t = N L^2/4 pi`` the theta
      sum equals ``L/sqrt(4 pi t)`` times the dual sum, and the first
      term is ``e^{-pi/N}``, at ``N in {1, phi^2, phi^4}``, with the
      round's declared ``SLACK_G6_POISSON`` and ``SLACK_G6_POISSON_EXP``
      (:737);
    * the ordering the round's check ends with (:743):
      ``w(1) < 1/2 < w(2)`` and ``H(2) < 1 < H(1)`` — exact.

    Measured: w = 0.301200, 0.632325; H = 1.111786, 0.874032; the
    Poisson residual is 0.0 and 2.2e-16.
    """
    tex = read_manuscript()
    w1_f, w2_f, h1_f, h2_f = anchor(
        r"is \$([\d.]+)\$ at\s+\$n=1\$ and \$([\d.]+)\$ at \$n=2\$, "
        r"and \$[^$]*\$ is \$([\d.]+)\$ and \$([\d.]+)\$",
        tex,
    ).groups()

    # --- the exact half (:727-732) ---------------------------------------
    c_b, level = 3, sp.symbols("sigma", real=True)
    big_g = sp.symbols("G", positive=True)
    l_0 = sp.symbols("L_0", positive=True)
    phi_s = (1 + sp.sqrt(5)) / 2

    assert sp.Rational(c_b, 1) * sp.Rational(1, 6) / (4 * sp.pi) == sp.Rational(
        c_b, 24
    ) / sp.pi, "c_b/6/(4 pi) is not c_b/24 pi"
    solved = sp.solve(
        sp.Eq(sp.Rational(c_b, 24) / sp.pi, 1 / (16 * sp.pi * big_g)), big_g
    )
    assert solved and sp.simplify(solved[0] - sp.Rational(1, 2)) == 0, (
        "c_b/24 pi = ell/16 pi G does not give G = 1/2"
    )
    l0_solutions = sp.solve(
        sp.Eq(2 * sp.pi * sp.sqrt(c_b * l_0 / 6), sp.pi * phi_s ** level), l_0
    )
    assert len(l0_solutions) == 1 and sp.simplify(
        l0_solutions[0] - phi_s ** (2 * level) / 2
    ) == 0, "2 pi sqrt(3 L_0/6) = pi phi^sigma does not give L_0 = phi^(2 sigma)/2"
    assert sp.simplify(
        2 * sp.pi * phi_s ** level / (4 * sp.pi * phi_s ** level)
        - sp.Rational(1, 2)
    ) == 0, "the ring's A/4S is not 1/2"

    # --- the Poisson unfolding (:733-738) ---------------------------------
    terms = np.arange(-400, 401)                                    # :733
    for n in (1.0, PHI ** 2, PHI ** 4):
        t = n / (4 * np.pi)                                         # L = 1 (:735)
        theta = np.sum(np.exp(-t * (2 * np.pi * terms) ** 2))
        dual = 1 / np.sqrt(4 * np.pi * t) * np.sum(
            np.exp(-terms ** 2 / (4 * t))
        )
        assert abs(theta / dual - 1) <= SLACK_G6_POISSON, (
            f"the theta sum at N = {n!r} missed its dual by {theta / dual - 1!r}"
        )
        assert abs(np.exp(-1 / (4 * t)) - np.exp(-np.pi / n)) <= (
            SLACK_G6_POISSON_EXP
        ), f"the first unfolding term at N = {n!r} is not e^(-pi/N)"

    # --- the figures of main.tex:869-870 (:739, :742-743) -----------------
    weight = lambda n: np.exp(-np.pi * PHI ** (-2 * n))
    horizon = lambda n: np.sqrt(2) * PHI ** (-n / 2)
    for computed, figure in (
        (weight(1), w1_f),
        (weight(2), w2_f),
        (horizon(1), h1_f),
        (horizon(2), h2_f),
    ):
        assert abs(computed - float(figure)) <= printed_precision(figure), (
            f"{computed!r} misses the printed {figure}"
        )
        assert abs(computed - float(figure)) <= SLACK_G6_WH, (
            f"{computed!r} outside the round's slack {SLACK_G6_WH}"
        )
    assert weight(1) < 0.5 < weight(2), "the Gaussian weight does not straddle 1/2"
    assert horizon(2) < 1 < horizon(1), "H(n) does not straddle 1"


def test_de_sitter_isometries_are_transitive_on_null_directions():
    """G7 (script :745-746, class L): the little group and its null directions.

    The script registers G7 as literature ([Jac95, BW76]) with no check of
    its own, so nothing here re-derives the citation: what runs is the
    group-theoretic content of the sentence the manuscript cites at
    main.tex:1277 — the isometries of de Sitter act transitively on its
    points and, by the stabiliser SO(1,3) of a point, on that point's null
    directions. Style B (no figure); with no declared slack either, the
    assertions use numpy's own defaults and ``np.linalg.matrix_rank``'s —
    the no-literal form the plan admits (PG4), never a typed tolerance.

    Four checks, on the metric ``diag(-1,1,1,1,1)`` and its ten
    generators ``M_AB`` (:745):

    1. the infinitesimal stabiliser of the point ``(0,0,0,0,1)`` — the
       generators ``g`` with ``g p = 0`` — is exactly six of the ten, the
       ones that leave the last coordinate alone: dimension
       ``10 - 4 = 6``, the dimension of SO(1,3);
    2. those six **close** under the Lie bracket (rank of the six plus
       all thirty commutators is still 6) while adding the commutator of
       ``M_01`` with ``M_04`` raises it to 7 — a subalgebra of dimension
       6, not a proper subset of one;
    3. the orbit tangent ``{g q}`` spans all four dimensions of the
       hyperboloid at each of four points of it (``q.q = 1``, exact
       binary coordinates), i.e. the action is locally transitive at every
       one of them;
    4. the six act on the tangent space at the point as the Lorentz
       group of ``diag(-1,1,1,1)`` and carry any future-null direction
       there to any other: a Rodrigues rotation built from the two
       directions is such an element (it fixes the point, maps one null
       vector onto the other, and preserves the norm), checked for the
       six ordered pairs of three fixed directions.

    The past cone is the second component of the same statement: the
    proper orthochronous group preserves each component, so transitivity
    is asserted within the future one, which is the horizon sense of the
    sentence. Measured: stabiliser 6, ranks 6 / 6 / 7, orbit rank 4 at
    all four points, all six pairs exact to 1e-16.
    """
    eta = np.diag([-1.0, 1.0, 1.0, 1.0, 1.0])

    def generator(a, b):
        """The Lie algebra element M_AB of SO(1,4) (:745)."""
        matrix = np.zeros((5, 5))
        matrix[a, b] = eta[a, a]
        matrix[b, a] = -eta[b, b]
        return matrix

    pairs = [(a, b) for a in range(5) for b in range(a + 1, 5)]
    generators = [generator(a, b) for a, b in pairs]
    point = np.array([0.0, 0.0, 0.0, 0.0, 1.0])

    # 1. the little group of the point: six of the ten (:746)
    stabiliser = [g for g in generators if not np.count_nonzero(g @ point)]
    assert len(stabiliser) == 6, (
        f"the stabiliser of a point has dimension {len(stabiliser)}, not 6"
    )

    # 2. the six close under the Lie bracket; a seventh direction leaves
    def rank(matrices):
        return np.linalg.matrix_rank(np.array([m.ravel() for m in matrices]))

    brackets = [a @ b - b @ a for a in stabiliser for b in stabiliser]
    assert rank(stabiliser) == 6, "the six generators are not independent"
    assert rank(stabiliser + brackets) == 6, "the six do not close on themselves"
    leaving = generator(0, 1) @ generator(0, 4) - generator(0, 4) @ generator(0, 1)
    assert rank(stabiliser + [leaving]) == 7, (
        "a generator outside the little group stayed inside its span"
    )

    # 3. the orbit tangent is the whole tangent space at four points
    for target in (
        np.array([0.0, 0, 0, 0, 1]),
        np.array([0.0, 1, 0, 0, 0]),
        np.array([2.0, 2, 1, 0, 0]),
        np.array([1.0, 1, 0, 0, 1]),
    ):
        assert np.isclose(-target[0] ** 2 + target[1:] @ target[1:], 1.0), (
            f"{target} is not on the de Sitter hyperboloid"
        )
        orbit = np.array([g @ target for g in generators])
        assert np.linalg.matrix_rank(orbit) == 4, (
            f"the orbit at {target} does not span the hyperboloid"
        )

    # 4. transitivity on the future-null directions at the point
    directions = [
        np.array([0.0, 0.0, 1.0]),
        np.array([1.0, 0.0, 0.0]),
        np.array([1.0 / 3, 2.0 / 3, 2.0 / 3]),
    ]

    def rotation_between(first, second):
        """Rodrigues rotation of R^3 carrying ``first`` onto ``second``."""
        axis = np.cross(first, second)
        sine = np.linalg.norm(axis)
        cosine = float(np.dot(first, second))
        cross = np.array(
            [
                [0.0, -axis[2], axis[1]],
                [axis[2], 0.0, -axis[0]],
                [-axis[1], axis[0], 0.0],
            ]
        ) / sine
        return np.eye(3) + cross * sine + cross @ cross * (1 - cosine)

    for i, first in enumerate(directions):
        for j, second in enumerate(directions):
            if i == j:
                continue
            element = np.eye(5)
            element[1:4, 1:4] = rotation_between(first, second)
            before = np.array([1.0, *first, 0.0])
            after = np.array([1.0, *second, 0.0])
            assert np.allclose(element @ point, point), (
                "the rotation is not in the little group of the point"
            )
            assert np.allclose(element @ before, after), (
                f"the little group did not carry {first} onto {second}"
            )
            assert np.isclose(-after[0] ** 2 + after[1:] @ after[1:], 0.0), (
                "the image direction is not null"
            )
