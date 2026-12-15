# Conversion of the delivered `article` manuscript to the family's `amsart` and biblatex shape

| Field | Value |
|---|---|
| **id** | `MRG-001` |
| **title** | Plan for the class and bibliography conversion of `main.tex` |
| **status** | plan — nothing applied |
| **date** | 2026-12-14 |
| **version** | 1.0 |

The plan is written before `main.tex` is converted: the wave is judged
against the zones below. The received file has no last integration
commit of its own, so the diff degenerates to *delivered → family
target* and is stated as such.

## Target

`main.tex` of `08-sp-clock` in the family's amsart shape, every citation
coming out of `citation.csl.json`, `pnpm run build` and
`pnpm run validate` exit 0.

## Order of operations

1. **Class and packages.** `\pdfoutput=1`,
   `\documentclass[11pt,reqno]{amsart}` in place of `article`; keep the
   author's `inputenc`/`fontenc`, `geometry` margin and package set;
   add `\DeclareUnicodeCharacter{2212}{-}` (biber passes a title's
   superscript minus as U+2212) and add what the family carries and the
   manuscript lacks (`graphicx`, `xcolor`, `mathtools`, `hyphenat[htt]`);
   `hyperref` with `colorlinks`.
2. **biblatex contract.** The family line verbatim —
   `\usepackage[backend=biber,style=numeric,sorting=nyt,giveninits=true,doi=true,url=true,isbn=false]{biblatex}`
   — plus `\addbibresource{src/bibliography.bib}` and the
   `\AtEveryBibitem` URL clearance, after the citation wave has made
   `citation.csl.json` exist (the sync generates the `.bib`).
3. **Title and date.** Short title for the running head; `\large`
   dropped; no `\thanks` DOI until the first deposit mints one.
   `\renewcommand{\datename}{\textbf{Received:}}` so the page-1 footnote
   reads `Received: December 14, 2026; Last modified: \builddate;
   Version: \texttt{v0.1.0}` — the selfcite version markers and the
   token's `\texttt{…}` stay exactly as committed.
4. **Byline.** One `\author[…]` + `\address` (+ `\email`) per author in
   the MANUSCRIPT's own order (J. A. González García, L. M. García
   Ordóñez, V. M. González García, I. M. Dressler Pérez); the delivered
   manuscript declares no addresses, so the canonical family address
   blocks are added from the siblings' roster and reported as an
   addition. Addresses print at the END of the document (amsart's
   `\enddoc@text`) — the family convention, not moved to page 1.
5. **Abstract and keywords before `\maketitle`** (amsart requires it);
   the local `\keywords` macro is retired, amsart providing the command,
   and `metadata.keywordsPrinted` keeps its body (the printed bytes do
   not move, so `keywords-parity` keeps passing against amsart's own
   `\keywords`).
6. **Bibliography.** Delete the `thebibliography` block (49
   `\bibitem`) and put `\printbibliography` in its place — the step that
   makes the port compliant.
7. **Gates.** `pnpm run build` exit 0; no `Float too large`; page 1
   starts with the title; the last page lists every `\email` exactly
   once; `grep -c '\\entry{' build/main.bbl` equals the 49 records;
   `grep -c 'Citation .* undefined' build/main.log` is 0; a second build
   leaves `git status --porcelain` empty; `pnpm run validate` exit 0.

## Zones the conversion must NOT touch

- Any sentence of the body, any displayed equation, any proposition,
  proof, imported statement or remark: the conversion is frontmatter,
  preamble and bibliography only.
- The 65 `\tier` marks and the witness layer (none is retyped; the
  family's mark macros are introduced only if a later wave asks for
  them).
- The cited keys: renaming a `\cite` key is a manuscript-wide change
  and is out of scope here.
- The numbers of `docs/counts.md` beyond the counters the conversion
  itself moves (section counts change with the class; the regions table
  stays as measured and is regenerated, never hand-edited).

## Defects already known from the siblings' conversions

- A stray period above the title: `\keywords{...}.` typesets the period
  where it stands — amsart prints its own heading, so the line ends at
  `}`.
- Missing author emails → bare address blocks on the last page; verify
  with `pdftotext -f <last> -l <last>`.
- `Misplaced alignment &`-class failures come from the `longtable`
  preamble surviving the class change with the wrong column spec — the
  two longtables (notation, criteria) are checked in the first render.
