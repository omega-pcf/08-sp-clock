# WIT-002 — witness names, coverage verdicts and cite ids for the 30 `P` sites

| Field | Value |
|---|---|
| **id** | `WIT-002` |
| **title** | Cite-id reconciliation of the 49 keys against every sibling's `citation.csl.json`, the current Lean declaration names and coverage verdicts for the 7 imported `P` statements, and the artifact class of every own-claim `P` site |
| **status** | report only — no prose, macro, test, citation or build change; every row below is evidence, and the decisions stay with DEC-001 |
| **date** | 2026-12-15 |
| **version** | 1.0 |
| **scope** | `08-sp-clock/main.tex`, `08-sp-clock/citation.csl.json`, `08-sp-clock/tests/**`, `08-sp-clock/docs/**`, every sibling `citation.csl.json`, `03-crystalline-worldsheet/lean/` and `03-crystalline-worldsheet/src/chapters/*.tex` — **read-only**; the only write in this wave is this file |
| **answers** | DEC-001 §2 (the three dispositions of option (c)) and DEC-001 §3's "WIT-002 (in flight)" row |

---

## 0. Method and evidence base

- **Cite census.** One regex over `main.tex`, `\\cite(?:\[[^\]]*\])?\{([^}]*)\}`: **131 `\cite` calls, 158 key instances, 49 distinct keys** — identical to the closing audit of `docs/reports/20261214_CIT-001_49_record_verification.md:36-37`, so the census is the delivered one. Occurrence counts below are key *instances* (a call citing `A,B` counts once for each).
- **Family search.** Every `citation.csl.json` under `/mnt/media/dev/0{1..9}-*` and `/mnt/media/dev/05-kkgt` (10 files: 01, 02, 03, 04, 05-granularity, 05-kkgt, 06, 07, 08, 09; `01-primitive-complex-field-dup` has none) was loaded and each 08 record matched by **normalized title** (NFKD, case/punctuation-folded, plus prefix match for subtitle variants) and by **normalized DOI**. Sibling ids are reported with the repo they came from; `[T]` = title match, `[D]` = DOI match.
- **Lean evidence.** `grep -nE '^\s*(theorem|lemma|def|abbrev|instance)' lean/CW6_complete_v2.lean` plus a namespace-scope pass; every declaration name quoted below exists at the quoted line of the **current working tree**. The only git command run in this wave is the one the brief prescribes, read-only: `git -C /mnt/media/dev/03-crystalline-worldsheet log --oneline -20 -- lean/`. No git state was changed anywhere; no file outside this one was written.
- **Test evidence.** An AST pass over `tests/test_*.py` (70 test functions) collecting every `main.tex:NNN` each docstring/body names, plus `tests/README.md`'s module→site table, plus the body of each bound test to decide `SYMBOLIC` (it calls `sp.*` on symbols) vs `NUMERIC` (floats, `np.isclose`/`np.allclose`, a declared slack) vs `NO TEST`.
- **Nothing below is recalled.** Every name was looked up; where a name does not exist the row says so and the grep that shows its absence is quoted.

### 0.1 The tree moved during this wave — snapshot + current positions

Measured at the start of the wave, on the tree the brief and `WIT-001` define (the delivered state: 65 `\tier` marks, 131 `\cite` calls / 158 key instances / 49 keys). **W1 (the macro port of `WIT-001` §9) landed while this report was being written** — `git status --porcelain` now shows ` M main.tex`, ` M docs/generated/witness-inventory.md`, ` M build/document-v0.3.0.pdf`, ` M checksums.txt` against `ce7db44`, and `main.tex` grew from 1366 to 1489 lines.

What it changed, measured on the current file:

- **No mark moved or changed class.** The `\tier{…}` sequence of the current file is, mark for mark, the sequence of `WIT-001`'s census: 65 of 65, identical class order (checked by zip-comparison of the two sequences — 0 mismatches). W1 inserted the ported macro block only: `\newcommand{\witness}` `main.tex:151`, `\witnessblock` `:172`, and the alias `\let\tier\witness` `:189`, so the 65 legacy marks now render through the witness macro.
- **Every site shifted by exactly +122 lines.** The report's line numbers are the pre-W1 ones the brief names; the current positions are: imported `507→629`, `527→649`, `547→669`, `560→682`, `570→692`, `581→703`, `601→723`; own-claim `668→790`, `684→806`, `758→880`, `793→915`, `826→948`, `859→981`, `894→1016`, `923→1045`, `932→1054`, `957→1079`, `988→1110`, `1028→1150`, `1056→1178`, `1074→1196`, `1093→1215`; table `1178–1184→1300–1306`; legend `138→260`.
- **The cite census is unchanged in substance.** Re-run on the current file: the per-key instance counts of all 49 keys are byte-identical to the snapshot (0 differences), the total is 160 only because the port's own macro comments at `main.tex:47-48` contain the literal illustrative `\cite{key}` twice — 160 − 2 = 158, 133 − 2 = 131 rendered calls. `citation.csl.json` was **not** touched by W1 (absent from `git status`), so §1 stands as measured.
- **Consequence for §3:** the suite's docstring site lines (`main.tex:894`, `:1027`, `:1072`, …) are pre-W1 as well; the tests parse text, not line numbers, so they remain green — refreshing those docstrings is the prose wave's row (reconciliation rule 5), not this report's.

Per `WIT-001` §12 item 6 the numbers in this file are a snapshot and are never edited to follow the manuscript; the mapping above is the whole of the follow-up.

---

## 1. Cite-id reconciliation — the 49 keys against the family

### 1.1 The table

`occ` = `\cite` instances in `main.tex`. `family ids found` = ids of the same record (title and/or DOI match) in sibling `citation.csl.json`, with the repos.

