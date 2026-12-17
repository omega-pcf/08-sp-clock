# Tests for the manuscript (package `spclock`)

The verification suite of this repository: the numerical and symbolic
checks the manuscript cites, ported from the delivered script into
pytest modules that assert **values** (never stdout, never a prose
sentence) and anchor their figures on `main.tex`. No test imports the
script — the round's formulas live once in `spclock.harness`, each test
owns its computation, and `tests/test_contract.py` enforces that on
every run.

Status: **complete through wave W7, closed by W8** — foundation, the 14
claim modules, the contract's five rules, the G0-G7 port of the 2026-12-16
provenance (MRG-002 §4 W6) and the witness migration (§4 W7) are
landed: **78 tests** (72 claim tests + 6 contract), of which **2 are
marked `slow`** (the I.4a quadrature loop and the C3 thin shell); the
fast subset is 76. The delivered script was retired with the port
(`git rm` in the closing commit) and stays out of the tree by the
operator's Q4 ruling — its G results are re-implemented in
`test_g_gravity.py` from the formulas, never imported; the manuscript
never names it. The three contract tests that were red **on purpose**
through waves W1–W6 — `test_testref_set_is_pinned` (the 52 pins the
provenance's body dropped), `test_the_manuscript_does_not_name_the_script`
and the V2 anchor that the rewrite moved (C2/C6) — went green with W7
(`c5f22a5`), which re-anchored the 52 pins, removed the script's name
from the manuscript and re-entered the `V2` pin at `main.tex:1436`.
Measured at the W8 close: `uv run pytest tests/ -q` = **78 passed,
0 failed**.

## The one command

```bash
pnpm run test        # = uv run pytest tests/ -q        (the whole suite)
pnpm run verify:py   # = uv run pytest tests/ -q -m 'not slow'   (the gate `verify` and `validate` run)
```

`package.json` keys, verbatim: `"test": "uv run pytest tests/ -q"` and
`"verify:py": "uv run pytest tests/ -q -m 'not slow'"`; `verify` is
`type-check && test:build && verify:py`, and `validate` already ends in
`verify`, so both gates carry the suite with no further edit.

## Layout

```
tests/
├── README.md                     # this file: the command, the module→site table,
│                                 #   the registered ids, the counts from a run
├── conftest.py                   # one hook: stash the collected items on the config
│                                 #   for the contract test (pattern: 06-law-instrument)
├── src/spclock/
│   ├── __init__.py               # re-exports of constants only
│   ├── constants.py              # neutral numbers, the four seeds, the shared
│                                 #   figures, and the two admissible tolerances
│                                 #   (printed precision + the round's declared
│                                 #   slacks, each cited by script line)
│   └── harness.py                # REPO_ROOT, MAIN_TEX, read_manuscript(), S/eps/tau,
│                                 #   EG_sphere, zlev, printed_precision,
│                                 #   table_rows()/row() — no asserts, no prints
├── test_contract.py              # marker `section`: \testref resolution, pinned set,
│                                 #   AST + sys.modules no-import of the script,
│                                 #   no numbered section~N citation
│   ── claim modules (waves 1-2) ──
├── test_background_slides.py     # I.1a I.1b I.1c I.2 I.3(×2) I.6
├── test_energy_two_forms.py      # I.4a(×3) I.4b                     [slow]
├── test_tower_laws.py            # R1.1 … R1.6
├── test_two_level_lump.py        # R2.1 R2.2
├── test_bridge_clocks.py         # R3.1 … R3.5, B1   (R3.6 registered → row below)
├── test_half_cell.py             # R6.1 R6.2 R6.3 R6.4 D2
├── test_record_rates.py          # R5.1 R5.2 R8.1 N1 D3 (C4, R8.2 registered)
├── test_decoherence_and_units.py # C2 C3 V1 V2 V3 V3b                [C3 slow]
├── test_fisher_redundancy.py     # U1 … U5
├── test_page_entropy.py          # PG1 … PG5
├── test_mass_accounts.py         # D1 D4 D5 D6
├── test_throat_bulk.py           # H1 H2 H3 D7
├── test_g_gravity.py             # G0 … G7 (the 2026-12-16 provenance, wave W6)
└── test_orbits_and_temperatures.py  # E1 … E8
```

The `P` brackets the manuscript carries name either a declaration of
`lean/LifetimeSuperposition.lean` (this article's companion, landed by
MRG-002 W4) or a test of this suite; a bracket never names an artifact
that does not exist, and every `N` id was run before it was written
(WIT-005 §B.4, applied by W7).

## What each module backs (waves 1–2, landed)

Site lines are of the current `main.tex` (1902 lines at the W8 close,
2026-12-17) and must be refreshed after any tex edit. The waves 1-2
rows were measured on the 1366-line manuscript and are **stale since
the 2026-12-16 provenance landed** (W1-W4 replaced the body, and W7
moved every line again with the witness migration); each row is
re-measured when its own wave next touches the sentence it anchors.
Only the `test_g_gravity` row below was measured on the current
manuscript (wave W6, which re-measured every G site).

| module | result ids (script line) | manuscript site(s) |
|---|---|---|
| `test_background_slides` | I.1a I.1b I.1c I.2 I.3(×2) I.6 (108–164) | 688–693 (proof rules, "results I.1 and I.2"), 776 ("results I.3 and C2"), 172 and 494 (`67.846`) |
| `test_energy_two_forms` **[slow]** | I.4a(0.25, 0.5, 1.0) I.4b (144, 154) | 616–617 ("results I.4") |
| `test_tower_laws` | R1.1 … R1.6 (176–186) | 796–799 ("results R1.4 and R2.1"), 806–807 ("result R1.5"); R1.1–R1.3, R1.6 not named in the prose |
| `test_two_level_lump` | R2.1 R2.2 (195, 197) | 799; R2.2 not named |
| `test_bridge_clocks` | R3.1 … R3.5 (202–214), B1 (524) | 849 (`c_∘=4.6032`), 867 ("results R3.5, V3 and D6"), 964–966 (`0.20/0.51/0.95/0.999`, `6.39`) |
| `test_half_cell` | R6.1 R6.2 R6.3 R6.4 (261–276), D2 (374) | 894 (`7.69` μg), 598 (`S=\pi/2`, `−1.4404`), 910–911 (`312.76`, `0.34`%), 1138 ("result R6.4"), 599 (`z=\varrho=\tfrac12`) |
| `test_record_rates` | R5.1 R5.2 (249, 255), R8.1 (305), N1 (547), D3 (379) | 1126 (`4×10^{-10}` s), 1151–1154 (table rows `6.4e-12`, `1.5e7`, `1.8e2`, `1.4e4`), 1149–1150 / 908 / 1140 / 1041 (N1 figures), 1135 ("result D3") |
| `test_decoherence_and_units` **[slow on C3]** | C2 C3 (285, 292), V1 V2 V3 V3b (231–242) | 776, 618–619 (thin shell), 1001–1004 (`0.23%`, `1.282/1.632/3.334` vs `1.272/1.618/3.330`), 853 and 865 (`101.78`, `203.56`), 881–882 (`583.79`, `1.62×10^{26}`) |
| `test_fisher_redundancy` | U1 … U5 (432–481) | 993, 995, 1007–1008 (`0.8995`, `1.1441`), 1012, 1016–1017 |
| `test_page_entropy` | PG1 PG2 PG3 PG4 PG5 (330–389) | 1037 ("results PG1--PG3"), 1027–1028 (proposition), 929–932 (display), 930 and 1322 (`=2.397`) |
| `test_mass_accounts` | D1 (360), D4 (393), D5 (490), D6 (497) | 1241–1242 (`7×10^{24}`, `10^{-14}`), 870 and 1244 (`93.737+8.044`), 516 and 533 (`68.18` keV, `313.84`), 1160, 908 (`−89.5`), 1020 |
| `test_throat_bulk` | H1 H2 H3 (403, 425, 516), D7 (531) | 1084 (`3,8,16,29,50,84,140`), 1078 and 1100, 335 (`R_{ABCD}R^{ABCD}=40`), 600–601 (`=6`, `d=4`), 1116 |
| `test_orbits_and_temperatures` | E1 … E8 (557–627) | 701, 709, 715, 732, 744–746, 778 (`2.1×10^{-20}` s, `0.049` s), 832, 1199, 1279 |
| `test_g_gravity` | G0 … G7 (delivered script :642-746, sha256 in the module docstring) | 906–907 (`15.15`, G0), 1252/1260 (G1, G2), 1277 (G7), 1285–1286 (G3), 1305 (G4), 1319/1322/1329/1336 and 1670–1671 (G5), 869–870 and 1362 (G6) |

Totals of the mapping: **78 result ids** — 75 with a test served by
**72 test functions** (I.3 and I.4a loop their cases inside the single
cited test, so a citable test is ONE node; the eight G ids arrived with
wave W6) — plus the 3 registered below. `slow` goes on exactly two
functions: `test_field_quadrature_…`
(the three I.4a cases) and `test_thin_shell_energy_is_the_israel_jump`
(C3); the marker follows a re-measurement after the port.

## Registered ids — no test, by design

Literature/reading claims (class (c) of the coverage audit): they are
recorded, not computed, so they are not forced into a check they cannot
pass. Each gets a row here and no test and no `\testref`.

| id | script line | manuscript site | why registered |
|---|---|---|---|
| `R3.6` | 215 | 1009 §"No heating" (tier R) | reading: the frame carries no heating term; no computation checks it |
| `C4` | 296 | 1087–1090 (tier R) | reading of CW6: bridges carry a representation, not asymptotic states |
| `R8.2` | 307 | 1082 (tier L) | literature: Giacomini–Brukner equivalence with quantum frames |

## Counts (read from a run, never typed)

```
uv run pytest --collect-only -q              → 78 tests collected
uv run pytest tests/ -q -m 'not slow' --collect-only -q  → 76 tests (the fast subset)
uv run pytest tests/ -q -m slow --collect-only -q        → 2 tests (the two `slow` functions)
```

The claim nodes (**72 test functions over 75 ids**) are refreshed from
the run at every wave close; the numbers above are the wave-W6
measurement, the first after the 2026-12-16 provenance landed. Wave W7
added no test and removed none, so the totals stand unchanged at the W8
close: 78 collected, 78 passed.

## Rules of the suite

* **No test imports the script.** `tests/test_contract.py` sweeps the
  AST of every `.py` under `tests/` and `scripts/` and the loaded
  `sys.modules`; the claim tests copy the round's *formulas* into
  `spclock.harness` and assert values. Nothing under `tests/` opens
  `penrose_torre_demostraciones.py` either (reconciliation rule 2).
* **No helper asserts or prints.** `spclock.constants` and
  `spclock.harness` hold values and pure functions only (a malformed
  input raises `ValueError`); assertions live in the tests.
* **One owner per claim** (reconciliation rule 1): the mapping table
  above is the ownership list; a shared number (the `101.78` shift, the
  `cst` of R3.5, `σ_sat`) lives once in `constants.py`.
* **Tolerance budget is two** (`docs/style-guide.md` §13.3, defect D7):
  the printed precision of the asserted figure, computed from the
  printed string by `spclock.harness.printed_precision`, plus only a
  slack the script's own check declares — each named in `constants.py`
  with its script line. A third literal at a site is the defect.
* **Determinism**: seeds 1 (`I.4b`), 20261210 (`V1`), 7 (`U1–U4`),
  13 (`PG1`) are constants in `constants.py`; scratch lives in
  `tmp_path`; no figure or `*_out.txt` litter at the repo root.
* **Never bend either side**: a number that fails under the round's own
  rule is reported, never passed by loosening; a prose figure
  contradicted by its equation is a prose defect reported for the
  author.

## The fifth rule, landed

Plan §1.3's `test_the_manuscript_does_not_name_the_script` (guard
`penrose\\?[_ ]?torre`) was deferred through waves 0-2 because the §repro
line it pinned was still in the manuscript; wave 3's rewrite removed that
line, the guard landed with it, and it is green: the manuscript's only
lowercase `penrose` today sits inside the id of the test
`test_minkowski_time_limit_is_the_penrose_phase`, which the pattern does
not touch. The rule and its rationale live in the docstring of
`tests/test_contract.py`.

## Markers

| marker | meaning |
|---|---|
| `slow` | takes more than ~10 s; `verify:py` runs `-m 'not slow'`, the full run is `uv run pytest tests/ -q` (two functions, waves 1-2) |
| `section` | contract test of the suite's structure: testref resolution, pinned set, no-import, no numbered section |
