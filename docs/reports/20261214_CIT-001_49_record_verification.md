# The 49 reference records of `citation.csl.json` and their three-pass verification

| Field | Value |
|---|---|
| **id** | `CIT-001` |
| **title** | The 49 reference records of `citation.csl.json` and their three-pass verification |
| **status** | applied |
| **date** | 2026-12-14 |
| **version** | 1.0 |

## Scope and method

The delivered manuscript carried a hand-written `thebibliography` of 49
`\bibitem` entries; every entry is now one record of
`citation.csl.json`, in the manuscript's own order (commit
`feat(citations): add the 49 manuscript references`), and the manuscript
prints its bibliography through `\printbibliography`.

Every record was authored BY HAND from its `\bibitem` text — never
parsed — in three parallel shards of contiguous bibitem order, and
verified against an authority (Crossref for journals and books, DataCite
for the arXiv and Zenodo DOIs, the publisher page or INSPIRE where no
register holds the work) through the donsetch MCP path with bladebro as
the second path. Fetches were serialised per worker; no row was decided
on a fetch that never answered. 23 records started from a sibling's
verified row as a TRIAGE seed and were re-checked against the authority
before being kept. The family's three passes then ran in order: the
per-row pass below, an independent double-check of every record the wave
added, and the correspondence audit against the manuscript's own
sentences.

## Closing audits (executed on the merged file and on the render)

| Audit | Result |
|---|---|
| `csl ids` == `\bibitem` keys, exact and in order | 49 == 49, no duplicate, none missing, none extra |
| distinct `\cite` keys present among the records | 49 of 49 (131 `\cite` calls, 158 key instances) |
| DOIs the `\bibitem`s state vs their records | 19 stated, 19 present, **0 mismatches** |
| DOIs added by verification | 26 |
| records with no DOI, and why | 4 — `ART9` (in preparation), `MT45` (1945, pre-DOI), `Pen03` (2003 chapter, candidate 404), `RR04` (2004 book, pre-DOI) |
| `grep -c '\\entry{' build/main.bbl` | 49 = record count |
| `grep -c 'Citation .* undefined' build/main.log` | 0 |
| rendered bibliography: every record DOI prints exactly once | 45 of 45 (the 3 apparent misses of a raw grep are line-break hyphenations, not absent DOIs) |
| reference order and names in the render | alphabetical (`sorting=nyt`), given names as initials, one DOI per line |
| schema | `csl:check --strict`: 49 items, 0 errors, 0 warnings |

## Pass 1 — per-row metadata and DOI (three shards, bibitem order)

### Shard 1 (17 records)


Every row was checked against an authority, fetches serialised via the donsetch MCP path
(Crossref REST for journal/books, DataCite for the Zenodo preprint); no fetch failed or was
rate-limited, so no row is `blocked:`.

| key | type | title (canonical) | DOI | authority URL | verdict | discrepancies |
|---|---|---|---|---|---|---|
| ART9 | manuscript | One object instead of a choice of vacuum to put the observer in de Sitter space | — | donsetch web search (title query, 0 relevant hits) | UNVERIFIABLE (in-preparation manuscript, 2026; no external record can exist yet; bibitem metadata kept, noted) | none — bibitem says "et al.", so only J. A. González García is nameable; noted in record |
| AMPS13 | article-journal | Black holes: complementarity or firewalls? | 10.1007/JHEP02(2013)062 | https://api.crossref.org/works/10.1007/JHEP02(2013)062 | REUSED (seed from 03-crystalline-worldsheet, authority-checked) | seed lacked a DOI — added; Crossref also lists full given names (Ahmed/Donald/Joseph/James), initials kept to match the bibitem; Crossref's volume is "2013"/issue 2 vs the bibitem's JHEP **02** (2013) 062 — bibitem convention kept (volume "02", page "062") |
| Ban20 | article-journal | Holographic space-time and quantum information | 10.3389/fphy.2020.00111 | https://api.crossref.org/works/10.3389/fphy.2020.00111 | REUSED (seed from 05-kkgt, authority-checked) | identical — Crossref title is title-cased ("Holographic Space-Time and Quantum Information"), sentence case of bibitem kept; article-number 111 = page 111 as in bibitem |
| BC94 | article-journal | Statistical distance and the geometry of quantum states | 10.1103/PhysRevLett.72.3439 | https://api.crossref.org/works/10.1103/PhysRevLett.72.3439 | CONFIRMED | none; issue 22 and page range 3439-3443 taken from Crossref (bibitem gives only 3439) |
| Bos17 | article-journal | Spin entanglement witness for quantum gravity | 10.1103/PhysRevLett.119.240401 | https://api.crossref.org/works/10.1103/PhysRevLett.119.240401 | CONFIRMED | the bibitem packs TWO papers under one key; one record is required, so the record is Bose et al. (240401) and the companion Marletto–Vedral, Phys. Rev. Lett. 119 (2017) 240402 (also authority-checked at 10.1103/PhysRevLett.119.240402) is carried in `note`; all 10 Crossref authors listed (bibitem says "et al.") |
| BD82 | book | Quantum Fields in Curved Space | 10.1017/CBO9780511622632 | https://api.crossref.org/works?query.bibliographic=Quantum+Fields+in+Curved+Space+Birrell+Davies | CONFIRMED | none; Cambridge, publisher and place both from bibitem, year 1982 confirmed by Crossref |
| BW76 | article-journal | On the duality condition for quantum fields | 10.1063/1.522898 | https://api.crossref.org/works?query.bibliographic=On+the+duality+condition+for+quantum+fields+Bisognano+Wichmann | CONFIRMED | candidate DOI 10.1063/1.522837 REJECTED (resolves to G. W. Horndeski, "Conservation of charge and the Einstein–Maxwell field equations", J. Math. Phys. 17 (1980) 1980 — different work); issue 3 and pages 303-321 from Crossref |
| COW75 | article-journal | Observation of gravitationally induced quantum interference | 10.1103/PhysRevLett.34.1472 | https://api.crossref.org/works/10.1103/PhysRevLett.34.1472 | CONFIRMED | none; issue 23 and pages 1472-1474 from Crossref |
| CW6 | article | The Crystalline Worldsheet: A String Theoretical Framework based on 𝔽₁ for the de Sitter observer problem | 10.5281/zenodo.21343602 | https://api.datacite.org/dois/10.5281/zenodo.21343602 | REUSED (seed from 02-odd-zeta, confirmed at DataCite) | seed corrections: `id` gonzalez26cw → CW6; dropped non-CSL `citation-key`; dropped `publisher` "Preprint, Zenodo" (duplicated container-title Zenodo + note); `note` enriched to "Preprint, version 1.3.0, issued 2026-11-27" from DataCite; DataCite confirms title, all four creators, publicationYear 2026, publisher Zenodo |
| DL97 | article-journal | Accelerated detectors and temperature in (anti-) de Sitter spaces | 10.1088/0264-9381/14/9/003 | https://api.crossref.org/works?query.bibliographic=Accelerated+detectors+and+temperature+in+anti+de+Sitter+spaces+Deser+Levin | CONFIRMED | bibitem's arXiv:gr-qc/9706018 not repeated (DOI+issue+page carry the record); issue 9 and pages L163-L168 from Crossref |
| dB25 | article-journal | Recherches sur la théorie des quanta | 10.1051/anphys/192510030022 | https://api.crossref.org/works?query.bibliographic=Recherches+sur+la+theorie+des+quanta+de+Broglie+Annales+de+Physique+1925 | CONFIRMED | Crossref family name "De Broglie" vs bibitem "de Broglie" — bibitem orthography kept; all other fields (Annales de Physique 10 (3) (1925) 22-128) match exactly |
| Dio87 | article-journal | A universal master equation for the gravitational violation of quantum mechanics | 10.1016/0375-9601(87)90681-5 | https://api.crossref.org/works?query.bibliographic=A+universal+master+equation+for+the+gravitational+violation+of+quantum+mechanics+Diosi | CONFIRMED | none; issue 8 and pages 377-381 from Crossref |
| Dio89 | article-journal | Models for universal reduction of macroscopic quantum fluctuations | 10.1103/PhysRevA.40.1165 | https://api.crossref.org/works/10.1103/PhysRevA.40.1165 | REUSED (seed from 05-kkgt, authority-checked) | identical — seed's title, authors, volume 40, issue 3, pages 1165-1174, 1989 and DOI all confirmed by Crossref |
| Don21 | article-journal | Underground test of gravity-related wave function collapse | 10.1038/s41567-020-1008-4 | https://api.crossref.org/works/10.1038/s41567-020-1008-4 | CONFIRMED | issued 2021 (print) as in the bibitem; Crossref online publication was 2020-09-07 — venue year 2021 kept; issue 1 from Crossref |
| FFF16 | book | Fashion, Faith, and Fantasy in the New Physics of the Universe | 10.1515/9781400880287 | https://api.crossref.org/works?query.bibliographic=Fashion+Faith+and+Fantasy+in+the+New+Physics+of+the+Universe+Penrose | CONFIRMED | two other DOIs REJECTED as different editions: 10.2307/jj.14736607 and 10.1515/9780691264318 (both issued 2024, Princeton UP); kept the 2016-09-28 record matching the bibitem's (2016) |
| GB22 | article-journal | Quantum superposition of spacetimes obeys Einstein's equivalence principle | 10.1116/5.0070018 | https://api.crossref.org/works/10.1116/5.0070018 | CONFIRMED | none; article number 015601 in `page` (CSL has no article-number), issue 1 from Crossref; given names kept as initials (Č. Brukner) per bibitem |
| GH77 | article-journal | Cosmological event horizons, thermodynamics, and particle creation | 10.1103/PhysRevD.15.2738 | https://api.crossref.org/works/10.1103/PhysRevD.15.2738 | REUSED (seed from 03-crystalline-worldsheet, authority-checked) | `id` GibbonsHawking77 → GH77 only; otherwise identical — Crossref pages 2738-2751 and issue 10 exist but the seed/bibitem value (page 2738) kept for consistency with the bibliography |

