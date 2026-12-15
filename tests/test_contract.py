r"""Contract between the suite, the manuscript and the repository layout.

This is the ``section`` marker of ``pyproject.toml`` — "contract test of
the suite's structure (testref resolution, no-import)" — and it pins the
rules that are true of the repository today and re-checked on every run:

1. **Every ``\testref{...}`` of ``main.tex`` names a collected test.**
   The manuscript carries no testref yet (zero occurrences), so the
   check passes vacuously today and becomes real the moment wave 3
   cites its tests; a citation is the tail of a pytest node id (a bare
   test name, or the name with its ``[param]``), resolved against the
   items stashed by the collection hook of ``tests/conftest.py`` —
   the argument is written with ``\_`` in the tex so the macro can allow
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

Owed and NOT asserted here (reported by the foundation wave): rule 5 of
plan §1.3, ``test_the_manuscript_does_not_name_the_script``, whose guard
``penrose\\?[_ ]?torre`` MATCHES ``main.tex`` today — the §repro line
``\code{penrose\_torre\_demostraciones.py}`` is exactly the entry point
it pins, at line 624 (the plan's own cross-check: one lowercase
``penrose`` hit). The test cannot be green until plan §4.1 removes that
line, which wave 3 does while owning both ``main.tex`` and this file
and landing the pair in one pass. Wave 0 must be committed green before
any worker runs, and ``pnpm run validate`` executes this suite through
``verify:py``, so the guard lands with the edit it guards rather than
red for three waves.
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
PINNED_TESTREFS: frozenset[str] = frozenset()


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
