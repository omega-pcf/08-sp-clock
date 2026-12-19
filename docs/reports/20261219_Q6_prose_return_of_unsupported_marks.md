# Q6 — the unsupported marks return to prose, read in context

| Field | Value |
|---|---|
| **id** | `WIT-006` |
| **title** | The operator's Q6 ruling applied site by site: a fresh census of the remaining unsupported marks against WIT-005's lists, the per-site verdicts, the four prose repairs and the gloss/legend check |
| **status** | applied — manuscript edited (4 sites), all gates green; two sites left open for the operator/author (§6) |
| **date** | 2026-12-19 |
| **version** | 1.0 |
| **branch** | `wave/q6-prose`, merged `--no-ff` into `main`; nothing pushed |
| **repository** | `08-sp-clock`, branch base `992316c` (main); the census began on `8c06953`, and the only commit that landed in between (`fe2fb6f`, CFF message + `verify:py` skip) does not touch `main.tex` — `git diff 8c06953 992316c -- main.tex` is empty, so every line number below holds on both |
| **writes** | `main.tex` (4 lines), this file, the index row of `docs/reports/README.md`, and the re-render of `build/document-v0.4.0.pdf` + `checksums.txt` |

**Scope.** The Q6 ruling recorded in `docs/reports/20261216_MRG-002_incoming_author_provenance_merge_plan.md` §5:
*«the unsupported marks go back to **prose** in the manuscript (not merely listed) and only **P/N** return as
supported witnesses — an ownership + prose-consistency task that must read in context (never same-line
scripting)»*. This report records the measurement first, then one row per site of WIT-005's `L`/`R` lists
(§B.1–§B.2) and of the `K1`–`K8` table (§B.5), the four sites whose prose the mark's removal had disturbed,
and the gloss/legend check. It does not touch `tests/`, `lean/`, the preamble, the wording of the gloss, or any
row of WIT-005 §B.3/§B.4 that is already a supported `P`/`N` witness.

---

## 0. Method — the commands behind every number

```text
grep -rn 'tier{' main.tex src/                          -> 0 hits (main.tex, src/**, and everywhere
                                                           outside docs/reports: no \tier call site left)
python regex \\witness(?:block)?(\[..\])?\{..\} over main.tex, line-mapped
                                                          -> 34 matches = 30 body + 4 comment rows
split every bracket on the commas outside \testref{..}    -> 52 distinct ids
grep -n <id> lean/LifetimeSuperposition.lean              -> 24 of 24 local Lean names resolve
grep -rhoE 'def (test_[a-z0-9_]+)' tests/                -> 26 of 26 test ids resolve (78 test defs found)
grep -rn colour_gap_pos /mnt/media/dev/03-crystalline-worldsheet/lean/*.lean
                                                          -> 03/lean/CW6_complete_v2.lean:4452 (external)
git diff 775f1fc c5f22a5 -- main.tex                     -> the 49 hunks of W7: where each mark went
git show ee6a500:main.tex                                -> this repository's own pre-delivery wording
reading pass: each site's sentence + its paragraph (±5 lines) in the current tree
pnpm run validate / pnpm run build                        -> §7
```

Prior reports read only for the sections cited: WIT-005 §0, §B.0–§B.5, §G; MRG-002 §4 W7 and §5 Q6;
`docs/witness-contract.md` §5, §6.1, §6.5 (rules 2, 3, 6), §6.9.

## 1. Measured census — the tree is the authority

| measure | value (measured 2026-12-19) |
|---|---|
| `\tier{…}` in `main.tex` | **0** |
| `\tier{…}` in `src/**` | **0** (`src/` holds `.gitkeep` and `bibliography.bib`) |
| `\tier{…}` anywhere outside `docs/reports/` | **0** |
| `\witness` matches in `main.tex` | 34 = **30 body** + 4 preamble comment rows (42, 48, 117, 140) |
| body marks by class | **`P` 14 · `N` 16 · `L` 0 · `R` 0 · other 0** |
| of which the gloss (`main.tex:739`, `:741`) | 1 `P` + 1 `N` (defines, does not claim — contract §6.5 rule 6) |
| claim marks | **28**: 13 `P` + 15 `N` |
| preamble dispatches | `markcol@P`, `markcol@N`, `markcol@H` (`H` prints nowhere); **no `markcol@L`/`@R`** |
| ids in the 28 claim brackets | **52** distinct: 26 test ids (all in `tests/`), 24 Lean names (all in `lean/LifetimeSuperposition.lean`), 2 external (`er_epr_state_eq_geometry`, `er_epr_bridge` — 0 hits in this repository, present in `03/lean/CW6_complete_v2.lean:2994/:3002`, printed beside their `\cite{gonzalez26cw}` as contract §6.5 allows) |
| ids invented by this wave | **0** |

