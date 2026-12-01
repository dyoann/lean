import Mathlib

/-!
# A005846: Primes of the form k^2 + k + 41.

Source: https://oeis.org/A005846
Credit: @dyoann

The OEIS entry records (comments of Jun 22 2008 and Aug 31 2009) the following question.
E. Wegrzynowski asserted: "It is possible to find a polynomial of the form n^2 + n + B that
gives prime numbers for n = 0, ..., A, A being any number."  T. D. Noe answered:
"Mollin's Theorem 2.1 shows that any A is possible if the Prime k-tuples Conjecture is
assumed" (R. A. Mollin, *Prime-producing quadratics*, Amer. Math. Monthly 104 (1997)).

The open problem is the unconditional statement: for every natural number `A` there is a
`B` such that `n^2 + n + B` is prime for every `n = 0, 1, ..., A`.

Reading of the source:
* `n` ranges over the integers `0 ≤ n ≤ A`, exactly as in the quoted sentence.
* `B` is a natural number. Taking `B : ℤ` would not change the statement: `n = 0` forces
  `B` itself to be prime, hence positive.
* Only existence is asserted ("any A is possible"); no claim about infinitely many `B`
  or about `B` being minimal.
* `A = 39`, `B = 41` is Euler's classical example (n^2 + n + 41 is prime for 0 ≤ n ≤ 39).
-/

namespace OMA.S_oeis_a005846

/-- For every `A`, some quadratic `n^2 + n + B` takes prime values at all `n = 0, …, A`. -/
theorem main : ∀ A : ℕ, ∃ B : ℕ, ∀ n : ℕ, n ≤ A → (n ^ 2 + n + B).Prime := by
  sorry

end OMA.S_oeis_a005846
