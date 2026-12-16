# WIT-004 — the confinement mark: which artifact owns the g10 sentence

| Field | Value |
|---|---|
| **id** | `WIT-004` |
| **title** | Component-by-component ownership trace of the bare `\witness{N}` of the §halfcell confinement sentence (`main.tex:1057`), into `03-crystalline-worldsheet`'s manuscript and Lean corpus: verdicts `PARTIAL` / `PARTIAL` / `NOT-FOUND`, the exact current declaration names, the recommended bracket form, and every non-exact pairing found |
| **status** | report only — no `main.tex`, test, macro, ledger or build change in any repository; the only write in this wave is this file |
| **date** | 2026-12-16 |
| **version** | 1.0 |

**Scope.** `08-sp-clock` (the site, read-only) and `03-crystalline-worldsheet` (read-only:
`main.tex`, `src/chapters/*.tex`, `lean/CW6_complete_v2.lean`, `lean/CW6_alignment_ledger.json`,
`tests/test_transmutation.py`, `docs/witness-contract.md`, `docs/witness-decisions.md`), plus a
bounded name sweep over the siblings' `lean/` corpora. The one executed artifact: 03's own venv ran
`pytest 'tests/test_transmutation.py::TestColourGap' -p no:cacheprovider` → **2 passed in 0.97 s**
(no cache files written). Git: only the mandate `git -C 03-crystalline-worldsheet log --oneline -20 -- lean/`
(a read-only log, required by the brief to test name currency); no other git command, no edit outside
this file. The index row in `docs/reports/README.md` is deliberately **not** added here (read-only rule).

---

## 1. The site, verbatim

`08-sp-clock/main.tex:1054–1058` (line numbers of the tree as delivered, local branch 20 ahead, clean):

```latex
\emph{Confinement.} In~\cite{gonzalez26cw} confinement is the condensation of the bridges of Imported
statement~\ref{imp:bridge}: by the electric--magnetic duality at the self-dual point, the monopoles
that condense are those bridges, read as a fluid, and their condensation confines the colour flux
into a tube, as in the dual superconductor of 't~Hooft and Mandelstam \witness{N} in~\cite{gonzalez26cw};
the mechanism is the one of~\cite{gonzalez26cw}.
```

- The mark is **`\witness{N}` at line 1057**, bare: no bracket, no id, no `\testref`.
- The brief cites `main.tex:1043–1044`; those lines read *"…level of the tower, and a point mass, for
  which eq:EG diverges, has no level at all."* The quoted confinement sentence is at **1054–1058**.
  The verbatim text matches the brief exactly, so only the line numbers are stale (mismatch M-1).
- Immediately following, `1058–1059`: *"The bridges of colour are thus closed into flux tubes, while
  those of $U(1)$ stay open and record (\S\ref{ssec:records}); that division is a reading."*
- A neighbouring mark in the same paragraph, `main.tex:1063`, is already
  `\witness[\testref{test_the_two_temperatures_of_the_tower_differ}]{N}` — i.e. 08's convention at
  this paragraph anchors `N` to a test; the g10 mark does not.

## 2. Decomposition of the claim

| # | clause of the sentence (08) | corresponding statement in 03 |
|---|---|---|
| (i) | "the monopoles that condense are those bridges, read as a fluid" | `prop:fluid` (03 `src/chapters/04-implications.tex:1323–1331`) and the identification inside `prop:condensate` (`:1586–1588`) |
| (ii) | "their condensation confines the colour flux into a tube, as in the dual superconductor of 't~Hooft and Mandelstam" | `prop:condensate` (03 `04-implications.tex:1589–1596`), incl. eq `string_tension_positive` |
| (iii) | "bridges of colour … closed into flux tubes, while those of $U(1)$ stay open … that division is a reading" | **no counterpart in 03** (nearest: `thm:confining`, `04-implications.tex:1568–1580`) |

## 3. Evidence chains, component by component

### (i) The monopoles that condense are the bridges — verdict **PARTIAL**

**03 text.**
- `src/chapters/04-implications.tex:1323–1331` — `prop:fluid` [Solitons, positroids, monopoles]:
  *"…their positroid profiles are the condensate profiles $D(\sigma)-1=\varepsilon_0\golden^{\sigma}$,
  so **the confining monopoles are the bridges** of §ssec:susy."* Tag at `:1329`:
  `\witness[positroid\_from\_kp, bridge\_cocycle]{P}`; comment at `:1330`:
  `% TODO: no numerical test for positroid_from_kp, bridge_cocycle yet`.