### Corrections made to reuse seeds

- **AMPS13** — added `DOI` `10.1007/JHEP02(2013)062` (absent from the seed; confirmed at Crossref, resolves to this same JHEP article). No other seed field changed.
- **CW6** — `id` `gonzalez26cw` → `CW6` (required by the range); removed `citation-key` (not a CSL field); removed `publisher` `"Preprint, Zenodo"` (it duplicated `container-title` "Zenodo" and `note` "Preprint"); `note` upgraded from "Preprint" to "Preprint, version 1.3.0, issued 2026-11-27" using DataCite's `version` and `dates`. DOI, title, four creators and 2026 confirmed at DataCite.
- **GH77** — `id` `GibbonsHawking77` → `GH77` (required by the range); every other field left as the sibling recorded it and Crossref confirmed it.
- **Ban20** — no change (identical to the seed and to the authority).
- **Dio89** — no change (identical to the seed and to the authority).

### DOIs rejected

- `10.1063/1.522837` (candidate for **BW76**) — resolves to Horndeski, "Conservation of charge and the Einstein–Maxwell field equations", J. Math. Phys. 17 (1980) 1980-1987, not Bisognano–Wichmann. Correct DOI for BW76 is `10.1063/1.522898`.
- `10.1017/CBO9780511622632.005` (candidate for **BD82**) — a chapter *of* the book, not the book itself; the whole-monograph DOI `10.1017/CBO9780511622632` was used instead.
- `10.2307/jj.14736607` and `10.1515/9780691264318` (candidates for **FFF16**) — both are 2024-edition records of the Penrose book; the bibitem cites the 2016 printing, for which `10.1515/9781400880287` (issued 2016-09-28) resolves to the same work.

### Notes on structure

- **Bos17** carries two papers in a single `\bibitem`; CSL allows one work per record, so the record is the first-cited (Bose et al., 240401) and the second (Marletto–Vedral, 240402) is preserved verbatim in `note`. Both DOIs were independently confirmed at Crossref.
- **ART9** is an in-preparation manuscript: no authority record can exist, so it keeps the bibitem metadata with an honest note and is reported `UNVERIFIABLE`.
- Close-out validator (repository tooling, read-only):
  `cd <repository> && pnpm exec tsx scripts/tasks/csl-validate.ts --strict <shard>` →
  `[csl] …/08_shard_1.json: 17 items — 0 error(s), 0 warning(s) ✓` (exit 0).

### Shard 2 (16 records)


All 16 rows verified through the first path (donsetch `web_fetch` against
Crossref / arXiv). Every fetch answered; no row is `blocked`. Fetches were
serialised, one URL at a time.

| key | type | title (canonical) | DOI | authority URL | verdict | discrepancies |
|---|---|---|---|---|---|---|
| HPF19 | article-journal | Exploring the unification of quantum theory and general relativity with a Bose–Einstein condensate | 10.1088/1367-2630/ab104a | https://api.crossref.org/works/10.1088/1367-2630/ab104a | CONFIRMED | none; Crossref adds full given names (Richard, Roger, Ivette) and issue 4 beyond the bibitem |
| Haw88 | article-journal | Wormholes in spacetime | 10.1103/PhysRevD.37.904 | https://api.crossref.org/works/10.1103/PhysRevD.37.904 | REUSED | none; seed identical to Crossref |
| Haw05 | article-journal | Information loss in black holes | 10.1103/PhysRevD.72.084013 | https://api.crossref.org/works/10.1103/PhysRevD.72.084013 | REUSED | none; seed identical to Crossref |
| Jac95 | article-journal | Thermodynamics of spacetime: the Einstein equation of state | 10.1103/PhysRevLett.75.1260 | https://api.crossref.org/works/10.1103/PhysRevLett.75.1260 | REUSED | richer than seed: added DOI, issue 7, page 1260 → 1260-1263 (Crossref); id Jacobson1995 → Jac95; seed's non-standard `container-title-short` not carried |
| JZ85 | article-journal | The emergence of classical properties through interaction with the environment | 10.1007/BF01725541 | https://api.crossref.org/works?query.bibliographic=Joos+Zeh+emergence+of+classical+properties+through+interaction+with+the+environment | CONFIRMED | bibitem gives start page 223 only; Crossref gives 223-243, issue 2, container "Zeitschrift für Physik B Condensed Matter" |
| Kie26 | article-journal | Metrological approach to the emergence of classical objectivity | 10.1103/hn78-7xx3 | https://api.crossref.org/works/10.1103/hn78-7xx3 | REUSED | richer than seed: added DOI, issue 2 (Crossref, published 2026-02-03); id Kiely26 → Kie26; author given names kept as bibitem initials (Crossref confirms Gabriel Landi = G. T. Landi, Steve Campbell = S. Campbell) |
| KR24 | article-journal | On functional freedom and Penrose's critiques of string theory | 10.31389/pop.100 | https://api.crossref.org/works/10.31389/pop.100 | CONFIRMED | no page/article-number deposited in Crossref → field omitted; note records the bibitem's arXiv:2509.21515, whose posting (2025-09) postdates the journal publication (2024-12-11) |
| KS00 | article-journal | Supergravity and a confining gauge theory: duality cascades and χSB-resolution of naked singularities | 10.1088/1126-6708/2000/08/052 | https://api.crossref.org/works/10.1088/1126-6708/2000/08/052 | REUSED | Crossref models the same DOI as volume "2000" / issue "08" / page "052-052"; bibitem's JHEP convention (08 (2000) 052) kept as volume "08", page "052"; seed otherwise identical |
| Kov15 | article-journal | Quantum superposition at the half-metre scale | 10.1038/nature16155 | https://api.crossref.org/works/10.1038/nature16155 | CONFIRMED | bibitem's "T. Kovachy et al." expanded to all 8 authors deposited by Crossref (Kovachy, Asenbaum, Overstreet, Donnelly, Dickerson, Sugarbaker, Hogan, Kasevich) |
| Lan13 | article-journal | A clock directly linking time to a particle's mass | 10.1126/science.1230767 | https://api.crossref.org/works/10.1126/science.1230767 | REUSED | none; seed identical to Crossref (incl. Müller, Holger) |
| Mal98 | article-journal | The large N limit of superconformal field theories and supergravity | 10.4310/ATMP.1998.v2.n2.a1 | https://api.crossref.org/works/10.4310/ATMP.1998.v2.n2.a1 | CONFIRMED | SEED CONFLICT: the 01-hilbert-polya seed was discarded entirely (see corrections below); record follows bibitem + Crossref |
| MAQRO | article-journal | Macroscopic quantum resonators (MAQRO) | 10.1007/s10686-012-9292-3 | https://api.crossref.org/works/10.1007/s10686-012-9292-3 | CONFIRMED | bibitem's "R. Kaltenbaek et al." expanded to the 7 authors; Crossref and arXiv:1201.4756 agree on the list; arXiv journal-ref "Exp. Astron. 34 (2), 123-164 (2012)" matches |
| ML98 | article-journal | The maximum speed of dynamical evolution | 10.1016/S0167-2789(98)00054-2 | https://api.crossref.org/works/10.1016/S0167-2789(98)00054-2 | REUSED | none; seed identical to Crossref |
| MS13 | article-journal | Cool horizons for entangled black holes | 10.1002/prop.201300020 | https://api.crossref.org/works?query.bibliographic=Cool+horizons+for+entangled+black+holes+Maldacena+Susskind | REUSED | richer than seed: added DOI, issue 9, page 781 → 781-811 (Crossref); id MaldacenaSusskind13 → MS13; seed's arXiv URL kept |
| MT45 | article-journal | The uncertainty relation between energy and time in non-relativistic quantum mechanics | — (none) | https://api.crossref.org/works?query.bibliographic=uncertainty+relation+between+energy+and+time+in+non-relativistic+quantum+mechanics+Mandelstam+Tamm | REUSED | seed note re-verified and kept: the 1945 original has no DOI; only Crossref match is a 1991 reprint (rejected below) |
| NPT96 | article-journal | How hot is the de Sitter space? | 10.1142/S0217979296000611 | https://api.crossref.org/works?query.bibliographic=How+hot+is+the+de+Sitter+space+Narnhofer+Peter+Thirring | CONFIRMED | bibitem gives no DOI/page range; Crossref adds DOI, pages 1507-1520, issue 13n14 (issue omitted as non-standard), issued 1996-06-30 |

