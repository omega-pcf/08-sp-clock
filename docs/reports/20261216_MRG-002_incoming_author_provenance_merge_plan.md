# Incoming author provenance of 2026-12-16 — provenance diff and merge plan

| Field | Value |
|---|---|
| **id** | `MRG-002` |
| **title** | The 2026-12-16 author provenance (tex, reproduce script, Lean companion, ART9 note) diffed against the previous delivery, with the conflict map and the wave plan for integrating it |
| **status** | applied — W0–W8 landed 2026-12-16/17 (§6); Q3 open, WIT-005 §G handed off |
| **date** | 2026-12-16 |
| **version** | 1.0 |

Scope: `08-sp-clock` at `ee6a500` (clean tree, **6 commits ahead of `origin/main`**, whose tip is
`612fe26`), writing only this report — no source file of the repository was touched, no git
object was created. The four incoming files live outside the tree at
`/home/aficio/Downloads/261216-superposition/`. Every number below was measured for this
report; the method and its gaps are in §0, and the gaps are stated as gaps.

---

## 0. Method, baselines and gaps

### 0.1 The four baselines

| role | source | size |
|---|---|---|
| **base tex** (the previous delivery, as received) | `git show 94c9f63:penrose_clock_level.tex` — commit subject `chore: add manuscript sources as received`; renamed to `main.tex` by `76d3f3d chore(layout): place the manuscript at its build path` | 1329 lines |
| **base py** | `git show 518fada~1:penrose_torre_demostraciones.py` — the delivered script, `git rm`'d by `518fada refactor(tests): retire the delivered script` | 638 lines |
| **ours** | `git show HEAD:main.tex` (= `ee6a500`) | 1507 lines |
| **theirs** | the delivered files | tex 1653 lines / py 757 newline-terminated (758 counted) / lean 977 (978) / md 284 (285) |

Diffs produced with `diff -u` (three-way: base→theirs = the author's delta; base→ours = ours;
theirs vs ours = the reconciliation surface) and `git merge-file -p --diff3 ours base theirs`
for the conflict census. Working copies: `<scratch>/mrg002/{base,ours,new}.{tex,py}`,
`tex_base_vs_new.diff`, `py.diff`, `merged.diff3`.

### 0.2 sha256 of the delivered set (record now; the round stays outside the tree)

```
a279a9f34fbd02f4cdad21fcac7a9435a59c1f5b24e4988695aba6e7e0e82f78  Constante cosmológica lo que se cerró de lo abierto en ART9.md
14abbfc761983ade9f37596a66e3bdc63a65b2cdf41c0c7408e2baf23f6f2549  LifetimeSuperposition.lean
66977cb6f80184996ae9e047d0415bf18bc663257b8ef41ddc5548f774c84e38  penrose_clock_level (1).tex
97d4590f5d6e10cfb8afb869181bcea6dfd3470bae396aea7ca5bfed48be77dd  penrose_torre_demostraciones (1).py
```

### 0.3 Gates measured at rest, before anything is planned (all green)

| gate | result |
|---|---|
| `pnpm run validate` | **exit 0** — `selfcitations`, `parity`, `counts:check`, `inventory:check`, `manifest:check`, `csl:check --strict`, `type-check`, 34 node tests, `verify:py` |
| `uv run pytest tests/ -q -m 'not slow'` | **68 passed, 2 deselected** (70 test functions in total: `grep -c '^def test_' tests/*.py` = 70) |
| `docs/counts.md` | `testref.occurrences` 68 · `testref.distinct` 52 · `images.files` 0 |
| `docs/generated/witness-inventory.md` | 21 marks (own-line `N` 4, inline `P` 5, inline `N` 9, bare `P` 1, bare `N` 2), 13 marks carrying `\testref`, 18 distinct `N` ids |
| committed PDF | `build/document-v0.3.0.pdf`, 24 pages |

### 0.4 Gaps stated as gaps

- The delivered `.lean` **was compiled** (§1.4) in a scratch lake project, not in the tree; it was
  **not** integrated, so no `lake build` gate exists in this repository yet.
- The delivered `.md` was read in full, not executed: its embedded `verifica_lambda.py` is
  quoted inside the document, not shipped as a file, so its 9 results were **not** re-run here.
- Both delivered python scripts **were** run (§0.5); nothing else was executed.
- Line-level inventory of the tex, not a proofread: prose of the new sections was read at the
  hunk level and cited, not re-verified against the physics.
- No `git fetch` was performed; "incoming" here means the four delivered files, not a branch
  (see open question Q8).

### 0.5 The delivered script was run — the numeric no-change proof

`uv run --with numpy --with scipy --with sympy python <file>` for both versions, output compared:

| | base (`518fada~1`) | theirs (delivered) |
|---|---|---|
| results | 70 (67 verified, 3 registered, **0 failures**) | **78** (74 verified, 4 registered, **0 failures**) |
| wall time | 38.0 s (docstring says ≈30 s) | 39.6 s (docstring now says ≈40 s) |

`diff base_run.log new_run.log` = **25 changed/added lines**, and every one of them is: the new
`G. LA GRAVEDAD EN LA ESCALA` block (+19 lines), the renumbered header
`REVISIÓN: … (Proposición 4 → 5, Imported statement 3)` (line 165), the renumbered `N1`
descriptive text (`§4.9 → §4.10`, `§4.6 → §4.7`), and the summary line.
**Zero existing numeric result changed.** That is the four-check "numeric no-change" verdict for
the script, in the form the family's integration reference asks for.

---

## 1. Provenance diff

### 1.1 The tex — base → theirs: **+343 −19** (1329 → 1653 lines)

The delta is almost entirely additive; the 19 removed lines are all *replacements* of single
sentences or table rows (listed in §1.1.6), no section, proposition or figure is deleted.

#### 1.1.1 Section-by-section inventory

| # | place (theirs) | what changed | class |
|---|---|---|---|
| 1 | `new:93–127` notation table | four new rows: `c_b, N(σ), L_0` and `σ_G` (`new:99`, `new:100`), `k(σ)` (`new:104`), `g, λ, η_N` (`new:105`), `K, B_s`, `Φ, ρ`, `σ_P, E_P`, `G_ind` (`new:121–124`); the `Λ_5, Λ(σ)` row edited to carry `6\golden^{-\sigma}` and `\S\ref{ssec:levels}` (`new:96`) | content |
| 2 | Introduction `new:193–216` | the single sentence "Its results are seven." replaced by a 24-line paragraph: the article's **two purposes**, the four things `ART9` left open on gravity, the new equation `\label{eq:intro-k}` (`new:207`), "The results are **ten**" (`new:210`), and a pointer to `§ssec:closes` | content |
| 3 | Introduction `new:275–305` | three new results in the enumeration: **Eighth** (`new:275`, `eq:intro-r8` `new:280`, `eq:intro-r8b`), **Ninth** (`eq:intro-r9`), **Tenth** (`new:296`, `eq:intro-r10` `new:302`) | content |
| 4 | `new:319` | `\section` title changed: `Background: the gap identified by Penrose` → `…Penrose **and gravity from horizons**` | content |
| 5 | `new:392–421` | **new subsection** `\subsection{Gravity from horizons, and the running of its constants}\label{ssec:gravbg}` — Jacobson, first law of entanglement, induced gravity/Cardy/Strominger, asymptotic safety (`eq:AS`, `new:411`) | content (new) |
| 6 | `new:603–623` | **new imported statement** `\begin{imported}[The boundary theory of a level and its Gaussian weight; \cite{CW6,ART9}]\label{imp:boundary}` with `eq:ringkernel` and a proof; it is the 8th imported statement in document order (order verified: `imp:tower, imp:modulus, imp:units, imp:bridge, imp:observer, imp:weld, imp:sat, imp:boundary`) | content (new) |
| 7 | `new:646–665` | `ssec:levels` gains the energy-scale paragraph: `eq:k`, `eq:couplings`, the two normalisations and "15.15 levels (result G0)" | content |
| 8 | `new:697–703` | `§ssec:repro` (`Tiers and reproducibility`) — identifier list gains **`G`** (`new:700`); everything else in the paragraph is the base text | content, **conflicts with our rewrite (C2)** |
| 9 | `new:983–1130` | **new subsection** `\subsection{Gravity on the scale}\label{ssec:gravity}`: `prop:local` (7), `prop:newton` (8), `prop:couplings` (9), `cor:induced` (Corollary 1), four proofs, `eq:local`, `eq:bodyclausius`, `eq:einstein`, `eq:poisson`, `eq:induced`, `eq:cardy`, plus the closing prose on overdetermination | content (new) |
| 10 | `new:1366` | criteria table row **K6** extended: `… with no length added; the scale is $k=T\,S$, and along it $G_N$ does not run`, refs `\S\ref{ssec:level}, \S\ref{ssec:gravity}` (conflict C3) | content |
| 11 | `new:1390–1407` | `ssec:closes`: the "Two imported readings" passage rewritten into "One imported reading… placed by three conditions…", and the new "Of what `ART9` left open on gravity…" paragraph (conflict C4) | content |
| 12 | `new:1423–1430` | `ssec:closes` gains the closing paragraph on `σ_G = 2`, `g(σ_G)=0.0073` and `10^{-39}` (conflict C4) | content |
| 13 | `new:1431–1447` | **new subsection** `\subsection{The scale and asymptotic safety}\label{ssec:AS}` — the four respects in which the tower's `k` differs from the RG cutoff | content (new) |
| 14 | `new:1448` | `\subsection{What remains open in the theory}` gains `\label{ssec:open}` (label only) | structural |
| 15 | `new:1466–1470` | `ssec:open`: the scale-operator sentence rewritten (`H\|σ\rangle…` dropped, `k(σ)` of `eq:k` used instead) (conflict C5) | content |
| 16 | `new:1488–1493` | `ssec:open`: the "not claimed" sentence about localised excitations replaced by "the Clausius relation holds (`prop:local`)" (conflict C6) — **this is the sentence our `E6` testref sits on** | content |
| 17 | `new:1553–1562` | Conclusions gain the closing paragraph "The scale so built closes what `ART9` left open on gravity…" | content |
| 18 | `new:1588–1650` | bibliography: **49 → 61 `\bibitem`s**, +12 keys (§1.1.5) | bibliography |