**Reconciliation against WIT-005's lists (72 marks at `775f1fc`).** Every one of the 72 sites was located in
today's tree; none is missing from this reconciliation and none exists that WIT-005 does not list:

| WIT-005 zone | rows | in today's tree |
|---|---:|---|
| §B.1 `L`, body | 8 | 0 marks — all deleted by W7 (`c5f22a5`); the clauses remain as prose (§2) |
| §B.2 `R`, body | 14 | 0 marks — all deleted by W7; the clauses remain as prose (§2) |
| §B.3 `P` → artifact or prose, body | 28 | 13 `P` marks with real ids · 5 prose (`754`, `828`, `951`→C2, `1254 (3)`, `1488`) · 1 merged into the `N` of `1144` · 9 moved to `N` (their §B.4 id) |
| §B.4 `N`, body | 7 | 5 `N` marks with a run id · 1 prose (`1201`) · 1 moved to the body sentence (`1575` → `main.tex:1573`) |
| §B.5 `K1`–`K8` table | 15 | 0 marks; header `Where; tier` → `Where` (`main.tex:1625`) |
| caption mark `1575` | 1 | moved to the body sentence, DEC-001 G3 |
| **total** | **72** | **28 claim marks + 2 gloss marks; 0 unsupported-class marks** |

**Sites the report does not miss and the tree does not add.** The only `\witness{…}` occurrences WIT-005 does
not enumerate are the four *comment* rows of the preamble (documentation of the macro, not marks). No body mark
of today's tree is absent from WIT-005's 72 rows.

**Consequence for the ruling.** The tokens were already gone when this wave started: W7 applied the map
mechanically on 2026-12-17 (`c5f22a5`), the day before the ruling was recorded. What the ruling still owed —
and what this wave therefore did — is the *ownership* half: reading each site in context so the manuscript reads
as prose, and confirming that every mark that stayed is a supported `P`/`N` with a real id.

## 2. Per-site table — the 26 `L`/`R` marks (WIT-005 §B.1–§B.2, plus their 4 table cells)

Columns: the WIT-005 line (its snapshot, `775f1fc`), the class of the mark that stood there, the verdict, the
sentence context **before** (WIT-005's tail, mark in place) → **after** (today's tree), and the artifact id when
a witness was restored. `main.tex` lines are today's.