- `src/chapters/04-implications.tex:1586–1588` — `prop:condensate`:
  *"…whose monopoles—the **ER=EPR bridges** of §ssec:susy, **in their fluid reading** as the positroid
  profiles $D(\sigma)-1=\varepsilon_0\golden^{\sigma}$ (Proposition prop:fluid)—condense."*
- Imported side in 08: `imp:bridge` (`08 main.tex:692–700`) is the cocycle of $T(\sigma_1,\sigma_2)$,
  tagged `\witness[er\_epr\_state\_eq\_geometry, er\_epr\_bridge]{P}` — both names exist (§4).

**Artifacts (03 `lean/CW6_complete_v2.lean`).**
- `PaperS3a.bridge_cocycle` — **`:1618`**: `T σ₁ σ₁ = 1 ∧ T σ₁ σ₂ * T σ₂ σ₁ = 1 ∧ T σ₁ σ₂ * T σ₂ σ₃ = T σ₁ σ₃`
  (the exact cocycle of `imp:bridge`). No occurrence of "monopole" in its statement.
- `positroid_from_kp` — **`:4669`**: `0 ≤ (C.submatrix id I).det` **given** the hypothesis `hKP`
  (Kodama–Williams, docstring `[P given L]`, classical entry `hKP` unproven in-file). It makes the
  condensate profile well-defined; it does not mention monopoles or bridges.
- `PCFEntropyDOF.er_epr_bridge` — **`:3002`**: `P + (1 - P) = 1 ∧ P * (1 - P) = 0` (the bridge split).
- Corpus-wide: `grep monopole lean/` → **exactly one hit**, the docstring at `:4450` (see (ii));
  `grep confin lean/` → that same section header `:4396` and docstring `:4450`; no theorem statement
  mentions monopoles, confinement or tubes.

**Judgment.** The *identification* "monopoles = bridges" exists only as prose in 03 (`:1326–1327`,
`:1586–1588`). The three P declarations cover its ingredients (bridge cocycle, positroid profile,
idempotent split) but **no declaration states the identification**. **PARTIAL** — clause (i) as phrased
is owned by 03's `prop:fluid` *statement*, witnessed (in 03) by `[positroid_from_kp, bridge_cocycle]{P}`,
not by any theorem whose conclusion is the identity.

### (ii) Condensation confines the colour flux into a tube, 't Hooft–Mandelstam — verdict **PARTIAL**