Verdict counts: **CONFIRMED 7** (HPF19, JZ85, KR24, Kov15, Mal98, MAQRO, NPT96),
**REUSED 9** (Haw88, Haw05, Jac95, Kie26, KS00, Lan13, ML98, MS13, MT45),
**UNVERIFIABLE 0**, **blocked 0**.

### Corrections made to reuse seeds

1. **Mal98 — conflict; seed discarded.** The 01-hilbert-polya seed cited a
   *different publication*: Int. J. Theor. Phys. **38** (1999) 1113-1133,
   DOI 10.1023/A:1026654312961 — not the Adv. Theor. Math. Phys. **2** (1998)
   231-252 article the bibitem cites. It also carried the corrupted title
   *"The Large-ℕ Limit of Superconformal Field Theories and Supergravity"*
   (ℕ substituted for N, title-case mangling) and an abstract full of the same
   ℕ corruption. The bibitem + Crossref (10.4310/ATMP.1998.v2.n2.a1) win: the
   record now has title "The large N limit of superconformal field theories
   and supergravity", container Advances in Theoretical and Mathematical
   Physics, vol. 2, no. 2, pp. 231-252, issued 1998, and the ATMP DOI. Seed's
   ISSN / abstract / `citation-key` fields were not carried.
2. **Jac95** — added DOI 10.1103/PhysRevLett.75.1260, issue "7", page
   "1260" → "1260-1263"; dropped the non-standard `container-title-short`
   field; re-keyed Jacobson1995 → Jac95.
3. **Kie26** — added DOI 10.1103/hn78-7xx3 and issue "2"; re-keyed
   Kiely26 → Kie26.
4. **MS13** — added DOI 10.1002/prop.201300020, issue "9", page
   "781" → "781-811"; re-keyed MaldacenaSusskind13 → MS13.
5. **KS00** — no field changed, but note the modelling mismatch: Crossref
   deposits volume "2000" / issue "08" for this DOI; the bibitem's JHEP
   convention (volume "08", page "052") was kept.
6. Seeds judged **identical** to the authority and copied unchanged (only
   `id` normalised where needed): Haw88, Haw05, Lan13, ML98, MT45.

### DOIs rejected (with reason)

- **10.1007/978-3-642-74626-0_8** (candidate for MT45): a 1991 Springer
  *Selected Papers* reprint chapter, pp. 115-123 — not the 1945
  J. Phys. (USSR) 9, 249 article. Rejected; MT45 carries no DOI.
- **10.1023/A:1026654312961** (seed DOI for Mal98): the Int. J. Theor. Phys.
  38 (1999) 1113-1133 publication of the same text — a different artefact
  from the ATMP article the bibitem cites. Rejected.
- **10.1007/978-3-662-05328-7_3**, **10.1007/978-3-662-03263-3_3** (candidates
  for JZ85): book chapters "Decoherence Through Interaction with the
  Environment" — different works. Rejected in favour of 10.1007/BF01725541.
- **10.1109/cleoe.2011.5943659** (candidate for MAQRO): CLEO/EQEC 2011
  conference paper "Macroscopic quantum resonators in space" — different
  work. Rejected in favour of 10.1007/s10686-012-9292-3.
- **10.22323/1.075.0023**, **10.1103/physrevd.68.086002** (candidates for
  KR24): unrelated papers matching only on "Penrose"/"string theory".
  Rejected in favour of 10.31389/pop.100.

### Close-out

```
$ cd <repository> && pnpm exec tsx scripts/tasks/csl-validate.ts --strict 08_shard_2.json
[csl] 08_shard_2.json: 16 items — 0 error(s), 0 warning(s) ✓
EXIT=0
```

### Shard 3 (16 records)


16 records, bibitem order. All rows fetched from a live authority (one fetch at a
time; no fetch was skipped or fabricated).

