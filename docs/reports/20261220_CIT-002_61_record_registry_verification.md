# The 61 reference records of `citation.csl.json` and their registry verification (CIT-002)

| Field | Value |
|---|---|
| **id** | `CIT-002` |
| **title** | The 61 reference records of `citation.csl.json` and their registry verification |
| **status** | applied |
| **date** | 2026-12-20 |
| **version** | 1.0 |

## Scope and method

This is the FIRST APPLICATION of the documented citation-verification
process (operator ruling of 2026-12-18), whose procedure now lives in the
family skill reference `references/csl-validation.md` § *Registry
verification* and whose machine half is `scripts/tasks/verify-citations.ts`.
The practice it formalises is the one CIT-001 already executed for the
records delivered on 2026-12-14: a per-row table of authority URLs and
verdicts, plus registry statements embedded in each record's `note`.

Every one of the **61** records was verified in one pass on **2026-12-20**:

1. **Resolve.** A `10.5281/`/`10.48550/` DOI is queried at DataCite
   (`https://api.datacite.org/dois/<doi>`); every other `10.x` DOI at
   Crossref (`https://api.crossref.org/works/<doi>`); a record without a DOI
   goes to the negative title search.
2. **Compare field by field**: `title` (Crossref's `title` + `subtitle`
   joined before comparing; case and punctuation are representation), the
   `author` family sequence (a prefix of the register's list is the
   "et al." citation), the `issued` year against every year the register
   publishes (print, online, issued, created), `container-title` (case and
   abbreviation are representation), `volume`/`issue`/`page` with the kept
   conventions (JHEP style, article-number in `page`, start-page-only,
   zero-padding), and `type` through the closed Crossref→CSL map.
3. **Embed the evidence** in the record's `note`, one clause per record:
   `Registry check: <Authority>, 2026-12-20; <verdict>.` — the exact format
   is specified in the process document; the five no-DOI rows carry
   `no DOI record (negative title search)`, the other 56 carry
   `fields match`.
4. **Gate**: `pnpm run csl:verify` re-checks the clauses against the
   records' own fields offline, inside `validate` after `csl:check`.

Transport and politeness: the batch ran through the public REST APIs at one
request per 1.1 s, one retry after a wait on a transient failure, and a
600 s runtime budget; **every record received an answer — 0 blocked, 0
retries exhausted**. `donsetch search` ran as the second path over the five
no-DOI rows (its results are itemised below); the second path was not needed
for a fetch, so `bladebro` was not used. **No record field was edited by
this wave** — the only change to `citation.csl.json` is the embedded clause
(and the derived `src/bibliography.bib` and `CITATION.cff` that carry the
note onward).

## Counts

| Quantity | Value |
|---|---|
| records verified | 61 of 61 |
| records with a DOI | 56 — all resolve in the register that owns the identifier |
| MATCH (fields match, benign representation differences only) | **56** |
| records without a DOI | 5 — negative at Crossref **and** DataCite by title, corroborated by `donsetch` |
| **material mismatches** | **0** |
| blocked (no answer from a register) | 0 |
| clauses embedded | 61, dated 2026-12-20 |
| record fields changed | 0 |

Benign (representation) differences observed, never discrepancies: `issued`
year matching a non-print register date 23 rows (most registers deposit no
print date), title case/punctuation 20 rows, page representation
(article-number, start-page-only, padding) 16 rows, JHEP volume convention 5
rows (AMPS13, BCHM13, HS98, KS00, Str98).

## Pass 1 — per-row verdicts

