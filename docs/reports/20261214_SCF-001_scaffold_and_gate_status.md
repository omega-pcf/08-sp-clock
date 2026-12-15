# Scaffold of 08-sp-clock: donor, method, layout and gate status

| Field | Value |
|---|---|
| **id** | `SCF-001` |
| **title** | Scaffold of 08-sp-clock: donor, method, layout and gate status |
| **status** | applied |
| **date** | 2026-12-14 |
| **version** | 1.0 |

Scope: this repository from its first commit through the scaffold, the
identity and the received sources. No remote is configured: nothing was
pushed, no tag and no release exist, and the repository has no Zenodo
record.

## Provenance of the received material

Five files delivered by the operator, committed byte for byte under
their delivery names (the commit `chore: add manuscript sources as received`):

| File | bytes | mtime (CST) | sha256 |
|---|---|---|---|
| `penrose_clock_level.tex` | 99959 | 2026-12-14 20:10:45 | `48fc97524cbf39f304b9d0e12853816bb8a966f4962ed70c529a8b0f4aa80a53` |
| `penrose_torre_demostraciones.py` | 46611 | 2026-12-14 20:15:45 | `a10bc232637b215d207cda4fc583c40825bb7b8fda34c01a907040b59438e417` |
| `puente_twistor.py` | 3427 | 2026-12-14 20:10:47 | `0039c8c2f13f77ba39c341382ef8565e39af5cef416b24e9ece84133e64b8004` |
| `handoff_newton_dS.py` | 5354 | 2026-12-14 20:10:48 | `2ebbfe4e35862a38713781d488016f7001d9e75bb3e75394121759a65df66338` |
| `Handoff — Twistores, holografía y la quinta dirección.md` | 17319 | 2026-12-14 20:10:42 | `d276969bf649c965aea1747f0c61c11df3e4e7a175e0908d783656ded61750f4` |

The round is not otherwise kept in the tree: there is no `rounds/`
directory, and the two commits above are its version handle.

## Decisions

| Question | Decision | Evidence |
|---|---|---|
| Scaffold method | `git clone --depth 1` of the donor's local checkout over `file://` transport, remote removed immediately, boundary commit reworded to the import message and `.git/shallow` rewritten to the new root | the operator's order: a shallow copy without the donor's history. The repository is shallow (`rev-parse --is-shallow-repository` → `true`), one commit deep, `git remote -v` empty, `git fsck --no-dangling` clean. **Converted before the first publish:** the boundary was rewritten into the parentless root `5c43fbb` carrying the same snapshot, identity and dates, and the eighteen commits above it were replayed with `--committer-date-is-author-date`; `git rev-parse --is-shallow-repository` now answers `false`, `git fsck --no-dangling` is clean, and the content epoch of the render did not move — a rebuild reproduces `build/document-v0.1.0.pdf` byte for byte. The rewrite changed every commit SHA of this repository, so the citations above point at commit MESSAGES, which survive it; the donor's SHA is untouched because it still exists in the donor (`references/first-round-scaffold.md` §6). |
| Donor | `06-law-instrument` at `1a0d0bb549c30cedab46c07f12252c02ee6a11bb` (its `main` tip, 2026-12-13) | shape match: no Lean project, an empty figure registry, and a Python suite that the delivered scripts will need — the two things `07-rep-wh` lacks in the opposite direction (three figure assets, no suite). The pinned shell is byte-identical between the two candidates (sha256 of `.latexmkrc`, `.npmrc`, `.nvmrc`, `.python-version`, `.chktexrc`, `.release-it.ts`, `tsconfig.json` equal; `scripts/shared-files.json` equal, 50 entries), so the donor choice costs nothing family-wide. |
| Carried over | build pipeline, tooling, generic `docs/`, `LICENSE`, `.gitignore`, `uv.lock`, and `pnpm-lock.yaml` | `pnpm-lock.yaml` is gitignored, so it was copied from the donor instead of resolved from the network (`references/first-round-scaffold.md` §4); `pnpm install --frozen-lockfile` succeeded against it. |
| Left behind | the donor's manuscript, `citation.csl.json`, `src/bibliography.bib`, `.zenodo.json`, `CHANGELOG.md`, `checksums.txt`, `build/`, its test suite, `docs/counts.md`, `docs/generated/witness-inventory.md` and its 15 reports (the report index is emptied) | 78 deletions in `chore(scaffold): take the pipeline shell from 06-law-instrument by shallow clone`, mirroring the scaffold of `07-rep-wh`. |
| Repository name | `08-sp-clock` (local folder, `package.json`, `CITATION.cff`, `pyproject.toml`, repository URL) | the operator's proposal, accepted: the family numbering continues and the slug follows the terse family style (`kkgt`, `rep-wh`). |
| Round placement | the five files are committed as received and stay under their delivery names; the move to `main.tex` and the `article` → `amsart` + biblatex conversion are the merge wave | the operator's order: review the merge in detail after the transfer. The layout move, the page-1 date line and the `\keywords` macro are what close the frontmatter gates below. |
| Byline | `CITATION.cff` and `package.json` `metadata.authors` carry the four authors in the MANUSCRIPT's own order: J. A. González García, L. M. García Ordóñez, V. M. González García, I. M. Dressler Pérez | roster rule: author sets and ordering differ per paper and are correct as they stand; never normalise a byline across siblings. The data (names, ORCIDs, affiliations) is the family's, taken from a sibling verbatim. |
| Python suite | deferred to the verification wave: `verify:py` and `test` are out of `package.json`, the pytest group and its configuration out of `pyproject.toml`, `uv.lock` re-locked after the identity change | the family contract gives `verify:py` only where a suite exists. The delivered scripts were executed at the scaffold (below) but are not yet tests; `sympy` is an owed dependency (the scripts import it, the project does not declare it). |
| Figures | none: 0 `figure` environments, 0 `\includegraphics`, empty generator registry | census below; `generate:figures` exits 0 with nothing to write. |
| Citations | the delivered `thebibliography` (49 `\bibitem`) is kept for this pass; the migration of every record into `citation.csl.json` and the swap to `\printbibliography` are owed work, recorded here and re-surfaced until they land | the family rule: a port is compliant only when every citation comes out of the records and propagates through the chain. `build` and `pnpm run metadata` stay fatal (`Missing source: citation.csl.json`) until that wave. |
| Family text that names a count | the manifest table row of `docs/witness-contract.md` says `scripts/shared-files.json` is "pinned in all seven repositories"; eight repositories exist from this scaffold | that document is a PINNED family file: editing it here breaks `manifest:check`, so the wording change is family-wide work (port + manifest refresh in every repository), not a local edit. |

