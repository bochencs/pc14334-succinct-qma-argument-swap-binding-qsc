import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

/-! Exact score and coverage bounds used in the successive-cut argument.
The quantum and computational hypotheses enter as explicit scalar inequalities. -/

namespace PC14334

/-- Recording only first wins. All probabilities are averaged over the T steps. -/
theorem recorded_fraction (a eps win fresh old missing budget : ℝ)
    (hwin : (1 - a) / 2 - eps ≤ win)
    (hsplit : win = fresh + old) (hfresh : fresh ≤ budget)
    (hold : old ≤ (1 - missing) / 2) :
    missing ≤ a + 2 * eps + 2 * budget := by
  linarith

/-- Weighted objective with at most two additional tests. In (4), w = u^8 and r = u^4. -/
theorem direct_and_auxiliary (loss w r S S' : ℝ)
    (hw : 0 < w) (hs : 0 ≤ S) (hs' : S' ≤ 2) (hl : 0 ≤ loss)
    (h : loss + w * (S - S') ≤ 20 * w * r)
    (hsmall : r ≤ 1 / 20) :
    loss ≤ 3 * w ∧ S ≤ S' + 20 * r := by
  constructor
  · have h1 := mul_le_mul_of_nonneg_left hs' hw.le
    have h2 := mul_nonneg hw.le hs
    have h3 := mul_le_mul_of_nonneg_left hsmall hw.le
    nlinarith
  · apply le_of_mul_le_mul_left _ hw
    nlinarith

/-- Lower bound conditional on a far word, allowing one discarded block. -/
theorem discarded_checks (u far reject hit : ℝ)
    (hu : 0 < u) (hfar : 0 ≤ far)
    (hreject : u + hit ≤ reject)
    (htest : far * (reject - hit) ≤ 6 * u ^ 4) :
    far ≤ 6 * u ^ 3 := by
  have h := mul_le_mul_of_nonneg_left hreject hfar
  apply le_of_mul_le_mul_left _ hu
  nlinarith

/-- Markov bound in the presence of one unprotected block. -/
theorem missing_markov (u tau bad : ℝ)
    (hu : 0 < u) (hb : 0 ≤ bad) (ht : 100 * u ≤ tau)
    (hm : bad * (tau / 3 - tau / 8) ≤ 10 * u ^ 4) :
    bad ≤ u ^ 3 := by
  have h := mul_le_mul_of_nonneg_left ht hb
  have extra : 0 ≤ u ^ 4 := by nlinarith [sq_nonneg (u ^ 2)]
  apply le_of_mul_le_mul_left _ hu
  nlinarith

/-- Two marginal samples decode to the same label within a common ball. -/
theorem common_decoding {W A : Type} (d : W → W → ℝ)
    (triangle : ∀ x y z, d x z ≤ d x y + d y z)
    (f : W → A) (c y x z : W) (t : ℝ)
    (correct : ∀ a, d a c ≤ t → f a = f c)
    (hy : d y c ≤ t / 3) (hx : d x y ≤ t / 3)
    (hz : d z y ≤ t / 3) (ht : 0 ≤ t) :
    f x = f z := by
  exact (correct x (by linarith [triangle x y c])).trans
    (correct z (by linarith [triangle z y c])).symm

theorem telescoping (p : ℕ → ℝ) (e : ℝ) (r : ℕ)
    (step : ∀ i < r, p (i + 1) ≤ p i + e) :
    p r ≤ p 0 + r * e := by
  induction r with
  | zero => simp
  | succ r ih =>
    have prior := ih (fun i hi => step i (Nat.lt_succ_of_lt hi))
    have last := step r (Nat.lt_succ_self r)
    rw [Nat.cast_succ]
    nlinarith

theorem cut_contradiction (p : ℕ → ℝ) (u : ℝ) (r : ℕ)
    (hu : 0 < u) (hsmall : u ≤ 1 / 1024) (hr : (r : ℝ) * u ≤ 1 / 100)
    (start : p 0 ≤ 3 / 4 + 8 * u ^ 3)
    (step : ∀ i < r, p (i + 1) ≤ p i + 15 * u ^ 3)
    (finish : 1 - 8 * u ^ 3 ≤ p r) : False := by
  have bound := telescoping p (15 * u ^ 3) r step
  have h2 : u ^ 2 ≤ 1 := by nlinarith
  have h3 := mul_le_mul_of_nonneg_right hsmall (sq_nonneg u)
  have h4 := mul_le_mul_of_nonneg_right hr (sq_nonneg u)
  nlinarith

#print axioms recorded_fraction
#print axioms direct_and_auxiliary
#print axioms discarded_checks
#print axioms missing_markov
#print axioms common_decoding
#print axioms telescoping
#print axioms cut_contradiction

end PC14334