| key | verdict | authority | findings |
|--- | --- | --- | --- |
| gonzalez26ds | NO-DOI-NEGATIVE | https://api.crossref.org/works?query.bibliographic=One%20object%20instead%20of%20a%20choice%20of%20vacuum%20to%20put%20the%20observer%20in%20de%20Sitter%20space&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=One%20object%20instead%20of%20a%20choice%20of%20vacuum%20to%20put%20the%20observer%20in%20de%20Sitter%20space&page[size]=5 | negative (top hits rejected on title/year): Crossref 10.14711/thesis-991012615466003412 "Nature of the vacuum in de Sitter and flat space" (?) \| Crossref 10.1088/1126-6708/2002/07/040 "Inflation, holography, and the choice of vacuum in de Sitter space" (2002) \| Crossref 10.1007/978-94-010-0211-0_40 "Observer Complementarity In De Sitter Space" (2003) |
| AKL11 | MATCH | https://api.crossref.org/works/10.1016/j.physletb.2011.08.075 | none |
| AMPS13 | MATCH | https://api.crossref.org/works/10.1007/JHEP02(2013)062 | volume (benign), page (benign) |
| Ban20 | MATCH | https://api.crossref.org/works/10.3389/fphy.2020.00111 | title (benign), issued (benign), page (benign) |
| BCHM13 | MATCH | https://api.crossref.org/works/10.1007/JHEP08(2013)060 | volume (benign), page (benign) |
| BC94 | MATCH | https://api.crossref.org/works/10.1103/PhysRevLett.72.3439 | issued (benign) |
| BH86 | MATCH | https://api.crossref.org/works/10.1007/BF01211590 | title (benign) |
| BR00 | MATCH | https://api.crossref.org/works/10.1103/PhysRevD.62.043008 | issued (benign), page (benign) |
| Bos17 | MATCH | https://api.crossref.org/works/10.1103/PhysRevLett.119.240401 | title (benign), issued (benign), page (benign) |
| BD82 | MATCH | https://api.crossref.org/works/10.1017/CBO9780511622632 | none |
| BW76 | MATCH | https://api.crossref.org/works/10.1063/1.522898 | none |
| Car86 | MATCH | https://api.crossref.org/works/10.1016/0550-3213(86)90552-3 | none |
| CMO24 | MATCH | https://api.crossref.org/works/10.1088/1361-6382/adcdba | none |
| COW75 | MATCH | https://api.crossref.org/works/10.1103/PhysRevLett.34.1472 | title (benign), issued (benign) |
| gonzalez26cw | MATCH | https://api.datacite.org/dois/10.5281/zenodo.21343602 | none |
| DeserLevin1997 | MATCH | https://api.crossref.org/works/10.1088/0264-9381/14/9/003 | none |
| dB25 | MATCH | https://api.crossref.org/works/10.1051/anphys/192510030022 | title (benign) |
| Dio87 | MATCH | https://api.crossref.org/works/10.1016/0375-9601(87)90681-5 | none |
| Dio89 | MATCH | https://api.crossref.org/works/10.1103/PhysRevA.40.1165 | issued (benign) |
| Don21 | MATCH | https://api.crossref.org/works/10.1038/s41567-020-1008-4 | none |
| FFF16 | MATCH | https://api.crossref.org/works/10.1515/9781400880287 | none |
| GB22 | MATCH | https://api.crossref.org/works/10.1116/5.0070018 | page (benign) |
| GH77 | MATCH | https://api.crossref.org/works/10.1103/PhysRevD.15.2738 | issued (benign), page (benign) |
| HPF19 | MATCH | https://api.crossref.org/works/10.1088/1367-2630/ab104a | none |
| Haw88 | MATCH | https://api.crossref.org/works/10.1103/PhysRevD.37.904 | issued (benign) |
| Haw05 | MATCH | https://api.crossref.org/works/10.1103/PhysRevD.72.084013 | issued (benign), page (benign) |
| HS98 | MATCH | https://api.crossref.org/works/10.1088/1126-6708/1998/07/023 | issued (benign), volume (benign), page (benign) |
| Jac95 | MATCH | https://api.crossref.org/works/10.1103/PhysRevLett.75.1260 | title (benign), issued (benign) |
| JZ85 | MATCH | https://api.crossref.org/works/10.1007/BF01725541 | none |
| Kie26 | MATCH | https://api.crossref.org/works/10.1103/hn78-7xx3 | issued (benign), page (benign) |
| KR24 | MATCH | https://api.crossref.org/works/10.31389/pop.100 | title (benign), page (benign) |
| KS00 | MATCH | https://api.crossref.org/works/10.1088/1126-6708/2000/08/052 | issued (benign), volume (benign), page (benign) |
| Kov15 | MATCH | https://api.crossref.org/works/10.1038/nature16155 | none |
| Lan13 | MATCH | https://api.crossref.org/works/10.1126/science.1230767 | title (benign) |
| Lit04 | MATCH | https://api.crossref.org/works/10.1103/PhysRevLett.92.201301 | title (benign), issued (benign), page (benign) |
| Mal98 | MATCH | https://api.crossref.org/works/10.4310/ATMP.1998.v2.n2.a1 | title (benign) |
| MAQRO | MATCH | https://api.crossref.org/works/10.1007/s10686-012-9292-3 | none |
| ML98 | MATCH | https://api.crossref.org/works/10.1016/S0167-2789(98)00054-2 | none |
| MaldacenaSusskind13 | MATCH | https://api.crossref.org/works/10.1002/prop.201300020 | none |
| MT45 | NO-DOI-NEGATIVE | https://api.crossref.org/works?query.bibliographic=The%20uncertainty%20relation%20between%20energy%20and%20time%20in%20non-relativistic%20quantum%20mechanics&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=The%20uncertainty%20relation%20between%20energy%20and%20time%20in%20non-relativistic%20quantum%20mechanics&page[size]=5 | negative (top hits rejected on title/year): Crossref 10.1007/978-3-642-74626-0_8 "The Uncertainty Relation Between Energy and Time in Non-relativistic Quantum Mechanics" (1991) \| Crossref 10.1201/9780203643204-40 "1 On the Uncertainty Relation between Time and Energy" (2004) \| Crossref 10.1201/9780203643204.ch13a "On the Uncertainty Relation between Time and Energy" (2004) |
| NPT96 | MATCH | https://api.crossref.org/works/10.1142/S0217979296000611 | title (benign) |
| Pag93 | MATCH | https://api.crossref.org/works/10.1103/PhysRevLett.71.1291 | issued (benign) |
| Pen96 | MATCH | https://api.crossref.org/works/10.1007/BF02105068 | title (benign) |
| Pen14 | MATCH | https://api.crossref.org/works/10.1007/s10701-013-9770-0 | title (benign) |
| Pen14b | MATCH | https://api.crossref.org/works/10.1007/s10701-013-9763-z | title (benign) |
| Pen03 | NO-DOI-NEGATIVE | https://api.crossref.org/works?query.bibliographic=On%20the%20instability%20of%20extra%20space%20dimensions&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=On%20the%20instability%20of%20extra%20space%20dimensions&page[size]=5 | negative (top hits rejected on title/year): Crossref 10.1007/978-0-387-77638-5_6 "The Role of Extra Space Dimensions in String Theory" (2009) \| Crossref 10.1007/978-0-387-77638-5_12 "The Popular View of Extra Dimensions" (2009) \| Crossref 10.1007/978-0-387-77638-5_5 "Why Higher Space or Time Dimensions?" (2009) |
| Pen26 | MATCH | https://api.crossref.org/works/10.1088/1742-6596/3189/1/012003 | title (benign) |
| PZCB15 | MATCH | https://api.crossref.org/works/10.1038/nphys3366 | title (benign) |
| Reu98 | MATCH | https://api.crossref.org/works/10.1103/PhysRevD.57.971 | issued (benign) |
| RR04 | NO-DOI-NEGATIVE | https://api.crossref.org/works?query.bibliographic=The%20Road%20to%20Reality%3A%20A%20Complete%20Guide%20to%20the%20Laws%20of%20the%20Universe&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=The%20Road%20to%20Reality%3A%20A%20Complete%20Guide%20to%20the%20Laws%20of%20the%20Universe&page[size]=5 | negative (top hits rejected on title/year): Crossref 10.1063/1.2186285 "The Road to Reality: A Complete Guide to the Laws of the Universe" (2006, review) \| Crossref 10.1007/bf02986886 "The road to reality: a complete guide to the laws of the universe" (2006, review) \| Crossref 10.1007/bf02986885 "The road to reality: a complete guide to the laws of the universe" (2006, review) |
| RS99 | MATCH | https://api.crossref.org/works/10.1103/PhysRevLett.83.3370 | title (benign), issued (benign) |
| RS05 | MATCH | https://api.crossref.org/works/10.1088/1475-7516/2005/09/012 | issued (benign), page (benign) |
| RZ10 | MATCH | https://api.crossref.org/works/10.1103/PhysRevLett.105.020404 | title (benign), issued (benign), page (benign) |
| Sak68 | NO-DOI-NEGATIVE | https://api.crossref.org/works?query.bibliographic=Vacuum%20quantum%20fluctuations%20in%20curved%20space%20and%20the%20theory%20of%20gravitation&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Vacuum%20quantum%20fluctuations%20in%20curved%20space%20and%20the%20theory%20of%20gravitation&page[size]=5 | negative (top hits rejected on title/year): Crossref 10.1023/a:1001947813563 "Vacuum Quantum Fluctuations in Curved Space and the Theory of Gravitation" (2000) \| Crossref 10.1023/a:1001995729492 "Editor's Note: Vacuum Quantum Fluctuations in Curved Space and the Theory of Gravitation" (2000) \| Crossref 10.1070/pu1991v034n05abeh002498 "Vacuum quantum fluctuations in curved space and the theory of gravitation" (1991) |
| Sch05 | MATCH | https://api.crossref.org/works/10.1103/RevModPhys.76.1267 | issued (benign) |
| SSS19 | MATCH | https://api.datacite.org/dois/10.48550/arXiv.1903.11115 | none |
| Str98 | MATCH | https://api.crossref.org/works/10.1088/1126-6708/1998/02/009 | issued (benign), volume (benign), page (benign) |
| SW98 | MATCH | https://api.datacite.org/dois/10.48550/arXiv.hep-th/9805114 | title (benign) |
| TE30 | MATCH | https://api.crossref.org/works/10.1103/PhysRev.36.1791 | title (benign), issued (benign) |
| Unr76 | MATCH | https://api.crossref.org/works/10.1103/PhysRevD.14.870 | issued (benign) |
| Zur09 | MATCH | https://api.crossref.org/works/10.1038/nphys1202 | none |

