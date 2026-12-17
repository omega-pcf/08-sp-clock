r"""Contract between the suite, the manuscript and the repository layout.

This is the ``section`` marker of ``pyproject.toml`` — "contract test of
the suite's structure (testref resolution, no-import)" — and it pins the
rules that are true of the repository today and re-checked on every run:

1. **Every ``\testref{...}`` of ``main.tex`` names a collected test.**
   The manuscript carries 10 citations over 8 distinct ids today (wave
   W6 — the G0-G7 results of the 2026-12-16 provenance, the only claims
   the landed body cites by id); the 52 ids the previous body carried
   stay pinned here until wave W7 re-cites them while it migrates the
   incoming tier marks (MRG-002 §4), which is why
   ``test_testref_set_is_pinned`` is red through W1-W6 by design.
   A citation is the tail of a pytest node id (a bare
   test name, or the name with its ``[param]``), resolved against the
   items stashed by the collection hook of ``tests/conftest.py`` — the
   argument is written with ``\_`` in the tex so the macro can allow
   line breaks, so the escapes are undone before the lookup.
2. **The testref set is pinned.** Exact set equality against the pinned
   set below: empty during waves 0-2 (vacuous by design), filled by the
   manuscript worker in wave 3 together with the tex insertions — one
   change, both files, one pass. A citation that appears in the tex
   without a line here (or a line here the tex dropped) fails.
3. **No test module imports the delivered script, and no loaded module
   is it.** An AST sweep of every ``.py`` under ``tests/`` and
   ``scripts/`` for an import of ``penrose_torre_demostraciones``
   (including ``importlib.import_module("...")`` and ``__import__``
   behind a string), plus a ``sys.modules`` check at run time: the AST
   sees what the source says, the module sweep sees what the run
   actually loaded, which is how a bare-name import behind a ``sys.path``
   hack is caught. The claim tests copy the round's *formulas* into
   ``spclock.harness`` and assert values; they never load its code
   (reconciliation rule 2).
4. **No numbered ``section~N`` citation** — the old contract the family
   replaced by ``\testref``, absent from this manuscript (zero hits).
5. **The manuscript never names the delivered script.** The guard
   ``penrose\\?[_ ]?torre`` matches the entry point's own name in any
   of its tex spellings (``penrose_torre``, ``penrose\_torre``,
   ``penrose torre``); plan §4.1 removed the §repro line that carried
   it, so the rule is green from wave 3 on — a regression that
   reintroduces the filename fails here instead of passing as prose.

The contract is read against the WHOLE collection: ``tests/conftest.py``
stashes a copy of the collected items, so a citation to the ``slow``
test resolves while ``pnpm run validate`` runs ``-m 'not slow'``. A run
targeting ``tests/test_contract.py`` alone collects only this file's
items and cannot resolve 52 citations — the cheap form of the gate is
``uv run pytest tests/ -q -m section`` (collection over ``tests/``,
only the contract's own tests executed).
"""
from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

import pytest

from spclock.harness import REPO_ROOT, read_manuscript

pytestmark = pytest.mark.section

TESTS_DIR = REPO_ROOT / "tests"
SCRIPTS_DIR = REPO_ROOT / "scripts"
SCRIPT = "penrose_torre_demostraciones"
SCRIPT_PATH = (REPO_ROOT / f"{SCRIPT}.py").resolve()

