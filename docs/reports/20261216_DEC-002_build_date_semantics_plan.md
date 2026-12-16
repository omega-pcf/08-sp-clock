# Build date semantics: who owns `date-released` / `publication_date`

| Field | Value |
|---|---|
| **id** | `DEC-002` |
| **title** | Plan for the ownership of `date-released` and `.zenodo.json` `publication_date` |
| **status** | plan — nothing applied (no code, config or doc change anywhere else) |
| **date** | 2026-12-16 |
| **version** | 1.0 |

**Trigger.** The renders of 2026-12-16 (`0903064`, `612fe26`) rewrote
`CITATION.cff` `date-released` and `.zenodo.json` `publication_date` from
`2026-12-15` to `2026-12-16` in the working tree; the orchestrator reverted
both files before committing (`612fe26` commit message: *"the render day does
not move date-released, so CITATION.cff and .zenodo.json keep the publication
date of the released record and were reverted after the build"*). The
released Zenodo records are stamped `2026-12-15`: record
[25225158](https://zenodo.org/api/records/25225158) (v0.2.0) and
[25255534](https://zenodo.org/api/records/25255534) (v0.3.0), both
`publication_date: 2026-12-15`, `resource_type: publication/preprint`,
`version` 0.2.0 / 0.3.0, concept DOI `10.5281/zenodo.25225157` — verified
against `https://zenodo.org/api/records/<id>` on 2026-12-16. Under the code
as it stands, the revert is a manual, untested procedure: the next render
moves the date again.

---

## Part 1 — The writers (code map)

### 1.1 The single source of the value

| What | Where | Value |
|---|---|---|
| Zone pin | `scripts/tasks/citation.ts:47` — `process.env.TZ = 'CST6'` | fixed offset, never UTC (comment `citation.ts:36-46`: a sync after 18:00 CST used to write the *next* day) |
| Value computation | `scripts/tasks/citation.ts:50-54` — `todayInProjectZone()` | **wall clock today** in the project zone |
| Into the IR | `scripts/tasks/citation.ts:408` — `dateReleased: todayInProjectZone()` inside `assemble()` | today, on every call |
| Into the CFF | `scripts/tasks/citation.ts:441` — `'date-released': ir.dateReleased` in `writeCff`, written at `citation.ts:452`, validated against `scripts/schemas/cff-schema.json` at `:453` | today |
| Into `.zenodo.json` | `scripts/tasks/citation.ts:519` — `publication_date: ir.dateReleased` in `writeZenodo`, written at `citation.ts:578`, validated against `scripts/schemas/zenodo-schema.json` at `:579` | today (same value as the CFF) |

`writeCff`'s own comment admits the consequence: *"Key order matches the
historical hand-authored file so a regeneration is byte-stable **modulo the
date fields**"* (`citation.ts:429-431`).

### 1.2 Entry points — WHEN each writes, and ordinary build vs release

| Entry point | When it runs | Effect on `date-released` / `publication_date` |
|---|---|---|
| `scripts/build.ts:48` — `syncCitationMetadata(config.version)` | **every** `pnpm run build`, i.e. every ordinary render and also the release render (`.release-it.ts:56`, `after:bump`: `pnpm exec tsx scripts/build.ts ${version}`) | rewrites both files to **today**. Ordinary build: date moves, diff appears, someone must revert or commit it (this is the 2026-12-16 event; the same happened at `bc8ab9f` 2026-12-15, a plain re-render that moved `2026-12-14` → `2026-12-15`). Release: `scripts/release.ts:40-61` pins `SOURCE_DATE_EPOCH`/`GIT_*_DATE` to `now`, but `citation.ts` **does not read that epoch** — it reads the wall clock; on a same-day release the two coincide by luck of `release.ts` running the render immediately, so the released record's date equals the release day. |
| `scripts/metadata.ts:21` — `syncCitationMetadata(pkg.version)` | `pnpm run metadata` (the CI/deposit entry, `docs/citations.md:56`; the family skill's step 1 after a concept DOI arrives) | rewrites both files to **today**. Its header claims *"a payload produced here is byte-identical to the one a release commits"* (`metadata.ts:9-11`) — true only if run on the release's calendar day. |
| `scripts/release.ts:58-60` | `pnpm run release` / `release:dry-run` | sets `SOURCE_DATE_EPOCH`, `GIT_AUTHOR_DATE`, `GIT_COMMITTER_DATE` only (`release.ts:3-23`). **No date-released write of its own** — the CFF/Zenodo date is a side effect of the `after:bump` build. |
| `scripts/tasks/compile.ts:144,151,160` + `scripts/utils/builddate.ts:43-53` | inside every render | writes `build/builddate.tex` (`\def\builddate{Month D, YYYY}`) **from the epoch**, passed to latexmk as `SOURCE_DATE_EPOCH` and `TZ=CST6` (`compile.ts:160,169`). This is the page-1 date. |
| `scripts/utils/git.ts:210-224` — `getSourceEpoch()` | every render | precedence: explicit `SOURCE_DATE_EPOCH` → last commit touching the sources (`git.ts:190-199`) → content-digest window (`git.ts:217-223`). Feeds the PDF and `\builddate` **only** — never the CFF/Zenodo date. |
| `scripts/deposit/index.ts:292` — `assembleReleaseMetadata(pkg.version)` | `pnpm run deposit` | does not write the committed files, but every non-Zenodo payload (figshare/dataverse) renders from an IR whose `dateReleased` is **the day the deposit command runs** (`citation.ts:408`). |

### 1.3 The readers and gates

- `scripts/tasks/selfcitations.ts:136-140` — reads `CITATION.cff`
  `date-released`, requires `YYYY-MM-DD`, takes the **year** (`:161`) into the
  README citation's `(year)` and bibtex `year` (`:220`, `:227`). A day-only
  change is invisible to it; a year change makes `selfcitations:check` fail
  until the regions are regenerated.
- `scripts/tests/identity-parity.test.ts:13-17` — **explicitly excludes**
  `date-released` / `version` from the gate: *"stamped by the build and the
  release bump, not projections of a hand-edited value"*. So no test detects
  the 12-16 drift; only the human revert did.
- `scripts/tasks/parity.ts` — no date assertions (only script wiring).
- Nothing else reads the date; the page-1 footnote never touches it
  (`docs/architecture.md:72`, `build/builddate.tex`).

### 1.4 What git history shows

`git log -- CITATION.cff`: `2026-12-09` (scaffold `5c43fbb`, donor value) →
`2026-12-14` (`18c30f8`, an ordinary pipeline commit) → `2026-12-15`
(`bc8ab9f`, an ordinary re-render, then the releases `f14115c` v0.2.0 and
`cd7f047` v0.3.0, both same day) → the 2026-12-16 renders, reverted.
**Ordinary builds have moved the date three times; only two of the four moves
were releases.**

---

## Part 2 — What the docs say, and where they disagree

| # | Source | Statement | Verdict against the code |
|---|---|---|---|
| D1 | `docs/architecture.md:103` | "`CITATION.cff` date-released (via **build.ts**)" | true — the build writes it every run |
| D2 | `docs/architecture.md:129` (row 6 *Dates*) | source of truth = "**the content of the render's sources** (`scripts/utils/git.ts`)"; generator column lists `git.ts → SOURCE_DATE_EPOCH`, `compile.ts` builddate **and** `citation.ts … todayInProjectZone()`; derived = `CITATION.cff date-released`, `.zenodo.json publication_date`, `\builddate` | **false as written**: the CFF/Zenodo date comes from the wall clock (`citation.ts:408,50-54`), not from the content epoch. Row 6 conflates two different derivations in one row. |
| D3 | `docs/build-pipeline.md:28` | "version, **release date** \| owner: **the release** (`release-it` bumper + `syncCitationMetadata(version)`)" | **disagrees with D1**: says the release owns the date; code writes it on every build. Also `syncCitationMetadata` is not part of the bumper — it is `build.ts:48`. |
| D4 | `docs/build-pipeline.md:13-14` | "Sources are never written by the build … **everything the build writes is reproducible from them**" | **false**: `date-released`/`publication_date` are reproducible from the run time, not from `package.json`/`citation.csl.json`. |
| D5 | `docs/build-pipeline.md:41` (derived table) | `CITATION.cff` ← `package.json` + `citation.csl.json` | incomplete — the date in it comes from neither raw file. |
| D6 | `docs/citations.md:56-58` §2 step 2 | `syncCitationMetadata` … "updates `CITATION.cff` and `.zenodo.json`" on every build | agrees with D1, disagrees with D3. |
| D7 | `docs/usage.md:183-191` §Versioning | sync chain: bumper writes `version`, `citation.ts` regenerates `.zenodo.json` | silent on who owns the date; a reader inherits D3's implication. |
| D8 | `docs/usage.md:233-242` §Release | one timestamp handed to `SOURCE_DATE_EPOCH`, `GIT_AUTHOR_DATE`, `GIT_COMMITTER_DATE` | silent on `date-released`; the "single timestamp for the three places that must agree" doctrine (`release.ts:3-10`) **does not cover the CFF/Zenodo date**, though nothing says so. |
| D9 | `docs/usage.md:210-216` | footnote template printed with `\textbf{Last modified:} \today` | stale vs `docs/architecture.md:72` ("`\today` is never rendered"); the render uses `\builddate`. Cosmetic, but it is the same "which date?" confusion one level down. |
| D10 | `docs/architecture.md:72` | "a tree rendered two days apart is byte-identical (`scripts/tests/build-date.test.ts`)" | true for the **PDF only**; `CITATION.cff`/`.zenodo.json` are not — the same render day that satisfies the PDF test rewrites them. |
| D11 | `scripts/tests/identity-parity.test.ts:13-17` | `date-released` excluded from parity, "stamped by the build and the release bump" | agrees with D3's wording, contradicts nothing but documents the gate gap. |
| D12 | Family skill `references/zenodo-doi-pipeline.md:161-165` | "prove survival with `sha256sum CITATION.cff` across two builds" | **fails across a day boundary** under current code: the second build rewrites the date. The skill's own reproducibility proof is unsatisfiable after midnight. |
| D13 | `scripts/metadata.ts:9-11` | metadata run is "byte-identical to the one a release commits" | only same-day true (see 1.2). |
| D14 | `CITATION.cff` itself | no comments — fully generated (`citation.ts:426-433`: "never read back as an input, never hand-edited") | the file cannot explain its own date; only `citation.ts:36-46` documents the zone pinning. |

**Summary of the disagreement:** three different owners are claimed —
*the build* (`architecture.md:103`), *the content epoch* (`architecture.md:129`),
*the release* (`build-pipeline.md:28`) — while the code has a fourth: *the
wall clock of whatever command runs*. `build-pipeline.md:28` is the only one
that matches the intended doctrine; nothing enforces it.

---

## Part 3 — Authoritative external research

### (a) CFF spec on `date-released`

Source: *Guide to Citation File Format schema version 1.2.0*, Druskat,
Spaaks, Chue Hong, Haines, Baker, Bliven, Willighagen, Pérez-Suárez,
Konovalov (2021-12-13), the official schema guide —
https://elib.dlr.de/147385/1/schema-guide.pdf

> **date-released** — *required: false* — "The date the software or data set
> has been released. Format is 4-digit year, 2-digit month, 2-digit day of
> month, separated by dashes."

> **definitions.date** — "A date. Format is 4-digit year, followed by
> 2-digit month, followed by 2-digit day of month, and separated by dashes.
> Note to tool implementers: it is necessary to cast YAML date objects to
> string objects when validating against the schema."

Consequences: (1) `date-released` is the **release** date of *that version*
of the work — not "last modified", not "build date"; (2) it is optional, so
a converter/sanitizer never needs it; (3) it is the field GitHub's citation
prompt turns into the citation **year** (see (b)), and the field the family's
`selfcitations.ts:136-161` likewise reduces to a year. Our generator's
choice to stamp "today" therefore sets the citation year of the *repository's
own* suggested citation to whatever day a build ran.

### (b) The CFF `type` field — `software` vs `article` vs `dataset`, and the gotchas

Spec (same guide, https://elib.dlr.de/147385/1/schema-guide.pdf):

> **type** — "type: enum (software or dataset) — default: software —
> required: false — description: The type of the work that is being
> described by this CITATION.cff file."

So **the root of a CFF 1.2 file cannot be `article` or `preprint`** — only
`software` or `dataset`. Our vendored schema agrees:
`scripts/schemas/cff-schema.json` → `properties.type.enum: ["dataset",
"software"]`, `default: "software"`; and the generator documents exactly this
at `scripts/tasks/citation.ts:56-65` (*"the CFF 1.2 root enum admits only
`software` and `dataset` … so `type: preprint` is not expressable — the
work's preprint identity travels in `.zenodo.json` via `metadata.resourceType`
instead (SPEC-006 §10.1 records the schema-forced divergence)"*).

The semi-documented gotchas, from GitHub's own documentation
(https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files):

> "Note the example above produces a *software* citation (that is, `@software`
> type in BibTeX rather than `@article`)."

> "**Citing something other than software** — If you would prefer the GitHub
> citation information to link to another resource such as a research
> article, then you can use the `preferred-citation` override in CFF…"

> "If your repository contains a dataset, you can set `type: dataset` at the
> top level of your `CITATION.cff` file to produce a data citation string
> output."

> "GitHub uses a Ruby library … to parse the `CITATION.cff` files" (APA and
> BibTeX only).

So a repository whose work is a **preprint** but whose root `type` is
`software` (forced by the spec) will, on GitHub, be offered a
`[Computer software]` / `@software` citation unless a `preferred-citation`
block is added — and Zenodo's own help says its CFF support is a *subset*
(see (c)). That is the "known gotcha in the CFF as `software`": **it is
schema-forced at the root, it silently shapes every downstream citation
rendering, and the escape hatch (`preferred-citation`) is documented only on
GitHub's page, not in the schema.** Our repository currently carries no
`preferred-citation` (the generated `CITATION.cff` has none — `writeCff`
emits no such key, `citation.ts:435-450`).

### (c) Zenodo deposit requirements, resource types, and the GitHub integration

**Deposit metadata (authoritative, https://developers.zenodo.org/ — "Deposit
metadata", Required section):**

> `upload_type` — **Required**. Controlled vocabulary: publication, poster,
> presentation, dataset, image, video, software, lesson, physicalobject, other.

> `publication_type` — "**Yes, if `upload_type` is 'publication'**."

> `publication_date` — "Date of publication in ISO8601 format (`YYYY-MM-DD`).
> **Defaults to current date.**"

> Errors: `400` with `{"message": "Validation error", "errors": [{"field":
> "metadata.access_right", "message": "Not a valid choice"}, …]}`.

This is the mechanism behind the operator's second lead: **Zenodo rejects
depositions whose characteristics are inconsistent** — a `publication` without
a `publication_type` (or with one while `upload_type` is `software`) fails
validation instead of depositing. The family hit exactly this:
`scripts/tasks/citation.ts:74-78` records that *"the family flip-flopped the
Zenodo type in three same-day commits on 2026-07-28/29 (`upload_type:
software` → invalid `publication_type` → `publication/preprint`) because the
pairing lived unvalidated in code"* — hence the now-enforced two-file map
`ZENODO_RESOURCE_TYPES` (`citation.ts:80-88`, only
`preprint → {upload_type: publication, publication_type: preprint}`) and the
local `scripts/schemas/zenodo-schema.json` gate.

**GitHub–Zenodo integration behaviour:**

- https://help.zenodo.org/docs/github/describe-software/ (live 404, Wayback
  snapshot 2026-11-15, `web.archive.org/web/20261115130559/…`):
  > "**Important:** If both files are present in your repository, **only** the
  > `.zenodo.json` metadata will be used for the GitHub release archiving. The
  > `CITATION.cff` metadata will be ignored by Zenodo."
- https://help.zenodo.org/docs/github/describe-software/citation-file/
  (snapshot 2026-08-18):
  > "Currently Zenodo implements a **subset** of the `CITATION.cff` schema"
  — the all-fields example contains `cff-version, title, version, license,
  type: software, abstract, message, authors, keywords` and **no
  `date-released`, no `doi`, no `repository-code`**.
  > "If your repository also contains a `.zenodo.json` file, Zenodo will only
  > use the `.zenodo.json` metadata and ignore the `CITATION.cff` entirely."
  > "A `CITATION.cff` can be validated using tools such as cff-convert. Even
  > though this is not maintained by Zenodo, we use it to validate our users'
  > files…"
- https://help.zenodo.org/docs/github/describe-software/zenodo-json/
  (snapshot 2026-07-30): `.zenodo.json` exists precisely because
  `CITATION.cff` cannot carry Zenodo-specific metadata; its example record
  uses `"upload_type": "software"` (a *software* record — no
  `publication_type`, hence no preprint subtype).
- https://support.zenodo.org/help/en-gb/24-github-gitlab-integration/73-can-i-pre-reserved-a-doi-before-a-github-gitlab-release:
  > "It is not possible to pre-reserve DOIs before using GitHub or GitLab
  > integration with Zenodo." (matches the family skill,
  > `zenodo-doi-pipeline.md:10-15`.)

**Does the integration require `type: software`?** No — but the mapping is
one-way: a **CFF-only** repository can only ever be described by
`type: software|dataset`, and Zenodo's CFF subset does not read a resource
type at all, so the record lands as the integration's default software-style
record; expressing **`publication/preprint` requires `.zenodo.json`** with
the `upload_type`/`publication_type` pairing. Our repository carries both
files, so the operative path is `.zenodo.json` only, and the operative date
is `.zenodo.json` `publication_date` — which the build fills with the same
`dateReleased` as the CFF (`citation.ts:519` vs `:441`).

**What the integration does with `publication_date`:** it is the record's
frozen publication date at the tag (our records: both `2026-12-15`,
verified 2026-12-16 via `https://zenodo.org/api/records/25225158` and
`/25255534`). Because Zenodo reads `.zenodo.json` **from the tag**
(`docs/architecture.md:107`), a post-release render that rewrites the
working copy cannot change the published record — it can only make the
repository disagree with it (the 12-16 event), and `identity-parity`
excludes the field (`identity-parity.test.ts:13-17`), so nothing detects
that disagreement.

### (d) Semantic relation of the two leads

1. **CFF `type: software` ↔ date-released.** The spec forces the software
   label at the root while `date-released` is defined as the release date of
   the work; GitHub renders both together (`@software`, year =
   `date-released`'s year). The Zenodo record, by contrast, is a
   `publication/preprint` with its own `publication_date`. Three "types"
   (CFF root type, Zenodo `resource_type`, CSL `type` of the bibliography
   entry) and two dates (CFF `date-released`, Zenodo `publication_date`)
   describe one work, and only `.zenodo.json`'s pair reaches Zenodo.
2. **Zenodo's pickiness ↔ date-released.** Zenodo's rejection cases are
   about `resource_type` pairing and required fields, not about the date;
   but `publication_date` defaults to *the deposit day* when absent, which is
   precisely the failure mode of a build that stamps "today": if the file
   ever reaches a deposit path without its date, the record silently claims
   the deposit day. Since our build writes the date on every run, the
   repository's `publication_date` **drifts away from the record's frozen
   value after every post-release render** — the exact drift the operator
   reverted on 2026-12-16. The two facts are linked: the date must be a
   *release* date because the record treats it as one, and the build treats
   it as a *build* date.

---

## Part 4 — The plan (for approval)

Three coherent options for who owns `date-released` / `publication_date`.
All three keep `writeCff`/`writeZenodo` as the only writers and keep the
`type: software` root (schema-forced).

### Option A — Release-only ownership, stored in `package.json` (RECOMMENDED)

**Owner:** `package.json` → `metadata.dateReleased` (a raw file, so
SPEC-006 D-4's "IR assembled only from the two raw files" survives). The
release keystroke sets it from the **same stamp** `scripts/release.ts:40-41`
already computes for `SOURCE_DATE_EPOCH`/`GIT_COMMITTER_DATE`; every build
merely *projects* it.

**What changes:**
- `scripts/tasks/citation.ts:408` — `dateReleased: pkg.metadata.dateReleased`
  (validated `YYYY-MM-DD`), instead of `todayInProjectZone()`. `:50-54` and
  `:47` become unnecessary for the date (keep the TZ pin only if something
  else needs it).
- `package.json` — add `metadata.dateReleased` (initially `2026-12-15`, the
  released value); gated by `scripts/schemas/package-metadata.schema.json`.
- `.release-it.ts` `after:bump` (next to `:56`) — a hook writing
  `metadata.dateReleased` from a `RELEASE_DATE` (or `SOURCE_DATE_EPOCH`)
  exported by `scripts/release.ts:56-61`, so date, epoch and commit dates
  are one timestamp, closing `release.ts:3-10`'s "three places that must
  agree" to four.
- `scripts/metadata.ts` and `scripts/deposit/index.ts` need **no change** —
  they call the same assembler and become correct automatically.

**Effects:**
- *Page-1 footnote:* unchanged — `\builddate` still comes from
  `getSourceEpoch` (`compile.ts:151`, `git.ts:210-224`); the PDF stays
  byte-identical across days (`docs/architecture.md:72`).
- *`.zenodo.json`:* `publication_date` becomes stable and equal to the
  released record's date on every render; the 12-16 class of revert becomes
  unnecessary because there is no longer a diff to revert.
- *`selfcitations:check` / `parity`:* the README year is stable; and
  because the date is now a projection of `package.json`,
  `identity-parity.test.ts:13-17` can **drop its `date-released` exclusion**
  and gate the field (its comment at `:14` becomes obsolete).
- *Reproducibility (two-build survival):* `sha256sum CITATION.cff` across
  two builds on different days now matches — the skill's proof
  (`zenodo-doi-pipeline.md:161-165`) becomes true, and the metadata joins
  the PDF in being content-derived.
- *GitHub→Zenodo sync:* unchanged mechanically; the repo stops drifting
  from the frozen record. Residual risk: a release whose hook fails to set
  the date would re-release the previous date — mitigate with a `before:init`
  guard (like the clean-version guard at `.release-it.ts:40-46`) asserting
  `metadata.dateReleased` changed for a version bump.
- *Risk:* one more field in `package.json` (schema + possible family
  manifest treatment); hand-editing it is now possible and must be
  declared a source, not a derived value; every sibling repository with the
  same `citation.ts` needs the same amendment (SPEC-006), otherwise the
  family diverges.

### Option B — Build stamps today, and every render commits it (status quo made explicit)

**Owner:** the build (`citation.ts:408` unchanged). Doctrine: the render day
*is* the date; every render commits the new `date-released`.

**What changes:** docs only — `docs/build-pipeline.md:28` retracted
(`architecture.md:103` becomes the single statement), `architecture.md:129`
row 6 rewritten to say the CFF/Zenodo date is wall-clock, `docs/citations.md`
and `docs/usage.md` §Versioning/§Release updated; plus an operational rule
that render commits carry the date diff (no more silent reverts).

**Effects:** page-1 footnote unchanged; `.zenodo.json` `publication_date`
moves to the render day, so the working tree permanently disagrees with the
frozen Zenodo record between releases (harmless for the sync — Zenodo reads
the tag — but it makes `grep date-released CITATION.cff` a lie relative to
the record, and the skill's verification step
`zenodo-doi-pipeline.md:56-58` — *"`publication_date` must match the
repository"* — fails by construction after any post-release render);
`selfcitations:check` unaffected (year granularity); **reproducibility
breaks**: two builds on different days hash differently for both metadata
files, contradicting `build-pipeline.md:13-14` and `architecture.md:72`;
GitHub→Zenodo sync unaffected; `identity-parity` still blind.
*Risk:* every render becomes a date-changing commit (diff noise, and the
12-16 manual revert turns into permanent policy of committing dates);
`date-released` stops meaning "released". Cheapest to adopt, most expensive
to live with.

### Option C — Derive the date from the epoch / last release tag (no wall clock)

**Owner:** git. `citation.ts:408` → date derived from
`getSourceEpoch()` (the same epoch as the PDF) read in the project zone, or —
C′ — from the most recent release tag's date, with the release path
overriding via `SOURCE_DATE_EPOCH` (which `release.ts:58` already exports and
`git.ts:211-212` already honours).

**What changes:** `citation.ts:408-54` (date from epoch/tag instead of
`new Date()`), possibly a helper in `scripts/utils/git.ts`; docs rows
`architecture.md:103,129`, `build-pipeline.md:28`.

**Effects:** page-1 footnote unchanged; `.zenodo.json` becomes deterministic
(a rebuild at the tag reproduces the release day because `release.ts:40-61`
pinned the epoch — `release.ts:12-18`); `selfcitations`/`parity` unchanged;
two-build survival holds for any fixed tree state; GitHub→Zenodo sync
unchanged. **But:** on the *release* render the tag does not exist yet
(`release.ts:12-18`), so C′ needs the epoch override anyway; and on
ordinary builds the date becomes "last source-commit day", which moves with
every commit — semantically "last modified", not "released", and still drifts
from the record after any post-release source commit (deterministically, but
it drifts). *Risk:* the semantic substitution is subtle, it reintroduces a
second date meaning into a field the spec defines as the release date, and
it makes the value differ between "at rest on main" and "at the tag".

### Recommendation

**Option A.** It is the only option in which the field's meaning (CFF spec:
*"the date the software … has been released"*), the Zenodo record
(`publication_date`, frozen at the tag), the docs' intended doctrine
(`build-pipeline.md:28`) and the family's reproducibility proofs
(`architecture.md:72`, skill `sha256sum` survival) all agree simultaneously.
C is a sound fallback if the operator rejects a new `package.json` field
(with the caveat that its ordinary-build value means "last source change",
not "release"); B should be rejected because it contradicts two written
reproducibility guarantees and permanently desynchronises the repository
from the published record.

### Doc lines that must be updated with Option A

1. `docs/architecture.md:103` — "date-released (via build.ts)" → "owned by
   `package.json` `metadata.dateReleased`, written by the release hook,
   projected by every build".
2. `docs/architecture.md:129` (row 6) — split: *printed/PDF dates* ←
   content epoch (`git.ts`, `compile.ts`); *release date* ←
   `package.json.metadata.dateReleased` ← the release stamp; `citation.ts`
   only formats it.
3. `docs/build-pipeline.md:28` — owner becomes `package.json`
   `metadata.dateReleased` (release-written); `syncCitationMetadata` moves
   to "consumed by".
4. `docs/build-pipeline.md:13-14` and `:41` — the "reproducible from the
   sources" claim becomes true again; name the date's raw file in the
   derived table.
5. `docs/citations.md:56-58` — step 2: state where the date comes from.
6. `docs/usage.md:183-191` (§Versioning sync chain) — add `date-released`;
   `docs/usage.md:233-242` (§Release) — the single stamp now covers four
   places (`SOURCE_DATE_EPOCH`, `GIT_AUTHOR_DATE`, `GIT_COMMITTER_DATE`,
   `metadata.dateReleased`).
7. `docs/usage.md:210-216` — replace the `\today` template with the
   `\builddate` reality (or mark it as pre-family boilerplate).
8. `scripts/tests/identity-parity.test.ts:13-17` — drop the `date-released`
   exclusion; project it from `package.json`.
9. New test: two builds with different wall-clock days leave
   `CITATION.cff`/`.zenodo.json` byte-identical (the guard that was missing
   on 2026-12-16).
10. Outside this repository, on approval: the family skill
    `references/zenodo-doi-pipeline.md:56-58,161-165` (verification and
    survival proof now hold by construction) and SPEC-006 §4.4/§10.1 in
    `05-kkgt` — **not touched by this plan**.

### CFF `type: software` finding, one line

`type: software` is a schema-forced constant (`scripts/tasks/citation.ts:56-68`;
CFF 1.2 enum `{software, dataset}`, https://elib.dlr.de/147385/1/schema-guide.pdf),
it makes GitHub offer a `[Computer software]`/`@software` citation
(https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files),
it is **ignored by Zenodo** whenever `.zenodo.json` exists
(https://help.zenodo.org/docs/github/describe-software/), and it is
therefore semantically *orthogonal* to `date-released`/`publication_date` —
the preprint identity and its date live only in `.zenodo.json`
(`resourceType` → `upload_type: publication`/`publication_type: preprint`,
`citation.ts:80-88,519`), while `date-released` is the same instant written
into the CFF for GitHub/humans. The date is the shared datum; the type is
not.

### OPEN QUESTIONS for the operator

1. **Storage of the release date:** `package.json.metadata.dateReleased`
   (A) as recommended, or git-derived (C′) with no new field? If A, should
   `package-metadata.schema.json` make it required, and does it enter
   `scripts/shared-files.json` / family manifest doctrine?
2. **First value:** seed `2026-12-15` (the released record's date) or
   `2026-12-09` (the scaffold's inherited donor value)?
3. **Gate:** once the date is a projection, do we *require* `identity-parity`
   to include it (recommended), and who guards the release hook against
   forgetting to bump it — a `before:init` version/date-coupling check?
4. **`pnpm run deposit`:** under A, figshare/dataverse payloads would carry
   the *release* date even when the deposit runs weeks later. Should the
   deposit date be the deposit day (a per-target override), or the release
   date (uniform citation date)? (Currently both are "day the command ran",
   `citation.ts:408`.)
5. **`preferred-citation`:** do we want GitHub's "Cite this repository" to
   offer the *preprint* citation (`type: article`, its own year/date) instead
   of `[Computer software]`? That is the only escape from the root
   `type: software` gotcha and it changes the README/GitHub rendering — a
   separate ruling, not part of the date decision.
6. **Scope:** family-wide SPEC-006 amendment (all repositories sharing
   `citation.ts`) or a local 08-sp-clock fix first? Note the other siblings
   carry the identical `todayInProjectZone()` code path.
7. **What replaces the manual revert:** if any option other than A is chosen,
   who is authorised to commit a render-day date change, and does
   `docs/reports/README.md` need a standing DEC entry for it?
