# Erdős #796 — exact value g3(91) = 67

Finite partial result only. The asymptotic question of Erdős Problem #796
(whether g3(n) = n log log n / log n + (c+o(1)) n / log n) is untouched.
Problem #796 carries no prize in the teorth/erdosproblems database
(read 2026-12-28); nothing here is prize-eligible, complete, emerald or diamond.

## Definition
g3(n) = largest |A| for A ⊆ {1,…,n} such that every integer m has at most
two representations m = a·b with a < b and a,b ∈ A. This is OEIS A401834.

## Result
- **g3(91) = 67**, conditional on the cited prior exact value g3(90) = 66.
  - Lower bound: explicit 67-element witness in `results.json`
    (checked from the definition by `verify.py` and `verify2.py`).
  - Upper bound: g3(n) ≤ g3(n−1) + 1 (delete n from an optimal set), so
    g3(91) ≤ g3(90) + 1 = 67 given the cited g3(90) = 66.
- Also 67 ≤ g3(92) ≤ 68 (explicit 67-witness in `results.json`; upper bound
  again by the increment bound). g3(92) exact is **not** claimed: CP-SAT
  (pair-variable encoding, 4 workers, nice -n 10) and CaDiCaL SAT
  (6-set clauses + sequential-counter cardinality) returned UNKNOWN /
  no verdict at target 68 on 2026-12-28 under shared load; a longer
  CP-SAT run (pair encoding, 4 workers, nice -n 10) also returned
  UNKNOWN after 1400 s.

## Prior work cited (not ours)
- OEIS A401834 (Seiichi Manyama, Nov 2026): exact terms to n = 65, a(65) = 50;
  b-file and Links read directly 2026-12-28 (Links: b-file table and
  T. F. Bloom, Erdős Problem 796 only).
- Shlok Bendkule, aiXiv:2612.03873 (12 Dec 2026): g3(66..75) exact.
- Aleznox, Erdős Problem a Day submission gwuwr5 (reviewed 2026-12-26,
  PARTIAL): g3(81..90) = 60,61,62,62,63,64,65,65,66,66, building on
  Jude Wallis's table to n = 80 (g3(80) = 59). The upper-bound side of
  g3(90) = 66 rests on that submission's CP-SAT infeasibility results,
  which we did not rerun to completion (our own CP-SAT/HiGHS attempts at
  n = 90, target 67, returned UNKNOWN within 100 s); hence the explicit
  conditional statement above.

## Novelty check (2026-12-28, before computing and again before publishing)
OEIS A401834 page, b-file (ends n = 65) and Links; Erdős Problem a Day
#796 submissions (latest exact table ends n = 90, 26 Dec 2026); Zenodo /
DataCite search for A401834 (only Bendkule's deposit located);
teorth/erdosproblems data/problems.yaml (#796 open, no prize, A401834).
No exact value at n = 91 located. A negative search is not proof of priority.

## How the witness was found
OR-Tools CP-SAT, pair-variable encoding: x_i ∈ {0,1} for i ∈ [91],
y_{a,b} = x_a ∧ x_b for factor pairs of products with ≥3 representations,
Σ_{a·b=m} y_{a,b} ≤ 2 for each such m, Σx ≥ 67, primes in (n/2, n] fixed
in A (exactly one representation involves such a prime). Feasible solution
found in 39.2 s (4 workers, nice -n 10, shared load). The solver is only a
witness finder here: optimality uses the increment bound + cited g3(90),
not solver infeasibility. Search script: `search796.py` (requires
`pip install ortools`); verification needs only the Python standard library.

## Verification
- `python3 verify.py` — witness validity from the definition (product
  representation counts), plus negative controls: every single-element
  addition to the 91-witness is rejected (24/24), duplicate/out-of-range/
  dense-set controls rejected.
- `python3 verify2.py` — second implementation: brute-force exact
  g3(1..12) from the definition matches OEIS A401834 b-file prefix;
  witnesses rechecked by direct triple search.
- `bash run.sh` runs both. `SHA256SUMS` lists file hashes.

## Disclosure
Signed: David Balsa <davidbp87@gmail.com>. Consent: yes. This work was
produced with Muse (Meta) Spark 1.3 under David Balsa's authorisation;
David Balsa did not personally check the mathematics or code. Not peer
reviewed. Submission email prepared separately by the parent agent;
published ≠ sent.