No `\includegraphics` in either version (0 in base, 0 in theirs, 0 in ours) — **the figure wave
does not apply to this round.** `\begin{environment}` census base→theirs: `equation` 44→59,
`proof` 11→16, `proposition` 11→14, `corollary` 0→1, `imported` 7→8, everything else equal.
Label census: +24 labels, **0 labels removed**, 0 undefined `\ref`/`\eqref` targets in theirs.

#### 1.1.2 Proposition-by-proposition

Both files declare the theorem counters **globally**, not per section
(`new:17 \newtheorem{proposition}{Proposition}`, `new:18 \newtheorem{corollary}{Corollary}`;
identical at `ours:202–203`), so the insertion renumbers everything after `prop:halfcell`:

| # | theirs | base | note |
|---|---|---|---|
| 1–6 | `prop:phase`, `prop:orth`, `prop:clausius`, `prop:Etemp`, `prop:level`, `prop:halfcell` | same | unchanged |
| **7** | **`prop:local`** (`new:990`) | — | new: Clausius relation, held observers, body |
| **8** | **`prop:newton`** (`new:1039`) | — | new: Einstein equation → Poisson, `G_N` |
| **9** | **`prop:couplings`** (`new:1065`) | — | new: `Δln k`, `η_N=0`, `Λk=6ε₀`, `σ_P=7.105` |
| **C 1** | **`cor:induced`** (`new:1091`) | — | new: induced gravity, `c_b/24π`, Cardy |
| 10–14 | `prop:bridge`, `prop:fragment`, `prop:page`, `prop:bulk`, `prop:converge` | 7–11 | **renumbered +3** |

Consequences checked: no prose of ours hard-codes a proposition number
(`grep 'Proposition[s]* *[0-9]' main.tex tests/` → one hit only,
`tests/test_record_rates.py:195` "Proposition 1", which stays 1); all cross-references go
through `\ref` labels, so the renumbering is automatic. The delivered script's docstrings quote
the numbers by hand and were corrected in the same round (`§4.3 Proposiciones 3 y 6 → 3 y 4`,
`§4.4 Proposición 4 → 5`, `§4.9 → §4.10`, `§4.6 → §4.7`) — that script is not in our tree.

#### 1.1.3 The 19 removed lines (complete list)

1. `Λ_5, Λ(σ)` notation row (replaced by the edited row)
2. "On that object this article builds the theory of the scale of the reduction. Its results are seven."
3. the `\section{Background: the gap identified by Penrose}` title line
4. `…U, B and E for the results, D for the discussion) and checks it` (the `§ssec:repro` identifier line)
5. the K6 criteria row
6–10. the "Two imported readings are given with their statements…" passage (5 lines)
11–12. "Three questions that `\cite{ART9}` leaves open / are not addressed." (2 lines)
13. `\subsection{What remains open in the theory}` (the line that gained `\label{ssec:open}`)
14–16. "in `\cite{ART9}` they are the eigenstates of the scale operator, … left free there." (3 lines)
17–19. "shown there for empty diamonds; those that contain localised excitations, … is open." (3 lines)

Nothing else is deleted: no proposition, no imported statement, no citation, no result identifier.

#### 1.1.4 Marks and citation keys inside theirs

| measure (comment-stripped body) | base | theirs |
|---|---|---|
| `\tier{…}` occurrences / lines | 65 / 52 | **76 / 58** |
| `\witness`, `\testref` | 0 | 0 |
| `\cite` sites / distinct keys | 158 / 49 | **216 / 61** |
| raw `CW6`+`ART9` substrings | 82 | **114** |
| `\cite` sites naming a key we renamed (`CW6`,`ART9`,`DL97`,`MS13`) | 83 (35+45+2+1) | **115** (43 + 69 + 2 + 1) |

Their class census: `P` 36, `N` 12, **`L` 10, `R` 18** — i.e. the round reintroduces two classes
the family alphabet does not carry (P and N only), plus 13 of the 76 occurrences sit on lines
that do not exist verbatim in the base (the new gravity material: 7 `P`, 3 `L`, 2 `N`, 1 `R`).
No `P*`, no `\Lean{}`, no `\LeanCW{}` anywhere in theirs.

#### 1.1.5 The 12 new references

New `\bibitem` keys (first `new:1591`, last `new:1646`), each used in text:
`AKL11, BCHM13, BH86, BR00, CMO24, Car86, HS98, Lit04, Reu98, RS05, Sak68, Str98` — 18 `\cite`
sites total. None exists in `citation.csl.json` (49 records); every one needs a record authored
from the `\bibitem` text. None of the 49 keys that already existed was removed or edited:
`base` 49 → `theirs` 61 = +12, 0 lost (verified as a set difference, not by reading the list).

### 1.2 The reproduce script — base → theirs: **+134 −15** (638 → 757 lines)

- **New block** `new.py:634–748` (immediately after `record("E6", …)`, section header at `new.py:635`): `section("G. LA GRAVEDAD EN LA ESCALA (§4.6) …")`
  with **8 new results `G0`–`G7`**, all `OK` when run (§0.5):
  `G0` (two normalisations, `M_PCF²/π = 1465.21` → 15.149 levels), `G1` (four routes to
  `4.4838e+32 J`, Earth `σ* = 118.88`), `G2`, `G3`, `G4` (weak field `R_00 = ∇²Φ`), `G5`
  (`σ_P = 7.105`, `108.89`, `93.737`, `g(σ_G) = 0.0073` / `4.5e-39`), `G6` (Poisson summation,
  `w = 0.301/0.632`, `H = 1.112/0.874`), `G7` (`L` — literature, registered not verified).
- **No result removed** (set difference of `record("…"` ids: `added = G0…G7`, `removed = ∅`).
- **No assertion of an existing result changed**; the only existing `record` whose text moved is
  `N1`, and only its section references (`§4.9→§4.10`, `§4.6→§4.7`).
- Docstring map (`new.py:18–34`) renumbered for the inserted subsection and the corrected
  proposition numbers, and gains two rows: `§3.1 Enunciado importado 8, §3.3  G6, G0` and
  `§4.6 La gravedad en la escala  G1…G7`, `§5.2 Lo que cierra  G5`.
- Sources list gains nine references (`Jacobson 1995 … Reuter 1998`); runtime claim 30 s → 40 s;
  one new helper `_poisson`; `section()` calls 5 → 6.
- Section/proposition labels in comments updated: `E5` comment `Proposición 6 → 4`,
  `E6` `§5.3 → §5.4`, `REVISIÓN` header `Proposición 4 → 5`, `N1` text as above.

### 1.3 The note — `Constante cosmológica lo que se cerró de lo abierto en ART9.md` (285 lines)

A Spanish handoff memo dated **Dec 15, 2026**, signed `@Jorge Armando Gonzalez Garcia`, whose own
line 5 states its destination: *"Este documento es el traspaso a HCP; nada de esto se ha escrito
todavía en el documento de sprints de HCP."*

Content inventory:

- **Claim of the document:** of what `ART9` leaves open on the cosmological constant, three points
  are **closed** (`L1`–`L3`), one is **delimited** (`L5`), one is a **candidate** (`L4`), and the
  reading `(F8)` (each level is a de Sitter patch) is **placed by overdetermination**; what stays
  open is the single debt `L5`, the mass/curvature reading `L6`, and the back-reaction `L7`.
- **Closed table** (`md:74–81`): `L1` (two independent routes to `Λ(σ) = 6φ^(−σ)`: Gibbons–Hawking
  and the level's infinity twistor `Pf(I_σ)`), `L2` (the rotation of `(F8)`, Euclidean `S⁴` →
  `dS₄`, `R_ab = Λ g_ab`), `L3` (a stitching that preserves `Θ_σ` fixes the Pfaffian ⇒ `Λ`
  constant in the patch ⇒ `w = −1` derived, not assumed), `(F8)` placed by three conditions,
  and `Λk = 6ε₀` on the scale (LT Proposition couplings (iii)).
