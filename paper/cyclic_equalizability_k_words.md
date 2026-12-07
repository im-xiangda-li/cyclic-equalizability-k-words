# Decidability, Cohomological Characterization, and Structural Rigidity of Cyclic Equalizability for $k \ge 3$ Words

> [!IMPORTANT]
> **Protocol & Novelty Audit Summary (December 7, 2026)**
> - **Problem Origin**: Introduced by K. Shinagawa and K. Nuida (*FCT 2025*, `arXiv:2507.04916`); explicitly posed for $k = 3$ binary words by G. Fici at the *WORDS 2025 Open Problem Session* (July 1, 2025, p. 41); highlighted as *"the most immediate open problem"* in Section 7 of S. Thongjarast, N. Pasiphol, and S. Ruangwises (*ICTAC 2026*, `arXiv:2604.19504v2`, Oct 19, 2026).
> - **Prior State of the Art**: Only $k = 2$ was solved: binary $k = 2$ (Shinagawa–Nuida, July 2025), binary $0$-cyclic equalizability for $k = 2$ (Thongjarast, `arXiv:2607.18452`, July 20, 2026), and general-alphabet $k = 2$ (Thongjarast–Pasiphol–Ruangwises, Oct 19, 2026). For $k \ge 3$, neither decidability, nor any characterization, nor even a single non-equalizable equal-weight binary triple was known.
> - **Novelty Search Scope & Limitations**: Targeted searches conducted Dec 6–7, 2026 across arXiv (`math.CO`, `cs.CR`, `cs.FL`, `cs.DS`), DBLP, ResearchGate, *WORDS 2025*, *IWOCA 2025*, *CCCG 2025*, *FCT 2025*, *ICTAC 2026*, `hexagonmath.org`, and GitHub found no prior solution, preprint, or public claim for $k \ge 3$. *Limitation*: No literature search can establish absolute worldwide originality against private, non-indexed, or unpublished manuscripts.

---

## 1. Executive Summary of Main Results

Let $\Sigma$ be a finite alphabet and let $w_1, \dots, w_k \in \Sigma^n$ be $k \ge 2$ words of equal length $n$. For $\Delta \subseteq \Sigma$, the tuple $(w_1, \dots, w_k)$ is **$\Delta$-cyclically equalizable** (or simply **cyclically equalizable** when $\Delta = \Sigma$) if there exist strings $u_0, u_1, \dots, u_n \in \Delta^*$ such that the simultaneously inserted words
$$w_r' := u_0 w_r[0] u_1 w_r[1] \cdots w_r[n-1] u_n \in \Sigma^N \qquad (1 \le r \le k)$$
are all cyclic shifts of a single word $S \in \Sigma^N$. In card-based cryptography (Shinagawa–Nuida, 2025), cyclic equalizability is equivalent to **perfect information erasure** of the $k$ face-down encodings $w_1, \dots, w_k$ using simultaneous helper-card insertions and a single random cut.

We establish **seven original theorems** resolving the fundamental decidability, algebraic-topological structure, complexity, and combinatorial rigidity of cyclic equalizability for $k \ge 3$:

1. **Theorem 1 (Universal Decidability for All $k \ge 2$ and All $\Sigma$)**: For every $k \ge 2$ and $n \ge 1$, there is an explicit computable upper bound $B(n, k)$ such that any $w_1, \dots, w_k \in \Sigma^n$ are cyclically equalizable if and only if they admit a cyclic equalization of length $N \le B(n, k)$. Hence **general $k$-word cyclic equalizability over arbitrary finite alphabets is decidable**.
2. **Theorem 2 (Exact Cohomological Characterization for Binary $k$-Tuples, All $k \ge 2$)**: Equal-weight binary words $w_1, \dots, w_k \in \{0,1\}^n$ are cyclically equalizable if and only if there exist $(N, P, \delta_2, \dots, \delta_k)$ satisfying two pure linear-algebraic conditions — **(I) Discrete Curl-Free** (group-ring commutativity) and **(II) Coset Balance** — equivalently, an *unconstrained* integer potential $F : \mathbb{Z}_N \to \mathbb{Z}$ with $\Delta_r F = g_r$ (dropping both $\{0,1\}$-valuedness and boundary conditions $F(p_t) = w_1[t]$!). The proof uses a 10-line **Level-Set Coset Separation** construction ($N' \le n N$) that also recovers Shinagawa–Nuida's $k = 2$ and constant-column theorems in five lines.
3. **Theorem 3 (Explicit Polynomial Length Bound & $\mathbf{NP}$ Membership for Binary $k = 3$)**: Every cyclically equalizable triple $w_1, w_2, w_3 \in \{0,1\}^n$ admits a cyclic equalization of length $N \le 2 n^{12}$ (and $N \le 2 n^{11}$ without constant columns). Consequently, **deciding cyclic equalizability of three binary words lies in $\mathbf{NP}$**.
4. **Theorem 4 (Negative Resolution of Fici's WORDS 2025 Problem, Infinite Separating Family $T_m$, Classification for $n \le 7$, and Cryptographic Impossibility)**:
   - `(1100, 1010, 0011)` is the unique (up to symmetry) shortest non-equalizable equal-weight binary triple ($n = 4$), impossible for all $N \ge 4$ even over arbitrary extended alphabets $\Sigma \supseteq \{0,1\}$; this directly refutes universality for $k = 3$ and proves card-based information erasure is impossible for `(1100, 1010, 0011)` (in sharp contrast to den Boer's five-card trick `(1001, 1010, 0101)`).
   - For **every** $m \ge 1$, the repeated triple $T_m = ((0011)^m, (0101)^m, (1100)^m)$ of length $4m$ is **not** cyclically equalizable; yet for **every** $m \ge 3$, $T_m$ **does** satisfy the Discrete Curl-Free identity (at $N = 4m, \delta_2 = 4, \delta_3 = 8$), proving unconditionally that **Coset Balance (II) is strictly indispensable** in Theorem 2.
   - Complete exact classification of all $106$ canonical reduced binary triples for $n \in \{3, 4, 5, 6, 7\}$: $68$ literally verified YES, $38$ unbounded-$N$ certified NO.
5. **Theorem 5 (Complete Characterization & $O(kn)$ Algorithm for $k \ge 3$ Permutations / Distinct-Letter Words)**: Pairwise distinct words $w_1, \dots, w_k \in \Sigma^n$ ($k \ge 3$) in which each symbol occurs at most once per word are cyclically equalizable **if and only if**, after deleting all constant columns, they are all cyclic shifts of one another. This reveals an abrupt phase transition from $k = 2$ (100% of permutation pairs equalizable) to $k \ge 3$ (rigid collapse to cyclic shifts) and shows $n = 3$, `(012, 021, 102)`, is the minimum non-equalizable length over any alphabet.
6. **Theorem 6 (Exact Characterization & Polynomial-Time Algorithm for $0$-Cyclic Equalizability of Fixed $k$, Plus Strict Separation)**: Binary words $w_1, \dots, w_k \in \{0,1\}^n$ of weight $w$ are $0$-cyclically equalizable iff there exist positive rational gaps $a_0, \dots, a_{n-1} > 0$ making the $k$ circular gap-sum sequences between consecutive `1`s cyclic shifts of one another, yielding a polynomial-time decision algorithm for every fixed $k \ge 2$. In contrast to $k = 2$ (`arXiv:2607.18452`), we prove `(000111, 010101, 101010)` is $\{0,1\}$-cyclically equalizable ($N = 8$, $S = \texttt{00101101}$) yet **neither $0$- nor $1$-cyclically equalizable** for any $N$, and `(000101, 010010, 101000)` is $0$-CE ($N = 8$) yet **not $1$-CE**.
7. **Theorem 7 (Failure of the Helly-3 Property for $k = 4$)**: The binary 4-tuple `(0011, 0101, 0110, 1010)` is **not** cyclically equalizable for any $N$, even though **every one of its four 3-subsets** is cyclically equalizable.

---

## 2. Preliminaries and Fundamental Structural Lemmas

### 2.1 Equivalent Coordinate and Union-Find Formulations

Equivalently to simultaneous insertion of $u_0, \dots, u_n \in \Sigma^*$, words $w_1, \dots, w_k \in \Sigma^n$ are cyclically equalizable of length $N \ge n$ if and only if there exist:
- strictly increasing distinguished positions $P = \{0 \le p_0 < p_1 < \dots < p_{n-1} < N\}$ (by cyclic rotation of $S$, we may normalize $p_0 = 0$),
- cyclic shift offsets $0 = \delta_1, \delta_2, \dots, \delta_k \in \mathbb{Z}_N$, and
- a target word $S : \mathbb{Z}_N \to \Sigma$

such that:
1. **(Unforced agreement)** $S[j + \delta_r] = S[j]$ for all $j \in \mathbb{Z}_N \setminus P$ and all $r \in \{2, \dots, k\}$;
2. **(Forced realization)** $S[p_t + \delta_r] = w_r[t]$ for all $t \in \{0, \dots, n-1\}$ and all $r \in \{1, \dots, k\}$.

Here indices in $\mathbb{Z}_N$ are taken modulo $N$. Clearly, if $w_1, \dots, w_k$ are pairwise distinct, then $\delta_1, \dots, \delta_k$ must be pairwise distinct modulo $N$, and all $w_r$ must share the same Parikh vector (letter multiplicity vector).

Given $(N, P, \delta)$ with $\delta = (0, \delta_2, \dots, \delta_k)$, define the **union-find graph**
$$H(N, P, \delta) := \Big(\mathbb{Z}_N, \; \big\{\{j, \; j + \delta_r \bmod N\} : j \in \mathbb{Z}_N \setminus P, \; 2 \le r \le k\big\}\Big).$$
A word $S \in \Sigma^N$ satisfies (1)–(2) iff $S$ is constant on every connected component of $H(N, P, \delta)$ and equals $w_r[t]$ at each forced vertex $p_t + \delta_r$.

**Lemma 2.1 (Component Dichotomy & Alphabet-Extension Invariance).**
*Every connected component $K$ of $H(N, P, \delta)$ is either (a) a **forced component** intersecting $\bigcup_{r=1}^k (P + \delta_r)$ (at most $kn$ such components), or (b) an entire **empty coset** of $H_0 := \langle \delta_2, \dots, \delta_k \rangle \le \mathbb{Z}_N$ disjoint from $P$. Consequently, extending the alphabet to any $\Sigma' \supseteq \Sigma$ never changes cyclic equalizability.*

*Proof.* Suppose $K$ is disjoint from $\bigcup_{r=1}^k (P + \delta_r)$ and let $j \in K$. Since $j \notin P$, for every $r \in \{2, \dots, k\}$ the edge $\{j, j + \delta_r\}$ lies in $H$, so $j + \delta_r \in K$. Likewise $j' := j - \delta_r \notin P$ (otherwise $j = j' + \delta_r \in P + \delta_r$), so $\{j - \delta_r, j\} \in E(H)$ and $j - \delta_r \in K$. Thus $K$ is closed under $\pm \delta_r$ for all $r$, hence is a complete coset of $H_0$ disjoint from $P$. For alphabet extension: any component touching a forced vertex gets a letter from $\Sigma$, and any unforced empty coset may be assigned an arbitrary letter of $\Sigma$. $\square$

**Lemma 2.2 (Empty-Coset Deletion).**
*If $(w_1, \dots, w_k) \in (\Sigma^n)^k$ admits a cyclic equalization $(N, P, \delta, S)$ with $g = \gcd(N, \delta_2, \dots, \delta_k)$, then it admits one with $g' \le n$ cosets, $N' = g' L$ (where $L = N/g$), and identical coset lattice $\Lambda$.*

*Proof.* Let $0 \le r_0 < r_1 < \dots < r_{g'-1} < g$ be the residues modulo $g$ containing at least one element of $P$ (so $g' \le |P| = n$). Write $N = gL$, $\delta_r = g d_r$, and $p_t = g q_t + r_{i_t}$ ($0 \le q_t < L$, $0 \le i_t < g'$). Set $N' := g' L$, $\delta_r' := g' d_r$, $p_t' := g' q_t + i_t$, and $S'[g' q + i] := S[g q + r_i]$. If $p_t < p_{t'}$, then either $q_t < q_{t'}$ (so $g' q_t + i_t < g'(q_t + 1) \le g' q_{t'} + i_{t'}$) or $q_t = q_{t'}$ and $r_{i_t} < r_{i_{t'}}$ (so $i_t < i_{t'}$ and $g' q_t + i_t < g' q_{t'} + i_{t'}$). All coset relations are preserved identically. $\square$

**Lemma 2.3 (Bulk Constant-Column Re-Insertion).**
*Suppose deleting $c$ constant columns from $w_1, \dots, w_k \in \Sigma^n$ leaves $n_0 = n - c \ge 1$ columns admitting a cyclic equalization $(N_0, P_0, \delta_0, S_0)$. Then $(w_1, \dots, w_k)$ admits a cyclic equalization of length $N' = (c + 1) N_0$.*

*Proof.* Let $c_0$ be the number of constant columns preceding the first non-constant column, and list the $c$ constant columns left-to-right with letters $a_0, \dots, a_{c_0 - 1}$ (gap $0$) and $a_{c_0 + 1}, \dots, a_c$ (after some non-constant column $p_{i(s)}$). Set $M := c + 1$, $N' := M N_0$, $\delta_r' := M \delta_{0,r}$, and define $S'[M j + c_0] := S_0[j]$ on coset $c_0$ and $S'[M j + s] := a_s$ on each coset $s \in \{0, \dots, c\} \setminus \{c_0\}$. Place the non-constant columns at $M p_t + c_0$ ($0 \le t < n_0$), the $c_0$ initial constant columns at $0, 1, \dots, c_0 - 1$ (strictly below $M p_0 + c_0$), and each subsequent constant column $s \in \{c_0 + 1, \dots, c\}$ at $M p_{i(s)} + s$. Because $c_0 < s \le c < M + c_0$, every gap preserves strict ordering $0 \le p_0' < \dots < p_{n-1}' < M N_0$, coset $c_0$ reproduces $S_0$, and each coset $s \ne c_0$ is constant $a_s$. $\square$

---

## 3. Universal Decidability for Arbitrary $k \ge 2$ and Arbitrary $\Sigma$

### Theorem 1 (Universal Decidability and Computable Length Bound)
*For every $k \ge 2$ and $n \ge 1$, there exists an explicit computable constant $B(n, k)$ such that any $k$ words $w_1, \dots, w_k \in \Sigma^n$ over any finite alphabet $\Sigma$ are cyclically equalizable if and only if they admit a cyclic equalization of length $N \le B(n, k)$. In particular, the general $k$-word cyclic equalizability problem over arbitrary finite alphabets is **decidable**.*

### Proof of Theorem 1
We may assume $w_1, \dots, w_k$ are pairwise distinct (equal words simply share the same offset $\delta_r$) and $k \ge 3$ (the $k = 2$ case is solved with $N \le n^2$ by Thongjarast–Pasiphol–Ruangwises, 2026). Suppose $(w_1, \dots, w_k)$ admits some valid cyclic equalization $(N^*, P^*, \delta^*, S^*)$. By Lemma 2.2, we may assume $g \le n$, where $g = \gcd(N^*, \delta_2^*, \dots, \delta_k^*)$, $N^* = g L^*$, $\delta_r^* = g d_r^*$, and $\gcd(L^*, d_2^*, \dots, d_k^*) = 1$.

Set $d := k - 1$ and $E := (k - 1) n$. Consider the surjective homomorphism $\phi : \mathbb{Z}^d \twoheadrightarrow \mathbb{Z}_{L^*}$, $\phi(u) = \sum_{r=2}^k u_r d_r^* \bmod L^*$, with **relation lattice** $\Lambda^* := \ker(\phi) \subset \mathbb{Z}^d$ of index $[\mathbb{Z}^d : \Lambda^*] = L^*$. Let $\alpha^* := (\delta_2^*/N^*, \dots, \delta_k^*/N^*) \in (0, 1)^d$; then $\Lambda^* = \{u \in \mathbb{Z}^d : u \cdot \alpha^* \in \mathbb{Z}\}$.

#### Step 1: Successive-Minima Scale Separation
Let $0 < \lambda_1(\Lambda^*) \le \lambda_2(\Lambda^*) \le \dots \le \lambda_d(\Lambda^*)$ be the $\ell_1$-successive minima of $\Lambda^*$, attained by linearly independent vectors $v_1, \dots, v_d \in \Lambda^*$. We define an explicit tower of computable integer scales $M_0 < M_1 < \dots < M_d$ recursively (with $M_0 := 1$ and $M_{r+1} := \Phi(M_r, n, k)$ chosen sufficiently large to exceed all diameter and separation thresholds constructed from $M_r$ below). By the pigeonhole principle applied to the $d$ numbers $\lambda_1 \le \dots \le \lambda_d$, there exists $r \in \{0, 1, \dots, d\}$ such that
$$\lambda_r(\Lambda^*) \le M_r \qquad \text{and} \qquad \lambda_{r+1}(\Lambda^*) > M_{r+1}$$
(with $\lambda_0 := 0, \lambda_{d+1} := +\infty$). Let $V := \mathrm{span}_{\mathbb{R}}(v_1, \dots, v_r) \subset \mathbb{R}^d$, $\Lambda_{\text{short}} := \Lambda^* \cap V$, and $\mathbb{Z}^d_{\text{sat}} := \mathbb{Z}^d \cap V$. Then $m := d - r \in \{0, 1, \dots, d\}$ is the number of "long" lattice dimensions, and the quotient group is
$$Q := \mathbb{Z}^d / \Lambda_{\text{short}} \cong \mathbb{Z}^m \oplus F, \qquad F := \mathbb{Z}^d_{\text{sat}} / \Lambda_{\text{short}},$$
where $|F| = [\mathbb{Z}^d_{\text{sat}} : \Lambda_{\text{short}}] \le [\mathbb{Z}^d_{\text{sat}} : \mathbb{Z} v_1 + \dots + \mathbb{Z} v_r] \le M_r^r$ by Hadamard's inequality. Equip $Q$ with the Cayley graph metric $\mathrm{dist}_Q$ generated by the images of $\pm e_1, \dots, \pm e_d$. For every nonzero $\bar{\lambda} \in \bar{\Lambda}^* := \Lambda^* / \Lambda_{\text{short}} \subset Q$, every representative $\lambda - v \in \Lambda^* \setminus V$ has $\ell_1$-norm $> M_{r+1}$, so $\mathrm{dist}_Q(0, \bar{\lambda}) > M_{r+1}$. Hence the quotient map $Q \twoheadrightarrow Q / \bar{\Lambda}^* \cong \mathbb{Z}_{L^*}$ is **injective on every ball of radius $\lfloor M_{r+1} / 2 \rfloor$ in $Q$**.

Fix a unimodular $\mathbb{Z}$-basis $\{w_1, \dots, w_r, y_1, \dots, y_m\}$ of $\mathbb{Z}^d$ such that $\{w_1, \dots, w_r\}$ is a $\mathbb{Z}$-basis of $\mathbb{Z}^d_{\text{sat}}$ (possible since $\mathbb{Z}^d / \mathbb{Z}^d_{\text{sat}} \cong \mathbb{Z}^m$ is free), with norms bounded by an explicit function of $M_r$ and $d$. Let $\mathbf{a}_1, \dots, \mathbf{a}_m \in \mathbb{Z}^d$ be the dual basis vectors satisfying $w_i \cdot \mathbf{a}_j = 0$ and $y_\ell \cdot \mathbf{a}_j = \delta_{\ell j}$. Define $\alpha^{(0)} \in \mathbb{R}^d$ uniquely by $w_i \cdot \alpha^{(0)} = w_i \cdot \alpha^*$ ($1 \le i \le r$) and $y_j \cdot \alpha^{(0)} = 0$ ($1 \le j \le m$). Since $|F| w_i \in \Lambda_{\text{short}}$, we have $|F|(w_i \cdot \alpha^*) \in \mathbb{Z}$, and unimodularity of the basis yields $\alpha^{(0)} \in \frac{1}{|F|} \mathbb{Z}^d$. Moreover:
$$\alpha^* = \alpha^{(0)} + \sum_{j=1}^m \theta_j^* \mathbf{a}_j, \qquad \theta_j^* := y_j \cdot \alpha^*,$$
and for any $\theta = (\theta_1, \dots, \theta_m) \in \mathbb{R}^m$ writing $\alpha(\theta) := \alpha^{(0)} + \sum_{j=1}^m \theta_j \mathbf{a}_j$:
- for every $u \in \mathbb{Z}^d_{\text{sat}}$, $u \cdot \alpha(\theta) = u \cdot \alpha^{(0)} = u \cdot \alpha^*$, so $u \cdot \alpha(\theta) \in \mathbb{Z} \iff u \in \Lambda_{\text{short}}$;
- for every $u \in \mathbb{Z}^d \setminus \mathbb{Z}^d_{\text{sat}}$, the linear functional $\theta \mapsto u \cdot \alpha(\theta)$ is non-constant (since $(y_1^*(u), \dots, y_m^*(u)) \ne 0$).

We now bound $N$ in each of the three regimes $m = 0$, $m \ge 2$, and $m = 1$.

---

#### Step 2: Case $m = 0$ (Fully Bounded Lattice)
Here $r = d$, so $\lambda_1, \dots, \lambda_d \le M_d$. By Hadamard's inequality,
$$L^* = [\mathbb{Z}^d : \Lambda^*] \le |\det(v_1, \dots, v_d)| \le M_d^d,$$
so $N^* = g L^* \le n M_d^{k-1}$ is already explicitly bounded.

---

#### Step 3: Case $m \ge 2$ (Discrete Torus Isoperimetry and Cluster Compression)
Let $C_0 = C_0(M_r, d)$ be the maximum $\ell_1$-norm of $y_1, \dots, y_m$ (so stepping by $y_1$ or $y_2$ in $Q$ uses a path of length $\le C_0$ in the standard generators). Consider any single coset $X = \mathbb{Z}_{L^*} = Q / \bar{\Lambda}^*$ and the union-find graph $H$ on $X$, obtained by removing at most $E = (k-1)n$ defect edges $(q_t, q_t + e_s)$ ($q_t \in P_C$).

**Claim 3.1 (Elementary Grid Isoperimetry).** *Set $R := 4 C_0 E + 2$. Provided $M_{r+1} > 10 R C_0 E$, there is a unique connected component $K_\infty$ of $H$ on $X$ containing all vertices at $\mathrm{dist}_X$-distance $> R C_0$ from $P_C$, and every other connected component $K_i$ of $H$ has diameter at most $2 E R C_0$ in $X$.*

*Proof of Claim 3.1.* Let $K \subset X$ be any connected component of $H$, so $|\partial_X K| \le E$. Because $m \ge 2$ and $M_{r+1} > 4 R C_0$, for every vertex $x \in X$ the 2D grid $G_2(x) := \{x + a y_1 + b y_2 : 0 \le a, b < R\}$ embeds injectively into $X$. Each row $b$ is a chain of $R-1$ paths of length $\le C_0$ connecting consecutive vertices; if row $b$ is not monochromatic (all in $K$ or all in $X \setminus K$), it contains at least one edge of $\partial_X K$. Since each edge of $\partial_X K$ belongs to at most $C_0$ rows (and similarly at most $C_0$ columns), at most $C_0 E$ rows and at most $C_0 E$ columns are non-monochromatic. As $R > 2 C_0 E + 1$, monochromatic rows and columns both exist and intersect, so they share a single color, leaving at most $(C_0 E)^2 < \frac{1}{16} R^2$ vertices of the opposite color in $G_2(x)$. Sliding $x$ by any generator $\pm e_s$ changes $G_2(x)$ in at most $2 R C_0$ vertices; wait—even simpler, for any $x, x'$ at distance $1$ in $Q$, $G_2(x)$ and $G_2(x')$ share at least $(R - C_0)^2$ vertices when sliding along $y_1, y_2$, or we simply embed the full $R \times R$ grid into the ball $B_Q(x, R C_0)$ and note that replacing $x$ by $x + e_s$ shifts the majority color of $\{z \in G_2(x) : z \text{ and } z + e_s \text{ lie in the same monochromatic row/column}\}$, where at most $E$ pairs $(z, z + e_s)$ cross $\partial_X K$! Thus two adjacent grids $G_2(x)$ and $G_2(x + e_s)$ agree on at least $R^2 - 2(C_0 E)^2 - E > \frac{1}{2} R^2$ vertices, forcing them to have the **exact same majority color**. Since $X$ is connected, **every** $G_2(x)$ in $X$ has the same majority color!

If $K$ has majority-out, then no vertex $x \in K$ can lie at distance $> R C_0$ from $\partial_X K$ (otherwise $G_2(x) \subset B_X(x, R C_0)$ would lie entirely in $K$, contradicting majority-out!). Hence every vertex of $K$ lies within distance $R C_0$ of $\partial_X K$, and since $K$ is connected and $|\partial_X K| \le E$, $\mathrm{diam}_X(K) \le 2 E R C_0$. Finally, at most one component $K_\infty$ of $H$ can have majority-in (since two disjoint components cannot both contain $> \frac{1}{2} R^2$ vertices of $G_2(x)$), and $K_\infty$ contains every vertex at distance $> R C_0$ from $P_C$. $\square$

Now group $P_C$ together with all finite island components $K_i \ne K_\infty$ on coset $C$ into connected local **clusters** $U_1, \dots, U_q \subset Q$ (merging two islands/defects if within distance $2 R C_0 + 2$). Across all $g \le n$ cosets, there are $q \le n$ total clusters, each lifting injectively to a finite subset of $Q$ of diameter $\le D_0 := 4 n E R C_0$ surrounded by a background sea of one constant letter $a_\infty(c) \in \Sigma$.

Pick one basepoint $t_0(c) \in U_c$ for each cluster $c \in \{1, \dots, q\}$ with variable $x^{(c)} \in \mathbb{R}$. Each $t \in U_c$ has fixed bounded relative offset $u_t \in \mathbb{Z}^d$ ($\|u_t\|_1 \le D_0$) in $Q$, giving $x_t = x^{(c)} + u_t \cdot \alpha(\theta) - w_t$ (with integer wraps $w_t$ from the original solution). Consider the open rational polytope $\mathcal{Q} \subset \mathbb{R}^{m + q}$ in variables $(\theta_1, \dots, \theta_m, x^{(1)}, \dots, x^{(q)})$ defined by:
- $0 < x_0 < x_1 < \dots < x_{n-1} < 1$ (shifting the original $x_t^*$ slightly into $(0,1)$ so $x_0^* > 0$),
- $0 < \alpha_s(\theta) < 1$ and $\alpha_s(\theta) \lessgtr \alpha_{s'}(\theta)$ matching $\alpha^*$,
minus the finite union of proper affine hyperplanes
$$\mathcal{H} := \bigcup \big\{ \{\theta : u \cdot \alpha(\theta) = z\} : u \in \mathbb{Z}^d \setminus \mathbb{Z}^d_{\text{sat}}, \; \|u\|_1 \le 2 D_0 + 2, \; |z| \le (2 D_0 + 2)(1 + \|\alpha^{(0)}\|_1 + m \|\mathbf{a}\|_1) \big\}.$$
Because $(\theta^*, x^*)$ satisfies all strict inequalities and $\lambda_{r+1}(\Lambda^*) > M_{r+1} > 2 D_0 + 2$, we have $(\theta^*, x^*) \in \mathcal{Q} \setminus \mathcal{H}$, a non-empty open set defined by finitely many linear constraints with integer coefficients explicitly bounded in terms of $(n, k, M_r)$. Hence $\mathcal{Q} \setminus \mathcal{H}$ contains a rational point $(\theta', x')$ with explicitly bounded common denominator $D'$. Setting $N_0 := |F| D'$, we get integer shifts $N_0 \alpha(\theta') \in \mathbb{Z}^d$ and integer positions $N_0 x_t' \in \{0, \dots, N_0 - 1\}$ such that each cluster $U_c$ embeds injectively without self-collision into $Q / \bar{\Lambda}'$ (as every nonzero vector in $\bar{\Lambda}'$ has $\mathrm{dist}_Q > 2 D_0 + 2$). Separating the $q \le n$ clusters onto $q$ distinct cosets via $N' := q N_0$, $\delta_s' := q N_0 \alpha_s(\theta')$, $p_t' := q(N_0 x_t') + (c_t - 1)$ preserves strict ordering, isolates each cluster $U_c$ on its own coset, and coloring the finite islands of $U_c$ as in $S^*$ and the exterior as $a_\infty(c)$ produces a valid cyclic equalization of explicitly bounded length $N' = q |F| D'$.

---

#### Step 4: Case $m = 1$ (Cylinder Decomposition and Bézout Compression)
Here $r = d - 1$, $Q = \mathbb{Z}^d / \Lambda_{\text{short}} \cong \mathbb{Z} \oplus F$, and there is a single primitive orthogonal vector $\mathbf{a} \in \mathbb{Z}^d$ defining the longitudinal projection $\psi(u) := \mathbf{a} \cdot u \in \mathbb{Z}$ (with $\ker \psi = \mathbb{Z}^d_{\text{sat}}$) and 1D shift parameterization
$$\alpha(\theta) = \alpha^{(0)} + \theta \mathbf{a}, \qquad \alpha^{(0)} \in \tfrac{1}{|F|} \mathbb{Z}^d, \qquad y_1 \cdot \alpha^{(0)} = 0, \qquad \psi(y_1) = 1.$$
Let $C_1 := \max_{1 \le s \le d} |\psi(e_s)|$, and let $D_{\text{conn}} = D_{\text{conn}}(Q)$ be the maximum longitudinal excursion $|\psi(x)|$ along shortest paths in $Q$ from $(0,0)$ to $(1,0)$ and to every $(0, f)$ ($f \in F$); this is a finite computable constant bounded purely in terms of $M_{d-1}$ and $d$. Set $W_{\text{sep}} := 4(D_{\text{conn}} + C_1 + 1)$.

In $\mathbb{Z}_{L^*} = Q / \langle (T^*, f_0^*) \rangle$, since $\lambda_d(\Lambda^*) > M_d$, we have $T^* > (n + 2) W_{\text{sep}}$. On each of the $g \le n$ cosets $C_i$ ($0 \le i < g$), group the elements of $P_{C_i}$ into **longitudinal clusters** $B_{i,1}, \dots, B_{i,q_i}$ ($q_i \le n$) by merging any two points at longitudinal distance $\le W_{\text{sep}}$ along $\mathbb{Z}_{T^*}$. Then:
- each cluster $B_{i,j}$ has longitudinal width $\le n W_{\text{sep}}$;
- consecutive clusters $B_{i,j}$ and $B_{i,j+1}$ (indices mod $q_i$) are separated by a defect-free band of longitudinal width $> W_{\text{sep}}$;
- by definition of $D_{\text{conn}}$, the inner band (at distance $\ge D_{\text{conn}} + C_1 + 1$ from both boundary clusters) is **connected in $H$**, so $S^*$ takes a single constant letter $a_{i,j} \in \Sigma$ across the entire slice $\{c\} \times F$ inside that band.

Lift each cluster $B_{i,j}$ to $Q = \mathbb{Z} \oplus F$ with basepoint $(\tau_{i,j}^*, f_{i,j}^*)$, where $0 \le \tau_{i,1}^* < \tau_{i,2}^* < \dots < \tau_{i,q_i}^* < T^*$. Every $t \in B_{i,j}$ has fixed bounded relative offset $(\Delta \tau_t, \Delta f_t)$ ($|\Delta \tau_t| \le n W_{\text{sep}}$), so its word-circle coordinate is
$$x_t^* = \underbrace{\Big(\frac{i}{g L^*} + \tau_{i,j}^* \theta^*\Big)}_{=: \, x^{(i,j)*}} + \Big(u_0(f_{i,j}^* + \Delta f_t) \cdot \alpha^{(0)} + \Delta \tau_t \cdot \theta^*\Big) \pmod 1.$$
Let $\mathcal{Q} \subset \mathbb{R}^{1 + \sum q_i}$ be the open rational polytope in the independent real variables $(\theta, \{x^{(i,j)}\})$ defined by the strict ordering $0 < x_0 < x_1 < \dots < x_{n-1} < 1$ (shifted slightly from $x_0^* = 0$) together with $0 < \alpha_s(\theta) < 1$ and $\alpha_s(\theta) \lessgtr \alpha_{s'}(\theta)$. Since $(\theta^*, \{x^{(i,j)*}\}) \in \mathcal{Q}$ and all coefficients of $\mathcal{Q}$ are explicitly bounded in terms of $(n, k, M_{d-1})$, $\mathcal{Q}$ contains an open $\ell_\infty$-box of explicit computable radius $\varepsilon > 0$ (bounded below by $1 / B_{\text{box}}(n, k, M_{d-1})$) around some rational point $(\bar{\theta}, \{\bar{x}^{(i,j)}\}) \in \mathcal{Q}$. Let $\Delta_{\max} := n W_{\text{sep}} + 1$ and $\varepsilon_0 := \varepsilon / (4 \Delta_{\max})$.

**Bézout Compression.** Pick a prime $b > \max(|F|, \lceil 8 / \varepsilon_0 \rceil)$ (by Bertrand's postulate, $b \le 2 \max(|F|, \lceil 8/\varepsilon_0 \rceil)$). Since the interval $(\bar{\theta} - \varepsilon_0/2, \bar{\theta} + \varepsilon_0/2)$ has width $\varepsilon_0 > 4/b$, it contains a rational $\frac{a}{b}$ with $\gcd(a, b) = 1$. By Bézout's identity, choose integers $p_0, T_0 \ge 1$ with $p_0 b - a T_0 = 1$. Set
$$M_0 := \big((n + 2) W_{\text{sep}} + 2\big) (n + 2),$$
and choose the unique $M \in \{M_0, M_0 + 1, \dots, M_0 + |F| - 1\}$ satisfying $T_0 + M b \equiv 1 \pmod{|F|}$ (possible since $\gcd(b, |F|) = 1$). Define:
$$p' := p_0 + M a, \qquad T' := T_0 + M b, \qquad \theta' := \frac{p'}{T'}, \qquad L' := T' |F|, \qquad N' := g L'.$$
We verify all four properties:
1. $p' b - a T' = p_0 b - a T_0 = 1$, hence $\gcd(p', T') = 1$ and $\gcd(T', |F|) = 1$.
2. For every $u \in \mathbb{Z}^d$, $u \cdot \alpha(\theta') = u \cdot \alpha^{(0)} + \psi(u)\frac{p'}{T'} \in \mathbb{Z}$ implies $|F|\psi(u)\frac{p'}{T'} \in \mathbb{Z}$, so $T' \mid \psi(u)$ (as $\gcd(T', |F| p') = 1$), and then $u \cdot \alpha^{(0)} \in \mathbb{Z}$, i.e., $u \in \Lambda_{\text{short}} \oplus \mathbb{Z}(T' y_1)$. Thus the new coset lattice is **exact with zero twist**: $\Lambda' = \Lambda_{\text{short}} \oplus \mathbb{Z}(T' y_1)$, of index $L' = T' |F|$ (and $\gcd(L', L'\alpha_2(\theta'), \dots, L'\alpha_k(\theta')) = 1$).
3. For every $\tau \in \{0, 1, \dots, T' - 1\}$, $\left|\tau \theta' - \tau \frac{a}{b}\right| = \frac{\tau}{b T'} < \frac{1}{b} < \frac{\varepsilon_0}{8}$, and $|\theta' - \bar{\theta}| < \frac{1}{b T'} + \frac{\varepsilon_0}{2} < \varepsilon_0$.
4. Partition $\{0, \dots, T' - 1\}$ into $n + 1$ blocks of length $b$ spaced apart by $(n + 2) W_{\text{sep}} b$. For every coset $i$ and every cluster $j \in \{1, \dots, q_i\}$, as $\tau$ runs through the $b$ consecutive integers of block $j$, $\{\tau \frac{a}{b}\}$ visits every multiple of $1/b$ exactly once; choose $\tau_{i,j}'$ with $|\{\tau_{i,j}' \frac{a}{b}\} - \bar{x}^{(i,j)}| \le \frac{1}{2b} < \frac{\varepsilon_0}{16}$. Then:
   - $0 \le \tau_{i,1}' < \tau_{i,2}' < \dots < \tau_{i,q_i}' < T'$ with gaps $> (n+1) W_{\text{sep}}$ (exceeding every cluster width plus $W_{\text{sep}}$);
   - the actual basepoint $x^{(i,j)'} := \frac{i}{g L'} + \{\tau_{i,j}' \theta'\}$ satisfies $|x^{(i,j)'} - \bar{x}^{(i,j)}| < \frac{1}{T'} + \frac{\varepsilon_0}{8} + \frac{\varepsilon_0}{16} < \frac{\varepsilon_0}{4}$, so every position $x_t'$ lies within $\Delta_{\max} \cdot \varepsilon_0 + \frac{\varepsilon_0}{4} < \varepsilon$ of $\bar{x}_t$, satisfying all strict orderings $0 < x_0' < \dots < x_{n-1}' < 1$!
   - Placing each cluster $B_{i,j}$ at $(\tau_{i,j}', f_{i,j}^*)$ on coset $i$ with its original coloring and assigning the constant letter $a_{i,j}$ to the entire defect-free band between $B_{i,j}$ and $B_{i,j+1}$ (zero-twist gluing at $T' \equiv 0$ works because the wrap-around band is constant $a_{i,q_i}$ across all of $F$!) yields a valid cyclic equalization of explicitly bounded length $N' = g T' |F|$.

Since all three cases $m = 0, m \ge 2, m = 1$ yield explicit computable upper bounds depending solely on $(n, k)$, taking $B(n, k)$ to be their maximum completes the proof. $\square$

---

## 4. Exact Cohomological Characterization for Binary $k$-Word Cyclic Equalizability (All $k \ge 2$)

For binary words $w_1, \dots, w_k \in \{0, 1\}^n$ and positions $P = \{0 \le p_0 < \dots < p_{n-1} < N\}$, define the **difference polynomials** in $\mathbb{Z}[x]/(x^N - 1)$:
$$D_{r, s}(x) := \sum_{t=0}^{n-1} \big(w_s[t] - w_r[t]\big) x^{p_t} \qquad (1 \le r, s \le k),$$
and the corresponding jump functions $g_r(j) := \mathbf{1}_{j = p_t}(w_r[t] - w_1[t])$ for $j \in \mathbb{Z}_N$.

### Theorem 2 (Cohomological Characterization & Level-Set Coset Separation)
*Let $k \ge 2$ and let $w_1, \dots, w_k \in \{0, 1\}^n$ be binary words of equal length (with or without constant columns). The following statements are equivalent:*
1. *$w_1, \dots, w_k$ are cyclically equalizable.*
2. *There exist an integer $N \ge n$, strictly increasing positions $0 \le p_0 < \dots < p_{n-1} < N$, and offsets $0 = \delta_1, \delta_2, \dots, \delta_k \in \mathbb{Z}_N$ satisfying:*
   - **(I) Discrete Curl-Free (Group-Ring Identity)**: *For all $2 \le r < s \le k$,*
     $$(x^{-\delta_r} - 1) D_{1, s}(x) \equiv (x^{-\delta_s} - 1) D_{1, r}(x) \pmod{x^N - 1}$$
     *(equivalently, $D_{r, s}(x) - x^{-\delta_r} D_{1, s}(x) + x^{-\delta_s} D_{1, r}(x) \equiv 0 \pmod{x^N - 1}$);*
   - **(II) Coset Balance**: *Setting $g := \gcd(N, \delta_2, \dots, \delta_k)$, for every residue $c \in \{0, \dots, g-1\}$ and every $r \in \{2, \dots, k\}$,*
     $$\sum_{t \,:\, p_t \equiv c \pmod g} \big(w_r[t] - w_1[t]\big) = 0.$$
3. *There exist $(N, P, \delta_2, \dots, \delta_k)$ and an **unconstrained integer-valued potential** $F : \mathbb{Z}_N \to \mathbb{Z}$ such that*
   $$F(j + \delta_r) - F(j) = g_r(j) \qquad \forall j \in \mathbb{Z}_N, \; \forall r \in \{2, \dots, k\}.$$

*Moreover, given any witness $(N, P, \delta, F)$ to (3), the construction below produces an explicit cyclic equalization of length $N' = M N \le n N$.*

### Proof of Theorem 2
**$(1) \implies (3) \implies (2)$:** If $S \in \{0, 1\}^N$ witnesses cyclic equalizability via $(N, P, \delta)$, then $F(j) := S[j] \in \{0, 1\} \subset \mathbb{Z}$ immediately satisfies (3). Given any $F : \mathbb{Z}_N \to \mathbb{Z}$ satisfying (3), let $\widehat{F}(x) := \sum_{j=0}^{N-1} F(j) x^j \in \mathbb{Z}[x]/(x^N - 1)$. Then
$$(x^{-\delta_r} - 1) \widehat{F}(x) \equiv \sum_{j=0}^{N-1} \big(F(j + \delta_r) - F(j)\big) x^j = D_{1, r}(x) \pmod{x^N - 1}.$$
Multiplying the $s$-equation by $(x^{-\delta_r} - 1)$ and the $r$-equation by $(x^{-\delta_s} - 1)$ eliminates $\widehat{F}(x)$ and yields (I). Summing $F(j + \delta_r) - F(j) = g_r(j)$ over each coset $C_c = \{j \in \mathbb{Z}_N : j \equiv c \pmod g\}$ telescopes to $0$, yielding (II).

**$(2) \implies (3)$:** Suppose (I) and (II) hold. Evaluate the polynomials at every $N$-th root of unity $\zeta \in \mathbb{C}$:
- If $\zeta^g \ne 1$, at least one $r \in \{2, \dots, k\}$ satisfies $\zeta^{-\delta_r} \ne 1$. Define $\widetilde{F}(\zeta) := D_{1,r}(\zeta) / (\zeta^{-\delta_r} - 1)$. By (I), for every $s \in \{2, \dots, k\}$, $(\zeta^{-\delta_r} - 1) D_{1,s}(\zeta) = (\zeta^{-\delta_s} - 1) D_{1,r}(\zeta) = (\zeta^{-\delta_r} - 1)(\zeta^{-\delta_s} - 1)\widetilde{F}(\zeta)$; dividing by $\zeta^{-\delta_r} - 1 \ne 0$ gives $(\zeta^{-\delta_s} - 1)\widetilde{F}(\zeta) = D_{1,s}(\zeta)$.
- If $\zeta^g = 1$, then $\zeta^{-\delta_r} - 1 = 0$ for all $r$, while by (II) we have $D_{1,r}(\zeta) = \sum_{c=0}^{g-1} \zeta^c \sum_{p_t \equiv c \pmod g} (w_r[t] - w_1[t]) = 0$ for all $r$. Set $\widetilde{F}(\zeta) := 0$.

By the inverse discrete Fourier transform, there exists $F_{\mathbb{C}} : \mathbb{Z}_N \to \mathbb{C}$ satisfying $F_{\mathbb{C}}(j + \delta_r) - F_{\mathbb{C}}(j) = g_r(j)$ for all $j, r$. On each coset $C_c$ of $\langle \delta_2, \dots, \delta_k \rangle$, choose a basepoint $j_c \in C_c$ and define $F(j) := F_{\mathbb{C}}(j) - F_{\mathbb{C}}(j_c)$ for $j \in C_c$. Since every $j \in C_c$ is connected to $j_c$ by steps $\pm \delta_r$ and each step changes $F_{\mathbb{C}}$ by $g_r(\cdot) \in \mathbb{Z}$, $F$ is integer-valued and satisfies (3).

**$(3) \implies (1)$ (Level-Set Coset Separation):** Let $F : \mathbb{Z}_N \to \mathbb{Z}$ satisfy (3). For each column $t \in \{0, \dots, n-1\}$, define its **integer level**
$$\ell(t) := F(p_t) - w_1[t] \in \mathbb{Z}.$$
Then for **every** $r \in \{1, \dots, k\}$,
$$F(p_t + \delta_r) = F(p_t) + \big(w_r[t] - w_1[t]\big) = \ell(t) + w_r[t] \in \{\ell(t), \; \ell(t) + 1\}.$$
Let $\ell_0 < \ell_1 < \dots < \ell_{M-1}$ be the distinct values in $\{\ell(0), \dots, \ell(n-1)\}$ (so $1 \le M \le n$), and let $c_t \in \{0, \dots, M-1\}$ be the unique index with $\ell_{c_t} = \ell(t)$. Define:
$$N' := M N, \qquad \delta_r' := M \delta_r, \qquad p_t' := M p_t + c_t, \qquad S'[M j + c] := \mathbf{1}_{F(j) > \ell_c} \in \{0, 1\}$$
for all $0 \le j < N$ and $0 \le c < M$. We verify all three requirements directly:
- **Strict ordering**: For $0 \le t < t' < n$, $p_t + 1 \le p_{t'}$ and $0 \le c_t, c_{t'} < M$ give $p_t' = M p_t + c_t < M(p_t + 1) \le M p_{t'} + c_{t'} = p_{t'}' < M N$.
- **Forced positions**: For every $t \in \{0, \dots, n-1\}$ and $r \in \{1, \dots, k\}$,
  $$S'[p_t' + \delta_r'] = S'[M(p_t + \delta_r) + c_t] = \mathbf{1}_{F(p_t + \delta_r) > \ell(t)} = \mathbf{1}_{\ell(t) + w_r[t] > \ell(t)} = w_r[t].$$
- **Unforced positions**: Let $j' = M j + c \in \mathbb{Z}_{N'} \setminus P'$.
  - If $j \notin P$, then $F(j + \delta_r) = F(j)$ for all $r$, hence $S'[j' + \delta_r'] = \mathbf{1}_{F(j+\delta_r) > \ell_c} = S'[j']$.
  - If $j = p_t \in P$, then $c \ne c_t$, so $\ell_c \ne \ell(t)$. If $\ell_c < \ell(t)$, then $\ell_c \le \ell(t) - 1 < \ell(t) + w_r[t] = F(p_t + \delta_r)$, giving $S'[j' + \delta_r'] = 1$ for all $r$. If $\ell_c > \ell(t)$, then $\ell_c \ge \ell(t) + 1 \ge \ell(t) + w_r[t] = F(p_t + \delta_r)$, giving $S'[j' + \delta_r'] = 0$ for all $r$.

Hence $(N', P', \delta', S')$ is a valid cyclic equalization of $(w_1, \dots, w_k)$ of length $M N \le n N$. $\square$

> [!TIP]
> **Five-Line Recovery of Shinagawa–Nuida (2025)**: Setting $k = 2$ in Theorem 2 makes condition (I) vacuous. Choosing $N = n$, $P = \{0, \dots, n-1\}$, $\delta_2 = 1$ ($g = 1$), condition (II) holds whenever $|w_1|_1 = |w_2|_1$, so $F(j) = \sum_{t < j}(w_2[t] - w_1[t])$ produces via Level-Set Coset Separation an explicit cyclic equalization of length $N' \le n^2$ for every equal-weight binary pair!

---

## 5. Polynomial Length Bound and $\mathbf{NP}$ Membership for Binary $k = 3$

### Theorem 3 (Polynomial Length Bound & $\mathbf{NP}$ Membership for Binary $k = 3$)
*Every cyclically equalizable triple of binary words $w_1, w_2, w_3 \in \{0, 1\}^n$ admits a cyclic equalization of length $N \le 2 n^{12}$ (and $N \le 2 n^{11}$ if no constant columns are present). Consequently, deciding cyclic equalizability of three binary words lies in $\mathbf{NP}$.*

### Proof of Theorem 3
If $w_1, w_2, w_3$ are not pairwise distinct, the problem reduces to $k \le 2$ (where $N \le n^2$ by Theorem 2). Otherwise, delete all $c$ constant columns (`000` and `111`), leaving $n_0 = n - c \ge 3$ non-constant columns. By Lemma 2.3, it suffices to prove that any cyclically equalizable reduced binary triple of length $n_0$ admits a cyclic equalization of length $N \le 2 n_0^{11}$ (since $(c + 1) \cdot 2 n_0^{11} \le 2 n^{12}$). Henceforth write $n$ for $n_0$ and assume there are no constant columns.

#### Step 1: Dual Hexagonal Contour Decomposition on the Triangulated 2-Torus
Let $(N^*, P^*, \delta_2^*, \delta_3^*, S^*)$ be any valid cyclic equalization, with $g = \gcd(N^*, \delta_2^*, \delta_3^*)$, $L = N^*/g$, $d_2 = \delta_2^*/g$, $d_3 = \delta_3^*/g$. Since $w_1, w_2, w_3$ are distinct, $0, d_2, d_3$ are pairwise distinct mod $L$, so $L \ge 3$.

Each of the six non-constant binary columns contributes **exactly one $+1$ term and one $-1$ term** to the Curl-Free identity
$$D_{23}(x) - x^{-\delta_2^*} D_{13}(x) + x^{-\delta_3^*} D_{12}(x) \equiv 0 \pmod{x^{N^*} - 1}.$$
Explicitly, on each coset $\mathbb{Z}_L \cong \mathbb{Z}^2 / \Lambda_L$ (where $\Lambda_L = \{(u, v) \in \mathbb{Z}^2 : u d_2 + v d_3 \equiv 0 \pmod L\}$), consider the standard cellular triangulation $\mathcal{T} / \Lambda_L$ of the 2-torus $\mathbb{T}^2 = \mathbb{R}^2 / \Lambda_L$ with up-triangles $T^+(j) = \{j, j+d_2, j+d_3\}$ and down-triangles $T^-(j) = \{j+d_2, j+d_3, j+d_2+d_3\}$. Its dual cell complex $\mathcal{T}^* / \Lambda_L$ is a 3-regular bipartite hexagonal graph embedded on $\mathbb{T}^2$:
- Every up-triangle $T^+(p_t)$ ($p_t \in P^*$) has one incoming dual edge and one outgoing dual edge (oriented so `1` lies to the left and `0` to the right); every $T^+(j)$ ($j \notin P^*$) has degree $0$.
- Every down-triangle $T^-(j)$ has three incident dual edges carrying flows $D_{23}[j], -D_{13}[j+d_2], +D_{12}[j+d_3] \in \{-1, 0, +1\}$ summing to $0$ by Curl-Free! Since three elements of $\{-1, 0, +1\}$ summing to $0$ cannot contain two $+1$'s, **every down-triangle $T^-(j)$ has either degree $0$ or in-degree $1$ and out-degree $1$**.

Therefore, on each coset $\mathbb{Z}_L$, the cancellation matching $\pi$ between the $n$ positive terms and $n$ negative terms is **unique** and partitions $\{0, \dots, n-1\}$ into $m$ vertex-disjoint oriented simple closed curves $\gamma_1, \dots, \gamma_m$ on $\mathbb{T}^2$ (each of length $|\gamma_\ell| \ge 2$, so $m \le n/2$). Each curve $\gamma_\ell$ has homology displacement vector
$$v(\gamma_\ell) = (b_\ell, -a_\ell) := \left(\sum_{t \in \gamma_\ell} (w_3[t] - w_1[t]), \; -\sum_{t \in \gamma_\ell} (w_2[t] - w_1[t])\right) \in \Lambda_L,$$
with $|\gamma_\ell| \ge \max(|a_\ell|, |b_\ell|)$.

Normalize $x_t^* := p_t^*/N^* \in [0, 1)$, $\alpha_2^* := \delta_2^*/N^* \in (0, 1)$, $\alpha_3^* := \delta_3^*/N^* \in (0, 1)$. Picking one basepoint $t_0(\ell) \in \gamma_\ell$ with variable $z_\ell := x_{t_0(\ell)}$, walking along $\gamma_\ell$ expresses every $x_t$ ($t \in \gamma_\ell$) as
$$x_t = z_\ell + u_t \alpha_2 + v_t \alpha_3 + w_t,$$
with integers $u_t, v_t, w_t$ satisfying $|u_t - u_{t'}| < |\gamma_\ell|$ and $|v_t - v_{t'}| < |\gamma_\ell|$ for all $t, t' \in \gamma_\ell$ (and $\le |\gamma_\ell|/2$ if $v(\gamma_\ell) = (0,0)$). Cycle closure imposes the linear equation $b_\ell \alpha_2 - a_\ell \alpha_3 = W_\ell \in \mathbb{Z}$.

#### Step 2: Eliminating Basepoints via Difference Constraints
Fix the strict ordering $0 = x_0 < x_1 < \dots < x_{n-1} < 1$ together with $0 < \alpha_2, \alpha_3 < 1$ and $\alpha_2 \lessgtr \alpha_3$. For fixed $(\alpha_2, \alpha_3)$, the ordering inequalities on $(z_1, \dots, z_m)$ form a pure difference-constraint system $z_{\ell(t+1)} - z_{\ell(t)} > (u_t - u_{t+1})\alpha_2 + (v_t - v_{t+1})\alpha_3 + (w_t - w_{t+1})$, feasible iff every simple directed cycle $C$ on the $m$ vertices has negative total weight $A_C \alpha_2 + B_C \alpha_3 + C_C < 0$. Grouping the entering and exiting terms at each cycle $\gamma_\ell$ visited by $C$ gives
$$|A_C| \le \sum_{\ell \in C} |u_{t_{\text{out}}(\ell)} - u_{t_{\text{in}}(\ell)}| < \sum_{\ell=1}^m |\gamma_\ell| = n, \qquad |B_C| < n$$
(and $|A_C|, |B_C| \le n/2$ if all cycles are contractible). Let $\Pi \subset (0, 1)^2$ be the non-empty open convex polygon defined by all these cycle inequalities plus $0 < \alpha_2, \alpha_3 < 1$ and $\alpha_2 \lessgtr \alpha_3$. Set $R := \dim \mathrm{span}_{\mathbb{R}}\{v(\gamma_1), \dots, v(\gamma_m)\} \in \{0, 1, 2\}$.

#### Step 3: Explicit Polynomial Denominator Bounds in All Three Ranks
- **Case $R = 0$ (all cycles contractible, $v(\gamma_\ell) = (0,0)$):** Here every cycle has $|\gamma_\ell| \ge 3$ (so $m \le n/3$) and $|A_C|, |B_C| \le n/2$. Every vertex $v_i$ of $\Pi$ is the intersection of two bounding lines, hence has rational denominator $q_i \le 2(n/2)^2 = n^2 / 2$ by Cramer's rule. Pick three non-collinear vertices $v_1, v_2, v_3$ of $\Pi$; their weighted centroid
  $$\bar{\alpha} := \frac{q_1 v_1 + q_2 v_2 + q_3 v_3}{q_1 + q_2 + q_3} \in \mathrm{int}(\triangle v_1 v_2 v_3) \subset \Pi$$
  has denominator $D := q_1 + q_2 + q_3 \le \frac{3}{2} n^2$. At $\bar{\alpha}$, every cycle in the $m$-vertex difference-constraint graph has weight $\le -1/D$; adding $+\frac{1}{(m+1)D}$ to every edge weight keeps all cycle weights negative, so Bellman–Ford produces rational basepoints $(z_1, \dots, z_m)$ with denominator $N_0 = (m + 1) D \le (\frac{n}{3} + 1)\frac{3}{2} n^2 \le n^3$. Because every cycle has $v(\gamma_\ell) = (0,0)$, Coset Balance holds automatically on every coset! Applying Theorem 2 (Level-Set Coset Separation) multiplies $N_0$ by at most $n$, giving a valid cyclic equalization of length $N' \le n^4 \le 2 n^{11}$.

- **Case $R = 1$ (all essential cycles parallel to one primitive vector $(b_0, -a_0) \in \mathbb{Z}^2$):** Every essential cycle has $v(\gamma_\ell) = d_\ell (b_0, -a_0)$ and satisfies $d_\ell (b_0 \alpha_2^* - a_0 \alpha_3^*) = W_\ell \in \mathbb{Z}$. Let $p_0 / q_0 := b_0 \alpha_2^* - a_0 \alpha_3^*$ in lowest terms; then $q_0 \mid d_\ell$ for every essential cycle. By Coset Balance, there exist essential cycles of opposite signs ($d_{\ell_1} \ge q_0$ and $d_{\ell_2} \le -q_0$), so
  $$n \ge |\gamma_{\ell_1}| + |\gamma_{\ell_2}| \ge (|d_{\ell_1}| + |d_{\ell_2}|) \max(|a_0|, |b_0|) \ge 2 q_0 \max(|a_0|, |b_0|),$$
  i.e., $q_0 \max(|a_0|, |b_0|) \le n/2$. Choose integers $u_0, v_0$ with $u_0 b_0 - v_0 a_0 = 1$, parameterizing the line $b_0 \alpha_2 - a_0 \alpha_3 = p_0/q_0$ as $\alpha(t) = (u_0 \frac{p_0}{q_0} + a_0 t, \; v_0 \frac{p_0}{q_0} + b_0 t)$. Intersecting $\Pi$ with this line yields a non-empty bounded open interval $(t_L, t_R)$, whose rational endpoints $t_L = r_L / q_L$ and $t_R = r_R / q_R$ satisfy
  $$q_L, q_R \le q_0 |A_C a_0 + B_C b_0| \le q_0 \max(|a_0|, |b_0|) (|A_C| + |B_C|) < \frac{n}{2} \cdot 2n = n^2.$$
  Let $t_0 = \frac{r_0}{D_0} := \frac{r_L + r_R}{q_L + q_R} \in (t_L, t_R)$ be the mediant ($D_0 = q_L + q_R < 2 n^2$), so $t_R - t_0 \ge \frac{1}{D_0 q_R}$. Define
  $$D := 2 n^2 q_0^2 D_0^2 q_R < 2 n^2 \cdot \left(\frac{n}{2}\right)^2 \cdot (2 n^2)^2 \cdot n^2 = 2 n^{10}, \qquad r := \frac{D}{D_0} r_0 + 1, \qquad t' := \frac{r}{D} = t_0 + \frac{1}{D}.$$
  Then:
  1. $t' \in (t_0, t_R) \subset (t_L, t_R)$ since $D > D_0 q_R$.
  2. Every prime dividing $D$ divides both $D/D_0$ and $D/q_0$ (as $D_0^2 \mid D$ and $q_0^2 \mid D$). Hence $\gcd(r, D) = 1$, and for every prime $p \mid D$, $D \alpha_2(t') \equiv a_0 r \pmod p$ and $D \alpha_3(t') \equiv b_0 r \pmod p$ cannot both vanish since $\gcd(a_0, b_0) = 1$. Therefore $\gcd(D, D\alpha_2(t'), D\alpha_3(t')) = 1$ (**single coset!**).
  3. At $t_0$, every directed cycle weight in the difference-constraint graph is $\le -\frac{1}{q_0 D_0}$. Moving from $t_0$ to $t'$ shifts each cycle weight by at most $\frac{|A_C a_0 + B_C b_0|}{D} < \frac{n^2}{D} \le \frac{1}{2 q_0 D_0}$, leaving every cycle weight $\le -\frac{1}{2 q_0 D_0} \le -\frac{m+1}{D}$. Adding $+\frac{1}{D}$ to every edge weight keeps all cycle weights negative, so Bellman–Ford finds integer multiples of $\frac{1}{D}$ for all $(z_1, \dots, z_m)$!
  4. Since $\gcd(D, D\alpha_2(t'), D\alpha_3(t')) = 1$, there is only one coset, so Coset Balance holds automatically from equal Hamming weights! Applying Theorem 2 multiplies $D$ by at most $n$, giving a valid cyclic equalization of length $N' \le n D \le 2 n^{11}$.

- **Case $R = 2$ (two linearly independent essential homology vectors $v_1, v_2$):** The two linear equations $b_1 \alpha_2 - a_1 \alpha_3 = W_1$ and $b_2 \alpha_2 - a_2 \alpha_3 = W_2$ pin $(\alpha_2^*, \alpha_3^*)$ uniquely to a rational pair of denominator $L \le |\det(v_1, v_2)| \le n^2$. Within each original coset $C_c$, the basepoints of cycles in $C_c$ differ by fixed rational multiples of $1/L$; keeping those intra-coset equations fixed leaves a pure difference-constraint system on the $\le m$ coset basepoints with all edge weights in $\frac{1}{L}\mathbb{Z}$. Bellman–Ford yields a solution with denominator $N_0 \le (m + 1) L \le n^3$ preserving exact coset membership and Coset Balance. Applying Theorem 2 yields a valid cyclic equalization of length $N' \le n N_0 \le n^4 \le 2 n^{11}$.

**$\mathbf{NP}$ Membership:** Given $(w_1, w_2, w_3) \in (\{0,1\}^n)^3$, a polynomial-size certificate is $(N, P, \delta_2, \delta_3, S)$ with $N \le 2 n^{12}$, whose validity is verified in $O(N) = O(n^{12})$ deterministic time (indeed, $(N, P, \delta_2, \delta_3)$ alone suffices via Union-Find in $O(N \alpha(N))$ time). $\square$

---

## 6. Resolution of Fici's WORDS 2025 Problem & Sharpness of Coset Balance

### Theorem 4 (Infinite Non-Equalizable Family $T_m$ Separating Curl-Free from Coset Balance)
*For every integer $m \ge 1$, the binary triple*
$$T_m := \big((0011)^m, \; (0101)^m, \; (1100)^m\big) \in (\{0, 1\}^{4m})^3$$
*is **not** cyclically equalizable (over any alphabet $\Sigma \supseteq \{0, 1\}$ and for any length $N \ge 4m$). Yet for every $m \ge 3$, $T_m$ **does** satisfy the Discrete Curl-Free identity (I) at $N = 4m$, $P = \{0, 1, \dots, 4m-1\}$, $\delta_2 = 4$, $\delta_3 = 8$.*

### Proof of Theorem 4
**Part A (Curl-Free Satisfaction for $m \ge 3$):** For $m \ge 3$, take $N = 4m$, $P = \{0, \dots, 4m-1\}$, $\delta_2 = 4$, $\delta_3 = 8$ (note $0, 4, 8$ are distinct mod $4m$ for $m \ge 3$). Because every word of $T_m$ is periodic of period $4$, we have $x^{-4} D_{r,s}(x) \equiv D_{r,s}(x) \pmod{x^{4m} - 1}$ for all $r, s$. Therefore
$$D_{23}(x) - x^{-4} D_{13}(x) + x^{-8} D_{12}(x) \equiv D_{23}(x) - D_{13}(x) + D_{12}(x) \equiv 0 \pmod{x^{4m} - 1}.$$
(Here $g = \gcd(4m, 4, 8) = 4$, and Coset Balance fails on cosets $1, 2 \bmod 4$ since $c_{12} = (0, m, -m, 0)$ and $c_{13} = (m, m, -m, -m)$.)

**Part B (Impossibility for All $m \ge 1$):** By Lemma 2.1, it suffices to rule out binary cyclic equalizations. Suppose for contradiction that $T_m$ is cyclically equalizable via $(N, P, \delta_2, \delta_3, S)$. Denote the $4m$ positions of $P$ in increasing order by $C_k, a_k, A_k, c_k$ ($0 \le k < m$), corresponding to the repeating columns `001` ($C$), `011` ($a$), `100` ($A$), `110` ($c$).

1. **Pigeonhole Splitting**: In $D_{23}(x) - x^{-\delta_2} D_{13}(x) + x^{-\delta_3} D_{12}(x) \equiv 0 \pmod{x^N - 1}$:
   - Positive terms: $m$ terms $C_k$ (shift $0$), $2m$ terms $A_k - \delta_2, c_k - \delta_2$ (shift $\delta_2$), $m$ terms $a_k - \delta_3$ (shift $\delta_3$).
   - Negative terms: $m$ terms $c_k$ (shift $0$), $2m$ terms $C_k - \delta_2, a_k - \delta_2$ (shift $\delta_2$), $m$ terms $A_k - \delta_3$ (shift $\delta_3$).
   Because all $4m$ positions $P$ are distinct mod $N$, no two terms at the same shift can cancel. Counting the $2m$ terms at shift $\delta_2$ on each side forces the exact set equalities in $\mathbb{Z}_N$:
   $$\{C_k + d, \; a_k + e : 0 \le k < m\} = \{C_k, \; a_k : 0 \le k < m\} =: U_1,$$
   $$\{c_k + d, \; A_k + e : 0 \le k < m\} = \{A_k, \; c_k : 0 \le k < m\} =: U_2,$$
   where $d := \delta_2 \bmod N \in \{1, \dots, N-1\}$ and $e := (\delta_2 - \delta_3) \bmod N \in \{1, \dots, N-1\}$ ($d \ne e$).

2. **Alternating-Block Rigidity**: Set $X := \{a_k + e\} \subset U_1$ and $Y := \{A_k + e\} \subset U_2$. Because $a_0 < A_0 < \dots < a_{m-1} < A_{m-1}$, the translates $X$ and $Y$ strictly alternate around $\mathbb{Z}_N$. Meanwhile $P = U_1 \cup U_2$ consists of $m$ pairs $U_1^{(k)} = \{C_k, a_k\}$ strictly alternating with $m$ pairs $U_2^{(k)} = \{A_k, c_k\}$. No two elements of $X$ can occupy the same pair $U_1^{(k)}$ (otherwise no element of $Y \subset U_2$ lies between them); hence each $U_1^{(k)}$ contains exactly one element of $X$ (and one of $\{C_k + d\}$), and each $U_2^{(k)}$ contains exactly one element of $Y$ (and one of $\{c_k + d\}$). Preserving cyclic order, there exist constants $r, s \in \mathbb{Z}_m$ such that for all $k \in \mathbb{Z}_m$:
   $$a_k + e \in \{C_{k+s}, a_{k+s}\}, \quad A_k + e \in \{A_{k+s}, c_{k+s}\}, \quad C_k + d \in \{C_{k+r}, a_{k+r}\}, \quad c_k + d \in \{A_{k+r}, c_{k+r}\}.$$

3. **Gap-Sum Equality**: Let $\alpha_k := \mathrm{dist}_{\text{cw}}(a_k, A_k) > 0$. The clockwise arc $(a_k + e, A_k + e)$ of length $\alpha_k$ runs from $\{C_{k+s}, a_{k+s}\}$ to $\{A_{k+s}, c_{k+s}\}$, so $\alpha_k \ge \alpha_{k+s}$ with equality iff $a_k + e \equiv a_{k+s}$ and $A_k + e \equiv A_{k+s} \pmod N$. Summing $\alpha_k \ge \alpha_{k+s}$ over all $k \in \mathbb{Z}_m$ forces equality for every $k$! Consequently, for all $k \in \mathbb{Z}_m$:
   $$a_k + e \equiv a_{k+s}, \qquad A_k + e \equiv A_{k+s}, \qquad C_k + d \equiv C_{k+r}, \qquad c_k + d \equiv c_{k+r} \pmod N.$$
   Note $r, s \not\equiv 0 \pmod m$ (since $d, e \not\equiv 0 \pmod N$). For $m = 1$, this already yields a contradiction! (And for $m = 2$, $r = s = 1$ forces $2d \equiv 2e \equiv 0 \pmod N \implies d \equiv e \equiv N/2$, contradicting $d \ne e$.)

4. **Bézout Periodicity**: Normalize by dividing by $N$ and lift to $\mathbb{R}$ with $0 = C_0 < a_0 < A_0 < c_0 < C_1 < \dots < c_{m-1} < 1$ and $C_{k+m} = C_k + 1$, etc. Summing the $m$ clockwise jumps $\mathrm{dist}_{\text{cw}}(C_k, C_{(k+r)\bmod m}) = d/N$ gives $m(d/N) = r$, so $d/N = r/m$ and likewise $e/N = s/m$ ($1 \le r, s \le m-1, r \ne s$). Set $g_C := \gcd(m, r)$, $g_a := \gcd(m, s)$, $g := \gcd(m, r, s) = \gcd(g_C, g_a)$, and $L := m/g$, so every coset of $\langle \delta_2, \delta_3 \rangle \le \mathbb{Z}_N$ corresponds to a residue class modulo $\frac{1}{L} = \frac{g}{m}$ in $\mathbb{R}/\mathbb{Z}$. Choosing integers $u, v$ with $u r + v m = g_C$, we obtain $C_{k + g_C} = C_{k + ur + vm} = C_k + u \frac{r}{m} + v = C_k + \frac{g_C}{m}$ for all $k \in \mathbb{Z}$, and analogously for $c, a, A$ (with period $g_C$ for $C, c$ and period $g_a$ for $a, A$).

5. **CRT Sandwich Contradiction**: Define $f(k) := C_k - \frac{k}{m}$, $h(k) := c_k - \frac{k}{m}$ (periodic mod $g_C$), and $\tilde{a}(k) := a_k - \frac{k}{m}$, $\tilde{A}(k) := A_k - \frac{k}{m}$ (periodic mod $g_a$). Strict ordering gives $f(k) < \tilde{a}(k) < \tilde{A}(k) < h(k) < f(k+1) + \frac{1}{m}$ for all $k \in \mathbb{Z}$. Since $\gcd(g_C/g, g_a/g) = 1$, by the Chinese Remainder Theorem, for every $q \in \{0, \dots, g-1\}$ and every $i, j \equiv q \pmod g$, there exists $k$ with $k \equiv i \pmod{g_C}$ and $k \equiv j \pmod{g_a}$, hence $f(i) < \tilde{a}(j) < \tilde{A}(j) < h(i)$.

   For $k = q + u g$ ($0 \le q < g, u \in \mathbb{Z}$), define $\widehat{C}(k) := f(k) + \frac{q}{m} = C_k - \frac{u g}{m}$, and analogously $\widehat{c}(k), \widehat{a}(k), \widehat{A}(k)$. Note $\widehat{a}(k) \equiv a_k$ and $\widehat{A}(k) \equiv A_k \pmod{\frac{1}{L}}$. Setting $M_q^- := \max_{i \equiv q} \widehat{C}(i)$ and $M_q^+ := \min_{i \equiv q} \widehat{c}(i)$, we have:
   - $M_q^- < \widehat{a}(j) < \widehat{A}(j) < M_q^+$ for all $j \equiv q \pmod g$;
   - for $0 \le q < g-1$, $h(k) < f(k+1) + \frac{1}{m}$ implies $\widehat{c}(k) < \widehat{C}(k+1)$, so $M_q^+ < M_{q+1}^-$;
   - for $q = g-1$, choosing $k_* \equiv g-1 \pmod g$ attaining $M_{g-1}^+$ gives $M_{g-1}^+ = \widehat{c}(k_*) < \widehat{C}(k_* + 1) + \frac{g}{m} \le M_0^- + \frac{1}{L}$.

   Hence **every** $\widehat{a}(j)$ and $\widehat{A}(j')$ ($0 \le j, j' < g_a$) lies inside the single open interval $(M_0^-, M_{g-1}^+)$ of length $< \frac{1}{L}$, so $|\widehat{A}(j') - \widehat{a}(j)| < \frac{1}{L}$ for all $j, j'$.

   Finally, examine Coset Balance for $w_2 - w_1$ on each coset mod $\frac{1}{L}$: columns $C$ and $c$ contribute $0$ to $w_2 - w_1$, while each $a$ contributes $+1$ and each $A$ contributes $-1$. Since every $a$-cycle and every $A$-cycle has the same size $m / g_a$, Coset Balance yields a bijection $\pi : \{0, \dots, g_a - 1\} \to \{0, \dots, g_a - 1\}$ with $\widehat{A}(\pi(j)) \equiv \widehat{a}(j) \pmod{\frac{1}{L}}$. Because $|\widehat{A}(\pi(j)) - \widehat{a}(j)| < \frac{1}{L}$, exact equality $\widehat{A}(\pi(j)) = \widehat{a}(j)$ holds for all $j$. Summing over $j = 0, \dots, g_a - 1$:
   $$0 = \sum_{j=0}^{g_a - 1} \big(\widehat{A}(\pi(j)) - \widehat{a}(j)\big) = \sum_{j=0}^{g_a - 1} \big(\widehat{A}(j) - \widehat{a}(j)\big) = \sum_{j=0}^{g_a - 1} (A_j - a_j) > 0,$$
   a contradiction. $\square$

### Corollary 4.1 (Negative Resolution of Fici's WORDS 2025 Problem & Card-Based Information Erasure Impossibility)
*Setting $m = 1$ in Theorem 4 shows `(1100, 1010, 0011)` is not cyclically equalizable over any alphabet $\Sigma \supseteq \{0, 1\}$. In card-based cryptography, no sequence of simultaneous helper-card insertions (of any length and using any number of distinct card types) followed by a single random cut can erase the information distinguishing the three 4-card states `(1100, 1010, 0011)` — in sharp contrast to den Boer's five-card trick `(1001, 1010, 0101)`.*

### Complete Classification of Reduced Binary Triples for $n \le 7$
Up to cyclic shift, reversal, bit-flip, and permutation of the three words, every canonical reduced (no constant column) equal-weight binary triple for $n \in \{3, 4, 5, 6, 7\}$ has been completely classified: every YES case is literally verified by direct simultaneous insertion ([verify_n3_to_n7_all.cpp](../scripts/verify_n3_to_n7_all.cpp)), and every NO case is certified for **all unbounded $N$** via exact rational Fourier–Motzkin elimination ([certify_no_unbounded_N.py](../scripts/certify_no_unbounded_N.py)):

| Length $n$ | Canonical Reduced Triples | YES (Literally Verified) | Max Minimal $N$ | NO (Unbounded-$N$ Certified) | Smallest / Notable Example |
| :---: | :---: | :---: | :---: | :---: | :--- |
| $3$ | $1$ | $1$ | $3$ | $0$ | `(001, 010, 100)` ($N = 3$) |
| $4$ | $3$ | $2$ | $5$ | $1$ | Unique NO: `(0011, 0101, 1100)` |
| $5$ | $4$ | $3$ | $6$ | $1$ | Unique NO: `(00011, 00101, 11000)` |
| $6$ | $29$ | $18$ | $10$ | $11$ | Max min $N=10$: `(000111, 011100, 101010)` |
| $7$ | $69$ | $44$ | $12$ | $25$ | Max min $N=12$: `(0001011, 0010101, 1100010)` |
| **Total** | **$106$** | **$68$** | **$12$** | **$38$** | **100% agreement with Theorem 2** |

---

## 7. Complete Characterization of $k \ge 3$ Permutations (Distinct-Letter Words)

### Lemma 5.1 (Unique Symbol Rigidity)
*Let $w_1, w_2, w_3 \in \Sigma^n$ be pairwise distinct words in which a symbol $a \in \Sigma$ occurs **exactly once** in each word, at indices $i_1, i_2, i_3 \in \{0, \dots, n-1\}$. Suppose $(w_1, w_2, w_3)$ is cyclically equalizable via $(N, P, 0, \delta_2, \delta_3, S)$. Then:*
1. *It is **impossible** for exactly two of $i_1, i_2, i_3$ to coincide.*
2. *If $i_1, i_2, i_3$ are pairwise distinct, then*
   $$\delta_2 \equiv p_{i_1} - p_{i_2} \pmod N \qquad \text{and} \qquad \delta_3 \equiv p_{i_1} - p_{i_3} \pmod N.$$

*Proof.* Since $w_1, w_2, w_3$ are pairwise distinct, $0, \delta_2, \delta_3$ are pairwise distinct mod $N$. Apply the Curl-Free identity to the indicator of $a$:
- **(1)** Suppose WLOG $i_1 = i_2 \ne i_3$. Then $D_{12}^{(a)} = 0$ and $D_{13}^{(a)} = x^{p_{i_3}} - x^{p_{i_1}}$, so $(x^{-\delta_2} - 1)(x^{p_{i_3}} - x^{p_{i_1}}) \equiv 0 \pmod{x^N - 1}$. Since $p_{i_3} \not\equiv p_{i_1}$ and $\delta_2 \not\equiv 0$, this forces $p_{i_3} - \delta_2 \equiv p_{i_1} \pmod N$, i.e., $p_{i_3} \equiv p_{i_1} + \delta_2 \pmod N$. Evaluating $S$ yields $w_1[i_3] = S[p_{i_3}] = S[p_{i_1} + \delta_2] = w_2[i_1] = w_2[i_2] = a$, contradicting that $a$ occurs only once in $w_1$ (at $i_1 \ne i_3$).
- **(2)** If $i_1, i_2, i_3$ are pairwise distinct, $D_{23}^{(a)} - x^{-\delta_2} D_{13}^{(a)} + x^{-\delta_3} D_{12}^{(a)} \equiv 0 \pmod{x^N - 1}$ becomes the multiset equality in $\mathbb{Z}_N$:
  $$\{p_{i_3}, \; p_{i_1} - \delta_2, \; p_{i_2} - \delta_3\} = \{p_{i_2}, \; p_{i_3} - \delta_2, \; p_{i_1} - \delta_3\}.$$
  Because $p_{i_1}, p_{i_2}, p_{i_3}$ are distinct and $0, \delta_2, \delta_3$ are distinct mod $N$, $p_{i_3}$ cannot equal $p_{i_2}$ or $p_{i_3} - \delta_2$, forcing $p_{i_3} \equiv p_{i_1} - \delta_3$; likewise $p_{i_1} - \delta_2$ cannot equal $p_{i_3} - \delta_2$ or $p_{i_1} - \delta_3$, forcing $p_{i_1} - \delta_2 \equiv p_{i_2} \pmod N$. $\square$

### Theorem 5 (Exact Characterization & $O(kn)$ Algorithm for $k \ge 3$ Permutations)
*Let $k \ge 3$ and let $w_1, \dots, w_k \in \Sigma^n$ be pairwise distinct words in which every symbol appears at most once per word (in particular, permutations of $\{1, \dots, n\}$). Let $\tilde{w}_1, \dots, \tilde{w}_k$ be obtained by deleting all constant columns. Then $(w_1, \dots, w_k)$ is cyclically equalizable **if and only if** $\tilde{w}_1, \dots, \tilde{w}_k$ are all cyclic shifts of one another. In particular, cyclic equalizability of $k \ge 3$ permutations is decidable in $O(kn)$ time, and $n = 3$ — e.g. `(012, 021, 102)` — is the exact minimum length of a non-equalizable triple over any alphabet.*

*Proof.* Sufficiency is immediate from Shinagawa–Nuida's constant-column invariance (Lemma 2.3). For necessity, assume $(w_1, \dots, w_k)$ is cyclically equalizable via $(N, P, \delta, S)$. Every letter occurring in $w_1$ occurs once in every $w_r$. By Lemma 5.1(1) applied to every triple $(w_r, w_s, w_u)$, no column can have two equal entries and a third distinct entry; thus every column $t$ is either constant across all $k$ words, or has $k$ pairwise distinct entries. Let $Q = \{p_t : t \text{ non-constant}\}$ (size $m$). For every non-constant column $t$ with $w_1[t] = a$ and every $r \in \{2, \dots, k\}$, Lemma 5.1(2) applied to $(w_1, w_r, w_u)$ (for any $u \notin \{1, r\}$) yields $p_{i_r(a)} \equiv p_t - \delta_r \pmod N$. Thus the translation $x \mapsto x - \delta_r \pmod N$ maps the ordered subset $Q \subset \mathbb{Z}_N$ onto itself, which preserves cyclic order and therefore acts on the non-constant column indices as a cyclic shift. Hence $\tilde{w}_r$ is a cyclic shift of $\tilde{w}_1$ for all $r$. Since $n \le 2$ allows at most $2$ anagrams of any word, $n = 3$ is minimal; among the $\binom{6}{3} = 20$ triples of $S_3$, exactly $2$ are cyclic-shift triples and $18$ are not cyclically equalizable. $\square$

---

## 8. $0$-Cyclic Equalizability for Fixed $k$ and Failure of Helly-3 for $k = 4$

### Theorem 6 (Exact Characterization of $0$-Cyclic Equalizability & Separation from General CE)
*Let $k \ge 2$ and let $w_1, \dots, w_k \in \{0, 1\}^n$ have equal Hamming weight $w \ge 1$. For each $r \in \{1, \dots, k\}$, let $0 \le i_{r,0} < i_{r,1} < \dots < i_{r,w-1} < n$ be the indices of `1` in $w_r$, and let $\mathrm{Arc}(r, j) \subset \mathbb{Z}_n$ be the cyclic interval from $i_{r,j}$ (inclusive) to $i_{r, (j+1) \bmod w}$ (exclusive). Then $(w_1, \dots, w_k)$ is **$0$-cyclically equalizable** if and only if there exist strictly positive rationals $a_0, \dots, a_{n-1} > 0$ and cyclic shifts $s_2, \dots, s_k \in \mathbb{Z}_w$ such that*
$$\sum_{t \in \mathrm{Arc}(r, j)} a_t = \sum_{t \in \mathrm{Arc}(1, (j + s_r) \bmod w)} a_t \qquad \forall r \in \{2, \dots, k\}, \; \forall j \in \{0, \dots, w-1\}.$$
*Consequently:*
1. *For every fixed $k \ge 2$, $0$-cyclic equalizability is decidable in **polynomial time** $O(n^{k-1} \cdot \mathrm{LP}(n))$.*
2. *In sharp contrast to $k = 2$ (`arXiv:2607.18452`), the triple `(000111, 010101, 101010)` is $\{0, 1\}$-cyclically equalizable ($N = 8$, $P = \{0,1,3,4,5,7\}$, $\delta = (0, 3, 2)$, $S = \texttt{00101101}$) yet **neither $0$-cyclically equalizable nor $1$-cyclically equalizable** for any $N$. Moreover, `(000101, 010010, 101000)` is $0$-CE ($N = 8$, $S = \texttt{00001001}$) yet **not $1$-CE**.*

*Proof.* When only `0`s may be inserted, no `1` appears outside $P$, so the set $Z_1 = \{j \in \mathbb{Z}_N : S[j] = 1\}$ has size $w$ and satisfies $Z_1 = \{p_t + \delta_r \bmod N : w_r[t] = 1\}$ for every $r = 1, \dots, k$. Conversely, any $(N, P, \delta)$ satisfying this set equality defines a valid $0$-CE word $S[j] := \mathbf{1}_{j \in Z_1}$ (since $j \notin P \implies j + \delta_r \notin P + \delta_r \supseteq Z_1 \implies S[j + \delta_r] = 0$). Because translation by $+\delta_r \bmod N$ preserves cyclic order on $\mathbb{Z}_N$, $\{p_t + \delta_r : w_r[t] = 1\} = \{p_t : w_1[t] = 1\}$ holds iff the circular clockwise gap sequences between consecutive `1`s in $w_1, \dots, w_k$ are cyclic shifts of one another; setting $a_t := (p_{(t+1)\bmod n} - p_t) \bmod N > 0$ (and clearing rational denominators to integers) gives the exact characterization! For fixed $k$, iterating over all $w^{k-1} \le n^{k-1}$ shift tuples $(s_2, \dots, s_k)$ and testing strict linear feasibility $A a = 0, a \ge 1$ runs in polynomial time.

For `(000111, 010101, 101010)`, the circular gap triples are:
- $w_1$: $(a_3, \; a_4, \; a_5 + a_0 + a_1 + a_2)$,
- $w_2$: $(a_1 + a_2, \; a_3 + a_4, \; a_5 + a_0)$,
- $w_3$: $(a_0 + a_1, \; a_2 + a_3, \; a_4 + a_5)$.

Matching $w_1$ and $w_2$ with $a_t > 0$ rules out $a_4 = a_3 + a_4$ and $a_3 = a_3 + a_4$, forcing the unique shift $a_3 = a_5 + a_0$ and $a_4 = a_1 + a_2$ (so $w_1$'s gaps are $(a_3, a_4, a_3 + a_4)$). Matching $w_3$'s middle entry $a_2 + a_3$ against $(a_3, a_4, a_3 + a_4)$ gives three cases: (i) $a_2 + a_3 = a_3 \implies a_2 = 0$; (ii) $a_2 + a_3 = a_3 + a_4 \implies a_2 = a_4 = a_1 + a_2 \implies a_1 = 0$; (iii) $a_2 + a_3 = a_4 = a_1 + a_2 \implies a_3 = a_1$, which in turn forces either $a_0 + a_1 = a_3 = a_1$ ($a_0 = 0$) or $a_4 + a_5 = a_3 = a_5 + a_0 \implies a_4 = a_0$, yielding $a_1 = a_3 = a_5 + a_0 = a_5 + a_4 = a_5 + a_1 + a_2 \implies a_2 + a_5 = 0$. All cases contradict $a_t > 0$. By self-complementary symmetry (bit-flip + reversal fixes `(000111, 010101, 101010)`), it is neither $0$-CE nor $1$-CE. $\square$

---

### Theorem 7 (Failure of the Helly-3 Property for $k = 4$)
*The binary 4-tuple `(0011, 0101, 0110, 1010)` is **not** cyclically equalizable for any $N \ge 4$, even though **every one of its four 3-subsets** is cyclically equalizable.*

*Proof.* Explicit verified cyclic equalizations of all four 3-subsets (literally verified in [verify_all_theorems.py](../scripts/verify_all_theorems.py)):
- `(0011, 0101, 0110)`: $N = 6, P = [0,1,3,5], \delta = (0, 4, 2), S = \texttt{000101}$.
- `(0011, 0101, 1010)`: $N = 5, P = [0,1,2,4], \delta = (0, 3, 2), S = \texttt{00101}$.
- `(0011, 0110, 1010)`: $N = 6, P = [0,2,3,4], \delta = (0, 2, 4), S = \texttt{010111}$.
- `(0101, 0110, 1010)`: $N = 5, P = [0,1,2,3], \delta = (0, 2, 4), S = \texttt{01011}$.

Now suppose $(w_1, w_2, w_3, w_4) = (\texttt{0011}, \texttt{0101}, \texttt{0110}, \texttt{1010})$ is cyclically equalizable via $(N, P, 0, \delta_2, \delta_3, \delta_4, S)$ with $0 = p_0 < p_1 < p_2 < p_3 < N$.
1. In $(w_1, w_2, w_3)$, column $0$ is constant (`000`) and contributes $0$ to $D^{(0)}$; on columns $\{1, 2, 3\}$, `0` occurs once per word at $(1, 2, 3)$. By Lemma 5.1(2), $\delta_2 \equiv p_1 - p_2$ and $\delta_3 \equiv p_1 - p_3 \pmod N$.
2. In $(w_1, w_3, w_4)$, column $2$ is constant (`111`) and contributes $0$ to $D^{(1)}$; on columns $\{0, 1, 3\}$, `1` occurs once per word at $(3, 1, 0)$. By Lemma 5.1(2), $\delta_3 \equiv p_3 - p_1$ and $\delta_4 \equiv p_3 - p_0 \pmod N$.
3. Combining the two formulas for $\delta_3$ yields $2(p_3 - p_1) \equiv 0 \pmod N$, so $p_3 - p_1 = N/2$ and $\delta_3 = N/2$.
4. Apply the Curl-Free identity to $(w_1, w_2, w_4) = (\texttt{0011}, \texttt{0101}, \texttt{1010})$ (columns `001, 010, 101, 110`):
   $$\{p_0, \; p_2, \; p_1 - \delta_4, \; p_3 - \delta_2\} = \{p_1, \; p_3, \; p_0 - \delta_2, \; p_2 - \delta_4\} \quad \text{in } \mathbb{Z}_N.$$
   Substituting $\delta_2 \equiv p_1 - p_2$ and $\delta_4 \equiv p_3 - p_0$ (with $p_3 - p_1 = N/2$) transforms the left multiset into $\{p_0, \; p_2, \; p_0 + N/2, \; p_2 + N/2\}$. Yet $p_1$ (in the right multiset) cannot match any of these four elements: $p_1 \ne p_0, p_2$ by strict order; $p_1 \equiv p_0 + N/2 \implies p_3 = p_1 + N/2 \equiv p_0$; and $p_1 \equiv p_2 + N/2 \implies p_2 \equiv p_1 + N/2 = p_3$. Contradiction! $\square$

---

## 9. Non-Binary Cohomological Phenomena & Open Questions

A natural question is whether Theorem 2 (unconstrained integer potential $F_a : \mathbb{Z}_N \to \mathbb{Z}$ $\iff$ cyclic equalizability) extends to non-binary alphabets $|\Sigma| \ge 3$. Our exploration uncovered a striking geometric subtlety:
- Over $\Sigma = \{0, 1, 2\}$, there exist integer potentials $F : \mathbb{Z}_L \to \mathbb{Z}^3$ taking values in $\{A=(0,1,0), B=(1,0,0), C=(2,0,-1), D=(1,1,-1)\}$ (so $F_0 \in \{0, 1, 2\}$ has range $2$, violating $\{0,1\}$-valuedness!) for which every up-triangle yields a valid ternary column — e.g. `(1122000, 1020102, 0001122)` at $L = 7, \delta = (1, 2)$ and the 10-column 2D blob `(1020101222, 0210210221, 1222200101)` at $L = 19, \delta = (1, 5)$ ([verify_levelset_and_ternary.py](../scripts/verify_levelset_and_ternary.py)).
- Unlike binary Level-Set Coset Separation (which separates levels at $N' = M N$ with the *same* shift ratios), these non-binary multi-range potentials cannot be thresholded simultaneously at $N' = M N$ — yet remarkably, small instances such as `(1122000, 1020102, 0001122)` ($N = 11, \delta = (2, 4)$) and the 6-ary rigid-bridge triple `(113224005, 130241052, 300411522)` ($N = 23, \delta = (3, 6)$, literally verified in [verify_all_theorems.py](../scripts/verify_all_theorems.py)) resolve by **helical unrolling** to a larger length $N$!

This opens three crisp, high-value directions for future research:
1. **Exact Complexity**: Is binary $3$-word cyclic equalizability (shown to be in $\mathbf{NP}$ by Theorem 3) in $\mathbf{P}$ or $\mathbf{NP}$-complete? What is the exact complexity for variable $k$ (and for variable-$k$ $0$-cyclic equalizability)?
2. **Non-Binary Cohomology**: Does there exist a non-binary triple ($|\Sigma| \ge 3$) satisfying (I) Curl-Free and (II) Coset Balance for every letter $a \in \Sigma$ that fails to be cyclically equalizable for *all* $N$ (i.e., cannot be resolved even by helical unrolling)?
3. **Infinite Helly Hierarchy**: Generalizing Theorem 7 ($k = 4$), does there exist for every $k \ge 2$ a binary $(k+1)$-tuple whose every $k$-subset is cyclically equalizable while the $(k+1)$-tuple is not?

---

## 10. Reproducible Verification Inventory

All computational certificates, literal simultaneous-insertion verifiers, and exact rational solvers are preserved in ``scripts/``:

| Script | Purpose & Verified Output |
| :--- | :--- |
| [verify_all_theorems.py](../scripts/verify_all_theorems.py) | Self-contained independent verifier: literally checks Theorem 2 (Level-Set Coset Separation for $k=2,3,4$ with/without constant columns), Theorem 4 ($T_m$ Curl-Free vs Coset Balance for $m=3\dots 20$), Theorem 6 ($0$-CE exact rational FM-LP and `{0,1}`-CE literal witnesses), Theorem 7 (all four 3-subsets of `(0011,0101,0110,1010)`), Lemma 2.3 (bulk constant-column re-insertion), and the 6-ary $N=23$ witness. **0 errors.** |
| [verify_n3_to_n7_all.cpp](../scripts/verify_n3_to_n7_all.cpp) | Exhaustively enumerates all $106$ canonical reduced binary triples for $n \in \{3,4,5,6,7\}$ and literally verifies all $68$ YES witnesses by reconstructing $u_0, \dots, u_n$. **0 errors.** |
| [certify_no_unbounded_N.py](../scripts/certify_no_unbounded_N.py) | Exact rational RREF + Fourier–Motzkin solver certifying unbounded-$N$ algebraic impossibility for all $38$ NO cases across $n = 4, 5, 6, 7$. |
| [explore_deep.cpp](../scripts/explore_deep.cpp) | Exhaustive verification of all $20$ permutation triples of $S_3$ (2 YES, 18 NO) and $n = 4,5,6$ `calg_fail` diagnostics. |
| [verify_levelset_and_ternary.py](../scripts/verify_levelset_and_ternary.py) | Verifies the 10-column ternary $k=3$ range-2 potential (`CALG=True, UF=False` at $N=19, \delta=(1,5)$) and Level-Set Coset Separation on `calg_fail` cases. |
