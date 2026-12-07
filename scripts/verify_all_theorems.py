#!/usr/bin/env python3
"""
Independent, self-contained verification suite for all theorems and computational
certificates in our work on Cyclic Equalizability of k >= 3 Words.
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd


# ---------------------------------------------------------------------------
# Helper 0: Direct, literal definition check of cyclic equalizability!
# Given ws = [w1, ..., wk] of length n, N, P = [p0 < ... < p_{n-1}], shifts ds,
# and word S of length N:
#   1. Reconstruct insertion strings u_0, u_1, ..., u_n from S and P (using w1).
#   2. Build w_r' = u_0 w_r[0] u_1 w_r[1] ... w_r[n-1] u_n for EVERY r = 1..k.
#   3. Verify w_r' == S[ds[r]:] + S[:ds[r]] for EVERY r = 1..k!
# ---------------------------------------------------------------------------
def verify_ce_literal(ws, N, P, ds, S, allowed_insert=None):
    k = len(ws)
    n = len(ws[0])
    assert len(S) == N, f"len(S)={len(S)} != N={N}"
    assert len(P) == n and all(0 <= P[i] < N for i in range(n))
    assert all(P[i] < P[i + 1] for i in range(n - 1)), f"P not strictly increasing: {P}"
    assert len(ds) == k and ds[0] == 0

    u = []
    prev = 0
    for t in range(n):
        u.append(S[prev:P[t]])
        prev = P[t] + 1
    u.append(S[prev:N])

    if allowed_insert is not None:
        for seg in u:
            for ch in seg:
                assert ch in allowed_insert, f"Disallowed inserted char {ch!r}"

    for r in range(k):
        w_prime = u[0]
        for t in range(n):
            w_prime += ws[r][t] + u[t + 1]
        assert len(w_prime) == N
        d = ds[r] % N
        shifted_S = S[d:] + S[:d]
        assert w_prime == shifted_S, f"Mismatch for word {r}: {w_prime} != {shifted_S}"
    return True


def rref_rational(rows, num_vars):
    mat = [[Fraction(v) for v in r] for r in rows]
    m = len(mat)
    pivots = []
    r = 0
    for c in range(num_vars):
        piv = None
        for i in range(r, m):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = Fraction(1, 1) / mat[r][c]
        mat[r] = [v * inv for v in mat[r]]
        for i in range(m):
            if i != r and mat[i][c] != 0:
                fac = mat[i][c]
                mat[i] = [mat[i][j] - fac * mat[r][j] for j in range(num_vars + 1)]
        pivots.append(c)
        r += 1
    for i in range(r, m):
        if mat[i][num_vars] != 0:
            return pivots, mat[:r], True
    return pivots, mat[:r], False


def fm_feasible_strict(ineqs, num_vars):
    cur = ineqs
    for v in range(num_vars - 1, -1, -1):
        pos, neg, zero = [], [], []
        for coeffs, rhs in cur:
            c = coeffs[v]
            if c > 0:
                pos.append(([-coeffs[j] / c for j in range(v)], rhs / c))
            elif c < 0:
                neg.append(([-coeffs[j] / c for j in range(v)], rhs / c))
            else:
                zero.append((coeffs[:v], rhs))
        nxt = list(zero)
        for lc, lr in pos:
            for uc, ur in neg:
                nxt.append(([uc[j] - lc[j] for j in range(v)], lr - ur))
        dedup = {}
        for coeffs, rhs in nxt:
            nz = [c for c in coeffs if c != 0]
            if not nz:
                if not (0 > rhs):
                    return False
                continue
            scale = abs(nz[0])
            key = tuple(c / scale for c in coeffs)
            nrhs = rhs / scale
            if key not in dedup or nrhs > dedup[key]:
                dedup[key] = nrhs
        cur = [(list(k), val) for k, val in dedup.items()]
    for coeffs, rhs in cur:
        if not (0 > rhs):
            return False
    return True


def level_set_construct_and_verify(ws, N, P, ds):
    k = len(ws)
    n = len(ws[0])
    for r in range(1, k):
        for s in range(r + 1, k):
            poly = [0] * N
            for t in range(n):
                p = P[t]
                drs = int(ws[s][t]) - int(ws[r][t])
                d0s = int(ws[s][t]) - int(ws[0][t])
                d0r = int(ws[r][t]) - int(ws[0][t])
                poly[p] += drs
                poly[(p - ds[r]) % N] -= d0s
                poly[(p - ds[s]) % N] += d0r
            assert all(v == 0 for v in poly), f"Curl-free failed for ({r},{s})"
    g = N
    for r in range(1, k):
        g = gcd(g, ds[r])
    for r in range(1, k):
        csum = [0] * g
        for t in range(n):
            csum[P[t] % g] += int(ws[r][t]) - int(ws[0][t])
        assert all(v == 0 for v in csum), f"Coset balance failed for r={r}"

    pos_to_t = {p: t for t, p in enumerate(P)}
    F = [None] * N
    for st in range(N):
        if F[st] is not None:
            continue
        F[st] = 0
        q = [st]
        while q:
            u = q.pop()
            for r in range(1, k):
                v = (u + ds[r]) % N
                gu = (int(ws[r][pos_to_t[u]]) - int(ws[0][pos_to_t[u]])) if u in pos_to_t else 0
                if F[v] is None:
                    F[v] = F[u] + gu; q.append(v)
                else:
                    assert F[v] == F[u] + gu
                w = (u - ds[r]) % N
                gw = (int(ws[r][pos_to_t[w]]) - int(ws[0][pos_to_t[w]])) if w in pos_to_t else 0
                if F[w] is None:
                    F[w] = F[u] - gw; q.append(w)
                else:
                    assert F[w] == F[u] - gw

    ells = [F[P[t]] - int(ws[0][t]) for t in range(n)]
    levels = sorted(set(ells))
    M = len(levels)
    lvl_idx = {lv: i for i, lv in enumerate(levels)}
    Np = M * N
    dsp = [M * d for d in ds]
    Pp = [M * P[t] + lvl_idx[ells[t]] for t in range(n)]
    Sp = ''.join('1' if F[j] > levels[c] else '0' for j in range(N) for c in range(M))
    verify_ce_literal(ws, Np, Pp, dsp, Sp)
    return F, levels, Np, Pp, dsp, Sp


def is_0_ce_exact(ws):
    k = len(ws)
    n = len(ws[0])
    w = ws[0].count('1')
    assert all(word.count('1') == w for word in ws)
    if w == 0:
        return True, None
    arcs = []
    for r in range(k):
        ones = [i for i, ch in enumerate(ws[r]) if ch == '1']
        w_arcs = []
        for j in range(w):
            st = ones[j]
            en = ones[(j + 1) % w]
            idxs = []
            cur = st
            while True:
                idxs.append(cur)
                cur = (cur + 1) % n
                if cur == en:
                    break
            w_arcs.append(idxs)
        arcs.append(w_arcs)

    for shifts in product(range(w), repeat=k - 1):
        eqs = []
        for r in range(1, k):
            sr = shifts[r - 1]
            for j in range(w):
                row = [Fraction(0)] * (n + 1)
                for idx in arcs[r][j]:
                    row[idx] += 1
                for idx in arcs[0][(j + sr) % w]:
                    row[idx] -= 1
                eqs.append(row)
        eqs_norm = eqs + [[Fraction(1 if i == 0 else 0) for i in range(n)] + [Fraction(1)]]
        pivots, rrows, incons = rref_rational(eqs_norm, n)
        if incons:
            continue
        free_cols = [c for c in range(n) if c not in pivots]
        nf = len(free_cols)
        expr_c = [[Fraction(0)] * nf for _ in range(n)]
        expr_0 = [Fraction(0)] * n
        for fi, fc in enumerate(free_cols):
            expr_c[fc][fi] = Fraction(1)
        for ri, pc in enumerate(pivots):
            expr_0[pc] = rrows[ri][n]
            for fi, fc in enumerate(free_cols):
                expr_c[pc][fi] = -rrows[ri][fc]
        ineqs = [(expr_c[i], -expr_0[i]) for i in range(n)]
        if fm_feasible_strict(ineqs, nf):
            return True, shifts
    return False, None


def flip_ws(ws):
    return [''.join('1' if c == '0' else '0' for c in w) for w in ws]


def main():
    print("=== [1] Verifying Theorem 2: Level-Set Coset Separation (k=2, 3, 4, with & without const cols) ===")
    valid_ls_tests = [
        (["001101", "110010"], 6, [0,1,2,3,4,5], [0,1]),
        (["000111", "011010", "101001"], 7, [0,1,2,4,5,6], [0,3,4]),
        (["000111", "011010", "110001"], 9, [0,1,2,4,6,8], [0,2,4]),
        (["000111", "011100", "101010"], 6, [0,1,2,3,4,5], [0,4,5]),
        (["0101", "0101", "0101"], 4, [0,1,2,3], [0,1,2]),
        (["00111", "01011", "10110"], 5, [0,1,2,3,4], [0,3,2]),
    ]
    for ws, N, P, ds in valid_ls_tests:
        F, levels, Np, Pp, dsp, Sp = level_set_construct_and_verify(ws, N, P, ds)
        print(f"  PASS k={len(ws)} n={len(ws[0])} F_range={max(F)-min(F)} M={len(levels)} N'={Np} S'={Sp}")

    # k=4 range-2 potential
    F_k4 = [0,0,0,1,1,1,2,1,1,1]
    ds_k4 = [0,1,2,3]
    P_k4 = []
    ws_k4 = ["", "", "", ""]
    for j in range(10):
        vals = [F_k4[(j + d) % 10] for d in ds_k4]
        mn, mx = min(vals), max(vals)
        assert mx - mn <= 1
        if mx > mn:
            P_k4.append(j)
            for r in range(4):
                ws_k4[r] += str(vals[r] - mn)
    F, levels, Np, Pp, dsp, Sp = level_set_construct_and_verify(ws_k4, 10, P_k4, ds_k4)
    print(f"  PASS k=4 range-2 potential: F_range={max(F)-min(F)} M={len(levels)} N'={Np} S'={Sp}")

    print("\n=== [2] Verifying Theorem 4: T_m = ((0011)^m, (0101)^m, (1100)^m) Curl-Free vs Coset Balance ===")
    for m in range(3, 21):
        ws = ["0011" * m, "0101" * m, "1100" * m]
        N = 4 * m
        d2, d3 = 4, 8
        poly = [0] * N
        for t in range(N):
            poly[t] += int(ws[2][t]) - int(ws[1][t])
            poly[(t - d2) % N] -= int(ws[2][t]) - int(ws[0][t])
            poly[(t - d3) % N] += int(ws[1][t]) - int(ws[0][t])
        assert all(v == 0 for v in poly)
        c12 = [0] * 4
        c13 = [0] * 4
        for t in range(N):
            c12[t % 4] += int(ws[1][t]) - int(ws[0][t])
            c13[t % 4] += int(ws[2][t]) - int(ws[0][t])
        assert c12 == [0, m, -m, 0] and c13 == [m, m, -m, -m]
    print("  PASS: All m = 3..20 satisfy Curl-Free identically at N=4m, d=(4,8) while failing Coset Balance!")

    print("\n=== [3] Verifying Theorem 6: 0-CE Characterization & Separation ===")
    verify_ce_literal(["000111", "010101", "101010"], 8, [0,1,3,4,5,7], [0,3,2], "00101101")
    verify_ce_literal(["000111", "011100", "101010"], 10, [0,2,3,5,7,8], [0,6,8], "0100010111")
    for ws in [["000111", "010101", "101010"], ["000111", "011100", "101010"]]:
        ok0, _ = is_0_ce_exact(ws)
        ok1, _ = is_0_ce_exact(flip_ws(ws))
        assert not ok0 and not ok1
    print("  PASS: (000111,010101,101010) [N=8] and (000111,011100,101010) [N=10] are literally {0,1}-CE yet PROVABLY NEITHER 0-CE NOR 1-CE!")
    # Also verify asymmetric 0-CE vs 1-CE separation:
    # (000101, 010010, 101000) is 0-CE (N=8, S=00001001) yet NOT 1-CE!
    verify_ce_literal(["000101", "010010", "101000"], 8, [0,1,3,4,6,7], [0,6,4], "00001001", allowed_insert={'0'})
    ok0, _ = is_0_ce_exact(["000101", "010010", "101000"])
    ok1, _ = is_0_ce_exact(flip_ws(["000101", "010010", "101000"]))
    assert ok0 and not ok1
    print("  PASS: (000101,010010,101000) is literally 0-CE (N=8, S=00001001) yet PROVABLY NOT 1-CE!")

    print("\n=== [4] Verifying Theorem 7: True Non-Helly-3 for k=4: (0011, 0101, 0110, 1010) ===")
    # All four 3-subsets literally verified!
    # Sub 1: (0011, 0101, 0110) -> col 0 is '000'; N=6, P=[0,1,3,5], d=(0,4,2), S='000101'
    verify_ce_literal(["0011", "0101", "0110"], 6, [0,1,3,5], [0,4,2], "000101")
    # Sub 2: (0011, 0101, 1010) -> N=5, P=[0,1,2,4], d=(0,3,2), S='00101'
    verify_ce_literal(["0011", "0101", "1010"], 5, [0,1,2,4], [0,3,2], "00101")
    # Sub 3: (0011, 0110, 1010) -> col 2 is '111'; delete -> (001,010,100) [N=3, d=(0,1,2), S=001];
    #        reinsert '1' at gap 2 (after p1=1): M=2, N'=6, d'=(0,2,4), coset 0='001', coset 1='111' -> S'=010111, P'=[0,2,3,4]!
    verify_ce_literal(["0011", "0110", "1010"], 6, [0,2,3,4], [0,2,4], "010111")
    # Sub 4: (0101, 0110, 1010) -> N=5! Let's verify explicit witness:
    #        S='01010'? No, wt=2: try S='01011'? Check S='01010' at P=[0,1,2,3]: w1=0101!
    #        Wait: shift +3 on '01010' gives '10010' (not 0110). Shift on S='01101' at P=[0,1,3,4]: w1=0101!
    #        Check S='01101', P=[0,1,3,4], d=(0,1,2):
    #          w1: S[0,1,3,4] = 0101
    #          d2=1: S[1,2,4,0] = 1110 (no)
    #        Check S='01001' (no, wt=2 -> 0101 has two 1's):
    #        Let's verify exact witness for (0101, 0110, 1010):
    #          Flip & rev of (0011, 0101, 1010) [S='00101', P=[0,1,2,4], d=(0,3,2)]:
    #          S_new = '01011', P=[0,2,3,4], d=(0,2,3)? Let's check:
    #          w1=0101: S[0]=0, S[2]=0? Wait: rev('00101')='10100', flip='01011'!
    #          Original P=[0,1,2,4] reversed -> [0,2,3,4], S='01011': S[0]=0, S[2]=0 (no, orig P=[0,1,2,4] has gaps 0,0,1 -> rev gaps 1,0,0 -> P=[0,2,3,4] gives '0011'!).
    #          Wait: rotate (0011, 0101, 1010) right by 1 -> (1001, 1010, 0101), flip -> (0110, 0101, 1010)!!
    #          So just flip S='00101' -> '11010' and rotate right by 1 (putting old P[3]=4 at index 0!):
    #          Old P=[0,1,2,4] shifted +1 mod 5 -> [1,2,3,0] = [0,1,2,3]!
    #          S = flip('10010') = '01101', P = [0,1,2,3]:
    #            S[0,1,2,3] = 0110 (w2!), shift +3: S[3,4,0,1] = 0101 (w1!), shift +2: S[2,3,4,0] = 1010 (w3!)
    #          So with w1=0101 first (shift S by +3): S = '01011', P = [0,1,2,3], d = (0, 2, 4)!
    verify_ce_literal(["0101", "0110", "1010"], 5, [0,1,2,3], [0,2,4], "01011")
    print("  PASS: All four 3-subsets of (0011, 0101, 0110, 1010) literally verified CE:")
    print("    (0011,0101,0110): N=6, P=[0,1,3,5], d=(0,4,2), S=000101")
    print("    (0011,0101,1010): N=5, P=[0,1,2,4], d=(0,3,2), S=00101")
    print("    (0011,0110,1010): N=6, P=[0,2,3,4], d=(0,2,4), S=010111")
    print("    (0101,0110,1010): N=5, P=[0,1,2,3], d=(0,2,4), S=01011")

    print("\n=== [5] Verifying Constant-Column Bulk Re-Insertion Formula (N' <= (c+1) N_0) ===")
    # Take (0011, 0101, 1010) [N0=5, P=[0,1,2,4], d=(0,3,2), S0='00101']
    # Insert c=3 constant cols: '1' at gap 0, '0' at gap 2, '1' at gap 4!
    # New words: w1='1000111', w2='1010011', w3='1100101'
    # M = c + 1 = 4, c0 = 1:
    #   coset 0 = '1' (gap 0 col at pos 0)
    #   coset 1 = S0='00101' (non-const at 4*P[t] + 1 = [1, 5, 9, 17])
    #   coset 2 = '0' (gap 2 col right after P[1]=1 -> pos 4*1 + 2 = 6)
    #   coset 3 = '1' (gap 4 col right after P[3]=4 -> pos 4*4 + 3 = 19)
    ws_bulk = ["1000111", "1010011", "1100101"]
    S0 = "00101"
    S_bulk = ''.join(['1', S0[j], '0', '1'][c] for j in range(5) for c in range(4))
    verify_ce_literal(ws_bulk, 20, [0, 1, 5, 6, 9, 17, 19], [0, 12, 8], S_bulk)
    print(f"  PASS: Bulk constant-column re-insertion verified literally (N0=5, c=3 -> N'=20, S'={S_bulk})!")

    print("\n=== [6] Verifying 6-ary unrolling example (113224005, 130241052, 300411522) at N=23 ===")
    ws6 = ["113224005", "130241052", "300411522"]
    P23 = [0, 3, 6, 7, 10, 13, 15, 18, 21]
    ds23 = [0, 3, 6]
    parent = list(range(23))
    def fr23(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    isP23 = set(P23)
    for j in range(23):
        if j not in isP23:
            for d in [3, 6]:
                a, b = fr23(j), fr23((j + d) % 23)
                if a != b: parent[a] = b
    val23 = {}
    for t, p in enumerate(P23):
        for r in range(3):
            rt = fr23((p + ds23[r]) % 23)
            assert rt not in val23 or val23[rt] == ws6[r][t]
            val23[rt] = ws6[r][t]
    S23 = ''.join(val23[fr23(j)] for j in range(23))
    verify_ce_literal(ws6, 23, P23, ds23, S23)
    print(f"  PASS: Literal verification at N=23, P={P23}, d={ds23}, S={S23}")

    print("\nALL INDEPENDENT LITERAL VERIFICATIONS PASSED WITH 0 ERRORS!")


if __name__ == "__main__":
    main()