| key | type | title (canonical) | DOI | authority URL | verdict | discrepancies |
|---|---|---|---|---|---|---|
| Pag93 | article-journal | Average entropy of a subsystem | 10.1103/PhysRevLett.71.1291 | https://api.crossref.org/works/10.1103/PhysRevLett.71.1291 | REUSED | seed `given` "D. N." → authority full "Don N."; seed's `URL` (doi.org duplicate of the DOI) dropped |
| Pen96 | article-journal | On gravity's role in quantum state reduction | 10.1007/BF02105068 | https://api.crossref.org/works/10.1007/BF02105068 | REUSED | seed `URL` (doi.org duplicate of the DOI) dropped; all other fields identical to Crossref |
| Pen14 | article-journal | On the gravitization of quantum mechanics 1: quantum state reduction | 10.1007/s10701-013-9770-0 | https://api.crossref.org/works/10.1007/s10701-013-9770-0 | CONFIRMED | none (Found. Phys. 44(5) 557-575, 2014 — bibitem matches Crossref exactly) |
| Pen14b | article-journal | On the gravitization of quantum mechanics 2: conformal cyclic cosmology | 10.1007/s10701-013-9763-z | https://api.crossref.org/works/10.1007/s10701-013-9763-z | CONFIRMED | none (Found. Phys. 44(8) 873-890, 2014) |
| Pen03 | chapter | On the instability of extra space dimensions | — | https://inspirehep.net/literature/608935 (book: https://inspirehep.net/literature/637526) | CONFIRMED | enriched from authority: editors (Gibbons, Shellard, Rankin), publisher Cambridge University Press, imprint year 2003, chapter pages 185-201; no chapter DOI exists (see DOI rejections) |
| Pen26 | article-journal | On the curiously retro-causal effects of quantum state reduction in quantum reality | 10.1088/1742-6596/3189/1/012003 | https://api.crossref.org/works/10.1088/1742-6596/3189/1/012003 | CONFIRMED | title as deposited (Crossref/IOP): "On the Curiously Retro-causal Effects of Quantum State Reduction in Quantum Reality" — same words as the bibitem, sentence case kept; none otherwise — key/year agree: venue record is J. Phys.: Conf. Ser. **3189** (2026) 012003, issue 1, published-print 2026-03, so the bibitem's (2026) is the venue year, not just online-first |
| PZCB15 | article-journal | Universal decoherence due to gravitational time dilation | 10.1038/nphys3366 | https://api.crossref.org/works/10.1038/nphys3366 | CONFIRMED | none (Nature Phys. 11(8) 668-672, 2015; Č. Brukner = Časlav Brukner) |
| RR04 | book | The Road to Reality: A Complete Guide to the Laws of the Universe | — | https://api.openalex.org/works/W2798738336 | CONFIRMED | OpenAlex confirms book, Roger Penrose, 2004, no DOI; publisher/place taken from the bibitem (Jonathan Cape, London), which no authority refutes |
| RS99 | article-journal | Large mass hierarchy from a small extra dimension | 10.1103/PhysRevLett.83.3370 | https://api.crossref.org/works/10.1103/PhysRevLett.83.3370 | REUSED | enriched: issue 17 added; bibitem lists only first page 3370, authority gives 3370-3373 |
| RZ10 | article-journal | Quantum Darwinism in an everyday environment: huge redundancy in scattered photons | 10.1103/PhysRevLett.105.020404 | https://api.crossref.org/works/10.1103/PhysRevLett.105.020404 | REUSED | seed identical; seed's `note` "arXiv:1001.3419" independently re-checked against the arXiv API (matches this paper) |
| Sch05 | article-journal | Decoherence, the measurement problem, and interpretations of quantum mechanics | 10.1103/RevModPhys.76.1267 | https://api.crossref.org/works/10.1103/RevModPhys.76.1267 | REUSED | seed `URL` (doi.org duplicate of the DOI) dropped; otherwise identical to Crossref |
| SSS19 | article | JT gravity as a matrix integral | 10.48550/arXiv.1903.11115 | https://arxiv.org/abs/1903.11115 ; https://api.datacite.org/dois/10.48550/arXiv.1903.11115 | REUSED | seed `id` "saad19" → **SSS19**; non-CSL `citation-key` dropped; DataCite arXiv DOI + abs URL added (both resolve to this record); seed's `note` "arXiv:1903.11115" dropped as it duplicates the URL; no journal_ref on arXiv, so 2019 is the preprint year and the record stays a repository `article` |
| SW98 | article | The holographic bound in anti-de Sitter space | 10.48550/arXiv.hep-th/9805114 | https://api.datacite.org/dois/10.48550/arXiv.hep-th/9805114 | REUSED | seed `id` "SusskindWitten98" → **SW98**; seed `given` "E." → authority full "Edward" (Witten); DataCite title case and 1998 match the bibitem |
| TE30 | article-journal | Temperature equilibrium in a static gravitational field | 10.1103/PhysRev.36.1791 | https://api.crossref.org/works/10.1103/PhysRev.36.1791 | CONFIRMED | bibitem gives only first page 1791; authority: Phys. Rev. 36(12) 1791-1798, 1930-12-15, DOI added (bibitem had none) |
| Unr76 | article-journal | Notes on black-hole evaporation | 10.1103/PhysRevD.14.870 | https://api.crossref.org/works/10.1103/PhysRevD.14.870 | CONFIRMED | bibitem gives only first page 870; authority: Phys. Rev. D 14(4) 870-892, 1976, DOI added (bibitem had none) |
| Zur09 | article-journal | Quantum Darwinism | 10.1038/nphys1202 | https://api.crossref.org/works/10.1038/nphys1202 | REUSED | seed `given` "W. H." → authority full "Wojciech Hubert"; seed `URL` (doi.org duplicate of the DOI) dropped; Nature Phys. 5(3) 181-188, 2009 confirmed |

### Corrections made to reuse seeds (8 seeds)

1. **Pag93** — `given` "D. N." → "Don N." (Crossref); removed redundant doi.org `URL`.
2. **Pen96** — removed redundant doi.org `URL`; nothing else changed.
3. **RS99** — added `issue` "17" (Crossref); page range 3370-3373 already in seed and confirmed.
4. **RZ10** — no change to fields; `note` re-verified against arXiv.
5. **Sch05** — removed redundant doi.org `URL`; nothing else changed.
6. **SSS19** — `id` "saad19" → "SSS19"; dropped `citation-key`; added `DOI` 10.48550/arXiv.1903.11115 and `URL` https://arxiv.org/abs/1903.11115; dropped `note` "arXiv:1903.11115" (duplicates the URL).
7. **SW98** — `id` "SusskindWitten98" → "SW98"; `given` "E." → "Edward" (DataCite).
8. **Zur09** — `given` "W. H." → "Wojciech Hubert" (Crossref); removed redundant doi.org `URL`.

No seed field was kept against an authority; no seed was refuted on title, year,
venue, volume or page.

### DOIs rejected / not adopted

- **10.1017/CBO9780511755530** — candidate DOI for the Pen03 edited volume;
  Crossref returned **HTTP 404** (not deposited). Rejected; Pen03 therefore
  carries no DOI. Chapter-level Crossref and OpenAlex searches returned no
  record for "On the instability of extra space dimensions" either, so the
  chapter is verified through INSPIRE-HEP instead (record 608935, parent volume
  637526: Cambridge University Press imprint 2003, ISBNs 9780521144087 /
  9780521820813).
- No other DOI was proposed and rejected; every DOI in the shard resolves to the
  work it is attached to (Crossref for the ten journal DOIs, DataCite for the two
  arXiv DOIs).

### Notes

- Pen26: the venue's own record (Crossref, IOP) settles the year at **2026**
  (volume 3189, issue 1, published-print 2026-03), matching the key/year the
  manuscript cites — no key/year mismatch.
- Every record carries at least one author and a venue year; no field is null or
  empty; no `posted-content` / non-CSL type is used.

### Close-out validator

```
$ cd <repository> && pnpm exec tsx scripts/tasks/csl-validate.ts --strict 08_shard_3.json
[csl] 08_shard_3.json: 16 items — 0 error(s), 0 warning(s) ✓
EXIT=0
```

## Pass 2 — independent double-check of every record the wave added

The second pass re-fetched all 49 records against their authority
without reading the first wave's reports: **44 CONFIRMED, 1 WRONG, 4
NOT-IN-AUTHORITY, 0 blocked**. The WRONG row (MAQRO, title truncated at
the parenthesis) was corrected against the publisher's canonical title
in `fix(citation): complete the MAQRO title`; the delivered `\bibitem`
carried the same truncation, so the divergence is recorded here rather
than applied to the manuscript. The four NOT-IN-AUTHORITY rows are the
classes that legitimately have no register record, each corroborated
outside Crossref.


Scope: all **49** records of `<repository>/citation.csl.json`, every one treated as
ADDED by the citation wave. Each record was re-fetched from its authority in this pass; no report
of the first wave was read, and nothing inside the repository was modified.

### Method

- Authority per record: Crossref (`https://api.crossref.org/works/<DOI>` or
  `https://api.crossref.org/works?filter=doi:<DOI>&select=…`, plus Crossref's
  `…/transform/application/x-bibtex` view of the same record) for every `10.x` DOI;
  DataCite (`https://api.datacite.org/dois/<DOI>`) for `10.5281/…` (CW6) and `10.48550/…`
  (SSS19, SW98). Records with no DOI (ART9, MT45, Pen03, RR04) were checked with a Crossref
  bibliographic query, then corroborated with a web search (first path: donsetch `web_fetch` /
  `web_search`; bladebro not needed — no fetch was refused by the first path).
- Fields compared per record: `title` (wording and Unicode), `author` list (names and order),
  `issued` year, `container-title` / `publisher`, `volume`, `issue`, `page`.
- Fetches were serialised; three transient failures (two `app shell` rejections, one HTTP 400 on
  an invalid `select` field) were retried after a wait or via a different endpoint view, so **every
  key received an answer from its authority — 0 blocked.**
- Two conventions are recorded explicitly rather than silently accepted, because they are the only
  places where the record's field *values* differ from the authority's field *values*:
  - **JHEP style** (AMPS13, KS00): Crossref deposits `volume = year`, `issue = NN`,
    `article-number = 62/052`; the record puts the issue in `volume` (`02` / `08`) and the article
    number in `page` (`062` / `052`). The tuple (year, issue, article) is identical and matches the
    bibitem `JHEP 02 (2013) 062` / `JHEP 08 (2000) 052`. Marked CONFIRMED with the authority's own
    values quoted in the discrepancy column — no information is lost, and "correcting" the record to
    Crossref's deposit convention would diverge from the manuscript.
  - **Article-number instead of page**: APS/Frontiers/AVS deposit `article-number`
    (240401, 084013, 020404, 015601, 111, 62); the record's `page` matches it, so `page` was read
    from `article-number` where `page` is absent. Absence of `page` in the authority is therefore
    *not* counted as NOT-IN-AUTHORITY when `article-number` carries the same value.