| WIT-005 line | cls | today | verdict | sentence context before → after | id |
|---:|:--:|---:|---|---|---|
| 818 | L | 835–836 | **PROSE-RETURN (repaired)** | before `…leaves the deviation $\tfrac12=\mu$. \tier{P} for the identities; \tier{L} for the law of~\cite{Kie26}.` → after `…leaves the deviation $\tfrac12=\mu$. \witness[fisher\_unit, fisher\_time\_eq\_iff, cramer\_rao\_half]{P} for the identities; the law of~\cite{Kie26} is taken from the literature.` | — (the clause is literature; cite kept) |
| 1003 | L | 1021 | PROSE-RETURN (no edit) | before `…is thermal at \begin{equation}…\end{equation} \tier{L}~\cite{NPT96,DeserLevin1997}, the temperature of Gibbons and Hawking…` → after `…\end{equation}~\cite{NPT96,DeserLevin1997}, the temperature of Gibbons and Hawking with the factor of Tolman~\cite{TE30}: the Rindler value when $H\to0$…` — byte-identical to this repository's pre-delivery prose (`ee6a500:857-860`) | — |
| 1202 | L | 1219–1220 | **PROSE-RETURN (repaired)** | before `…of 't~Hooft and Mandelstam \tier{N} in~\cite{gonzalez26cw}, \tier{L} for the mechanism.` → after `…of 't~Hooft and Mandelstam in~\cite{gonzalez26cw} for the mechanism.` (the comma that separated the two label clauses removed; every word kept) | — |
| 1254 (2) | L | 1272 | PROSE-RETURN (no edit) | before `\end{equation} \tier{P} for (i) and (iii); \tier{L} for (ii)~\cite{BW76,NPT96}, with $K=S$ \tier{P} in~\cite{gonzalez26cw}.` → after `\end{equation} \witness[body\_heat, two\_level\_form]{P} for (i) and (iii); for (ii)~\cite{BW76,NPT96}, with $K=S$ in~\cite{gonzalez26cw}.` — the mark heads the attribution line and item (ii) carries its own two cites, so no clause is left unattributed | — |
| 1299 (2) | L | 1317 | PROSE-RETURN (no edit) | before `…has that constant. \tier{P}; \tier{L} for the constant of Jacobson.` → after `…has that constant. \witness[newton\_constant\_from\_area]{P}; for the constant of Jacobson.` — the attribution lives at item (i) of the same proposition, `main.tex:1308`, `$G=A/4S$~\cite{Jac95}`; see §6 item 2 for the missing repeat cite | — |
| 1356 (2) | L | 1374 | PROSE-RETURN (no edit) | before `\tier{P}; \tier{L} for the anomaly and its coefficient in the bulk~\cite{BH86,HS98} and for the count as the entropy of a horizon~\cite{Str98}.` → after `\witness[cardy\_iff]{P}; for the anomaly and its coefficient in the bulk~\cite{BH86,HS98} and for the count as the entropy of a horizon~\cite{Str98}.` — both literature clauses keep their cites | — |
| 1420 (2) | L | 1438 | **PROSE-RETURN (repaired)** | before `\tier{P} at short times; \tier{L} for the form of $F_K$; \tier{N} for the simulation.` → after `\witness[…]{N} at short times; the form of $F_K$ is that of~\cite{Kie26}; \witness[…]{N} for the simulation.` — the middle clause had no head between two marks and read as if the first test covered it | — (`\cite{Kie26}` already at `:1441` and `:1450`) |
| 1460 (1) | L | 1478 | **PROSE-RETURN (repaired)** | before `…$\tfrac12e^{S_A-S_B}$. \tier{L} for the theorem; \tier{P} for the equivalence.` → after `…$\tfrac12e^{S_A-S_B}$. The theorem is due to~\cite{Pag93}; \witness[\testref{test\_page\_condition\_is\_the\_half\_threshold}]{N} for the equivalence.` — `For the theorem;` was a sentence with no head at all | — (`\cite{Pag93}` in the proposition title at `:1472`) |
| 1610 (2) | L | 1628 | PROSE-RETURN (table cell, no edit) | before `…\S\ref{ssec:clock}, \S\ref{ssec:clausius}; \tier{P}, \tier{L}, \tier{R}\\` → after `…\S\ref{ssec:clock}, \S\ref{ssec:clausius}\\` (DEC-001 G2, MRG-002 C3) | — |
| 795 | R | 812–813 | PROSE-RETURN (no edit) | before `…horizon~\cite{gonzalez26ds}. \tier{P} for the identities and the rotation; … (F8), are \tier{R}.` → after `…horizon~\cite{gonzalez26ds}. \witness[M\_mul\_T, area\_law\_sphere, radius\_level, Lam\_eq\_three\_H\_sq]{P} for the identities and the rotation; the identification of $G_N$ with $|Ω|$ and the reading of a level as a patch, (F8), are a reading.` | — |
| 829 | R | 846–847 | PROSE-RETURN (no edit) | before `…family of vacua. \tier{P}; that the bits … are one mechanism is the axiom, \tier{R}.` → after `…family of vacua. That the bits of the observer, the entropy of the horizon, the entropy of the Clausius relation and the modes of matter are one mechanism is the axiom.` (the `P` of `828` went to prose too — §3) | — |
| 866 | R | 882–884 | PROSE-RETURN (no edit) | before `…axiom (F7) of~\cite{gonzalez26ds}, \tier{R}, placed by overdetermination…` → after `…axiom (F7) of~\cite{gonzalez26ds}, placed by overdetermination in Corollary~\ref{cor:induced}.` | — |
| 1032 | R | 1049–1050 | PROSE-RETURN (no edit) | before `…K1, are readings \tier{R}. They agree…` → after `…K1, are readings. They agree with the conclusion reached with quantum reference frames…` | — |
| 1124 | R | 1142 | PROSE-RETURN (no edit; wording already supplied by W7) | before `…written as an energy. That reading is \tier{R}.` → after `…written as an energy. That is a reading.` | — |
| 1203 | R | 1221 | PROSE-RETURN (no edit) | before `…(\\S\\ref{ssec:records}); that division is a reading \tier{R}.` → after `…(\S\ref{ssec:records}); that division is a reading.` | — |
| 1230 | R | 1247–1248 | PROSE-RETURN (no edit) | before `…of the kind that~\cite{gonzalez26ds} leaves to be investigated, is a reading \tier{R}.` → after `…leaves to be investigated, is a reading.` | — |
| 1449 | R | 1466 | PROSE-RETURN (no edit) | before `…are one value (result U1); that they are one threshold is a reading \tier{R}.` → after `…are one value (result U1, \testref{test\_fisher\_maximum\_is\_one\_at\_equal\_weights}); that they are one threshold is a reading.` | — |
| 1480 | R | 1497–1498 | PROSE-RETURN (no edit) | before `…is the identification of~\cite{gonzalez26cw}, \tier{R}.` → after `…is the identification of~\cite{gonzalez26cw}.` | — |
| 1489 | R | 1506–1507 | PROSE-RETURN (no edit) | before `…None of these admits a term of heating \tier{P}; that the object therefore predicts none of the radiation excluded in~\cite{Don21} is \tier{R}.` → after `…None of these admits a term of heating; that the object therefore predicts none of the radiation excluded in~\cite{Don21} is a reading.` (the `P` of `1488` went to prose too — §3) | — |
| 1518 | R | 1535–1536 | PROSE-RETURN (no edit) | before `…is a reading \tier{R}.` → after `…That this count is the functional freedom that Penrose counts is a reading.` | — |
| 1545 | R | 1562–1563 | PROSE-RETURN (no edit) | before `…is a reading \tier{R}. Read with (F8)…` → after `…is a reading. Read with (F8), the patch…` | — |
| 1549 | R | 1566–1567 | PROSE-RETURN (no edit) | before `…and that they must agree is the reading (F8), \tier{R}.` → after `…and that they must agree is the reading (F8).` | — |
| 1563 | R | 1580–1581 | PROSE-RETURN (no edit) | before `…with the body; that union is a reading \tier{R}. The Earth…` → after `…with the body; that union is a reading. The Earth…` | — |
| 1610 (3) | R | 1628 | PROSE-RETURN (table cell, no edit) | as `1610 (2)`: the status half of the `K1` cell is gone | — |
| 1612 (3) | R | 1630 | PROSE-RETURN (table cell, no edit) | before `…\S\ref{ssec:pai…}; \tier{P}, \tier{N}, \tier{R}\\` → after `…\S\ref{ssec:pai…}\\` | — |
| 1614 (2) | R | 1632 | PROSE-RETURN (table cell, no edit) | before `…\S\ref{ssec:noheat}; \tier{P}, \tier{R}\\` → after `…\S\ref{ssec:noheat}\\` | — |