| key | occ | title (record) | DOI | family ids found (repos) | verdict |
|---|--:|---|---|---|---|
| `AMPS13` | 1 | Black holes: complementarity or firewalls? | 10.1007/JHEP02(2013)062 | `AMPS13`(03+09) | KEEP |
| `ART9` | 45 | One object instead of a choice of vacuum to put the observer in de Sitter space | — (in preparation) | `gonzalez26ds`(02), `art9`(07), `ART9`(09) | **FLAG** |
| `BC94` | 1 | Statistical distance and the geometry of quantum states | 10.1103/PhysRevLett.72.3439 | none | NO FAMILY ID |
| `BD82` | 1 | Quantum Fields in Curved Space | 10.1017/CBO9780511622632 | none | NO FAMILY ID |
| `BW76` | 3 | On the duality condition for quantum fields | 10.1063/1.522898 | none | NO FAMILY ID |
| `Ban20` | 1 | Holographic space-time and quantum information | 10.3389/fphy.2020.00111 | `Ban20`(05) | KEEP |
| `Bos17` | 1 | Spin entanglement witness for quantum gravity | 10.1103/PhysRevLett.119.240401 | none | NO FAMILY ID |
| `COW75` | 1 | Observation of gravitationally induced quantum interference | 10.1103/PhysRevLett.34.1472 | none | NO FAMILY ID |
| `CW6` | 35 | The Crystalline Worldsheet: A String Theoretical Framework based on 𝔽₁ for the de Sitter observer problem | 10.5281/zenodo.21343602 | `gonzalez26cw`(02+05), `cw6`(07), `CW6`(09) | **RENAME → `gonzalez26cw`** |
| `DL97` | 2 | Accelerated detectors and temperature in (anti-) de Sitter spaces | 10.1088/0264-9381/14/9/003 | `DeserLevin1997`(09) | **RENAME (single-source)** |
| `Dio87` | 1 | A universal master equation for the gravitational violation of quantum mechanics | 10.1016/0375-9601(87)90681-5 | none | NO FAMILY ID |
| `Dio89` | 1 | Models for universal reduction of macroscopic quantum fluctuations | 10.1103/PhysRevA.40.1165 | `Dio89`(05) | KEEP |
| `Don21` | 4 | Underground test of gravity-related wave function collapse | 10.1038/s41567-020-1008-4 | none | NO FAMILY ID |
| `FFF16` | 2 | Fashion, Faith, and Fantasy in the New Physics of the Universe | 10.1515/9781400880287 | none | NO FAMILY ID |
| `GB22` | 1 | Quantum superposition of spacetimes obeys Einstein's equivalence principle | 10.1116/5.0070018 | none | NO FAMILY ID |
| `GH77` | 1 | Cosmological event horizons, thermodynamics, and particle creation | 10.1103/PhysRevD.15.2738 | `GH77`(05+09), `GibbonsHawking77`(03) | KEEP (03 variant flagged) |
| `HPF19` | 2 | Exploring the unification of quantum theory and general relativity with a Bose–Einstein condensate | 10.1088/1367-2630/ab104a | none | NO FAMILY ID |
| `Haw05` | 1 | Information loss in black holes | 10.1103/PhysRevD.72.084013 | `Haw05`(05) | KEEP |
| `Haw88` | 1 | Wormholes in spacetime | 10.1103/PhysRevD.37.904 | `Haw88`(05) | KEEP |
| `JZ85` | 1 | The emergence of classical properties through interaction with the environment | 10.1007/BF01725541 | none | NO FAMILY ID |
| `Jac95` | 1 | Thermodynamics of spacetime: the Einstein equation of state | 10.1103/PhysRevLett.75.1260 | `Jac95`(05+09), `Jacobson1995`(03) | KEEP (03 variant flagged) |
| `KR24` | 2 | On functional freedom and Penrose's critiques of string theory | 10.31389/pop.100 | none | NO FAMILY ID |
| `KS00` | 1 | Supergravity and a confining gauge theory: duality cascades and χSB-resolution of naked singularities | 10.1088/1126-6708/2000/08/052 | `KS00`(03) | KEEP |
| `Kie26` | 6 | Metrological approach to the emergence of classical objectivity | 10.1103/hn78-7xx3 | `Kiely26`(03), `Kie26`(05) | **FLAG (1–1 tie)** |
| `Kov15` | 1 | Quantum superposition at the half-metre scale | 10.1038/nature16155 | none | NO FAMILY ID |
| `Lan13` | 1 | A clock directly linking time to a particle's mass | 10.1126/science.1230767 | `Lan13`(05+09) | KEEP |
| `MAQRO` | 1 | Macroscopic quantum resonators (MAQRO): Testing quantum and gravitational physics with massive mechanical resonators | 10.1007/s10686-012-9292-3 | none | NO FAMILY ID |
| `ML98` | 1 | The maximum speed of dynamical evolution | 10.1016/S0167-2789(98)00054-2 | `ML98`(05) | KEEP |
| `MS13` | 1 | Cool horizons for entangled black holes | 10.1002/prop.201300020 | `MaldacenaSusskind13`(03) | **RENAME (single-source)** |
| `MT45` | 1 | The uncertainty relation between energy and time in non-relativistic quantum mechanics | — (1945, pre-DOI) | `MT45`(05) | KEEP |
| `Mal98` | 1 | The large N limit of superconformal field theories and supergravity | 10.4310/ATMP.1998.v2.n2.a1 | `maldacena98`(01+02), `maldacena1998`(06+07), `Maldacena98`(03), `Mal98`(05), `Maldacena1998`(09) | **FLAG (2–2 tie, 5 ids)** |
| `NPT96` | 2 | How hot is the de Sitter space? | 10.1142/S0217979296000611 | none | NO FAMILY ID |
| `PZCB15` | 2 | Universal decoherence due to gravitational time dilation | 10.1038/nphys3366 | none | NO FAMILY ID |
| `Pag93` | 1 | Average entropy of a subsystem | 10.1103/PhysRevLett.71.1291 | `Pag93`(05), `Page1993`(09) | **FLAG (1–1 tie)** |
| `Pen03` | 1 | On the instability of extra space dimensions | — (chapter, no DOI) | none | NO FAMILY ID |
| `Pen14` | 9 | On the gravitization of quantum mechanics 1: quantum state reduction | 10.1007/s10701-013-9770-0 | `Pen14`(09) | KEEP |
| `Pen14b` | 2 | On the gravitization of quantum mechanics 2: conformal cyclic cosmology | 10.1007/s10701-013-9763-z | none | NO FAMILY ID |
| `Pen26` | 4 | On the curiously retro-causal effects of quantum state reduction in quantum reality | 10.1088/1742-6596/3189/1/012003 | none | NO FAMILY ID |
| `Pen96` | 2 | On gravity's role in quantum state reduction | 10.1007/BF02105068 | `Pen96`(05+09) | KEEP |
| `RR04` | 2 | The Road to Reality: A Complete Guide to the Laws of the Universe | — (2004, pre-DOI) | none | NO FAMILY ID |
| `RS99` | 1 | Large mass hierarchy from a small extra dimension | 10.1103/PhysRevLett.83.3370 | `RS99`(05), `rs1999`(07) | **FLAG (1–1 tie)** |
| `RZ10` | 1 | Quantum Darwinism in an everyday environment: huge redundancy in scattered photons | 10.1103/PhysRevLett.105.020404 | `RZ10`(05) | KEEP |
| `SSS19` | 1 | JT gravity as a matrix integral | 10.48550/arXiv.1903.11115 | `SSS19`(03+05+09), `saad2019`(06+07), `saad19`(02) | KEEP (variants flagged) |
| `SW98` | 1 | The holographic bound in anti-de Sitter space | 10.48550/arXiv.hep-th/9805114 | `SusskindWitten98`(03), `SW98`(05) | **FLAG (1–1 tie)** |
| `Sch05` | 1 | Decoherence, the measurement problem, and interpretations of quantum mechanics | 10.1103/RevModPhys.76.1267 | `Sch05`(05) | KEEP |
| `TE30` | 1 | Temperature equilibrium in a static gravitational field | 10.1103/PhysRev.36.1791 | none | NO FAMILY ID |
| `Unr76` | 2 | Notes on black-hole evaporation | 10.1103/PhysRevD.14.870 | none | NO FAMILY ID |
| `Zur09` | 1 | Quantum Darwinism | 10.1038/nphys1202 | `Zur09`(05) | KEEP |
| `dB25` | 1 | Recherches sur la théorie des quanta | 10.1051/anphys/192510030022 | `dBr25`(05), `dB25`(09) | **FLAG (1–1 tie)** |

