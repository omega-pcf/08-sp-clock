# DEC-001 — the author's rulings on the WIT-001 decision gates

| Field | Value |
|---|---|
| **id** | `DEC-001` |
| **title** | Rulings of the operator on the 18 judgement rows (G1–G18) of WIT-001 |
| **status** | ruled — to be applied by W5, which rewrites WIT-001's rows rather than appending |
| **date** | 2026-12-15 |
| **version** | 1.0 |
| **scope** | What was decided, in what words, and the one interpretation this record adds; nothing here is applied yet |

## 1. The rulings (the operator's words)

**A.1 — structural rows G1–G4.** «a.1: g1-g4 si todo.» — the four ★ options are
approved as written: the page-1 legend is dropped and the alphabet glossed at the first
body mark (G1); the `Where; tier` column of the criteria table loses its status half and
the header its `; tier` (G2); the caption mark moves to the body sentence (G3); the
`Tiers and reproducibility` subsection is re-titled and rewritten whole to witness
language, resolving the undefined `[S]` (G4).

**A.2 — the alphabet gate G5.** «a2: c) todo incluyendo conciliar contra cristaline
worldsheet que btw no usamos ese acronimo cw6 internamente aca, es mejor con el id ya
estandarizado que tenemos ya en los cites. es decir conciliarlos en general e ir sobre el
req funcional de ownership y coverage de correctness, que empaten los nombres de los
testigos usados (hubo varios renames).»

Read as four obligations:

1. **option (c)** — a surviving `P` carries a **named artifact** in its bracket, with the
   source beside it (`\witness[name]{P}~in~\cite{key}`);
2. **the acronym `CW6` is not the name** — the source is cited with the family's
   standardized id (the id already in the family's cites; `02-odd-zeta` carries the same
   record as `gonzalez26cw` while 08 carries `CW6`);
3. **reconcile generally** — every cite id and every witness name is checked against the
   family and against the corpus, not just the seven imported statements;
4. **the functional requirement governs**: a name must be **owned** by the artifact that
   holds the proof and must **cover** the correctness of the claim, and the names must
   **match reality** — several renames have happened, so a name is looked up, never
   recalled.

**A.3 — the wording rows G6–G18.** «a.3 en general bien, tratando de no modificar
provenance en sentido del claim y que se sienta integrado en terminos de que no rompa el
hilo discursivo, quizas requiriendo ligeros refactor gramaticales. admite ligera
creatividad en eso, en la parte gramatical pero no en cambios de claim o tipo de claim.»

Read as: the ★ wordings are approved in general; the grammar may be refactored lightly,
with slight creativity, so the result reads as integrated prose and does not break the
discursive thread; **the provenance in the sense of the claim, the claim itself and the
kind of claim never change** — a mark may be reworded, never reclassified silently and
never re-scoped.

## 2. The interpretation this record adds (flagged, not ruled)

Option (c) as the report defines it covers the seven imported statements; the operator
wrote «todo». This record reads *todo* as **every `P` names its owning artifact**, which
yields three dispositions, none of which changes a claim:

| disposition | applies to | form |
|---|---|---|
| external declaration | the 7 imported statements, if WIT-002's coverage verdict is `COVERS` | `\witness[<decl>]{P}~in~\cite{<family id>}` |
| the suite's own check | an own claim whose test is **symbolic** — the manuscript's own `[S]`→`P` mapping at `main.tex:667–668` | `\witness[\testref{id}]{P}` |
| prose | any site with no owning artifact, or a coverage verdict below `COVERS` | mark dropped, its adjacent `\cite` kept, sentence grammatical |

A site whose only artifact is **numeric** would need a class change to be named, and a
class change is exactly what A.3 forbids without asking — so those sites were **listed
for the operator**. WIT-002 produced the per-site artifact class, and the operator ruled
the same day: **the ten numeric sites become `N` with the test named in the bracket**,
recorded in `HAND-001`, which supersedes this deferral.

## 3. What these rulings unblock

- **W1** (macro port) — dispatched 2026-12-15.
- **WIT-002** (cite ids + declaration names + ownership/coverage + artifact class) —
  dispatched 2026-12-15.
- **W2** — the 9 L/R deletions that do not depend on G5 may run as soon as W1 lands; the
  4 imported closers wait for WIT-002's coverage verdicts.
- **W3** — the binding reading (`OK`/`PART`/`BAD`) now uses WIT-002's artifact class as
  its first evidence.
- **W5** — applies the rows of §1 above in one editing pass and rewrites WIT-001's gate
  table with the ticks.

Closed since this record was written: W1's commit type was declared `feat(paper)` by
the wave (the port adds macro content); the `P` sites below `COVERS` go to prose by the
table of §2; the ten numeric sites were ruled `N` in `HAND-001`; and the seven flagged
cite keys were answered by the operator (Puerta A of 2026-12-15).

## Related documents

- `20261215_WIT-001_tiers_to_witness_migration_map.md` — the gates this record answers.
- `20261215_WIT-002_witness_names_and_cite_ids.md` — the evidence table for §2 (in flight
  when this record was written).