**No `WITNESS-RESTORED` row exists in this table**: not one `L` or `R` claim is owned by a `P`/`N` artifact of
this repository — `L` was the literature (the claim keeps its `\cite`) and `R` was the direction of the reading
(the sentence already says *a reading*). Restoring a mark at any of these sites would have meant inventing an id.

## 3. The `P`/`N` marks that went to prose because no artifact owns them (Q5, re-verified here)

Same ruling — *only P/N return as supported witnesses* — so each of these was re-checked against the corpus and
the suite in this wave rather than taken from WIT-005 on trust:

| WIT-005 line | cls | today | verdict | evidence re-measured 2026-12-19 |
|---:|:--:|---:|---|---|
| 754 | P | 772 | PROSE-RETURN (no edit) | `…since $\golden$ is irrational~\cite{gonzalez26ds}.` — `grep -rniE 'irrat' lean/ tests/` returns only Mathlib build artifacts; no declaration and no test owns the claim |
| 828 | P | 845–846 | PROSE-RETURN (no edit) | `…not a family of vacua.` — the only nearby declaration, `boost_shift` (`lean:773`), states `kscale (σ + 2HΔ/log φ) = kscale σ * exp (2HΔ)`, the flow of the *scale*, not "the modular flow of the patch is its boost" |
| 1201 | N | 1219 | PROSE-RETURN (no edit) — **§6 item 1** | `…of 't~Hooft and Mandelstam in~\cite{gonzalez26cw} for the mechanism.` — `grep -rn 'colour_gap' lean/ tests/ main.tex` finds only `test_colour_gap_over_temperature_is_level_independent` (the ratio, already the id of `main.tex:1234`); `colour_gap_pos` has **0 hits** in this repository and lives at `03/lean/CW6_complete_v2.lean:4452` |
| 1254 (3) | P | 1272 | PROSE-RETURN (no edit) | `…with $K=S$ in~\cite{gonzalez26cw}.` — `grep -n 'K = S\|K=S' lean/LifetimeSuperposition.lean` → 0 hits |
| 1488 | P | 1506 | PROSE-RETURN (no edit) | `None of these admits a term of heating;` — the suite registers the claim as untestable by design (`tests/test_bridge_clocks.py:31-33`, `R3.6 … no test and no \testref`) |
| 951 | P | 964 | PROSE-RETURN (C2, no edit) | the `Tiers and reproducibility` subsection is now `Witnesses and reproducibility`; its `[S]` tag and the script's name are gone (MRG-002 §3.1 C2, DEC-001 G4) |

