# WIT-005 — the 72 remaining `\tier` marks and the 52 uncited pins, re-applied

| field | value |
|---|---|
| id | `WIT-005` |
| title | Scripted census of the 72 `\tier` marks left in `main.tex`, their family-rule dispositions, the re-anchoring map for the 52 pinned ids his body does not cite, and the `C2`/`V2` resolutions |
| role | **step 1 of wave W7** of `docs/reports/20261216_MRG-002_incoming_author_provenance_merge_plan.md` §4 — the map step 2 (the prose wave) executes from |
| date | 2026-12-16 |
| repository | `08-sp-clock`, HEAD `775f1fc`; tree as found, with four pre-existing unstaged build files (`.zenodo.json`, `CITATION.cff`, `build/document-v0.3.0.pdf`, `checksums.txt`) — not touched |
| writes | **this file only.** No other repository file was written; no edit to `main.tex`, `tests/`, `lean/` or any other `docs/` file; no commit; the only `git` invocation was the read-only `git show ee6a500:main.tex` (md5-verified against a pipe: `c46e3860ed7edb2fceeb39e307c32ed2`) |
| measured by | python scripts through `execute_code` for the census and the sentence matching, `uv run pytest` for every binding verdict, `grep -n` over `lean/LifetimeSuperposition.lean` for every declaration name quoted |

## 0. Method — the commands behind every number

```text
regex census of \tier over main.tex                            -> 72 marks / 57 lines; P 35, R 17, N 11, L 9
sentence + context extraction around each mark (python)         -> section A
uv run pytest tests/test_contract.py::test_testref_set_is_pinned
   -> "only pinned: [52 ids]", "only in tex: []"                -> the list of section C (the test FAILS, as expected)
git show ee6a500:main.tex  (read-only; md5 identical to pipe)   -> the previous round's text for the map
word-window matching of each pinned sentence, ee6a500 -> now    -> section C verdicts
uv run pytest -v <11 named tests>                               -> the binding evidence of section B.4
grep -n <name> lean/LifetimeSuperposition.lean                  -> every declaration name quoted in B.3
```

Prior reports read **only for the sections cited**:

- `20261215_DEC-001_wit001_author_rulings.md` §1 (A.1 — the rulings G1–G4).
- `20261215_HAND-001_numeric_p_sites_witness_N.md` §2 (the ten `P` → `N` sites).
- `20261215_WIT-001_tiers_to_witness_migration_map.md` (the map this report re-runs over his text).
- `20261215_WIT-002_witness_names_and_cite_ids.md` §2 (the seven imported `P` statements), §3.1 (the 15 own-claim sites), §3.2 (the table cells).
- `20261215_WIT-003_binding_readings.md` §3–§7 (chosen ids and their `OK`/`PART`/`BAD` verdicts).
- `20261216_WIT-004_g10_confinement_witness.md` §6 (the recommended bracket form for the confinement site).

**This wave writes no prose.** Every row below is a disposition for step 2; the `L`/`R` list is the
author-review list MRG-002 Q6 asks for, and the `PART` rows are its judgement block.

### 0.1 Counts at a glance

| measure | value |
|---|---|
| `\tier{…}` marks in `main.tex` | **72** on **57** lines (7 lines carry two marks and 4 carry three: 46 + 7·2 + 4·3 = 72) |
| classes | `P` 35 · `R` 17 · `N` 11 · `L` 9 |
| marks carrying ids in the bracket (`k`) | **0** — every mark is bare `\tier{X}`; no bracket in this body holds an id, so `k = 0` and `L = 1` for all 72 |
| marks inside the `K1`–`K8` criteria table | **15** (lines 1610–1617) |
| marks outside the table | **57** |
| pinned ids his body does not cite | **52** — `test_testref_set_is_pinned` fails with `only pinned: […]` and `only in tex: []` |
| pin verdicts | **52 RE-ANCHOR · 0 MERGED · 0 DROPPED-BY-AUTHOR** (five rows carry a wording change, §C.2) |
| `C2` | resolved MRG-002 §3.1: keep ours, port the `G` delta only (§D) |
| `V2` | the pin re-enters his `(result V2)` clause at `main.tex:1436`; its test is **failing today** (§E) |

## A. Census of the 72 remaining `\tier` marks

One row per mark, in file order. Columns are measured, not judged:

- **k** — ids in the bracket; **L** — characters of the bracket content. Both are read off the mark as written: all 72 are bare, so `k = 0`, `L = 1` (the class letter).
- **sole** — the mark is the entire content of its source line.
- **context** — `position/what follows the mark up to the end of its sentence`: `final` = the mark stands after a sentence-final period; `medial` = it sits inside a sentence; `env-end` = `\end{…}` follows, `co-predicate` = another `\tier` follows in the same sentence (the junction class), `prose` = prose follows, `table-cell` = a `&` cell follows, `semicolon-chain` = a `;` continues the list, `macro` = a `\` follows.
- **anchors** — macro references present in the sentence the mark attests (`cite`, `ref`, `eqref`, `testref`, `Lean`, `code`); `none` means the sentence points at nothing at all.
- **sentence tail** — one sentence, verbatim: the tail of the sentence the mark attests (the claim), truncated at the left with `…`.

| line | cls | k | L | sole | context | anchors | verbatim sentence tail |
|---:|:--:|--:|--:|:--:|---|---|---|
| 754 | P | 0 | 1 | 0 | `final/env-end` | cite | …d{equation} The phase $e^{i\sigma\log\golden}$ that runs through the levels never closes, since $\golden$ is irration… |
| 774 | P | 0 | 1 | 0 | `final/env-end` | cite | … factorise into interior and exterior, and the firewall ambiguity of~\cite{AMPS13}, which needs an ensemble to averag… |
| 794 | P | 0 | 1 | 0 | `final/co-predicate` | cite | …(\sigma)/2\pi$, and the causal diamonds of a geodesic observer are nested, one for each level below that of its horizon… |
| 795 | R | 0 | 1 | 0 | `medial/prose` | none | \tier{P} for the identities and the rotation; the identification of $G_N$ with $\|\Omega\|$ and the reading of a level a… |
| 807 | P | 0 | 1 | 0 | `final/env-end` | cite | …: the entanglement between the two fragments of the environment of a central system, mediated by that system, is the bridge that… |
| 817 | P | 0 | 1 | 0 | `final/co-predicate` | none | … bound $F=4$ of the Fisher information of the record, the Cram\'er--Rao inequality $\mathrm{Var}\ge1/F$ leaves the de… |
| 818 | L | 0 | 1 | 0 | `medial/prose` | none | \tier{P} for the identities; |
| 828 | P | 0 | 1 | 0 | `final/co-predicate` | cite | … to another is the modular flow of the patch, that is, its boost~\cite{BW76}: the tower is one spacetime with levels,… |
| 829 | R | 0 | 1 | 0 | `medial/prose` | none | …ts of the observer, the entropy of the horizon, the entropy of the Clausius relation and the modes of matter are one … |
| 848 | P | 0 | 1 | 0 | `final/prose` | none | …nt $\Lambda(0)=3/G_N=6$, and the throat has $\|\Lambda_5\|=d(d-1)/2=6$: the two agree only in four dimensions with $G_N… |
| 864 | P | 0 | 1 | 0 | `final/co-predicate` | ref+cite | …evel at which that weight exceeds $\tfrac12$ and at which the Hubble rate $H(\sigma)$ of Imported statement~\ref{imp:… |
| 866 | R | 0 | 1 | 0 | `medial/prose` | cite | …identity and the thresholds; that $N/2$ is the level $L_0$ of the boundary theory is the physical side of axiom (F7) … |
| 884 | N | 0 | 1 | 0 | `medial/prose` | eqref+ref | …tion of the first form of~\eqref{eq:EG} and, by a Monte Carlo sampling, against the second (results I.4 of the script… |
| 886 | N | 0 | 1 | 0 | `medial/prose` | none | For a thin shell, whose field vanishes inside and jumps at $R$, the same integral gives $\EG=Gm^2/R-Gm^2/d$ for $d\ge2… |
| 951 | P | 0 | 1 | 0 | `medial/prose` | none | The script uses the tiers of this article; its tag [S], a proof checked symbolically, is |
| 968 | P | 0 | 1 | 0 | `final/env-end` | none | …hbar}=\frac m\hbar\Bigl(\frac{g^2t^3}{6}+gtz\Bigr), \end{equation} which is the phase of $\Lambda$ with the sign of $… |
| 1003 | L | 0 | 1 | 0 | `medial/prose` | none | Along it the one invariant state is thermal at \begin{equation}\label{eq:accT} 2\pi T_a=\sqrt{H^2+a^2}=\frac H\chi \en… |
| 1032 | R | 0 | 1 | 0 | `medial/prose` | cite | …e diamonds of geodesic observers; reading the accelerated observer by the level of its temperature, and that all this… |
| 1042 | P | 0 | 1 | 0 | `final/env-end` | none | The quantum Fisher information of the state with respect to $t$ is $F_t=4p(1-p)\,E^2/\hbar^2$. |
| 1077 | P | 0 | 1 | 1 | `medial/env-end` | none | \end{equation} |
| 1110 | P | 0 | 1 | 0 | `final/env-end` | none | …or the uniform ball each placement alone contributes $\tfrac35\,Gm^2/R$, and widely separated branches give $\EG^{\in… |
| 1124 | R | 0 | 1 | 0 | `medial/prose` | none | That reading is |
| 1143 | P | 0 | 1 | 0 | `final/co-predicate` | ref | …*_u),\qquad \Delta S\,\tau=\pi\Mpcf\,\frac{\hbar}{u}, \end{equation} with $T=u/\Mpcf$ the temperature of Imported sta… |
| 1144 | N | 0 | 1 | 0 | `medial/prose` | none | \tier{P}; the shift is |
| 1178 | P | 0 | 1 | 0 | `final/env-end` | none | The level of the horizon of a mass lies at or above the saturation if and only if $r_s\ge\ell/2$, that is, $m\ge m_P/2… |
| 1201 | N | 0 | 1 | 0 | `medial/co-predicate` | ref+cite | …dges, read as a fluid, and their condensation confines the colour flux into a tube, as in the dual superconductor of … |
| 1202 | L | 0 | 1 | 0 | `medial/prose` | ref+cite | …condensation confines the colour flux into a tube, as in the dual superconductor of 't~Hooft and Mandelstam \tier{N} … |
| 1203 | R | 0 | 1 | 0 | `medial/prose` | ref | …ges of colour are thus closed into flux tubes, while those of $U(1)$ stay open and record (\S\ref{ssec:records}); tha… |
| 1207 | P | 0 | 1 | 0 | `medial/prose` | none | … descends as $\golden^{-\sigma/2}$; the Hubble rate of a level, $H(\sigma)=\sqrt2\,\golden^{-\sigma/2}$, descends the… |
| 1216 | P | 0 | 1 | 0 | `medial/prose` | none | …olden^{-\sigma/2},\qquad \frac{\Delta_{\mathrm{colour}}(\sigma)}{T_{\mathrm{GH}}(\sigma)}=\frac{2\pi^{2}}{\sqrt{\Mpcf… |
| 1230 | R | 0 | 1 | 0 | `medial/prose` | cite | …t the reduction of bodies is a consequence of the accumulation, of the kind that~\cite{gonzalez26ds} leaves to be inv… |
| 1254 (1) | P | 0 | 1 | 0 | `medial/co-predicate` | none | \end{equation} |
| 1254 (2) | L | 0 | 1 | 0 | `medial/co-predicate` | none | \end{equation} \tier{P} for (i) and (iii); |
| 1254 (3) | P | 0 | 1 | 0 | `medial/prose` | cite | \end{equation} \tier{P} for (i) and (iii); \tier{L} for (ii)~\cite{BW76,NPT96}, with $K=S$ |
| 1299 (1) | P | 0 | 1 | 0 | `final/co-predicate` | eqref | …ation} so that the field of a mass $m$ is $G_Nm/r^2$, its horizon radius is $2G_Nm$, and the self-energy of~\eqref{eq… |
| 1299 (2) | L | 0 | 1 | 0 | `medial/prose` | none | \tier{P}; |
| 1322 (1) | P | 0 | 1 | 0 | `final/co-predicate` | eqref | … is the Planck energy that $\hbar$, $G_N$ and the speed of light define: $k(\sigma_P)=T\,S(\sigma_P)=E_P$, with $S(\sig… |
| 1322 (2) | N | 0 | 1 | 0 | `medial/prose` | none | \tier{P}; the number is |
| 1356 (1) | P | 0 | 1 | 0 | `final/co-predicate` | ref | …quation}\label{eq:cardy} 2\pi\sqrt{\frac{c_{\mathrm b}L_0}6}=\pi\golden^{\sigma}=S(\sigma), \end{equation} if and onl… |
| 1356 (2) | L | 0 | 1 | 0 | `medial/prose` | none | \tier{P}; |
| 1389 | P | 0 | 1 | 1 | `final/env-end` | ref | …maller and its inverse is below one, and $T(\sigma_1,\sigma_2)\to S(\sigma_1)/S(\sigma_2)=\tau(\sigma_2)/\tau(\sigma_… |
| 1420 (1) | P | 0 | 1 | 0 | `medial/co-predicate` | none | \end{equation} |
| 1420 (2) | L | 0 | 1 | 0 | `medial/co-predicate` | none | \end{equation} \tier{P} at short times; |
| 1420 (3) | N | 0 | 1 | 0 | `medial/prose` | none | \end{equation} \tier{P} at short times; \tier{L} for the form of $F_K$; |
| 1449 | R | 0 | 1 | 0 | `medial/prose` | ref | …p)E^2/\hbar^2$ of two branches is greatest (Proposition~\ref{prop:orth}) are one value (result U1); that they are one… |
| 1460 (1) | L | 0 | 1 | 0 | `final/co-predicate` | none | …stems of the tower, with $\log d=S$, the condition $d_A\le d_B$ is $f_A=S_A/(S_A+S_B)\le\tfrac12$, and the deficit is |
| 1460 (2) | P | 0 | 1 | 0 | `medial/prose` | none | \tier{L} for the theorem; |
| 1480 | R | 0 | 1 | 0 | `medial/prose` | cite | That the spins of the model are the modes of the tower is the identification of~\cite{gonzalez26cw}, |
| 1488 | P | 0 | 1 | 0 | `medial/co-predicate` | none | None of these admits a term of heating |
| 1489 | R | 0 | 1 | 0 | `medial/prose` | cite | None of these admits a term of heating \tier{P}; that the object therefore predicts none of the radiation excluded in… |
| 1506 | P | 0 | 1 | 1 | `medial/env-end` | none | \end{equation} |
| 1518 | R | 0 | 1 | 0 | `medial/prose` | none | That this count is the functional freedom that Penrose counts is a reading |
| 1525 | P | 0 | 1 | 0 | `final/env-end` | none | …cale reaches the centre, where the rings have no length, in a finite affine parameter, while the centre lies at an in… |
| 1545 | R | 0 | 1 | 0 | `medial/prose` | none | No information is lost in the collapse; that its centre is the string, which grows with the bits it accumulates, is a … |
| 1549 | R | 0 | 1 | 0 | `medial/prose` | ref | …bda_5\|=d(d-1)/2$, agree only in four dimensions (Imported statement~\ref{imp:sat}, result D7), and that they must agr… |
| 1563 | R | 0 | 1 | 0 | `medial/prose` | ref+cite | …atement~\ref{imp:bridge} in the representation $U(1)$, the entanglement of the photons, as fragments, with the body; … |
| 1575 | N | 0 | 1 | 0 | `final/semicolon-chain` | none | \begin{table}[ht]\centering \caption{Times for a ball of silica of radius $1~\mu$m, separation $2~\mu$m. |
| 1610 (1) | P | 0 | 1 | 0 | `medial/co-predicate` | ref | …e levels; $\EG$ is the field energy of the difference of the temperatures of the two placements & \S\ref{ssec:clock},… |
| 1610 (2) | L | 0 | 1 | 0 | `medial/co-predicate` | ref | …$\EG$ is the field energy of the difference of the temperatures of the two placements & \S\ref{ssec:clock}, \S\ref{ss… |
| 1610 (3) | R | 0 | 1 | 0 | `medial/co-predicate` | ref | …he field energy of the difference of the temperatures of the two placements & \S\ref{ssec:clock}, \S\ref{ssec:clausiu… |
| 1611 | P | 0 | 1 | 0 | `medial/co-predicate` | ref | …\tier{L}, \tier{R}\\ K2 a time with its law & $\tau=\pi\hbar/\EG$, reached only at equal weights; $\EG=\hbar\sqrt{F_t… |
| 1612 (1) | P | 0 | 1 | 0 | `medial/co-predicate` | ref | …ithout a conscious observer & The threshold $\tfrac12$ of the record; the larger of two systems fixes the smaller fir… |
| 1612 (2) | N | 0 | 1 | 0 | `medial/co-predicate` | ref | …onscious observer & The threshold $\tfrac12$ of the record; the larger of two systems fixes the smaller first & \S\re… |
| 1612 (3) | R | 0 | 1 | 0 | `medial/table-cell` | ref | …bserver & The threshold $\tfrac12$ of the record; the larger of two systems fixes the smaller first & \S\ref{ssec:pai… |
| 1613 | P | 0 | 1 | 0 | `medial/co-predicate` | ref | …nce of placements is a level from half a cell, $\pi/2$ bits, on; the horizon of a mass has a level from $7.69~\mu$g &… |
| 1614 (1) | P | 0 | 1 | 0 | `medial/co-predicate` | ref | …~\mu$g & \S\ref{ssec:halfcell}; \tier{P}\\ K5 no heating & A group of bridges, an isometry, a constant energy per bit… |
| 1614 (2) | R | 0 | 1 | 0 | `medial/table-cell` | ref | …S\ref{ssec:halfcell}; \tier{P}\\ K5 no heating & A group of bridges, an isometry, a constant energy per bit & \S\ref{… |
| 1615 (1) | P | 0 | 1 | 0 | `medial/co-predicate` | ref | …f the accumulation, with no length added; the scale is $k=T\,S$, and along it $G_N$ does not run & \S\ref{ssec:level}… |
| 1615 (2) | N | 0 | 1 | 0 | `medial/co-predicate` | ref | …mulation, with no length added; the scale is $k=T\,S$, and along it $G_N$ does not run & \S\ref{ssec:level}, \S\ref{s… |
| 1616 (1) | P | 0 | 1 | 0 | `medial/co-predicate` | ref | …ents are modes, modes are bits, the record is the bridge; $\tau_F=\tau_D/\sqrt{2f}$ for every $f$ & \S\ref{ssec:pair},… |
| 1616 (2) | N | 0 | 1 | 0 | `medial/table-cell` | ref | …odes are modes, bits, the record is the bridge; $\tau_F=\tau_D/\sqrt{2f}$ for every $f$ & \S\ref{ssec:pair}, \S\ref{s… |
| 1617 | N | 0 | 1 | 0 | `medial/macro` | ref | …r{P}, \tier{N}\\ K8 contrast & An isolated ball of $1~\mu$m at $4$~K: $0.05$--$0.08$~s against $10^{4}$--$10^{7}$~s &… |

**Pattern tally:** `medial/prose` 29 · `medial/co-predicate` 17 · `final/env-end` 9 · `final/co-predicate` 9 · `medial/table-cell` 3 · `medial/env-end` 2 · `final/prose` 1 · `final/semicolon-chain` 1 · `medial/macro` 1.

**Anchors in the claim sentence:** 15 of 72 sentences carry a `\cite`, 28 carry a `\ref`/`\eqref` (4 carry both), and **33 carry no reference at all** — the bare `\tier{X}` with nothing to point at is exactly the grammar defect the family rule names (`\witness{X}` "requires a reference in the SAME sentence").

**Sole-on-line:** 3 of 72 — lines **1077, 1389, 1506**, each followed by `\end{proposition}`. A mark alone on a line is the own-line form; with `k = 0` none of them may keep it (rule R6 below), and `WIT-003` §7 already re-measured these three.

## B. Disposition of every mark (72 rows, one per mark)

### B.0 The rules applied, and where they come from

| # | rule | source |
|---|---|---|
| **R1** | the alphabet is `P` and `N` only; `L` and `R` were removed by the author | `witness-system.md` "Alphabet as of 2026-11"; MRG-002 I1 |
| **R2** | **`L` → mark deleted, the adjacent `\cite` kept**; **`R` → mark deleted** (`R` encoded discourse direction, not how a claim is established) | `witness-marks.md` ("every use migrates to standard prose (mark dropped, its adjacent `\cite` kept)"); `witness-system.md` "Why `L` and `R` are gone"; MRG-002 §4 W7 |
| **R3** | `P` → a **named artifact where one exists**: a declaration of *this* repository `lean/LifetimeSuperposition.lean` (every name grepped, never invented) or a suite test that recomputes the statement — symbolic → `\witness[\testref{id}]{P}`, numeric → `\witness[\testref{id}]{N}`; **prose when no artifact owns the claim** | the brief; `witness-marks.md` ("an explicit `P`/`N[…]` witness where a real witness name/id exists today"); MRG-002 §4 W7 (`P` → `\witness[name]{P}`, ids from W4 where Q2 adopted it) |
| **R4** | `N` → `\witness[\testref{id}]{N}` with a binding verdict `OK`/`PART`/`BAD` and **the chosen id** with `tests/file:line` evidence; the id is written only after the test is run | the brief; `witness-system.md` "Auditing the binding"; MRG-002 §4 W7 |
| **R5** | coverage is decided by the sentence, not by a grep: `COVERS` → bracket, `PARTIAL` → bracket plus a `PART` flag raised as a judgement row, `NOT-FOUND`/`NO TEST` → prose with the cite kept | DEC-001 §2 (A.2, obligation 4: "a name must be **owned** … and must **cover**"); `WIT-002` §2, §3.1 |
| **R6** | a mark on a line of its own needs `k ≥ 2`; with `k = 0` every sole-on-line mark moves | `witness-marks.md` (the §8.5 list heuristic, gates absolute); `WIT-003` §7 |
| **R7** | no mark in a table cell — status in a table is answered by restructuring, never by a mark | DEC-001 A.1/G2; MRG-002 C3 (take our mark-free form for all eight rows) |
| **R8** | the caption mark moves to the body sentence | DEC-001 A.1/G3 |
| **R9** | one claim = one tag; two tags that witness one claim merge; the co-predicate junction is read site by site, never regex-swapped | `witness-system.md` "the grammar"; MRG-002 §4 W7 (risk: high) |

**How a `P` row got its bracket** (order of preference, stated so step 2 can re-run it):
1. the suite test already pinned for that claim in `ee6a500` — the pin has to return anyway (section C), so the mark carries it;
2. otherwise a declaration of `lean/LifetimeSuperposition.lean` that states the printed claim (the corpus header table `:17-35` maps paper places to declarations; every name below was found with `grep -n <name> lean/LifetimeSuperposition.lean`);
3. otherwise prose with the adjacent `\cite` kept.

A **`PART` flag** means the bracket covers the sentence only in part: the covered clauses are named, the uncovered clause is named, and the row goes to the author (§G).

### B.1 `L` → prose, the adjacent `\cite` kept — 8 body marks (the 9th is a table cell, §B.5)

Rule **R2**. The mark is deleted; everything the clause says and every citation it carries stays. These are the rows MRG-002 Q6 asks the author to review.

| line | the sentence the mark attests (tail) | the mark's own clause (mark removed) | `\cite` kept | disposition for step 2 |
|---:|---|---|---|---|
| 818 | …bound $F=4$ of the Fisher information of the record, the Cram\'er--Rao inequality $\mathrm{Var}\ge1/F$ leaves the deviation $\tfrac12=\mu$. | `for the identities;` | — (the cite of the sentence sits in the `L` clause below) | mark deleted, clause kept as prose |
| 1003 | Along it the one invariant state is thermal at `eq:accT` | `~\cite{NPT96,DeserLevin1997}, the temperature of Gibbons and Hawking with the fa…` | `NPT96`, `DeserLevin1997` | mark deleted, both cites kept |
| 1202 | …condensation confines the colour flux into a tube, as in the dual superconductor of 't~Hooft and Mandelstam `\tier{N}` | `for the mechanism.` | `gonzalez26cw` (carried by the `N` clause) | mark deleted, clause kept as prose |
| 1254 (2) | `\end{equation}` + the three-mark chain of `prop:local` | `for (ii)~\cite{BW76,NPT96}, with $K=S$` | `BW76`, `NPT96` | mark deleted, both cites kept |
| 1299 (2) | …so that the field of a mass $m$ is $G_Nm/r^2$, its horizon radius is $2G_Nm$, and the self-energy of `eq:EG` has that constant. | `for the constant of Jacobson.` | — (Jacobson is uncited in this clause) | mark deleted; **no cite to keep — Jacobson's attribution is absent here (§G item 8)** |
| 1356 (2) | …`eq:cardy` … if and only if $L_0=N(\sigma)/2$. | `for the anomaly and its coefficient in the bulk~\cite{BH86,HS98} and for the count as the entropy of a horizon~\cite{Str98}.` | `BH86`, `HS98`, `Str98` | mark deleted, all three cites kept |
| 1420 (2) | `\end{equation}` + the three-mark chain of `prop:fragment` | `for the form of $F_K$;` | — in this clause (`Kie26` survives at `:1409` and `:1424`) | mark deleted; **wording row — the clause lost its cite, see §G item 8** |
| 1460 (1) | …the condition $d_A\le d_B$ is $f_A=S_A/(S_A+S_B)\le\tfrac12$, and the deficit is $\tfrac12e^{S_A-S_B}$. | `for the theorem;` | `Pag93` survives in the proposition title at `:1454` | mark deleted; **wording row — `The theorem is due to~\cite{Pag93}` is gone from the body** |

### B.2 `R` → mark deleted — 14 body marks (3 more are table cells, §B.5)

Rule **R2**: `R` never belonged to the witness alphabet — it encoded the direction of the discourse, not how a claim is established. Where the sentence already says "a reading" the mark is pure duplication; where it does not (`1124`), step 2 supplies the word. The `\cite` beside the sentence is untouched.

| line | verbatim sentence tail (mark still in place) | adjacent `\cite` kept | disposition for step 2 |
|---:|---|---|---|
| 795 | `\tier{P} for the identities and the rotation; the identification of $G_N$ with $\|\Omega\|$ and the reading of a level as a patch, (F8), are` | — (`gonzalez26ds` sits in the claim sentence) | mark deleted; sentence ends "…are a reading." |
| 829 | …the entropy of the horizon, the entropy of the Clausius relation and the modes of matter are one mechanism is the axiom, | — | mark deleted; sentence ends "…is the axiom." |
| 866 | …that $N/2$ is the level $L_0$ of the boundary theory is the physical side of axiom (F7) of~\cite{gonzalez26ds}, | `gonzalez26ds` | mark deleted, cite kept |
| 1032 | …reading the accelerated observer by the level of its temperature, and that all this meets K1, are readings | `gonzalez26ds` (claim sentence) | mark deleted; sentence ends "…are readings." |
| 1124 | That reading is | — | **wording row** — `That reading is \tier{R}.` cannot be deleted verbatim (`That reading is.`); step 2 writes `That is a reading.` |
| 1203 | …those of $U(1)$ stay open and record (`\S\ref{ssec:records}`); that division is a reading | — | mark deleted; sentence ends "…is a reading." |
| 1230 | …of the kind that~\cite{gonzalez26ds} leaves to be investigated, is a reading | `gonzalez26ds` | mark deleted, cite kept |
| 1449 | …(Proposition~\ref{prop:orth}) are one value (result U1); that they are one threshold is a reading | — | mark deleted; sentence ends "…is a reading." |
| 1480 | That the spins of the model are the modes of the tower is the identification of~\cite{gonzalez26cw}, | `gonzalez26cw` | mark deleted, cite kept |
| 1489 | None of these admits a term of heating `\tier{P}`; that the object therefore predicts none of the radiation excluded in~\cite{Don21} is | `Don21` | mark deleted, cite kept; sentence ends "…is a reading." |
| 1518 | That this count is the functional freedom that Penrose counts is a reading | — | mark deleted; sentence ends "…is a reading." |
| 1545 | No information is lost in the collapse; that its centre is the string, which grows with the bits it accumulates, is a reading | — | mark deleted; sentence ends "…is a reading." |
| 1549 | …agree only in four dimensions (Imported statement~\ref{imp:sat}, result D7), and that they must agree is the reading (F8), | — | mark deleted; the `(F8)` clause keeps its sentence |
| 1563 | …the entanglement of the photons, as fragments, with the body; that union is a reading | `gonzalez26cw` (claim sentence) | mark deleted; sentence ends "…is a reading." |

### B.3 `P` → named artifact, or prose — 28 body marks (7 more are table cells, §B.5)

Every declaration name below was grepped in `lean/LifetimeSuperposition.lean`; the line number is the declaration's own. Every `testref` id was run before it is written (§B.4 has the runs).

| line | disposition — the form step 2 writes | artifact · evidence | coverage |
|---:|---|---|---|
| 754 | **prose** — mark dropped, `\cite{gonzalez26ds}` kept | none: `grep -niE 'irrat' lean/…` → 0 hits; `phase_dt` `:594` / `phase_dz` `:605` are the clock phase of `prop:phase`, a different claim | **NOT-FOUND** (WIT-002 §2 row 1, re-checked locally) |
| 774 | `\witness[product\_iff, modulus\_not\_product]{P}` | `product_iff` `:147` (`p = p² ↔ p = 0 ∨ p = 1`), `modulus_not_product` `:157` ("the state has no separable parts") | **PART** — the firewall/ensemble inference has no declaration (WIT-002 §2 row 2) → §G |
| 794 | `\witness[M\_mul\_T, area\_law\_sphere, radius\_level, Lam\_eq\_three\_H\_sq]{P}` | the corpus header table `:21` maps *Imp. 3 (units, area, patches)* → §3, exactly these four: `M_mul_T` `:163`, `area_law_sphere` `:167`, `radius_level` `:170`, `Lam_eq_three_H_sq` `:204`; the printed `T_GH = H/2π` is the definition `TGH` `:191` | **PART** — the rotation clause and the nested-diamonds clause are not in that list → §G |
| 807 | `\witness[er\_epr\_state\_eq\_geometry, er\_epr\_bridge]{P}~in~\cite{gonzalez26cw}` | WIT-002 §2 row 4 **COVERS**, WIT-003 §5's chosen compound; names verified in `03-crystalline-worldsheet/lean/CW6_complete_v2.lean:2994` / `:3002`; `grep -rn` for both names over this repo's `lean/ tests/ main.tex` → **0 hits**, so the provenance beside the bracket is mandatory | **COVERS** (external declaration, cited) |
| 817 | `\witness[fisher\_unit, fisher\_time\_eq\_iff, cramer\_rao\_half]{P}` | `fisher_unit` `:253`, `fisher_time_eq_iff` `:256`, `cramer_rao_half` `:270`; the header table `:23` maps *Imp. 5 (observer, threshold)* → §5 `fisher_time_eq_iff`, `cramer_rao_half` | **PART** — the isometry clause `V†V=1` has no local declaration (WIT-002 §2 row 5) → §G |
| 828 | **prose** — mark dropped, `\cite{BW76}` kept | none local: the header table has **no `Imp. 6` row at all**; `boost_shift` `:773` is the flow of the *scale*, not "the modular flow of the patch is its boost" | **NOT-FOUND** locally; 03's `modular_generator_is_entropy` `:5115` etc. are external (WIT-002 §2 row 6) → §G |
| 848 | `\witness[saturation, lambda\_d\_eq\_six\_iff, Lam\_zero, induced\_G]{P}` | `saturation` `:276` (the bound `2πz² ≥ πz ↔ z ≥ ½`), `lambda_d_eq_six_iff` `:312` (the warp `d(d−1)=12 ↔ d=4`), `Lam_zero` `:208` (`Λ(0)=3/G_N=6`), `induced_G` `:403` (`G_N=½`) — one per printed clause | **COVERS locally** — WIT-002 §2 row 7 called this `PARTIAL` against 03's corpus; this repository now owns it (W4/Q2) |
| 864 | `\witness[ring\_heat\_kernel, weight\_one\_lt\_half, half\_lt\_weight\_two, hubble\_crossing]{P}` | header table `:25` maps *Imp. 8, Cor. 1 (boundary theory)* → §7: `ring_heat_kernel` `:329` (the Poisson identity), `weight_one_lt_half` `:356` + `half_lt_weight_two` `:366` (the weight thresholds), `hubble_crossing` `:384` (`1 < 2/φ ∧ 2/φ² < 1`, the `H < 1` threshold) | **COVERS** for the identity and the thresholds |
| 951 | **delete with the whole paragraph** — C2 (§D) | MRG-002 §3.1 **C2**: keep our `§ssec:repro`, port only the identifier-list `G`; DEC-001 A.1/G4 rewrites the subsection whole | **MECHANICAL**, not an artifact question |
| 968 | `\witness[\testref{test\_minkowski\_time\_limit\_is\_the\_penrose\_phase}]{P}` | `tests/test_background_slides.py:121`, style B **symbolic** (WIT-002 §3.1); WIT-003 §3 verdict **OK**; run green 2026-12-16 | **OK** |
| 1042 | `\witness[\testref{test\_fisher\_information\_of\_two\_branches\_is\_4p1\_minus\_p}]{N}` — class moves `P` → `N` | `tests/test_decoherence_and_units.py:284`, style B **numeric** (WIT-002 §3.1); HAND-001 §2 row 1; WIT-003 §4 **OK**; run green | **OK** |
| 1077 | `\witness[\testref{test\_separated\_branches\_energy\_is\_three\_fifths\_tr\_sbh}, \testref{test\_size\_level\_energy\_is\_three\_fifths\_tgh\_s}]{N}` — `k = 2`, **own-line block** | `tests/test_tower_laws.py:108`, `tests/test_two_level_lump.py:65`, style B **numeric** (WIT-002 §3.1); HAND-001 §2 row 2; WIT-003 §4 (second id for gate 1) and §7 (`k = 2`, `L ≥ 35`, `r = 0`, `p = 1` → the line is earned) | **OK / PART** — size-level OK, separated-branches PART (WIT-003 §4) |
| 1110 | `\witness[\testref{test\_energy\_equals\_the\_temperature\_variance\_form}]{P}` | `tests/test_orbits_and_temperatures.py:341`, style B **symbolic** (`sp.integrate`, WIT-002 §3.1); WIT-003 §3 **OK**; run green | **OK** |
| 1143 | **merged into the `N` of the next mark** (rule R9) — one tag for the `eq:bits` claim | see row `1144` | junction read site by site, not swapped |
| 1178 | `\witness[\testref{test\_horizon\_saturates\_the\_area\_law\_at\_planck\_over\_2sqrt2}]{N}` — class `P` → `N` | `tests/test_half_cell.py:61`, style A **numeric**; HAND-001 §2 row 4; WIT-003 §4 **OK** (its docstring names this sentence); run green | **OK** |
| 1207 | `\witness[\testref{test\_the\_two\_temperatures\_of\_the\_tower\_differ}]{N}` — class `P` → `N` | `tests/test_two_level_lump.py:96`, style A **numeric**; HAND-001 §2 row 5 ("bound by content"); WIT-003 §4 **PART** — it asserts the `φ^{−σ/2}` descent of `T_GH`, not the comparison "as the colour gap does" | **PART** |
| 1216 | `\witness[\testref{test\_gap\_ratio\_equals\_two\_pi\_squared\_over\_root\_mpcf}]{N}` — class `P` → `N` | `tests/test_page_entropy.py:171`, style A **numeric** (asserts the printed `2.397`); HAND-001 §2 row 6; WIT-003 §4 **OK**; run green. Local symbolic counterpart: `gap_ratio` `:955` | **OK** |
| 1254 (1) | `\witness[body\_heat, two\_level\_form]{P}` for (i) and (iii) | `body_heat` `:743` (`E = T ΔS`, docstring "Proposition 7 (iii)"), `two_level_form` `:504` (`3/5 T_GH S = 3/(5√2) φ^{σm−σR/2}`) | **PART** — (i) `k = T K`, `δk = T δS` has no local declaration; `body_heat`'s numbering must be reconciled with `prop:local` → §G |
| 1254 (3) | **prose** — mark dropped, `\cite{gonzalez26cw}` kept | none local: `grep -n 'kscale .* S\\|K = S' lean/…` → 0; the clause quotes CW6's own statement "its value at a level is the entropy" | **NOT-FOUND** locally (quoted literature, cite kept) |
| 1299 (1) | `\witness[newton\_constant\_from\_area]{P}` | `newton_constant_from_area` `:755` (`A/(4·(A/(4G))) = G` — the self-energy constant the sentence prints) | **PART** — the Poisson law `∇²Φ = 4πG_Nρ` and the horizon radius `2G_Nm` are owned by no local declaration (`trace_reversed_dust` `:761` covers the proof's `R_00 = 4πG_Nρ` step, which is the script's G4) → §G |
| 1322 (1) | `\witness[boost\_shift, log\_g, Lam\_mul\_k, planck\_level, planck\_level\_value]{P}` — one name per printed item (i)–(iv) | `boost_shift` `:773` (i), `log_g` `:783` (ii `dg/dlnk = 2g`), `Lam_mul_k` `:789` (iii `Λ k = 6ε₀`), `planck_level` `:807` (iv `g=1 ↔ k=√2`), `planck_level_value` `:821` (`σ_P = log_φ(√2/ε₀)`, `S = √2 M_PCF`) | **COVERS** |
| 1356 (1) | `\witness[cardy\_iff]{P}` | `cardy_iff` `:415` — `2π√(3L₀/6) = S σ ↔ L₀ = Nloops σ / 2`, the printed iff verbatim (header table `:25`, *Cor. 1*) | **COVERS** |
| 1389 | `\witness[\testref{test\_bridge\_ratio\_in\_bits\_is\_the\_entropy\_sum}, \testref{test\_bridge\_ratio\_is\_a\_cocycle\_and\_round\_trip}]{N}` — `k = 2`, **own-line block** | `tests/test_bridge_clocks.py:119` and `:104`, style B **numeric**; HAND-001 §2 row 7; WIT-003 §4 (both `PART`, the only candidates) and §7 (sole-on-line gate) | **PART** |
| 1420 (1) | `\witness[\testref{test\_redundancy\_is\_floor\_of\_2t2\_over\_tau\_d2}]{N}` — class `P` → `N` | `tests/test_fisher_redundancy.py:195`, style A **numeric**; HAND-001 §2 row 8; WIT-003 §4 **PART** (covers `eq:redundancy` exactly; `test_kiely_fisher…` is **BAD** for this clause — a different quantity) | **PART** |
| 1460 (2) | `\witness[\testref{test\_page\_condition\_is\_the\_half\_threshold}]{N}` — class `P` → `N` | `tests/test_page_entropy.py:92`, style B **numeric** (40×40 grid, exact boolean); HAND-001 §2 row 9; WIT-003 §4 **OK**; run green | **OK** |
| 1488 | **prose** — mark dropped | none: WIT-002 §3.1 row `1056` **NO TEST** — the suite registers the claim as untestable by design (`tests/test_bridge_clocks.py:31-33`, `tests/README.md:104`); `grep -niE 'heat\\|radiation' lean/…` returns only `ring_heat_kernel` and `body_heat`, different claims | **NO TEST** |
| 1506 | `\witness[\testref{test\_bulk\_below\_a\_level\_fits\_the\_area\_count}]{N}` — class `P` → `N`, and **the mark leaves its own line** (`k = 1`, rule R6) | `tests/test_throat_bulk.py:75`, style A **numeric**; HAND-001 §2 row 10; WIT-003 §4 **OK** and §7 (`k = 1` decides: attach it to the display's closing line with `~`); run green | **OK** |
| 1525 | `\witness[\testref{test\_throat\_has\_constant\_curvature\_and\_finite\_affine\_reach}]{P}` | `tests/test_throat_bulk.py:173`, style A **symbolic** (`sp.integrate`/`sp.simplify`); WIT-002 §3.1 SYMBOLIC; WIT-003 §3 **OK**; run green. Local kernel names for the same three clauses: `kretschmann` `:939`, `affine_parameter` `:924`, `proper_distance_unbounded` `:928` | **OK** (kernel names optional → §G) |

### B.4 `N` → `\witness[\testref{id}]{N}` with a binding verdict — 7 body marks (4 more are table cells, §B.5)

Rule **R4**: the id is written only after the test is run. The tests named below were run on 2026-12-16 in one `uv run pytest -v` invocation — **10 passed, 1 failed** (the failure is §E's V2 anchor, not a test of this section). The verdict follows `witness-system.md` "Auditing the binding": `OK` = the test recomputes and asserts the sentence's own number · `PART` = it asserts the main quantity but not everything the sentence states · `BAD` = it asserts a different quantity, or — as here — no test exists at all.

| line | **the chosen id** · `tests/file:line` | verdict | run evidence 2026-12-16 |
|---:|---|:--:|---|
| 884 | `test_field_quadrature_matches_the_closed_form` `tests/test_energy_two_forms.py:90`; `test_monte_carlo_energy_matches_the_closed_form` `tests/test_energy_two_forms.py:111` | **OK** | both PASSED; the sentence states no figure, it states two checks — a direct quadrature of the first form of `eq:EG` and a seeded Monte Carlo of the second — and each test recomputes one of them (`ee6a500:755` carried exactly this two-id bracket) |
| 886 | `test_thin_shell_energy_is_the_israel_jump` `tests/test_decoherence_and_units.py:310` | **PART** | PASSED (`dblquad` vs `5/6` at `SLACK_C3`); the test asserts the law **at `d = 6R` only**, the sentence claims it for **every `d ≥ 2R`**. WIT-003 §6(d) recorded `OK` for this site — the disagreement is §G item 2 |
| 1144 | `test_delta_s_bits_match_the_shifted_level` `tests/test_mass_accounts.py:167` | **OK** | PASSED; it asserts `ΔS = E_G/T = S(σ*+101.78)` on both computed sides at `SLACK_D6_RATIO`/`SLACK_D6_SIGMA` and parses the printed `σ*_u`. WIT-003 §4 chose this id; `test_unit_shift_is_101_78_levels` `:191` (PASSED) is the `PART` alternative for the `101.78`/`203.56` figures |
| 1201 | **no id exists** — `grep -rn 'TestColourGap\\|colour_gap' tests/` → 0 | **BAD** | nothing to run: the only artifact is 03's `colour_gap_pos` (`03/lean/CW6_complete_v2.lean:4452`, ownership verified in WIT-004 §4), and a bare `\tier{N}` carries no id at all. Disposition: **WIT-004 §6 Option A** `\witness[colour_gap_pos]{P}~in~\cite{gonzalez26cw}` (residual mismatch kept visible: the theorem proves positivity of tension and gap, not tube formation, and 03 never tags the name), or **Option C** prose with the attribution in the cite → §G item 4 |
| 1322 (2) | `test_couplings_run_and_the_planck_level_reads_one` `tests/test_g_gravity.py:316` | **OK** | PASSED; its anchor at `:352-354` is `\sigma_P=\log_\golden(\sqrt2/\epsz)=([\d.]+)`, which parses **this** sentence's `7.105` and asserts it. The id is already cited at `main.tex:1329` and `:1671`, so `PINNED_TESTREFS` does not move |
| 1420 (3) | `test_spin_star_tau_matches_tau_d_over_root_2f` `tests/test_decoherence_and_units.py:89` | **OK** | PASSED; it parses `to $([\d.]+)\%` from this sentence and asserts the recomputed maximum deviation at the figure's printed precision. He changed the figure `0.23\%` → `0.2\%`, which widens the asserted precision from `0.01` to `0.1` → §G item 3 |
| 1575 | `test_rubidium_phase_is_not_a_record` `tests/test_record_rates.py:79`; `test_thermal_photon_times_match_table_records` `:98`; `test_time_dilation_times_match_table_records` `:133` | **OK** | all three PASSED; each asserts its own rows of `tab:records`. **Rule R8 (DEC-001 G3): the caption mark moves to the body sentence** — attach it at `main.tex:1554-1555` (`Table~\ref{tab:records} gives … the times of the processes that could record its placement (results R5 and R8 …)`, exactly where `ee6a500:1264` carried it) |

**Verdict tally for the seven body `N` marks:** `OK` 5 · `PART` 2 · `BAD` 1.

### B.5 The 15 marks of the `K1`–`K8` criteria table — all deleted (rule R7)

DEC-001 A.1/G2: *"the `Where; tier` column of the criteria table loses its status half and the header its `; tier`"*, and MRG-002 **C3** takes our mark-free form for all eight rows while keeping his `K6` cell text. The cells keep their claims and their `\S\ref{…}` pointers; only the status half goes. This disposition overrides the class rule for these 15 rows — they are counted once, here.

| line | cls | cell the mark sits in | disposition |
|---:|:--:|---|---|
| 1610 (1) | P | K1 equivalence in superposition | delete the mark (status half of the cell); keep the claim and the `\S\ref` |
| 1610 (2) | L | K1 equivalence in superposition | same |
| 1610 (3) | R | K1 equivalence in superposition | same |
| 1611 | P | K2 a time with its law | same |
| 1612 (1) | P | K3 objectivity without a conscious observer | same |
| 1612 (2) | N | K3 objectivity without a conscious observer | same |
| 1612 (3) | R | K3 objectivity without a conscious observer | same |
| 1613 | P | K4 finiteness | same |
| 1614 (1) | P | K5 no heating | same |
| 1614 (2) | R | K5 no heating | same |
| 1615 (1) | P | K6 scale | same (his `K6` cell text is kept, per C3) |
| 1615 (2) | N | K6 scale | same |
| 1616 (1) | P | K7 the environment defined | same |
| 1616 (2) | N | K7 the environment defined | same |
| 1617 | N | K8 contrast | same |

**Class × zone cross-check:** the four class tables carry 8 + 14 + 28 + 7 = 57 body marks and this table 15 → **72**, the census total; classes are `P` 28+7, `R` 14+3, `N` 7+4, `L` 8+1.

## C. Re-anchoring map for the 52 pinned ids his body does not cite

### C.0 Where the list comes from

```text
$ uv run pytest tests/test_contract.py::test_testref_set_is_pinned
FAILED — "the testref set of main.tex drifted from PINNED_TESTREFS:
          only in tex: [];  only pinned: [ …52 ids… ]"