Counts: **MATCH 56 · NO-DOI-NEGATIVE 5 · material mismatch 0 · blocked 0** (total 61).

## Review notes (what the automated row needed before it was trusted)

- **MAQRO — a false mismatch, resolved in the comparator, not in the
  record.** The first live pass read Crossref's `title` alone —
  `Macroscopic quantum resonators (MAQRO)` — and judged the record's complete
  title a truncation. The register deposits the subtitle in its own field;
  the record's title is exactly `title: subtitle`
  (`… (MAQRO): Testing quantum and gravitational physics with massive
  mechanical resonators`), i.e. the corrected, full title of the earlier
  `fix(citation): complete the MAQRO title`. The comparator now joins the two
  fields (both registers), the pass was re-run, and MAQRO is CONFIRMED; the
  record was never edited. A direct re-fetch of the DOI in this pass confirms
  the payload: `title` = `Macroscopic quantum resonators (MAQRO)`,
  `subtitle` = `Testing quantum and gravitational physics with massive
  mechanical resonators`.
- **The benign classes were read, not swallowed.** Every row's benign
  differences are printed in the table above; the classes are the four the
  process document declares as representation (case/punctuation titles, the
  year of a register that deposits no print date, page encodings, the JHEP
  volume style). No author-sequence, venue or year conflict exists in any
  row — those would be material and would have been reported as findings.
