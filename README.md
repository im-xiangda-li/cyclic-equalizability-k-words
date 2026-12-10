# Cyclic equalizability of binary words

| Manuscript | Files |
| --- | --- |
| **A Shortest Counterexample to Cyclic Equalizability of Three Binary Words** (Xiangda Li, 10 December 2026) | [PDF](paper/shortest-counterexample.pdf) / [LaTeX](paper/shortest-counterexample.tex) |
| **Two-page discussion draft** (8 December 2026) | [PDF](paper/discussion-draft.pdf) / [LaTeX](paper/discussion-draft.tex) |
| **Extended research notes** | [Read on GitHub](paper/cyclic_equalizability_k_words.md) |

The PDFs are manuscript drafts. The December 10 version adds the full classification at length four and puts the proof in context with related work.

## The three-word question

Can several words be turned into rotations of one another by inserting the same letters in the same gaps of each word? Shinagawa and Nuida showed that this is always possible for two equal-length binary words with the same number of ones, and asked about three words. [FCT 2025, Section 6](https://arxiv.org/html/2507.04916v1#S6)

The triple `0011`, `0101`, `1100` gives a negative answer. Each pair can be equalized. For the triple, no simultaneous insertion works at any output length, even with auxiliary letters. Four is the smallest possible input length. The manuscript classifies all equal-weight binary triples of length four and shows that the shift equations modulo two can be solvable even when equalization is impossible. [Read the core proof in Markdown](paper/three_binary_words.md)

## Reproduce the examples

The manuscript's finite checks require Python 3.10 or later and use only the standard library. Run from the repository root.

```sh
python3 scripts/check_short_examples.py
```

Use `python` in place of `python3` if that is how Python is installed. The script checks the four symmetry classes, the insertion witnesses, and the modulo-two example. The proof in Section 2 of the manuscript covers all output lengths.

The extended research notes include additional results on binary tuples and computational classifications through length seven. Section 3 of those notes contains an incomplete decidability argument for arbitrary finite alphabets. To run the companion verification suite, use Python 3.10+, GNU Make, and a C++20 compiler (`g++` by default).

```sh
make verify
```

To rebuild either manuscript with a standard LaTeX installation, run the corresponding command from the repository root.

```sh
pdflatex -output-directory=paper paper/shortest-counterexample.tex
pdflatex -output-directory=paper paper/discussion-draft.tex
```

Run each command twice to resolve references.

## Related work

- Thongjarast, Pasiphol, and Ruangwises characterize cyclic equalizability for pairs over finite alphabets using Parikh vectors. [arXiv:2604.19504](https://arxiv.org/abs/2604.19504v2)
- Nuida, Shinagawa, and Numata use characteristic-two shift equations to study single-cut card protocols. [IACR ePrint 2026/2960](https://eprint.iacr.org/2026/2960)
- Ikeda and Shinagawa formulate restricted insertion as an integer optimization problem. Thongjarast establishes zero-only equalizability for equal-weight binary pairs, and Kawabe gives asymptotically sharp bounds on the required insertions. [Ikeda and Shinagawa](https://arxiv.org/abs/2509.17595) / [Thongjarast](https://arxiv.org/abs/2607.18452v1) / [Kawabe](https://arxiv.org/abs/2612.05172)

## Citation

Li, Xiangda. *A Shortest Counterexample to Cyclic Equalizability of Three Binary Words*. Manuscript draft, 10 December 2026. [Manuscript](paper/shortest-counterexample.pdf)

## License

The repository code uses the [MIT License](LICENSE). Copyright 2026 Xiangda Li for the manuscript and discussion draft PDFs and their LaTeX sources.
