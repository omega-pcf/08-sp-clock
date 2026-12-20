import Mathlib

set_option linter.style.longLine false

/-!
# The lifetime of a superposition as the clock of a level — Lean companion

Single Lean file for the paper *The Lifetime of a Superposition as the Clock of a Level* (LT).
It proves the mathematics the paper uses: the identities of the tower, the algebra and analysis
behind each proposition, and the finite or closed-form facts that the script checks symbolically.

Numbering follows the compiled paper (received 15 December 2026):
Imported statements 1–8, Propositions 1–14, Corollary 1.

## What is formalised here, by place in the paper

| Paper                                     | Section of this file                                   |
|-------------------------------------------|--------------------------------------------------------|
| Imp. 1 (levels), eq. (intro-three)        | §1 `eps0_mul_Mpcf`, `eps_mul_tau`, `eps_eq_T_mul_S`, `S_mul_tau` |
| Imp. 2 (modulus)                          | §2 `product_iff`, `modulus_not_product`                |
| Imp. 3 (units, area, patches)             | §3 `radius_level`, `area_law_sphere`, `Lam_eq_three_H_sq`, `M_mul_T` |
| Imp. 4, Prop. 10 (bridge)                 | §4 `bridge_trans`, `bridge_inv`, `bridge_bits`, `one_lt_bridge` |
| Imp. 5 (observer, threshold)              | §5 `fisher_time_eq_iff`, `cramer_rao_half`             |
| Imp. 7 (throat, saturation)               | §6 `saturation`, `S_sat`, `radius_sat`, `lambda_d_eq_six_iff` |
| Imp. 8, Cor. 1 (boundary theory)          | §7 `ring_heat_kernel`, `anomaly_iff`, `cardy_iff`, `ring_area_law`, weight thresholds |
| §3.2 (ball), Prop. 3, Prop. 4             | §8 `ball_continuous_at_contact`, `ball_inner_energy`, `ball_outer_energy`, `two_level_form` |
| §3.3 (levels of a body), §4.4, Prop. 5    | §9 `level_of_radius`, `clock_level`, `period_of_clock_level` |
| Prop. 6 (half cell)                       | §10 `eps_sat`, `half_cell_iff`, `horizon_level_threshold` |
| Prop. 1, §4.1 (phase, orbits)             | §11 `phase_dt`, `phase_dz`, `cubic_term`, `planar_dilatation`, `held_temperature`, `acc_shift`, `kms_period` |
| Prop. 2 (time with its constant)          | §12 `overlap_sq`, `overlap_at_half_turn`, `orth_iff`, `fisher_le_one` |
| §4.6, Props. 7–9 (gravity on the scale)   | §13 `held_generator`, `sds_first_law`, `newton_constant_from_area`, `gcoup`, `lcoup` |
| Props. 11–12 (fragments, Page)            | §14 `disjoint_fragments_bound`, `record_ratio`, `golden_fractions`, `page_condition` |
| Prop. 13 (bulk)                           | §15 `bulk`                                             |
| Prop. 14 (throat converges)               | §16 `affine_parameter`, `proper_distance_unbounded`, `kretschmann` |
| §4.5 (confinement), §5.4 (two counts)     | §17 `gap_ratio`, `higuchi_ratio`, `counts_ratio`       |

## What is not formalised here, and why

* Readings [R] and statements taken from the literature [L] (Bisognano–Wichmann, Unruh,
  Jacobson's argument, Page's theorem, the law of Kiely et al., Brown–Henneaux, Strominger):
  they are physics or cited theorems, not mathematics proved in the paper.
* Numbers [N] (e.g. 4.6032, 101.78, 7.105, 583.79, the Table 1 times): computed by the script.
* Tensor computations on concrete metrics (Ricci of the throat, of the S⁴ and dS₄ forms, the weak
  field R₀₀ = ∇²Φ) and the c → ∞ expansion of Prop. 1: checked symbolically by the script
  (results H2, I.2, G4). The algebraic cores of these steps are proved here.
* The full verification that ψ = Λ⁻¹Ψ solves the Schrödinger equation (Prop. 1): only the two
  derivatives of the phase on which the cancellation rests are proved here.
-/

open Real MeasureTheory Filter Topology Set

noncomputable section

namespace Lifetime

/-! ## 0. The golden ratio -/

/-- The golden ratio. -/
def phi : ℝ := (1 + √5) / 2

lemma sqrt5_sq : (√5 : ℝ) ^ 2 = 5 := Real.sq_sqrt (by norm_num)
lemma sqrt5_nonneg : (0 : ℝ) ≤ √5 := Real.sqrt_nonneg 5

lemma phi_sq : phi ^ 2 = phi + 1 := by
  unfold phi; linear_combination sqrt5_sq / 4

lemma sqrt5_gt : (2.236 : ℝ) < √5 := by nlinarith [sqrt5_sq, sqrt5_nonneg]
lemma sqrt5_lt : √5 < (2.2362 : ℝ) := by nlinarith [sqrt5_sq, sqrt5_nonneg]

lemma phi_gt : (1.618 : ℝ) < phi := by unfold phi; linarith [sqrt5_gt]
lemma phi_lt : phi < (1.6181 : ℝ) := by unfold phi; linarith [sqrt5_lt]
lemma phi_pos : 0 < phi := by linarith [phi_gt]
lemma one_lt_phi : 1 < phi := by linarith [phi_gt]
lemma phi_lt_two : phi < 2 := by linarith [phi_lt]
lemma phi_ne_one : phi ≠ 1 := ne_of_gt one_lt_phi
lemma log_phi_pos : 0 < Real.log phi := Real.log_pos one_lt_phi
lemma phi_rpow_pos (x : ℝ) : 0 < phi ^ x := Real.rpow_pos_of_pos phi_pos x

lemma phi_rpow_mul_neg (x : ℝ) : phi ^ x * phi ^ (-x) = 1 := by
  rw [← Real.rpow_add phi_pos]; simp

/-- `(φ^(x/2))² = φ^x`: a level is a scale, its radius goes as `φ^(σ/2)`. -/
lemma phi_half_sq (x : ℝ) : (phi ^ (x / 2)) ^ 2 = phi ^ x := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul phi_pos.le]; congr 1; push_cast; ring

lemma sqrt2_sq : (√2 : ℝ) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
lemma sqrt2_pos : (0 : ℝ) < √2 := Real.sqrt_pos.mpr (by norm_num)
lemma sqrt3_pos : (0 : ℝ) < √3 := Real.sqrt_pos.mpr (by norm_num)

/-! ## 1. The levels and their clocks (Imported statement 1, eq. (intro-three)) -/

/-- `ε₀ = log φ / (6√3)`. -/
def eps0 : ℝ := Real.log phi / (6 * √3)
/-- `M_PCF = 6√3 π / log φ`. -/
def Mpcf : ℝ := 6 * √3 * π / Real.log phi
/-- Entropy of a level, the count of its bits. -/
def S (σ : ℝ) : ℝ := π * phi ^ σ
/-- Rate of phase of the clock of a level. -/
def eps (σ : ℝ) : ℝ := eps0 * phi ^ σ
/-- Period of the clock of a level. -/
def tau (σ : ℝ) : ℝ := Mpcf * phi ^ (-σ)
/-- The temperature at which every bit is accumulated, `1/M_PCF`. -/
def T : ℝ := 1 / Mpcf

lemma eps0_pos : 0 < eps0 := div_pos log_phi_pos (by positivity)
lemma Mpcf_pos : 0 < Mpcf := div_pos (by positivity) log_phi_pos
lemma eps_pos (σ : ℝ) : 0 < eps σ := mul_pos eps0_pos (phi_rpow_pos σ)
lemma S_pos (σ : ℝ) : 0 < S σ := mul_pos Real.pi_pos (phi_rpow_pos σ)

/-- `ε₀ M_PCF = π`. -/
theorem eps0_mul_Mpcf : eps0 * Mpcf = π := by
  have h1 : Real.log phi ≠ 0 := log_phi_pos.ne'
  have h2 : (√3 : ℝ) ≠ 0 := sqrt3_pos.ne'
  unfold eps0 Mpcf
  field_simp

lemma eps0_eq : eps0 = π / Mpcf := eq_div_of_mul_eq Mpcf_pos.ne' eps0_mul_Mpcf

