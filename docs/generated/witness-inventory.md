# Witness inventory — 08-sp-clock

> **GENERATED** — `pnpm run witness:inventory` (`scripts/tasks/witness-inventory.ts`) rewrites
> this file from the working tree; `pnpm run inventory:check` (inside `validate`) fails with
> a diff when it drifts. Do not edit by hand.

Measured over the tracked manuscript sources (`main.tex` and `src/**/*.tex`) — 1 files. TeX comments (a line whose first non-space character is `%`) and the lines that *define* a counted macro are excluded; nothing here is copied from an older document. The form taxonomy is the one of `docs/witness-contract.md` §6.1.

## Marks

| form | count |
|---|--:|
| own-line `\witness[ids]{P}` | 1 |
| own-line `\witness[ids]{N}` | 3 |
| own-line `\witness{P}` (bare) | 0 |
| own-line `\witness{N}` (bare) | 0 |
| inline `\witness[ids]{P}` | 12 |
| inline `\witness[ids]{N}` | 12 |
| inline `\witness{P}` (bare) | 1 |
| inline `\witness{N}` (bare) | 1 |
| `\witness[\testref{…}]{N}` marks | 15 |

Ids carried by `N` marks: **21 ids over 21 distinct**.

## Decoration and accounting macros

| macro | occurrences in the manuscript |
|---|--:|
| `\LeanInline` | 0 |
| `\LeanStar` | 0 |
| `\LeanTally` | 0 |
| `\LeanCW` | 0 |
| `\leanline` | 0 |
| `\code` | 0 |
| `\testref` | 69 |
| `\witness` | 30 |
| `\witnessblock` | 0 |

## Gates measured here

| gate | result |
|---|---|
| citation-key lint (no key, no `\cite` inside a tag) | **0 failures** |
| stars (`\LeanStar` body uses) | **0** |
| `Tier` column in a table | **0** |
| `pending(D7)` markers | **0** |
| `\witness[…]` id parts that are neither a `\testref`, a snake_case id nor a qualified declaration | **5** |
| open sites (`(open;`) | **0** |

`\witness[…]` ids that are neither a `\testref`, a snake_case id nor a namespace-qualified declaration (5 occurrences, 5 distinct):

- `Lam\_eq\_three\_H\_sq` ×1
- `Lam\_mul\_k` ×1
- `Lam\_zero` ×1
- `M\_mul\_T` ×1
- `induced\_G` ×1

## Per-file marks

| file | `\witness` marks |
|---|--:|
| `main.tex` | 30 |

Re-generate with `pnpm run witness:inventory`; a hand-edited figure is a defect.
