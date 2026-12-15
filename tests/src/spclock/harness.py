r"""Pure helpers of the claim tests (no asserts, no prints).

What lives here:

* ``REPO_ROOT`` / ``MAIN_TEX`` — where the manuscript is;
* ``read_manuscript()`` — the text of ``main.tex``, the only manuscript
  the suite anchors on;
* ``S`` / ``eps`` / ``tau`` — the tower of the round
  (``S(σ) = π φ^σ``, ``ε(σ) = ε₀ φ^σ``, ``τ(σ) = M_PCF φ^(−σ)``,
  script lines 68-70);
* ``EG_sphere`` / ``zlev`` — the closed-form gravitational energy of a
  displaced uniform sphere (lines 82-87) and the level of a radius by
  the area law (lines 90-92);
* ``printed_precision`` — the default tolerance of the suite: the
  width of the last digit the manuscript prints (``docs/style-guide.md``
  §13.3, defect D7), read off the printed string instead of typed at a
  site;
* ``table_rows(label)`` / ``row(label, key)`` — the rows of the table
  that carries ``\label{...}`` (``tab:records``), cells kept as raw
  TeX: each test regexes the figure it needs out of the cell.

No helper here asserts or prints — a malformed input raises
``ValueError`` and the caller decides (defect D2) — and every import is
at module level. Nothing under ``tests/`` imports the delivered script:
these are the round's *formulas*, copied as neutral mathematics.
"""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np

from spclock.constants import EPS0, M_PCF, PHI

REPO_ROOT = Path(__file__).resolve().parents[3]
MAIN_TEX = REPO_ROOT / "main.tex"


def read_manuscript() -> str:
    """The text of main.tex, the one manuscript the suite anchors on."""
    return MAIN_TEX.read_text(encoding="utf-8")


# --- The tower (script lines 68-70) ------------------------------------------

def S(sigma):
    """Entropy of the level ``sigma``: S(σ) = π φ^σ (:68)."""
    return np.pi * PHI ** sigma


def eps(sigma):
    """Energy of the level ``sigma``: ε(σ) = ε₀ φ^σ (:69)."""
    return EPS0 * PHI ** sigma


def tau(sigma):
    """Lifetime of the level ``sigma``: τ(σ) = M_PCF φ^(−σ) (:70)."""
    return M_PCF * PHI ** (-sigma)


# --- The round's neutral formulas --------------------------------------------

def EG_sphere(lam, G=1.0, m=1.0, R=1.0):
    """E_G of a uniform sphere displaced by d = 2R·lam (closed form).

    The formula of the round (script lines 82-87): a single expression
    for both regimes, the inner polynomial for lam ≤ 1 and the
    separated-branches outer form beyond it.
    """
    lam = np.asarray(lam, float)
    inner = 2 * lam ** 2 - 1.5 * lam ** 3 + 0.2 * lam ** 5
    outer = 1.2 - 0.5 / np.maximum(lam, 1e-300)
    return G * m ** 2 / R * np.where(lam <= 1, inner, outer)


def zlev(z):
    """Level of a radius z (in ℓ) by the area law 2π z² = π φ^σ (:90-92)."""
    return np.log(2 * z * z) / np.log(PHI)


# --- The default tolerance (defect D7) ---------------------------------------

_PLAIN_FIGURE = re.compile(r"^([+-]?)(\d+)(?:\.(\d+))?$")
_TEX_SCIENCE = re.compile(r"^([+-]?)(\d+)(?:\.(\d+))?\\times10\^\{(-?\d+)\}$")
_PY_SCIENCE = re.compile(r"^([+-]?)(\d+)(?:\.(\d+))?[eE]([+-]?\d+)$")