**03 text.** `src/chapters/04-implications.tex:1589–1596` (`prop:condensate`):
*"**Monopole condensation confines colour--electric flux into a tube (dual Meissner)**, giving a string
tension and with it the gap $\sigma_{\mathrm{tension}}=q_m^{2}V>0,\ \Delta_{\mathrm{colour}}=\sqrt{\sigma_{\mathrm{tension}}}>0$
(eq `string_tension_positive`). … The dual-superconductor mechanism, **verified numerically**
(\witness[\testref{TestColourGap::test\_positive}]{N}), **is \cite{KogutSusskind} ('t~Hooft–Mandelstam)**."*

**Numerical artifact.** `tests/test_transmutation.py:52–63`, `class TestColourGap::test_positive`:
asserts $q^2V>0$, $\sqrt{\cdot}>0$, $\Delta^2=\sigma$, and the sign flip for a negative condensate —
**positivity of tension and gap**, executed this wave: **2 passed** (`test_positive`,
`test_self_dual_invariant`). It does not simulate a tube, a flux, or a superconductor.

**Lean artifact (the P candidate).** `lean/CW6_complete_v2.lean:4452`:
`theorem colour_gap_pos {qm V : ℝ} (hq : qm ≠ 0) (hV : 0 < V) : 0 < stringTension qm V ∧ 0 < colourGap qm V`,
section header `:4396` *"### Confinement: the magnetic condensate and the colour gap (exp47)"*,
docstring `:4449–4451`: *"[P] A nonvanishing magnetic condensate gives a positive string tension,
hence a positive colour gap **(dual Meissner: monopole condensation confines colour-electric flux)**.
Numerically verified in exp47 (7/7)."* Companion: `gap_self_dual_invariant` `:4460`
($q^2V=\sigma$ at $q=\sqrt{2\pi}$), `self_dual_charges` `:4439`, `stringTension` `:4444`, `colourGap` `:4447`.

**Judgment.** The mathematical core of clause (ii) — non-zero magnetic condensate ⇒ positive string
tension ⇒ positive colour gap — is covered **twice**: P by `colour_gap_pos` (statement-exact) and N by
`TestColourGap::test_positive` (numerically exact). What **no** artifact covers: "confines … *into a
tube*" as a statement (tube formation appears only in docstrings/prose), and the 't Hooft–Mandelstam
*attribution* (03 makes it a citation to `KogutSusskind`, not a result of `gonzalez26cw`). **PARTIAL** —
missing clause: the tube/mechanism part of (ii) and the attribution.

### (iii) The colour/$U(1)$ division is a reading — verdict **NOT-FOUND (in 03)**

- 08's claim (`main.tex:1058–1059`): colour bridges closed into flux tubes, $U(1)$ bridges stay open
  and record; *the division is a reading*.
- 03 search (all `src/chapters/*.tex` + `main.tex`): `U(1)` appears **twice only** —
  `04-implications.tex:180` (Hopf fibre) and `06-conclusions.tex:78` (SM gauge group). No
  open/closed $U(1)$-vs-colour bridge division, no "records" section, no such Lean statement
  (`grep -E 'confin|monopole|flux|tube' lean/` → the single docstring `:4450`).
- Nearest 03 statement: `thm:confining`, `04-implications.tex:1568–1580` — *"The confining glueball
  spectrum is the **closed charged bridges** on the tower … the bridge carries the colour"*, tagged
  `\witness[\testref{test_dirichlet_eq_zeta}]{N}` + `\witness[regge_tower_is_euler_product, regge_dirichlet_eq_zeta]{P}`,
  proof `:1577` *"A glueball is a closed flux tube; the flux tube is a closed bridge."* — that owns
  "closed into flux tubes", but says nothing about $U(1)$ staying open.
- **NOT-FOUND**: clause (iii) is 08's own reading. It is correctly fenced as prose ("that division is
  a reading") and owes no witness under `docs/witness-contract.md` §6.5 (no id may be invented — WD-01).

## 4. Ownership verification of the candidate names

| name | exact location | current? | evidence |
|---|---|---|---|
| `colour_gap_pos` | `lean/CW6_complete_v2.lean:4452` (theorem line; docstring `:4449`) | yes | snake_case, survives the rename wave (`9e208de`, `95aeabe`, `45e74ec` "rename all camelCase decls to snake_case", `a9fb33e` namespace normalization — `git -C 03 log --oneline -20 -- lean/`); present in the compiled `.ilean` index |
| `positroid_from_kp` | `lean/CW6_complete_v2.lean:4669` | yes | same; also in `lean/CW6_alignment_ledger.json:1809,1927` |
| `PaperS3a.bridge_cocycle` / `bridge_cocycle` | `lean/CW6_complete_v2.lean:1618` (namespace `PaperS3a`, `:1587`) | yes | ledger `:1889,1928,2218`; 03's own tag at `04-implications.tex:1329` writes it unqualified |
| `er_epr_bridge` | `lean/CW6_complete_v2.lean:3002` (namespace `PCFEntropyDOF`) | yes | ledger `:1902,2216`; 08 already prints it at `main.tex:699` |
| `TestColourGap::test_positive` | `tests/test_transmutation.py:56` (class `:52`) | yes | executed this wave, 2 passed; 03 anchors it at `04-implications.tex:1595` |

`docs/witness-decisions.md` (read in full) contains **no row** about confinement, the colour gap or
`colour_gap_pos` — no decision supersedes or renames any of these; the only related open row is WD-23
(naming-standard work items, all snake_case here). No name in this report is invented: every one was
matched at the line cited above.

## 5. Verdicts

| component | verdict | what exists | what is missing |
|---|---|---|---|
| (i) monopoles = bridges | **PARTIAL** | 03 prose `prop:fluid :1326–1327` + `prop:condensate :1586–1588`; P artifacts `positroid_from_kp:4669`, `PaperS3a.bridge_cocycle:1618`, `er_epr_bridge:3002` (ingredients) | no declaration states the identification itself |
| (ii) condensation confines flux into a tube, 't Hooft–Mandelstam | **PARTIAL** | P `colour_gap_pos:4452` (positivity of tension/gap, statement-exact); N `TestColourGap::test_positive` (numerically exact, passes) | the "into a tube" mechanism is docstring/prose only; the attribution is a citation (`KogutSusskind`), not a `gonzalez26cw` result |
| (iii) colour/$U(1)$ division is a reading | **NOT-FOUND** | — (nearest: `thm:confining :1568–1580`, closed bridges carry colour) | the $U(1)$-open half exists nowhere in 03's text or Lean |

**Class judgment for the mark at `main.tex:1057`.** The operator's ruling (P) is *reachable* — a
current, compiled, statement-exact P artifact for clause (ii)'s core exists: `colour_gap_pos`. But
**the sentence as phrased is not owned exactly by anything**: "confines the colour flux into a tube"
is not the statement of any declaration in the family, and 03's own mark at the corresponding sentence
is `N` anchored to `TestColourGap::test_positive`. So: **PARTIAL overall; P is defensible only for the
positivity core, with the residual gap surfaced, not smoothed.**

## 6. Recommended bracket form

Canonical form (contract §6.5, `docs/witness-contract.md`: *"`\witness[name]{P}~in~\cite{key}`, printing
`P[name] in [12]`"*):

**Option A — recommended if the mark must become `P` with an id (operator's ruling):**

```latex
\witness[colour\_gap\_pos]{P}~in~\cite{gonzalez26cw}
```

- Exact name, exists at `03 lean/CW6_complete_v2.lean:4452`, current, in the green build index;
  its docstring is this sentence's physical claim verbatim ("monopole condensation confines
  colour-electric flux").
- **Residual mismatch that must stay visible:** the *theorem* proves
  `0 < stringTension ∧ 0 < colourGap`, i.e. positivity of tension and gap — not tube formation — and
  03 never tags this name anywhere (`grep colour_gap_pos 03/src 03/main.tex` → 0 hits), so this would be
  a **new** citation↔witness edge, not a recovery of an existing one.

**Option B — mirrors 03's own tag for clause (i)** (if the mark is scoped to the identity clause):

```latex
\witness[positroid\_from\_kp, bridge\_cocycle]{P}~in~\cite{gonzalez26cw}
```

- Exact names (`:4669`, `:1618`), identical to 03's `prop:fluid` tag at `04-implications.tex:1329`.
- Residual: covers the *ingredients* of clause (i) only (PARTIAL); `positroid_from_kp` is `[P given L]`
  (conditional on the unproven `hKP`), and 03's own tag carries the TODO at `:1330`.

**Option C — prose (the honest default for the sentence as literally worded):** if the sentence keeps
"confines the colour flux into a tube", delete the tag and leave the attribution in
`\cite{gonzalez26cw}` prose: nothing in the family states that sentence, and WD-01 forbids inventing
an id to fill the bracket.

**If `N` were kept instead** (contrary to the ruling), contract §6.5 rule 4 requires a testref, and 03
gives the exact anchor: `\witness[\testref{TestColourGap::test\_positive}]{N}` (as at
`04-implications.tex:1595`). The bare `\witness{N}` of `main.tex:1057` carries no id and no testref —
a defect under that rule regardless of the class chosen.

## 7. Mismatches found

| id | pairing that does not match exactly | evidence |
|---|---|---|
| **M-1** | The brief/plan cites the site at `main.tex:1043–1044`; the verbatim confinement sentence and its `\witness{N}` are at **`1054–1058` (mark at 1057)**. Lines 1043–1044 are the half-cell/point-mass prose. | `08 main.tex:1042–1044` read vs `:1054–1058` read; the quoted sentence matches word-for-word, so only the line numbers are stale |
| **M-2** | 08 marks the sentence `\witness{N}` **bare** (no id, no testref); 03 marks the same claim `N` **anchored** (`\witness[\testref{TestColourGap::test_positive}]{N}`), and contract §6.5 rule 4 requires every `N` to carry a testref when a test verifies it. | `08 main.tex:1057`; `03 04-implications.tex:1595`; `docs/witness-contract.md` (rule 4, line ~632) |
| **M-3** | 08 attributes the mechanism to `gonzalez26cw` ("the dual superconductor of 't~Hooft and Mandelstam … in \cite{gonzalez26cw}"); 03 attributes it to **`KogutSusskind`** with the parenthetical "('t~Hooft–Mandelstam)" — a bibliography citation, not a result of 03. | `08 main.tex:1057`; `03 04-implications.tex:1596` |
| **M-4** | The only statement-exact P artifact, `colour_gap_pos`, is **never tagged in 03's manuscript** (0 occurrences in `src/chapters/*.tex` and `main.tex`) — a compiled P artifact with no citation edge, while 03's `prop:condensate` carries only the `N`. | grep over 03 `src/` + `main.tex` for `colour_gap_pos` → empty; `lean/CW6_complete_v2.lean:4452` |
| **M-5** | `prop:condensate` — the proposition that *is* the confinement claim — has **no row in `lean/CW6_alignment_ledger.json`**. Present labels nearby: `prop:fluid` (`:1923`), `prop:tension-weld` (`:2097`); `prop:condensate`: absent. | ledger label grep |
| **M-6** | The ledger row `prop:tension-weld` (`:2097–2107`) carries the **equation of `prop:condensate`'s `string_tension_positive`** (`σ_tension=q_m²V>0, Δ_colour=√σ>0`), with `lean_decls = ["PaperS3a.T"]` and `numerical = "test_gravity.py::test_ricci_tensor"` — neither the declaration nor the test has anything to do with that equation. | `lean/CW6_alignment_ledger.json:2097–2107` vs `04-implications.tex:1591–1593` |
| **M-7** | 03's P tag for `prop:fluid` is followed by `% TODO: no numerical test for positroid_from_kp, bridge_cocycle yet`, and `positroid_from_kp` is `[P given L]` (conditional on the unproven Kodama–Williams hypothesis `hKP`) — a P mark whose own text records that nothing checks it. | `04-implications.tex:1330`; `lean/CW6_complete_v2.lean:4660–4675` |
| **M-8** | `colour_gap_pos`'s docstring claims *"Numerically verified in exp47 (7/7)"*, but **no `exp47` artifact exists** anywhere in `tests/`, `*.py`, `*.md` or `*.lean` — the only two hits are the Lean comments at `:4396` and `:4451`. The real numerical witness is `TestColourGap` (passes 2/2). | grep `exp47` across 03 → only `lean/CW6_complete_v2.lean:4396,4451` |
| **M-9** | Clause (iii) — "bridges of colour closed into flux tubes, while those of $U(1)$ stay open and record" — has **no counterpart in 03 at all**: `U(1)` occurs twice in 03's text (Hopf fibre, SM gauge group) and never with open/closed bridges; the nearest 03 statement (`thm:confining`) covers only the *closed* half. 08 builds a sentence on a division 03 never makes. | `03 04-implications.tex:180`, `06-conclusions.tex:78`; `thm:confining` `04-implications.tex:1568–1580` |
| **M-10** | Wording drift on clause (ii): 08 says *"the monopoles that condense are those bridges, **read as a fluid** … confines **the colour flux**"*; 03 says *"in their **fluid reading** as the positroid profiles"* and *"confines **colour--electric flux** (dual Meissner)"*. Same claim, different nouns — the "fluid" of 08 is 03's *reading* of the positroid profiles, not a fluid in any artifact. | `08 main.tex:1055–1056` vs `03 04-implications.tex:1586–1589` |
| **M-11** | Siblings checked and cleared (recorded so the sweep is visible): `02-odd-zeta/lean/F1_pentagonal_descent_UNIFIED.lean` has a large `confin*` family (`confined_family_member_is_one`, `confinement_is_inversion_symmetric`, …) that is **unrelated** — it confines zeros/moduli of $\zeta$, not colour flux; `m12`, `01`, `04`, `05*` have no confinement/monopole artifact. No sibling owns this claim. | grep over every `/mnt/media/dev/*/lean` |

---

## Related documents

- `08-sp-clock/main.tex:1054–1058` (the site), `:692–700` (`imp:bridge`), `:1058–1063` (the paragraph's other marks)
- `03-crystalline-worldsheet/src/chapters/04-implications.tex:1323–1331` (`prop:fluid`), `:1568–1580` (`thm:confining`), `:1582–1597` (`prop:condensate`)
- `03-crystalline-worldsheet/lean/CW6_complete_v2.lean:1618, 3002, 4452, 4460, 4669`
- `03-crystalline-worldsheet/tests/test_transmutation.py:52–70`
- `03-crystalline-worldsheet/lean/CW6_alignment_ledger.json` (labels `prop:fluid`, `prop:tension-weld`)
- `docs/witness-contract.md` §6.5; `docs/witness-decisions.md` (WD-01, WD-23)
- `docs/reports/20261215_WIT-003_binding_readings.md` (the reading rule this report's verdicts reuse)