- **Identity spot-checks:** `10.1007/bf02986886` (a title-identical RR04
  candidate) was fetched directly: a *Mathematical Intelligencer* review by
  Lisker, 2006 — a review OF the book, rejected as a different artefact, not
  a DOI for it. The two DataCite arXiv rows (SSS19, SW98) were re-read for
  their creator lists (three and two creators, years 2019/1998) so their
  author comparison is known to have run, not skipped.

## Mismatches: none to fix, one open thread to report

No record disagrees with its register at any material field, so this wave
fixes nothing and reports no wrong record. Two observations stay on record:

1. **gonzalez26ds (the in-preparation companion manuscript)** — the
   registers hold no record (the clause says so), and the second path found
   the family's own site quoting the manuscript with a SUBTITLE the record
   does not carry ("One object instead of a choice of vacuum to put the
   observer in de Sitter space: From wormholes, black holes and baby
   universes to the criteria …"), plus a Zenodo record of a *different* work
   quoting the title in its text. The record keeps the title the manuscript's
   own `\bibitem` carries; the subtitle thread is left for the author's
   ruling, never applied here.
2. **The clauses are evidence, not print.** This repository's manuscript
   still ends in a hand-written `thebibliography` (the `\\printbibliography`
   port of CIT-001 §Scope was superseded when the author's round landed its
   own block), so the embedded clauses do not appear in the rendered PDF
   today; in a repository whose bibliography is generated from
   `citation.csl.json` the clause prints as part of the note, which is why
   the process document restricts it to a scholarly remark.

## The five records without a DOI — the negative searches in full

Each row ran THREE routes; every candidate is named with its rejection
reason, and no DOI was added to any record.

- **gonzalez26ds** (in-preparation manuscript, 2026): Crossref bibliographic
  query and DataCite title query — top hits unrelated (a thesis and a 2002
  journal article on de Sitter vacua, a 2003 book chapter on observer
  complementarity); `donsetch search` on the exact title — the family's own
  site, a Zenodo record of another work quoting the title, presentation
  pages; **no deposit in either register** (CIT-001's `UNVERIFIABLE`
  verdict becomes a dated negative).
- **MT45** (Mandelstam–Tamm 1945): the identical-title Crossref hit is the
  1991 Springer *Selected Papers* chapter `10.1007/978-3-642-74626-0_8`
  (1991 ≠ 1945 — rejected, as CIT-001 rejected it); two 2004 book chapters
  on time–energy uncertainty are other works; `donsetch search` returns the
  same Springer chapter. **No DOI for the 1945 original.**
- **Pen03** (2003 CUP chapter): top hits are unrelated chapters of a 2009
  Springer volume; `donsetch search` corroborates the chapter at CERN CDS
  record 862516 and INSPIRE literature/608935 (conference volume, 2002/2003,
  no chapter DOI) — the same authorities CIT-001 used. **No DOI exists.**
- **RR04** (Penrose, *The Road to Reality*, 2004): all three
  title-identical Crossref hits are REVIEWS of the book —
  `10.1063/1.2186285` (Am. J. Phys.), `10.1007/bf02986886` and
  `10.1007/bf02986885` (Math. Intelligencer, Lisker, 2006; identity fetched
  this pass) — rejected on artefact and year; `donsetch search` returns
  retail/catalog pages (the Jonathan Cape/Vintage editions) and no register
  record. **No DOI for the book.**
- **Sak68** (Sakharov 1967/1968 translation): the identical-title Crossref
  hits are reprints — `10.1023/a:1001947813563` (Gen. Rel. Grav. 2000),
  `10.1023/a:1001995729492` (its editor's note, 2000),
  `10.1070/pu1991v034n05abeh002498` (Sov. Phys. Usp. 1991) — all three
  already rejected in the record's own note; `donsetch search` returns a
  scan of the 1967 Dokl. original (pages 70–71) and INSPIRE — corroborating
  the work, not a DOI. **No DOI for the cited translation.**

## The gate and its probes

`pnpm run csl:verify` (`scripts/tasks/verify-citations.ts --check`, wired
into `validate` after `csl:check`) is offline and proves CONSISTENCY of the
embedded evidence with each record's own fields: exactly one well-formed
clause per record, authority equal to the register the identifier belongs to
(`10.5281`/`10.48550` → DataCite, other `10.x` → Crossref, no DOI → both),
verdict tied to DOI presence, ISO date not in the future, closed verdict
vocabulary. Probes executed:

| probe | result |
|---|---|
| the file BEFORE stamping (positive control of the anti-vacuity) | **61 of 61 records red, exit 1** |
| one clause deleted | `Ban20: no Registry check clause …` — exit 1 |
| DataCite record's authority rewritten to Crossref | `gonzalez26cw: clause names Crossref but … belongs to DataCite` — exit 1 |
| clause date moved to 2027-01-01 | `date 2027-01-01 is in the future (today 2026-12-20)` — exit 1 |
| record's DOI removed under a `fields match` clause | two errors (authority + verdict vs DOI presence) — exit 1 |
| a second clause appended | `carries 2 registry clauses; exactly one is allowed` — exit 1 |
| the pristine file (negative control) | 61 items, 0 problems, exit 0 |

The gate never fetches; the live pass is manual and stays out of every
build. The refresh rule (re-verify a record when it changes) is procedural
and is carried by the wave review — the offline gate cannot see a stale
clause, a blind spot stated in the process document.

## Gates run on this wave (all exit 0)

| gate | output |
|---|---|
| `pnpm run csl:check` | `[csl] citation.csl.json: 61 items — 0 error(s), 0 warning(s) ✓` |
| `pnpm run csl:verify` | `[verify-citations] citation.csl.json: 61 items — 0 problem(s) ✓` |
| `pnpm run preprint-notes:check` | `up to date (version 0.4.0)` |
| `pnpm run test:build` | `tests 47 · pass 45 · fail 0 (2 skipped)` |
| `pnpm run validate` (memory-capped: `timeout --signal=KILL 1200 systemd-run --user --scope -p MemoryMax=5G`) | exit 0 — selfcitations:check, parity, counts:check, inventory:check, manifest:check, csl:check, csl:verify, type-check, test:build, verify:py (76 passed), verify:lean (lake build completed, 18248 jobs) |

## Derived artifacts

`src/bibliography.bib` and `CITATION.cff` were regenerated by the citation
sync (the note travels into the `.bib` `note` field and into the CFF
`references[].notes`); `.zenodo.json` came back byte-identical, and no PDF
was rebuilt (the manual `thebibliography` is what renders, and the note is
not part of it).

## Open

- **Propagation**: the process document lives in the shared skill, so the
  procedure is already family-wide; `docs/citations.md` §4 step 1 would gain
  one sentence naming the process and the clause — that file is PINNED
  family-wide, so the edit is a propagation wave and is NOT done here.
  `scripts/tasks/verify-citations.ts` enters `scripts/shared-files.json`
  (with a repin in every repository) only in the wave that propagates the
  script itself.
- The gonzalez26ds subtitle on the family's own site (mismatch observation 1)
  waits for the author's ruling.
- CIT-001's carried-open row (Bos17's note naming a second DOI) is untouched
  by this pass: the companion paper's DOI in the note still differs from the
  record's own `DOI` field by design — two works, one printed line.