- **Open/candidate table** (`md:130–135`): `L4` candidate (the exponent choosing `d = 4`),
  `L5` open but delimited to one number (`log_φ(M_Pl/M) = 93.737`), `L6` open (depends on `L5`),
  `L7` open (back-reaction).
- **Cross-references:** LT (= this paper) §4.1, §4.6, §5.1, §5.2, §5.3, Props. couplings (iii),
  Imp. 7, results `G5(iii)`, `D7`, `C5`, `E1`, `H2`; HCP tickets `T209`–`T213`, `T257`, `T259`;
  CW6 (Bisognano–Wichmann); ART9 axioms `(F8)`, `(F10)`.
- **Embedded verification** (`md:143–249`): a complete `verifica_lambda.py` (numpy/scipy/sympy,
  ~25 s) with **9 checks** `C1, H1, C2, C3, G5(iii), D7, H2, L4a, C5`, and its run log of
  2026-12-15: `Resultados: 9 ; OK: 9 ; fallas: 0`.
- It quotes no `\tier`/`\witness` grammar, uses `[P]`/`[L]`/`[R]` in a table column (a form the
  family's witness standard does not support in a formal document), and is Spanish throughout.

**Where it enters is not determinable from the document** — see open questions Q3.

### 1.4 The Lean companion — `LifetimeSuperposition.lean` (978 lines)

**Declarations** (`grep -c '^(theorem|lemma|def|abbrev|instance|structure|class)'`): **153**,
inside `namespace Lifetime` (`:52` … `:977`), after `import Mathlib` (`:1`), `open Real
MeasureTheory Filter Topology Set` (`:48`) and `noncomputable section` (`:50`). **0 `sorry`, 0
`axiom`, 0 `admit`** (grep returns nothing). Key definitions: `phi, eps0, Mpcf, S, eps, tau, T,
Hrate, TGH, Lam, bridge, sigmaSat, Nloops, ballInner, ballOuter, cstar, kscale, gcoup, lcoup,
Dcol, eta5/gmet/riem`; 17 numbered sections `§0`–`§17` matching the paper's places, declared in
the header docstring (`:5–47`) with an explicit "what is **not** formalised here" list (readings
`[R]`, literature `[L]`, numbers `[N]`, the tensor computations, the full Schrödinger check).

**Which corpus:** its docstring names *this* paper — "Single Lean file for the paper *The Lifetime
of a Superposition as the Clock of a Level* (LT)", "Numbering follows the compiled paper
(30 pages, 15 December 2026): Imported statements 1–8, Propositions 1–14, Corollary 1" — i.e.
its numbering matches **theirs**, not ours (our committed PDF is 24 pages and carries 11
propositions). It is not the CW6 corpus: none of the three declaration names our manuscript's
witness brackets print exists in it (`er_epr_state_eq_geometry`, `er_epr_bridge`,
`colour_gap_pos` all resolve instead in `03-crystalline-worldsheet/lean/CW6_complete_v2.lean:2994`,
`:3002`, `:4452`), so **it supplies no id for any mark we already carry**.

**Compile probe (real, executed).** Scratch project `<scratch>/mrg002/leanprobe` with the family
setup — `lean-toolchain` and `lake-manifest.json` copied from `05-kkgt/lean`, the same
`lakefile.toml` shape (`rev = "a8754b1890a7f7f1c859d48281cb84a1fce64139"`, toolchain
`leanprover/lean4:v4.36.0-rc2`), `.lake/packages` symlinked onto the sibling's built Mathlib —
then `lake build`:

```
error: LifetimeSuperposition.lean:453:2: Type mismatch: After simplification, term h3
       has type Tendsto (fun x ↦ 6 / 5 - x⁻¹ * 2⁻¹) atTop (𝓝 (6 / 5))
       but is expected to have type Tendsto ballOuter atTop (𝓝 (6 / 5))
error: LifetimeSuperposition.lean:951:66: unsolved goals
       ⊢ phi ^ (σ * (-1 / 2)) * (phi ^ (σ * (-1 / 2)))⁻¹ = 1
warning: 116 linter warnings (unused/unreachable `ring`, `<;>`-vs-`;`, …)
error: build failed
```

**Verdict: it does not compile under the family's lake setup — 2 errors, 0 `sorry`, 0 `axiom`.**
Both are the ordinary family class of defect (a `show`/`simp` shape at `ball_far_limit`, and a
`ring` that needs `ring_nf` or an `inv_mul` lemma at `gap_ratio`); the fixes belong to the Lean
wave and the statements stay untouched (§4, W4).

One internal inconsistency to record, not to fix: the header table (`:29`) lists `§13 … couplings`,
but **no declaration named `couplings` exists** in the file (grep: 0); §13 actually holds
`held_generator`, `sds_first_law`, `newton_constant_from_area`, `kscale/gcoup/lcoup`,
`boost_shift`, `log_g`, `Lam_mul_k`, `lcoup_mul_k_cube`, `H_sq_mul_k`, `planck_level`.

---

## 2. Our side of the merge — the infrastructure theirs does not have

Everything in this table is absent from the delivered tex (measured, not assumed: theirs carries
`article`, no biblatex, no `\makeatletter`, no `\witness`, no `\testref`, no `selfcite` date
markers, the `Working version, December 2026` date, and the `Tiers` vocabulary) and must survive the merge.

| # | item | where / current value | what the merge must not lose |
|---|---|---|---|
| I1 | **Witness migration** | theirs: 76 `\tier{…}` on 58 body lines (base 65/52); ours: **0 `\tier`**, 21 `\witness` marks on 20 lines (`P` 6, `N` 15), inventory `docs/generated/witness-inventory.md` | every one of the 76 must be re-expressed in the family grammar (§3, W7); `\tier` stays retired — `main.tex:181–189` records that the name "no longer resolves at all" and that the compatibility alias `\let\tier\witness` was removed after the 65 sites were rewritten |
| I2 | **Witness macro block** | `main.tex:30–179` (tag colours `:30–32`, `\newcommand{\witness}` `:152`, `\makeatother` `:179`): `\witness` placement-driven (own-line `\ifvmode` vs inline `\ifhmode`), `\witnessblock`, `\testref`, `\tierids`, `\markcol` with `markcol@P/N/H` and the "unknown key: no colour, no error" rule (`main.tex:66–72`) | a re-introduced `\tier` must be bridged **inside** `\makeatletter…\makeatother` and removed in the same wave its call sites reach 0; `L`/`R` render black (no colour key) — no build error, but an unsupported class on the page |
| I3 | **Evidence gloss** | `main.tex:615–629`, at the first mark in the body: `\noindent\emph{Witnesses.} …` — including the sentence **"This article has no Lean development of its own"** (`:617`) | the sentence is now in tension with the delivered `.lean` (open question Q2); the gloss must keep naming exactly the classes the body prints |
| I4 | **Citation-key renames** | `CW6 → gonzalez26cw`, `ART9 → gonzalez26ds` (`a248a58`), `DL97 → DeserLevin1997`, `MS13 → MaldacenaSusskind13` (`82310be`); ours carries **0** occurrences of any old key, theirs **115 `\cite` sites** on the four | the rename is re-applied to every incoming site, anchored to `\cite{…}` only (the family rule: never by prefix, one atomic commit per key) |
| I5 | **CSL records / biblatex** | `citation.csl.json` 49 records; `src/bibliography.bib` generated; `main.tex:19` `\addbibresource`, `:18` biblatex options, `:21–22` `hyperref`/`\hypersetup`, `:1505` `\printbibliography` | theirs still ships `\begin{thebibliography}{99}` with 61 `\bibitem`s — it is read for the 12 new records, then discarded; the `.bib` is regenerated, never hand-edited |
| I6 | **amsart class + preamble** | `main.tex:2` `\documentclass[11pt,reqno]{amsart}`, `:13` `booktabs,longtable,array` (theirs needs `longtable`: 2 environments), `:20` xcolor/linkred, `:25–27` hyperref colours | the class swap and the frontmatter are re-applied over his body; `longtable` is already loaded, so that shim is already paid for |
| I7 | **Frontmatter / dates** | `:210–231` title, `\thanks` concept DOI, four `\author`/`\address`/`\email` blocks; `:232` `\renewcommand{\datename}{\textbf{Received:}}`; `:239` `\date{December 15, 2026; Last modified: \builddate; Version: \texttt{v0.3.0}}` between `selfcite` markers | **never port `\date{Working version, December 2026}`** — the build generates `Last modified` from `SOURCE_DATE_EPOCH`; the selfcite token must stay the clean `vX.Y.Z` |
| I8 | **Testref census and pinned set** | 68 `\testref{` occurrences, **52 distinct ids** (`docs/counts.md`); `PINNED_TESTREFS` `tests/test_contract.py:71–126`; guards `test_every_testref…` `:137`, `test_testref_set_is_pinned` `:157`, `test_no_section_number_citation` `:231`, `test_the_manuscript_does_not_name_the_script` `:238` | theirs carries **0** testrefs; one of our pins sits on a sentence he rewrote (conflict C6); new G claims need new pins, moved **in the same commit** as the set |
| I9 | **Verification suite** | 70 tests / 68 fast + 2 slow, `validate` green at rest; `tests/README.md` module→site table; `spclock.harness` copies the round's formulas and never imports the script (`test_contract.py:199`, `:212`) | the 8 new results `G0`–`G7` must be reimplemented as tests, not imported; the delivered script stays out of the tree unless the operator rules otherwise (Q4) |
| I10 | **Counts machinery** | `scripts/tasks/counts.ts:82–96` three counters (`testref.occurrences`, `testref.distinct`, `images.files`), `REGIONS = []` (`:120`) under the comment "No marked region yet: this manuscript states none of its numbers as a measured count" (`:115–119`) | **this repo has no `% counts:begin` markers to restore** — the seven-region recipe of the 05-kkgt merge reference does not apply here; the gate is `counts:check` staying green while the two testref counters move |
| I11 | **Witness inventory task** | `pnpm run witness:inventory` → `docs/generated/witness-inventory.md`, checked by `inventory:check` inside `validate`; the citation-key lint line `scripts/tasks/witness-inventory.ts:356` | any mark the merge adds or removes regenerates it in the same commit |
| I12 | **Family link colours, gloss placement, Received stamp** | `main.tex:15` `linkred`, `:22` `\hypersetup`, `:615` gloss, `:232–239` Received/date | survive verbatim |
| I13 | **Delivered-script guard** | `test_the_manuscript_does_not_name_the_script` matches `penrose\\?[_ ]?torre`; our `§ssec:repro` (`main.tex:801–808`) was rewritten to cite tests instead | theirs' `§ssec:repro` re-names the script (conflict C2) |

---

## 3. Conflict map

### 3.0 Method

`git merge-file -p --diff3 ours.tex base.tex new.tex` → **7 textual conflict regions** out of a
2011-line merged file. Everything else merges cleanly: his insertions land in our edited file
without touching our migrated lines, and our rewrites of lines he did not touch win by default.
Two further classes are recorded: **clean insertions that carry his old conventions** (they
produce no conflict marker but break our gates if adopted verbatim), and **cross-file conflicts**
(Lean, note, suite).

Priority order used for classification: preamble/frontmatter → figures (none) → sectioning →
bibliography → marks → body.

### 3.1 The seven textual conflicts

| # | region | theirs (hunk) | ours (state) | risk | proposed resolution | class |
|---|---|---|---|---|---|---|
| **C1** | end of `ssec:levels` (theirs `new:646–665`; ours `main.tex:768`) | keeps `which~\cite{CW6,ART9} do not do.` and appends the energy-scale paragraph (`eq:k`, `eq:couplings`, "15.15 levels (result G0)") | same base sentence with `gonzalez26cw,gonzalez26ds` | low — his content is new, our change is only the key rename | take **theirs**, re-apply the key rename inside the new paragraph (5 key occurrences: `CW6` ×2, `ART9` ×3) | **MECHANICAL** |
| **C2** | `§ssec:repro` (theirs `new:697–703`; ours `main.tex:801–808`) | `\subsection{Tiers and reproducibility}`, "generated by the script `\code{penrose\_torre\_demostraciones.py}`", `I.1–I.7`, "The script uses the tiers of this article… is `\tier{P}` here" | `\subsection{Witnesses and reproducibility}`, "recomputed by the verification suite", `I.1--I.4 and I.6`, "Each claim carries its witness mark, and the two classes of that mark are defined with its first use", keys renamed | taking his version **fails two guards at once** (`test_the_manuscript_does_not_name_the_script`, and the retired `Tiers` vocabulary) and deletes our gloss pointer | keep **ours**; port only his delta: the identifier list gains **`G`** (his `new:700`), i.e. `… U, B, E and G for the results…`. His `I.1–I.7` is *not* taken (the delivered script's own map starts at `I.1a–I.1c`, no `I.5` — our correction stands) | **MECHANICAL** (rule: our manuscript cites `\testref` and names no script; his content is integrated, never gated, but a script *pointer* is a mechanical hunk, not content) |
| **C3** | criteria table `K1`–`K8` (theirs `new:1361–1368`; ours `main.tex:1319–1326`) | all eight rows still carry `; \tier{P}, \tier{N}, \tier{L}, \tier{R}` suffixes; **K6 edited** (adds `the scale is $k=T\,S$, and along it $G_N$ does not run`, adds `\S\ref{ssec:gravity}`) | all eight rows **mark-free** — our migration dropped the table's marks in `911a3f4 fix(paper): drop the tier marks whose sentence already carries the claim` | taking his table resurrects 15 marks the family already retired in this file; taking ours silently drops his K6 edit | take **his K6 cell text and refs**, keep **our mark-free form** for all eight rows; re-check the mark census after (the K-row verdicts were ruled in `DEC-001`) | **MECHANICAL** (the migration map already decided the table; only the K6 sentence is new content) |
| **C4** | `ssec:closes` (theirs `new:1413–1429`; ours `main.tex:1363`) | the "Of what `ART9` left open on gravity…" paragraph and the "Three questions … on its **cosmological side**" sentence | identical base sentence with `gonzalez26ds` | low; note his rewrite *narrows* "three questions ART9 leaves open" to "on its cosmological side" — a content decision of his | take **theirs**, rename the keys (`ART9` ×3 plus the `CW6` at `new:1429`, all four occurrences of the paragraph) | **MECHANICAL** |
| **C5** | `ssec:open` scale operator (theirs `new:1466–1470`; ours `main.tex:1393`) | replaces 3 lines with 2: "they are the eigenstates of the scale operator, whose eigenvalue is the scale `k(σ)` of `eq:k`" — **the `\cite{ART9}` and the `m_0` sentence are dropped by him** | the 3 base lines with `gonzalez26ds` | his deletion removes one citation site and the "constant `m_0`, left free there" statement; if we keep ours we contradict `eq:k`'s later use | take **theirs** (his own text; the `m_0` discussion survives at `new:654–657` and in `prop:couplings`); record the lost `\cite` site | **MECHANICAL**, with the deletion listed in the wave report for his review |
| **C6** | `ssec:open`, the E6 sentence (theirs `new:1488–1493`; ours `main.tex:1416–1419`) | "shown there for empty diamonds. **For those that contain localised excitations, … the Clausius relation holds (`prop:local`)**; whether the record … is open. … (result E6), while their…" | the base sentence **plus our pin** `(result E6, \testref{test\_static\_observers\_share\_the\_time\_slicing})` | taking his version **drops a pinned id** → `test_testref_set_is_pinned` fails with `only pinned: [...]`; ignoring his rewrite loses his new claim | take **theirs** and **re-anchor the pin into his rewritten sentence** (the pin is re-derived against his new wording, never copied back at its old offset) | **MECHANICAL** (rule: pins are re-derived; the set moves in the same commit as the tex) |
| **C7** | bibliography (theirs `new:1588–1650`; ours `main.tex:1505`) | `\begin{thebibliography}{99}` with 61 `\bibitem`s | `\printbibliography` + biblatex | deleting his block early destroys the only source for the 12 missing records; keeping it breaks biblatex | keep **ours**; read his 12 new `\bibitem` texts first and author the 12 CSL records, then regenerate the `.bib` — the manual block never lands in the tree | **MECHANICAL** (records themselves: see the metadata-verification gate, `BLOCKED` only where a DOI cannot be confirmed) |

### 3.2 Conflicts with no textual marker

| # | what | evidence | risk | resolution | class |
|---|---|---|---|---|---|
| **S1** | 115 `\cite` sites on our four renamed keys, spread over **all** his clean insertions (114 raw `CW6`+`ART9` substrings) | §1.1.4 | biber prints `[?]` silently — a green build that loses references | the mapping table, one atomic commit per key, anchored to `\cite{…}`, gate `[?] = 0` in the PDF | **MECHANICAL** |
| **S2** | 76 `\tier` marks (58 lines) to migrate: `P` 36, `N` 12, `L` 10, `R` 18 | §1.1.4 | unsupported classes on the page; `\witness` ids invented if rushed | census → map → apply → verify, per the family map: `L` → mark deleted, adjacent `\cite` kept; `R` → mark deleted; `P` → `\witness[name]{P}`; `N` → `\witness[\testref{earned-id}]{N}` **after** W6 supplies the ids. 13 of the 76 sit on brand-new lines and need a fresh verdict each | **MECHANICAL** for `L`/`R` (fixed rule), **JUDGEMENT** for the 13 new sites (each needs an evidence verdict), **BLOCKED** for `P` ids until Q2 is ruled |
| **S3** | his `\subsection{Tiers and reproducibility}` vs ours `Witnesses and reproducibility` | `new:697` / `main.tex:801` | the word `tier` in a formal heading (already ruled out family-wide) | ours | **MECHANICAL** |
| **S4** | the gloss sentence "This article has no Lean development of its own" vs the delivered `.lean` | `main.tex:617` vs §1.4 | a gloss that contradicts a shipped artifact; also the incoming file would make our existing `P` marks' provenance ambiguous (they belong to CW6, not to it) | cannot be decided from the diff — **Q2** | **BLOCKED** |
| **S5** | 12 new references need CSL records | §1.1.5 | missing records → `[?]` | author from the `\bibitem` text, verify titles/DOIs against Crossref, regenerate `.bib` | **MECHANICAL**, gate: `csl:check --strict` 0/0; individual records whose metadata cannot be confirmed → **BLOCKED** (listed, not guessed) |
| **S6** | derived documents that move with the marks/testrefs | `docs/counts.md`, `docs/generated/witness-inventory.md` | stale generated file fails `validate` first thing at rest | regenerate in the same commit as the change, never by hand | **MECHANICAL** |
| **S7** | his date/version block | `new:… \date{Working version, December 2026}` (identical to base) | a wall-clock date fighting `\builddate` and the selfcite token | never port | **MECHANICAL** |
| **S8** | 8 new results with numbers the suite does not yet assert (`15.15`, `4.484×10³²`, `7.105`, `108.89`, `93.737`, `0.0073`, `4.5×10⁻³⁹`, `0.301/0.632`, `1.112/0.874`, `118.88`, `1465.21`) | §1.2, §0.5 | manuscript prints numbers no in-repo test recomputes | port `G0`–`G7` into new test module(s), recompute from first principles, parse the manuscript where it states them | **MECHANICAL** (work), no author decision |
| **S9** | proposition renumbering 7–11 → 10–14 | §1.1.2 | none — all references are labels | no action; verify in the rendered PDF | **MECHANICAL** (verification only) |
| **S10** | cross-file: the `.lean` (2 compile errors, new `lean/` tree) and the `.md` (says it belongs to HCP) | §1.3, §1.4 | adopting either without a ruling creates infrastructure this repo has never had | **Q2, Q3** | **BLOCKED** |
| **S11** | the delivered script's placement | §0.2, `518fada` retired it | committing it re-opens the import guard and the deferral list | default: stays out, sha256 recorded here, its results ported as tests | **JUDGEMENT** (Q4) |
| **S12** | the front-matter legend `\noindent\textbf{Tiers.} \tier{P} proved; \tier{N} numerical; \tier{L} literature; \tier{R} reading.` (`new:51`, inherited from the base — our tree removed it) | `new:51` vs `main.tex:615` | an as-received W1 reintroduces a first-page four-class legend the family rejected; the alphabet is P and N only | drop it; the in-body gloss at the first mark stays the one definition (rule: never a first-page footnote/legend) | **MECHANICAL** |

**Counts:** 7 textual (6 MECHANICAL, 0 JUDGEMENT, 0 BLOCKED as written — C2/C6 carry mandatory
manual steps) · 12 non-textual rows (7 MECHANICAL, 2 JUDGEMENT, 3 BLOCKED).

### 3.3 The do-not-port list

1. `\date{Working version, December 2026}` and any version/date block of his.
2. `\begin{thebibliography}` (read, then dropped — records live in `citation.csl.json`).
3. The `Tiers` vocabulary: the `§ssec:repro` heading, "The script uses the tiers of this article",
   and the `Tiers:` front-matter legend (ours has no legend; the gloss is in the body).
4. `\code{penrose\_torre\_demostraciones.py}` and any script pointer or script version string.
5. The 15 mark suffixes of the criteria table (4 of them `L`/`R`) and all 28 `L`/`R` marks of his
   file, as marks — their citations and sentences stay.
6. His `\thebibliography`-era key spellings (`CW6`, `ART9`, `DL97`, `MS13`).
7. The delivered `.py` and the embedded `verifica_lambda.py` as tree files (unless Q4/Q3 rule
   otherwise) — their *results* are promoted into tests.
8. Nothing of his figures: there are none (`\includegraphics` = 0 in both versions).

---

## 4. The application order

Reused shape from the family's round-integration procedure: **W1 upsert as received →
W2 structural conversion → (W3 citations ∥ W4 Lean ∥ W5 figures) → W6 numerical port →
W7 witness migration → W8 close**. Parallel waves need disjoint files; `main.tex` has exactly
one writer at a time; subagents never commit — the parent re-runs every gate and commits.

> **Landing shape (W1) is the one open fork** — as-received (swap his `main.tex`, then re-apply
> the conversion) vs content-port (splice his 343 added lines into our shell). The fork is only
> W1; **W2–W8 are identical under either**, so this plan can be executed while the operator
> answers Q1. Our delta (`+400 −222`) and his (`+343 −19`) are the same order of magnitude, so
> neither shape is obviously cheaper; the standing rule favours as-received because it keeps
> author content and our fixes as separate commits.

### W0 — the plan (this report)

- **Files:** `docs/reports/20261216_MRG-002_incoming_author_provenance_merge_plan.md`,
  `docs/reports/README.md` index row (`MRG-002` was free; only `MRG-001` exists).
- **Commit:** `docs(reports): add the 2026-12-16 provenance diff and merge plan (MRG-002)`.
- **Gate:** the report's own numbers re-measurable from the commands in §0.
- **Manual:** the index row in `docs/reports/README.md` is written by hand (one table line).

### W1 — land the provenance

- **Ports:** the tex, as received; the sha256 of all four files (§0.2) recorded in the report's
  `Wave W1 — applied` section. The `.py`, `.lean`, `.md` enter only if Q2/Q3/Q4 say so
  (default: not committed; §3.2 S11).
- **Commit:** `feat(paper): add the 2026-12-16 author provenance to main.tex as received`
  (`feat`, not `chore` — a complete manuscript revision is new content and the type drives the
  minor bump; the alternative costs a different release number, Q9).
- **Gate:** `grep -c '^!' build/main.log` = 0 **after W2** (W1 alone leaves `\tier` undefined —
  this is expected and is why W2 follows immediately in the same session); at W1 the gate is
  byte-identity of the landed tex against the delivered sha256 content.
- **Risk:** low; no other file moves.
- **Manual:** copying the file by hand out of `~/Downloads` (the delivery name `penrose_clock_level (1).tex`
  never becomes a real file in the tree — it lands as `main.tex`).

### W2 — re-apply the structural conversion over his body

- **Ports:** amsart class + preamble (`main.tex:2–177`), frontmatter (`:205–259`), abstract,
  `\tableofcontents`, family link colours, Received/Version date line, **compatibility shims for
  his mark macros**: `\let\tier\witness` inside `\makeatletter…\makeatother` with the rationale
  comment citing the retirement at `main.tex:181–189` (his body calls `\tier` 76 times; our
  preamble defines it 0 times — measure before and after). The front-matter `Tiers.` legend
  (`new:51`) is dropped, not ported: the in-body gloss at the first mark remains the one definition
  of the alphabet. `longtable` is already loaded, no new package. **No counts regions to restore** (§2 I10). The `thebibliography` block is carried
  through untouched for W3 to read.
- **Commits:** `refactor(class)` for preamble/frontmatter, `fix(frontmatter)` for the date block,
  and any content correction he introduced that needs fixing first gets its own `fix(paper)`
  **before** both — never squashed into the conversion.
- **Gate:** `grep -c '^!' build/main.log` = 0; the undefined-key list declared (biblatex +
  manual block still standing ⇒ a missing record is a warning, not an error);
  `pnpm run counts:check` green; `pdftotext` shows no stray ` .` line on page 1.
- **Risk:** medium — this is the wave where his body meets our preamble for the first time.
- **Manual:** the preamble is rebuilt by hand as typed edits — nine of them: (1) the class line,
  (2) the unicode/mathtools/graphicspath/float block, (3) the xcolor + biblatex + hyperref block,
  (4) `\numberwithin`/`\newtheorem`, (5) the short title, (6) the four `\author`/`\address`/`\email`
  blocks in the manuscript's own order, (7) the body order abstract → keywords → `\maketitle`,
  (8) the `\tier` bridge (one line plus its rationale comment), (9) dropping the `Tiers.` legend.

### W3 — citations (∥ with W4, ∥ with W5)

- **Ports:** the 12 new CSL records authored from his `\bibitem` texts; the four key renames
  re-applied to every incoming site (mapping table first, then one commit per key, anchored to
  `\cite{…}`, non-citation tokens enumerated and asserted unchanged).
- **Commits:** `feat(citation): add the twelve references of the 2026-12-16 provenance`
  (precedent `26740fa feat(citations): add the 49 manuscript references`), then one
  `refactor(citations): rename <key> to <canonical>` per key (precedents `82310be`, `a248a58`).
- **Gate:** `pnpm run csl:check --strict` 0/0, `pnpm run validate` exit 0, `pnpm run build`,
  **`[?]` = 0 in the PDF**, zero `Citation … undefined` in `build/main.log`; the PDF text diff
  reported as bounded hunks.
- **Risk:** medium — biber fails silently on a missed key, so the gate is the PDF, not the log.
- **Manual:** writing 12 records by hand (title/author/year/container/DOI verified against
  Crossref; a chapter or an old journal issue may legitimately carry no DOI — recorded, never
  invented); grepping for the four old keys afterwards.

### W4 — Lean (∥ with W3; only if Q2 says yes)

- **Ports:** `lean/LifetimeSuperposition.lean`, `lean/lakefile.toml`,
  `lean/lean-toolchain`, `lean/lake-manifest.json` (copied from a sibling shell, Mathlib rev
  `a8754b18…`, toolchain `leanprover/lean4:v4.36.0-rc2`), the referent sweep
  (`package.json` `verify:lean` = `cd lean && lake build LifetimeSuperposition`, README pin
  lines, `docs/`), and the two compile fixes of §1.4 — **statements untouched, both fixes
  reported with their reason**.
- **Commits:** `feat(lean): add the LifetimeSuperposition corpus` (tree + wiring),
  `fix(lean): close the two compile errors of the delivered file`.
- **Gate:** `lake build` green; `grep -w sorry` = 0 (the header's "Sin sorry" claim is checked
  by the axiom probe, not by that grep); `#print axioms` over the file shows the family's
  expected set and no `sorryAx`; `pnpm run validate` still green.
- **Risk:** medium — a new surface in a repository that has never had one; also decides S2's
  `P` id supply and forces the gloss edit of I3.
- **Manual:** creating `lean/` and its three config files, adding `verify:lean` to
  `package.json` `scripts` and to the `verify` chain, README + `docs/` lines.

### W5 — figures: **no-op, recorded**

`\includegraphics` = 0 in base, theirs and ours; `images.files` = 0. No figure wave, no
`FIGURE_MD5` movement, no `docs/figures.md` edit. A round that changed no figure is a finding,
stated here so the next audit does not re-derive it.

### W6 — numerical port of the G results

- **Ports:** `G0`–`G7` as **new** test module(s) (`tests/test_g_gravity.py`, or two disjoint
  modules if split by agent), each test recomputing its figure from first principles and
  parsing the manuscript where the manuscript states it; the existing suite read for coverage
  that must not be duplicated (record the existing node id instead of re-asserting it); the
  `\testref` pins for the new `§ssec:gravity` prose added **in the same commit** as the tests.
- **Evidence to cross-check:** the shipped run log of §0.5 (`15.149`, `4.4838e+32`, `7.105`,
  `108.89`, `93.737`, `0.0073`, `4.5e-39`, `0.301/0.632`, `1.112/0.874`, `118.88`, `1465.21`)
  and, where the manuscript prints a value, the manuscript's own printed precision — a center the
  manuscript does not print is never typed into an assertion.
- **Commits:** `test(tests): port the G results of the 2026-12-16 provenance`;
  `fix(paper): cite the G tests from the manuscript` if the pins need a prose touch.
- **Gate:** `pnpm run verify:py` (68 + the new tests) green; `pnpm run validate` green;
  `PINNED_TESTREFS` updated in the same commit as the tex.
- **Risk:** medium — `G7` is a literature reading (`L`), so it gets a test only if a test can
  actually run; otherwise it is registered as a reading and carries no id.
- **Manual:** writing the assertions, choosing the node ids, editing the pinned frozenset.

### W7 — witness migration (earns its own report, `WIT-005` or the next free number)

- **Ports:** census → map → apply → verify over the **76** marks; the family map applied claim
  by claim (never blind replace): `L` (10) → mark deleted, adjacent `\cite` kept; `R` (18) →
  mark deleted; `P` (36) → `\witness[name]{P}` with the name from the sentence (ids from W4's
  corpus where Q2 adopted it, otherwise from the suite); `N` (12) →
  `\witness[\testref{earned-id}]{N}` with the test **run** before the id is written; the 13
  marks on brand-new lines each get a written verdict; the `\let\tier\witness` bridge and every
  remaining `\tier` call site removed in **one** commit; the gloss refreshed; the `C6` pin
  re-anchored; `§ssec:repro`'s `G` ids cited.
- **Commit:** `fix(paper): migrate the 76 incoming tier marks to the witness grammar` +
  `docs(witness): …` for the map report; the generated files (`docs/counts.md`,
  `docs/generated/witness-inventory.md`) move in the same commit.
- **Gate:** the four census/witness guards red after W1–W6 and green after this wave —
  `test_testref_set_is_pinned`, `test_no_section_number_citation`,
  `test_the_manuscript_does_not_name_the_script`, plus `inventory:check` and `counts:check`;
  `pdftotext` sweep for a stray `.` line after an own-line mark; the PyMuPDF colour sweep if
  any coloured macro is touched.
- **Risk:** high — this is the wave the operator has corrected twice before; junction
  decisions (`P … ; N …`) are read site by site, never regex-swapped.
- **Manual:** every judgement row of the map (the 13 new sites), the pin re-derivation in C6,
  the gloss sentence (blocked on Q2).

### W8 — close

- **Ports:** nothing new. Counts, inventory, `docs/` prose that states a number, the
  `Wave Wx — applied` sections appended to this report, the decision log entries.
- **Commits:** `chore(build): re-render …` (one per render, artifacts alone), `docs(reports):`
  for the applied rows and the `WIT` report.
- **Gate:** `pnpm run validate` exit 0 **at rest** (twice, with the tree clean between runs),
  `pnpm run build` → `grep -c '^!' build/main.log` = 0, `Overfull` ≈ baseline,
  `[?]` = 0, `lake build` green (if W4 ran), PDF page count and printed proposition numbers
  checked against §1.1.2 (10–14 after `prop:halfcell`), `git status` clean.
- **Manual:** the release probe is read-only
  (`pnpm exec release-it --release-version --ci --github.skipChecks`) — `release:dry-run`
  mutates the tree and is not run.

**Coverage audit runs at REST, after W8**, never mid-flight; a fresh-eyes pass re-measures every
number this report quotes against the tree before anyone trusts it.

---

## 5. Open questions for the operator

| # | question | why it cannot be answered from the diff | recommendation |
|---|---|---|---|
| **Q1** | **Landing shape for W1**: swap his `main.tex` as received and re-apply the conversion, or splice his +343 lines into our shell? | both are legitimate; the skill records both shapes and says only W1 differs | as-received (history shows author content and our fixes as separate commits); W2–W8 are written for either |
| **Q2** | **Does `LifetimeSuperposition.lean` enter this repository?** It is this paper's companion by its own docstring, but adopting it means a new `lean/` tree, `verify:lean` wiring, two compile fixes, **and rewriting the gloss sentence "This article has no Lean development of its own" (`main.tex:617`)**; it also supplies no id for any `P` mark we already carry (they belong to CW6) | the diff says nothing about intent; the file is the only one of the four addressed to this paper's proofs | rule before W4; if yes, the gloss changes in the same wave as the file lands |
| **Q3** | **Where does the ART9 note enter?** Its own line 5 says *"Este documento es el traspaso a HCP"* — i.e. its destination is `09-hcp`, not `08-sp-clock`; and its `verifica_lambda.py` exists only as a quoted listing | a document can be a handoff *and* evidence for our `G5(iii)`/`D7` claims | decide: `docs/reports/` of 08 (as a carried handoff), `09-hcp`, or nowhere in git (sha256 only); and whether `verifica_lambda.py` is shipped as a file anywhere |
| **Q4** | **Does the delivered `penrose_torre_demostraciones.py` enter the tree again?** It was deliberately `git rm`'d in `518fada` and the suite reimplemented its claims; committing it re-opens the import guard and the deferral list | the round ships it, our tree retired it | keep it out; its sha256 is in §0.2 and its 8 new results are promoted as tests in W6 |
| **Q5** | **Where do the `P` ids for the 13 new gravity marks come from** — the incoming Lean file (Q2), the suite (a test that runs), or an adjacent `\cite` for the literature-side ones? | an id must be earned by an artifact that exists *in this repository* | decide with Q2; no id is ever invented |
| **Q6** | **The 28 `L`/`R` marks** (10 `L`, 18 `R`): the family alphabet is `P` and `N` only, and the map says delete those marks (keep the citations). Confirm that this applies to the author's *own* new marks too, not only to inherited ones | his file reintroduces classes the family removed from this manuscript | apply the map (mechanical), but list the 28 sites in the `WIT` report for his review — he asks "where did this come from?" for every mark he does not recognise |
| **Q7** | **Metadata for the 12 new references**: which may ship without a DOI (`BH86`, `HS98`, `Str98`, `Sak68`, `RS05`, `Reu98`, `Lit04`, `Car86` are the likely ones), and is a preprint/arXiv id acceptable where the print issue has none? | the `\bibitem` text is not a registry record | verify each against Crossref; record every unconfirmed record as `BLOCKED`, never guess |
| **Q8** | **Is there also a git-side incoming merge?** Our tree is 6 commits ahead of `origin/main` (`612fe26`), and `git log origin/main ^HEAD` is empty; no `git fetch` was run for this plan | the delivery arrived as four files, like every previous round | confirm no branch is waiting; if one exists, this report is re-measured against it (a newer provenance re-plans, never resumes a stale plan) |
| **Q9** | **Release consequence of W1**: `feat(paper)` makes the next manual release a minor bump (`v0.4.0`); the repository's first landing used `chore: add manuscript sources as received` | commit type is an operational choice with a version cost | follow the round-integration rule (`feat`); say so in the `Wave W1 — applied` section |
| **Q10** | **Abstract and "ten results"**: his introduction now claims ten results and a second purpose (gravity), while the abstract still describes only the first | the abstract is his text and he did not touch it | bring-up list for the principal author: does the abstract gain the gravity results? Never edited in his absence |

### Bring-up list for the principal author (ambiguous intent, not decided here)

1. `§ssec:repro` still says the numbers are "generated by the script"; our contract says the
   suite recomputes them. We keep our sentence (rule) — he should know the paragraph reads
   differently from his.
2. His replacement of the scale-operator sentence (C5) **drops `\cite{ART9}` and the "constant
   `m_0`, left free there" clause**; taken as his intent, but it is a deletion of his own earlier
   text and is listed for review.
3. "The results are ten" vs the abstract, which enumerates only the first purpose's results (Q10).
4. The header table of the Lean file names a declaration `couplings` that does not exist in the
   file (§1.4) — his docstring to correct, not ours to patch silently.

---

## 6. Applied — the wave record (written by W8, 2026-12-17)

§4's own rule: the applied state of this plan is written **into** it,
never into a separate celebratory document. Each wave below names what
landed, the commit that carried it, the gate it closed and the questions
of §5 it answered. Nothing in §0–§5 is rewritten — §6 records, it does
not re-plan — and no question the operator ruled is opened again.

### W0 — the plan — applied, `67d439c`

- **Landed:** this report and its `docs/reports/README.md` index row,
  both in `67d439c` (so the W0 footer's "left as W0's manual step" was
  already discharged by W0's own commit; the row is in the index today).
- **Gate closed:** §0's numbers re-measurable from its own commands —
  the four delivered sha256s, the `+343 −19` tex diff, the twelve new
  references, the 978-line corpus and the numeric no-change proof of
  §0.5 were all re-read at the close, unchanged.
- **Questions:** none yet; W0 poses §5's ten.

### W1 — land the provenance — applied, `74a1a90`

- **Landed:** the delivered `main.tex` (sha256 `66977cb6…`, §0.2) with
  our shell re-applied by hand — the **as-received** shape, per the
  operator's **Q1** ruling; the abstract extended per **Q10** to cover
  the two purposes and the ten results.
- **Commit type:** `feat(paper)`, per **Q9** — the next manual release
  is therefore a minor bump (`v0.4.0`), stated here as Q9 requires.
- **Gate:** byte identity of the received body against §0.2's sha256,
  recorded in the commit; the expected reds at this wave (build exit 1
  with 77 undefined `\tier`, validate exit 1, pytest 3 failed / 67
  passed) were reported in the commit message, never silenced.

### W2 — re-apply the structural conversion — applied, `92e4bc1`

- **Landed:** the `\let\tier\witness` bridge with its rationale comment,
  the page-1 `Tiers.` legend dropped (§3.3 do-not-port #3), conflicts
  C1/C3/C4/C5 taken as theirs (byte-identical to the delivered tex).
- **Gate closed:** build exit 0 with `grep -c '^!' build/main.log` = 0
  (77 undefined control sequences → 0); `counts:check` and
  `inventory:check` green; `validate` exit 1 **with exactly the three
  expected reds** (C2 script name, C6 pins, V2 anchor), owned by W6/W7
  and reported as such.
- **Questions/records:** C5's two dropped items — `\cite{ART9}` and the
  "constant `m_0`, left free there" clause — recorded for the author:
  **bring-up item 2**.

### W3 — citations — applied, `b715b28`, `6e96adf`, `16c052b`, `5968bab`, `a6ff311`

- **Landed:** the twelve new records (`feat(citation)`), then the four
  renames as four atomic `refactor(citations)` commits — CW6 →
  gonzalez26cw (43 cite sites), ART9 → gonzalez26ds (69), DL97 →
  DeserLevin1997 (2), MS13 → MaldacenaSusskind13 (1) — each with its
  non-cite token enumeration asserted unchanged.
- **Gate closed:** `csl:check --strict` 61 items / 0 errors / 0
  warnings; `[?]` = 0 in the PDF and zero `Citation … undefined` in
  `build/main.log` (both re-measured at W8).
- **Questions:** **Q7 answered** — every one of the twelve was
  registry-confirmed against Crossref/INSPIRE before it was written;
  `Sak68` ships without a DOI behind an honest note naming the rejected
  surrogates, `CMO24` carries its key/venue-year note; no nulls, no
  guessed DOIs, no `BLOCKED` row.

### W4 — Lean — applied, `99e7a52`, `0e3642a`, `48cc38b`

- **Landed:** the corpus (981 lines, 153 declarations, 0 sorry / 0 axiom
  / 0 unsafe) with `lakefile.toml`, `lean-toolchain` and
  `lake-manifest.json` on the family pin, `verify:lean` in the verify
  chain, the two compile fixes of §1.4 (statements untouched, both
  reasons reported), and the gloss rewritten in the same wave.
- **Gate closed:** `pnpm run verify:lean` exit 0 ("Build completed
  successfully (18248 jobs)"), 0 `sorry`, `#print axioms` =
  `[propext, Classical.choice, Quot.sound]` with no `sorryAx`;
  `grep -w sorry lean/LifetimeSuperposition.lean` = 0.
- **Questions:** **Q2 = yes** (operator ruling: the file enters,
  reviewed and polished first), which also fixes **Q5**'s id supply for
  the `P` marks the corpus states, and closes **bring-up item 4**
  (`0e3642a` named the declarations §13 actually holds instead of the
  nonexistent `couplings`).

### W5 — figures — no-op, re-measured at W8

`\includegraphics` = 0 in `main.tex` (re-measured 2026-12-17),
`images.files` = 0: no figure wave, no `FIGURE_MD5` movement, no
`docs/figures.md` edit. A round that changed no figure is a finding; it
still holds after the merge.

### W6 — numerical port of the G results — applied, `775f1fc`

- **Landed:** `tests/test_g_gravity.py` (one test per result G0–G7),
  the eleven declared slacks of the G block in
  `tests/src/spclock/constants.py`, the nine `\testref` sites of the
  eight results, and the eight `PINNED_TESTREFS` additions — the four
  surfaces in one commit, because the contract asserts exact set
  equality.
- **Gate closed:** the suite stood at 75 passed / 3 failed — the three
  reds W7 closes; `counts`, `inventory:check` and `csl:check` green;
  build exit 0 with `grep -c '^!'` = 0.
- **Questions:** **Q4 = keep the delivered script out** (operator
  ruling), implemented literally: no `.py` in the tree, every test
  copies the file's formulas and cites its lines and sha256
  (`97d4590f…`) in the docstring, so nothing imports or opens it.

### W7 — witness migration — applied, `eb5b286` (the map) + `c5f22a5` (the prose)

- **Landed:** WIT-005 step 1 (the map) and step 2 (the prose): 72 marks
  dispositioned by class — 9 `L` and 17 `R` deleted with the adjacent
  `\cite` kept, 35 `P` bracketed by a name of
  `lean/LifetimeSuperposition.lean` or a suite test (prose with the
  cite kept where no artifact owns the claim), 11 `N` carrying a run id
  (the 15 marks of the `K1`–`K8` criteria table sit inside those class
  totals and were removed whole with the header's `; tier` half, DEC-001
  G2, §3.1 C3);
  the 52 pins re-anchored into the sentences WIT-005 §C recovered; the
  bridge and every `\tier` call site removed in one commit
  (`grep -c '\tier' main.tex` = 0); `docs/counts.md` and
  `docs/generated/witness-inventory.md` regenerated in the same commit
  (69 occurrences, 60 distinct ids).
- **Gate closed:** the guards this plan names are green —
  `test_testref_set_is_pinned` (`only in tex: []`, `only pinned: []`),
  `test_the_manuscript_does_not_name_the_script`,
  `test_no_section_number_citation` (which never went red), plus
  `inventory:check`, `counts:check` and the `pdftotext` sweep for a
  stray period line; pytest 78 passed / 0 failed.
- **Questions:** **Q5 answered** — every bracket names an artifact that
  exists in this repository, or the mark becomes prose; no id was
  invented. **Q6 answered** — the map was applied to the author's own
  new marks as well, and every `L`/`R` site he may not recognise is
  listed for his review in WIT-005 §B.1–§B.2 (9 `L` + 17 `R` in that
  report's census of the landed body; §5's 28 counted the delivery
  before W2).
- **Bring-up item 1** lands here: C2 applied — our `§ssec:repro`
  sentence stands with only his `G` delta ported, and the delivered
  script's name is gone from the manuscript.

### W8 — close — applied by this section's commit

- **Landed:** `0a59439 chore(metadata)` (the two date fields restored
  to the released 2026-12-15, every other byte of `CITATION.cff` and
  `.zenodo.json` untouched — the 61 references and the abstract as they
  stand); `effab04 chore(build)` (the final render); this §6, the
  `WIT-005` index row, the `MRG-002` status row and the two README
  refreshes (`docs(reports)`).
- **Gates at the close:** `pnpm run validate` exit 0 twice in a row on
  the committed tree; `uv run pytest tests/ -q` 78 passed / 0 failed;
  `pnpm run build` exit 0, 28 pages, `grep -c '^!' build/main.log` = 0,
  0 `Overfull`, `[?]` = 0 in the PDF; `counts` 69/60;
  `inventory:check` green; `csl:check` 61/0/0; `verify:lean` exit 0;
  `grep -c '\tier' main.tex` = 0; `git status --porcelain` empty.
- **Idempotence, measured:** a second `pnpm run build` on the committed
  tree reproduced **every tracked byte** — `build/document-v0.3.0.pdf`
  and `checksums.txt` byte-identical (sha256 `a391c829679bc6a7c3f9d6400f42530bdc03bbdbc6457cf058df5fd61497d88a`) —
  and moved **only** the two date fields back to the render day
  (`CITATION.cff`, `.zenodo.json`), which are then restored per the
  operator's ruling: the render day does not move a released record's
  date. That two-line roll is the whole of DEC-002's open surface —
  Option A (approved, implementation gated on its open Q4) removes it —
  and it is why this close needed `chore(metadata)` before
  `chore(build)`.
- **Questions:** **Q8 measured at the close** — `git log origin/main
  ^HEAD` is empty, a read-only `git fetch --dry-run` found nothing new,
  and `main` sits ahead of `origin/main` with nothing pushed: no branch
  was waiting, so no re-measurement against a newer provenance was
  needed.

### §5's ten questions, one row each

| # | answered by | outcome |
|---|---|---|
| **Q1** | operator, applied at W1 (`74a1a90`) | **as-received**: swap the delivered tex, re-apply the shell by hand; W2–W8 were written for this shape and ran under it |
| **Q2** | operator, applied at W4 (`99e7a52`, `48cc38b`) | **yes** — `LifetimeSuperposition.lean` enters, reviewed and polished first; the gloss sentence changed in the same wave, as the plan requires |
| **Q3** | operator, ruled 2026-12-18 — **functionally covered in 09-hcp**, nothing to carry into 08 | the note's own destination («el traspaso a HCP») carries every claim: `main.tex:1728–1756` (L2 sign control, L3, L4a), `:1771–1775` (L1 route 2 → w=−1), `:2857` (L1 route 1), `:1706` (Λk norm), `:1784` (H2), `:3076–3088` (F8-by-overdetermination) — landed by the author's own round in `9fe99f7` (2026-12-17) — with the nine checks as T312–T331 in `reproduce_hcp_v1.py:6305` and the suite; 08 keeps only its LT-side G5(iii)/D7/C5 (`main.tex:1331/:859/:1166`). Open residue: depositing the note itself as `09-hcp/docs/reports/20261215_handoff_art9_lambda.md` (owner: 09's session) and whether `verifica_lambda.py` ever ships as a file — family precedent says no, the suites recompute it; the author-flagged §4.5/§4.6 pointer mismatch and L4-as-candidate travel with 09's handoff |
| **Q4** | operator, applied at W6 (`775f1fc`) | **keep it out**: `penrose_torre_demostraciones.py` stays uncommitted (it was `git rm`'d in `518fada`); its eight new results live as tests, its sha256 in §0.2 |
| **Q5** | W7 (`c5f22a5`), from W4's corpus | ids come from artifacts that exist **in this repository** — declarations of the Lean corpus or suite tests; where neither owns the claim the mark becomes prose with its cite; no id invented |
| **Q6** | W7 (`c5f22a5`) | the family map applied to the author's own new marks too (mechanical), and every `L`/`R` site is listed for his review in WIT-005 §B.1–§B.2 — 9 `L` + 17 `R` in that report's census of the landed body (§5's 28 counted the delivery before W2) — he asks "where did this come from?" for every mark he does not recognise. **Operator ruling 2026-12-18**: the unsupported marks go back to **prose** in the manuscript (not merely listed) and only **P/N** return as supported witnesses — an ownership + prose-consistency task that must read in context (never same-line scripting); dispatched as its own wave |
| **Q7** | W3 (`b715b28`) | all twelve registry-confirmed before landing; `Sak68` carries no DOI behind an honest note; `csl:check` 61/0/0; nothing recorded `BLOCKED` |
| **Q8** | measured at W8 | no incoming branch: `git log origin/main ^HEAD` empty, nothing fetched that changed a ref, `main` ahead and **not pushed** |
| **Q9** | operator, applied at W1 (`74a1a90`) | `feat(paper)` — the round-integration rule; the next manual release is a minor bump (`v0.4.0`), stated here as Q9 asks |
| **Q10** | applied at W1 (`74a1a90`) | the abstract was extended to cover the two purposes and the ten results, so it and the introduction's "ten results" claim now agree; his abstract was edited only on that ruling |

### The four bring-up items, as they stand

| # | item | outcome |
|---|---|---|
| 1 | `§ssec:repro` still says the numbers are "generated by the script"; our contract says the suite recomputes them | **closed by W7** (`c5f22a5`, C2): our sentence stands, only his `G` delta was ported, the script's name is gone — recorded here so he knows his paragraph reads differently from his own |
| 2 | his C5 rewrite drops `\cite{ART9}` and the "constant `m_0`, left free there" clause | **recorded, not decided** (W2 `92e4bc1`): taken as his intent, listed for his review — it is a deletion of his own earlier text |
| 3 | "The results are ten" vs the abstract | **closed by W1** (`74a1a90`, which records "the abstract extended per Q10 to cover the two purposes and the ten results") |
| 4 | the Lean header table names `couplings`, which does not exist in the file | **closed by W4** (`0e3642a`): the §13 row now names the declarations the file actually holds (`gcoup`, `lcoup`), the author's docstring corrected in the open |

### Standing handoff — the nine unresolved items of WIT-005 §G

W8 closes the merge, not these. Each item is carried forward with the
question that settles it, so nothing disappears with the close; the
report that raised them is `20261216_WIT-005_marks_and_pins_reapplication.md`
§G and this table is its copy at the handoff.

| # | item | the question that settles it | to |
|--:|---|---|---|
| 1 | Six `PART` `P` rows: `774` (firewall/ensemble), `794` (rotation, nested diamonds), `817` (isometry `V†V=1`), `1254` (item (i) `k = T K`), `1299` (Poisson law, horizon radius), `1488` (no test by design) | for each row: narrow the clause, ask for a declaration in the corpus, or take prose? | operator |
| 2 | `886` thin shell: this pass says `PART`, `WIT-003` §6(d) said `OK` (the test asserts the law at `d = 6R` only; the sentence claims all `d ≥ 2R`) | is one instance of a stated law `OK`, or `PART`? The verdict decides whether the sentence is narrowed or the test extended | operator |
| 3 | `V1` figure `0.23\%` → `0.2\%` (his rewrite, in the same sentence as `V2`; the test passes at half the precision) | is `0.2\%` intended (then the test docstring that quotes `0.23\%` is corrected), or a rounding slip (then the figure returns)? | author |
| 4 | `1201` confinement: `N` with no id — `WIT-004` §6 offers Option A (`\witness[colour_gap_pos]{P}~in~\cite{gonzalez26cw}`) and Option C (prose) | Option A, B or C? (the residual mismatch of A stays visible either way) | operator |
| 5 | `794`, `817`, `1254`, `1299` — do the local declarations really own those imported claims? | confirm each bracket, or take prose until the correspondence is written down? | author |
| 6 | `body_heat :743` is docstringed "Proposition 7 (iii)" and was mapped to `prop:local (iii)` | is `prop:local` Proposition 7? (`grep -n "prop:local" main.tex` against the built PDF settles it) | operator |
| 7 | the corpus header table has no `Imp. 6` row (`lean/LifetimeSuperposition.lean:17-35`) | is imported statement 6 (`imp:weld`, `main.tex:821`) meant to be formalised? It decides whether `828` stays prose | author |
| 8 | three wording rows that are not pure deletions: `1124` (`That reading is \tier{R}.` → `That is a reading.`), `1299` (the `L` clause names Jacobson with no cite), `1420` (the `L` clause lost its `Kie26`) | approve the supplied wording, or write his own? | author |
| 9 | `k = 0` at the time of the map: the gloss promised marks carrying identifiers while none did | after step 2, does the gloss keep its promise (all marks named) or is it re-worded? | author |

Four items are the operator's (1, 2, 4, 6), five the principal author's
(3, 5, 7, 8, 9). Q3 of §5 — where the ART9 note enters — travels with
them as the tenth open question of this round.

---

*Measured 2026-12-16 from `ee6a500` and the four delivered files; every count in this report is
reproducible from the commands in §0. Written as W0: this report was the only repository file
touched, and the `MRG-002` index row of `docs/reports/README.md` was left as W0's manual step —
it landed with W0's own commit `67d439c`. §6 records what every wave did to the tree since, up
to and including its own close on 2026-12-17. No source file was touched by W0.*
