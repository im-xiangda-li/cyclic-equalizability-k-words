#!/usr/bin/env python3
"""
Exact rational RREF + Fourier-Motzkin certifier proving unbounded-N algebraic
impossibility for all 38 canonical reduced binary NO triples across n = 4, 5, 6, 7.
"""
from fractions import Fraction
from itertools import product
from pathlib import Path


def rref_rational(rows, num_vars):
    """Row-reduce augmented matrix [A | b] over Q (exact Fraction arithmetic)."""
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
    """Exact rational Fourier-Motzkin test for strict linear system sum(c_i x_i) > rhs."""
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
        if len(cur) > 2000:
            return None
    for coeffs, rhs in cur:
        if not (0 > rhs):
            return False
    return True


def get_terms(ws):
    n = len(ws[0])
    pos_terms, neg_terms = [], []
    for t in range(n):
        d23 = int(ws[2][t]) - int(ws[1][t])
        md13 = int(ws[0][t]) - int(ws[2][t])
        d12 = int(ws[1][t]) - int(ws[0][t])
        for sh, coeff in [(0, d23), (1, md13), (2, d12)]:
            if coeff == 1:
                pos_terms.append((t, sh))
            elif coeff == -1:
                neg_terms.append((t, sh))
    return pos_terms, neg_terms


def check_unbounded_alg(ws):
    """
    Certifies whether the Discrete Curl-Free identity
        D_{23}(x) - x^{-d2} D_{13}(x) + x^{-d3} D_{12}(x) == 0 (mod x^N - 1)
    admits ANY real/rational solution on T = R/Z with 0 = x_0 < x_1 < ... < x_{n-1} < 1
    and distinct a2, a3 in (0, 1).
    """
    n = len(ws[0])
    num_vars = n + 1
    pos_terms, neg_terms = get_terms(ws)
    assert len(pos_terms) == n and len(neg_terms) == n

    adj = [
        [j for j, (tj, shj) in enumerate(neg_terms) if ti != tj and shi != shj]
        for ti, shi in pos_terms
    ]

    matchings = []
    used = [False] * n
    cur_m = [0] * n

    def gen(i):
        if i == n:
            matchings.append(tuple(cur_m))
            return
        for j in adj[i]:
            if not used[j]:
                used[j] = True
                cur_m[i] = j
                gen(i + 1)
                used[j] = False

    gen(0)

    def term_vec(t, sh):
        v = [Fraction(0)] * num_vars
        if t > 0:
            v[t - 1] += 1
        if sh == 1:
            v[n - 1] -= 1
        elif sh == 2:
            v[n] -= 1
        return v

    base_ineqs = []
    v = [Fraction(0)] * num_vars; v[0] = Fraction(1); base_ineqs.append((v, Fraction(0)))
    for t in range(1, n - 1):
        v = [Fraction(0)] * num_vars; v[t] = Fraction(1); v[t - 1] = Fraction(-1)
        base_ineqs.append((v, Fraction(0)))
    v = [Fraction(0)] * num_vars; v[n - 2] = Fraction(-1); base_ineqs.append((v, Fraction(-1)))
    for idx in [n - 1, n]:
        v = [Fraction(0)] * num_vars; v[idx] = Fraction(1); base_ineqs.append((v, Fraction(0)))
        v = [Fraction(0)] * num_vars; v[idx] = Fraction(-1); base_ineqs.append((v, Fraction(-1)))

    def term_range(t, sh):
        lo = 0
        hi = 0 if t == 0 else 1
        if sh != 0:
            lo -= 1
        return lo, hi

    for m in matchings:
        m_opts, eq_lhs = [], []
        for i in range(n):
            j = m[i]
            ti, shi = pos_terms[i]
            tj, shj = neg_terms[j]
            vi, vj = term_vec(ti, shi), term_vec(tj, shj)
            eq_lhs.append([vi[k] - vj[k] for k in range(num_vars)])
            lo1, hi1 = term_range(ti, shi)
            lo2, hi2 = term_range(tj, shj)
            m_opts.append(list(range(lo1 - hi2 + 1, hi1 - lo2)))

        M = [eq_lhs[r] + [Fraction(1 if r == k else 0) for k in range(n)] for r in range(n)]
        rr = 0
        for c in range(num_vars):
            piv = None
            for i in range(rr, n):
                if M[i][c] != 0:
                    piv = i
                    break
            if piv is None:
                continue
            M[rr], M[piv] = M[piv], M[rr]
            inv = Fraction(1, 1) / M[rr][c]
            M[rr] = [val * inv for val in M[rr]]
            for i in range(n):
                if i != rr and M[i][c] != 0:
                    fac = M[i][c]
                    M[i] = [M[i][k] - fac * M[rr][k] for k in range(num_vars + n)]
            rr += 1
        deps = [M[i][num_vars:] for i in range(rr, n)]

        for m_vec in product(*m_opts):
            if any(sum(dep[k] * m_vec[k] for k in range(n)) != 0 for dep in deps):
                continue
            rows = [eq_lhs[i] + [Fraction(m_vec[i])] for i in range(n)]
            pivots, rrows, incons = rref_rational(rows, num_vars)
            if incons:
                continue
            free_cols = [c for c in range(num_vars) if c not in pivots]
            nf = len(free_cols)
            expr_c = [[Fraction(0)] * nf for _ in range(num_vars)]
            expr_0 = [Fraction(0)] * num_vars
            for fi, fc in enumerate(free_cols):
                expr_c[fc][fi] = Fraction(1)
            for row_idx, pc in enumerate(pivots):
                expr_0[pc] = rrows[row_idx][num_vars]
                for fi, fc in enumerate(free_cols):
                    expr_c[pc][fi] = -rrows[row_idx][fc]

            for sgn in [1, -1]:
                v_ord = [Fraction(0)] * num_vars
                v_ord[n] = Fraction(sgn)
                v_ord[n - 1] = Fraction(-sgn)
                sub_ineqs = []
                for coeffs, rhs in base_ineqs + [(v_ord, Fraction(0))]:
                    nc = [Fraction(0)] * nf
                    c0 = Fraction(0)
                    for k in range(num_vars):
                        if coeffs[k] != 0:
                            c0 += coeffs[k] * expr_0[k]
                            for fi in range(nf):
                                nc[fi] += coeffs[k] * expr_c[k][fi]
                    sub_ineqs.append((nc, rhs - c0))
                feas = fm_feasible_strict(sub_ineqs, nf)
                if feas is True or feas is None:
                    return True if feas else "UNKNOWN", len(matchings)
    return False, len(matchings)