**Tally:** KEEP 17 keys / 26 occurrences · **RENAME 3 keys / 38 occurrences** · **FLAG 7 keys / 56 occurrences** · NO FAMILY ID 22 keys / 38 occurrences — 49 keys / 158 instances, every instance accounted for.

`BW76` note (so it is not read as a missed match): `03-crystalline-worldsheet` holds `BisognanoWichmann75`, *"On the duality condition for a Hermitian scalar field"*, DOI `10.1063/1.522599` — a different Bisognano–Wichmann paper from 08's `BW76`, DOI `10.1063/1.522898` (the DOI 08's own verification rejected candidates for and confirmed, `CIT-001` shard 1). Not the same record; no rename.

### 1.2 The rename delta 08 must apply

| # | 08 key → family key | `\cite` instances | `citation.csl.json` record id moves? | evidence |
|--:|---|--:|:-:|---|
| 1 | `CW6` → **`gonzalez26cw`** | **35** | **yes** — the record's `id` field | majority 2 of 4 siblings (`02`, `05-kkgt`); operator's ruling DEC-001 §1 A.2; 08's own `docs/witness-decisions.md:34` already writes `\witness[name]{P} in~\cite{gonzalez26cw}`; `scripts/tasks/preprint-notes.ts:53` lists `gonzalez26cw` in the family's canonical `SELF_CITATION_KEYS`, `CW6` is not in it |
| 2 | `DL97` → **`DeserLevin1997`** | 2 | yes | only family source `09-hcp`; no sibling uses `DL97`; **single-source** — no competing id, but also no second repo confirming it |
| 3 | `MS13` → **`MaldacenaSusskind13`** | 1 | yes | only family source `03-crystalline-worldsheet`; no sibling uses `MS13`; **single-source** |

**Disputed — reported, not picked (7 keys, 56 instances):**

| 08 key | occ | family ids (repos) | majority | why it is not settled here |
|---|--:|---|---|---|
| `ART9` | 45 | `gonzalez26ds`(02), `art9`(07), `ART9`(09) | `ART9`/`art9` (2 of 3 repos, case-insensitive) | the two family *conventions* point opposite ways: the sibling vote says `ART9`, but the family's canonical key list `SELF_CITATION_KEYS` (`scripts/tasks/preprint-notes.ts:50-58`) carries **`gonzalez26ds`** and no `ART9`, and 02 — the same repo that carries `gonzalez26cw` — carries `gonzalez26ds`. Applying the operator's CW6 logic would give `gonzalez26ds`; applying the sibling majority gives `ART9`. **Escalated to the operator.** (The three records also disagree on DOI: 02 `10.5281/zenodo.24635463`, 09 `10.5281/zenodo.24635463`, 07 `10.5281/zenodo.24772101`, 08 none.) |
| `Kie26` | 6 | `Kiely26`(03), `Kie26`(05) | **none (1–1)** | 08 deliberately re-keyed `Kiely26` → `Kie26` (`CIT-001` shard 2, correction 3); 03 still holds the old name |
| `Mal98` | 1 | `maldacena98`(01+02), `maldacena1998`(06+07), `Maldacena98`(03), `Mal98`(05), `Maldacena1998`(09) | **none (2–2, five ids)** | the family has never converged on this record |
| `Pag93` | 1 | `Pag93`(05), `Page1993`(09) | **none (1–1)** | 08 matches 05; 09 differs |
| `RS99` | 1 | `RS99`(05), `rs1999`(07) | **none (1–1)** | 08 matches 05; 07 differs |
| `SW98` | 1 | `SusskindWitten98`(03), `SW98`(05) | **none (1–1)** | 08 deliberately re-keyed `SusskindWitten98` → `SW98` (`CIT-001` shard 3, correction 7) |
| `dB25` | 1 | `dBr25`(05), `dB25`(09) | **none (1–1)** | 08 matches 09; 05 differs |

