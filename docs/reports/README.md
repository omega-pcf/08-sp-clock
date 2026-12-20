# docs/reports/ — specific reports

| Field | Value |
|---|---|
| **Document** | `docs/reports/README.md` |
| **Status** | In force |
| **Version** | 1.0 (generic template + local index) |
| **Date** | 2026-11-17 |
| **Scope** | The reports convention of the family: what a report is, how it is named and headed, and the index of the reports of *this* repository |

Reports are the *specific* material of the documentation: per-site
inventories, decision logs, verdict tables, audits and incident records
tied to one repository state. The generic, portable documents live one
level up in `docs/` (`README.md`, `architecture.md`, `citations.md`,
`figures.md`, `installation.md`, `style-guide.md`, `usage.md`,
`witness-contract.md`, `style/grammar.md`); a report is what a generic
rule *refers to* for its concrete instances. Anything tied to one
repository state goes here — never to a document at the `docs/` root: the
applied inventory of the placement criterion, the counters, the verdicts
and the pending rows are archived here, and the documents at the `docs/`
root are rules and rationale only.

## Naming

`YYYYMMDD_<ID>_<slug>.md` — ISO date of the report, stable id, slug in
kebab-case. The id is `<AREA>-<NNN>` with a sequence number that never
reuses a retired number; the area names the concern, e.g. `DEC`
(decisions), `WIT` (witness), `FIG` (figures), `AUD` (audits), `CIT`
(citations), `MRG` (merges), `SEC` (sections). A proposal that changes
the pipeline or a shared artifact is not a report: it is a specification
under `docs/specs/`, same naming, `SPEC-NNN` id.

## Report header

Every report opens with its title and an ISO field table:

```markdown
# <Title>

| Field | Value |
|---|---|
| **id** | `AREA-001` |
| **title** | <full title> |
| **status** | <applied / report only / snapshot / pending — the honest state> |
| **date** | YYYY-MM-DD |
| **version** | 1.0 |
```

A scope paragraph follows, naming the repository and, where relevant, the
commit the report was written from. Statuses are never optimistic: a
report that changed nothing says `report only`, and a row left to the
author says so.

## Index

The index of the reports of this repository is the table at the end of
this file, under *Reports of this repository*. Its columns are
`id · title · status · date · file`, one row per report, ordered by date.

## Snapshots

Reports are snapshots: their line numbers refer to the manuscript as
written and move with concurrent editing; the sentence tail (or the id)
identifies each site. A report is never edited to follow the manuscript —
a later state is a later report.

---

## Template for a new report

```markdown
# <Title>

| Field | Value |
|---|---|
| **id** | `AREA-001` |
| **title** | <full title> |
| **status** | <honest state> |
| **date** | YYYY-MM-DD |
| **version** | 1.0 |

**Scope.** <what this report holds, which repository, which commit if it
matters, and what it deliberately does not touch.>

<Body: the inventory, the table, the verdicts, the incident — with the
evidence and the method.>

---

## Related documents

- `docs/witness-contract.md` §6 — the generic rule this report instantiates (`docs/citations.md` §8 is only its index).
- `docs/witness-contract.md` — why the device exists.
```

---

## Reports of this repository

| id | title | status | date | file |
|---|---|---|---|---|
| `SCF-001` | Scaffold of 08-sp-clock: donor, method, layout and gate status | applied | 2026-12-14 | [20261214_SCF-001_scaffold_and_gate_status.md](20261214_SCF-001_scaffold_and_gate_status.md) |
| `MRG-001` | Plan for the class and bibliography conversion of `main.tex` | plan — nothing applied | 2026-12-14 | [20261214_MRG-001_class_and_bibliography_conversion_plan.md](20261214_MRG-001_class_and_bibliography_conversion_plan.md) |
| `CIT-001` | The 49 reference records of `citation.csl.json` and their three-pass verification | applied | 2026-12-14 | [20261214_CIT-001_49_record_verification.md](20261214_CIT-001_49_record_verification.md) |
| `WIT-001` | Tiers → witness migration map: census of the 65 marks, the L/R alphabet consequence, the id supply and the wave plan | map — nothing applied | 2026-12-15 | [20261215_WIT-001_tiers_to_witness_migration_map.md](20261215_WIT-001_tiers_to_witness_migration_map.md) |
| `DEC-001` | The operator's rulings on the 18 judgement rows of WIT-001, with the one interpretation they add | ruled — to be applied by W5 | 2026-12-15 | [20261215_DEC-001_wit001_author_rulings.md](20261215_DEC-001_wit001_author_rulings.md) |
| `WIT-002` | The cite-id reconciliation, the imported declaration names with coverage verdicts and the artifact class of every P site | report — 3 renames proposed, 7 keys flagged, 10 sites listed for a class ruling | 2026-12-15 | [20261215_WIT-002_witness_names_and_cite_ids.md](20261215_WIT-002_witness_names_and_cite_ids.md) |
| `HAND-001` | The ten numeric P sites become N with the test named — handoff to the main author | ruled — to be applied by W5 | 2026-12-15 | [20261215_HAND-001_numeric_p_sites_witness_N.md](20261215_HAND-001_numeric_p_sites_witness_N.md) |
| `WIT-003` | The binding reading for every bracket W5 prints: verdicts, chosen ids, pin delta and post-W5 counters | report — 10 OK, 14 PART, 1 BAD; pins 47 → 52 | 2026-12-15 | [20261215_WIT-003_binding_readings.md](20261215_WIT-003_binding_readings.md) |
| `WIT-004` | The confinement claim traced into 03's manuscript and Lean corpus, with the recovered id and eleven surfaced mismatches | applied — G10 now `[colour_gap_pos]{P}` | 2026-12-16 | [20261216_WIT-004_g10_confinement_witness.md](20261216_WIT-004_g10_confinement_witness.md) |
| `DEC-002` | Who owns date-released: the writers, the documents that disagree, the CFF and Zenodo research, and three options | applied — Option A landed 2026-12-17 (Part 5); Q5, Q6 open | 2026-12-16 | [20261216_DEC-002_build_date_semantics_plan.md](20261216_DEC-002_build_date_semantics_plan.md) |
| `MRG-002` | The incoming author provenance: the diff of the four files, the conflict map and the W0–W8 application order | applied — W0–W8 landed 2026-12-16/17 (§6); Q3 open, WIT-005 §G handed off | 2026-12-16 | [20261216_MRG-002_incoming_author_provenance_merge_plan.md](20261216_MRG-002_incoming_author_provenance_merge_plan.md) |
| `WIT-005` | The 72 remaining `	ier` marks and the 52 uncited pins, re-applied | map — applied by W7 (`c5f22a5`); its nine §G items handed off in MRG-002 §6 | 2026-12-16 | [20261216_WIT-005_marks_and_pins_reapplication.md](20261216_WIT-005_marks_and_pins_reapplication.md) |
| `WIT-006` | Q6 applied site by site: the fresh census of the remaining unsupported marks, the per-site verdicts, the four prose repairs and the gloss check | applied — 0 unsupported-class marks in the tree; 4 lines of `main.tex` repaired; 2 rows left open | 2026-12-19 | [20261219_Q6_prose_return_of_unsupported_marks.md](20261219_Q6_prose_return_of_unsupported_marks.md) |
| `CIT-002` | The 61 reference records and their registry verification: the field-by-field pass, the embedded `Registry check` clauses, the five negative DOI searches and the offline gate | applied — 61/61 clauses embedded, 0 material mismatches | 2026-12-20 | [20261220_CIT-002_61_record_registry_verification.md](20261220_CIT-002_61_record_registry_verification.md) |

