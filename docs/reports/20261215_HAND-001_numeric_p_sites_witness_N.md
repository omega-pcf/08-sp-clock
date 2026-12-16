# HAND-001 — the ten numeric `P` sites become `N`: handoff to the main author

| Field | Value |
|---|---|
| **id** | `HAND-001` |
| **title** | Reclassification of the ten own-claim `P` sites whose only artifact is a numeric check, surfaced to the main author |
| **status** | **ruled** — to be applied by W5; the requirement it completes is closed |
| **date** | 2026-12-15 |
| **version** | 1.0 |
| **scope** | What was ruled, the ten sites it touches, what changes and what never does; nothing here is applied yet |

## 1. The ruling (the operator's words)

> «bien, pues si son numerical hay que cambiar el tipo de witness a N y eso en
> particular estos los pone en un reporte de handoff para surface eso a main
> author, con ello esta completo el requerimiento»

Read as: where the only artifact that recomputes a claim is **numeric**, the witness
type changes to **`N`**; the ten sites are recorded in this handoff so the main author
sees the reclassification; with this the requirement is complete.

This supersedes the deferral recorded in `DEC-001` §2, which had listed these sites for
the operator instead of deciding them, because a class change is exactly what the A.3
ruling forbids **without being asked**. It has now been asked and given.

## 2. What changes — the ten sites

Current `main.tex` lines (post-W1/W2); the bracket takes the id of the test that
recomputes the statement, whose final selection is W3's binding reading.

| line | statement | tests that recompute it (WIT-002) | class before → after |
|--:|---|---|---|
| 880 | `prop:orth` — $F_t=4p(1-p)E^2/\hbar^2$, minimum at $t=\pi\hbar/E$ | `test_fisher_information_of_two_branches_is_4p1_minus_p`, `test_orthogonalisation_time_is_pi_hbar_over_gap` | `P` → **`N[…]`** |
| 915 | `prop:clausius` — $E_G^\infty=\tfrac35 T_R S_{BH}=\tfrac35 T_{GH}(\sigma_R)S(\sigma_m)$ | `test_separated_branches_energy_is_three_fifths_tr_sbh`, `test_size_level_energy_is_three_fifths_tgh_s` | `P` → **`N[…]`** |
| 981 | `eq:bits` — $\Delta S=\Mpcf E_G/u=E_G/T=S(\sigma^*_u)$ | `test_clock_level_energy_equals_shifted_epsilon`, `test_unit_shift_is_101_78_levels`, `test_delta_s_bits_match_the_shifted_level` | `P` → **`N[…]`** |
| 1016 | `prop:halfcell` — $r_s\ge\ell/2\iff m\ge m_P/2\sqrt2=7.69\,\mu$g | `test_horizon_saturates_the_area_law_at_planck_over_2sqrt2`, `test_half_cell_threshold_is_pi_over_two_bits` | `P` → **`N[…]`** |
| 1045 | $H(\sigma)=\sqrt2\,\golden^{-\sigma/2}$ descends the tower as the colour gap does | `test_the_two_temperatures_of_the_tower_differ` (bound by content — no docstring names this line) | `P` → **`N[…]`** |
| 1054 | `eq:gapratio` — $\Delta_{colour}/T_{GH}=2\pi^2/\sqrt{\Mpcf}=2.397$ | `test_colour_gap_over_temperature_is_level_independent`, `test_gap_ratio_equals_two_pi_squared_over_root_mpcf` (already cited in the sentence as PG4/PG5) | `P` → **`N[…]`** |
| 1079 | `prop:bridge` — $T(\sigma_1,\sigma_2)$ exceeds one downward, $\to S_1/S_2$ | `test_bridge_ratio_in_bits_is_the_entropy_sum` (bound by content) | `P` → **`N[…]`** |
| 1110 | `prop:fragment` — the short-time laws ($\tau_F$, $R(t)$, the pair ratio) | `test_kiely_fisher_is_four_times_distinguishability`, `test_redundancy_is_floor_of_2t2_over_tau_d2`, `test_half_the_environment_records_at_tau_d`, `test_golden_partition_gives_the_record_to_the_larger` | `P` → **`N[…]`** |
| 1150 | `prop:page` — the deficit $\tfrac12e^{S_A-S_B}$ under $f_A\le\tfrac12$ | `test_page_condition_is_the_half_threshold` | `P` → **`N[…]`** |
| 1196 | `prop:bulk` — $\sum_{j\le k}S(\sigma_0+j)=S(\sigma_0+k+2)-S(\sigma_0+1)$ | `test_bulk_below_a_level_fits_the_area_count` | `P` → **`N[…]`** |

