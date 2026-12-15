# Tests for the manuscript (package `spclock`)

The verification suite of this repository: the numerical and symbolic
checks the manuscript cites, ported from the delivered script into
pytest modules that assert **values** (never stdout, never a prose
sentence) and anchor their figures on `main.tex`. No test imports the
script — the round's formulas live once in `spclock.harness`, each test
owns its computation, and `tests/test_contract.py` enforces that on
every run.

Status: **foundation (wave 0)** — the harness and the contract test are
landed and green; the 13 claim modules below land with the claim waves.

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
└── test_orbits_and_temperatures.py  # E1 … E8
```

## What each module backs (planned: waves 1-2)

Site lines are of the current `main.tex` (1326 lines) and must be
refreshed after any tex edit. The claim modules do not exist yet — the
rows below are the port plan's mapping, not a run.

| module | result ids (script line) | manuscript site(s) |
|---|---|---|
| `test_background_slides` | I.1a I.1b I.1c I.2 I.3(×2) I.6 (108–164) | 647–652 (proof rules, "results I.1 and I.2"), 735 ("results I.3 and C2"), 131 and 453 (`67.846`) |
| `test_energy_two_forms` **[slow]** | I.4a(0.25, 0.5, 1.0) I.4b (144, 154) | 575–576 ("results I.4") |
| `test_tower_laws` | R1.1 … R1.6 (176–186) | 755–758 ("results R1.4 and R2.1"), 765–766 ("result R1.5"); R1.1–R1.3, R1.6 not named in the prose |
| `test_two_level_lump` | R2.1 R2.2 (195, 197) | 758; R2.2 not named |
| `test_bridge_clocks` | R3.1 … R3.5 (202–214), B1 (524) | 808 (`c_∘=4.6032`), 826 ("results R3.5, V3 and D6"), 923–925 (`0.20/0.51/0.95/0.999`, `6.39`) |
| `test_half_cell` | R6.1 R6.2 R6.3 R6.4 (261–276), D2 (374) | 853 (`7.69` μg), 557 (`S=\pi/2`, `−1.4404`), 869–870 (`312.76`, `0.34`%), 1097 ("result R6.4"), 558 (`z=\varrho=\tfrac12`) |
| `test_record_rates` | R5.1 R5.2 (249, 255), R8.1 (305), N1 (547), D3 (379) | 1085 (`4×10^{-10}` s), 1110–1113 (table rows `6.4e-12`, `1.5e7`, `1.8e2`, `1.4e4`), 1108–1109 / 867 / 1099 / 1000 (N1 figures), 1094 ("result D3") |
| `test_decoherence_and_units` **[slow on C3]** | C2 C3 (285, 292), V1 V2 V3 V3b (231–242) | 735, 577–578 (thin shell), 960–963 (`0.2%`, `1.282/1.632/3.334` vs `1.272/1.618/3.330`), 812 and 824 (`101.78`, `203.56`), 840–841 (`583.79`, `1.62×10^{26}`) |
| `test_fisher_redundancy` | U1 … U5 (432–481) | 952, 954, 966–967 (`0.8995`, `1.1441`), 971, 975–976 |
| `test_page_entropy` | PG1 PG2 PG3 PG4 PG5 (330–389) | 996 ("results PG1--PG3"), 986–987 (proposition), 888–891 (display), 889 and 1281 (`=2.397`) |
| `test_mass_accounts` | D1 (360), D4 (393), D5 (490), D6 (497) | 1200–1201 (`7×10^{24}`, `10^{-14}`), 829 and 1203 (`93.737+8.044`), 475 and 492 (`68.18` keV, `313.84`), 1119, 867 (`−89.5`), 979 |
| `test_throat_bulk` | H1 H2 H3 (403, 425, 516), D7 (531) | 1043 (`3,8,16,29,50,84,140`), 1037 and 1059, 294 (`R_{ABCD}R^{ABCD}=40`), 559–560 (`=6`, `d=4`), 1075 |
| `test_orbits_and_temperatures` | E1 … E8 (557–627) | 660, 668, 674, 691, 703–705, 737 (`2.1×10^{-20}` s, `0.049` s), 791, 1158, 1238 |

Totals of the mapping: **70 result ids** — 67 with a test served by
**64 test functions** (I.3 and I.4a loop their cases inside the single
cited test, so a citable test is ONE node) — plus the 3 registered
below. `slow` goes on exactly two functions: `test_field_quadrature_…`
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
uv run pytest --collect-only -q              → 5 tests collected   (all in test_contract.py)
uv run pytest tests/ -q -m 'not slow' --collect-only -q  → tests/test_contract.py: 5
uv run pytest tests/ -q -m slow --collect-only -q        → 0 tests, exit 5 (no slow test yet)
```

The claim nodes (64 planned test functions over 67 ids) are added by
waves 1-2; the numbers above are refreshed from the run at every wave
close.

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

## Owed rule (reported, not asserted yet)

Plan §1.3 lists a fifth contract test,
`test_the_manuscript_does_not_name_the_script` (guard
`penrose\\?[_ ]?torre`), under wave 0. It **cannot be green today**:
the guard matches `main.tex:624`, the §repro line
`\code{penrose\_torre\_demostraciones.py}` — the plan's own cross-check
(one lowercase `penrose` hit in `main.tex`) confirms it. Wave 0 must be
committed green before any worker runs and `pnpm run validate` executes
this suite through `verify:py`, so the guard lands in **wave 3**, with
the §4.1 rewrite that removes the line it guards — wave 3 owns both
`main.tex` and `tests/test_contract.py` and lands the pair in one pass.
The note lives in the docstring of `tests/test_contract.py`.

## Markers

| marker | meaning |
|---|---|
| `slow` | takes more than ~10 s; `verify:py` runs `-m 'not slow'`, the full run is `uv run pytest tests/ -q` (two functions, waves 1-2) |
| `section` | contract test of the suite's structure: testref resolution, pinned set, no-import, no numbered section |