## 4. The 15 `K1`–`K8` table marks and the caption mark

| site | today | verdict |
|---|---|---|
| header `Where; tier` | `main.tex:1625` → `Criterion & What the object gives & Where\\` | **LEGEND** — the status half of the header is gone (DEC-001 G2) |
| `K1`–`K8` cells, 15 marks (7 `P`, 4 `N`, 1 `L`, 3 `R`) | `main.tex:1628`–`:1635`, no mark in any cell | **LEGEND** — every cell keeps its claim and its `\S\ref{…}` pointer; only the status half went (MRG-002 C3) |
| caption mark `1575` | moved to the body sentence `main.tex:1573` | **LEGEND** (DEC-001 G3): `\caption{Times for a ball of silica… The rates are \eqref{eq:bb} and \eqref{eq:pik}.}` and the body sentence carries `\witness[\testref{test\_rubidium\_phase…}, …]{N}` |

## 5. The gloss and the legend — checked against the contract's gloss rule

**Measured, not assumed.** The brief named "legend rows 308, 731"; neither row carries a legend in today's tree
(`main.tex:308` is the blank line before the `Notation` longtable; `main.tex:731` is the first line of
`ssec:object`), and no `\textbf{Tiers.}` legend exists anywhere in the file — `grep -n 'textbf{Tiers\|literature;\|numerical;' main.tex` → 0 hits. The only gloss is the *Witnesses* paragraph at
`main.tex:739`–`:741`.

**Verdict: LEGEND — no edit, because the gloss already promises only what the body uses.**

> `\noindent\emph{Witnesses.} \witness{P} marks a statement whose proof is checked symbolically, by a
> declaration of the corpus that carries it or by a test of this suite that manipulates its symbols;
> \witness{N} marks a statement verified numerically.`

Contract §6.5 rule 6: the gloss *defines the classes and nothing else, one sentence each*, and is exempt from
rule 3 because it defines rather than claims. It names exactly `P` and `N`, one sentence each; it does not
mention `L`, `R` or `P*`; the body uses exactly `P` and `N`; the preamble has no `markcol@L`/`markcol@R`
dispatch. The gloss and the body agree, so nothing was rewritten — a definitional paragraph of the author is
not touched to make a report tidy. The second half of that paragraph (the companion development, the external
declarations) is the author's own wording and was out of this wave's scope.