```

`only in tex: []` means **his body cites none of the 52** — the delivery carries zero `\testref`.

The previous round's site for each id was recovered with the read-only `git show ee6a500:main.tex`, by locating the `\testref{…}` occurrence, taking the sentence around it, and matching that sentence's word window (macros and other marks stripped) against the current `main.tex`.

- **RE-ANCHOR** — the claim sentence is still present; the pin returns at the current line, *re-derived against the new wording*, never copied back at its old offset (MRG-002 C6's rule).
- **MERGED** — the claim survived but its sentence was folded into another.
- **DROPPED-BY-AUTHOR** — his rewrite deleted the claim. **Never re-added silently.**

### C.1 The map — 52 rows

| # | pinned id | `ee6a500` line (the map) | current `main.tex` line | verdict |
|--:|---|---:|---:|:--:|
| 1 | `test_accelerated_observer_temperatures_and_shift` | 886 | 1027 | **RE-ANCHOR** |
| 2 | `test_accelerated_orbit_is_the_boost_orbit_of_the_patch` | 854 | 996 | **RE-ANCHOR** |
| 3 | `test_bit_mass_is_the_constituent_mass` | 1052 | 1193 | **RE-ANCHOR** |
| 4 | `test_bridge_carries_the_clock_ratio_from_sigma_639` | 1108 | 1396 | **RE-ANCHOR** |
| 5 | `test_bridge_ratio_in_bits_is_the_entropy_sum` | 1099 | 1392 | **RE-ANCHOR** |
| 6 | `test_bridge_ratio_is_a_cocycle_and_round_trip` | 1099 | 1392 | **RE-ANCHOR** |
| 7 | `test_bulk_below_a_level_fits_the_area_count` | 1215 | 1509 (proof's `(result H1)` clause; the mark itself at **1506**, §B.3) | **RE-ANCHOR** |
| 8 | `test_clock_level_energy_equals_shifted_epsilon` | 1008 | 1149 | **RE-ANCHOR** |
| 9 | `test_clock_reading_difference_is_g2_tau3_over_6c2` | 918 | 1061 | **RE-ANCHOR** |
| 10 | `test_coincidence_mass_is_planck_times_the_cell_number` | 1385 | 1708 | **RE-ANCHOR** |
| 11 | `test_colour_gap_over_temperature_is_level_independent` | 1073 | 1211 | **RE-ANCHOR** |
| 12 | `test_delta_s_bits_match_the_shifted_level` | 1001 | 1136 | **RE-ANCHOR** |
| 13 | `test_energy_equals_the_temperature_variance_form` | 967 | 1113 | **RE-ANCHOR** |
| 14 | `test_energy_is_quadratic_at_small_displacement` | 948 | 1090 | **RE-ANCHOR** |
| 15 | `test_field_quadrature_matches_the_closed_form` | 755 | 873 | **RE-ANCHOR** |
| 16 | `test_fisher_information_of_two_branches_is_4p1_minus_p` | 898 | 1045 | **RE-ANCHOR** |
| 17 | `test_fisher_maximum_is_one_at_equal_weights` | 1158 | 1445 | **RE-ANCHOR** |
| 18 | `test_gap_ratio_equals_two_pi_squared_over_root_mpcf` | 1073 | 1211 | **RE-ANCHOR** |
| 19 | `test_golden_partition_gives_the_record_to_the_larger` | 1150 | 1438 | **RE-ANCHOR** |
| 20 | `test_half_cell_threshold_is_pi_over_two_bits` | 1040 | 1181 | **RE-ANCHOR** |
| 21 | `test_half_the_environment_records_at_tau_d` | 1154 | 1441 | **RE-ANCHOR** |
| 22 | `test_horizon_saturates_the_area_law_at_planck_over_2sqrt2` | 1035 | 1181 | **RE-ANCHOR** |
| 23 | `test_interval_is_rindler_and_two_point_is_periodic` | 848 | 989 | **RE-ANCHOR** |
| 24 | `test_kiely_fisher_is_four_times_distinguishability` | 1135 | 1423 | **RE-ANCHOR** |
| 25 | `test_minkowski_time_limit_is_the_penrose_phase` | 824 | 971 | **RE-ANCHOR** |
| 26 | `test_monte_carlo_energy_matches_the_closed_form` | 755 | 873 | **RE-ANCHOR** |
| 27 | `test_mutual_pair_ratio_matches_phi_power_d_over_2` | 1146 | 1436 (the `(result V2)` clause; the sentence starts at 1434) | **RE-ANCHOR** — wording changed, §C.2, §E |
| 28 | `test_newton_potential_wave_solves_the_drifting_equation` | 832 | 976 | **RE-ANCHOR** |
| 29 | `test_newtonian_hamiltonian_separates_the_centre_of_mass` | 1279 | 1569 | **RE-ANCHOR** |
| 30 | `test_orthogonalisation_time_is_pi_hbar_over_gap` | 916 | 1059 | **RE-ANCHOR** |
| 31 | `test_page_condition_is_the_half_threshold` | 1170 | 1460 | **RE-ANCHOR** — wording changed, §C.2 |
| 32 | `test_page_entropy_matches_the_exact_formula` | 1179 | 1467 | **RE-ANCHOR** |
| 33 | `test_patch_and_throat_constants_agree_only_in_four_dimensions` | 1257 | 1546 | **RE-ANCHOR** |
| 34 | `test_phase_terms_are_dilation_and_height_shift` | 840 | 981 | **RE-ANCHOR** |
| 35 | `test_redundancy_is_floor_of_2t2_over_tau_d2` | 1130 | 1423 (clause at **1420**) | **RE-ANCHOR** — wording changed, §C.2 |
| 36 | `test_relative_dilation_phase_is_the_clock_term` | 1276 | 1564 | **RE-ANCHOR** |
| 37 | `test_rubidium_phase_is_not_a_record` | 1264 | 1553 (body sentence at **1554-1555**, §B.4) | **RE-ANCHOR** |
| 38 | `test_separated_branches_energy_is_three_fifths_tr_sbh` | 934 | 1080 | **RE-ANCHOR** |
| 39 | `test_size_level_energy_is_three_fifths_tgh_s` | 934 | 1080 | **RE-ANCHOR** |
| 40 | `test_smaller_mode_reaches_maximal_mixedness` | 1179 | 1467 | **RE-ANCHOR** |
| 41 | `test_spin_star_tau_matches_tau_d_over_root_2f` | 1130 | 1434 (the `(result V1)` clause) | **RE-ANCHOR** — wording changed (figure), §C.2 |
| 42 | `test_static_observers_share_the_time_slicing` | 1419 | 1742-1743 (the `(result E6)` clause) | **RE-ANCHOR** — the preceding sentence was rewritten, §C.2 |
| 43 | `test_temperature_per_bit_is_6818_kev` | 1162 | 1449 | **RE-ANCHOR** |
| 44 | `test_the_two_mass_accounts_agree_at_one_mass` | 1383 | 1700 | **RE-ANCHOR** |
| 45 | `test_the_two_temperatures_of_the_tower_differ` | 1064 | 1204 | **RE-ANCHOR** |
| 46 | `test_thermal_photon_times_match_table_records` | 1264 | 1553 (body sentence at **1554-1555**, §B.4) | **RE-ANCHOR** |
| 47 | `test_thin_shell_energy_is_the_israel_jump` | 757 | 885 | **RE-ANCHOR** |
| 48 | `test_throat_has_constant_curvature_and_finite_affine_reach` | 1234 | 1528 | **RE-ANCHOR** |
| 49 | `test_throat_metric_satisfies_the_einstein_condition` | 1241 | 1532 | **RE-ANCHOR** |
| 50 | `test_time_dilation_times_match_table_records` | 1264 | 1553 (body sentence at **1554-1555**, §B.4) | **RE-ANCHOR** |
| 51 | `test_time_translation_keeps_the_static_radius` | 871 | 1012 | **RE-ANCHOR** |
| 52 | `test_unit_shift_is_101_78_levels` | 1001 | 1136 | **RE-ANCHOR** |

**Tally: 52 RE-ANCHOR · 0 MERGED · 0 DROPPED-BY-AUTHOR.** The `MERGED` and `DROPPED-BY-AUTHOR` columns are empty, and that is a measured result, not an omission: every one of the 52 claims survives his rewrite somewhere in the current text (each row's word window was matched, not eyeballed). What he deleted was the *pins*, not the claims — his delivery carries no `\testref` at all, which is exactly why the guard fails with `only in tex: []`.

### C.2 The five rows whose sentence he changed — the pin is re-derived, not restored

| id | what changed | where the pin returns |
|---|---|---|
| `test_mutual_pair_ratio_matches_phi_power_d_over_2` | the sentence carries **both** `V1` and `V2`; he dropped both pins and changed the `V1` figure `0.23\%` → `0.2\%` | the `V2` clause itself is byte-identical → **`main.tex:1436`** (§E) |
| `test_spin_star_tau_matches_tau_d_over_root_2f` | same sentence, `V1` clause: `to $0.2\%$` | **`main.tex:1434`**; the figure change is §G item 3 |
| `test_redundancy_is_floor_of_2t2_over_tau_d2` + the second `test_spin_star_tau…` | the middle clause of their sentence was rewritten: `the form of $F_K$ is that of~\cite{Kie26}` → `for the form of $F_K$` (the `Kie26` cite survives at `:1409` and `:1424`) | both pins return at **`main.tex:1420`**, where their own clauses `at short times` and `for the simulation` are verbatim |
| `test_page_condition_is_the_half_threshold` | the sentence's first clause `The theorem is due to~\cite{Pag93}` was replaced by `\tier{L} for the theorem` (the `Pag93` cite survives in the proposition title at `:1454`) | the pin's own clause `for the equivalence` is verbatim → **`main.tex:1460`** |
| `test_static_observers_share_the_time_slicing` (C6) | the **preceding** sentence was rewritten (his new `prop:local` clause); the pin's own sentence `…(result E6), while their temperatures differ…` is byte-identical | inside `(result E6)` → **`main.tex:1743`** |

The eight `G` ids are a separate matter: W6 already cites them in the text (e.g. `main.tex:1329`, `:1671`), so nothing in this map adds an id `PINNED_TESTREFS` does not already hold. The set returns to green when the 52 above are re-inserted **in the same commit as the tex** (gate: `test_testref_set_is_pinned`).

## D. `C2` — his `\code{penrose\_torre\_demostraciones.py}` line versus our suite sentence

**Theirs** — `main.tex:946–952` as landed (one sentence per quote):

> `\subsection{Tiers and reproducibility}\label{ssec:repro}`

> Every number of `\S\ref{sec:results}` is generated by the script `\code{penrose\_torre\_demostraciones.py}`, which records each result with an identifier (I.1--I.7 for the background, R, V, C, PG, H, U, B, E and G for the results, D for the discussion) and checks it symbolically or numerically; the identifiers are cited below.

> The script uses the tiers of this article; its tag [S], a proof checked symbolically, is `\tier{P}` here.

**Ours** — `ee6a500:801–808` (the state the guards were written against):

> `\subsection{Witnesses and reproducibility}\label{ssec:repro}`

> Every number of `\S\ref{sec:results}` is recomputed by the verification suite of this repository, and each result keeps the identifier with which it was recorded (I.1--I.4 and I.6 for the background, R, V, C, PG, H, U, B and E for the results, D for the discussion); the identifiers are cited below together with the test that recomputes them.

> Each claim carries its witness mark, and the two classes of that mark are defined with its first use in the body.

**Resolution MRG-002 §3.1 proposes (C2, MECHANICAL):** keep **ours**; port only his delta — the identifier list gains **`G`** (`… U, B, E and G for the results…`). His `I.1–I.7` is *not* taken (the delivered script's own map starts at `I.1a–I.1c` and has no `I.5`; our correction stands). The rule behind it: our manuscript cites `\testref` and names no script, so taking his version fails two guards at once and deletes our gloss pointer; his content is integrated, never gated, but a script *pointer* is a mechanical hunk, not content. DEC-001 A.1/G4 independently rules that the `Tiers and reproducibility` subsection is re-titled and rewritten whole to witness language, resolving the undefined `[S]`.

**Measured state today (evidence that the row is live):**

```text
uv run pytest tests/test_contract.py::test_the_manuscript_does_not_name_the_script
  FAILED — "main.tex names the delivered script: ['penrose\\_torre']"   (tests/test_contract.py:262)
