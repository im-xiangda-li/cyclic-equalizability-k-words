# Cyclic Equalizability for $k \ge 3$ Words

**Decidability, Cohomological Characterization, Polynomial Bounds, and Structural Rigidity**

This repository contains the complete mathematical monograph and reproducible independent verification suite resolving the central open problem on **cyclic equalizability of $k \ge 3$ words**, introduced by K. Shinagawa and K. Nuida (*FCT 2025*, `arXiv:2507.04916`), posed for $k = 3$ binary words by G. Fici (*WORDS 2025 Open Problem Session*, July 2025), and highlighted as the primary open direction by S. Thongjarast, N. Pasiphol, and S. Ruangwises (*ICTAC 2026*, `arXiv:2604.19504v2`).

## Main Results

Read the full self-contained proofs in [`paper/cyclic_equalizability_k_words.md`](paper/cyclic_equalizability_k_words.md):

1. **Theorem 1 (Universal Decidability, All $k \ge 2$ and All $\Sigma$)**: Proves an explicit computable upper bound $N \le B(n, k)$ via successive-minima lattice scale separation, elementary torus grid isoperimetry ($m \ge 2$), and Bézout/Diophantine cylinder compression ($m = 1$), establishing **decidability** of general $k$-word cyclic equalizability over arbitrary finite alphabets.
2. **Theorem 2 (Exact Cohomological Characterization for Binary $k$-Tuples, All $k \ge 2$)**: Equal-weight binary words $w_1, \dots, w_k \in \{0, 1\}^n$ are cyclically equalizable **if and only if** there exist $(N, P, \delta_2, \dots, \delta_k)$ satisfying **(I) Discrete Curl-Free** and **(II) Coset Balance** — equivalently, an *unconstrained* integer potential $F : \mathbb{Z}_N \to \mathbb{Z}$ with $\Delta_r F = g_r$ — proved via a 10-line **Level-Set Coset Separation** construction ($N' \le n N$).
3. **Theorem 3 (Explicit Polynomial Length Bound & $\mathbf{NP}$ Membership for Binary $k = 3$)**: Dual hexagonal contour decomposition on the triangulated 2-torus gives $N \le 2 n^{12}$ ($N \le 2 n^{11}$ without constant columns), placing binary 3-word cyclic equalizability in **$\mathbf{NP}$**.
4. **Theorem 4 (Negative Resolution of Fici's WORDS 2025 Problem, Infinite Separating Family $T_m$, & Classification for $n \le 7$)**:
   - Proves `(1100, 1010, 0011)` is the unique (up to symmetry) minimal non-equalizable binary triple ($n = 4$), impossible over any extended alphabet $\Sigma \supseteq \{0, 1\}$, yielding card-based information erasure impossibility.
   - Proves $T_m = ((0011)^m, (0101)^m, (1100)^m)$ is **not** cyclically equalizable for any $m \ge 1$, yet satisfies Discrete Curl-Free identically at $N = 4m, \delta = (4, 8)$ for all $m \ge 3$ — proving Coset Balance is strictly indispensable.
   - Completely classifies all $106$ canonical reduced binary triples for $n \in \{3, 4, 5, 6, 7\}$ ($68$ literally verified YES, $38$ unbounded-$N$ certified NO).
5. **Theorem 5 (Complete Characterization & $O(kn)$ Algorithm for $k \ge 3$ Permutations)**: Distinct-letter words ($k \ge 3$) are cyclically equalizable iff, after deleting constant columns, they are cyclic shifts of one another; $n = 3$, `(012, 021, 102)`, is minimal over general alphabets.
6. **Theorem 6 ($0$-Cyclic Equalizability for Fixed $k$ & Strict Separation)**: Exact circular gap-sum characterization giving a polynomial-time algorithm for fixed $k \ge 2$, and proof that `(000111, 010101, 101010)` is $\{0, 1\}$-CE ($N = 8, S = \texttt{00101101}$) yet **neither $0$-CE nor $1$-CE** for any $N$.
7. **Theorem 7 (Failure of Helly-3 for $k = 4$)**: `(0011, 0101, 0110, 1010)` is **not** cyclically equalizable for any $N$, while all four of its 3-subsets are cyclically equalizable.

## Quick Verification

Requirements: Python 3.10+ (standard library only) and `g++` with C++20 support.

```bash
make verify
```

Or run individual verifiers directly:

```bash
# Literal simultaneous-insertion verification of Theorems 2, 4, 6, 7, Lemma 2.3, and 6-ary N=23 witness
python3 scripts/verify_all_theorems.py

# Exhaustive literal verification of all 68 canonical reduced binary YES triples for n = 3..7
g++ -O3 -std=c++20 scripts/verify_n3_to_n7_all.cpp -o build/verify_n3_to_n7_all && ./build/verify_n3_to_n7_all

# Exact rational RREF + Fourier-Motzkin unbounded-N impossibility certificates for all 38 NO triples (n = 4..7)
python3 scripts/certify_no_unbounded_N.py

# Exhaustive S_3 permutation check (2 YES, 18 NO) and n = 4..6 calg_fail diagnostics
g++ -O3 -std=c++20 scripts/explore_deep.cpp -o build/explore_deep && ./build/explore_deep

# Ternary range-2 potential construction and Level-Set Coset Separation demo
python3 scripts/verify_levelset_and_ternary.py
```

## Repository Layout

```text
.
├── paper/
│   └── cyclic_equalizability_k_words.md   # Full proofs, classification tables, and novelty audit
├── scripts/
│   ├── verify_all_theorems.py             # Independent literal verification of Theorems 2, 4, 6, 7
│   ├── verify_n3_to_n7_all.cpp            # Exhaustive n = 3..7 YES literal verifier (68 witnesses)
│   ├── certify_no_unbounded_N.py          # Exact rational Fourier-Motzkin NO certifier (38 triples)
│   ├── explore_deep.cpp                   # S_3 permutation verifier & calg_fail diagnostics
│   └── verify_levelset_and_ternary.py     # Level-set separation & 10-column ternary range-2 blob
├── data/
│   └── n7_no_list.txt                     # The 25 canonical reduced binary NO triples for n = 7
├── Makefile
├── LICENSE
└── README.md
```

## License

Released under the [MIT License](LICENSE).