# The exact set of tests main.tex refers to (the argument of a
# ``\testref{...}``, ``\_`` undone). Empty while the manuscript carries
# no testref — vacuous by design during waves 0-2; the manuscript worker
# fills it in wave 3 together with the tex insertions, taking the node
# ids from ``uv run pytest --collect-only -q`` and never from a plan,
# a docstring or a report row.
PINNED_TESTREFS: frozenset[str] = frozenset(
    {
        "test_accelerated_observer_temperatures_and_shift",
        "test_accelerated_orbit_is_the_boost_orbit_of_the_patch",
        "test_bit_mass_is_the_constituent_mass",
        "test_bridge_carries_the_clock_ratio_from_sigma_639",
        "test_bridge_ratio_in_bits_is_the_entropy_sum",
        "test_bridge_ratio_is_a_cocycle_and_round_trip",
        "test_bulk_below_a_level_fits_the_area_count",
        "test_clausius_relation_holds_to_first_order",
        "test_clock_level_energy_equals_shifted_epsilon",
        "test_clock_reading_difference_is_g2_tau3_over_6c2",
        "test_coincidence_mass_is_planck_times_the_cell_number",
        "test_colour_gap_over_temperature_is_level_independent",
        "test_couplings_run_and_the_planck_level_reads_one",
        "test_delta_s_bits_match_the_shifted_level",
        "test_de_sitter_isometries_are_transitive_on_null_directions",
        "test_earth_energy_agrees_across_four_routes",
        "test_energy_equals_the_temperature_variance_form",
        "test_energy_is_quadratic_at_small_displacement",
        "test_field_quadrature_matches_the_closed_form",
        "test_fisher_information_of_two_branches_is_4p1_minus_p",
        "test_fisher_maximum_is_one_at_equal_weights",
        "test_gap_ratio_equals_two_pi_squared_over_root_mpcf",
        "test_gaussian_weight_unfolds_by_poisson_summation",
        "test_golden_partition_gives_the_record_to_the_larger",
        "test_half_cell_threshold_is_pi_over_two_bits",
        "test_half_the_environment_records_at_tau_d",
        "test_horizon_saturates_the_area_law_at_planck_over_2sqrt2",
        "test_interval_is_rindler_and_two_point_is_periodic",
        "test_kiely_fisher_is_four_times_distinguishability",
        "test_minkowski_time_limit_is_the_penrose_phase",
        "test_modular_temperature_is_the_rindler_acceleration",
        "test_monte_carlo_energy_matches_the_closed_form",
        "test_mutual_pair_ratio_matches_phi_power_d_over_2",
        "test_newton_potential_wave_solves_the_drifting_equation",
        "test_newtonian_hamiltonian_separates_the_centre_of_mass",
        "test_orthogonalisation_time_is_pi_hbar_over_gap",
        "test_page_condition_is_the_half_threshold",
        "test_page_entropy_matches_the_exact_formula",
        "test_patch_and_throat_constants_agree_only_in_four_dimensions",
        "test_phase_terms_are_dilation_and_height_shift",
        "test_redundancy_is_floor_of_2t2_over_tau_d2",
        "test_relative_dilation_phase_is_the_clock_term",
        "test_rubidium_phase_is_not_a_record",
        "test_scale_operator_normalisations_differ_by_15_15_levels",
        "test_separated_branches_energy_is_three_fifths_tr_sbh",
        "test_size_level_energy_is_three_fifths_tgh_s",
        "test_smaller_mode_reaches_maximal_mixedness",
        "test_spin_star_tau_matches_tau_d_over_root_2f",
        "test_static_observers_share_the_time_slicing",
        "test_temperature_per_bit_is_6818_kev",
        "test_the_two_mass_accounts_agree_at_one_mass",
        "test_the_two_temperatures_of_the_tower_differ",
        "test_thermal_photon_times_match_table_records",
        "test_thin_shell_energy_is_the_israel_jump",
        "test_throat_has_constant_curvature_and_finite_affine_reach",
        "test_throat_metric_satisfies_the_einstein_condition",
        "test_time_dilation_times_match_table_records",
        "test_time_translation_keeps_the_static_radius",
        "test_unit_shift_is_101_78_levels",
        "test_weak_field_ricci_is_the_laplacian",
    }
)


def _cited() -> set[str]:
    r"""Every ``\testref{...}`` of main.tex with the ``\_`` escapes undone."""
    return {
        argument.replace(r"\_", "_")
        for argument in re.findall(r"\\testref\{([^{}]*)\}", read_manuscript())
    }