- Case-only differences (authority deposits Title Case or ALL CAPS, record follows the bibitem's
  sentence case) are noted but are not discrepancies in wording.

### Verdict table

| key | verdict | authority URL | fields compared | discrepancy (if any) |
|---|---|---|---|---|
| ART9 | NOT-IN-AUTHORITY | https://api.crossref.org/works?query.bibliographic=One+object+instead+of+a+choice+of+vacuum+to+put+the+observer+in+de+Sitter+space&rows=3 | title, author, year (query) | No Crossref record for the title (top-3 hits unrelated); web search for the exact title finds nothing either. Record's own note ("in preparation, no external record") independently corroborated. |
| AMPS13 | CONFIRMED | https://api.crossref.org/works/10.1007/JHEP02(2013)062 | title, author ×4, issued, container-title, volume, issue, page | Representation: authority `volume=2013`, `issue=2`, `article-number=62` (no `page`); record `volume=02`, `page=062`. Same article, matches bibitem. Title/author/year/venue identical. |
| Ban20 | CONFIRMED | https://api.crossref.org/works/10.3389/fphy.2020.00111 | title, author, issued, container-title, volume, page | Authority title case "Holographic Space-Time and Quantum Information" (record sentence case); authority `article-number=111` = record `page=111`; no issue in either. |
| BC94 | CONFIRMED | https://api.crossref.org/works/10.1103/PhysRevLett.72.3439 | title, author ×2, issued, container-title, volume, issue, page | none |
| Bos17 | CONFIRMED | https://api.crossref.org/works/10.1103/PhysRevLett.119.240401 | title, author ×10, issued, container-title, volume, issue, page | Authority title case only; authority `article-number=240401` = record `page=240401`. Author order and all 10 names identical. |
| BD82 | CONFIRMED | https://api.crossref.org/works/10.1017/CBO9780511622632 | title, author ×2, issued, publisher, type | `publisher-place` "Cambridge" not held by Crossref (NOT-IN-AUTHORITY field); matches the bibitem. |
| BW76 | CONFIRMED | https://api.crossref.org/works/10.1063/1.522898 | title, author ×2, issued, container-title, volume, issue, page | none |
| COW75 | CONFIRMED | https://api.crossref.org/works/10.1103/PhysRevLett.34.1472 | title, author ×3, issued, container-title, volume, issue, page | none (authority pages `1472–1474`, en dash vs record hyphen) |
| CW6 | CONFIRMED | https://api.datacite.org/dois/10.5281/zenodo.21343602 | title, creator ×4 (order), publicationYear, publisher, issued date, version, type | none — title matches byte-for-byte including `𝔽₁`; issued 2026-11-27 and `version 1.3.0` both confirmed in the DataCite record. |
| DL97 | CONFIRMED | https://api.crossref.org/works/10.1088/0264-9381/14/9/003 | title, author ×2, issued, container-title, volume, issue, page | none |
| dB25 | CONFIRMED | https://api.crossref.org/works/10.1051/anphys/192510030022 | title, author, issued, container-title, volume, issue, page | Authority title "…des Quanta" (capital Q) vs record "…des quanta" — case only. |
| Dio87 | CONFIRMED | https://api.crossref.org/works/10.1016/0375-9601(87)90681-5 | title, author, issued, container-title, volume, issue, page | none |
| Dio89 | CONFIRMED | https://api.crossref.org/works/10.1103/PhysRevA.40.1165 | title, author, issued, container-title, volume, issue, page | none |
| Don21 | CONFIRMED | https://api.crossref.org/works/10.1038/s41567-020-1008-4 | title, author ×6 (order), issued, container-title, volume, issue, page | Year: authority `issued`/online = 2020-09-07, `published-print` = 2021-01 (vol 17, issue 1) → record's 2021 is the print-issue year, as in the bibitem. |
| FFF16 | CONFIRMED | https://api.crossref.org/works/10.1515/9781400880287 | title, author, issued, publisher, type | `publisher-place` "Princeton" not held by Crossref (NOT-IN-AUTHORITY field); matches the bibitem. |
| GB22 | CONFIRMED | https://api.crossref.org/works/10.1116/5.0070018 | title, author ×2, issued, container-title, volume, issue, page | Authority `article-number=015601` = record `page=015601`; curly vs straight apostrophe in "Einstein's". |
| GH77 | CONFIRMED | https://api.crossref.org/works/10.1103/PhysRevD.15.2738 | title, author ×2, issued, container-title, volume, page | Authority `issue=10`, pages `2738–2751`; record states the start page `2738` and no issue — an omission, not a conflicting value (bibitem identical). |
| HPF19 | CONFIRMED | https://api.crossref.org/works/10.1088/1367-2630/ab104a | title, author ×3 (order), issued, container-title, volume, issue, page | none |
| Haw88 | CONFIRMED | https://api.crossref.org/works/10.1103/PhysRevD.37.904 | title, author, issued, container-title, volume, issue, page | none |
| Haw05 | CONFIRMED | https://api.crossref.org/works/10.1103/PhysRevD.72.084013 | title, author, issued, container-title, volume, issue, page | Authority `article-number=084013` = record `page=084013`. |
| Jac95 | CONFIRMED | https://api.crossref.org/works/10.1103/PhysRevLett.75.1260 | title, author, issued, container-title, volume, issue, page | Authority title case only. |
| JZ85 | CONFIRMED | https://api.crossref.org/works/10.1007/BF01725541 | title, author ×2, issued, container-title, volume, issue, page | none |
| Kie26 | CONFIRMED | https://api.crossref.org/works/10.1103/hn78-7xx3 | title, author ×6 (order), issued, container-title, volume, issue, page | Authority `article-number=022403` = record `page=022403`; issued 2026-02-03. |
| KR24 | CONFIRMED | https://api.crossref.org/works/10.31389/pop.100 | title, author ×2, issued, container-title, volume, issue | Title case and curly apostrophe only; neither side states pages. |
| KS00 | CONFIRMED | https://api.crossref.org/works/10.1088/1126-6708/2000/08/052 | title, author ×2, issued, container-title, volume, issue, page | Representation: authority `volume=2000`, `issue=08`, pages `052–052`; record `volume=08`, `page=052`. Same article, matches bibitem `JHEP 08 (2000) 052`. |
| Kov15 | CONFIRMED | https://api.crossref.org/works/10.1038/nature16155 | title, author ×8 (order), issued, container-title, volume, issue, page | none |
| Lan13 | CONFIRMED | https://api.crossref.org/works/10.1126/science.1230767 | title, author ×7 (order), issued, container-title, volume, issue, page | none |
| Mal98 | CONFIRMED | https://api.crossref.org/works/10.4310/ATMP.1998.v2.n2.a1 | title, author, issued, container-title, volume, issue, page | none (bibtex renders "large $N$ limit", same wording) |
| MAQRO | **WRONG** | https://api.crossref.org/works/10.1007/s10686-012-9292-3 | title, author ×7 (order), issued, container-title, volume, issue, page | **`title` truncated** — see paragraph below. |
| ML98 | CONFIRMED | https://api.crossref.org/works/10.1016/S0167-2789(98)00054-2 | title, author ×2, issued, container-title, volume, issue, page | none |
| MS13 | CONFIRMED | https://api.crossref.org/works/10.1002/prop.201300020 | title, author ×2, issued, container-title, volume, issue, page | none |
| MT45 | NOT-IN-AUTHORITY | https://api.crossref.org/works?query.bibliographic=uncertainty+relation+between+energy+and+time+in+non-relativistic+quantum+mechanics+Mandelstam+Tamm&rows=3 | title, author, year, venue, volume, page (query) | Crossref holds only the 1991 Springer reprint *Selected Papers*, DOI 10.1007/978-3-642-74626-0_8, pp. 115–123 (same title, L. Mandelstam / Ig. Tamm). The 1945 original `J. Phys. (USSR) 9, 249–254` has no Crossref record — the record's own note says exactly that. Corroborated outside Crossref: "Journal of Physics (USSR) 9, 249–254 (1945)" (Wikipedia/Synthese citation). |
| NPT96 | CONFIRMED | https://api.crossref.org/works/10.1142/S0217979296000611 | title, author ×3 (order), issued, container-title, volume, issue, page | Authority deposits the title in ALL CAPS (case only); authority `issue=13n14` (combined) is not stated in the record or the bibitem. |
| Pag93 | CONFIRMED | https://api.crossref.org/works/10.1103/PhysRevLett.71.1291 | title, author, issued, container-title, volume, issue, page | none |
| Pen96 | CONFIRMED | https://api.crossref.org/works/10.1007/BF02105068 | title, author, issued, container-title, volume, issue, page | Authority title case only. |
| Pen14 | CONFIRMED | https://api.crossref.org/works/10.1007/s10701-013-9770-0 | title, author, issued, container-title, volume, issue, page | Authority title case only. |
| Pen14b | CONFIRMED | https://api.crossref.org/works/10.1007/s10701-013-9763-z | title, author, issued, container-title, volume, issue, page | Year: authority online `issued` = 2013-11-27, `published-print` = 2014-08 (vol 44, issue 8) → record's 2014 is the issue year, as in the bibitem. Title case only. |
| Pen03 | NOT-IN-AUTHORITY | https://api.crossref.org/works?query.bibliographic=On+the+instability+of+extra+space+dimensions+Penrose&rows=5 | title, author, editor, container-title, publisher, year, page (query) | No Crossref record for the chapter or the book (top hits are unrelated Springer chapters); Crossref holds only *reviews* of the book, which corroborate the title and the editors Gibbons / Shellard / Rankin. Chapter itself corroborated outside Crossref: CERN CDS record 862516 (Penrose, "On the instability of extra space dimensions") and an INSPIRE citation giving "… Future of Theoretical Physics and Cosmology … pages 185–201". |
| Pen26 | CONFIRMED | https://api.crossref.org/works/10.1088/1742-6596/3189/1/012003 | title, author, issued, container-title, volume, issue, page | Authority title case only. |
| PZCB15 | CONFIRMED | https://api.crossref.org/works/10.1038/nphys3366 | title, author ×4 (order), issued, container-title, volume, issue, page | none |
| RR04 | NOT-IN-AUTHORITY | https://api.crossref.org/works?query.bibliographic=The+Road+to+Reality+A+Complete+Guide+to+the+Laws+of+the+Universe+Penrose&rows=3 | title, author, publisher, publisher-place, year (query) | No Crossref record for the book itself — only reviews (e.g. 10.1063/1.2186285, 10.1119/1.3502525), whose titles/author lines corroborate title and Penrose. Publisher/place/year corroborated outside Crossref: "Jonathan Cape, London, 2004" (Wikipedia + first-edition copyright page). |
| RS99 | CONFIRMED | https://api.crossref.org/works/10.1103/PhysRevLett.83.3370 | title, author ×2, issued, container-title, volume, issue, page | Authority title case only. |
| RZ10 | CONFIRMED | https://api.crossref.org/works/10.1103/PhysRevLett.105.020404 | title, author ×2, issued, container-title, volume, issue, page | Authority `article-number=020404` = record `page=020404`; title case only. |
| Sch05 | CONFIRMED | https://api.crossref.org/works/10.1103/RevModPhys.76.1267 | title, author, issued, container-title, volume, issue, page | none |
| SSS19 | CONFIRMED | https://api.datacite.org/dois/10.48550/arXiv.1903.11115 | title, creator ×3 (order), publicationYear, publisher, type | none |
| SW98 | CONFIRMED | https://api.datacite.org/dois/10.48550/arXiv.hep-th/9805114 | title, creator ×2 (order), publicationYear, publisher, type | Authority title case "The Holographic Bound in Anti-de Sitter Space" (record sentence case). |
| TE30 | CONFIRMED | https://api.crossref.org/works/10.1103/PhysRev.36.1791 | title, author ×2, issued, container-title, volume, issue, page | none |
| Unr76 | CONFIRMED | https://api.crossref.org/works/10.1103/PhysRevD.14.870 | title, author, issued, container-title, volume, issue, page | none |
| Zur09 | CONFIRMED | https://api.crossref.org/works/10.1038/nphys1202 | title, author, issued, container-title, volume, issue, page | Record `page=181` is the start of the authority's `181–188` (bibitem states the start page only). |