def main():
    no_n4_to_n6 = [
        ("n=4 NO #1", ("0011", "0101", "1100")),
        ("n=5 NO #1", ("00011", "00101", "11000")),
        ("n=6 NO #1", ("000011", "011000", "100100")),
        ("n=6 NO #2", ("000111", "001011", "110100")),
        ("n=6 NO #3", ("000111", "001011", "111000")),
        ("n=6 NO #4", ("000111", "001101", "111000")),
        ("n=6 NO #5", ("000111", "010101", "111000")),
        ("n=6 NO #6", ("000111", "011001", "101010")),
        ("n=6 NO #7", ("000111", "011001", "110100")),
        ("n=6 NO #8", ("000111", "011010", "101100")),
        ("n=6 NO #9", ("001011", "001101", "110010")),
        ("n=6 NO #10", ("001011", "010101", "110100")),
        ("n=6 NO #11", ("001011", "011001", "100110")),
    ]
    data_path = Path(__file__).resolve().parent.parent / "data" / "n7_no_list.txt"
    no_n7 = [
        (f"n=7 NO #{idx + 1}", tuple(line.strip().split()))
        for idx, line in enumerate(data_path.read_text().splitlines())
        if line.strip()
    ]
    all_no = no_n4_to_n6 + no_n7
    assert len(all_no) == 38, f"Expected 38 NO triples, got {len(all_no)}"

    for label, ws in all_no:
        res, n_match = check_unbounded_alg(ws)
        assert res is False, f"Unexpected algebraic solution for {label} {ws}: {res}"
        print(f"  CERTIFIED NO (all N): {label:11s} {ws} (checked {n_match} matchings)")
    print(f"\nALL {len(all_no)} CANONICAL REDUCED BINARY NO TRIPLES (n=4..7) CERTIFIED FOR ALL UNBOUNDED N!")


if __name__ == "__main__":
    main()