## The delivered manuscript, measured

Measured on `penrose_clock_level.tex` as received:

| Property | Value |
|---|---|
| Class | `article` (11pt) |
| Sections / subsections | 6 / 26 |
| `\label` anchors | 92 |
| Displayed equations (`equation`) | 44 |
| Inline math spans | 763 |
| Propositions / imported statements / proofs | 11 / 7 / 11 |
| Tables | 1 `table` + 2 `longtable` |
| Figure environments / `\includegraphics` | 0 / 0 |
| Bibliography | 1 `thebibliography`, 49 `\bibitem`, 131 `\cite` in all forms, 49 distinct cited keys |
| Cited key without an entry / entry never cited | 0 / 0 |
| Witness marks / `\testref` | 65 `\tier` / 0 |
| Bytes | 99959 |

## The delivered scripts, executed at the scaffold

Run in the repository's own environment (`uv sync`), `sympy` supplied
ephemerally with `uv run --with sympy` because the project does not
declare it yet:

| Script | Result |
|---|---|
| `puente_twistor.py` | T1–T10 all OK; level step 1.039 (celestial sphere) vs 4.1562 (planar cut), regulator log φ = 0.481212 — the run reproduces the output recorded in the handoff note |
| `handoff_newton_dS.py` | 10 of 10 verified (H1–H10) |
| `penrose_torre_demostraciones.py` | exit 0, 36 s: 70 results — 67 verified, 3 registered (reading/literature), 0 failures |

These runs are scaffold evidence only: the suite wave folds the checks
into `tests/` (assertions on values, never printed stdout) and drops the
scripts as importable modules.

## Gate status

Run at the end of the scaffold on a clean tree:

| Gate | Result |
|---|---|
| `pnpm run type-check` | exit 0 |
| `pnpm run test:build` | 33 of 34 pass; red on `the printed keywords match their package.json declaration` — it reads `\keywords{…}` in `main.tex`, which the delivered manuscript does not have yet (frontmatter of the merge wave) |
| `pnpm run manifest:check` | red — two documented exclusions are absent from this tree: `.zenodo.json` and `docs/generated/witness-inventory.md`. Both are generated artifacts (the first by the citation sync, the second by `pnpm run witness:inventory` over `main.tex`), so both return with the citation/layout wave |
| `pnpm run selfcitations:check`, `parity`, `counts:check`, `inventory:check` | red — each reads `main.tex`, not yet at its build path |
| `pnpm run csl:check` | skip — no `citation.csl.json` yet (the validator's explicit skip, not a failure) |
| `pnpm run build`, `pnpm run metadata` | fatal, expected: `[Fatal] Sync failed: Missing source: citation.csl.json` |
| `pnpm run validate` | red through `manifest:check`; the citation wave is what closes it |

This is the state a first scaffold leaves on purpose
(`references/first-round-scaffold.md` §8), with one addition over the
documented list: the missing generated artifacts also hold
`manifest:check`, because the manifest documents their absence as an
exclusion that expects them present.

## Open, in order

1. **Layout and frontmatter** — move the manuscript to `main.tex`
   (`git mv`), the family page-1 date line (`Received` / `Last
   modified: \builddate` / `Version: v0.1.0` between the selfcite
   markers), the `\keywords` macro with the delivered line's bytes, and
   the rendered README self-citation regions (`pnpm run selfcitations`).
   Closes `selfcitations:check`, `parity`, `counts:check`,
   `inventory:check`, `keywords-parity`.
2. **Citations** — 49 records authored by hand, one per `\bibitem`,
   every DOI verified against its register, three passes per wave; then
   `\printbibliography` replaces the `thebibliography` block (the
   compliance step), and the sync regenerates `CITATION.cff`,
   `.zenodo.json` and `src/bibliography.bib`. Closes `build`,
   `csl:check`, `metadata` and the two exclusions of `manifest:check`.
3. **Class conversion** — `article` → `amsart` + biblatex, byline blocks
   with addresses, the conversion plan written before `main.tex` is
   touched (the family's `MRG-001` pattern).
4. **Verification suite** — port the 70 + 10 + 10 results into `tests/`
   with anchors parsed from the manuscript, add `sympy` and the pytest
   group, wire `verify:py` back into `package.json`.
5. **Publishing** — local only for now: the boundary-to-root rewrite
   precedes the first push; tags, `pnpm run release` and any deposit are
   separately ordered.