def test_every_testref_of_the_manuscript_names_a_collected_test(request):
    r"""Every ``\testref{...}`` of main.tex names a test that exists.

    Vacuous while the manuscript carries no testref (it does not: zero
    occurrences); real from the moment wave 3 cites its tests, when a
    rephrased, renamed or dropped anchor fails here instead of silently
    pointing nowhere.
    """
    items = getattr(request.config, "_spclock_items", None)
    assert items is not None, "the collection hook of tests/conftest.py did not run"
    tails = {item.nodeid.rsplit("::", 1)[-1] for item in items}
    bare_names = {tail.split("[", 1)[0] for tail in tails}
    missing = [
        citation
        for citation in sorted(_cited())
        if citation not in tails and citation.split("[", 1)[0] not in bare_names
    ]
    assert not missing, f"main.tex cites tests that do not exist: {missing}"


def test_testref_set_is_pinned():
    """The exact set of tests the manuscript refers to.

    A change here means main.tex moved a citation: check that the new
    test really verifies the number next to it before editing this set.
    """
    assert _cited() == set(PINNED_TESTREFS), (
        "the testref set of main.tex drifted from PINNED_TESTREFS: "
        f"only in tex: {sorted(_cited() - set(PINNED_TESTREFS))}; "
        f"only pinned: {sorted(set(PINNED_TESTREFS) - _cited())}"
    )


def _import_violations(path: Path) -> list[str]:
    """Every import of ``path`` that reaches the delivered script."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    bad: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".", 1)[0] == SCRIPT:
                    bad.append(f"import {alias.name}")
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            if (node.module or "").split(".", 1)[0] == SCRIPT:
                bad.append(f"from {node.module} import ...")
        elif isinstance(node, ast.Call):
            func = node.func
            name = (
                func.id
                if isinstance(func, ast.Name)
                else func.attr
                if isinstance(func, ast.Attribute)
                else None
            )
            if name in ("__import__", "import_module") and node.args:
                first = node.args[0]
                if isinstance(first, ast.Constant) and isinstance(first.value, str):
                    if first.value.split(".", 1)[0] == SCRIPT:
                        bad.append(f"{name}({first.value!r})")
    return bad


def test_no_test_module_imports_the_script():
    """AST sweep of tests/ and scripts/: zero imports of the script."""
    violations: dict[str, list[str]] = {}
    for root in (TESTS_DIR, SCRIPTS_DIR):
        for path in sorted(root.rglob("*.py")):
            if "__pycache__" in path.parts:
                continue
            found = _import_violations(path)
            if found:
                violations[str(path.relative_to(REPO_ROOT))] = found
    assert not violations, violations


def test_no_loaded_module_is_the_script():
    """sys.modules sweep: the run loaded nothing of the script.

    The AST sweep sees what the source says; this sees what the run did,
    which is how a bare-name import behind a path hack is caught.
    """
    loaded: dict[str, str] = {}
    for name, module in list(sys.modules.items()):
        if name.split(".", 1)[0] == SCRIPT:
            loaded[name] = "module name"
            continue
        filename = getattr(module, "__file__", None)
        if not filename or not isinstance(filename, str):
            continue  # namespace packages carry no __file__; they are not the script
        if Path(filename).resolve() == SCRIPT_PATH:
            loaded[name] = filename
    assert not loaded, loaded


def test_no_section_number_citation():
    """The old contract is gone: no ``section~N`` citation is left."""
    assert not re.search(r"section~\d", read_manuscript()), (
        "main.tex cites a numbered section; the suite's contract is \\testref"
    )


def test_the_manuscript_does_not_name_the_script():
    r"""main.tex never names the delivered script (plan §1.3 rule 5).

    The guard matches the entry point's own name in any of its tex
    spellings — ``penrose_torre``, ``penrose\_torre``, ``penrose
    torre`` — and nothing else: the manuscript legitimately carries the
    word ``penrose`` inside a test id (``..._penrose_phase``), which
    this pattern does not touch. Wave 3 rewrote §repro so the paper
    cites its tests instead of the script; a regression that puts the
    filename back fails here.
    """
    hits = re.findall(r"penrose\\?[_ ]?torre", read_manuscript())
    assert not hits, f"main.tex names the delivered script: {hits}"