**Kept with a flagged variant (majority = 08's key):** `GH77` (03: `GibbonsHawking77`), `Jac95` (03: `Jacobson1995`), `SSS19` (02: `saad19`, 06+07: `saad2019`). No rename; the variants are recorded so a later family-wide sweep can see them.

**No family id exists (22 keys, 38 instances):** `BC94`, `BD82`, `BW76`, `Bos17`, `COW75`, `Dio87`, `Don21`, `FFF16`, `GB22`, `HPF19`, `JZ85`, `KR24`, `Kov15`, `MAQRO`, `NPT96`, `PZCB15`, `Pen03`, `Pen14b`, `Pen26`, `RR04`, `TE30`, `Unr76`. No sibling holds the record under any id (title *and* DOI both miss, and a title-similarity pass over all siblings returns no candidate above 0.5 Jaccard), so there is nothing to standardize *to*: the gate's "standardized family id" has no referent for these rows. Reported as a family-level gap, not silently left alone.

### 1.3 What one rename actually costs (the atomic unit)

For each renamed key, three surfaces move in one pass (family split-packing rule):

1. `main.tex` — every `\cite` instance of the old key (counts in §1.2; `CW6` alone is 35 instances on 35 lines);
2. `citation.csl.json` — the record's `id` (the lint is an exact lookup of each `\cite` key against the record ids: WIT-001 §8 G-2; `CIT-001:36` "csl ids == `\bibitem` keys");
3. the gates, run green afterwards: `pnpm run csl:check`, `pnpm run validate`, `pnpm run build`.

Side effects measured, not assumed:
- `scripts/tasks/preprint-notes.ts:50-58` — after `CW6` → `gonzalez26cw` the record enters `SELF_CITATION_KEYS`, so the task counts it (`plan.total += 1`) and then skips it (`isOwnRecord` is a DOI test, `preprint-notes.ts:89-93`; `10.5281/zenodo.21343602` ≠ this repo's concept DOI `10.5281/zenodo.25225157`). **No note changes**; only the "sibling record(s) left untouched" count in the task's message moves.
- The acronym `CW6` also appears as **prose**, not as a key, in three places the key rename does not touch: `tests/README.md:105`, `tests/test_tower_laws.py:19` and `:97`, and a comment at `scripts/tasks/preprint-notes.ts:16`. Under the operator's «no usamos ese acrónimo internamente» these are wording rows for the prose wave (DEC-001 A.3), not cite-id work.

---

## 2. The 7 imported `P` statements — declaration names, currency, coverage

Provenance of all seven: `main.tex` `\begin{imported}[…]` blocks, WIT-001 §4.6's list — `507`, `527`, `547`, `560`, `570`, `581`, `601`. Owner file: `03-crystalline-worldsheet/lean/CW6_complete_v2.lean` (the single `lean_lib` of `03-crystalline-worldsheet/lean/lakefile.toml`, `defaultTargets = ["CW6_complete_v2"]`). Every name below was **looked up in the current file**; none is recalled.

**Currency check (the renames).** `git -C 03-crystalline-worldsheet log --oneline -20 -- lean/` shows the atomic rename waves: `95aeabe` / `9e208de` / `45e74ec` (all camelCase declarations → snake_case), `7d13cd2`, `d7c7a35` (M-prefixed artifacts → descriptive names), `38e267a` (`ds_covers_half_hyperboloid` → `dS_covers_half_hyperboloid`, "to match the manuscript"), `c0218c0` (dead libs removed), `a9fb33e` (trivial namespaces normalised). `03`'s `docs/witness-decisions.md:44` (WD-23) records the id-naming standard and the guard *"every Lean id cited must exist in the Lean file"*. Consequence for this report: **a name is only quoted if it exists at the quoted line today**; the pre-rename spellings (`camelCase`, `ds_covers_half_hyperboloid`) are not offered anywhere below. One stale artefact is noted for honesty: `03/lean/README.md` still describes the removed `CW3_Backing` library — documentation, not a declaration.

| # | site | the sentence's claim (verbatim tail) | owning declaration(s) — `lean/CW6_complete_v2.lean:line` (namespace) | current? | verdict |
|--:|---|---|---|---|---|
| 1 | `main.tex:507` (env `imp:tower`, title `\cite{CW6}`) | "The phase $e^{i\sigma\log\golden}$ that runs through the levels never closes, since $\golden$ is irrational~\cite{ART9}." | **none for this claim.** Nearest, both off-claim: `irrational_sqrt5 : Irrational (Real.sqrt 5)` `:590` (`PaperM6`) — proves √5, not φ; `worldline` def `:2883` + `worldline_modulus : ‖worldline τ‖ = 1/2` `:2886` (`PCFEntropyDOF`) — the phase's modulus, not its non-periodicity | both exist, both current | **NOT-FOUND** — `grep -nE 'Irrational'` over the corpus returns exactly two hits (`:590`, `:627`, both √5); no declaration states φ is irrational, and none states that the clock phase never repeats (`grep -nE 'Cram|Variance|never closes|dense'` → 0 relevant hits). Nothing may be printed in this bracket. |
| 2 | `main.tex:527` (env `imp:modulus`, `\cite{CW6}`) | "…the horizon … does not factorise into interior and exterior, and the firewall ambiguity of~\cite{AMPS13}, which needs an ensemble to average over, does not arise." | `separable_iff_top_eigenvalue_one : (p = p^2 ↔ p = 1) ∧ (p ≠ 1 → p^2 < p)` `:4493`; `no_separable_parts …` `:4519` (root namespace); `eigenvalues_modulus_half : ‖OmegaEigenvalue k‖ = 1/2` `:1731` (`V11fig`); `omega_flow_invariant : ‖Ω(θ+t)‖ = ‖Ω θ‖` `:1777` (`V11fig`); `binary_entropy_half : H(1/2) = 1` `:2359` (`PCFEntropyDOF`) | all present at those lines | **PARTIAL** — the eigenvalue criterion and the modulus are proved exactly; the *ensemble/firewall* inference is not: `grep -nE 'firewall|ensemble'` hits only comments (`:3952`, `:3998`, `:4004`, `:4055`, `:4080`, `:4201`), never a theorem. 03's own bracket for the firewall proposition is `04-implications.tex:104` → `[omega_flow_invariant, bridge_cocycle, bridge_inverse, bridge_compose]`. |
| 3 | `main.tex:547` (env `imp:units`, `\cite{CW6,ART9}`) | "…horizon~\cite{ART9}. `\tier{P}` for the **identities and the rotation**; the identification of $G_N$ with $|\Omega|$ … are `\tier{R}`." | rotation: `wick_squares_flip_sign : (i*t)^2 = -(t^2)` `:1813` (`V11fig`) and `internal_wick : (i*t)^2 = -(t)^2` `:3174` (`PCFEntropyDOF`); identities: `eps0_Mpcf_pi : ε0 * Mpcf = π` `:3039` (`PCFEntropyDOF`), `M_eq_Mpcf` `:4976` (`GravitySectorPCF`), `holographic_area_factor : (1/2)^2 = 1/4` `:2160` (area-law constant), `S_GH = area/(4*GN)` def `:5033` + `GN = mu3` def `:4778`, `hubble_descends_tower : H^2 = 2*φ^(-σ)` `:5070`, `ds_temperature = H/(2π)` def `:2110` + `ds_beta_reciprocal` `:2119` (`SitterPCF`) | all present at those lines | **PARTIAL** — covered: the rotation sign flip, `ε₀Mpcf = π`, `M = Mpcf`, the `1/(4G_N)` constant, `H(σ)² = 2φ^{-σ}`, `T_GH = H/2π`. **Not found:** the radius identity `ϱ(σ)=φ^{σ/2}/√2` (`grep -nE 'Real.sqrt 2'` → only `sqrt2_mediation :198` and unrelated `:5309+`, neither a radius), and the unit identities `T = u/Mpcf`, `M T = u^2` (`grep -nE '\bdef u\b|M_PCF \* u|u = M'` → 0 hits). |
| 4 | `main.tex:560` (env `imp:bridge`, `\cite{CW6}`) | "…the entanglement between the two fragments of the environment of a central system, mediated by that system, is the bridge that joins them." (the env also states `T(σ₁,σ₂)T(σ₂,σ₃)=T(σ₁,σ₃)` and `T(σ₁,σ₂)T(σ₂,σ₁)=1`) | `bridge_cocycle : T σ₁ σ₁ = 1 ∧ T σ₁ σ₂ * T σ₂ σ₁ = 1 ∧ T σ₁ σ₂ * T σ₂ σ₃ = T σ₁ σ₃` `:1618`, `bridge_inverse` `:1606`, `bridge_compose` `:1611` (`PaperS3a`); identification: `er_epr_state_eq_geometry : k • rho C h = projector C h` `:2994`, `er_epr_bridge : P + (1-P) = 1 ∧ P*(1-P) = 0` `:3002` (`PCFEntropyDOF`) | all five present at those lines | **COVERS** — the cocycle pair is proved verbatim and is exactly the bracket 03 prints for the same proposition (`03-derivations.tex:602` → `[bridge_cocycle, bridge_inverse, bridge_compose]`); the identification clause is owned by 03's own mark at `04-implications.tex:1289` → `[er_epr_state_eq_geometry, er_epr_bridge]`. Caveat, stated not hidden: `er_epr_*` prove state = projector *in 03's formulation* (rank-rescaled density matrix); 08's "fragments of the environment" wording is 08's phrasing of that identity, not a theorem with that phrasing. |
| 5 | `main.tex:570` (env `imp:observer`, `\cite{CW6,Kie26,Zur09}`) | "…`\tier{P}` for the identities;" — $V^\dagger V=1$, $4\mu^2=1$ at $\mu=\frac12$, $\tau_F=\tau_D/\sqrt{2f}$, $\tau_F=\tau_D \iff f=\frac12$, and "the Cramér–Rao inequality $\mathrm{Var}\ge1/F$ leaves the deviation $\tfrac12=\mu$." | `fisher_unit_iff : 4*m^2 = 1 ↔ m = 1/2` `:5681`; `fisher_time_lock : τD/√(2f) = τD ↔ f = 1/2` `:5720` (`CW5FaceLinks`); `bulk_boundary_isometry` `:4336` (the lattice reading of `V†V=1` that 03 marks at `02-methods.tex:292`); `H_half_one_bit` `:5695`, `projection_closed_form` `:5707` | all present at those lines | **PARTIAL** — the two threshold identities are proved *iff*-exact; the isometry exists only in its lattice form; **no declaration covers the Cramér–Rao step**: `grep -nE 'Cram|Cramer|Variance'` → 0 hits in the corpus. |
| 6 | `main.tex:581` (env `imp:weld`, `\cite{CW6,ART9}`) | "…`\tier{P}`; that the bits of the observer, the entropy of the horizon, the entropy of the Clausius relation and the modes of matter are one mechanism is the axiom, `\tier{R}`." (the env states the Jacobson premises, $\delta Q=T\,\delta S$ ⇒ Einstein with $G_N=\frac12$, and the modular flow = boost) | premises: `ds_einstein_lambda : Λ = 3*H^2` `:2014` (`SitterPCF`), `R_AB_einstein : ricci_coeff 4 (-1) 0 = -4` `:900`, `G_AB_pcf : einstein_coeff 4 (-1) 0 = 6` `:904` (`CurvatureCoeffs`) — 03's own mark at `04-implications.tex:629`; flow: `modular_generator_is_entropy` `:5115`, `modular_generator_is_LL_over_T` `:5124`, `modular_generator_is_tower` `:5133`, `scale_flow_is_dilation` `:5155`, `hubble_descends_tower` `:5070` (`GravitySectorPCF`) | all present at those lines | **PARTIAL** — the throat's Einstein space and the modular-flow identities are proved; the **Clausius → Einstein derivation is not in Lean**: `grep -niE 'clausius|jacobson'` → 0 hits; "one spacetime, not a family of vacua" has no declaration either (`grep -nE 'vacua'` → 0). |
| 7 | `main.tex:601` (env `imp:sat`, `\cite{CW6,ART9}`) | "…`\tier{P}` for the **bound, the warp and the agreement in four dimensions**." ($2\pi z^2\ge\pi z\iff z\ge\frac12$; $z^{-2}=\golden^{-2\sigma}$ unbounded; $\Lambda(0)=3/G_N=6$ vs $|\Lambda_5|=d(d-1)/2=6$) | agreement: `two_routes_to_six : (n+1)*n = 4*n ↔ n = 3` `:5636`, `lambda_magnitude_eq_level : (4*(4-1))/2 = σ_Λ 3` `:1582` (`CWfig`), `lambda5_pcf : -(einstein_coeff 4 (-1) 0) = -6` `:907`, `G_AB_pcf` `:904` (`CurvatureCoeffs`) — 03's own mark at `04-implications.tex:688`; `zThroat σ = φ^σ` def `:3079` | all present at those lines | **PARTIAL** — the *agreement* is proved (and 08's own suite re-checks it: `tests/test_throat_bulk.py:253`, `test_patch_and_throat_constants_agree_only_in_four_dimensions`, docstring names `main.tex:600`, `:601`, `:1115-1116`); **the bound and the warp are not**: `grep -nE '2 \* Real\.pi \* z|z \^ 2'` → 0 hits; no `Tendsto … zThroat` exists. |

**Coverage tally of the 7:** COVERS **1** (`560`) · PARTIAL **5** (`527`, `547`, `570`, `581`, `601`) · NOT-FOUND **1** (`507`).

Under DEC-001 §2's first disposition, only `main.tex:560` may become `\witness[<decl>]{P}~in~\cite{<family id>}` today, and even there the bracket must carry the name **with its provenance beside it** (`in~\cite{gonzalez26cw}` after the §1 rename, not `CW6`). The five PARTIAL sites are **listed for the operator**, exactly as DEC-001 §2 says: each needs either a narrowed sentence (drop the clause no declaration covers) or a new declaration in `03` — neither is a report's decision. `507` has no name to print and goes to prose unless the author asks for a declaration to be written.

---

## 3. Own-claim `P` sites — the artifact that recomputes each statement

Classes: **SYMBOLIC** = the test manipulates `sympy` symbols (`sp.*` on symbols); **NUMERIC** = floats with `np.isclose`/`np.allclose` or a slack named in `spclock.constants`; **NO TEST** = no artifact recomputes the statement. Test ids are quoted with `tests/<file>:line` (the `def` line).

### 3.1 The 15 own-claim prose sites

| site | the statement the mark closes | test id (`file:line`) | class | binding evidence |
|--:|---|---|---|---|
| `668` | the gloss itself: "the [S] of an identifier, a proof checked symbolically, is `\tier{P}` here" | — | **NO TEST** | nothing to recompute; this is the device's definition (DEC-001 A.1/G4 rewrites it) |
| `684` | `prop:phase`, eq:`clockphase` — the $\lim_{c\to\infty} mc^2(T-t)/\hbar$ equals the phase | `test_newton_potential_wave_solves_the_drifting_equation` (`tests/test_background_slides.py:73`), `test_minkowski_time_limit_is_the_penrose_phase` (`:121`) | **SYMBOLIC** | both named in the proof, `main.tex:692` ("Both steps are verified symbolically"); both call `sp.diff`/`sp.limit` |
| `758` | `prop:orth` — $F_t = 4p(1-p)E^2/\hbar^2$, minimum at $t=\pi\hbar/E$ | `test_fisher_information_of_two_branches_is_4p1_minus_p` (`tests/test_decoherence_and_units.py:284`), `test_orthogonalisation_time_is_pi_hbar_over_gap` (`tests/test_background_slides.py:141`) | **NUMERIC** | both cited at `main.tex:776` ("results I.3 and C2"); float assertions with slacks, no `sp.*` |
| `793` | `prop:clausius` — $E_G^\infty=\tfrac35 T_R S_{BH}=\tfrac35 T_{GH}(\sigma_R)S(\sigma_m)$ | `test_separated_branches_energy_is_three_fifths_tr_sbh` (`tests/test_tower_laws.py:108`), `test_size_level_energy_is_three_fifths_tgh_s` (`tests/test_two_level_lump.py:65`) | **NUMERIC** | cited in the proof, `main.tex:799` (R1.4, R2.1); grid fixtures + `SLACK_R1_4`, `SLACK_R2_1` |
| `826` | `prop:Etemp` — $E_G^\infty=\tfrac65 Gm^2/R$ for widely separated branches | `test_energy_equals_the_temperature_variance_form` (`tests/test_orbits_and_temperatures.py:341`) | **SYMBOLIC** | cited in the proof, `main.tex:831` (E5); `sp.symbols` + `sp.integrate` |
| `859` | eq:`bits` — $\Delta S = \Mpcf E_G/u = E_G/T = S(\sigma^*_u)$, $\Delta S\,\tau=\pi\Mpcf\hbar/u$ | `test_clock_level_energy_equals_shifted_epsilon` (`tests/test_bridge_clocks.py:175`), `test_unit_shift_is_101_78_levels` (`tests/test_decoherence_and_units.py:191`), `test_delta_s_bits_match_the_shifted_level` (`tests/test_mass_accounts.py:167`) | **NUMERIC** | cited in the proof, `main.tex:867` (R3.5, V3, D6) |
| `894` | `prop:halfcell` — $r_s\ge\ell/2 \iff m\ge m_P/2\sqrt2 = 7.69\,\mu$g | `test_horizon_saturates_the_area_law_at_planck_over_2sqrt2` (`tests/test_half_cell.py:61`), `test_half_cell_threshold_is_pi_over_two_bits` (`tests/test_half_cell.py:89`) | **NUMERIC** | cited in the proof, `main.tex:899` (R6.1, R6.2) |
| `923` | $H(\sigma)=\sqrt2\,\golden^{-\sigma/2}$ descends the tower as the colour gap does | `test_the_two_temperatures_of_the_tower_differ` (`tests/test_two_level_lump.py:96`) — also evaluated inside `test_gap_ratio_equals_two_pi_squared_over_root_mpcf` (`tests/test_page_entropy.py:171`, its `:166` builds `√2·φ^{-σ/2}/2π`) | **NUMERIC** | **no docstring names `923`**: the binding is by content (R2.2 asserts `T_GH(0)/T_GH(10) = φ^5`, i.e. the `φ^{-σ/2}` law), not by a site line — recorded as such, not upgraded |
| `932` | eq:`gapratio` — $\Delta_{colour}/T_{GH} = 2\pi^2/\sqrt{\Mpcf} = 2.397$, level-independent | `test_colour_gap_over_temperature_is_level_independent` (`tests/test_page_entropy.py:150`), `test_gap_ratio_equals_two_pi_squared_over_root_mpcf` (`:171`) | **NUMERIC** | both named in the sentence, `main.tex:932` (PG4, PG5) |
| `957` | `prop:bridge` — $T(\sigma_1,\sigma_2)$ exceeds one downward and $\to S(\sigma_1)/S(\sigma_2)$ as levels grow | `test_bridge_ratio_in_bits_is_the_entropy_sum` (`tests/test_bridge_clocks.py:119`), with `test_bridge_ratio_is_a_cocycle_and_round_trip` (`:104`) and `test_bridge_carries_the_clock_ratio_from_sigma_639` (`:209`) | **NUMERIC** | R3.1–R3.4 are style B ("not named in the prose", `tests/test_bridge_clocks.py:4-5`); B1 is cited one paragraph later, `main.tex:966`. Binding by content again — **no docstring names `957`** |
| `988` | `prop:fragment` — the short-time laws ($\log|r_K|\simeq-2t^2\sum g_k^2$, $\tau_F$ law, $R(t)=\lfloor2(t/\tau_D)^2\rfloor$, the pair ratio) | `test_kiely_fisher_is_four_times_distinguishability` (`tests/test_fisher_redundancy.py:112`), `test_redundancy_is_floor_of_2t2_over_tau_d2` (`:195`), `test_half_the_environment_records_at_tau_d` (`:149`), `test_golden_partition_gives_the_record_to_the_larger` (`:250`) | **NUMERIC** | cited in the proof and the paragraph, `main.tex:993-995`, `:1006-1008` (U2, U4, U5, U3); seeded draws (`SEED_U`), no `sp.*` |
| `1028` | `prop:page` — the deficit $\tfrac12 e^{S_A-S_B}$ under $f_A\le\tfrac12$ | `test_page_condition_is_the_half_threshold` (`tests/test_page_entropy.py:92`) | **NUMERIC** | its docstring names `main.tex:1027`; `test_page_entropy_matches_the_exact_formula` (`:53`) backs the surrounding proposition |
| `1056` | K5 — "None of these admits a term of heating" | — | **NO TEST** | the suite registers the claim as untestable by design: `tests/test_bridge_clocks.py:31-33` ("`R3.6` … is registered — a reading claim … no test and no `\testref`") and `tests/README.md:104` |
| `1074` | `prop:bulk` — $\sum_{j=0}^{k}S(\sigma_0+j)=S(\sigma_0+k+2)-S(\sigma_0+1)$ | `test_bulk_below_a_level_fits_the_area_count` (`tests/test_throat_bulk.py:75`) | **NUMERIC** | docstring names `main.tex:1072` and `main.tex:1078`; float sums at `SLACK_H1` (exact-integer anchor for the printed list) |
| `1093` | `prop:converge` — $R_{AB}t^At^B=4$, $R_{AB}k^Ak^B=0$, $R_{ABCD}R^{ABCD}=40$, finite affine reach | `test_throat_metric_satisfies_the_einstein_condition` (`tests/test_throat_bulk.py:102`), `test_throat_has_constant_curvature_and_finite_affine_reach` (`:173`) | **SYMBOLIC** | both named at `main.tex:1100` ("checked symbolically, results H2 and H3"); H2 builds the metric and Ricci in `sp.diff`/`sp.simplify`, H3 in `sp.integrate`/`sp.simplify` |

**Tally of the 15:** SYMBOLIC **3** (`684`, `826`, `1093`) · NUMERIC **10** (`758`, `793`, `859`, `894`, `923`, `932`, `957`, `988`, `1028`, `1074`) · NO TEST **2** (`668`, `1056`).

### 3.2 The 7 criterion-table cells (`1178`–`1184`) and the legend (`138`)

| site | cell | artifact behind the criterion (`file:line`) | class |
|--:|---|---|---|
| `1178` | K1 equivalence in superposition | `test_newton_potential_wave_solves_the_drifting_equation` (`tests/test_background_slides.py:73`), `test_minkowski_time_limit_is_the_penrose_phase` (`:121`), `test_phase_derivatives_give_the_two_slide_rules` (`:101`), `test_accelerated_orbit_is_the_boost_orbit_of_the_patch` (`tests/test_orbits_and_temperatures.py:122`), `test_interval_is_rindler_and_two_point_is_periodic` (`:242`), `test_energy_equals_the_temperature_variance_form` (`:341`) | **SYMBOLIC** (all six call `sp.*`) |
| `1179` | K2 a time with its law | `test_orthogonalisation_time_is_pi_hbar_over_gap` (`tests/test_background_slides.py:141`), `test_fisher_information_of_two_branches_is_4p1_minus_p` (`tests/test_decoherence_and_units.py:284`) | **NUMERIC** |
| `1180` | K3 objectivity without a conscious observer | `test_page_condition_is_the_half_threshold` (`tests/test_page_entropy.py:92`), `test_half_the_environment_records_at_tau_d` (`tests/test_fisher_redundancy.py:149`), `test_golden_partition_gives_the_record_to_the_larger` (`:250`) | **NUMERIC** |
| `1181` | K4 finiteness | `test_horizon_saturates_the_area_law_at_planck_over_2sqrt2` (`tests/test_half_cell.py:61`), `test_half_cell_threshold_is_pi_over_two_bits` (`:89`) | **NUMERIC** |
| `1182` | K5 no heating | bridges: `test_bridge_ratio_is_a_cocycle_and_round_trip` (`tests/test_bridge_clocks.py:104`); energy per bit: `test_energy_per_bit_is_constant` (`tests/test_tower_laws.py:80`) — **the isometry has no test in 08** (it is `imp:observer`, external), and the "no heating" half is the registered no-test `R3.6` (`tests/test_bridge_clocks.py:31-33`) | **NUMERIC**, partial (two of the three limbs tested; the third has no artifact) |
| `1183` | K6 scale | `test_clock_level_energy_equals_shifted_epsilon` (`tests/test_bridge_clocks.py:175`), `test_time_scale_conjugacy_is_pi_mpcf` (`tests/test_tower_laws.py:96`) | **NUMERIC** |
| `1184` | K7 the environment defined | `test_spin_star_tau_matches_tau_d_over_root_2f` (`tests/test_decoherence_and_units.py:89`), `test_half_the_environment_records_at_tau_d` (`tests/test_fisher_redundancy.py:149`) | **NUMERIC** |
| `138` | the page-1 `Tiers.` legend (`\tier{P} proved; …`) | — | **NO TEST** — the legend asserts no quantity; DEC-001 A.1/G1 deletes the line |

**Tally of the 8:** SYMBOLIC **1** (K1) · NUMERIC **6** (K2–K7) · NO TEST **1** (legend).

---

## 4. Ownership and coverage summary — the 30 `P` sites

30 `P` marks = 7 imported + 15 own-claim prose + 7 table + 1 legend (WIT-001 §2.1).

| disposition (DEC-001 §2) | sites | count | what it needs |
|---|---|--:|---|
| **external declaration** `\witness[<decl>]{P}~in~\cite{<family id>}` — ready today | `560` | **1** | name verified in `lean/CW6_complete_v2.lean:1618/1606/1611` + `:2994/3002`; cite id `CW6` → `gonzalez26cw` first (§1.2) |
| **external declaration**, coverage below `COVERS` — **listed for the operator** | `527`, `547`, `570`, `581`, `601` | **5** | each has real current declarations for part of its sentence (§2) and a named gap; the fix is a narrowed sentence or a new declaration in `03`, neither decided here |
| **prose** — no owning artifact for the sentence as stated | `507`, `668`, `1056`, `138` | **4** | `507`: no Lean name exists for "φ irrational ⇒ phase never closes"; `668`: the gloss; `1056`: registered no-test `R3.6`; `138`: legend deleted by G1 |
| **suite check** `\witness[\testref{id}]{P}` — symbolic, the manuscript's own `[S]`→`P` mapping (`main.tex:667-668`) | `684`, `826`, `1093` | **3** | the three ids are **already pinned**: `test_newton_potential_wave_solves_the_drifting_equation` and `test_minkowski_time_limit_is_the_penrose_phase` are cited at `main.tex:692`, `test_energy_equals_the_temperature_variance_form` at `main.tex:831`, and all three sit in `PINNED_TESTREFS` (`tests/test_contract.py:97`, `:94`, `:82`). Entering the brackets changes no pin — the edit is the bracket alone, and `test_testref_set_is_pinned` stays green without a pin update |
| **class change `P`→`N` required** — the only artifact is numeric, and A.3 forbids a silent reclassification | `758`, `793`, `859`, `894`, `923`, `932`, `957`, `988`, `1028`, `1074` | **10** | **listed for the operator**, not decided: numeric tests recompute these statements (§3.1) but cannot witness a `P` under the `[S]`→`P` definition |
| **table cells** | `1178`–`1184` | **7** | per DEC-001 A.1/G2 the status half of the `Where; tier` column is dropped and the status stays in the prose of `ssec:proved` (`main.tex:1193-1199`), so these seven do **not** become witnesses; their artifact classes (K1 SYMBOLIC, K2–K7 NUMERIC) are recorded above for that prose |
| **sum** | | **30** | 1 + 5 + 4 + 3 + 10 = 23 prose/imported sites + 7 table = 30 |

**Headline numbers.**

- **26 of the 30 `P` sites have a real owning artifact today** — 6 by an external Lean declaration in `03-crystalline-worldsheet/lean/CW6_complete_v2.lean` (of which exactly **1** reaches `COVERS`), 20 by a test of this repository's suite (**4 symbolic, 16 numeric**); **4 have none** (`507`, `668`, `1056`, `138`).
- **Under the operator's option (c), only 4 sites can carry a name without a further decision**: `560` (external declaration) and `684`, `826`, `1093` (symbolic `\testref`). The **22** sites that need a decision first are 5 imported with partial coverage, 10 own-claim whose only artifact is numeric, and the 7 table cells (which leave the alphabet entirely under G2); the remaining **4** (`507`, `668`, `1056`, `138`) have no artifact at all and go to prose. 4 + 22 + 4 = 30.
- **Names are all verified current**: every declaration quoted in §2 exists at the quoted line of the working tree, after the atomic snake_case/namespace rename waves visible in `git -C 03 … log --oneline -20 -- lean/`. No pre-rename spelling is offered, and no name was invented for a claim no declaration covers (`507` stays empty).

**Cite-id work implied, in one line:** 3 renames × (their `\cite` instances + their `citation.csl.json` `id`) = **38 `\cite` instances and 3 record ids** (`CW6`→`gonzalez26cw` 35, `DL97`→`DeserLevin1997` 2, `MS13`→`MaldacenaSusskind13` 1), **7 keys / 56 instances held for the operator's ruling** (the `ART9` case is the one that decides which convention the family follows), **17 keys / 26 instances unchanged**, and **22 keys / 38 instances with no family id to move to**.

---

## 5. What this report deliberately does not do

1. **It picks no disputed cite id.** The seven FLAG rows of §1.2 are reported with their majorities (or the absence of one) and escalated; `ART9` is written out in full precisely because its two readings — sibling majority `ART9` vs the family canonical list `gonzalez26ds` — imply opposite conventions for the whole gate.
2. **It writes no witness name where none exists.** `main.tex:507` has no declaration for its claim; the row says `NOT-FOUND` and quotes the grep.
3. **It issues no binding verdicts** (`OK`/`PART`/`BAD`) — that is W3's reading pass; §3 gives the *class* and the *id*, which is what DEC-001 §3 said WIT-002 would supply.
4. **It changes no class.** The 10 numeric own-claim sites are listed for the operator because DEC-001 A.3 forbids a silent `P`→`N`.
5. **It does not rebuild `03`'s Lean corpus.** Currency was established by grep against the working tree and by the rename log; `lake build` was not run (read-only wave).
6. **Line numbers are a snapshot** of these working trees, per the reports convention; this file is never edited to follow them — a later state is a later report.

## Related documents

- `docs/reports/20261215_WIT-001_tiers_to_witness_migration_map.md` — §4.6 (the alphabet gate), §5 (the id supply), §10 (G5).
- `docs/reports/20261215_DEC-001_wit001_author_rulings.md` — A.2 (option (c), the acronym, ownership/coverage) and §2 (the three dispositions this report makes concrete).
- `docs/reports/20261214_CIT-001_49_record_verification.md` — the 49 records, the seed re-keys (`gonzalez26cw`→`CW6`, `GibbonsHawking77`→`GH77`, `Jacobson1995`→`Jac95`, `Kiely26`→`Kie26`, `MaldacenaSusskind13`→`MS13`, `saad19`→`SSS19`, `SusskindWitten98`→`SW98`) that §1.2 now has to reverse or confirm.
- `tests/README.md` — the module→site table used in §3.
- `03-crystalline-worldsheet/docs/witness-decisions.md:44` (WD-23) — the id-naming standard and the "every Lean id cited must exist" guard behind §2's currency check.