/-- First identity: the phase accumulates a half-turn in the period, `ε τ = π`. -/
theorem eps_mul_tau (σ : ℝ) : eps σ * tau σ = π := by
  unfold eps tau
  rw [show eps0 * phi ^ σ * (Mpcf * phi ^ (-σ)) = (eps0 * Mpcf) * (phi ^ σ * phi ^ (-σ)) by ring,
    eps0_mul_Mpcf, phi_rpow_mul_neg]; ring

/-- Second identity: a first law with a level-independent temperature, `ε = T S`
(this is also the scale `k = T S` of eq. (k)). -/
theorem eps_eq_T_mul_S (σ : ℝ) : eps σ = T * S σ := by
  unfold eps T S; rw [eps0_eq]; ring

lemma eps_eq_S_div (σ : ℝ) : eps σ = S σ / Mpcf := by
  rw [eps_eq_T_mul_S]; unfold T; ring

/-- Third identity: the conjugacy of time and scale, `S τ = π M_PCF`. -/
theorem S_mul_tau (σ : ℝ) : S σ * tau σ = π * Mpcf := by
  unfold S tau
  rw [show π * phi ^ σ * (Mpcf * phi ^ (-σ)) = π * Mpcf * (phi ^ σ * phi ^ (-σ)) by ring,
    phi_rpow_mul_neg]; ring

/-- The period is the half-turn divided by the rate, `τ = π / ε`. -/
theorem tau_eq (σ : ℝ) : tau σ = π / eps σ :=
  eq_div_of_mul_eq (eps_pos σ).ne' (by rw [mul_comm]; exact eps_mul_tau σ)

/-! ## 2. The modulus (Imported statement 2) -/

/-- For a pure state of two parties, the top eigenvalue satisfies `p₁ = p₁²` iff it is `0` or `1`
(the state is a product). -/
theorem product_iff (p : ℝ) : p = p ^ 2 ↔ p = 0 ∨ p = 1 := by
  constructor
  · intro h
    have h' : p * (p - 1) = 0 := by linear_combination -h
    rcases mul_eq_zero.mp h' with h0 | h1
    · exact Or.inl h0
    · exact Or.inr (by linarith)
  · rintro (h | h) <;> subst h <;> norm_num

/-- At the modulus `½`, `½ > ¼`: the state has no separable parts. -/
theorem modulus_not_product : (1 / 2 : ℝ) ≠ (1 / 2) ^ 2 ∧ (1 / 4 : ℝ) < 1 / 2 := by
  constructor <;> norm_num

/-! ## 3. Units, area and patches (Imported statement 3) -/

/-- Mass of a bit of matter `M = M_PCF u` and temperature `T = u/M_PCF`: `M T = u²`. -/
theorem M_mul_T (u : ℝ) : (Mpcf * u) * (u / Mpcf) = u ^ 2 := by
  have := Mpcf_pos.ne'; field_simp

/-- Area law `S = A / 4G` with `G = ½`: a sphere of radius `ρ` holds `2πρ²`. -/
theorem area_law_sphere (ρ : ℝ) : (4 * π * ρ ^ 2) / (4 * (1 / 2)) = 2 * π * ρ ^ 2 := by ring

/-- The level of a radius (eq. (radius)): `2πρ² = πφ^σ` iff `ρ = φ^(σ/2)/√2`. -/
theorem radius_level (σ ρ : ℝ) (hρ : 0 < ρ) :
    2 * π * ρ ^ 2 = π * phi ^ σ ↔ ρ = phi ^ (σ / 2) / √2 := by
  have hq : 0 < phi ^ (σ / 2) / √2 := div_pos (phi_rpow_pos _) sqrt2_pos
  have hq2 : (phi ^ (σ / 2) / √2) ^ 2 = phi ^ σ / 2 := by
    rw [div_pow, phi_half_sq, sqrt2_sq]
  constructor
  · intro h
    have hr : ρ ^ 2 = phi ^ σ / 2 := by
      have hπ := Real.pi_pos
      have : 2 * π * ρ ^ 2 = 2 * π * (phi ^ σ / 2) := by rw [h]; ring
      exact mul_left_cancel₀ (by positivity) this
    have h0 : (ρ - phi ^ (σ / 2) / √2) * (ρ + phi ^ (σ / 2) / √2) = 0 := by
      linear_combination hr - hq2
    rcases mul_eq_zero.mp h0 with h1 | h1
    · linarith
    · linarith
  · intro h; rw [h, hq2]; ring

/-- Hubble rate of the patch of a level, `H(σ) = √2 φ^(−σ/2)`. -/
def Hrate (σ : ℝ) : ℝ := √2 * phi ^ (-σ / 2)
/-- Gibbons–Hawking temperature of the patch of a level, `H/2π`. -/
def TGH (σ : ℝ) : ℝ := Hrate σ / (2 * π)
/-- Cosmological constant of the patch of a level, `Λ(σ) = 6 φ^(−σ)`. -/
def Lam (σ : ℝ) : ℝ := 6 * phi ^ (-σ)

/-- `H(σ) = 1/ϱ(σ)`. -/
theorem Hrate_eq_inv_radius (σ : ℝ) : Hrate σ = 1 / (phi ^ (σ / 2) / √2) := by
  unfold Hrate
  rw [show -σ / 2 = -(σ / 2) by ring, Real.rpow_neg phi_pos.le]
  have := (phi_rpow_pos (σ / 2)).ne'
  have := sqrt2_pos.ne'
  field_simp

/-- `Λ(σ) = 3 H(σ)²`. -/
theorem Lam_eq_three_H_sq (σ : ℝ) : Lam σ = 3 * Hrate σ ^ 2 := by
  unfold Lam Hrate; rw [mul_pow, sqrt2_sq, phi_half_sq]; ring

/-- The patch of the level `0`: `Λ(0) = 3/G_N = 6` with `G_N = ½`. -/
theorem Lam_zero : Lam 0 = 6 ∧ (3 : ℝ) / (1 / 2) = 6 := by
  constructor
  · unfold Lam; simp
  · norm_num

/-! ## 4. The bridge (Imported statement 4, Proposition 10) -/

/-- The amplitude between two levels. -/
def bridge (σ₁ σ₂ : ℝ) : ℝ := (1 + eps σ₁) / (1 + eps σ₂)

lemma one_add_eps_pos (σ : ℝ) : 0 < 1 + eps σ := by linarith [eps_pos σ]

/-- The bridge composes along a chain: `T(σ₁,σ₂) · T(σ₂,σ₃) = T(σ₁,σ₃)`. -/
theorem bridge_trans (σ₁ σ₂ σ₃ : ℝ) : bridge σ₁ σ₂ * bridge σ₂ σ₃ = bridge σ₁ σ₃ := by
  have h2 := (one_add_eps_pos σ₂).ne'
  have h3 := (one_add_eps_pos σ₃).ne'
  unfold bridge; field_simp

/-- The bridge inverts: `T(σ₁,σ₂) · T(σ₂,σ₁) = 1`. -/
theorem bridge_inv (σ₁ σ₂ : ℝ) : bridge σ₁ σ₂ * bridge σ₂ σ₁ = 1 := by
  have h1 := (one_add_eps_pos σ₁).ne'
  have h2 := (one_add_eps_pos σ₂).ne'
  unfold bridge; field_simp

/-- Proposition 10, eq. (bridgebits): in bits, `T(σ₁,σ₂) = (M_PCF + S(σ₁))/(M_PCF + S(σ₂))`. -/
theorem bridge_bits (σ₁ σ₂ : ℝ) : bridge σ₁ σ₂ = (Mpcf + S σ₁) / (Mpcf + S σ₂) := by
  have hM := Mpcf_pos.ne'
  have h2 : Mpcf + S σ₂ ≠ 0 := by linarith [Mpcf_pos, S_pos σ₂]
  unfold bridge; rw [eps_eq_S_div, eps_eq_S_div]; field_simp

/-- From the larger level to the smaller the bridge exceeds one. -/
theorem one_lt_bridge {σ₁ σ₂ : ℝ} (h : σ₂ < σ₁) : 1 < bridge σ₁ σ₂ := by
  unfold bridge
  rw [one_lt_div (one_add_eps_pos σ₂)]
  have : phi ^ σ₂ < phi ^ σ₁ := Real.rpow_lt_rpow_of_exponent_lt one_lt_phi h
  unfold eps; nlinarith [eps0_pos]

/-- The crossover of Proposition 10: `S(σ) = M_PCF` at `σ = log_φ(M_PCF/π)`. -/
theorem bridge_crossover : S (Real.logb phi (Mpcf / π)) = Mpcf := by
  have hπ := Real.pi_pos.ne'
  unfold S
  rw [Real.rpow_logb phi_pos phi_ne_one (div_pos Mpcf_pos Real.pi_pos)]
  field_simp