Form after the change: `\witness[\testref{id}]{N}` — the mark names the test that owns
the numerical check, the family's own definition of `N`.

## 3. What does NOT change

- **The claims.** Every statement above keeps its wording, its quantifiers and its
  scope; no proposition becomes weaker, stronger or different.
- **The proofs in the text.** Seven of the ten sit in front of a `\begin{proof}`
  (882, 917, 984, 1018, 1081, 1112, 1198) and the proofs stay exactly as they are:
  the manuscript still derives each result; what changes is only the *evidence class of
  the mark*, which said `P` while no symbolic or kernel artifact backs it.
- **The evidence already printed.** The result-ids and `\testref`s these sentences
  carry (I.3, C2, R1.4, R2.1, R3.5, V3, D6, R6.1, R6.2, PG4, PG5, U2–U5) stay where
  they are.
- **Nothing outside the mark**: no figure, no citation, no test id, no macro.

## 4. Why the class moves (the reasoning the main author is being handed)

1. The family defines `N` as the class of a **bounded numerical observation** — a
   float assertion against a declared slack — and `P` as a **named, checked proof**
   artifact (a Lean declaration, or the manuscript's own `[S]`: a proof checked
   *symbolically*).
2. WIT-002 classified all ten as `NUMERIC`: their tests assert floats with declared
   slacks (`sp.*` on symbols never occurs). The manuscript's own mapping at
   `main.tex:790` — *«the `[S]` of an identifier, a proof checked symbolically, is
   `P` here»* — therefore does not cover them.
3. A mark whose bracket names nothing asserts proof with no address to check, which is
   the defect the witness device exists to remove. Under the operator's functional
   requirement (ownership + coverage of correctness), the owner of these ten claims is
   the text's own proof, and the recomputation that exists is numerical → `N`, named.
4. The alternative — leaving `P` bare — would keep an untraceable claim; the other
   alternative — prose — was the report's default, and the operator chose the named
   `N` instead, which is strictly more informative: the reader is told *how* the
   statement is checked and can go to the test.

## 5. State of the requirement

With this ruling every one of the 30 `P` sites has a disposition:

| group | n | disposition |
|---|---:|---|
| imported, coverage `COVERS` (line 682) | 1 | `\witness[<decl>]{P}~in~\cite{gonzalez26cw}` |
| imported, `PARTIAL` / `NOT-FOUND` | 6 | prose (DEC-001) |
| own, symbolic check | 3 (806, 948, 1215) | `\witness[\testref{id}]{P}` |
| **own, numeric check** | **10** | **`\witness[\testref{id}]{N}` — this handoff** |
| own, no test | 2 (790, 1178) | prose (G4 / G18) |
| legend (260) / criteria table | 1 + 7 | deleted (G1 / G2) |

Remaining execution: W3 (the binding reading that picks THE id per bracket) → W5
(apply every ruling in one editing pass, with the pinned set updated atomically) →
`chore(build)`. The `ART9` cite-id rename (Puerta A) rides as its own mechanical wave.

## Related documents

- `20261215_WIT-001_tiers_to_witness_migration_map.md` — the gates these rulings answer.
- `20261215_WIT-002_witness_names_and_cite_ids.md` — the artifact classification behind §2.
- `20261215_DEC-001_wit001_author_rulings.md` — the operator's rulings, §2 now superseded here.
