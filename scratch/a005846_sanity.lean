import Mathlib
-- Sanity check of the statement shape: Euler's example A = 39, B = 41 (not part of the submission).
example : ∀ n : ℕ, n ≤ 39 → (n ^ 2 + n + 41).Prime := by
  intro n hn
  interval_cases n <;> norm_num
-- and A = 40 fails for B = 41
example : ¬ (40 ^ 2 + 40 + 41 : ℕ).Prime := by norm_num