def printed_precision(figure: str) -> float:
    """Width of the last digit the manuscript prints in ``figure``.

    The suite's default tolerance: a test asserts its figure at the
    precision ``main.tex`` prints it, so the tolerance comes from the
    printed string and never from a literal typed at the site
    (``docs/style-guide.md`` §13.3, defect D7). Accepts a plain decimal
    (``67.846`` → 1e-3, ``40`` → 1), the TeX scientific form
    (``1.62\times10^{26}`` → 1e24) and the Python scientific form
    (``2.1e-20`` → 1e-22): in every case the width of the last printed
    digit. A figure the manuscript prints as an exact integer has width
    1 — a test that means exactness asserts equality instead.

    Raises ``ValueError`` on anything else; never asserts, never prints.
    """
    text = figure.strip().replace(" ", "")
    match = _PLAIN_FIGURE.match(text)
    if match is not None:
        decimals = len(match.group(3) or "")
        return 10.0 ** (-decimals)
    match = _TEX_SCIENCE.match(text) or _PY_SCIENCE.match(text)
    if match is not None:
        decimals = len(match.group(3) or "")
        exponent = int(match.group(4))
        return 10.0 ** (exponent - decimals)
    raise ValueError(f"not a printed figure: {figure!r}")


# --- The tables of the manuscript --------------------------------------------

_TABLE_ENVIRONMENTS = ("table", "tabular", "longtable")


def _table_body(tex: str, label: str) -> str | None:
    """Source of the environment that carries ``\\label{label}``.

    ``tab:records`` puts the label in the caption of a ``table`` whose
    body opens after it; an environment that puts it inside the
    ``longtable`` itself resolves the same way. Returns ``None`` when
    the label is not in the manuscript (the caller asserts).
    """
    at = tex.find(r"\label{%s}" % label)
    if at < 0:
        return None
    opened = [
        (match.start(), match.group(1))
        for match in re.finditer(
            r"\\begin\{(%s)\}" % "|".join(_TABLE_ENVIRONMENTS), tex[:at]
        )
    ]
    if not opened:
        return None
    start, environment = opened[-1]
    if environment == "table":
        close = tex.find(r"\end{table}", at)
        window = tex[at:] if close < 0 else tex[at:close]
        after = re.search(r"\\begin\{(tabular|longtable)\}", window)
        if after is not None:
            start, environment = at + after.start(), after.group(1)
        else:  # caption written after the body: look inside the float
            before = re.search(r"\\begin\{(tabular|longtable)\}", tex[start:at])
            if before is None:
                return None
            start, environment = start + before.start(), before.group(1)
    end = tex.find(r"\end{%s}" % environment, start)
    if end < 0:
        return None
    return tex[start:end]


def table_rows(label: str) -> list[list[str]]:
    r"""Rows of the table that carries ``\label{label}``.

    A row is one physical line of the body that contains a cell
    separator and ends at its ``\\`` terminator (main.tex writes one row
    per line), split on ``&``; the cells keep their raw TeX —
    ``$\mu$``, ``6.4e-12`` and all — because each test regexes the
    figure it needs out of the cell. Rule lines (``\toprule``,
    ``\midrule`` …) and ``\multicolumn`` group headers carry no ``&``
    and are dropped; header rows are kept, the tests filter them. An
    unknown label returns an empty list — the caller asserts.
    """
    body = _table_body(read_manuscript(), label)
    if body is None:
        return []
    rows: list[list[str]] = []
    for line in body.splitlines():
        if "&" not in line:
            continue
        head = line.split(r"\\", 1)[0].strip()
        if head:
            rows.append([cell.strip() for cell in head.split("&")])
    return rows


def row(label: str, key: str) -> list[str] | None:
    """Cells of the first row of table ``label`` whose first cell matches
    the regex ``key``; ``None`` when no row matches (the caller asserts).
    """
    for cells in table_rows(label):
        if cells and re.search(key, cells[0]):
            return cells
    return None


def anchor(pattern: str, text: str) -> re.Match[str]:
    """The match of the figure ``pattern`` in ``text``.

    Raises ``ValueError`` when the manuscript no longer prints the
    anchor: a parse failure means the sentence moved (reconciliation
    rule 5) and the wave that edited it updates the pattern — never the
    assertion. Never asserts, never prints.
    """
    match = re.search(pattern, text)
    if match is None:
        raise ValueError(f"main.tex no longer prints the anchor: {pattern!r}")
    return match


def figure_value(figure: str) -> float:
    """Numeric value of a printed figure, plain (``93.737``) or TeX
    scientific (``6.7\\times10^{10}``). Raises ``ValueError`` on
    anything else; never asserts, never prints.
    """
    mantissa, _, exponent = figure.partition(r"\times10^{")
    if not exponent:
        return float(figure)
    return float(mantissa) * 10.0 ** int(exponent.rstrip("}"))
