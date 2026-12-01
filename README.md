# Lean workspace — lefttosolve.com

Lean 4 + Mathlib workspace for problems from https://lefttosolve.com.

## Setup
```
curl -sSf https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh | sh -s -- -y --default-toolchain none
lake update          # fetches Mathlib and its cache
```

## Check a file
```
lake env lean statements/oeis-a005846.lean   # must compile with exactly one `sorry` (body of `main`)
lake env lean scratch/a005846_sanity.lean    # sanity check: Euler's A = 39, B = 41
```

## Contents
- `statements/oeis-a005846.lean` — FORMALIZE task for OEIS A005846: for every `A` there is `B`
  with `n^2 + n + B` prime for all `0 ≤ n ≤ A` (open; follows from the prime k-tuples conjecture,
  Mollin 1997, Thm 2.1).
- `scratch/` — sanity checks, not for submission.
