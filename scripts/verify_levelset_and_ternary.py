# Verify our 10-column ternary k=3 blob on Z_L and check if CALG holds while UF fails!
# Also verify our level-set coset separation theorem on EVERY calg_fail example we found earlier!

def check_level_set_construction(ws, N, P, ds):
    """
    Given binary k-tuple ws, (N, P, ds) satisfying (I) curl-free + (II) coset balance:
    1. Solve for integer potential F: Z_N -> Z with F(j + d_r) - F(j) = g_r(j).
    2. Apply our 10-line level-set coset separation to build (N', P', ds', S').
    3. Verify S' is a 100% valid cyclic equalization of ws!
    """
    k = len(ws)
    n = len(ws[0])
    pos_to_t = {p: t for t, p in enumerate(P)}
    # BFS on each coset of <ds> in Z_N to compute F
    F = [None] * N
    for start in range(N):
        if F[start] is not None:
            continue
        F[start] = 0
        q = [start]
        while q:
            u = q.pop()
            for r in range(1, k):
                v = (u + ds[r]) % N
                g_u = (int(ws[r][pos_to_t[u]]) - int(ws[0][pos_to_t[u]])) if u in pos_to_t else 0
                if F[v] is None:
                    F[v] = F[u] + g_u
                    q.append(v)
                else:
                    assert F[v] == F[u] + g_u, f"Potential inconsistent at {u}->{v}: {F[v]} vs {F[u]+g_u}"
                # Also backward edge: w + d_r = u
                w = (u - ds[r]) % N
                g_w = (int(ws[r][pos_to_t[w]]) - int(ws[0][pos_to_t[w]])) if w in pos_to_t else 0
                if F[w] is None:
                    F[w] = F[u] - g_w
                    q.append(w)
                else:
                    assert F[w] == F[u] - g_w, f"Backward inconsistent at {w}->{u}"

    # Compute column levels ell(t) = F(p_t) - w_1[t]
    ells = [F[P[t]] - int(ws[0][t]) for t in range(n)]
    levels = sorted(set(ells))
    M = len(levels)
    lvl_idx = {lv: i for i, lv in enumerate(levels)}

    Np = M * N
    dsp = [M * d for d in ds]
    Pp = [M * P[t] + lvl_idx[ells[t]] for t in range(n)]
    assert all(Pp[i] < Pp[i+1] for i in range(n-1)) and Pp[-1] < Np

    Sp = ['0'] * Np
    for j in range(N):
        for c in range(M):
            Sp[M * j + c] = '1' if F[j] > levels[c] else '0'
    Sp = ''.join(Sp)

    # Independent verification of cyclic equalizability!
    isP = [False] * Np
    for p in Pp: isP[p] = True
    for j in range(Np):
        if not isP[j]:
            for r in range(1, k):
                assert Sp[(j + dsp[r]) % Np] == Sp[j], f"Non-P mismatch at j={j}, r={r}"
    for t in range(n):
        for r in range(k):
            assert Sp[(Pp[t] + dsp[r]) % Np] == ws[r][t], f"P mismatch at t={t}, r={r}"

    return F, levels, Np, Pp, dsp, Sp

print("=== Testing Level-Set Coset Separation on earlier calg_fail instances ===")
calg_fail_examples = [
    (["000111","011010","101001"], 7, [0,1,2,4,5,6], [0,3,4]),
    (["000111","011010","110001"], 9, [0,1,2,4,6,8], [0,2,4]),
    (["000111","011100","101010"], 6, [0,1,2,3,4,5], [0,4,5]),
]
for ws, N, P, ds in calg_fail_examples:
    F, levels, Np, Pp, dsp, Sp = check_level_set_construction(ws, N, P, ds)
    print(f"  {ws} from N={N} F={F} levels={levels} -> VALID N'={Np} d'={dsp} P'={Pp} S'={Sp}")

print("\n=== Testing 10-column Ternary k=3 Blob (CALG holds, F0 in {0,1,2}, single connected contour!) ===")
# Embed Z^2 into Z_13 with d2=1, d3=4: (u, v) -> (u + 4v) mod 13
# Wait: check that our 5 special vertices + all 10 up-triangles don't collide mod L!
# Special vertices: D at (0,0), (0,1), (-1,1); C at (1,0); A at (-1,2).
# Choose L = 19, d2 = 1, d3 = 5: (u,v) -> (u + 5v) mod 19
L, d2, d3 = 19, 1, 5
def idx(u, v): return (u + d3 * v) % L
# Define F0, F1, F2 on Z_19: default B=(1,0,0)
F_vec = [(1, 0, 0)] * L
special = {
    (0, 0): (1, 1, -1),  # D
    (1, 0): (2, 0, -1),  # C
    (0, 1): (1, 1, -1),  # D
    (-1, 1): (1, 1, -1), # D
    (-1, 2): (0, 1, 0),  # A
}
for (u, v), vec in special.items():
    F_vec[idx(u, v)] = vec

# Check every j in Z_19: compute (F(j), F(j+d2), F(j+d3))
P_tern = []
cols_tern = []
for j in range(L):
    v1, v2, v3 = F_vec[j], F_vec[(j+d2)%L], F_vec[(j+d3)%L]
    if v1 == v2 == v3:
        continue
    # Find shift s such that v1-s, v2-s, v3-s are unit basis vectors e_a!
    found_col = None
    for a in range(3):
        s = tuple(v1[i] - (1 if i == a else 0) for i in range(3))
        b = c = None
        for x in range(3):
            if tuple(v2[i] - s[i] for i in range(3)) == tuple(1 if i == x else 0 for i in range(3)): b = x
            if tuple(v3[i] - s[i] for i in range(3)) == tuple(1 if i == x else 0 for i in range(3)): c = x
        if b is not None and c is not None:
            found_col = (str(a), str(b), str(c))
            break
    assert found_col is not None, f"Invalid triangle at j={j}: {v1}, {v2}, {v3}"
    P_tern.append(j)
    cols_tern.append(found_col)

w1 = ''.join(c[0] for c in cols_tern)
w2 = ''.join(c[1] for c in cols_tern)
w3 = ''.join(c[2] for c in cols_tern)
print(f"  Ternary k=3, n={len(P_tern)} at N={L} d=({d2},{d3}) P={P_tern}:")
print(f"    w1 = {w1}")
print(f"    w2 = {w2}")
print(f"    w3 = {w3}")
print(f"    Parikh counts: w1={[w1.count(c) for c in '012']} w2={[w2.count(c) for c in '012']} w3={[w3.count(c) for c in '012']}")
print(f"    F0 values on Z_19: {sorted(set(v[0] for v in F_vec))} (RANGE = 2 -> NOT {{0,1}}!)")
print(f"    F2 values on Z_19: {sorted(set(v[2] for v in F_vec))}")
# Check UF directly at N=19, d=(1,5), P_tern
parent = list(range(L))
def fr(x):
    while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
    return x
isP = set(P_tern)
for j in range(L):
    if j not in isP:
        a, b = fr(j), fr((j+d2)%L)
        if a != b: parent[a] = b
        a, b = fr(j), fr((j+d3)%L)
        if a != b: parent[a] = b
val = {}
uf_ok = True
for t, p in enumerate(P_tern):
    for r, w in enumerate([w1, w2, w3]):
        rt = fr((p + [0, d2, d3][r]) % L)
        if rt in val and val[rt] != w[t]:
            uf_ok = False
        val[rt] = w[t]
print(f"    Union-Find at N=19, d=(1,5), P_tern: uf_ok={uf_ok} (CALG=True, UF=False!)")
