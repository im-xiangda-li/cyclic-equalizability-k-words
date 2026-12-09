# A shortest counterexample to cyclic equalizability of three binary words

Cyclic equalization inserts the same symbols into the same gaps of several equal-length words. Each resulting word can then be rotated independently. Shinagawa and Nuida proved that every pair of equal-length binary words of equal Hamming weight can be equalized and asked whether the same holds for three words. [FCT 2025, Section 6](https://arxiv.org/html/2507.04916v1#S6)

For example, inserting a zero after the third letter turns `0011` and `0101` into `00101` and `01001`, which are rotations of each other. Adding a third word can make a common insertion impossible.

## The length-four counterexample

**Theorem.** The equal-weight words `0011`, `0101`, and `1100` cannot be cyclically equalized by simultaneous insertion over any alphabet containing 0 and 1. They are a shortest counterexample among equal-length, equal-weight binary triples.

**Proof.** Suppose the expanded words have length $N$. Let $0\le p_0<p_1<p_2<p_3<N$ be the common positions occupied by the original letters. Let $F(j)$ be the indicator of the letter 1 at position $j$ of the first expanded word. Work in $\mathbb Z/N\mathbb Z$. Since the other two expanded words are rotations of the first, their indicators have the form $F(j+d)$ and $F(j+b)$ for some $d,b$. Write $\mathbf 1_p$ for the indicator of the position $p$.

At inserted positions the three words agree. At original positions their letters give the following integer differences.

$$
\begin{aligned}
g_2(j)&=F(j+d)-F(j)=(\mathbf 1_{p_1}-\mathbf 1_{p_2})(j),\\
g_3(j)&=F(j+b)-F(j)
 =(\mathbf 1_{p_0}+\mathbf 1_{p_1}-\mathbf 1_{p_2}-\mathbf 1_{p_3})(j).
\end{aligned}
$$

In particular $d\ne 0$. Applying the two shifts in either order gives
$g_3(j)-g_2(j)-g_3(j+d)+g_2(j+b)=0$. Collecting the positive and negative indicator terms gives an equality of multisets modulo $N$.

$$
\{p_0,p_2-d,p_3-d,p_1-b\}
=
\{p_3,p_0-d,p_1-d,p_2-b\}.
$$

The two terms $p_2-d,p_3-d$ on the left are distinct from both $p_0-d,p_1-d$ on the right. They must match $p_3,p_2-b$. The remaining two terms on the left must match $p_0-d,p_1-d$. Thus $p_3$ equals $p_2-d$ or $p_3-d$, and $p_0$ equals $p_0-d$ or $p_1-d$. Because $d\ne 0$, this forces $p_3+d=p_2$ and $p_0+d=p_1$ modulo $N$. The positive integer $(p_1-p_0)+(p_3-p_2)$ is therefore divisible by $N$, even though it is less than $N$. The indicator of 1 makes the argument valid for arbitrary common auxiliary letters.

For lengths up to three, words of any given binary weight are either identical or have exactly one occurrence of one of the symbols. Such words are already rotations of each other. This gives the claimed minimality.

## Why the modulo-two equations alone do not suffice

The counterexample and the equalizable triple `(1010, 1100, 0101)` have identical coordinatewise XOR differences from their respective first words, namely `0110` and `1111`. For the equalizable triple, inserting a 1 after the third letter gives `10110`, `11010`, and `01011`. The latter two are left rotations of the first by two and four positions.

With these shifts and the same original positions, the first expanded word solves both difference equations over $\mathbb F_2$ for either triple. The theorem rules out a cyclic equalization for one of them. This illustrates a limitation of the shift equations when used alone. [Nuida, Shinagawa, and Numata, Section 2.2](https://eprint.iacr.org/2026/2960)

This note gives a short version of the repository's original argument. The project used AI-assisted exploration and proof drafting.
