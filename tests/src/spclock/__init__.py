"""The ``spclock`` support package of the suite (import root: ``tests/src``,
declared by ``pythonpath`` in ``pyproject.toml``).

``spclock.constants`` holds the neutral shared numbers, the four seeds
and the two admissible tolerance names; ``spclock.harness`` the readers
and the pure helpers. Neither asserts and neither prints — the claim
tests own the assertions. Re-exports here are of constants only: the
helpers are imported from ``spclock.harness`` by the test that needs
them.
"""
from __future__ import annotations

from spclock.constants import (
    CL,
    CST_CLOCK,
    EPS0,
    EV,
    GN,
    HBAR,
    KB,
    LP,
    M_EV,
    M_PCF,
    MLUMP_SILICA,
    MP,
    PHI,
    S_SAT,
    SEED_I4B,
    SEED_PG1,
    SEED_U,
    SEED_V1,
    SHIFT_LEVELS,
    SIGMA_OBS,
    U_EV,
)

__all__ = [
    "CL",
    "CST_CLOCK",
    "EPS0",
    "EV",
    "GN",
    "HBAR",
    "KB",
    "LP",
    "M_EV",
    "M_PCF",
    "MLUMP_SILICA",
    "MP",
    "PHI",
    "S_SAT",
    "SEED_I4B",
    "SEED_PG1",
    "SEED_U",
    "SEED_V1",
    "SHIFT_LEVELS",
    "SIGMA_OBS",
    "U_EV",
]