### Counts

**CONFIRMED 44 · WRONG 1 · NOT-IN-AUTHORITY 4 · blocked 0** (total 49)

### The WRONG row in full

**MAQRO — `title` is truncated against the authority.**
The record's title is `"Macroscopic quantum resonators (MAQRO)"`. Crossref
(https://api.crossref.org/works/10.1007/s10686-012-9292-3) gives the title of that DOI as
`"Macroscopic quantum resonators (MAQRO): Testing quantum and gravitational physics with massive
mechanical resonators"` — the record stops at the parenthetical and drops the entire subtitle, so
the record does not carry the authority's exact wording. Every other field of MAQRO matches the
authority: authors in order Kaltenbaek, Hechenblaikner, Kiesel, Romero-Isart, Schwab, Johann,
Aspelmeyer; year 2012; *Experimental Astronomy* 34(2); pages 123–164; DOI 10.1007/s10686-012-9292-3.
**Orchestrator's decision needed:** the manuscript's own `\bibitem{MAQRO}` truncates the title the
same way ("*Macroscopic quantum resonators (MAQRO)*, Exp. Astron. **34** (2012) 123"), so restoring
the full title only in `citation.csl.json` would desynchronise record and bibitem; the consistent
fix is either to extend both or to leave both and accept the abbreviation. No change was made here —
`citation.csl.json` and the repository are untouched.

### Notes for the orchestrator

- Nothing in `<repository>` was read for verdicts except `main.tex`'s `\bibitem`
  lines, which were used only to decide whether a field-level convention (JHEP volume style,
  start-page-only, sentence case) is what the manuscript itself states; every metadata value was
  judged against the authority.
- No record was blocked. Three fetches failed transiently (two Crossref `app shell` rejections on
  `filter=doi:` queries for Ban20 and COW75, one HTTP 400 from an invalid `select` field name) and
  were re-fetched through another view of the same authority.
- Fields the authority simply does not hold (recorded as NOT-IN-AUTHORITY *fields*, not verdicts):
  `publisher-place` on BD82, FFF16 (and RR04/Pen03, whose whole records are NOT-IN-AUTHORITY);
  `issue` where the publisher deposits none (Ban20, KR24); `page` where the publisher deposits
  `article-number` (handled above).

## Pass 3 — correspondence against the manuscript


**Manuscript:** `<repository>/main.tex` (amsart, 1326 lines) — read in 17 disjoint
80-line chunks covering lines 1–1326, no gaps; every `\cite` site read in its full sentence and
paragraph.
**Records:** `<repository>/citation.csl.json` (49 records).
**Coverage:** 131 `\cite` macro calls, 158 key instances, 49 distinct keys — every key has a
record, every record is cited; no key occurs only in a comment.
**Fetches used:** none. No edition/version doubt required settling (see *Could not judge*, below).
**Repository state:** read-only throughout; nothing inside `<repository>` was modified.

### Table

| Key | Sites | Quoted clause (≤10 words) | Verdict | Assessment |
|---|---|---|---|---|
| dB25 | 1 | "From E=mc² and E=hν every mass has a frequency" | CORRESPONDENT | Sentence needs the mass–frequency relation; de Broglie's 1925 *Recherches sur la théorie des quanta* is where the rest-mass frequency mc²/h is proposed. Right work, year, journal (Ann. Physique 10). |
| Lan13 | 1 | "used to build a clock referred only to the mass" | CORRESPONDENT | Needs an actual mass-referenced clock; Lan et al., Science 339 (2013), an ion clock whose frequency tracks mass. Exact match. |
| Pen96 | 2 | "expression proposed earlier by Diósi"; "an argument about the foundations" | CORRESPONDENT | Site 1 (with Dio87/Dio89) needs the τ≈ℏ/E_G statement — Penrose, GRG 28 (1996), contains it; site 2 needs the foundational argument — same paper. Right work/year. |
| Pen14 | 9 | "R is simply inconsistent with U" | CORRESPONDENT | Nine sites: eight verbatim Penrose quotations (non-linear theory, decoherence's "vague concept", "a preliminary estimate", vacua "completely unambiguous", Galilean limit) plus the foundations group-cite. Record = Penrose, *Gravitization 1: quantum state reduction*, FoP 44 (2014) — the right work, edition and year for all these topics; the quotations themselves could not be checked against the text (see *Could not judge*). |
| Pen26 | 4 | "a reduction that is apparently retro-causal" | CORRESPONDENT | Needs Penrose's current retro-causal/no-heating position and a §3 on simultaneity; record = Penrose, J. Phys. Conf. Ser. 3189 (2026) 012003, titled for exactly this. §3 pointer unverifiable. |
| ART9 | 45 | "we abduced a relation of scale between two quantum systems" | CORRESPONDENT | Self-citation to the companion manuscript (*One object instead of a choice of vacuum…*, in preparation 2026). Every site attributes to it the observer-in-de-Sitter/vacuum choice, axioms (F8), the scale operator, diamonds, back-reaction — all inside the record's stated scope. Honest edition (manuscript, in preparation), right year; but no external record exists, so the 45 attributions rest on title/subject only. |
| CW6 | 35 | "The observer of CW6 is a spin star" | CORRESPONDENT | Self-citation to the framework paper (*The Crystalline Worldsheet*, Zenodo preprint v1.3.0, 2026-11-27). All 35 sites need the object's own machinery — levels, modulus ½, warp factor, bridges, confinement, spin-star observer, back-reaction — which is what the record is. Version and year precede the manuscript date (2026-12-14) consistently. |
| COW75 | 1 | "neutron interferometry confirms … the equivalence of the two" | CORRESPONDENT | Needs a quantum test of the equivalence of the two descriptions; Colella–Overhauser–Werner, PRL 34 (1975), is that experiment. |
| Unr76 | 2 | "different vacua, as in the Unruh effect"; "thermal at T_U" | CORRESPONDENT | Needs the Unruh effect as different-vacua example and the temperature ℏg/2πck; Unruh, PRD 14 (1976), is the source work for both. |
| Dio87 | 1 | "the expression proposed earlier by Diósi" | CORRESPONDENT | Needs the original gravity-induced collapse proposal; Diósi, Phys. Lett. A 120 (1987), is that proposal. |
| Dio89 | 1 | "the expression proposed earlier by Diósi" | CORRESPONDENT | Same clause, model paper: Diósi, PRA 40 (1989) — the Diósi model with the self-energy collapse rate. Right work/year. |
| Don21 | 4 | "excludes the version of the model without a free parameter" | CORRESPONDENT | All four sites need the experimental search for collapse radiation; Donadi et al., Nat. Phys. 17 (2021), is that underground search and it excludes the parameter-free DP model. |
| FFF16 | 2 | "The geometry he uses is specific to four dimensions" | CORRESPONDENT | Site 2 needs Penrose's own statement of the four-dimensional-geometry stance; *Fashion, Faith, and Fantasy* (Princeton, 2016) carries his string-theory critique. Site 1 (group cite) covered by the same capacity. |
| RR04 | 2 | "theories of the boundary are far from ordinary" | CORRESPONDENT | Needs Penrose's AdS/CFT functional-freedom objection; *The Road to Reality* (Jonathan Cape, 2004) is the book where he states it, and §31 is the string-theory chapter. Section pointer not independently confirmed. |
| Pen03 | 1 | "perturbed, they would collapse towards a singularity" | CORRESPONDENT | Needs Penrose on instability of extra dimensions; the chapter "On the instability of extra space dimensions" (CUP, 2003) is verbatim the right work. |
| KR24 | 2 | "functional freedom of a field on the bulk" | CORRESPONDENT | Site 1 needs the modern reconstruction of that argument — Krátký & Read, *Philosophy of Physics* 2 (2024), titled exactly so; site 2 (group cite) same. |
| Mal98 | 1 | "the extra dimension of the throat is the energy scale" | CORRESPONDENT | Needs the AdS/CFT correspondence; Maldacena, ATMP 2 (1998), is that paper. |
| SW98 | 1 | "states are counted at one bit per Planck area" | CORRESPONDENT | Needs the holographic entropy bound; Susskind–Witten, hep-th/9805114 (1998), formulates it in AdS (record correctly kept as preprint). The "one bit per Planck area" phrasing is the manuscript's own unit reading of A/4G. |
| KS00 | 1 | "degrees of freedom grows towards the ultraviolet" | CORRESPONDENT | Needs a warped throat with UV-growing degrees of freedom; Klebanov–Strassler, JHEP 08 (2000) 052 — the duality cascade. Exact match. |
| SSS19 | 1 | "averaged over an ensemble of boundary theories" | CORRESPONDENT | Needs ensemble-averaged boundary theories in 2d gravity; Saad–Shenker–Stanford, arXiv:1903.11115 (2019) — JT as a matrix integral. Exact match, preprint edition correct. |
| Ban20 | 1 | "screens carry one quarter of their area" | CORRESPONDENT | Needs holographic-space-time screens with area/4 entropy; Banks, Front. Phys. 8 (2020) 111. Exact match. |
| RS99 | 1 | "the Kaluza–Klein modes of the two-brane model" | CORRESPONDENT | Needs KK modes of the two-brane model; Randall–Sundrum, PRL 83 (1999) 3370 — RS1. Exact match. |
| MS13 | 1 | "Maldacena and Susskind between entanglement and geometry" | CORRESPONDENT | Needs the ER=EPR relation; Maldacena–Susskind, Fortschr. Phys. 61 (2013). Exact match. |
| Jac95 | 1 | "Jacobson's derivation of the Einstein equation" | CORRESPONDENT | Needs the thermodynamic derivation and its premises (Clausius relation, horizon entropy); Jacobson, PRL 75 (1995). Exact match. |
| BD82 | 1 | "periodic in imaginary proper time with period 2πρ" | CORRESPONDENT | Needs the two-point function as a function of the geodesic interval and its imaginary-time periodicity (KMS/Unruh); Birrell & Davies, *Quantum Fields in Curved Space* (CUP, 1982), is the textbook treatment of exactly that. Right work/edition/year. |
| BW76 | 3 | "the boost as its modular flow" | CORRESPONDENT | All three sites need the modular-flow-equals-boost theorem; Bisognano–Wichmann, J. Math. Phys. 17 (1976) 303, is that theorem (also correctly used for the patch flow, L540). |
| GH77 | 1 | "the Gibbons–Hawking temperature T_GH(σ)=H(σ)/2π" | CORRESPONDENT | Needs the de Sitter temperature; Gibbons–Hawking, PRD 15 (1977) 2738. Exact match. |
| NPT96 | 2 | "the one invariant state is thermal at 2πT_a" | CORRESPONDENT | Needs observer-dependent temperature in de Sitter; Narnhofer–Peter–Thirring, IJMPB 10 (1996) "How hot is the de Sitter space?". Right work; the identity 2πT_a=√(H²+a²)=H/χ checks out as the Tolman-shifted Gibbons–Hawking value. |
| DL97 | 2 | "the one invariant state is thermal at 2πT_a" | CORRESPONDENT | Same clause: Deser–Levin, CQG 14 (1997) L163 — accelerated detectors and temperature in (A)dS. Right work. |
| TE30 | 1 | "with the temperature of Gibbons and Hawking … Tolman" | CORRESPONDENT | Needs the Tolman temperature factor; Tolman–Ehrenfest, Phys. Rev. 36 (1930) 1791. Right work/year. |
| GB22 | 1 | "equivalence holds in a superposition of spacetimes" | CORRESPONDENT | Needs a quantum-reference-frame result that the equivalence principle holds without collapse; Giacomini–Brukner, AVS Quantum Sci. 4 (2022) 015601. Exact match. |
| BC94 | 1 | "four times the variance of its generator" | CORRESPONDENT | Needs the pure-state QFI = 4·variance identity; Braunstein–Caves, PRL 72 (1994) 3439. Exact match. |
| MT45 | 1 | "the bound of Mandelstam–Tamm and … Margolus–Levitin" | CORRESPONDENT | Needs the time–energy speed limit; Mandelstam–Tamm, J. Phys. USSR 9 (1945) 249 — the origin of the bound (no DOI exists, as the record notes). |
| ML98 | 1 | "the bound of Mandelstam–Tamm and … Margolus–Levitin" | CORRESPONDENT | Margolus–Levitin, Physica D 120 (1998) 188 is the right second speed-limit paper; at the equal weights of the proposition (⟨E⟩=E/2) its πℏ/2⟨E⟩ bound equals πℏ/E as the sentence claims. |
| JZ85 | 1 | "decoheres at the rate Λ_bb Δx²" | CORRESPONDENT | Needs environmental decoherence quadratic in the separation; Joos–Zeh, Z. Phys. B 59 (1985) 223 is the founding work for exactly that scaling (the a⁶T⁹ formula itself is the MAQRO one, cited with it). |
| MAQRO | 1 | "decoheres at the rate Λ_bb Δx²" | CORRESPONDENT | Same clause: the blackbody rate with a⁶(k_BT/ℏc)⁹ and the dielectric factor is the kind of formula the MAQRO proposal (Exp. Astron. 34, 2012) tabulates for test masses. Right work. |
| PZCB15 | 2 | "gravitational time dilation couples the internal energy" | CORRESPONDENT | Site 1 needs the coherence time τ_td formula, site 2 the phase E_int g Δx t/ℏc² — both are the internal-energy coupling of Pikovski–Zych–Costa–Brukner, Nat. Phys. 11 (2015). Exact match. |
| Kov15 | 1 | "atoms separated by 54 cm keep their interference" | CORRESPONDENT | Needs a measured long-baseline matter-wave interference; Kovachy et al., Nature 528 (2015) 530, "Quantum superposition at the half-metre scale" — 54 cm baseline. The companion figure πℏ/mgd=4×10⁻¹⁰ s is consistent with a rubidium mass at 54 cm. |
| HPF19 | 2 | "the experiments proposed to test … near the Planck mass" | CORRESPONDENT | Site 1 needs a proposed test of τ≈ℏ/E_G, site 2 "experiments on superpositions of large masses"; Howl–Penrose–Fuentes, NJP 21 (2019) 043047, is exactly such a proposal (BEC test of objective reduction). Right work; the "near the Planck mass" descriptor of its bodies not checkable from the record (see *Could not judge*). |
| Bos17 | 1 | "entanglement that gravity would create between two masses" | CORRESPONDENT | Needs the entanglement-witness proposal; Bose et al., PRL 119 (2017) 240401. Exact match. |
| AMPS13 | 1 | "firewall ambiguity … needs an ensemble to average over" | CORRESPONDENT | Needs the firewall paradox itself; Almheiri–Marolf–Polchinski–Sully, JHEP 02 (2013) 062. The "needs an ensemble" characterisation is the manuscript's reading of why its one microstate escapes it. |
| Sch05 | 1 | "not that there is a single outcome" | CORRESPONDENT | Needs a review establishing what decoherence does and does not explain; Schlosshauer, Rev. Mod. Phys. 76 (2005) 1267. Canonical source for exactly that claim. |
| Zur09 | 1 | "the threshold at which a record is objective" | CORRESPONDENT | Header cite of Imported statement imp:observer (record/objectivity threshold, redundant fragments); Zurek, Nat. Phys. 5 (2009) "Quantum Darwinism" — the right work for objective records through environmental fractions. |
| Kie26 | 6 | "the form of F_K is that of Kie26" | CORRESPONDENT | Six sites need the Fisher-information accumulation law for fragments (τ_F=τ_D/√(2f), F_K=4(1−|r_K|²), tier L "the law of Kie26"); Kiely et al., PRA 113 (2026) 022403, "Metrological approach to the emergence of classical objectivity" is a Fisher-information treatment of exactly that. Right work/venue/year. |
| Pag93 | 1 | "The state of the smaller system" (proposition header) | CORRESPONDENT | Needs the average subsystem entropy log d_A − d_A/2d_B; Page, PRL 71 (1993) 1291, "Average entropy of a subsystem" is that theorem. Exact match. |
| RZ10 | 1 | "fragments … that carry the record of an everyday object" | CORRESPONDENT | Needs scattered photons as redundant record fragments of macroscopic objects; Riedel–Zurek, PRL 105 (2010) 020404, "…huge redundancy in scattered photons". Exact match. |
| Haw88 | 1 | "read the branching of baby universes as a loss" | CORRESPONDENT | Needs Hawking's earlier baby-universe/information-loss position; "Wormholes in spacetime", PRD 37 (1988) 904, is the wormhole/baby-universe paper of that period. Exact work and year; its exact framing not checkable from the record (see *Could not judge*). |
| Haw05 | 1 | "later argued that it does not occur" | CORRESPONDENT | Needs Hawking's recantation; "Information loss in black holes", PRD 72 (2005) 084013, is precisely the paper in which he argues loss does not occur. Exact match. |
| Pen14b | 2 | "evaporation of black holes lose information" | CORRESPONDENT | Both sites need Penrose's cosmology (CCC) and its information stance; Penrose, *Gravitization 2: conformal cyclic cosmology*, FoP 44 (2014) 873 — the right companion paper (correctly distinguished from Pen14). |

### Count line

**CORRESPONDENT 49 / MISMATCH 0**

### MISMATCH paragraphs

There are none: every one of the 49 keys holds at every one of its 158 cite sites on the evidence
available in the manuscript and the records.

### Could not judge (reported, not fetched — fetching was restricted to edition/version doubts)

1. **ART9 (45 sites).** The record itself states no external record exists (in-preparation
   manuscript, title search found no preprint). Correspondence was judged on title and subject —
   every site's claim (observer in de Sitter without a vacuum choice, axiom F8, scale-operator
   eigenstates, diamonds, back-reaction, the open number of cells) falls inside that scope — but no
   text could be consulted, so none of the 45 attributions is externally confirmed.
2. **Pen14 (9 sites, 8 verbatim quotations).** Quotations such as "R is simply inconsistent with U"
   and "vague concept of the environmental degrees of freedom" are attributed to FoP 44 (2014)
   557–575. The record is the right work, edition and year for these topics, but whether each
   verbatim string appears in that text (versus Pen96 or Penrose's books) cannot be settled from
   the manuscript; no fetch was permitted for content.
3. **Pen26, `\cite[§3]` (L381)** — the section pointer for the simultaneity claim is unverifiable
   without the paper.
4. **RR04, `\cite[§31]` (L390)** — the chapter/section pointer for the AdS/CFT functional-freedom
   objection is unverifiable from the record; §31 is the string-theory chapter of *The Road to
   Reality*, which is consistent.
5. **HPF19 (L867)** — the descriptor "near the Planck mass" for the bodies of the proposed tests is
   a claim about the paper's content that the record's metadata cannot confirm (the record is
   unambiguously the right work for "experiments proposed to test τ≈ℏ/E_G").
6. **Haw88 (L1244)** — whether the 1988 paper itself frames baby-universe branching as information
   loss (versus escape into the baby universe) could not be checked without the text.
7. **Kov15 (L1085)** — the "one second" interference duration is a factual claim about the
   experiment not verifiable from the record's metadata (the 54 cm baseline matches the title).
8. **JZ85 + MAQRO (L606)** — the a⁶T⁹ blackbody formula is most plausibly the MAQRO one; JZ85 is
   cited with it for the quadratic-in-separation decoherence law, which it does establish. Not a
   mismatch, but the two sources do not carry equal weight for the displayed equation.
9. **CW6 (35 sites)** — self-citation to a Zenodo preprint (v1.3.0, 2026-11-27); version and date
   are consistent with the manuscript (2026-12-14), but specific attributions (spin-star observer,
   confinement by bridge condensation, proton binding-energy reading) were not checked against the
   preprint text.

## Open

- `Bos17`'s `note` carries the companion paper (Marletto–Vedral, Phys.
  Rev. Lett. **119** (2017) 240402) with ITS OWN DOI, which differs from
  the record's `DOI` field because they are two different works; the
  printed line therefore shows two `doi:` labels, each identifying its
  own paper. Kept as shipped — a field/note disagreement of this kind is
  reported, never settled by preference — and listed here for the
  principal author's ruling.
- `ART9` stays `UNVERIFIABLE` until the in-preparation manuscript is
  deposited; the row gets one further pass when the merge closes.
