"""pytest configuration for the suite of the manuscript.

One hook, and it exists for the ``section`` contract test: collection
stashes every collected item on the config, so
``tests/test_contract.py`` can check the manuscript's ``\\testref{...}``
anchors against the real suite without a second collection run
(pattern: ``06-law-instrument/tests/conftest.py``, which documents its
own origin in ``05-kkgt``).

Nothing else lives here. The shared numbers and the readers live in
the importable package ``tests/src/spclock`` (``pythonpath`` is
declared in ``pyproject.toml``), and no helper there asserts or prints.
"""
from __future__ import annotations


def pytest_collection_modifyitems(config, items):
    """Stash the collected items for the contract test.

    Collection is complete before any test runs, so no ordering is
    needed; the attribute is read through ``request.config``.

    The list is COPIED: pytest filters ``items`` in place when ``-m`` or
    ``-k`` deselects, and the contract must see the whole collection — a
    citation to the ``slow`` test has to resolve while ``pnpm run
    validate`` runs the suite with ``-m 'not slow'`` (probe: the live
    object holds 2 of 3 items under that filter, the copy holds 3).
    """
    config._spclock_items = list(items)