**Reported as a decision rather than applied:** if the operator wants the gloss to *state* that `L` and `R` were
removed (contract §5 argues it, the manuscript does not say it), that is an author's edit to definitional prose
and is not made here.

## 6. Not decided here

1. **`1201` confinement — prose or `\witness[colour_gap_pos]{P}~in~\cite{gonzalez26cw}`?** WIT-004 §6 Option A
   vs Option C (WIT-005 §G item 4) was left to the operator and is not settled by Q6's wording alone. This wave
   followed the brief's rule — the artifact must live **in this repository**, and `colour_gap_pos` has 0 hits in
   `08` — so the site stays prose, which is also what W7 landed. The alternative is one line: our own
   pre-delivery manuscript carried exactly that mark (`ee6a500:1058`), and the id is real in `03`
   (`CW6_complete_v2.lean:4452`). **Operator: A (restore the external name beside its cite) or C (prose, as
   landed)?** The residual mismatch WIT-004 recorded — the theorem proves positivity of tension and gap, not
   tube formation — stays visible under A either way.
2. **`1299` Jacobson clause has no cite of its own.** `main.tex:1317` reads `…; for the constant of Jacobson.`
   with no `\cite` in the clause; the attribution is `main.tex:1308`, `$G=A/4S$~\cite{Jac95}`, in item (i) of the
   same proposition. WIT-005 §G item 8 raised this as a wording row. Not fixed here: adding a repeat cite is
   beyond the mark's removal, and the author may prefer it where the clause stands.
3. **Six `PART` brackets (WIT-005 §G item 1) and the `886` OK/PART disagreement (item 2)** were not re-opened:
   every id in them exists and covers the clause it names, so under Q6 they are supported witnesses. Whether the
   *sentence* should be narrowed to the coverage is an author/operator question, not a mark question.

## 7. Gates (all run on the committed tree of this branch)

| gate | result |
|---|---|
| `pnpm run build` | **exit 0** — `build/document-v0.4.0.pdf` compiled, `grep -c '^!'` = 0, `Overfull` = 0 |
| `pnpm run validate` | **exit 0** (selfcitations:check → parity → counts:check → inventory:check → manifest:check → csl:check → type-check → test:build → verify:py → verify:lean) |
| `selfcitations:check` | ✓ README regions, `v0.4.0` token, page-1 Received |
| `counts:check` | ✓ `testref.occurrences=69`, `testref.distinct=60`, `images.files=0` |
| `inventory:check` | ✓ `docs/generated/witness-inventory.md` matches the measured census |
| `csl:check` | ✓ 61 items — 0 errors, 0 warnings |
| `manifest:check` | ✓ 52 shared files match `scripts/shared-files.json` (sha256) |
| `verify:py` | 76 passed, 2 deselected |
| `verify:lean` | `lake build LifetimeSuperposition` — 18 248 jobs, success |
| `grep -c 'tier' main.tex` | 0 |
| id census after the edit | 52 ids, 50 resolve in this repository, 2 external and cited; **0 invented** |

---

## Related documents

- `docs/witness-contract.md` §5 (`L` and `R` were eliminated, and why), §6.1, §6.5 rules 2/3/6, §6.9 — the standard this report applies.
- `docs/witness-decisions.md` WD-07 (`P` and `N` only), WD-19/WD-28 (the decorations that print nowhere).
- `docs/reports/20261216_WIT-005_marks_and_pins_reapplication.md` §B.1–§B.5, §G — the site lists this report reconciles against.
- `docs/reports/20261216_MRG-002_incoming_author_provenance_merge_plan.md` §4 W7, §5 Q6 — the ruling quoted above.

---

*Measured 2026-12-19 on `main.tex` at `992316c`, edited on `wave/q6-prose`. Every count, line number, id and
quotation above is reproducible from the commands in §0; the four edited lines are the whole of the manuscript
change, and this file plus the `docs/reports/README.md` index row are the whole of the documentation change.*
