# Cyclic Equalizability for $k \ge 3$ Words

Can several words be made into rotations of one another by inserting the same symbols at the same positions in each word? Shinagawa and Nuida proved that two binary words of the same length and Hamming weight always admit such insertions. They asked whether this remains true for three words. [FCT 2025, Section 6](https://arxiv.org/html/2507.04916v1#S6)

**The three-word answer is no.** The three length-four words `0011`, `0101`, and `1100` each contain two ones. Every pair can be equalized, but the triple cannot, regardless of the number or type of auxiliary symbols. Length four is minimal. [Read the self-contained proof](paper/three_binary_words.md)

## Further results

The [longer research notes](paper/cyclic_equalizability_k_words.md) develop an algebraic characterization for binary tuples, a polynomial witness bound for binary triples, and an exact classification of the reduced binary triples of lengths three through seven. They also discuss restricted insertions and give a length-four quadruple whose three-element subsets can each be equalized.

The proposed decidability argument for arbitrary finite alphabets and $k \ge 3$ still has proof gaps. The length-four counterexample and its proof do not depend on that argument.

## Related work

- Thongjarast, Pasiphol, and Ruangwises characterized equalizability for two words over arbitrary finite alphabets. [arXiv:2604.19504v2](https://arxiv.org/abs/2604.19504v2)
- Nuida, Shinagawa, and Numata use characteristic-two shift equations in their study of single-cut card protocols. The short proof note includes an example showing what the equations alone can miss. [IACR ePrint 2026/2960](https://eprint.iacr.org/2026/2960)
- Ikeda and Shinagawa formulated restricted insertion as an integer optimization problem. Kawabe obtained asymptotically sharp bounds for zero-only insertion with two words. [arXiv:2509.17595](https://arxiv.org/abs/2509.17595) · [arXiv:2612.05172](https://arxiv.org/abs/2612.05172)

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
│   ├── three_binary_words.md               # Self-contained proof of the length-four counterexample
│   └── cyclic_equalizability_k_words.md   # Longer research notes, proofs, and classification tables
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