uv run pytest tests/test_contract.py::test_no_section_number_citation      PASSED
```

So C2 is not a paper-versus-paper preference: it is the only way back to a green `validate`. The `P` mark at `main.tex:951` disappears with the paragraph (§B.3 row 951) — no artifact question arises there.

## E. `V2` — his wording of the `(result V2)` site versus our pin's anchor

**Theirs** — `main.tex:1434–1436` (both pins gone; his `V1` figure differs):

> to $0.2\%$ at $f=\tfrac12$, $1/\golden$, $1/\golden^2$ and $0.9$ (result V1); for the levels $5$ and $6$, $5$ and $7$, and $8$ and $13$, the ratio~\eqref{eq:pair} is $1.282$, $1.632$ and $3.334$, against $\golden^{d/2}=1.272$, $1.618$ and $3.330$ (result V2).

**Our pin's anchor** — `ee6a500:1144–1146`, the same sentence with both pins:

> to $0.23\%$ at $f=\tfrac12$, $1/\golden$, $1/\golden^2$ and $0.9$ (result V1, \testref{test\_spin\_star\_tau\_matches\_tau\_d\_over\_root\_2f}); … against $\golden^{d/2}=1.272$, $1.618$ and $3.330$ (result V2, \testref{test\_mutual\_pair\_ratio\_matches\_phi\_power\_d\_over\_2}).

**What consumes the anchor** — `tests/test_decoherence_and_units.py:161–165`, the second `anchor()` of `test_mutual_pair_ratio_matches_phi_power_d_over_2` (defined at `:141`):

```python
theories = anchor(
    r"\\golden\^\{d/2\}=([\d.]+)\$, \$([\d.]+)\$ and \$([\d.]+)\$ "
    r"\(result V2,",
    tex,
).groups()
```

The regex ends in **`\(result V2,`** — it needs the comma his rewrite removed. Measured today, the test is red:

```text
uv run pytest tests/test_decoherence_and_units.py::test_mutual_pair_ratio_matches_phi_power_d_over_2
  FAILED — ValueError: main.tex no longer prints the anchor:
           '\golden^{d/2}=([\d.]+)$, $([\d.]+)$ and $([\d.]+)$ (result V2,'
```

**How the anchor must move:**

1. **The pin re-enters his own parentheses** — `main.tex:1436` becomes `(result V2, \testref{test\_mutual\_pair\_ratio\_matches\_phi\_power\_d\_over\_2})`. The anchor moves from `ee6a500:1146` to `main.tex:1436`: same clause, same sentence, new offset — re-derived against his wording, never restored at the old line number (MRG-002 C6's rule).
2. **That single insertion turns the test green without touching it** — the regex is satisfied by the comma the pin carries. Nothing in the captured numbers, the slacks or the tolerance changes.
3. **The test's own line reference moves with it**: the docstring of `:141` quotes `main.tex:1003-1004` for the `V2` site; after the merge the site is `main.tex:1434-1436`, so the docstring line is corrected in the same commit (standing rule: an anchor's line number in a docstring is fixed with the anchor).
4. **Only if the author rules to keep the bare `(result V2)`** does the *test* move instead: the anchor widens to `\(result V2[,)]`, and only the pattern widens — the captured figures and the tolerances stay byte-for-byte, because a test that passes after a loosening without the value being re-asserted is a silent de-facto deletion.

**Side finding, same sentence:** his `V1` figure is `0.2\%`, ours was `0.23\%`. `test_spin_star_tau_…` parses that figure and asserts the recomputed `0.2347 %` at the *printed* precision, so the rewrite widens the assertion from `0.01` to `0.1` — the test still passes (measured 2026-12-16), but the agreement the sentence claims is now one digit coarser. §G item 3.

## F. Gate snapshot at step 1 (what step 2 must turn green)

```text
$ uv run pytest tests/ -q -m 'not slow'
3 failed, 73 passed, 2 deselected in 7.22s
  FAILED tests/test_contract.py::test_testref_set_is_pinned                      -> the 52 of section C
  FAILED tests/test_contract.py::test_the_manuscript_does_not_name_the_script     -> C2, section D
  FAILED tests/test_decoherence_and_units.py::test_mutual_pair_ratio_matches_phi_power_d_over_2
                                                                                -> the V2 anchor, section E
PASSED tests/test_contract.py::test_no_section_number_citation
PASSED tests/test_contract.py::test_every_testref_of_the_manuscript_names_a_collected_test
```

The three red tests are exactly the three things this report addresses; everything else — including the eleven tests behind the binding verdicts of §B.4 — is green today.

## G. Not resolved here — and the question that settles each

| # | item | why this report cannot settle it | the question that settles it |
|--:|---|---|---|
| 1 | **Six `PART` `P` rows**: `774` (firewall/ensemble clause), `794` (rotation, nested diamonds), `817` (isometry `V†V=1`), `1254` (item (i) `k = T K`), `1299` (Poisson law, horizon radius), `1488` (no test by design) | a bracket that covers a sentence only in part either narrows the sentence, adds a declaration, or drops the mark — none of the three is a report's decision (DEC-001 §2) | **operator:** for each row, narrow the clause, ask for a declaration in the corpus, or take prose? |
| 2 | **`886` thin shell: this pass says `PART`, `WIT-003` §6(d) said `OK`** | the test asserts the law at `d = 6R` only; the sentence claims it for all `d ≥ 2R`. The prior reading judged the assertion to be the printed law | **operator:** is one instance of a stated law `OK`, or `PART`? The verdict decides whether the sentence is narrowed or the test is extended |
| 3 | **`V1` figure `0.23\%` → `0.2\%`** (his rewrite, in the same sentence as `V2`) | his figure, his text; the test still passes, at half the precision | **author:** is `0.2\%` intended (then the docstring of `test_spin_star_tau…` `:92-109`, which quotes `0.23\%`, is corrected), or a rounding slip (then the figure returns)? |
| 4 | **`1201` confinement: `N` with no id** — `WIT-004` §6 offers Option A (`\witness[colour_gap_pos]{P}~in~\cite{gonzalez26cw}`) and Option C (prose) | the mark's class, the sentence's literal wording and a *new* citation↔witness edge are all author territory; `colour_gap_pos` lives in `03`, not here (0 hits in this repo) | **operator:** Option A, B or C? (the residual mismatch of A stays visible either way) |
| 5 | **`794`, `817`, `1254`, `1299` — do the local declarations really own those imported claims?** | the names are grepped and each states its printed clause, but the *correspondence* between an imported statement's prose and a declaration is the human reading `P` never certifies | **author:** confirm each bracket, or take prose until the correspondence is written down? |
| 6 | **`body_heat :743` is docstringed "Proposition 7 (iii)" and I mapped it to `prop:local (iii)`** | the corpus's numbering follows the compiled paper of 15 December; `prop:local`'s number in the current build was not checked here | **operator:** is `prop:local` Proposition 7? (`grep -n "prop:local" main.tex` against the built PDF settles it) |
| 7 | **The corpus header table has no `Imp. 6` row** (`lean/LifetimeSuperposition.lean:17-35`) | the file is the author's; a missing row is either an omission or deliberate | **author:** is imported statement 6 (`imp:weld`, `main.tex:821`) meant to be formalised? It decides whether `828` stays prose |
| 8 | **Three wording rows that are not pure deletions**: `1124` (`That reading is \tier{R}.` → `That is a reading.`), `1299` (the `L` clause names Jacobson with no cite), `1420` (the `L` clause lost its `Kie26`) | deleting a mark can leave ungrammatical prose or drop an attribution | **author:** approve the supplied wording, or write his own? |
| 9 | **`k = 0` everywhere**: none of the 72 marks carries an id, so a gloss that promises marks carrying identifiers is currently false at every one of them | the gloss wording is editorial content of the paper | **author:** after step 2, does the gloss keep its promise (all marks named) or is it re-worded? |

---

*Measured 2026-12-16 on `main.tex` at HEAD `775f1fc`. Every count, line number, id and verdict in this report is reproducible from the commands in §0. This file is the only repository file written; no `git` object was created and no source file was touched.*