/-! ## 5. The observer and its threshold (Imported statement 5) -/

/-- At the modulus, one unit of Fisher information per eigenvalue: `4μ² = 1` for `μ = ½`. -/
theorem fisher_unit : 4 * (1 / 2 : ℝ) ^ 2 = 1 := by norm_num

/-- `τ_F = τ_D/√(2f)` equals `τ_D` iff `f = ½`. -/
theorem fisher_time_eq_iff (τD f : ℝ) (hτ : 0 < τD) (hf : 0 < f) :
    τD / √(2 * f) = τD ↔ f = 1 / 2 := by
  have hs : 0 < √(2 * f) := Real.sqrt_pos.mpr (by linarith)
  constructor
  · intro h
    rw [div_eq_iff hs.ne'] at h
    have h1 : √(2 * f) = 1 :=
      mul_left_cancel₀ hτ.ne' (h.symm.trans (mul_one τD).symm)
    have h2 := Real.sq_sqrt (show (0 : ℝ) ≤ 2 * f by linarith)
    rw [h1] at h2
    linarith
  · intro h; subst h; norm_num

/-- At the bound `F = 4`, Cramér–Rao leaves the deviation `√(1/F) = ½ = μ`. -/
theorem cramer_rao_half : √(1 / (4 : ℝ)) = 1 / 2 := by
  rw [show (1 / 4 : ℝ) = (1 / 2) ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]

/-! ## 6. The throat and the saturation (Imported statement 7) -/

/-- Eq. (sat): the four-dimensional area law holds the `πz` bits of a ring iff `z ≥ ½`. -/
theorem saturation (z : ℝ) (hz : 0 < z) : π * z ≤ 2 * π * z ^ 2 ↔ 1 / 2 ≤ z := by
  have hπ := Real.pi_pos
  constructor
  · intro h
    by_contra hc
    push Not at hc
    have : 0 < π * z * (1 - 2 * z) := mul_pos (mul_pos hπ hz) (by linarith)
    nlinarith
  · intro h
    have : 0 ≤ π * z * (2 * z - 1) := mul_nonneg (mul_nonneg hπ.le hz.le) (by linarith)
    nlinarith

/-- The saturation level `σ_sat = −log_φ 2`. -/
def sigmaSat : ℝ := -Real.logb phi 2

lemma phi_rpow_sat : phi ^ sigmaSat = 1 / 2 := by
  unfold sigmaSat
  rw [Real.rpow_neg phi_pos.le, Real.rpow_logb phi_pos phi_ne_one (by norm_num)]; norm_num

/-- At the saturation the level holds half a cell, `S = π/2`. -/
theorem S_sat : S sigmaSat = π / 2 := by
  unfold S; rw [phi_rpow_sat]; ring

/-- At the saturation the radius of the ring is that of eq. (radius), `ϱ = ½`. -/
theorem radius_sat : phi ^ (sigmaSat / 2) / √2 = 1 / 2 := by
  have hq : 0 < phi ^ (sigmaSat / 2) / √2 := div_pos (phi_rpow_pos _) sqrt2_pos
  have hq2 : (phi ^ (sigmaSat / 2) / √2) ^ 2 = 1 / 4 := by
    rw [div_pow, phi_half_sq, phi_rpow_sat, sqrt2_sq]; norm_num
  have h0 : (phi ^ (sigmaSat / 2) / √2 - 1 / 2) * (phi ^ (sigmaSat / 2) / √2 + 1 / 2) = 0 := by
    linear_combination hq2
  rcases mul_eq_zero.mp h0 with h | h
  · linarith
  · linarith

/-- The constant of the patch of the level `0` equals that of the throat, `|Λ₅| = d(d−1)/2`,
only in `d = 4` (result D7). -/
theorem lambda_d_eq_six_iff (d : ℕ) : d * (d - 1) = 12 ↔ d = 4 := by
  constructor
  · intro h
    have hd : d ≤ 4 := by
      by_contra hc
      push Not at hc
      have h5 : 5 * 4 ≤ d * (d - 1) := Nat.mul_le_mul hc (by omega)
      rw [h] at h5
      norm_num at h5
    interval_cases d <;> simp_all
  · rintro rfl; norm_num

/-! ## 7. The boundary theory of a level and its Gaussian weight
(Imported statement 8, Corollary 1) -/

/-- Eq. (ringkernel), normalised: the heat kernel of the ring at the proper time `t = N L²/4π`
is the Jacobi theta function of argument `N`, and Poisson summation gives its winding form. -/
theorem ring_heat_kernel (N : ℝ) (hN : 0 < N) :
    (∑' j : ℤ, Real.exp (-π * N * (j : ℝ) ^ 2)) =
      1 / N ^ (1 / 2 : ℝ) * ∑' m : ℤ, Real.exp (-π / N * (m : ℝ) ^ 2) :=
  Real.tsum_exp_neg_mul_int_sq hN

/-- The exponents of eq. (ringkernel) at `t = N L²/4π`: `t (2πj/L)² = π N j²` and
`L²/4t = π/N`, so the first winding term is `e^(−π/N)`. -/
theorem ring_kernel_exponents (N L : ℝ) (j : ℝ) (hN : 0 < N) (hL : 0 < L) :
    (N * L ^ 2 / (4 * π)) * (2 * π * j / L) ^ 2 = π * N * j ^ 2 ∧
    L ^ 2 / (4 * (N * L ^ 2 / (4 * π))) = π / N := by
  have hπ := Real.pi_pos.ne'
  have hL' := hL.ne'
  have hN' := hN.ne'
  constructor <;> field_simp; ring

/-- The prefactor of eq. (ringkernel): `L/√(4πt) = 1/√N` at `t = N L²/4π`. -/
theorem ring_kernel_prefactor (N L : ℝ) (hN : 0 < N) (hL : 0 < L) :
    L / √(4 * π * (N * L ^ 2 / (4 * π))) = 1 / √N := by
  have hπ := Real.pi_pos.ne'
  have h1 : 4 * π * (N * L ^ 2 / (4 * π)) = N * L ^ 2 := by field_simp
  rw [h1, Real.sqrt_mul hN.le, Real.sqrt_sq hL.le]
  have := (Real.sqrt_pos.mpr hN).ne'
  have := hL.ne'
  field_simp

/-- The first integer level whose weight `e^(−πφ^(−2n))` exceeds `½` is `n = 2`:
at `n = 1` the weight is below `½`. -/
theorem weight_one_lt_half : Real.exp (-(π / phi ^ 2)) < 1 / 2 := by
  have hφ2 : phi ^ 2 < 3 := by rw [phi_sq]; linarith [phi_lt]
  have hlog : Real.log 2 < 1 := by linarith [Real.log_two_lt_d9]
  have hq : 1 < π / phi ^ 2 := by
    rw [lt_div_iff₀ (pow_pos phi_pos 2)]; linarith [Real.pi_gt_three]
  have h2 : Real.exp (-(Real.log 2)) = 1 / 2 := by
    rw [Real.exp_neg, Real.exp_log (by norm_num)]; norm_num
  rw [← h2, Real.exp_lt_exp]; linarith

/-- … and at `n = 2` it is above `½`. -/
theorem half_lt_weight_two : 1 / 2 < Real.exp (-(π / phi ^ 4)) := by
  have h4 : (6.85 : ℝ) < phi ^ 4 := by
    have e : phi ^ 4 = (phi + 1) ^ 2 := by
      rw [show phi ^ 4 = (phi ^ 2) ^ 2 by ring, phi_sq]
    rw [e]
    nlinarith [phi_gt, phi_lt,
      mul_pos (by linarith [phi_gt] : (0 : ℝ) < phi - 1.618)
        (by linarith [phi_gt] : (0 : ℝ) < phi + 4.618)]
  have hq : π / phi ^ 4 < Real.log 2 := by
    rw [div_lt_iff₀ (pow_pos phi_pos 4)]
    nlinarith [Real.pi_le_four, Real.log_two_gt_d9,
      mul_pos (sub_pos.mpr Real.log_two_gt_d9) (sub_pos.mpr h4)]
  have h2 : Real.exp (-(Real.log 2)) = 1 / 2 := by
    rw [Real.exp_neg, Real.exp_log (by norm_num)]; norm_num
  rw [← h2, Real.exp_lt_exp]; linarith

/-- The first integer level at which the Hubble rate falls below one is also `n = 2`:
`H(1)² = 2/φ > 1 > 2/φ² = H(2)²`. -/
theorem hubble_crossing : 1 < 2 / phi ∧ 2 / phi ^ 2 < 1 := by
  constructor
  · rw [lt_div_iff₀ phi_pos]; linarith [phi_lt_two]
  · rw [div_lt_iff₀ (pow_pos phi_pos 2), phi_sq]; linarith [one_lt_phi]

/-- Corollary 1 (i), eq. (induced): `c_b/24π = ℓ/16πG` iff `G = 3ℓ/2c_b`. -/
theorem anomaly_iff (c ℓ G : ℝ) (hc : 0 < c) (hG : 0 < G) :
    c / (24 * π) = ℓ / (16 * π * G) ↔ G = 3 * ℓ / (2 * c) := by
  have hπ := Real.pi_pos
  rw [div_eq_div_iff (by positivity) (mul_pos (by positivity) hG).ne',
    eq_div_iff (mul_pos two_pos hc).ne']
  constructor
  · intro h
    have h8 : (8 * π) * (G * (2 * c)) = (8 * π) * (3 * ℓ) := by linear_combination h
    exact mul_left_cancel₀ (by positivity) h8
  · intro h
    linear_combination (8 * π) * h

/-- With the three fields, `c_b = 3`, and `ℓ = 1`: `G_ind = ½`. -/
theorem induced_G : (3 : ℝ) * 1 / (2 * 3) = 1 / 2 := by norm_num

/-- The area law on the ring: length `A = 2πφ^σ`, entropy `S = πφ^σ`, `A/4S = ½`. -/
theorem ring_area_law (σ : ℝ) : (2 * π * phi ^ σ) / (4 * S σ) = 1 / 2 := by
  have := (phi_rpow_pos σ).ne'
  have hπ := Real.pi_pos.ne'
  unfold S; field_simp; ring

/-- Loops on the ring of a level, `N(σ) = φ^(2σ) = (φ^σ)²`. -/
def Nloops (σ : ℝ) : ℝ := (phi ^ σ) ^ 2

/-- Corollary 1 (ii), eq. (cardy): `2π√(c_b L₀/6) = S(σ)` with `c_b = 3` iff `L₀ = N(σ)/2`. -/
theorem cardy_iff (σ L0 : ℝ) (hL : 0 ≤ L0) :
    2 * π * √(3 * L0 / 6) = S σ ↔ L0 = Nloops σ / 2 := by
  have hπ := Real.pi_pos
  have hp := phi_rpow_pos σ
  unfold S
  constructor
  · intro h
    have hs : √(3 * L0 / 6) = phi ^ σ / 2 := by
      have : 2 * π * √(3 * L0 / 6) = 2 * π * (phi ^ σ / 2) := by rw [h]; ring
      exact mul_left_cancel₀ (by positivity) this
    have hsq := Real.sq_sqrt (show (0 : ℝ) ≤ 3 * L0 / 6 by linarith)
    rw [hs] at hsq
    unfold Nloops
    linear_combination (-2 : ℝ) * hsq
  · intro h
    rw [h]; unfold Nloops
    rw [show 3 * ((phi ^ σ) ^ 2 / 2) / 6 = (phi ^ σ / 2) ^ 2 by ring,
      Real.sqrt_sq (by linarith : (0 : ℝ) ≤ phi ^ σ / 2)]
    ring

/-! ## 8. The energy of a difference of placements (§3.2, Propositions 3 and 4) -/

/-- Eq. (ball): the two forms of `E_G/(Gm²/R)` for a uniform ball. -/
def ballInner (l : ℝ) : ℝ := 2 * l ^ 2 - 3 / 2 * l ^ 3 + 1 / 5 * l ^ 5
/-- The widely separated branches of `E_G/(Gm²/R)`, `6/5 − 1/(2λ)`. -/
def ballOuter (l : ℝ) : ℝ := 6 / 5 - 1 / (2 * l)

/-- The two forms agree at contact, `λ = 1`, with the value `7/10`. -/
theorem ball_continuous_at_contact : ballInner 1 = 7 / 10 ∧ ballOuter 1 = 7 / 10 := by
  unfold ballInner ballOuter; constructor <;> norm_num

/-- At small displacement `E_G` is quadratic, `2λ²` to leading order. -/
theorem ball_small (l : ℝ) : ballInner l = l ^ 2 * (2 - 3 / 2 * l + 1 / 5 * l ^ 3) := by
  unfold ballInner; ring

/-- Widely separated branches: `E_G → (6/5) Gm²/R`. -/
theorem ball_far_limit : Tendsto ballOuter atTop (𝓝 (6 / 5)) := by
  have h1 : Tendsto (fun l : ℝ => 2 * l) atTop atTop :=
    Filter.Tendsto.const_mul_atTop (by norm_num) tendsto_id
  have h2 : Tendsto (fun l : ℝ => (1 : ℝ) / (2 * l)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop h1
  have h3 := h2.const_sub (6 / 5 : ℝ)
  change Tendsto (fun l : ℝ => 6 / 5 - 1 / (2 * l)) atTop (𝓝 (6 / 5))
  simpa using h3

/-- Field energy of one ball inside its radius, `(1/8πG)∫₀ᴿ (Gmr/R³)² 4πr² dr = Gm²/10R`. -/
theorem ball_inner_energy (G m R : ℝ) (hG : 0 < G) (hR : 0 < R) :
    (1 / (8 * π * G)) * ∫ r in (0 : ℝ)..R, (4 * π * G ^ 2 * m ^ 2 / R ^ 6) * r ^ 4
      = G * m ^ 2 / (10 * R) := by
  have hπ := Real.pi_pos.ne'
  have hG' := hG.ne'
  have hR' := hR.ne'
  rw [intervalIntegral.integral_const_mul, integral_pow]
  field_simp; ring

/-- Field energy of one ball outside its radius, `(1/8πG)∫_R^∞ (Gm/r²)² 4πr² dr = Gm²/2R`. -/
theorem ball_outer_energy (G m R : ℝ) (hG : 0 < G) (hR : 0 < R) :
    (1 / (8 * π * G)) * ∫ r in Ioi R, (4 * π * G ^ 2 * m ^ 2) * r ^ (-2 : ℝ)
      = G * m ^ 2 / (2 * R) := by
  have hπ := Real.pi_pos.ne'
  have hG' := hG.ne'
  have hR' := hR.ne'
  rw [integral_const_mul, integral_Ioi_rpow_of_lt (by norm_num) hR,
    show (-2 : ℝ) + 1 = -1 by norm_num, Real.rpow_neg_one]
  field_simp; ring

/-- Proposition 4: each placement contributes `(Gm²/2)(1/5R + 1/R) = (3/5)Gm²/R`, and widely
separated branches give `(6/5)Gm²/R`. -/
theorem one_ball_energy (G m R : ℝ) (hR : 0 < R) :
    G * m ^ 2 / (10 * R) + G * m ^ 2 / (2 * R) = 3 / 5 * G * m ^ 2 / R ∧
    2 * (3 / 5 * G * m ^ 2 / R) = 6 / 5 * G * m ^ 2 / R := by
  have := hR.ne'
  constructor <;> field_simp <;> ring

/-- Proposition 4, pointwise: the field energy written in temperatures,
`a = 2πck_B T/ħ`. -/
theorem field_energy_in_temperatures (G c k ħ x x' : ℝ) (hG : G ≠ 0) (hħ : ħ ≠ 0) :
    (1 / (8 * π * G)) * (2 * π * c * k * x / ħ - 2 * π * c * k * x' / ħ) ^ 2
      = π * c ^ 2 * k ^ 2 / (2 * G * ħ ^ 2) * (x - x') ^ 2 := by
  have hπ := Real.pi_pos.ne'
  field_simp; ring

/-- Proposition 3, eq. (clausius), in `G = ħ = c = 1`: `(3/5) T_R S_BH = (6/5) m²/R`. -/
theorem clausius_planck (m R : ℝ) (hR : 0 < R) :
    3 / 5 * (1 / (2 * π * R)) * (4 * π * m ^ 2) = 6 / 5 * m ^ 2 / R := by
  have hπ := Real.pi_pos.ne'
  have := hR.ne'
  field_simp; ring

/-- Proposition 3, eq. (twolevelform): `(3/5) T_GH(σ_R) S(σ_m) = (3/(5√2)) φ^(σ_m − σ_R/2)`. -/
theorem two_level_form (σR σm : ℝ) :
    3 / 5 * TGH σR * S σm = 3 / (5 * √2) * phi ^ (σm - σR / 2) := by
  have hs := sqrt2_pos.ne'
  have hπ := Real.pi_pos.ne'
  have h2 : (√2 : ℝ) * √2 = 2 := Real.mul_self_sqrt (by norm_num)
  have hsplit : phi ^ (σm - σR / 2) = phi ^ σm * phi ^ (-σR / 2) := by
    rw [← Real.rpow_add phi_pos]; congr 1; ring
  have hinv : (3 : ℝ) / (5 * √2) = 3 * √2 / 10 := by
    rw [div_eq_div_iff (by positivity) (by norm_num)]
    linear_combination (-15 : ℝ) * h2
  rw [hsplit, hinv]
  unfold TGH Hrate S
  field_simp; ring

/-! ## 9. The levels of a body and the clock-level (§3.3, Proposition 5) -/

/-- The level of a radius `R` (in `ℓ`): `σ_R = log_φ(2R²)` has `S(σ_R) = 2πR²`. -/
theorem level_of_radius (R : ℝ) (hR : 0 < R) : S (Real.logb phi (2 * R ^ 2)) = 2 * π * R ^ 2 := by
  unfold S; rw [Real.rpow_logb phi_pos phi_ne_one (mul_pos two_pos (pow_pos hR 2))]; ring

/-- The constant `c∘ = log_φ(3/(5√2 ε₀))` of eq. (sigmastar). -/
def cstar : ℝ := Real.logb phi (3 / (5 * √2 * eps0))

/-- Proposition 5: `ε(σ*) = (3/(5√2)) φ^x` iff `σ* = x + c∘`, with `x = σ_m − σ_R/2`. -/
theorem clock_level (σ x : ℝ) : eps σ = 3 / (5 * √2) * phi ^ x ↔ σ = x + cstar := by
  have he := eps0_pos
  have he' := eps0_pos.ne'
  have hs := sqrt2_pos.ne'
  have hK : 0 < 3 / (5 * √2 * eps0) := div_pos (by norm_num) (mul_pos (by positivity) eps0_pos)
  constructor
  · intro h
    have h1 : phi ^ σ = phi ^ x * (3 / (5 * √2 * eps0)) := by
      rw [show phi ^ x * (3 / (5 * √2 * eps0)) = (3 / (5 * √2) * phi ^ x) / eps0 by ring, ← h]
      unfold eps; field_simp
    have h2 : phi ^ σ = phi ^ (x + cstar) := by
      rw [Real.rpow_add phi_pos, cstar, Real.rpow_logb phi_pos phi_ne_one hK]; exact h1
    have := congrArg (Real.logb phi) h2
    simpa [Real.logb_rpow phi_pos phi_ne_one] using this
  · intro h
    rw [h]; unfold eps
    rw [Real.rpow_add phi_pos, cstar, Real.rpow_logb phi_pos phi_ne_one hK]
    field_simp

/-- The time `π/ε(σ*)` is the period of the clock-level, so `S(σ*) τ = π M_PCF`. -/
theorem period_of_clock_level (σ : ℝ) : π / eps σ = tau σ ∧ S σ * (π / eps σ) = π * Mpcf := by
  constructor
  · exact (tau_eq σ).symm
  · rw [← tau_eq]; exact S_mul_tau σ

/-- Eq. (bits): with `ΔS = M_PCF E/u` and `τ = πħ/E`, `ΔS τ = π M_PCF ħ/u` (here `u = ħ = 1`). -/
theorem bits_times_time (E : ℝ) (hE : 0 < E) : (Mpcf * E) * (π / E) = π * Mpcf := by
  have := hE.ne'; field_simp

/-! ## 10. The half cell (Proposition 6) -/

/-- `ε(σ_sat) = ε₀/2`. -/
theorem eps_sat : eps sigmaSat = eps0 / 2 := by
  unfold eps; rw [phi_rpow_sat]; ring

/-- Eq. (halfcell): `ΔS = M_PCF E ≥ π/2` iff `E ≥ ε₀/2` (energies in `u`). -/
theorem half_cell_iff (E : ℝ) : π / 2 ≤ Mpcf * E ↔ eps0 / 2 ≤ E := by
  have hM := Mpcf_pos
  have h := eps0_mul_Mpcf
  constructor
  · intro h1
    by_contra hc; push Not at hc
    have : Mpcf * E < Mpcf * (eps0 / 2) := mul_lt_mul_of_pos_left hc hM
    nlinarith
  · intro h1
    have : Mpcf * (eps0 / 2) ≤ Mpcf * E := mul_le_mul_of_nonneg_left h1 hM.le
    nlinarith

/-- The horizon of a mass has a level iff `r_s ≥ ℓ/2`; with `G = ħ = c = 1`, `r_s = 2m`,
`ℓ = √2`, this is `m ≥ 1/(2√2)` Planck masses. -/
theorem horizon_level_threshold (m : ℝ) : √2 / 2 ≤ 2 * m ↔ 1 / (2 * √2) ≤ m := by
  have hs := sqrt2_pos
  have h2 : (√2 : ℝ) * √2 = 2 := Real.mul_self_sqrt (by norm_num)
  have e : 1 / (2 * √2) = √2 / 4 := by
    rw [div_eq_div_iff (by positivity) (by norm_num)]; linear_combination (-2 : ℝ) * h2
  rw [e]; constructor <;> intro h <;> linarith

/-- The level of a horizon radius `r` (in `ℓ`) lies at or above the saturation iff `r ≥ ½`. -/
theorem horizon_above_saturation (r : ℝ) (hr : 0 < r) : 1 / 2 ≤ 2 * r ^ 2 ↔ 1 / 2 ≤ r := by
  constructor
  · intro h; by_contra hc; push Not at hc; nlinarith
  · intro h; nlinarith

/-! ## 11. The phase of the falling frame and the orbits (Proposition 1, §4.1) -/

/-- `∂ₜ` of the phase `φ = (m/ħ)(g²t³/6 − gtz)`. -/
theorem phase_dt (m g ħ z t : ℝ) :
    HasDerivAt (fun t => (m / ħ) * (g ^ 2 * t ^ 3 / 6 - g * t * z))
      ((m / ħ) * (g ^ 2 * t ^ 2 / 2 - g * z)) t := by
  have h1 : HasDerivAt (fun t : ℝ => t ^ 3) (3 * t ^ 2) t := by
    simpa using hasDerivAt_pow 3 t
  have h2 : HasDerivAt (fun t : ℝ => g ^ 2 * t ^ 3 / 6 - g * t * z)
      (g ^ 2 * (3 * t ^ 2) / 6 - g * 1 * z) t :=
    ((h1.const_mul (g ^ 2)).div_const 6).sub (((hasDerivAt_id t).const_mul g).mul_const z)
  convert h2.const_mul (m / ħ) using 1; ring

/-- `∂_z` of the phase. -/
theorem phase_dz (m g ħ z t : ℝ) :
    HasDerivAt (fun z => (m / ħ) * (g ^ 2 * t ^ 3 / 6 - g * t * z)) ((m / ħ) * (-(g * t))) z := by
  have h : HasDerivAt (fun z : ℝ => g ^ 2 * t ^ 3 / 6 - g * t * z) (0 - g * t * 1) z :=
    (hasDerivAt_const z _).sub ((hasDerivAt_id z).const_mul (g * t))
  convert h.const_mul (m / ħ) using 1; ring

/-- The two derivatives on which the cancellation of Proposition 1 rests:
`ħ∂ₜφ = −mgz + ½m(gt)²` and `ħ∂_zφ = −mgt`. -/
theorem phase_derivatives_scaled (m g ħ z t : ℝ) (hħ : ħ ≠ 0) :
    ħ * ((m / ħ) * (g ^ 2 * t ^ 2 / 2 - g * z)) = -(m * g * z) + m * (g * t) ^ 2 / 2 ∧
    ħ * ((m / ħ) * (-(g * t))) = -(m * g * t) := by
  constructor <;> field_simp; ring

/-- The cubic term of eq. (clockphase) is the dilation by the velocity `gt`:
`∫₀ᵗ (gs)²/2 ds = g²t³/6` (result E7). -/
theorem cubic_term (g t : ℝ) : ∫ s in (0 : ℝ)..t, (g * s) ^ 2 / 2 = g ^ 2 * t ^ 3 / 6 := by
  have : (fun s : ℝ => (g * s) ^ 2 / 2) = fun s => (g ^ 2 / 2) * s ^ 2 := by funext s; ring
  rw [this, intervalIntegral.integral_const_mul, integral_pow]; ring

/-- Result E1: in the planar slicing the translation of the geodesic proper time by `Δ` is the
dilatation `t ↦ t+Δ`, `x ↦ e^(−HΔ)x`, which keeps the static radius `e^(Ht)x` … -/
theorem planar_dilatation (H t Δ x : ℝ) :
    Real.exp (H * (t + Δ)) * (Real.exp (-(H * Δ)) * x) = Real.exp (H * t) * x := by
  rw [← mul_assoc, ← Real.exp_add]; congr 2; ring

/-- … and advances the static time `t_s = t − log(1 − H²r²)/2H` by `Δ`. -/
theorem static_time_shift (H t Δ r : ℝ) :
    (t + Δ) - Real.log (1 - H ^ 2 * r ^ 2) / (2 * H)
      = (t - Real.log (1 - H ^ 2 * r ^ 2) / (2 * H)) + Δ := by ring

/-- Result E2, eq. (accT): for the observer held at `r < R = 1/H`,
`H² + a² = (H/χ)²` with `a² = r²/R²(R²−r²)` and `χ² = 1 − r²/R²`. -/
theorem held_temperature (R r : ℝ) (hR : 0 < R) (hr : 0 ≤ r) (hrR : r < R) :
    (1 / R) ^ 2 + r ^ 2 / (R ^ 2 * (R ^ 2 - r ^ 2)) = (1 / R) ^ 2 / (1 - r ^ 2 / R ^ 2) := by
  have hd : 0 < R ^ 2 - r ^ 2 := by
    nlinarith [mul_pos (sub_pos.mpr hrR) (by linarith : (0 : ℝ) < R + r)]
  have hR' := hR.ne'
  have h2 : 1 - r ^ 2 / R ^ 2 ≠ 0 := by
    rw [one_sub_div (pow_pos hR 2).ne']; exact div_ne_zero hd.ne' (pow_pos hR 2).ne'
  have hd' := hd.ne'
  field_simp; ring

/-- The Rindler limit `H → 0`: `√(0 + a²) = a`. -/
theorem rindler_limit (a : ℝ) (ha : 0 ≤ a) : √(0 ^ 2 + a ^ 2) = a := by
  simp [Real.sqrt_sq ha]

/-- Eq. (accshift): `−log_φ(1 + a²/H²) = 2 log_φ χ`, since `1 + a²/H² = 1/χ²`. -/
theorem acc_shift (χ : ℝ) : -Real.logb phi (1 / χ ^ 2) = 2 * Real.logb phi χ := by
  unfold Real.logb
  rw [one_div, Real.log_inv, Real.log_pow]; push_cast; ring

/-- Result E4: along an orbit with interval `−4ρ² sinh²(s/2ρ)`, `sinh(w + iπ) = −sinh w` … -/
theorem sinh_shift_pi_I (w : ℂ) : Complex.sinh (w + π * Complex.I) = -Complex.sinh w := by
  rw [Complex.sinh_add]
  have h1 : Complex.sinh (π * Complex.I) = 0 := by
    rw [Complex.sinh_mul_I, Complex.sin_pi]; simp
  have h2 : Complex.cosh (π * Complex.I) = -1 := by
    rw [Complex.cosh_mul_I, Complex.cos_pi]
  rw [h1, h2]; ring

/-- … so the interval, and the two-point function of the state, is periodic in imaginary proper
time with period `2πρ`: the state is thermal at `1/2πρ`. -/
theorem kms_period (ρ : ℝ) (hρ : ρ ≠ 0) (s : ℂ) :
    -4 * (ρ : ℂ) ^ 2 * Complex.sinh ((s + 2 * π * ρ * Complex.I) / (2 * ρ)) ^ 2
      = -4 * (ρ : ℂ) ^ 2 * Complex.sinh (s / (2 * ρ)) ^ 2 := by
  have hρ' : (ρ : ℂ) ≠ 0 := by exact_mod_cast hρ
  have e : (s + 2 * π * ρ * Complex.I) / (2 * ρ) = s / (2 * ρ) + π * Complex.I := by
    field_simp
  rw [e, sinh_shift_pi_I]; ring

/-- Result E6 (normalisation): the static observer `u = (1/χ, 0, 0, 0)` in
`diag(−χ², 1/χ², r², r² sin²θ)` has `u·u = −1`; the metric being diagonal, `u` is orthogonal to the
slices of constant static time. -/
theorem static_observer_unit (χ : ℝ) (hχ : χ ≠ 0) : (1 / χ) ^ 2 * (-χ ^ 2) = -1 := by
  field_simp

/-! ## 12. The time, with its constant (Proposition 2) -/

/-- The overlap `(1−p) + p e^(−iθ)`, written as real and imaginary parts, has modulus squared
`1 − 4p(1−p) sin²(θ/2)`. -/
theorem overlap_sq (p θ : ℝ) :
    ((1 - p) + p * Real.cos θ) ^ 2 + (p * Real.sin θ) ^ 2
      = 1 - 4 * p * (1 - p) * Real.sin (θ / 2) ^ 2 := by
  have hc : Real.cos θ = 1 - 2 * Real.sin (θ / 2) ^ 2 := by
    have h1 : Real.cos θ = 2 * Real.cos (θ / 2) ^ 2 - 1 := by
      rw [← Real.cos_two_mul]; congr 1; ring
    have h2 := Real.sin_sq_add_cos_sq (θ / 2)
    linarith
  have hsc := Real.sin_sq_add_cos_sq θ
  linear_combination p ^ 2 * hsc + (2 * p * (1 - p)) * hc

/-- At the half-turn `θ = π` (`t = πħ/E`) the overlap is `(1 − 2p)²`. -/
theorem overlap_at_half_turn (p : ℝ) :
    1 - 4 * p * (1 - p) * Real.sin (π / 2) ^ 2 = (1 - 2 * p) ^ 2 := by
  rw [Real.sin_pi_div_two]; ring

/-- The overlap is minimal at the half-turn. -/
theorem overlap_min (p θ : ℝ) (hp0 : 0 ≤ p) (hp1 : p ≤ 1) :
    (1 - 2 * p) ^ 2 ≤ 1 - 4 * p * (1 - p) * Real.sin (θ / 2) ^ 2 := by
  have hs : Real.sin (θ / 2) ^ 2 ≤ 1 := Real.sin_sq_le_one _
  have hp : 0 ≤ 4 * p * (1 - p) := by nlinarith
  nlinarith

/-- It vanishes iff the weights are equal. -/
theorem orth_iff (p : ℝ) : (1 - 2 * p) ^ 2 = 0 ↔ p = 1 / 2 := by
  constructor
  · intro h; have := pow_eq_zero_iff (n := 2) (by norm_num) |>.mp h; linarith
  · intro h; subst h; norm_num

/-- The variance of the energy of two branches, `p E² − (pE)² = p(1−p)E²`; the quantum Fisher
information is four times it. -/
theorem energy_variance (p E : ℝ) : p * E ^ 2 - (p * E) ^ 2 = p * (1 - p) * E ^ 2 := by ring

/-- `4p(1−p) ≤ 1`, with equality iff `p = ½`: the Fisher information about time is greatest at
equal weights. -/
theorem fisher_le_one (p : ℝ) : 4 * p * (1 - p) ≤ 1 ∧ (4 * p * (1 - p) = 1 ↔ p = 1 / 2) := by
  refine ⟨by nlinarith [sq_nonneg (2 * p - 1)], ?_⟩
  constructor
  · intro h
    have : (2 * p - 1) ^ 2 = 0 := by linear_combination -h
    have := pow_eq_zero_iff (n := 2) (by norm_num) |>.mp this
    linarith
  · intro h; subst h; norm_num

/-! ## 13. Gravity on the scale (§4.6, Propositions 7–9) -/

/-- Proposition 7 (ii), algebra: with `K = (2π/H) B_t` and `B_s = B_t/χ`,
`B_s = (H/2πχ) K = T_a K`. -/
theorem held_generator {V : Type*} [AddCommGroup V] [Module ℝ V] (Bt : V) (H χ : ℝ)
    (hH : 0 < H) (hχ : 0 < χ) :
    χ⁻¹ • Bt = (H / (2 * π * χ)) • ((2 * π / H) • Bt) := by
  rw [smul_smul]; congr 1
  have hπ := Real.pi_pos.ne'
  have := hH.ne'
  have := hχ.ne'
  field_simp

/-- Proposition 7 (iii): the energy of a body is a heat, `E = T ΔS` with `ΔS = M_PCF E`. -/
theorem body_heat (E : ℝ) : T * (Mpcf * E) = E := by
  have := Mpcf_pos.ne'; unfold T; field_simp

/-- Result G3 (Schwarzschild–de Sitter): with `f(r) = 1 − 2Gm/r − H²r²`, the linearised horizon
shift `δ = −Gm` solves `f'(1/H)δ + f(1/H) = 0`, and `δA/4G + 2π δE/H = 0`. -/
theorem sds_first_law (G m H : ℝ) (hG : G ≠ 0) (hH : H ≠ 0) :
    (-2 * H) * (-(G * m)) + (1 - 2 * G * m * H - H ^ 2 * (1 / H) ^ 2) = 0 ∧
    (8 * π * (1 / H) * (-(G * m))) / (4 * G) + 2 * π * m / H = 0 := by
  have hπ := Real.pi_pos.ne'
  constructor <;> field_simp <;> ring

/-- Proposition 8 (i): with `S = A/4G` on the horizons, the constant of Jacobson `A/4S` is `G`. -/
theorem newton_constant_from_area (A G : ℝ) (hA : 0 < A) (hG : 0 < G) :
    A / (4 * (A / (4 * G))) = G := by
  have := hA.ne'; have := hG.ne'; field_simp

/-- Proposition 8 (ii), the source: for dust, `8πG(T₀₀ − ½T g₀₀) = 4πGρ`
(`T₀₀ = ρ`, `T = −ρ`, `g₀₀ = −1`). -/
theorem trace_reversed_dust (G ρ : ℝ) :
    8 * π * G * (ρ - 1 / 2 * (-ρ) * (-1)) = 4 * π * G * ρ := by ring

/-- The scale of a level, `k(σ) = ε(σ)`. -/
def kscale (σ : ℝ) : ℝ := eps σ
/-- The coupling `g = G_N k²` with `G_N = ½`. -/
def gcoup (σ : ℝ) : ℝ := (1 / 2) * kscale σ ^ 2
/-- The coupling `λ = Λ/k²`. -/
def lcoup (σ : ℝ) : ℝ := Lam σ / kscale σ ^ 2

lemma kscale_pos (σ : ℝ) : 0 < kscale σ := eps_pos σ

/-- Proposition 9 (i): the boost moves `σ` by `2HΔ/log φ`, so `ln k` moves by `2HΔ`. -/
theorem boost_shift (σ H Δ : ℝ) :
    kscale (σ + 2 * H * Δ / Real.log phi) = kscale σ * Real.exp (2 * H * Δ) := by
  have hl := log_phi_pos.ne'
  unfold kscale eps
  rw [Real.rpow_add phi_pos, Real.rpow_def_of_pos phi_pos (2 * H * Δ / Real.log phi),
    show Real.log phi * (2 * H * Δ / Real.log phi) = 2 * H * Δ by field_simp]
  ring

/-- Proposition 9 (ii): `ln g − 2 ln k` is the same at every level, i.e. `dg/d ln k = 2g`,
`η_N = 0`. -/
theorem log_g (σ : ℝ) : Real.log (gcoup σ) = Real.log (1 / 2) + 2 * Real.log (kscale σ) := by
  unfold gcoup
  rw [Real.log_mul (by norm_num) (pow_ne_zero 2 (kscale_pos σ).ne'), Real.log_pow]
  push_cast; ring

/-- Proposition 9 (iii): `Λ(σ) k(σ) = 6ε₀` at every level … -/
theorem Lam_mul_k (σ : ℝ) : Lam σ * kscale σ = 6 * eps0 := by
  unfold Lam kscale eps
  rw [show 6 * phi ^ (-σ) * (eps0 * phi ^ σ) = 6 * eps0 * (phi ^ σ * phi ^ (-σ)) by ring,
    phi_rpow_mul_neg]; ring

/-- … equivalently `λ k³` is the same at every level, `dλ/d ln k = −3λ` … -/
theorem lcoup_mul_k_cube (σ : ℝ) : lcoup σ * kscale σ ^ 3 = 6 * eps0 := by
  rw [← Lam_mul_k σ]
  have := (kscale_pos σ).ne'
  unfold lcoup; field_simp

/-- … and `H(σ)² k(σ) = 2ε₀`: the Hubble rate is the conjugate face of the scale. -/
theorem H_sq_mul_k (σ : ℝ) : Hrate σ ^ 2 * kscale σ = 2 * eps0 := by
  have h := Lam_mul_k σ
  rw [Lam_eq_three_H_sq] at h
  linarith

/-- Proposition 9 (iv): `g = 1` iff `k = √2`, the Planck energy in the unit `E_P/√2` of `ℓ`. -/
theorem planck_level (σ : ℝ) : gcoup σ = 1 ↔ kscale σ = √2 := by
  have hk := kscale_pos σ
  unfold gcoup
  constructor
  · intro h
    have h2 : kscale σ ^ 2 = 2 := by linarith
    have h0 : (kscale σ - √2) * (kscale σ + √2) = 0 := by
      linear_combination h2 - sqrt2_sq
    rcases mul_eq_zero.mp h0 with h1 | h1
    · linarith
    · linarith [sqrt2_pos]
  · intro h; rw [h, sqrt2_sq]; norm_num

/-- The level `σ_P = log_φ(√2/ε₀)` has `k = √2` and `S(σ_P) = √2 M_PCF`. -/
theorem planck_level_value :
    kscale (Real.logb phi (√2 / eps0)) = √2 ∧ S (Real.logb phi (√2 / eps0)) = √2 * Mpcf := by
  have he := eps0_pos
  have he' := eps0_pos.ne'
  have hk : kscale (Real.logb phi (√2 / eps0)) = √2 := by
    unfold kscale eps
    rw [Real.rpow_logb phi_pos phi_ne_one (div_pos sqrt2_pos he)]
    field_simp
  refine ⟨hk, ?_⟩
  have h := eps_eq_S_div (Real.logb phi (√2 / eps0))
  unfold kscale at hk
  rw [hk, eq_div_iff Mpcf_pos.ne'] at h
  linarith

/-! ## 14. Fragments, the pair of systems and Page (Propositions 11 and 12) -/

/-- Proposition 11: disjoint fragments that each hold at least the fraction `c` of an environment
whose fractions add to at most one number at most `1/c`; with `c = τ_D²/2t²`, at most `2t²/τ_D²`. -/
theorem disjoint_fragments_bound {ι : Type*} (s : Finset ι) (f : ι → ℝ) (c : ℝ) (hc : 0 < c)
    (hf : ∀ i ∈ s, c ≤ f i) (hsum : ∑ i ∈ s, f i ≤ 1) : (s.card : ℝ) ≤ 1 / c := by
  have h1 : (s.card : ℝ) * c ≤ ∑ i ∈ s, f i := by
    have := Finset.card_nsmul_le_sum s f c hf
    simpa [nsmul_eq_mul] using this
  rw [le_div_iff₀ hc]; linarith

/-- `F_K = 4(1 − |r_K|²) ≤ 4`. -/
theorem fisher_fragment_le_four (x : ℝ) (hx : 0 ≤ x) : 4 * (1 - x) ≤ 4 := by linarith

/-- Eq. (pair): `τ_B/τ_A = √(N_B/N_A) → φ^((σ_B − σ_A)/2)` with `N = S`. -/
theorem record_ratio (a b : ℝ) : √(S b / S a) = phi ^ ((b - a) / 2) := by
  have h : S b / S a = phi ^ (b - a) := by
    unfold S; rw [mul_div_mul_left _ _ Real.pi_ne_zero, ← Real.rpow_sub phi_pos]
  rw [h, Real.sqrt_eq_rpow, ← Real.rpow_mul phi_pos.le]; congr 1; ring

/-- Two consecutive levels are fragments of the level that joins them, with the fractions
`1/φ²` and `1/φ`, which add to one. -/
theorem fraction_lower (σ : ℝ) : S σ / S (σ + 2) = 1 / phi ^ 2 := by
  unfold S
  rw [mul_div_mul_left _ _ Real.pi_ne_zero, Real.rpow_add phi_pos, Real.rpow_two,
    div_mul_eq_div_div, div_self (phi_rpow_pos σ).ne']

theorem fraction_upper (σ : ℝ) : S (σ + 1) / S (σ + 2) = 1 / phi := by
  unfold S
  rw [mul_div_mul_left _ _ Real.pi_ne_zero, Real.rpow_add phi_pos, Real.rpow_add phi_pos,
    Real.rpow_one, Real.rpow_two, mul_div_mul_left _ _ (phi_rpow_pos σ).ne']
  have := phi_pos.ne'
  field_simp

/-- The identity `1/φ² + 1/φ = 1` that makes the two consecutive fractions add up. -/
theorem golden_fractions : 1 / phi ^ 2 + 1 / phi = 1 := by
  have hp : phi ≠ 0 := phi_pos.ne'
  have e : 1 / phi ^ 2 + 1 / phi = (1 + phi) / phi ^ 2 := by field_simp
  rw [e, add_comm, ← phi_sq, div_self (pow_ne_zero 2 hp)]

/-- Proposition 12: with `log d = S`, `d_A ≤ d_B` iff `S_A ≤ S_B` iff `f_A = S_A/(S_A+S_B) ≤ ½`. -/
theorem page_condition (SA SB : ℝ) (hA : 0 < SA) (hB : 0 < SB) :
    SA / (SA + SB) ≤ 1 / 2 ↔ SA ≤ SB := by
  rw [div_le_iff₀ (by linarith)]; constructor <;> intro h <;> linarith

theorem page_dims (SA SB : ℝ) : Real.exp SA ≤ Real.exp SB ↔ SA ≤ SB := Real.exp_le_exp

/-- The deficit of Page, `d_A/2d_B = ½ e^(S_A − S_B)`. -/
theorem page_deficit (SA SB : ℝ) :
    Real.exp SA / (2 * Real.exp SB) = 1 / 2 * Real.exp (SA - SB) := by
  rw [Real.exp_sub]
  have := (Real.exp_pos SB).ne'
  field_simp

/-! ## 15. No excess (Proposition 13) -/

/-- `S(x) = S(x+2) − S(x+1)`, from `φ² = φ + 1`. -/
lemma S_fib (x : ℝ) : S x = S (x + 2) - S (x + 1) := by
  unfold S
  rw [Real.rpow_add phi_pos, Real.rpow_add phi_pos, Real.rpow_two, Real.rpow_one]
  linear_combination (-π * phi ^ x) * phi_sq

lemma S_fib' (y : ℝ) : S y + S (y + 1) = S (y + 2) := by
  have := S_fib y; linarith

/-- Proposition 13, eq. (bulk): the bulk below a level is the count by area of a level less one
level, `∑_{j=0}^k S(σ₀+j) = S(σ₀+k+2) − S(σ₀+1)`. -/
theorem bulk (σ0 : ℝ) (k : ℕ) :
    ∑ j ∈ Finset.range (k + 1), S (σ0 + (j : ℝ)) = S (σ0 + k + 2) - S (σ0 + 1) := by
  induction k with
  | zero =>
    simp
    linarith [S_fib σ0]
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    have h := S_fib' (σ0 + n + 1)
    have a3 : σ0 + (n : ℝ) + 2 = σ0 + n + 1 + 1 := by ring
    have a1 : σ0 + ((n + 1 : ℕ) : ℝ) = σ0 + n + 1 := by push_cast; ring
    rw [a3, a1]
    linarith

/-- The bulk does not exceed a boundary: it is short of `S(σ₀+k+2)` by `S(σ₀+1) > 0`. -/
theorem bulk_lt (σ0 : ℝ) (k : ℕ) :
    ∑ j ∈ Finset.range (k + 1), S (σ0 + (j : ℝ)) < S (σ0 + k + 2) := by
  rw [bulk]; linarith [S_pos (σ0 + 1)]

/-! ## 16. The throat converges (Proposition 14) -/

/-- A radial null geodesic of energy `E` reaches the centre at the affine parameter
`∫₀^∞ e^(−w) dw / E = 1/E`. -/
theorem affine_parameter (E : ℝ) : ∫ w in Ioi (0 : ℝ), Real.exp (-w) / E = 1 / E := by
  rw [integral_div, integral_exp_neg_Ioi_zero]

/-- … while the proper distance `∫₀ʷ dw = w` along the scale is unbounded. -/
theorem proper_distance_unbounded (n : ℕ) : ∫ _ in (0 : ℝ)..n, (1 : ℝ) = n := by simp

/-- The metric of the throat in an orthonormal frame, `η = diag(−1, 1, 1, 1, 1)`. -/
def eta5 : Fin 5 → ℤ := ![-1, 1, 1, 1, 1]
/-- The metric components `g_ab`, equal to `η_a` when `a = b` and `0` otherwise. -/
def gmet (a b : Fin 5) : ℤ := if a = b then eta5 a else 0
/-- Constant curvature `−1`: `R_ABCD = −(g_AC g_BD − g_AD g_BC)`. -/
def riem (a b c d : Fin 5) : ℤ := -(gmet a c * gmet b d - gmet a d * gmet b c)
/-- Indices raised with the inverse metric, which for `diag(±1)` is the metric itself. -/
def riemUp (a b c d : Fin 5) : ℤ := eta5 a * eta5 b * eta5 c * eta5 d * riem a b c d

/-- Proposition 14: `R_ABCD R^ABCD = 2n(n−1) = 40` for `n = 5`. -/
theorem kretschmann : ∑ a, ∑ b, ∑ c, ∑ d, riem a b c d * riemUp a b c d = 40 := by
  -- 625 integer terms; if `decide` is slow in your setup,
  -- `simp [Fin.sum_univ_five, riemUp, riem, gmet, eta5]` evaluates the same sum.
  decide

/-- `R_AB = −4 g_AB` gives `R_AB t^A t^B = 4` for a unit timelike `t` and `0` for a null `k`. -/
theorem convergence_condition (gtt gkk : ℝ) (ht : gtt = -1) (hk : gkk = 0) :
    -4 * gtt = 4 ∧ -4 * gkk = 0 := by
  constructor <;> norm_num [ht, hk]

/-! ## 17. Confinement and the two counts (§4.5, §5.4) -/

/-- The colour gap of a level, `Δ(σ) = (√2 π/√M_PCF) φ^(−σ/2)`. -/
def Dcol (σ : ℝ) : ℝ := √2 * π / √Mpcf * phi ^ (-σ / 2)

/-- Eq. (gapratio): `Δ(σ)/T_GH(σ) = 2π²/√M_PCF` at every level. -/
theorem gap_ratio (σ : ℝ) : Dcol σ / TGH σ = 2 * π ^ 2 / √Mpcf := by
  unfold Dcol TGH Hrate
  have h1 : √Mpcf ≠ 0 := (Real.sqrt_pos.mpr Mpcf_pos).ne'
  have h2 : phi ^ (-σ / 2) ≠ 0 := (phi_rpow_pos _).ne'
  have h3 : (√2 : ℝ) ≠ 0 := sqrt2_pos.ne'
  have hπ := Real.pi_pos.ne'
  field_simp; exact div_self (phi_rpow_pos _).ne'

/-- The ratio set against the Higuchi bound: `Δ²/2H² = π³/(q² M_PCF)` with `q² = 2π`. -/
theorem higuchi_ratio (σ : ℝ) : Dcol σ ^ 2 / (2 * Hrate σ ^ 2) = π ^ 3 / ((2 * π) * Mpcf) := by
  unfold Dcol Hrate
  simp only [mul_pow, div_pow]
  rw [sqrt2_sq, Real.sq_sqrt Mpcf_pos.le, phi_half_sq]
  have h2 : phi ^ (-σ) ≠ 0 := (phi_rpow_pos _).ne'
  have hM := Mpcf_pos.ne'
  have hπ := Real.pi_pos.ne'
  field_simp

/-- Eq. (counts): `N(m)/S_BH(m) = m_×/m` with `N = m/M`, `S_BH = 4πm²/m_P²`,
`m_× = m_P²/4πM`. -/
theorem counts_ratio (m M mP : ℝ) (hm : 0 < m) (hM : 0 < M) (hP : 0 < mP) :
    (m / M) / (4 * π * m ^ 2 / mP ^ 2) = (mP ^ 2 / (4 * π * M)) / m := by
  have hπ := Real.pi_pos.ne'
  have := hm.ne'; have := hM.ne'; have := hP.ne'
  field_simp

end Lifetime
