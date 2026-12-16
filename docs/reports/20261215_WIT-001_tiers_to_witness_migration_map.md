# Tiers → witness migration map — census, context patterns, alphabet consequence, id supply, structural sites, form rules, gates and wave plan

| Field | Value |
|---|---|
| **id** | `WIT-001` |
| **title** | Tiers → witness migration map for `08-sp-clock`: scripted census of every `\tier` site, context patterns with before/after, the L/R/P alphabet consequence with judgement rows, the id supply from the 47 pinned `\testref` ids, the three structural sites, the form rules and gates for the applying wave, and the wave plan |
| **status** | report only — no prose, macro, test, citation or build change; every row below is a proposal |
| **date** | 2026-12-15 |
| **version** | 1.0 |

**Scope.** `08-sp-clock`, `main.tex` (1366 lines), read-only, working tree as delivered
(operator states `c1fb95a`; this wave runs no git command, so the hash is taken on the
operator's word and not re-verified). This is STEP 1 of the family procedure
(`references/witness-system.md` → "Migrating a non-standard tier apparatus"): the map is
produced **before** any prose edit, and the wave that produces it changes no prose.
What it deliberately does not touch: `main.tex`, `tests/**`, `citation.csl.json`,
`docs/**` (except this file), `package.json`, `scripts/**`, `build/**`.
Line numbers refer to this tree and move with editing; the sentence tail identifies each
site (reports convention). Machine data for this report was produced by scanners run in
the session scratch (ephemeral by family rule); **the tables below are the record** —
every figure here is re-derivable from `main.tex` with the definitions of §1.

---

## 1. Method — measured, not inherited

- **Census**: one regex, `\\tier\{([PNLR])\}`, over `main.tex`, every occurrence kept as
  its own row — **65 marks on 52 source lines**. Nothing is inherited from an earlier
  report; the tree has not moved since the `\tierids`/`\testref` port, but every count
  below was re-measured on this working tree.
- **Fields, as defined for this census** (the standing rule: *script the census before
  reading any site*, so verdicts fall out mechanically and the counts are reproducible):
  - `k` — ids in the mark's optional argument; `L` — characters of that id list
    (`\_` unescaped, `\testref{…}` reduced to its name). **Both are 0 at all 65 sites**:
    the ported apparatus is the bare form `\tier{X}` only (`grep 'tier\['` → 0 hits),
    so no site carries a bracket today.
  - `sole` — the mark is the only content of its source line.
  - `WRAP` — something follows the mark on the same source line (the line-regex
    closer-audit's WRAP half). A mark-only line *followed by prose on the next line* is
    counted separately (`wrap-next`) and is **0**.
  - `item` — the mark closes an `\item`; `para` — from the mark to the end of its
    paragraph (blank line or the closing `\end{…}`) only punctuation and commands
    follow (the contract's `p` heuristic).
  - `per` — the last non-space character before the mark, looking back across at most
    one line break, is `. ? !` (the period-before rule).
  - `d` — **words between the previous mark site and this mark**, not to the start of
    the mark's own paragraph (a paragraph-start measure would return 0 for every
    mark set alone and collapse the census to `inline` with confident wrong counts).
  - `pattern` — the cascade of §3 (legend → table → caption → multi-mark sentence →
    line-start wrap → paragraph/statement closer → sentence-final → mid-sentence);
    each site falls in exactly one pattern, and the eight counts sum to 65.
- **Reference adjacency** is measured as `\cite`/`\testref` within **±1 source line**
  (with ±3 reported as sensitivity, because a ±3 window moves conclusions):
  ±1 → 17 cites, 4 testrefs, 20 marks with either; ±3 → 25 / 7 / 30.
- **Junctions** are enumerated, not pattern-replaced: two marks belong to one sentence
  when the source text between them contains no sentence-ending period. That yields
  39 mark clusters, 10 of them multi-mark (1 legend, 1 table, **8 prose**), and
  **9 prose mark-to-mark junctions** (§7.6).
- **What this report does NOT do**: the binding pass (is the cited test the sentence's
  number — `OK`/`PART`/`BAD`) is a reading pass and belongs to the applying wave; so does
  the ±15…20-line read of every site at edit time. This map fixes sites, counts and
  dispositions, not verdicts on the author's sentences.

---

## 2. Census (measured)

### 2.1 Class × zone

| class | legend `:138` | prose | caption `:1143` | criterion table `:1178–1185` | **total** |
|---|--:|--:|--:|--:|--:|
| P | 1 | 22 | 0 | 7 | **30** |
| N | 1 | 5 | 1 | 4 | **11** |
| L | 1 | 5 | 0 | 1 | **7** |
| R | 1 | 13 | 0 | 3 | **17** |
| **total** | **4** | **45** | **1** | **15** | **65** |

### 2.2 Aggregate field counts

| field | value | sites |
|---|---|---|
| marks / source lines | 65 / 52 | lines carrying ≥2 marks: `138`(4), `988`(3), `1028`(2), `1178`(3), `1180`(3), `1182`(2), `1183`(2), `1184`(2) |
| `k` = 0, `L` = 0 | **65 / 65** | no optional argument exists in the manuscript |
| `sole` (mark alone on its line) | **3** | `793`, `957`, `1074` |
| `WRAP` (prose/cell follows on the line) | **46** | — |
| mark-only line followed by prose | **0** | the closer audit's defect case is absent today |
| `item` = 1 (closes an `\item`) | **0** | no mark sits in an `itemize`/`enumerate` (env census: 1 `description`, no marks in it) |
| `para` = 1 (closes its paragraph) | **19** | 507, 527, 560, 684, 758, 793, 826, 840, 894, 946, 957, 1048, 1074, 1086, 1093, 1185 + 3 table-row ends |
| `per` (period before) | **16** | 507, 527, 547, 560, 570, 581, 601, 684, 758, 826, 859, 894, 957, 1028, 1093 (prose) + 1143 (caption) |
| `d` ≥ 75 words / < 75 / undefined | **33 / 31 / 1** | the undefined one is the first mark (`:138`, no predecessor); `d` = 0 marks are adjacent marks on one line |
| spacing guard (raw char before the macro) | **0 glued** | every mark is preceded by a space, a tie, an opening brace or a line start |
| `\code{…}` in the manuscript | **0** | the "no `\code` around a witness name" rule is vacuously green today |
| marks with a `\cite` within ±1 line | 17 | ±3 → 25 |
| marks with a `\testref` within ±1 line | 4 | `616` (N), `932` (P), `1017` (R), `1117` (R); ±3 → 7 |
| `d` to the previous mark, range | 0 … 1031 words | the 1031 is the first body mark (`:507`) measured back to the page-1 legend |

### 2.3 The site table (all 65)

`d` = words to the previous mark; `·` = no; `Y` = yes; `—` = no predecessor.

| # | file:line | cls | zone | k | L | sole | WRAP | item | para | per | d | pattern |
|--:|---|:-:|:-:|--:|--:|:-:|:-:|:-:|:-:|:-:|--:|---|
| 1 | main.tex:138 | P | legend | 0 | 0 | · | Y | 0 | 0 | · | — | P1 legend (page 1) |
| 2 | main.tex:138 | N | legend | 0 | 0 | · | Y | 0 | 0 | · | 1 | P1 legend (page 1) |
| 3 | main.tex:138 | L | legend | 0 | 0 | · | Y | 0 | 0 | · | 1 | P1 legend (page 1) |
| 4 | main.tex:138 | R | legend | 0 | 0 | · | Y | 0 | 0 | · | 1 | P1 legend (page 1) |
| 5 | main.tex:507 | P | prose | 0 | 0 | · | · | 0 | 1 | Y | 1031 | P6 statement/paragraph closer |
| 6 | main.tex:527 | P | prose | 0 | 0 | · | · | 0 | 1 | Y | 244 | P6 statement/paragraph closer |
| 7 | main.tex:547 | P | prose | 0 | 0 | · | Y | 0 | 0 | Y | 274 | P4 multi-mark sentence (junction) |
| 8 | main.tex:548 | R | prose | 0 | 0 | · | Y | 0 | 1 | · | 24 | P4 multi-mark sentence (junction) |
| 9 | main.tex:560 | P | prose | 0 | 0 | · | · | 0 | 1 | Y | 134 | P6 statement/paragraph closer |
| 10 | main.tex:570 | P | prose | 0 | 0 | · | Y | 0 | 0 | Y | 135 | P4 multi-mark sentence (junction) |
| 11 | main.tex:571 | L | prose | 0 | 0 | · | Y | 0 | 0 | · | 3 | P4 multi-mark sentence (junction) |
| 12 | main.tex:581 | P | prose | 0 | 0 | · | Y | 0 | 0 | Y | 129 | P4 multi-mark sentence (junction) |
| 13 | main.tex:582 | R | prose | 0 | 0 | · | Y | 0 | 1 | · | 28 | P4 multi-mark sentence (junction) |
| 14 | main.tex:601 | P | prose | 0 | 0 | · | Y | 0 | 0 | Y | 259 | P8 mid-sentence inline |
| 15 | main.tex:616 | N | prose | 0 | 0 | · | Y | 0 | 0 | · | 126 | P7 sentence-final inline |
| 16 | main.tex:618 | N | prose | 0 | 0 | · | Y | 0 | 0 | · | 26 | P7 sentence-final inline |
| 17 | main.tex:668 | P | prose | 0 | 0 | · | Y | 0 | 0 | · | 587 | P8 mid-sentence inline |
| 18 | main.tex:684 | P | prose | 0 | 0 | · | · | 0 | 1 | Y | 14 | P6 statement/paragraph closer |
| 19 | main.tex:719 | L | prose | 0 | 0 | · | Y | 0 | 0 | · | 599 | P5 line-start wrap |
| 20 | main.tex:748 | R | prose | 0 | 0 | · | Y | 0 | 0 | · | 486 | P7 sentence-final inline |
| 21 | main.tex:758 | P | prose | 0 | 0 | · | · | 0 | 1 | Y | 123 | P6 statement/paragraph closer |
| 22 | main.tex:793 | P | prose | 0 | 0 | Y | · | 0 | 1 | · | 376 | P6 statement/paragraph closer |
| 23 | main.tex:826 | P | prose | 0 | 0 | · | · | 0 | 1 | Y | 441 | P6 statement/paragraph closer |
| 24 | main.tex:840 | R | prose | 0 | 0 | · | Y | 0 | 1 | · | 189 | P6 statement/paragraph closer |
| 25 | main.tex:859 | P | prose | 0 | 0 | · | Y | 0 | 0 | Y | 159 | P4 multi-mark sentence (junction) |
| 26 | main.tex:860 | N | prose | 0 | 0 | · | Y | 0 | 1 | · | 3 | P4 multi-mark sentence (junction) |
| 27 | main.tex:894 | P | prose | 0 | 0 | · | · | 0 | 1 | Y | 433 | P6 statement/paragraph closer |
| 28 | main.tex:917 | N | prose | 0 | 0 | · | Y | 0 | 0 | · | 328 | P4 multi-mark sentence (junction) |
| 29 | main.tex:918 | L | prose | 0 | 0 | · | Y | 0 | 0 | · | 3 | P4 multi-mark sentence (junction) |
| 30 | main.tex:919 | R | prose | 0 | 0 | · | Y | 0 | 0 | · | 31 | P7 sentence-final inline |
| 31 | main.tex:923 | P | prose | 0 | 0 | · | Y | 0 | 0 | · | 47 | P7 sentence-final inline |
| 32 | main.tex:932 | P | prose | 0 | 0 | · | Y | 0 | 0 | · | 121 | P5 line-start wrap |
| 33 | main.tex:946 | R | prose | 0 | 0 | · | Y | 0 | 1 | · | 245 | P6 statement/paragraph closer |
| 34 | main.tex:957 | P | prose | 0 | 0 | Y | · | 0 | 1 | Y | 87 | P6 statement/paragraph closer |
| 35 | main.tex:988 | P | prose | 0 | 0 | · | Y | 0 | 0 | · | 355 | P4 multi-mark sentence (junction) |
| 36 | main.tex:988 | L | prose | 0 | 0 | · | Y | 0 | 0 | · | 3 | P4 multi-mark sentence (junction) |
| 37 | main.tex:988 | N | prose | 0 | 0 | · | Y | 0 | 0 | · | 6 | P4 multi-mark sentence (junction) |
| 38 | main.tex:1017 | R | prose | 0 | 0 | · | Y | 0 | 0 | · | 526 | P5 line-start wrap |
| 39 | main.tex:1028 | L | prose | 0 | 0 | · | Y | 0 | 0 | Y | 210 | P4 multi-mark sentence (junction) |
| 40 | main.tex:1028 | P | prose | 0 | 0 | · | Y | 0 | 0 | · | 3 | P4 multi-mark sentence (junction) |
| 41 | main.tex:1048 | R | prose | 0 | 0 | · | Y | 0 | 1 | · | 351 | P6 statement/paragraph closer |
| 42 | main.tex:1056 | P | prose | 0 | 0 | · | Y | 0 | 0 | · | 103 | P4 multi-mark sentence (junction) |
| 43 | main.tex:1057 | R | prose | 0 | 0 | · | Y | 0 | 0 | · | 14 | P4 multi-mark sentence (junction) |
| 44 | main.tex:1074 | P | prose | 0 | 0 | Y | · | 0 | 1 | · | 153 | P6 statement/paragraph closer |
| 45 | main.tex:1086 | R | prose | 0 | 0 | · | Y | 0 | 1 | · | 142 | P6 statement/paragraph closer |
| 46 | main.tex:1093 | P | prose | 0 | 0 | · | · | 0 | 1 | Y | 85 | P6 statement/paragraph closer |
| 47 | main.tex:1113 | R | prose | 0 | 0 | · | Y | 0 | 0 | · | 286 | P7 sentence-final inline |
| 48 | main.tex:1117 | R | prose | 0 | 0 | · | Y | 0 | 0 | · | 74 | P7 sentence-final inline |
| 49 | main.tex:1131 | R | prose | 0 | 0 | · | Y | 0 | 0 | · | 235 | P7 sentence-final inline |
| 50 | main.tex:1143 | N | caption | 0 | 0 | · | Y | 0 | 0 | Y | 173 | P3 caption |
| 51 | main.tex:1178 | P | table | 0 | 0 | · | Y | 0 | 0 | · | 406 | P2 criterion-table cell |
| 52 | main.tex:1178 | L | table | 0 | 0 | · | Y | 0 | 0 | · | 0 | P2 criterion-table cell |
| 53 | main.tex:1178 | R | table | 0 | 0 | · | · | 0 | 0 | · | 0 | P2 criterion-table cell |
| 54 | main.tex:1179 | P | table | 0 | 0 | · | · | 0 | 0 | · | 24 | P2 criterion-table cell |
| 55 | main.tex:1180 | P | table | 0 | 0 | · | Y | 0 | 0 | · | 25 | P2 criterion-table cell |
| 56 | main.tex:1180 | N | table | 0 | 0 | · | Y | 0 | 0 | · | 0 | P2 criterion-table cell |
| 57 | main.tex:1180 | R | table | 0 | 0 | · | · | 0 | 0 | · | 0 | P2 criterion-table cell |
| 58 | main.tex:1181 | P | table | 0 | 0 | · | · | 0 | 0 | · | 34 | P2 criterion-table cell |
| 59 | main.tex:1182 | P | table | 0 | 0 | · | Y | 0 | 0 | · | 18 | P2 criterion-table cell |
| 60 | main.tex:1182 | R | table | 0 | 0 | · | · | 0 | 0 | · | 0 | P2 criterion-table cell |
| 61 | main.tex:1183 | P | table | 0 | 0 | · | Y | 0 | 0 | · | 32 | P2 criterion-table cell |
| 62 | main.tex:1183 | N | table | 0 | 0 | · | · | 0 | 0 | · | 0 | P2 criterion-table cell |
| 63 | main.tex:1184 | P | table | 0 | 0 | · | Y | 0 | 0 | · | 32 | P2 criterion-table cell |
| 64 | main.tex:1184 | N | table | 0 | 0 | · | · | 0 | 0 | · | 0 | P2 criterion-table cell |
| 65 | main.tex:1185 | N | table | 0 | 0 | · | · | 0 | 1 | · | 27 | P2 criterion-table cell |

---

## 3. Uses grouped by context pattern (the mechanical rows a later wave applies)

Each pattern is one disposition class. Destinations are the family's two:
**(a)** standard prose — mark dropped, its adjacent `\cite` kept; **(b)** explicit
`P`/`N[…]` witness — *only where a real witness name/id exists today*.

| # | pattern | n | classes | sites (`main.tex:`) | kind |
|---|---|--:|---|---|---|
| P1 | page-1 legend line | 4 | P1 N1 L1 R1 | 138 | **JUDGEMENT** (one row, G1) |
| P2 | criterion-table cell | 15 | P7 N4 L1 R3 | 1178–1185 | **JUDGEMENT** (one row, G2) |
| P3 | caption | 1 | N1 | 1143 | **JUDGEMENT** (one row, G3) |
| P4 | multi-mark sentence (co-predicate junction) | 17 | P7 N3 L4 R3 | 547, 548, 570, 571, 581, 582, 859, 860, 917, 918, 988×3, 1028×2, 1056, 1057 | 9 mechanical / 8 judgement |
| P5 | line-start wrap (mark opens its line, prose follows) | 3 | L1 P1 R1 | 719, 932, 1017 | 2 mechanical / 1 work |
| P6 | statement/paragraph closer (mark ends the statement, nothing after) | 15 | P11 R4 | 507, 527, 560, 684, 758, 793, 826, 840, 894, 946, 957, 1048, 1074, 1086, 1093 | 4 mechanical / 2 judgement / 9 work |
| P7 | sentence-final inline (r = 0, prose continues on the next line) | 8 | N2 R5 P1 | 616, 618, 748, 919, 923, 1113, 1117, 1131 | 5 mechanical / 3 work |
| P8 | mid-sentence inline | 2 | P2 | 601, 668 | 1 mechanical(−) / 1 judgement |
| | **total** | **65** | | | |

### 3.1 P1 — legend (line 138)

**before** (verbatim):

```latex
\noindent\textbf{Tiers.} \tier{P} proved; \tier{N} numerical; \tier{L} literature; \tier{R} reading.
```

**after (recommended option)** — the line is deleted and the alphabet is glossed at the
**first mark in the body** (family rule: never a first-page legend), in the canonical
class statement, e.g. immediately before `main.tex:507`:

```latex
\noindent\emph{Witnesses.} \witness{P} — a certificate of derivation: the named
declaration, elaborated and checked by its module's kernel against the hypotheses the
declaration states. \witness{N} — a statement verified numerically, with the test that
recomputes it named in the mark.
```

**Measured findings that make this the largest judgement block** (the legend's promise is
measured, never asserted):

1. It names **four** classes; the alphabet is `P`/`N` — `L` and `R` were removed by the
   author, so 2 of the 4 promises are false on page 1.
2. The `[S]` token of `main.tex:667` ("the [S] of an identifier") is undefined anywhere
   in the manuscript — a reader meets an undefined symbol in the sentence that defines
   the device.
3. `N numerical` is unanchored at **10 of the 11** `N` sites by the ±1-line measure
   (only `:616` names a test beside the mark).
4. `P` in this repository means "a proof checked symbolically" (`main.tex:667–668`) —
   there is **no `lean/` directory and no `\witness`/`\markcol` definition** in
   `main.tex`; the canonical `P` wording above names a Lean declaration, so wording the
   gloss waits on gate **G5**.
5. Position: the legend sits after `\maketitle`, before `\tableofcontents` (page 1) —
   the family rejected exactly this placement in the sibling round.

**kind: JUDGEMENT** (row G1; the wording is the author's).

### 3.2 P2 — criterion-table cells (lines 1178–1185)

**before** (header, `main.tex:1175`, and the K1 cell, `main.tex:1178`):

```latex
Criterion & What the object gives & Where; tier\\
...
 & \S\ref{ssec:clock}, \S\ref{ssec:clausius}; \tier{P}, \tier{L}, \tier{R}\\
```

**after (recommended option)** — the column is *restructured*, never renamed, and no
mark enters a cell (the family ruling: status in a table is answered by restructuring
the table, and a column headed `Tier` has no place in a formal document):

```latex
Criterion & What the object gives & Where\\
...
 & \S\ref{ssec:clock}, \S\ref{ssec:clausius}\\
```

The status of each criterion is already stated in prose at `main.tex:1193–1199`
("The identities … are proved, and their numbers recomputed by the tests cited below.
Three steps are readings."), which is where it stays.

**kind: JUDGEMENT** (row G2 — one decision for the column, not 15 per-cell decisions).

### 3.3 P3 — caption mark (line 1143)

**before:**

```latex
\caption{Times for a ball of silica of radius $1~\mu$m, separation $2~\mu$m. \tier{N}; the rates are
\eqref{eq:bb} and \eqref{eq:pik}.}\label{tab:records}
```

**after (recommended option)** — the mark leaves the caption (family precedent: caption
marks retire; the mark belongs to the body sentence), and the sentence that introduces
the table already names the three tests that recompute its rows:

```latex
\caption{Times for a ball of silica of radius $1~\mu$m, separation $2~\mu$m; the rates are
\eqref{eq:bb} and \eqref{eq:pik}.}\label{tab:records}
```

with, at `main.tex:1122–1123` (the sentence that already carries
`\testref{test\_rubidium…}`, `\testref{test\_thermal…}`, `\testref{test\_time…}`), the
moved mark `\witness[\testref{…}, \testref{…}, \testref{…}]{N}` — k = 3, L ≈ 150 ≥ 35,
so it becomes an own-line candidate **subject to `r` and `d` re-measured at edit time**
(the three tests are named inside a parenthetical today, so `r ≥ 1` would keep it inline
as written).

**kind: JUDGEMENT** for the placement (row G3) + **WORK** for the binding.

### 3.4 P4 — multi-mark sentence (the co-predicate junctions)

Three representative sites; the full junction enumeration is §7.6.

**(i) `main.tex:570–571` — semicolon junction, L retires:**

before:

```latex
inequality $\mathrm{Var}\ge1/F$ leaves the deviation $\tfrac12=\mu$. \tier{P} for the identities;
\tier{L} for the law of~\cite{Kie26}.
```

after (option a, recommended): the `L` mark is dropped and its clause becomes ordinary
prose with the citation kept:

```latex
inequality $\mathrm{Var}\ge1/F$ leaves the deviation $\tfrac12=\mu$. \witness{P} for the identities;
the law of~\cite{Kie26} is taken from the literature.
```

(option b): the whole `P for …; L for …` pair is flattened to prose and only the
suite-checked part keeps a mark. **JUDGEMENT** (G7) — dropping `L` alone leaves the
verbless fragment `…; for the law of \cite{Kie26}.`.

**(ii) `main.tex:917–918` — the only COMMA junction between two marks:**

before:

```latex
into a tube, as in the dual superconductor of 't~Hooft and Mandelstam \tier{N} in~\cite{CW6},
\tier{L} for the mechanism.
```

after (option a): `\tier{N}` → `\witness[<id>]{N}` (binding, §5), `L` dropped, clause
repaired:

```latex
into a tube, as in the dual superconductor of 't~Hooft and Mandelstam \witness[<id>]{N} in~\cite{CW6};
the mechanism is the one of~\cite{CW6}.
```

**JUDGEMENT** (G10): comma → semicolon is a junction change and the surviving clause
needs wording; this is the one prose junction that is not already a semicolon.

**(iii) `main.tex:988` — three marks, two semicolons (uniformity of the run):**

before:

```latex
\tier{P} at short times; \tier{L} for the form of $F_K$; \tier{N} for the simulation.
```

after (recommended): `P` keeps its position (subject to G5), `L` retires into prose with
`~\cite{Kie26}` (already cited in the same statement, `main.tex:977`), `N` binds to
`test_kiely_fisher_is_four_times_distinguishability` after the binding reading:

```latex
\witness{P} at short times; the form of $F_K$ is that of~\cite{Kie26};
\witness[\testref{test\_kiely\_fisher\_is\_four\_times\_distinguishability}]{N} for the simulation.
```

**JUDGEMENT** (G11) — the `L` clause wording.

### 3.5 P5 — line-start wrap (3 sites)

**(i) `main.tex:719` (L) — mechanical:**

before:

```latex
\end{equation}
\tier{L}~\cite{NPT96,DL97}, the temperature of Gibbons and Hawking with the factor of
Tolman~\cite{TE30}: the Rindler value when $H\to0$ ...
```

after (a): delete the mark only — both citations stay:

```latex
\end{equation}
\cite{NPT96,DL97}, the temperature of Gibbons and Hawking with the factor of
Tolman~\cite{TE30}: the Rindler value when $H\to0$ ...
```

**mechanical.**

**(ii) `main.tex:932` (P) — work, then inline by gate 3:**

before:

```latex
\tier{P} (results PG4 and PG5, \testref{test\_colour\_gap\_over\_temperature\_is\_level\_independent}, \testref{test\_gap\_ratio\_equals\_two\_pi\_squared\_over\_root\_mpcf}). It is the ratio
```

after (b): ids move into the bracket, the result identifiers stay in prose:

```latex
\witness[\testref{test\_colour\_gap\_over\_temperature\_is\_level\_independent}, \testref{test\_gap\_ratio\_equals\_two\_pi\_squared\_over\_root\_mpcf}]{P} (results PG4 and PG5). It is the ratio
```

k = 2, L ≈ 110 ≥ 35 — **but `r` = 5** (`(results PG4 and PG5)` follows the mark), so
gate 3 (`r = 0`, absolute) keeps it **inline**. This is the worked example that gates 1–2
alone never decide a site.

**(iii) `main.tex:1017` (R) — mechanical:** the sentence already says *reading*
(`main.tex:1016`, `… is a reading`); the mark is an apposition:

before: `…(Proposition~\ref{prop:orth}) are one value (result U1, \testref{…}); that they are one threshold is a reading\n\tier{R}. The record is measured …`
after: `… that they are one threshold is a reading.` — **mechanical.**

### 3.6 P6 — statement/paragraph closer (15 sites)

**(i) imported-statement closers `507`, `527`, `560` (+ `581` with its separator) — mechanical:**

before (`main.tex:507`):

```latex
irrational~\cite{ART9}. \tier{P}
\end{imported}
```

after (a): `irrational~\cite{ART9}.` + `\end{imported}` — the imported statement's
warrant is its citation in the environment title (`\begin{imported}[The modulus;
\cite{CW6}]`, `main.tex:521`), so the mark carries nothing the text does not already
say. `main.tex:581` is the same disposition with its `;` and the capitalisation of the
following `that` repaired. **mechanical (4 sites).**

**(ii) own-claim closers `684`, `758`, `793`, `826`, `894`, `957`, `1074`, `1093` — work, gated by G5:**

before (`main.tex:684`):

```latex
which is the phase of $\Lambda$ with the sign of $z$ of that orientation. \tier{P}
\end{proposition}
```

after (option a): `… orientation.` — plain prose, the proof is the manuscript's own;
after (option b): `… orientation.` + own-line
`\witness[\testref{…}, \testref{…}]{P}` once the binding reading confirms which of the
five tests in the statement/proof asserts the sentence (§5). **WORK** (binding) whose
*class* question is G5.

**(iii) R closers `946`, `1086` — mechanical** (the sentence says *reading* and the mark
is an apposition: `… is a\nreading \tier{R}.` → `… is a reading.`); **`840`, `1048` —
judgement** (G9, G13): at `840` the mark is the predicate complement (`That reading is
\tier{R}.`) and at `1048` the sentence never says *reading* (`… is the
identification of~\cite{CW6}, \tier{R}.`), so deleting it needs wording.

### 3.7 P7 — sentence-final inline (8 sites)

**(i) `main.tex:616` (N) — the canonical own-line example, WORK first:**

before:

```latex
Carlo sampling, against the second (results I.4, \testref{test\_field\_quadrature\_matches\_the\_closed\_form}, \testref{test\_monte\_carlo\_energy\_matches\_the\_closed\_form}) \tier{N}. For a
```

after (b) — ids into the bracket, the period moves **before** the mark, the block takes
its own line:

```latex
Carlo sampling, against the second (results I.4).
\witness[\testref{test\_field\_quadrature\_matches\_the\_closed\_form}, \testref{test\_monte\_carlo\_energy\_matches\_the\_closed\_form}]{N}
For a thin shell, ...
```

k = 2, L ≈ 110 ≥ 35, `r` = 0, `d` = 126 ≥ 75 → **all four gates hold → own-line block**.
Binding is still a reading pass (the two tests are named in the sentence, so the binding
is the cheapest in the manuscript).

**(ii) `main.tex:618` (N) — WORK with a ready id:** no testref within ±3 lines, but the
suite already owns the claim: `tests/test_decoherence_and_units.py:313` documents
"main.tex:617-618 states the thin-shell law" under
`test_thin_shell_energy_is_the_israel_jump` — **an id that exists today and is NOT cited
in the manuscript** (§5.3). Binding it changes the pinned set → atomic update.

**(iii) R sites `748`, `919`, `1113`, `1117`, `1131` — mechanical:** each sentence
already contains *reading(s)* and the mark is an apposition
(`… are readings \tier{R}.` → `… are readings.`; `… that union is a reading \tier{R}.`
→ `… that union is a reading.`). **mechanical (5 sites).**

**(iv) `main.tex:923` (P) — work**, same binding question as P6(ii).

### 3.8 P8 — mid-sentence inline (2 sites)

- `main.tex:601` (P): **JUDGEMENT** (G17) — dropping the mark leaves the verbless
  fragment `… (result D7). for the bound, the warp and the agreement in four dimensions.`
  The claim *is* owned by a test: `tests/test_throat_bulk.py:30–31` documents
  `main.tex:600–601` under `test_patch_and_throat_constants_agree_only_in_four_dimensions`
  (already cited at `main.tex:1116`), so option (b) has a real id today.
- `main.tex:668` (P): part of the gloss sentence — **JUDGEMENT** (G4/G5).

---

## 4. The alphabet consequence — L, R (and what P means here)

### 4.1 Counts

| class | legend | prose | caption | table | **total** | alphabet status |
|---|--:|--:|--:|--:|--:|---|
| L | 1 | 5 | 0 | 1 | **7** | removed by the author |
| R | 1 | 13 | 0 | 3 | **17** | removed by the author |
| **L+R** | **2** | **18** | **0** | **4** | **24** | none may survive as a mark |

Family rule executed by this section: a ported text carrying more classes than the
alphabet migrates **every** use either to standard prose (mark dropped, adjacent `\cite`
kept) or to an explicit `P`/`N[…]` witness where a real witness name/id exists today.

### 4.2 L and R with an adjacent `\cite` (droppable mechanically) — 8 of the 18 prose sites

| site | cls | cites within ±1 line | disposition |
|---|:-:|---|---|
| main.tex:548 | R | `ART9` | **JUDGEMENT** (G6) — dropping the mark leaves `… (F8), are .` : the mark is the predicate complement |
| main.tex:571 | L | `Kie26` | **JUDGEMENT** (G7) — the `P for …; L for …` chain leaves a verbless clause |
| main.tex:719 | L | `DL97`, `NPT96`, `TE30` | **MECHANICAL** — mark deleted, both citations kept |
| main.tex:918 | L | `CW6` | **JUDGEMENT** (G10) — comma junction + verbless clause |
| main.tex:946 | R | `ART9` | **MECHANICAL** — sentence says *reading* |
| main.tex:1048 | R | `CW6` | **JUDGEMENT** (G13) — sentence never says *reading* |
| main.tex:1057 | R | `ART9`, `CW6`, `Don21`, `Pen26` | **JUDGEMENT** (G14) — mark is the predicate (`… is \tier{R}.`) |
| main.tex:1086 | R | `CW6` | **MECHANICAL** — sentence says *reading* |

**3 of the 8 adjacent-cite sites are droppable mechanically; 5 still need wording**
because the mark is the sentence's predicate or sits in a verbless chain — an adjacent
citation is what makes the *information* survive, not the *grammar*.

### 4.3 L and R without an adjacent `\cite` — 10 prose sites

| site | cls | the sentence already says | disposition |
|---|:-:|---|---|
| main.tex:582 | R | no *reading*; `… is the axiom, \tier{R}.` | **JUDGEMENT** (G8) |
| main.tex:748 | R | `are readings` | **MECHANICAL** |
| main.tex:840 | R | `That reading is \tier{R}.` (predicate) | **JUDGEMENT** (G9) |
| main.tex:919 | R | `is a reading` | **MECHANICAL** |
| main.tex:988 | L | `for the form of $F_K$` (source `Kie26` cited at :977, same statement) | **JUDGEMENT** (G11) |
| main.tex:1017 | R | `is a reading` | **MECHANICAL** |
| main.tex:1028 | L | `for the theorem` (source `Pag93` in the proposition title, :1022) | **JUDGEMENT** (G12) |
| main.tex:1113 | R | `is a reading` | **MECHANICAL** |
| main.tex:1117 | R | `is the reading (F8)` | **MECHANICAL** |
| main.tex:1131 | R | `is a reading` | **MECHANICAL** |

**6 of the 10 are mechanical; 4 are judgement.**

### 4.4 The two non-prose L/R blocks

- **legend** (`:138`, L1 R1) → covered by G1.
- **criterion table** (`:1178` L1, `:1180` R1, `:1182` R1 — 4 marks) → covered by G2.

### 4.5 L/R total disposition (answer to the brief)

| destination | sites (marks) |
|---|---|
| **standard prose, adjacent `\cite` kept — mechanical** | **9** (`719`, `748`, `919`, `946`, `1017`, `1086`, `1113`, `1117`, `1131`) |
| **standard prose — JUDGEMENT (wording needed)** | **9** (`548`, `571`, `582`, `840`, `918`, `988`L, `1028`L, `1048`, `1057`) |
| **needs a P/N witness instead** | **0** — no L/R site asserts a *checked* quantity that some other mark does not already cover: `L` is literature (its warrant is the citation, which stays) and `R` is a reading (the family removed it precisely because it encoded discourse direction, not how a claim is established). Two of them sit beside checked claims (`1017`, `1117` have a `\testref` within ±1 line), but those tests are cited in the prose already and stay there. |
| structural (legend 2, table 4) | 6 → G1, G2 |
| **total L+R** | **24** |

### 4.6 The P question — 30 sites, and why it is the alphabet gate

- **P = 30 marks** (legend 1, table 7, prose 22).
- This repository has **no `lean/`**, no `\witness`/`\markcol` definition
  (`docs/generated/witness-inventory.md`: `\witness` = 0, `\LeanInline` = 0,
  `\LeanStar` = 0), so **no Lean declaration name exists today for any of the 30** — the
  canonical `P` ("the named Lean declaration, elaborated and checked by its module's
  kernel") cannot be instantiated for a single site of this manuscript.
- The manuscript defines `P` itself at `main.tex:667–668`: *"the [S] of an identifier, a
  proof checked symbolically, is `\tier{P}` here. The statements imported
  from~\cite{CW6,ART9} keep the tier they have there."* — a **suite** check, not a
  kernel, and an imported tier inherited from `03-crystalline-worldsheet` (whose corpus
  `lean/CW6_complete_v2.lean` carries 622 theorems, so an *external* `P` name does exist
  for the imported statements, reachable through `in~\cite{CW6}`).
- **P sites by provenance**: imported statements **7** (`507`, `527`, `547`, `560`,
  `570`, `581`, `601`); this paper's own claims **15** prose (`668`, `684`, `758`, `793`,
  `826`, `859`, `894`, `923`, `932`, `957`, `988`, `1028`, `1056`, `1074`, `1093`);
  table **7**; legend **1**.
- **P with a reference within ±1 line: 8 of 22 prose P** (`507`, `527`, `547`, `570`,
  `581`, `668`, `932`, `1056`); **P with a `\testref` within ±1 line: 1** (`932`). The
  bare-mark grammar requires a reference in the same sentence, so **14 of the 22 prose P
  sites cannot survive as bare marks** even before the class question is answered.

**G5 (one gate covering all 30, phrased for the 22 prose sites)** — options:

| option | what it does | cost |
|---|---|---|
| **(a) prose** (recommended default for the imported 7 and for any claim no test asserts) | mark dropped, adjacent `\cite` kept; the manuscript's own proof stays the manuscript's own | loses the at-a-glance device; honest — the proof is in the text |
| **(b) `N[…]`** where a suite test recomputes the statement | the "proof checked symbolically" becomes a named test: `\witness[\testref{…}]{N}` | reclassifies `P`→`N` for up to 18 sites; the binding reading must first return `OK` |
| **(c) `P[name]` with `in~\cite{CW6}`** for the 7 imported statements | external declaration name printed in the bracket, citation beside it | needs a name lookup per statement in `03`'s corpus; imported statements only (7 sites) |

No option may be applied by grep: which of the 18 own-claim `P` sites have a test that
asserts the sentence is the binding reading (§5), and only its `OK` rows are candidates
for (b).

---

## 5. The id supply — the 47 pinned `\testref` ids

### 5.1 What exists today (measured)

| quantity | value | evidence |
|---|---|---|
| `\testref` occurrences in `main.tex` | **50** | `docs/generated/witness-inventory.md`, `counts.ts` |
| distinct ids | **47** | set equality with `PINNED_TESTREFS` of `tests/test_contract.py:70–120` — **exact match both ways** (`test_testref_set_is_pinned` green; `in tex: []`, `only pinned: []`) |
| collected tests | **70** | `uv run pytest --collect-only -q` (64 claim + 6 contract) |
| collected but **not** cited in the manuscript | **23** | of which **6 are contract tests** (`test_every_testref_…`, `test_no_loaded_module_…`, `test_no_section_number_citation`, `test_no_test_module_imports_the_script`, `test_testref_set_is_pinned`, `test_the_manuscript_does_not_name_the_script`) — never manuscript witnesses — and **17 are claim tests** available as supply (§5.3) |
| cite keys / records in `citation.csl.json` | 49 / 49, all keys resolve | `csl:check` |

### 5.2 Which ids can witness which P/N sites

Window used per site: the enclosing statement (`proposition`/`imported`/…), its proof,
the paragraph that follows — i.e. where the claim's tests are cited. Of the 47 ids:
**37 appear in at least one P/N site's window; 22 have exactly one candidate site;
15 are contested (more than one site claims them); 10 never appear in any window.**

The 10 that are never a candidate (they are prose pointers, and they stay prose):

| id | line |
|---|---|
| `test_accelerated_observer_temperatures_and_shift` | 746 |
| `test_time_translation_keeps_the_static_radius` | 731 |
| `test_rubidium_phase_is_not_a_record` | 1123 |
| `test_thermal_photon_times_match_table_records` | 1123 |
| `test_time_dilation_times_match_table_records` | 1123 |
| `test_relative_dilation_phase_is_the_clock_term` | 1135 |
| `test_newtonian_hamiltonian_separates_the_centre_of_mass` | 1138 |
| `test_the_two_mass_accounts_agree_at_one_mass` | 1242 |
| `test_coincidence_mass_is_planck_times_the_cell_number` | 1244 |
| `test_static_observers_share_the_time_slicing` | 1278 |

(they are the three table-row tests, which become candidates only through the caption
row G3, and seven Discussion/Results pointers.)

**Per-site candidate table — the 28 prose/caption P/N sites:**

| site | cls | candidate ids in its window | note |
|---|:-:|---|---|
| main.tex:507 | P | — | no test; imported statement (`imp:tower` title carries `\cite{ART9}`) |
| main.tex:527 | P | — | no test; imported statement |
| main.tex:547 | P | — | no test; imported statement |
| main.tex:560 | P | — | no test; imported statement |
| main.tex:570 | P | — | no test; imported statement |
| main.tex:581 | P | — | no test; imported statement |
| main.tex:601 | P | `test_patch_and_throat_constants_agree_only_in_four_dimensions` | **suite docstring names this site** (`tests/test_throat_bulk.py:30–31`), id already cited at `:1116` → no pin change |
| main.tex:616 | N | `test_field_quadrature_matches_the_closed_form`, `test_monte_carlo_energy_matches_the_closed_form` | named in the sentence; both cited; binding = reading |
| main.tex:618 | N | `test_field_quadrature_…`, `test_monte_carlo_…` (window) — **and** `test_thin_shell_energy_is_the_israel_jump` | suite docstring: "main.tex:617-618 states the thin-shell law"; **that id is NOT cited today → pin update needed** |
| main.tex:668 | P | — | the gloss sentence itself (G4) |
| main.tex:684 | P | 5 candidates (see below) | contested → binding reading |
| main.tex:758 | P | `test_clock_reading_difference_is_g2_tau3_over_6c2`, `test_fisher_information_of_two_branches_is_4p1_minus_p`, `test_orthogonalisation_time_is_pi_hbar_over_gap` | contested |
| main.tex:793 | P | `test_energy_is_quadratic_at_small_displacement`, `test_separated_branches_energy_is_three_fifths_tr_sbh`, `test_size_level_energy_is_three_fifths_tgh_s` | contested |
| main.tex:826 | P | `test_energy_equals_the_temperature_variance_form` | **single candidate** |
| main.tex:859 | P | `test_clock_level_energy_equals_shifted_epsilon`, `test_delta_s_bits_match_the_shifted_level`, `test_unit_shift_is_101_78_levels` | contested |
| main.tex:860 | N | same three | contested |
| main.tex:894 | P | `test_bit_mass_is_the_constituent_mass`, `test_half_cell_threshold_is_pi_over_two_bits`, `test_horizon_saturates_the_area_law_at_planck_over_2sqrt2` | suite docstring names `main.tex:894` under `test_horizon_saturates_…` (already cited) |
| main.tex:917 | N | `test_colour_gap_over_temperature_is_level_independent`, `test_gap_ratio_equals_two_pi_squared_over_root_mpcf` | contested |
| main.tex:923 | P | same two | contested |
| main.tex:932 | P | same two | **both named in the sentence** and cited → cheapest binding after `:616` |
| main.tex:957 | P | `test_bridge_carries_the_clock_ratio_from_sigma_639` | **single candidate** |
| main.tex:988 | P | 9 candidates | contested (the proposition's whole test cluster) |
| main.tex:988 | N | same 9 | contested |
| main.tex:1028 | P | `test_page_entropy_matches_the_exact_formula`, `test_smaller_mode_reaches_maximal_mixedness` | suite docstring: "main.tex:1027 states the equivalence" under `test_page_condition_is_the_half_threshold` — **not cited today → pin update needed** |
| main.tex:1056 | P | — | **the suite documents the gap itself**: `tests/test_bridge_clocks.py:32` — "no heating term), no test and no `\testref`; it gets a row in …" |
| main.tex:1074 | P | `test_bulk_below_a_level_fits_the_area_count` | **single candidate** |
| main.tex:1093 | P | `test_patch_and_throat_constants_agree_only_in_four_dimensions`, `test_throat_has_constant_curvature_and_finite_affine_reach`, `test_throat_metric_satisfies_the_einstein_condition` | contested |
| main.tex:1143 | N | (caption) — the table rows are documented by `test_thermal_photon_times_match_table_records`, `test_time_dilation_times_match_table_records` (both cited at `:1123`) and `test_text_figures_match_their_recomputations` (**not cited**) | covered by G3 |

**Tally of the 28 prose/caption P/N sites**: 10 with **no** candidate (`507`, `527`,
`547`, `560`, `570`, `581`, `668`, `1056`, `1143`, plus `601` if the window bleed is
discounted — its real owner is found by the suite docstring, not by the window), 3 with a
**single** candidate (`826`, `957`, `1074`), **15** contested.

### 5.3 The 17 claim tests that exist and are not cited (ready supply)

`test_area_law_saturates_at_z_one_half`, `test_bridge_ratio_in_bits_is_the_entropy_sum`,
`test_bridge_ratio_is_a_cocycle_and_round_trip`, `test_consecutive_levels_are_golden_fragments`,
`test_energy_per_bit_is_constant`, `test_epsilon_tau_is_pi_at_every_level`,
`test_free_falling_frame_wave_solves_free_schrodinger`,
`test_high_level_bridge_ratio_is_phi_squared`,
`test_mpcf_is_67846_and_epsilon_zero_times_mpcf_is_pi`,
`test_observer_radius_from_the_printed_shift`, `test_page_condition_is_the_half_threshold`,
`test_penrose_time_falls_as_m_minus_two`, `test_phase_derivatives_give_the_two_slide_rules`,
`test_text_figures_match_their_recomputations`, `test_the_two_temperatures_of_the_tower_differ`,
`test_thin_shell_energy_is_the_israel_jump`, `test_time_scale_conjugacy_is_pi_mpcf`.

Two of them already name their manuscript site in the docstring and are therefore the
documented bindings for `main.tex:618` and `main.tex:1028`. **Entering any id into the
manuscript changes the pinned set**, so it lands atomically: bracket + `PINNED_TESTREFS`
+ the counts regions + `pnpm run build` in one pass, with the suite-count delta stated
in the commit body (the family's split-packing rule: a counter correction, never new
evidence).

### 5.4 New ids — what this map asks for

**No new id is required by any mechanical row.** New ids are needed only where the
author rules that a claim keeps a mark and no test asserts it today. Pre-minted to the
naming standard (English snake_case; renamed atomically across manuscript + tests +
guards, dated reports never rewritten):

| proposed id | site | what it would assert |
|---|---|---|
| `object_admits_no_heating_term` | main.tex:1056 | the K5 claim the suite currently records as having no test (`tests/test_bridge_clocks.py:32`) — **write the test first; the row is then work, not a gate** |
| `criterion_status_of_the_object` | — | *not proposed*: the criterion-table status (G2) moves to prose, it is not a witness |

Any further id is minted at edit time by the same rule and declared in
`tests/test_contract.py`'s `PINNED_TESTREFS` in the same commit.

---

## 6. The three structural sites (not marks)

### 6.1 The `Tiers.` legend paragraph, page 1 — `main.tex:138`

1 site, 4 marks, **positioned after `\maketitle` and before `\tableofcontents`**.
Disposition: **G1** (§3.1). The family rule: the alphabet is introduced by an in-text
gloss **at the first mark in the body**, never by a first-page footnote/legend; the
gloss names the device with a term the prose reuses, defines each class and the block
form, and states only what a search of the body confirms.

### 6.2 The `tier` table column — `main.tex:1175` (+ the 15 cell marks, `1178–1185`)

**Measured correction to the brief:** the **Notation longtable (`main.tex:146–211`)
carries no `Tier` column** — its header is `Symbol & Meaning & Where` (`:148`,
repeated at `:152` in `\endhead`), and its third column holds only section/equation
references. The tier column that exists is the third column of the **criterion
longtable of §`ssec:table` (`main.tex:1173–1187`)**, header verbatim:

```latex
Criterion & What the object gives & Where; tier\\
```

so the structural site is: **1 header cell + 15 marks in 8 rows** (K1–K8). Disposition:
**G2** — restructure, never rename the column, never sprinkle marks in cells (§3.2).

**Gate gap (measured):** `docs/generated/witness-inventory.md` reports
"`Tier` column in a table | **0**" — `scripts/tasks/witness-inventory.ts:268` matches the
markdown pattern `\|\s*Tier\s*\|` only, so the manuscript header `Where; tier` is
unguarded by any gate today. The applying wave should either extend that counter to the
`.tex` headers or record the gap as a known blind spot; this report changes neither.

### 6.3 The word `tier` in prose and captions

Measured over `main.tex`, excluding macro vocabulary:

| line | text | kind |
|---|---|---|
| 138 | `\textbf{Tiers.}` | structural site 6.1 |
| 662 | `\subsection{Tiers and reproducibility}\label{ssec:repro}` | **prose (section title)** |
| 667 | `The suite applies the tiers of this article:` | **prose** |
| 668 | `The statements imported from~\cite{CW6,ART9} keep the tier they have there.` | **prose** (also carries a `P` mark) |
| 1175 | `Where; tier` | structural site 6.2 |

**Counts: 5 word sites in total; 3 are pure prose/title sites (`662`, `667`, `668`);
0 appear in any caption** (the only caption containing the device is `:1143`, which
carries a `\tier{N}` *mark*, not the word). Disposition: **G4** — the subsection
`Tiers and reproducibility` is rewritten to witness language (title, the two sentences,
and the undefined `[S]`), and the `P` definition it holds is answered by G5.

Macro vocabulary, which the family check explicitly tolerates ("a search for `tier`
returning only colour and macro names"), and which the macro port removes anyway:
`\newcommand{\tier}` (`:26`), `\tierids` (4 occurrences: `:32`, `:55`, `:58`, `:68`),
`\l__tier_*` expl3 variables (`:51–65`, 15 occurrences), and the comment at `:32`.

---

## 7. Form rules the applying wave must satisfy

### 7.1 Own-line vs inline — the measured conditions

A claim goes to its own line `\witness[ids]{X}` **iff all four gates hold** (order of
decision: `k`, then `r`, then heuristics `u`/`p`, then `L`, `i`, `d`):

1. **`k ≥ 2`** ids (one id never earns a line of its own) — *absolute*;
2. **`L ≥ 35`** characters of id list (`\_` unescaped, `\testref{…}` reduced to its name);
3. **`r = 0`** — no word of the same sentence follows the mark — *absolute*;
4. **`i = 0`** (does not close an `\item`) **and `d ≥ 75`** words to the previous block
   of the same paragraph — measured **to the previous block, never to the start of the
   mark's own paragraph**.

Heuristics `u` (uniformity of a newline-separated run: the seven `imported` statements
are one run — **one disposition for the whole run**) and `p` (paragraph close adds a
preference) act only on gates 2 and 4.

**Measured state today:** `k = 0` at **all 65** sites, so *every* current mark fails
gate 1 and is **inline by rule**. Two consequences the wave must handle explicitly:

- the **3 sole-on-line marks** (`793`, `957`, `1074`) sit alone in their paragraph;
  under the placement-driven macro (`\ifvmode` → block) they would render as flush-right
  blocks with an empty bracket — a display mark with an empty bracket does not exist in
  this system. Each must either **gain ≥2 ids** (then gates 2–4 are re-measured) or
  **move back into its sentence**. This is a form decision, not a class decision, and it
  is listed as work row **W3**.
- the worked example `main.tex:932` (§3.5(ii)) shows gates 1–2 passing and gate 3
  keeping the mark inline: **the gates are re-measured at the site after the ids move**,
  never before.

### 7.2 Punctuation

- **The period goes BEFORE the block, never after it**: `… are computed in Lean.` +
  newline + `\witness[…]`, nothing after the closing brace. The 16 `per`-sites already
  have the period before; the sites where the period follows the mark (`616`, `618`,
  `748`, …) must move it when the mark becomes a block, and the rendered PDF — not the
  source — is where that is verified (`pdftotext -layout`: **no line consisting of a
  stray `.`**).
- No terminal punctuation inside or after the mark; a mark at a line start followed by
  more prose is a WRAP, and a mark-only line followed by blank/`\end{…}`/`\item` is a
  closer (the line-regex audit of §8).

### 7.3 Spacing

A mark must be set off in the source by a space, a tie (`~`) or an opening brace — the
macro inserts no space of its own. **Measured today: 0 glued marks.** The guard is kept
as a **two-layer test**: (1) source look-behind requiring `\s`/`~`/`{` before the macro
call (which by construction skips the macro definitions and the `\string` error
message), and (2) `pdftotext -layout` over the built PDF asserting no letter or `)`
immediately before `N[`/`P[`.

### 7.4 Names, brackets and citations

- The external source never enters the bracket: `\cite` inside a tag is the one
  remaining runtime `\PackageError`. The canonical external form is
  `\witness[name]{P}~in~\cite{key}` (bracket carries the name, adjacent cite carries the
  source); the lint is an exact lookup of each comma-separated part (split outside
  `\testref{}`) against the ids of `citation.csl.json` — never token shape.
- **A witness name is never wrapped in `\code`** — closing grep: `\code{` inside or next
  to a mark = 0 (vacuously true today: 0 `\code` in the manuscript; the rule binds the
  wave's own additions).
- One claim = one tag: never two adjacent, never a tag and a `\cite` saying the same
  thing; colour is always redundant (the letter alone carries the meaning).
- **No `\Lean{}` folded in** (it prints its own brackets → `[[name]]`); `08` has none.

### 7.5 The macro port itself

`\witness`, `\witnessblock`, `\markcol` and the breakable-underscore code
(`\brk@us`, **ending in `\relax`** — without it TeX scans the next token as a
`plus`/`minus` glue keyword and an id beginning with those words breaks the build) are
ported **byte-identical** from the family file (`03-crystalline-worldsheet/main.tex`),
together with the colour scope covering letter **and** ids (a group closed before the
bracket prints the ids black). `\newcommand{\tier}` and `\tierids` are retired,
`main.tex:68`'s `\providecommand{\testref}` is re-pointed to the ported break code, and
the `\normalfont`/`\upshape` guard is present on every mark (amsthm's `plain` style
slopes the body; `\textbf` changes only the weight).

### 7.6 The co-predicate junction — **enumerated, a READING task**

The junction between two marks that witness one claim is a **semicolon**, not the
copulative. Enumerated over the manuscript (8 prose multi-mark sentences, **9
mark-to-mark junctions**), never pattern-replaced:

| # | pair | connector (verbatim) | verdict for the wave |
|--:|---|---|---|
| 1 | `547 P → 548 R` | ` for the identities and the rotation; the identification of $G_N$ with $|\Omega|$ and the reading of a level as a patch, (F8), are ` | clause-separated; `R` retires → wording (G6) |
| 2 | `570 P → 571 L` | ` for the identities; ` | **semicolon ✓**; `L` retires → wording (G7) |
| 3 | `581 P → 582 R` | `; that the bits of the observer, … is the axiom, ` | **semicolon ✓**; `R` retires → wording (G8) |
| 4 | `859 P → 860 N` | `; the shift is ` | **semicolon ✓** — both classes survive; junction unchanged |
| 5 | `917 N → 918 L` | ` in~\cite{CW6}, ` | **COMMA ✗** — the only non-semicolon junction; `L` retires → junction decision rides on G10 |
| 6 | `988 P → 988 L` | ` at short times; ` | **semicolon ✓**; `L` retires → wording (G11) |
| 7 | `988 L → 988 N` | ` for the form of $F_K$; ` | **semicolon ✓**; `L` retires → wording (G11) |
| 8 | `1028 L → 1028 P` | ` for the theorem; ` | **semicolon ✓**; `L` retires → wording (G12) |
| 9 | `1056 P → 1057 R` | `; that the object therefore predicts none of the radiation excluded in~\cite{Don21} is ` | **semicolon ✓**; `R` retires → wording (G14) |

(the legend's three `;` junctions and the table's `,` cell lists are covered by G1/G2).
**No `and`-junction between two tags exists today** — the wave keeps it that way; a
connector swap is only ever applied after the site's sentence has been read, with the
deciding sentence recorded per site.

---

## 8. Gates the applying wave runs

| # | gate | command / method | what it catches | expected |
|--:|---|---|---|---|
| G-1 | counts | `pnpm run counts:check` | `\testref` occurrence (50) and distinct-id (47) drift vs `docs/counts.md`; suite totals after any new test | green today; green after, unless a test is added — then the counts regions are regenerated by the build |
| G-2 | citation lint | `pnpm run csl:check` (`csl-validate.ts --strict`) + the inventory's citation-key gate | a cite key inside a tag; a key absent from `citation.csl.json` | 0 failures today (49/49 keys resolve); must stay 0 |
| G-3 | inventory drift | `pnpm run witness:inventory` → `pnpm run inventory:check` (inside `validate`) | a mark added/removed without the generated census following | today all `\witness` counts are 0; after the port they must be non-zero and match the manuscript |
| G-4 | pinned testref set | `uv run pytest tests/test_contract.py` (`test_testref_set_is_pinned`, `test_every_testref_of_the_manuscript_names_a_collected_test`) | an id entering the manuscript without the pin (or vice versa) | green today (47 = 47); **must be updated atomically with every new bracket** |
| G-5 | **line-regex closer audit** | scan `main.tex` for source lines whose entire content is a mark (`^\s*(\par\noindent\s*)?\\witness…`), then test the FOLLOWING line: blank / `\end{…}` / `\item` ⇒ closer (must be the own-line form); anything else ⇒ WRAP | the two forms look alike in source; the defect returns after every content wave | today: 3 mark-only lines (`793`, `957`, `1074`), 0 mark-only lines followed by prose; after the wave the 3 must be either genuine blocks (k ≥ 2) or moved inline |
| G-6 | **PyMuPDF colour sweep, whole PDF** | `uv pip install pymupdf` (ad hoc), load `build/document-*.pdf`, walk `page.get_text('dict')` blocks → lines → spans, keep spans whose `color` equals a mark colour, flag those carrying a ROMAN face (`SFRM*`/`CMR*`/`CMSY*`) longer than a few characters | a colour switch leaking into prose arguments (`\normalfont` does not reset colour; `pdftext` sees perfect text parity) | **target 0**, over the whole document, not one page — run it before closing any wave that touches `\markcol`/`\witness*` |
| G-7 | **stray-period check** | `pdftotext -layout build/document-*.pdf \| grep -n '^\s*\.\s*$'` | a period left after an own-line block (orphaned full stop on its line) | **0 lines** |
| G-8 | **two-layer spacing test** | (1) source look-behind `\s\|~\|{` before the macro call; (2) `pdftotext -layout` asserting no `[A-Za-z0-9)]N[` / `…P[` | a mark glued in source, or a space lost in typesetting inside a display/table cell | 0 + 0 (source is clean today: 0 glued) |
| G-9 | build & suite | `pnpm run build` then `pnpm run validate` (→ `selfcitations:check`, `parity`, `counts:check`, `inventory:check`, `manifest:check`, `csl:check`, `verify` → `type-check`, `test:build`, `verify:py`) | anything the specific gates miss | exit 0; `grep -c '^!' build/main.log` = 0 |
| G-10 | font faces | `pdffonts build/document-*.pdf` | no `SFBI`/`SFIT` face (the inherited-italics leak) | none |

The closer audit (G-5), the colour sweep (G-6), the stray-period check (G-7) and the
spacing test (G-8) are **not implemented as tests in this repository yet** — adding them
is wave W4 of §9 (`test(contract)`), with the anti-vacuity assertion the family requires
(the mark collector must match a nonzero number of marks, or a regex broken by a later
form change passes green forever).

---

## 9. Wave plan (mechanical rows first, judgement rows packaged as decision gates)

| wave | content | rows | commit type (family convention) | gates |
|---|---|---|---|---|
| **W0** | **this report** + its index row in `docs/reports/README.md` | — | `docs(reports): add the tiers to witness migration map` | none (report only) |
| **W1** | **macro port**: `\witness`, `\witnessblock`, `\markcol`, break code with trailing `\relax`, colour scope over letter+ids, `\normalfont` guard; retire `\newcommand{\tier}` and `\tierids`; re-point `\testref` (`main.tex:68`); no prose touched | 0 marks | `feat(paper): port the placement-driven witness macro and retire the tier macro` — the port *adds* macro content to a `.tex`, so `feat`, not `fix` (`fix` never carries new content; if the operator reads the macro body as convention repair instead, it is `fix(paper)` — one word, asked once) | G-9, G-10 |
| **W2** | **mechanical rows** — 13 mark deletions, uniform, no reading: `719`, `748`, `919`, `946`, `1017`, `1086`, `1113`, `1117`, `1131` (L/R whose sentence already carries the claim) and `507`, `527`, `560`, `581` (imported closers, `581` with its `;` and the capitalisation of the following word) — each re-read in ±15…20 lines at edit time, before/after recorded | 13 marks | `fix(paper): drop the tier marks whose sentence already carries the claim` (+ the regenerated `docs/generated/witness-inventory.md` **in the same commit**, so `inventory:check` never sees a red intermediate) | G-1, G-3, G-4, G-9 |
| **W3** | **work rows (no author input)** — the binding reading (`OK`/`PART`/`BAD`) for the 18 P/N sites with candidates, cheapest first (`616`, `932`, `826`, `957`, `1074`, `601`, `894`, `618`, `1028`, then the contested clusters); the 3 sole-on-line sites re-measured (gain ≥2 ids or move inline); the two documented-but-uncited ids (`test_thin_shell_energy_is_the_israel_jump`, `test_page_condition_is_the_half_threshold`) entered with their pin updates | 18 bindings + 3 form rows | `fix(paper): bind the surviving marks to their tests` + `test(contract): pin the two ids the brackets add` (atomic: bracket + pin + counts in one pass) | G-1, G-4, G-5, G-6, G-7, G-8, G-9 |
| **W4** | **gate tests**: the line-regex closer audit, the two-layer spacing test, the no-`\code`-beside-a-mark grep, the anti-vacuity assertion on the mark collector | 4 tests | `test(contract): add the mark gates` | G-9 (the new tests themselves) |
| **W5** | **judgement rows** — the author's ticks of §10 applied in **one** editing pass, every changed site listed with its before/after; gloss (G1), table restructure (G2), caption (G3), prose vocabulary (G4), the `P` question (G5), the 13 wording rows | 18 gate rows | `fix(paper): apply the WIT-001 decision gates` + `docs(reports): tick the applied rows` (the gate document is rewritten, never appended) | all of §8, plus the legend-promise re-measurement |
| **W6** | only if the author rules a claim keeps a mark and no test asserts it: write the test (tolerance = the precision the prose prints), name the witness, cite it | ≤ 1 (`object_admits_no_heating_term`) | `test(<module>): assert <figure>` + `fix(paper): carry the new witness` — **one pass**, never a red suite | G-1, G-4, G-9 |

Ordering constraint from the family procedure: **W2 may not run before W5's alphabet
row (G5) is ticked for the sites it touches** — `P`'s destination decides whether the
4 imported-closer deletions are the whole disposition or the first half of a rewrite.
The mechanical rows that do not depend on G5 (the 9 L/R deletions) can run first.

---

## 10. Judgement rows — the decision gate for the author

One row per decision; `mechanical?` = No for every row below (the mechanical rows are
§9/W2 and need no tick). Options are quoted with their cost; the recommended option is
marked **★**.

| id | site(s) | before (verbatim tail) | proposed | options | mechanical? | **W5 — applied 2026-12-15** |
|---|---|---|---|---|:-:|---|
| **G1** | `138` (4 marks) | `\textbf{Tiers.} \tier{P} proved; \tier{N} numerical; \tier{L} literature; \tier{R} reading.` | **★** delete the page-1 line; gloss the alphabet at the first body mark (`:507`) in the canonical class statement (§3.1), with the `P` wording deferred to G5 · or keep a legend where it is, rewritten to `P`/`N` only | (a) move+rewrite ★ · (b) rewrite in place · (c) delete without a gloss (violates "a gloss that names fewer classes than the body prints is incomplete") | **No** | **applied (a)** — the line (and its `\medskip`) deleted; the gloss inserted at the first mark of the body, immediately before `imp:tower`: `\noindent\emph{Witnesses.} \witness{P} marks a statement whose proof is checked symbolically, by a declaration of the corpus that carries it or by a test of this suite that manipulates its symbols; \witness{N} marks a statement verified numerically.` — `P`/`N` only, no `L`/`R`, no first-page legend. The sentence a sibling wave had added to the legend line ("a `\witness{P}` mark claims a proof, in the article or in the source cited at it; it does not claim a Lean certificate, and no mark of this article carries one") was carried into the gloss rather than deleted with the line. |
| **G2** | `1175` header + `1178–1185` (15 marks) | `Criterion & What the object gives & Where; tier\\` … `; \tier{P}, \tier{L}, \tier{R}\\` | **★** header → `… & Where\\`, the cell half after `;` dropped, status stays in the prose of `ssec:proved` (`:1193–1199`) | (a) restructure as above ★ · (b) a `Witness` column carrying `P[…]`/`N[…]` — rejected by the family ruling (no marks in table cells) · (c) leave as is (a `Tier` column has no place in a formal document) | **No** | **applied (a)** — header `Criterion & What the object gives & Where\\`; all 15 status halves (`; \tier{P}, …`) dropped from the eight `Where` cells; the status still lives in the prose of `ssec:proved`. |
| **G3** | `1143` (1 mark) | `\caption{Times … separation $2~\mu$m. \tier{N}; the rates are \eqref{eq:bb} and \eqref{eq:pik}.}` | **★** mark out of the caption into the body sentence at `:1122–1123` (which already names the three tests), caption keeps its numbers and equations | (a) move to `:1122–1123` ★ · (b) drop the mark, caption unchanged · (c) keep it in the caption (contradicts the caption-mark rule) | **No** | **applied (a)** — caption now `… separation $2~\mu$m; the rates are \eqref{eq:bb} and \eqref{eq:pik}.`; in the body sentence the three `\testref`s move out of the parenthetical into `\witness[\testref{test\_rubidium…}, \testref{test\_thermal…}, \testref{test\_time\_dilation…}]{N}` placed before `(results R5 and R8)` — net zero `\testref` occurrences, so §9's counter table still holds. |
| **G4** | `662`, `667`, `668` (+ the `P` mark at `668`) | `\subsection{Tiers and reproducibility}` / `The suite applies the tiers of this article: the [S] of an identifier, a proof checked symbolically, is \tier{P} here.` / `keep the tier they have there.` | **★** retitle and rewrite to witness language; define the device once, in the words the prose reuses; resolve the undefined `[S]` | (a) rewrite the subsection ★ (its four sentences hold the device's only definition, so it is rewritten whole, never patched piecemeal) · (b) fold the definition into G1's gloss and delete the subsection (its label `ssec:repro` would need retargeting) | **No** | **applied (a)** — `\subsection{Witnesses and reproducibility}`; the `[S]` sentence replaced whole by `Each claim carries its witness mark, and the two classes of that mark are defined with its first use in the body.` (the classes are defined once, by G1's gloss); `keep the tier they have there` → `keep the class they have there`. `[S]` now appears nowhere in `main.tex`. |
| **G5** | all 30 `P` sites (22 prose + 7 table + 1 legend) | `… is \tier{P} here.` / `… orientation. \tier{P}` | the alphabet question of §4.6: **★ (a) prose** for the 7 imported statements and for any claim no test asserts; **(b) `N[…]`** only for the sites whose binding reading returns `OK`; **(c) `P[name]` + `in~\cite{CW6}`** for imported statements only | costs in §4.6; **no option is applied by grep** — (b) is gated per site by the binding reading | **No** | **applied (c) + (a) + (b) as DEC-001 §2 / HAND-001 / WIT-003 bind them** — 1 imported `COVERS` compound `P[…]~in~\cite{gonzalez26cw}` (`682`); 3 own symbolic `\witness[\testref{…}]{P}` (`806`, `948`, `1215`); 10 own numeric `\witness[\testref{…}]{N}`; 6 imported below `COVERS` and the 2 own sites with no test → prose; legend and the 7 table cells leave the alphabet. Four bare `N` marks remain (`741`, `987`, `1044`, `1116`) — the WIT-003 §10.1/§10.2 items, reported not judged. |
| **G6** | `548` (R) | `… and the reading of a level as a patch, (F8), are \tier{R}.` | **★** `… are a reading of the text.` (the mark is the predicate; deletion alone yields `… are .`) · or `… are readings.` | wording — the author's sentence | **No** | **applied** — `… (F8), are readings of the text.` (the star's wording with the predicate made plural to agree with the compound subject). |
| **G7** | `571` (L) | `\tier{P} for the identities;\n\tier{L} for the law of~\cite{Kie26}.` | **★** `\witness{P} for the identities; the law of~\cite{Kie26} is taken from the literature.` · or flatten both clauses to prose | wording | **No** | **applied** — the star's bracket superseded by DEC-001 §2 (coverage `PARTIAL` → prose); the sentence it carried kept: `The identities are proved here; the law of~\cite{Kie26} is taken from the literature.` |
| **G8** | `582` (R) | `… and the modes of matter are one mechanism is the axiom, \tier{R}.` | **★** `… is the axiom — a reading, not a result about them.` · or delete the mark (the sentence keeps its claim, loses the qualifier) | wording — the qualifier is not in the prose today | **No** | **applied verbatim** — `… are one mechanism is the axiom — a reading, not a result about them.` (the `P` of the same sentence dropped by G5's prose disposition). |
| **G9** | `840` (R) | `\S\ref{ssec:equiv}, written as an energy. That reading is \tier{R}.` | **★** `That is a reading.` · or delete | wording (predicate complement) | **No** | **applied verbatim** — `That is a reading.` |
| **G10** | `918` (L) + the `917→918` comma | `… of 't~Hooft and Mandelstam \tier{N} in~\cite{CW6},\n\tier{L} for the mechanism.` | **★** `\witness[<id>]{N} in~\cite{CW6}; the mechanism is the one of~\cite{CW6}.` — the comma becomes a semicolon **only** because the sentence has been read (§7.6 row 5) | wording + junction | **No** | **partially applied** — the junction and the `L` clause landed: `… Mandelstam \tier{N} in~\cite{gonzalez26cw}; the mechanism is the one of~\cite{gonzalez26cw}.` The `<id>` was never bound (WIT-003 §10.1, out of its (a)–(e) scope), so the `N` keeps no bracket — reported, not judged. |
| **G11** | `988` (L) | `\tier{P} at short times; \tier{L} for the form of $F_K$; \tier{N} for the simulation.` | **★** `…; the form of $F_K$ is that of~\cite{Kie26}; \witness[\testref{…}]{N} for the simulation.` · or drop the middle clause entirely | wording (the run's uniformity matters: three marks, one sentence) | **No** | **partially applied** — `\witness[\testref{test\_redundancy\_is\_floor\_of\_2t2\_over\_tau\_d2}]{N} at short times; the form of $F_K$ is that of~\cite{Kie26}; \tier{N} for the simulation.` (the `P`→`N` move is HAND-001's, WIT-003's id is the star's `…`); the trailing `N` keeps no bracket — its id was not bound (WIT-003 §10.1) — reported. |
| **G12** | `1028` (L) | `$\tfrac12e^{S_A-S_B}$. \tier{L} for the theorem; \tier{P} for the equivalence.` | **★** `… . The theorem is due to~\cite{Pag93}; \witness[<id>]{P} for the equivalence.` · or `… . The theorem is Page's; \witness[<id>]{P} for the equivalence.` | wording — the citation already sits in the proposition title (`:1022`) | **No** | **applied (first option)** — `The theorem is due to~\cite{Pag93}; \witness[\testref{test\_page\_condition\_is\_the\_half\_threshold}]{N} for the equivalence.` The star's `P` became `N` under HAND-001 (the artifact is numeric); `Pag93` is now cited twice, once in the proposition title and once here, as the star's own wording asks. |
| **G13** | `1048` (R) | `That the modes of the tower is the spins of the record model (K3, K7) is the identification of~\cite{CW6}, \tier{R}.` | **★** `… is the identification of~\cite{CW6} — a reading, not a result about them.` · or delete (grammatical, but the sentence then asserts the identification flatly) | wording — the sentence never says *reading* | **No** | **applied verbatim** — `… is the identification of~\cite{gonzalez26cw} — a reading, not a result about them.` (`CW6` is the pre-rename key; the cite id had already become `gonzalez26cw`). |
| **G14** | `1057` (R) | `… predicts none of the radiation excluded in~\cite{Don21} is \tier{R}.` | **★** `… is a reading of that object.` · or delete | wording (predicate complement) | **No** | **applied** — its predicate is the one printed, on the sentence G18 disposes of: `… is a reading of that object.` |
| **G15** | `547` (P) | `horizon~\cite{ART9}. \tier{P} for the identities and the rotation; the identification … are \tier{R}.` | follows G5 (imported statement): **★ (a)** prose — `horizon~\cite{ART9}. For the identities and the rotation; …` · **(c)** `\witness[CW6 name]{P}~in~\cite{CW6} for the identities and the rotation; …` | verbless clause when the mark is deleted → wording either way | **No** | **applied (a)** — `horizon~\cite{gonzalez26ds}. For the identities and the rotation; …` (coverage `PARTIAL` → prose; the `R` half by G6). |
| **G16** | `570` (P) | `… leaves the deviation $\tfrac12=\mu$. \tier{P} for the identities;` | same as G15 — **★** prose or external `P` | wording | **No** | **applied (prose)** — coverage `PARTIAL`, so the star's external `P` is out: `… leaves the deviation $\tfrac12=\mu$. The identities are proved here; the law of~\cite{Kie26} is taken from the literature.` (with G7). |
| **G17** | `601` (P) | `… (result D7). \tier{P} for the bound, the warp and the agreement\nin four dimensions.` | **★** `\witness[\testref{test\_patch\_and\_throat\_constants\_agree\_only\_in\_four\_dimensions}]{P} for the bound, the warp and the agreement in four dimensions.` (the id exists and is already cited at `:1116`) — *subject to G5's class decision*, else prose with the same fragment repaired | wording + class | **No** | **applied (prose)** — the star's bracket superseded by DEC-001 §2 (coverage `PARTIAL`, WIT-003 §10.7): `… (result D7). The bound, the warp and the agreement in four dimensions are proved here.` |
| **G18** | `1056` (P) | `$\delta S=0$~\cite{ART9}. None of these admits a term of heating \tier{P}; that the object … is \tier{R}.` | **★** prose for both marks (`None of these admits a term of heating; that the object … is a reading.`) — the suite itself records that no test exists for the no-heating term (`tests/test_bridge_clocks.py:32`) · or W6 writes `object_admits_no_heating_term` first | wording; the row becomes work only if the author asks for the mark | **No** | **applied** — both marks gone: `None of these admits a term of heating; that the object therefore predicts none of the radiation excluded in~\cite{Don21} is a reading of that object.` (the star's sentence with G14's predicate; `ART9` is the pre-rename key, the cite is `gonzalez26ds` today). |

**Coverage check:** the 18 rows cover **34 marks** (4 legend + 15 table + 1 caption +
1 gloss + 9 L/R wording + 4 P wording) plus, through G5, all 30 `P` sites; the
**13 mechanical** marks are §9/W2; the **18 remaining** prose marks (13 `P` + 5 `N`) are
W3 work rows whose *class* is answered once by G5. 13 + 34 + 18 = 65.

---

## 11. Counts summary (the brief's two explicit asks)

**Per class:** `P` 30 · `N` 11 · `L` 7 · `R` 17 — **65**.
**Per zone:** legend 4 · prose 45 · caption 1 · criterion table 15.
**Per pattern:** P1 4 · P2 15 · P3 1 · P4 17 · P5 3 · P6 15 · P7 8 · P8 2 — **65**.
**Per disposition:** mechanical **13** · judgement (gate) rows **18 rows / 34 marks** ·
work (binding, form, tests) **18 marks** · structural word sites **3** (`662`, `667`,
`668`) outside the mark census.
**L/R specifically:** 24 marks = 9 mechanical prose drops + 9 judgement prose rows +
6 structural (legend 2, table 4); **0 become a P/N witness**; **8 of the 18 prose sites
have an adjacent `\cite`** (3 of them droppable as they stand, 5 still needing wording).

---

## 12. Lagunas — what this report leaves open

1. **The index row is owed.** `docs/reports/README.md` indexes every report of this
   repository; this deliverable was scoped to a single write, so the row
   (`WIT-001 | Tiers → witness migration map | report only | 2026-12-15 | …`) is added
   by W0's follow-up, not here.
2. **No binding verdicts.** `OK`/`PART`/`BAD` for the 18 candidate sites is W3's reading
   pass; a mark that names a test of a different quantity is worse than no mark, and
   this map deliberately does not guess which of the contested clusters owns which id.
3. **`d` and `r` are source measurements.** LaTeX reflows: the rendered form of every
   changed site is re-measured in the PDF before the wave closes (the uniformity rule
   measures the **source** form; punctuation and spacing are verified in the **render**).
4. **The `Tier`-column counter is blind to this manuscript** (§6.2) — extending
   `witness-inventory.ts:268` to `.tex` headers is a pipeline change, hence a spec, not
   a report row; not done here.
5. **`601`'s window bleeds** into the following paragraph (it picks up `616`'s tests);
   its real owner comes from the suite docstring (`tests/test_throat_bulk.py:30–31`),
   which is the evidence this map uses, not the window.
6. **Line numbers are a snapshot** of this working tree; per the reports convention this
   file is never edited to follow the manuscript — a later state is a later report.

---

## Related documents

- `docs/witness-contract.md` §6.9–§6.12 — the alphabet, the quantified inline/own-line
  criterion and the own-line form this map applies (§7.1).
- `docs/citations.md` §8 — the generic rule; `§8.5` holds the placement heuristic alone.
- `docs/generated/witness-inventory.md` — the machine census the wave regenerates.
- `docs/reports/README.md` — reports convention, naming and the index this report joins.
- `references/witness-system.md` / `references/witness-marks.md` /
  `references/decision-gates.md` (family skill) — the procedure this report is step 1 of.
- `02-odd-zeta/docs/reports/20261122_FTI-001_tier_uses_migration_map.md` — the sibling
  map whose structure this one follows.
