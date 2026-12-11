#!/usr/bin/env python3
"""
Standalone pure-Python standard-library verifier for Front D (Round 2):
  worklogs/looped-cut-obstructions-and-two-dipole-interfaces.md

Verifies all finite claims, exhaustive interface tables, explicit 3-manifold
witnesses (including exact HLT Todd-Coxeter triviality of pi_1 for every S^3
witness), constructive double-factorial Euler-matching injections, and N <= 8
census cross-checks with zero external dependencies.
"""
from collections import Counter, defaultdict, deque
from fractions import Fraction
import itertools
import json
import math
from pathlib import Path
import time

WORKLOGS_DIR = Path(__file__).resolve().parent

FACE_VERTS = (
    (1, 2, 3),  # face 0
    (0, 3, 2),  # face 1
    (0, 1, 3),  # face 2
    (0, 2, 1),  # face 3
)
EVEN_PERMS = ((0, 1, 2), (1, 2, 0), (2, 0, 1))
ODD_PERMS = ((0, 2, 1), (2, 1, 0), (1, 0, 2))
TET_EDGES = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
EDGE_INDEX = {}
for _i, (_a, _b) in enumerate(TET_EDGES):
    EDGE_INDEX[(_a, _b)] = (_i, 1)
    EDGE_INDEX[(_b, _a)] = (_i, -1)


def rank_int_small(rows):
    """Exact Q-rank of a small integer matrix using fraction-free cross-multiplication."""
    if not rows or not rows[0]:
        return 0
    A = [list(r) for r in rows]
    m, n = len(A), len(A[0])
    rk = 0
    for c in range(n):
        piv = None
        for i in range(rk, m):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        if piv != rk:
            A[rk], A[piv] = A[piv], A[rk]
        pv = A[rk][c]
        for i in range(m):
            if i != rk and A[i][c] != 0:
                fac = A[i][c]
                row_i = A[i]
                row_rk = A[rk]
                for j in range(c, n):
                    row_i[j] = row_i[j] * pv - fac * row_rk[j]
                g = 0
                for j in range(c, n):
                    if row_i[j]:
                        g = math.gcd(g, abs(row_i[j]))
                if g > 1:
                    for j in range(c, n):
                        row_i[j] //= g
        rk += 1
        if rk == m:
            break
    return rk


def free_reduce(w):
    st = []
    for x in w:
        if st and st[-1] == -x:
            st.pop()
        else:
            st.append(x)
    return tuple(st)


def snf_invariants(num_gens, rel_words):
    """Exact integer Smith Normal Form returning (betti_rank, sorted_torsion_factors_gt_1)."""
    if num_gens == 0:
        return 0, ()
    A = []
    for w in rel_words:
        row = [0] * num_gens
        for lit in w:
            if lit > 0:
                row[lit - 1] += 1
            else:
                row[-lit - 1] -= 1
        if any(row):
            A.append(row)
    if not A:
        return num_gens, ()
    m, n = len(A), num_gens
    k = 0
    while k < m and k < n:
        best = None
        for i in range(k, m):
            for j in range(k, n):
                v = abs(A[i][j])
                if v > 0 and (best is None or v < best[0]):
                    best = (v, i, j)
                    if v == 1:
                        break
            if best and best[0] == 1:
                break
        if best is None:
            break
        _, bi, bj = best
        A[k], A[bi] = A[bi], A[k]
        if bj != k:
            for i in range(m):
                A[i][k], A[i][bj] = A[i][bj], A[i][k]
        changed = True
        while changed:
            changed = False
            for i in range(k + 1, m):
                if A[i][k] != 0:
                    q = A[i][k] // A[k][k]
                    for j in range(k, n):
                        A[i][j] -= q * A[k][j]
                    if A[i][k] != 0:
                        A[k], A[i] = A[i], A[k]
                        changed = True
            for j in range(k + 1, n):
                if A[k][j] != 0:
                    q = A[k][j] // A[k][k]
                    for i in range(k, m):
                        A[i][j] -= q * A[i][k]
                    if A[k][j] != 0:
                        for i in range(m):
                            A[i][k], A[i][j] = A[i][j], A[i][k]
                        changed = True
            if not changed:
                piv = A[k][k]
                for i in range(k + 1, m):
                    for j in range(k + 1, n):
                        if A[i][j] % piv != 0:
                            for jj in range(k, n):
                                A[k][jj] += A[i][jj]
                            changed = True
                            break
                    if changed:
                        break
        if A[k][k] < 0:
            for j in range(k, n):
                A[k][j] = -A[k][j]
        k += 1
    diag = [abs(A[i][i]) for i in range(k) if A[i][i] != 0]
    rk = num_gens - len(diag)
    tors = tuple(sorted(d for d in diag if d > 1))
    return rk, tors


def todd_coxeter_is_trivial(ng, rels, max_cosets=2000):
    """
    Exact HLT Todd-Coxeter coset enumeration of H = {1} in G = <1..ng | rels>.
    Closing with 1 surviving coset and a verified closed permutation action
    certifies G == {1}.
    """
    if ng == 0:
        return True
    rels = [free_reduce(r) for r in rels if r]
    ncols = 2 * ng

    def col(lit):
        return 2 * (lit - 1) if lit > 0 else 2 * (-lit - 1) + 1

    def inv_col(c):
        return c ^ 1

    parent = [0]
    table = [[-1] * ncols]

    def rep(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def coincidence(a, b):
        q = deque([(a, b)])
        while q:
            x, y = q.popleft()
            rx, ry = rep(x), rep(y)
            if rx == ry:
                continue
            if rx > ry:
                rx, ry = ry, rx
            parent[ry] = rx
            for c in range(ncols):
                ny = table[ry][c]
                if ny != -1:
                    table[ry][c] = -1
                    nx = table[rx][c]
                    if nx != -1:
                        q.append((nx, ny))
                    else:
                        rny = rep(ny)
                        table[rx][c] = rny
                        table[rny][inv_col(c)] = rx

    def define(x, c):
        rx = rep(x)
        if table[rx][c] != -1:
            return rep(table[rx][c])
        if len(table) >= max_cosets:
            return -1
        nid = len(table)
        parent.append(nid)
        table.append([-1] * ncols)
        table[rx][c] = nid
        table[nid][inv_col(c)] = rx
        return nid

    def trace_relator(start_coset, word):
        i, j = 0, len(word) - 1
        f_cos, b_cos = rep(start_coset), rep(start_coset)
        while i <= j:
            cf = col(word[i])
            nf = table[f_cos][cf]
            if nf != -1:
                f_cos = rep(nf)
                i += 1
                continue
            cb = inv_col(col(word[j]))
            nb = table[b_cos][cb]
            if nb != -1:
                b_cos = rep(nb)
                j -= 1
                continue
            if i == j:
                table[f_cos][cf] = b_cos
                if table[b_cos][inv_col(cf)] != -1:
                    coincidence(table[b_cos][inv_col(cf)], f_cos)
                else:
                    table[b_cos][inv_col(cf)] = f_cos
                return True
            nf = define(f_cos, cf)
            if nf == -1:
                return False
            f_cos = nf
            i += 1
        if f_cos != b_cos:
            coincidence(f_cos, b_cos)
        return True

    cid = 0
    while cid < len(table):
        if rep(cid) == cid:
            for r in rels:
                if rep(cid) != cid:
                    break
                if not trace_relator(cid, r):
                    return False
            if rep(cid) == cid:
                for c in range(ncols):
                    if rep(cid) != cid:
                        break
                    if table[cid][c] == -1:
                        if define(cid, c) == -1:
                            return False
        cid += 1

    alive = [i for i in range(len(table)) if rep(i) == i]
    for a in alive:
        for c in range(ncols):
            b = rep(table[a][c])
            assert rep(table[b][inv_col(c)]) == a
        for r in rels:
            cur = a
            for lit in r:
                cur = rep(table[cur][col(lit)])
            assert cur == a
    return len(alive) == 1


def check_closed_3manifold(N, signs, gluings):
    """
    Verify that (N, signs, gluings) is a connected closed orientable 3-manifold
    Delta-complex triangulation (every gluing orientation-reversing, 2N pairings
    covering all 4N faces once, no folded 1-simplex, every 2D vertex link S^2).
    Returns (V, E, b1, tors, is_pi1_trivial) or None if invalid/disconnected.
    """
    if len(gluings) != 2 * N:
        return None
    used_faces = set()
    adj = defaultdict(list)
    for (ta, fa), (tb, fb), p in gluings:
        assert (ta, fa) != (tb, fb)
        assert (ta, fa) not in used_faces and (tb, fb) not in used_faces
        used_faces.add((ta, fa))
        used_faces.add((tb, fb))
        adj[ta].append(tb)
        adj[tb].append(ta)
        expected = EVEN_PERMS if signs[ta] != signs[tb] else ODD_PERMS
        if p not in expected:
            return None
    if len(used_faces) != 4 * N:
        return None

    vis = {0}
    st = [0]
    while st:
        u = st.pop()
        for v in adj[u]:
            if v not in vis:
                vis.add(v)
                st.append(v)
    if len(vis) != N:
        return None

    ufe = list(range(6 * N))
    esgn = [1] * (6 * N)

    def efind(x):
        s = 1
        while ufe[x] != x:
            s *= esgn[x]
            x = ufe[x]
        return x, s

    uft = list(range(4 * N))

    def tfind(x):
        while uft[x] != x:
            uft[x] = uft[uft[x]]
            x = uft[x]
        return x

    uflv = list(range(16 * N))

    def lvfind(x):
        while uflv[x] != x:
            uflv[x] = uflv[uflv[x]]
            x = uflv[x]
        return x

    for (ta, fa), (tb, fb), p in gluings:
        u_vs = FACE_VERTS[fa]
        v_img = tuple(FACE_VERTS[fb][p[k]] for k in range(3))
        for i1, i2 in ((0, 1), (1, 2), (2, 0)):
            eu, su = EDGE_INDEX[(u_vs[i1], u_vs[i2])]
            ev, sv = EDGE_INDEX[(v_img[i1], v_img[i2])]
            ru, sru = efind(6 * ta + eu)
            rv, srv = efind(6 * tb + ev)
            rel = su * sv * sru * srv
            if ru == rv:
                if rel != 1:
                    return None
            else:
                ufe[rv] = ru
                esgn[rv] = rel
        for k in range(3):
            tu, tv = 4 * ta + u_vs[k], 4 * tb + v_img[k]
            if tfind(tu) != tfind(tv):
                uft[tfind(tv)] = tfind(tu)
            for k2 in range(3):
                if k2 != k:
                    l1 = lvfind(4 * tu + u_vs[k2])
                    l2 = lvfind(4 * tv + v_img[k2])
                    if l1 != l2:
                        uflv[l2] = l1

    comps = defaultdict(list)
    for T in range(4 * N):
        comps[tfind(T)].append(T)
    for ts in comps.values():
        F = len(ts)
        E2 = (3 * F) // 2
        V2 = len({lvfind(4 * T + d) for T in ts for d in range(4) if d != (T & 3)})
        if V2 - E2 + F != 2:
            return None

    V = len(comps)
    eroots = sorted({efind(i)[0] for i in range(6 * N)})
    E = len(eroots)
    assert V - E + N == 0

    v_idx = {r: i for i, r in enumerate(sorted(comps.keys()))}
    edges_3d = [
        (
            v_idx[tfind(4 * (r // 6) + TET_EDGES[r % 6][0])],
            v_idx[tfind(4 * (r // 6) + TET_EDGES[r % 6][1])],
        )
        for r in eroots
    ]
    tc = list(range(V))
    tree = set()
    for ie, (vt, vh) in enumerate(edges_3d):
        if tc[vt] != tc[vh]:
            tree.add(ie)
            old = tc[vh]
            for vv in range(V):
                if tc[vv] == old:
                    tc[vv] = tc[vt]
    gmap = {}
    ng = 0
    for ie in range(E):
        if ie not in tree:
            ng += 1
            gmap[ie] = ng
    er2ie = {r: i for i, r in enumerate(eroots)}

    def tew(u, a, b):
        ei, si = EDGE_INDEX[(a, b)]
        r, sr = efind(6 * u + ei)
        ie = er2ie[r]
        if ie in tree:
            return ()
        g = gmap[ie]
        return (g if si * sr == 1 else -g,)

    rels = []
    for (ta, fa), _, _ in gluings:
        fv = FACE_VERTS[fa]
        w = free_reduce(tew(ta, fv[0], fv[1]) + tew(ta, fv[1], fv[2]) + tew(ta, fv[2], fv[0]))
        if w:
            rels.append(w)
    b1, tors = snf_invariants(ng, rels)
    triv_pi1 = (b1 == 0 and tors == () and todd_coxeter_is_trivial(ng, rels))
    return V, E, b1, tors, triv_pi1


def gen_matchings(items):
    if not items:
        yield ()
        return
    first = items[0]
    for k in range(1, len(items)):
        second = items[k]
        rest = items[1:k] + items[k + 1:]
        for sub in gen_matchings(rest):
            yield ((first, second),) + sub


def set_partitions(n):
    if n == 0:
        yield ()
        return
    for p in set_partitions(n - 1):
        for idx in range(len(p)):
            yield p[:idx] + (p[idx] + (n - 1,),) + p[idx + 1:]
        yield p + ((n - 1,),)


def verify_stage1_all_looped_4cut():
    print("[1/6] Verifying single-loop topology, G_5 (6,561 configs), & all-N 4-loop cut (155,925 pairs)...")

    # 1a. Verify single-loop 1-tet blocks (`ball`, `tw1`, `tw2`):
    for idx_p, p in enumerate(ODD_PERMS):
        ufe = list(range(6))
        esgn = [1] * 6

        def ef1(x):
            s = 1
            while ufe[x] != x:
                s *= esgn[x]
                x = ufe[x]
            return x, s

        uft = list(range(4))
        uflv = list(range(16))

        def tf1(x):
            while uft[x] != x:
                x = uft[x]
            return x

        def lvf1(x):
            while uflv[x] != x:
                x = uflv[x]
            return x

        u_vs = FACE_VERTS[2]
        v_img = tuple(FACE_VERTS[3][p[k]] for k in range(3))
        for i1, i2 in ((0, 1), (1, 2), (2, 0)):
            eu, su = EDGE_INDEX[(u_vs[i1], u_vs[i2])]
            ev, sv = EDGE_INDEX[(v_img[i1], v_img[i2])]
            ru, sru = ef1(eu)
            rv, srv = ef1(ev)
            if ru != rv:
                ufe[rv] = ru
                esgn[rv] = su * sv * sru * srv
            else:
                assert su * sv * sru * srv == 1
        for k in range(3):
            if tf1(u_vs[k]) != tf1(v_img[k]):
                uft[tf1(v_img[k])] = tf1(u_vs[k])
            for k2 in range(3):
                if k2 != k:
                    l1, l2 = lvf1(4 * u_vs[k] + u_vs[k2]), lvf1(4 * v_img[k] + v_img[k2])
                    if l1 != l2:
                        uflv[l2] = l1

        # Verify d_2(w, 0) + d_2(w, 1) == 0 in C_1(Delta_w; Z)
        c1_sum = [0] * 6
        c1_f1 = [0] * 6
        for f, sgn_f in ((0, 1), (1, 1)):
            fv = FACE_VERTS[f]
            for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                e, s = EDGE_INDEX[(fv[i1], fv[i2])]
                r, sr = ef1(e)
                c1_sum[r] += sgn_f * s * sr
                if f == 1:
                    c1_f1[r] += s * sr
        assert all(v == 0 for v in c1_sum)
        if idx_p == 0:  # ball p=(0,2,1)
            assert sum(1 for v in c1_f1 if v != 0) == 1
            assert len({tf1(c) for c in range(4)}) == 3
        else:  # twist p in {(2,1,0), (1,0,2)}
            assert sum(1 for v in c1_f1 if v != 0) == 3
            assert len({tf1(c) for c in range(4)}) == 1
            # Verify single hexagonal disk link with alternating f=0 and f=1 sides:
            bdry_f = {}
            adj_hex = defaultdict(list)
            for T in range(4):
                for f in (0, 1):
                    if f != T:
                        ds = [d for d in range(4) if d != T and d != f]
                        a, b = lvf1(4 * T + ds[0]), lvf1(4 * T + ds[1])
                        e_key = (min(a, b), max(a, b), f, T)
                        bdry_f[e_key] = f
                        adj_hex[a].append((b, e_key))
                        adj_hex[b].append((a, e_key))
            assert len(adj_hex) == 6 and all(len(v) == 2 for v in adj_hex.values())
            # Walk hexagon cycle and check f alternates 0,1,0,1,0,1:
            start_v = next(iter(adj_hex))
            cur_v = start_v
            prev_e = None
            seq_f = []
            for _ in range(6):
                nxt_v, nxt_e = next((nv, ne) for nv, ne in adj_hex[cur_v] if ne != prev_e)
                seq_f.append(bdry_f[nxt_e])
                cur_v, prev_e = nxt_v, nxt_e
            assert cur_v == start_v
            assert seq_f in ([0, 1, 0, 1, 0, 1], [1, 0, 1, 0, 1, 0])

    # 1b. Build all 10,395 uniform 24-ray exterior involutions tau_{X_A}:
    U_RAYS = [(j, c, d) for j in range(4) for c in (1, 2, 3) for d in (1, 2, 3) if c != d]
    U_IDX = {r: idx for idx, r in enumerate(U_RAYS)}
    U_OPP = tuple(U_IDX[(j, d, c)] for (j, c, d) in U_RAYS)
    U_SIDE = tuple(U_IDX[(j, c, next(x for x in (1, 2, 3) if x != c and x != d))] for (j, c, d) in U_RAYS)
    S0 = {(1, 2): 1, (2, 3): 1, (3, 1): 1, (2, 1): -1, (3, 2): -1, (1, 3): -1}
    U_SIGN = tuple(S0[(c, d)] for (_, c, d) in U_RAYS)

    UEDGES_4 = [(j, a, b) for j in range(4) for a in (1, 2, 3) for b in range(a + 1, 4)]
    u_taus = []
    for m in gen_matchings(UEDGES_4):
        tau = [0] * 24
        for (j1, a1, b1), (j2, a2, b2) in m:
            r1 = U_IDX[(j1, a1, b1)]
            r1o = U_OPP[r1]
            r2a = U_IDX[(j2, a2, b2)]
            r2b = U_OPP[r2a]
            m1, m1o = (r2a, r2b) if U_SIGN[r2a] == -U_SIGN[r1] else (r2b, r2a)
            tau[r1] = m1
            tau[m1] = r1
            tau[r1o] = m1o
            tau[m1o] = r1o
        u_taus.append(tuple(tau))
    assert len(u_taus) == 10395

    u_tau_circs = []
    u_tau_ray_pairs = []
    for tau in u_taus:
        seen = [False] * 24
        circs = []
        r2c = [0] * 24
        for i in range(24):
            if not seen[i]:
                cid = len(circs)
                comp = []
                st = [i]
                seen[i] = True
                while st:
                    x = st.pop()
                    comp.append(x)
                    r2c[x] = cid
                    for y in (tau[x], U_SIDE[x]):
                        if not seen[y]:
                            seen[y] = True
                            st.append(y)
                circs.append(tuple(comp))
        u_tau_circs.append((circs, tuple(r2c)))
        pairs_lv = []
        for r in range(24):
            r2 = tau[r]
            if r < r2:
                j1, c1, d1 = U_RAYS[r]
                j2, c2, d2 = U_RAYS[r2]
                pairs_lv.append((4 * (4 * j1 + c1) + d1, 4 * (4 * j2 + c2) + d2))
        u_tau_ray_pairs.append(tuple(pairs_lv))

    side_lvs4 = {}
    for j in range(4):
        for c in range(4):
            T = 4 * j + c
            for f in range(4):
                if f != c:
                    ds = [d for d in range(4) if d != c and d != f]
                    side_lvs4[(T, f)] = (4 * T + ds[0], 4 * T + ds[1])

    side_lvs5 = {}
    for u in range(5):
        for c in range(4):
            T = 4 * u + c
            for f in range(4):
                if f != c:
                    ds = [d for d in range(4) if d != c and d != f]
                    side_lvs5[(T, f)] = (4 * T + ds[0], 4 * T + ds[1])

    def precompute_W_layer(p_loops):
        base_ufe = list(range(24))
        base_esgn = [1] * 24

        def befind(x):
            s = 1
            while base_ufe[x] != x:
                s *= base_esgn[x]
                x = base_ufe[x]
            return x, s

        base_uft = list(range(16))

        def btfind(x):
            while base_uft[x] != x:
                base_uft[x] = base_uft[base_uft[x]]
                x = base_uft[x]
            return x

        base_uflv = list(range(64))

        def blvfind(x):
            while base_uflv[x] != x:
                base_uflv[x] = base_uflv[base_uflv[x]]
                x = base_uflv[x]
            return x

        for j in range(4):
            p = p_loops[j]
            u_vs = FACE_VERTS[2]
            v_img = tuple(FACE_VERTS[3][p[k]] for k in range(3))
            for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                eu, su = EDGE_INDEX[(u_vs[i1], u_vs[i2])]
                ev, sv = EDGE_INDEX[(v_img[i1], v_img[i2])]
                ru, sru = befind(6 * j + eu)
                rv, srv = befind(6 * j + ev)
                base_ufe[rv] = ru
                base_esgn[rv] = su * sv * sru * srv
            for k in range(3):
                tu, tv = 4 * j + u_vs[k], 4 * j + v_img[k]
                if btfind(tu) != btfind(tv):
                    base_uft[btfind(tv)] = btfind(tu)
                for k2 in range(3):
                    if k2 != k:
                        l1 = blvfind(4 * tu + u_vs[k2])
                        l2 = blvfind(4 * tv + v_img[k2])
                        if l1 != l2:
                            base_uflv[l2] = l1
        bt_roots = tuple(btfind(T) for T in range(16))
        blv_roots = [blvfind(i) for i in range(64)]
        return base_ufe, base_esgn, bt_roots, blv_roots

    def check_interface_partition(bt_roots, uflv_merged, r2c, part):
        nc = len(part)
        c_to_blk = [0] * (max(r2c) + 1)
        for bi, blk in enumerate(part):
            for cid in blk:
                c_to_blk[cid] = bi
        nX = nc
        uf_comp = list(range(nX + 16))

        def cfind(x):
            while uf_comp[x] != x:
                uf_comp[x] = uf_comp[uf_comp[x]]
                x = uf_comp[x]
            return x

        for T in range(16):
            rT = bt_roots[T]
            if cfind(nX + T) != cfind(nX + rT):
                uf_comp[cfind(nX + T)] = cfind(nX + rT)
        for j in range(4):
            for c in (1, 2, 3):
                d_any = 2 if c != 2 else 1
                xb = c_to_blk[r2c[U_IDX[(j, c, d_any)]]]
                if cfind(xb) != cfind(nX + 4 * j + c):
                    uf_comp[cfind(xb)] = cfind(nX + 4 * j + c)

        comp_xblocks = defaultdict(list)
        comp_wtris = defaultdict(list)
        for bi in range(nX):
            comp_xblocks[cfind(bi)].append(bi)
        for T in range(16):
            comp_wtris[cfind(nX + T)].append(T)

        for croot in set(list(comp_xblocks.keys()) + list(comp_wtris.keys())):
            xbs = comp_xblocks[croot]
            wts = comp_wtris[croot]
            chi_val = sum(2 - len(part[bi]) for bi in xbs) + len(wts)
            int_w_s = 0
            iface_s = 0
            outer_edges = []
            for T in wts:
                c = T & 3
                for f in range(4):
                    if f != c:
                        if f == 0:
                            iface_s += 1
                        elif f == 1:
                            l1, l2 = side_lvs4[(T, 1)]
                            outer_edges.append((uflv_merged[l1], uflv_merged[l2]))
                        else:
                            int_w_s += 1
            chi_val -= (int_w_s // 2) + iface_s + len(outer_edges)
            v_w = len({uflv_merged[4 * T + d] for T in wts for d in range(4) if d != (T & 3)})
            chi_val += v_w
            if not outer_edges:
                if chi_val != 2:
                    return False
            else:
                badj = defaultdict(list)
                for ib, (r1, r2) in enumerate(outer_edges):
                    badj[r1].append((r2, ib))
                    badj[r2].append((r1, ib))
                if any(len(inc) != 2 for inc in badj.values()):
                    return False
                sb = set()
                bc = 0
                for ib, (r1, r2) in enumerate(outer_edges):
                    if ib not in sb:
                        bc += 1
                        cv, ce = r1, ib
                        while ce not in sb:
                            sb.add(ce)
                            a, b = outer_edges[ce]
                            nv = b if cv == a else a
                            nx = [eid for _, eid in badj[nv] if eid != ce]
                            if not nx:
                                break
                            ce = nx[0]
                            cv = nv
                if chi_val != 2 - bc:
                    return False
        return True

    # 1c. Exhaustive 6,561 direct G_5 triangulation check + 1-for-1 filter cross-check:
    EXT5 = {(1, 1), (2, 1), (3, 1), (4, 1)}
    g5_valid = 0
    g5_by_twists = Counter()
    w_cache = {pl: precompute_W_layer(pl) for pl in itertools.product(ODD_PERMS, repeat=4)}

    for p_hubs in itertools.product(ODD_PERMS, repeat=4):
        w_to_u0 = {}
        u0_e = defaultdict(list)
        for j in range(4):
            ph = p_hubs[j]
            for k in range(3):
                w_to_u0[(j, FACE_VERTS[0][ph[k]])] = FACE_VERTS[j][k]
            for c in (1, 2, 3):
                for d in (1, 2, 3):
                    if c != d:
                        u0_e[(w_to_u0[(j, c)], w_to_u0[(j, d)])].append(U_IDX[(j, c, d)])
        tau = [0] * 24
        for rlist in u0_e.values():
            tau[rlist[0]] = rlist[1]
            tau[rlist[1]] = rlist[0]
        tau = tuple(tau)
        seen = [False] * 24
        circs = []
        r2c = [0] * 24
        for i in range(24):
            if not seen[i]:
                cid = len(circs)
                comp = []
                st = [i]
                seen[i] = True
                while st:
                    x = st.pop()
                    comp.append(x)
                    r2c[x] = cid
                    for y in (tau[x], U_SIDE[x]):
                        if not seen[y]:
                            seen[y] = True
                            st.append(y)
                circs.append(tuple(comp))
        part_g5 = tuple((i,) for i in range(len(circs)))
        pairs_lv = []
        for r in range(24):
            r2 = tau[r]
            if r < r2:
                j1, c1, d1 = U_RAYS[r]
                j2, c2, d2 = U_RAYS[r2]
                pairs_lv.append((4 * (4 * j1 + c1) + d1, 4 * (4 * j2 + c2) + d2))

        for p_loops in itertools.product(ODD_PERMS, repeat=4):
            # Direct 5-tet G_5 check:
            gluings = []
            for j in range(1, 5):
                gluings.append(((j, 2, j, 3), p_loops[j - 1]))
                gluings.append(((0, j - 1, j, 0), p_hubs[j - 1]))
            uf_e = list(range(30))
            esgn = [1] * 30

            def ef5(x):
                s = 1
                while uf_e[x] != x:
                    s *= esgn[x]
                    x = uf_e[x]
                return x, s

            uf_t = list(range(20))
            uf_lv = list(range(80))

            def tf5(x):
                while uf_t[x] != x:
                    uf_t[x] = uf_t[uf_t[x]]
                    x = uf_t[x]
                return x

            def lvf5(x):
                while uf_lv[x] != x:
                    uf_lv[x] = uf_lv[uf_lv[x]]
                    x = uf_lv[x]
                return x

            ok_direct = True
            for (u, fu, v, fv), p in gluings:
                u_vs = FACE_VERTS[fu]
                v_img = tuple(FACE_VERTS[fv][p[k]] for k in range(3))
                for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                    eu, su = EDGE_INDEX[(u_vs[i1], u_vs[i2])]
                    ev, sv = EDGE_INDEX[(v_img[i1], v_img[i2])]
                    ru, sru = ef5(6 * u + eu)
                    rv, srv = ef5(6 * v + ev)
                    rel = su * sv * sru * srv
                    if ru == rv:
                        if rel != 1:
                            ok_direct = False
                            break
                    else:
                        uf_e[rv] = ru
                        esgn[rv] = rel
                if not ok_direct:
                    break
                for k in range(3):
                    tu, tv = 4 * u + u_vs[k], 4 * v + v_img[k]
                    if tf5(tu) != tf5(tv):
                        uf_t[tf5(tv)] = tf5(tu)
                    for k2 in range(3):
                        if k2 != k:
                            l1, l2 = lvf5(4 * tu + u_vs[k2]), lvf5(4 * tv + v_img[k2])
                            if l1 != l2:
                                uf_lv[l2] = l1
            if ok_direct:
                comp_tris = defaultdict(list)
                for T in range(20):
                    comp_tris[tf5(T)].append(T)
                for tris in comp_tris.values():
                    fc = len(tris)
                    int_s = 0
                    bdry_edges = []
                    for T in tris:
                        u, c = T // 4, T & 3
                        for f in range(4):
                            if f != c:
                                if (u, f) in EXT5:
                                    l1, l2 = side_lvs5[(T, f)]
                                    bdry_edges.append((lvf5(l1), lvf5(l2)))
                                else:
                                    int_s += 1
                    ec = (int_s // 2) + len(bdry_edges)
                    vc = len({lvf5(4 * T + d) for T in tris for d in range(4) if d != (T & 3)})
                    chi_c = vc - ec + fc
                    if not bdry_edges:
                        if chi_c != 2:
                            ok_direct = False
                            break
                    else:
                        badj = defaultdict(list)
                        for ib, (r1, r2) in enumerate(bdry_edges):
                            badj[r1].append((r2, ib))
                            badj[r2].append((r1, ib))
                        if any(len(inc) != 2 for inc in badj.values()):
                            ok_direct = False
                            break
                        sb = set()
                        bc = 0
                        for ib, (r1, r2) in enumerate(bdry_edges):
                            if ib not in sb:
                                bc += 1
                                cv, ce = r1, ib
                                while ce not in sb:
                                    sb.add(ce)
                                    a, b = bdry_edges[ce]
                                    nv = b if cv == a else a
                                    nx = [eid for _, eid in badj[nv] if eid != ce]
                                    if not nx:
                                        break
                                    ce = nx[0]
                                    cv = nv
                        if chi_c != 2 - bc:
                            ok_direct = False
                            break

            # Abstract filter cross-check:
            _, _, bt_roots, blv_roots = w_cache[p_loops]
            uflv_m = blv_roots[:]

            def lvfm(x):
                while uflv_m[x] != x:
                    uflv_m[x] = uflv_m[uflv_m[x]]
                    x = uflv_m[x]
                return x

            for a, b in pairs_lv:
                ra, rb = lvfm(a), lvfm(b)
                if ra != rb:
                    uflv_m[rb] = ra
            uflv_flat = [lvfm(i) for i in range(64)]
            ok_abstract = check_interface_partition(bt_roots, uflv_flat, r2c, part_g5)
            assert ok_direct == ok_abstract

            if ok_direct:
                g5_valid += 1
                n_tw = sum(1 for p in p_loops if p != (0, 2, 1))
                g5_by_twists[n_tw] += 1
                eroots = sorted({ef5(i)[0] for i in range(30)})
                eid = {r: idx for idx, r in enumerate(eroots)}
                fv1 = FACE_VERTS[1]
                rows = []
                for j in range(1, 5):
                    row = [0] * len(eroots)
                    for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                        eu, su = EDGE_INDEX[(fv1[i1], fv1[i2])]
                        r, sr = ef5(6 * j + eu)
                        row[eid[r]] += su * sr
                    rows.append(row)
                assert rank_int_small(rows) == 2

    assert g5_valid == 585
    assert dict(g5_by_twists) == {0: 81, 1: 288, 2: 216}

    # 1d. Sweep all 15 S_4-reduced 4-loop tuples x 10,395 exterior involutions:
    unique_loop_tups = list(itertools.combinations_with_replacement(ODD_PERMS, 4))
    assert len(unique_loop_tups) == 15
    d2_total = 0
    d3_total = 0
    expected_d2_by_tw = {0: 10395, 1: 6237, 2: 3267, 3: 1485, 4: 675}
    fv1 = FACE_VERTS[1]
    fv1_edges = tuple(EDGE_INDEX[(fv1[i1], fv1[i2])] for i1, i2 in ((0, 1), (1, 2), (2, 0)))

    ray_edge_pairs = []
    for tau in u_taus:
        ep_list = []
        for r in range(24):
            r2 = tau[r]
            if r < r2:
                j1, c1, d1 = U_RAYS[r]
                j2, c2, d2 = U_RAYS[r2]
                e1, s1 = EDGE_INDEX[(c1, d1)]
                e2, s2 = EDGE_INDEX[(c2, d2)]
                ep_list.append((6 * j1 + e1, 6 * j2 + e2, s1 * s2))
        ray_edge_pairs.append(tuple(ep_list))

    # Cache set_partitions by nc (nc is even in 2..12):
    parts_by_nc = {nc: tuple(set_partitions(nc)) for nc in range(2, 14, 2)}

    for p_loops in unique_loop_tups:
        base_ufe, base_esgn, bt_roots, blv_roots = w_cache[p_loops]
        n_tw = sum(1 for p in p_loops if p != (0, 2, 1))
        d2_this = 0
        for t_idx in range(10395):
            ufe = base_ufe[:]
            esgn = base_esgn[:]
            folded = False
            for x0, y0, s12 in ray_edge_pairs[t_idx]:
                rx, sx = x0, 1
                while ufe[rx] != rx:
                    sx *= esgn[rx]
                    rx = ufe[rx]
                ry, sy = y0, 1
                while ufe[ry] != ry:
                    sy *= esgn[ry]
                    ry = ufe[ry]
                rel = s12 * sx * sy
                if rx == ry:
                    if rel != 1:
                        folded = True
                        break
                else:
                    ufe[ry] = rx
                    esgn[ry] = rel
            assert not folded

            # Build 4 x 24 sparse boundary matrix directly indexed by 0..23 roots:
            rows = []
            for j in range(4):
                row = [0] * 24
                base = 6 * j
                for eu, su in fv1_edges:
                    rx, sx = base + eu, 1
                    while ufe[rx] != rx:
                        sx *= esgn[rx]
                        rx = ufe[rx]
                    row[rx] += su * sx
                rows.append(row)
            d = rank_int_small(rows)
            if d == 2:
                d2_this += 1
                d2_total += 1
                continue
            assert d == 3
            d3_total += 1
            circs, r2c = u_tau_circs[t_idx]
            nc = len(circs)
            assert nc % 2 == 0
            uflv_m = blv_roots[:]
            for a, b in u_tau_ray_pairs[t_idx]:
                ra, rb = a, b
                while uflv_m[ra] != ra:
                    ra = uflv_m[ra]
                while uflv_m[rb] != rb:
                    rb = uflv_m[rb]
                if ra != rb:
                    uflv_m[rb] = ra
            for i in range(64):
                r = i
                while uflv_m[r] != r:
                    r = uflv_m[r]
                uflv_m[i] = r
            for part in parts_by_nc[nc]:
                assert not check_interface_partition(bt_roots, uflv_m, r2c, part)
        assert d2_this == expected_d2_by_tw[n_tw]

    assert d2_total == 41985 and d3_total == 113940

    # 1e. Also verify all-`ball` k=6 path-matching bound d_0 <= k/2 = 3 across 300 deterministic involutions:
    k6 = 6
    uedges_6 = [(j, a, b) for j in range(k6) for a in (1, 2, 3) for b in range(a + 1, 4)]
    # Generate 300 deterministic orientation-reversing matchings on 18 boundary edges:
    for shift in range(1, 301):
        perm_e = [(i * 7 + shift) % 18 for i in range(18)]
        # Make into 9 disjoint pairs by sorting key:
        order = sorted(range(18), key=lambda i: ((i * 11 + shift * 3) % 18, i))
        ufe6 = list(range(36))
        esgn6 = [1] * 36
        for j in range(k6):
            p = (0, 2, 1)
            u_vs = FACE_VERTS[2]
            v_img = tuple(FACE_VERTS[3][p[k]] for k in range(3))
            for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                eu, su = EDGE_INDEX[(u_vs[i1], u_vs[i2])]
                ev, sv = EDGE_INDEX[(v_img[i1], v_img[i2])]
                rx, sx = 6 * j + eu, 1
                while ufe6[rx] != rx:
                    sx *= esgn6[rx]
                    rx = ufe6[rx]
                ry, sy = 6 * j + ev, 1
                while ufe6[ry] != ry:
                    sy *= esgn6[ry]
                    ry = ufe6[ry]
                if rx != ry:
                    ufe6[ry] = rx
                    esgn6[ry] = su * sv * sx * sy
        for idx_p in range(0, 18, 2):
            j1, a1, b1 = uedges_6[order[idx_p]]
            j2, a2, b2 = uedges_6[order[idx_p + 1]]
            c2, d2 = (a2, b2) if S0[(a2, b2)] == -S0[(a1, b1)] else (b2, a2)
            e1, s1 = EDGE_INDEX[(a1, b1)]
            e2, s2 = EDGE_INDEX[(c2, d2)]
            rx, sx = 6 * j1 + e1, 1
            while ufe6[rx] != rx:
                sx *= esgn6[rx]
                rx = ufe6[rx]
            ry, sy = 6 * j2 + e2, 1
            while ufe6[ry] != ry:
                sy *= esgn6[ry]
                ry = ufe6[ry]
            if rx != ry:
                ufe6[ry] = rx
                esgn6[ry] = s1 * s2 * sx * sy
        rows6 = []
        for j in range(k6):
            row = [0] * 36
            for eu, su in fv1_edges:
                rx, sx = 6 * j + eu, 1
                while ufe6[rx] != rx:
                    sx *= esgn6[rx]
                    rx = ufe6[rx]
                row[rx] += su * sx
            rows6.append(row)
        assert rank_int_small(rows6) <= k6 // 2

    print("      OK: G_5 6,561/6,561 matched (585 valid, all d_0=2); 155,925 pairs -> 41,985 d_0=2 & 0/113,940 valid d_0=3.")


def double_fact(k):
    res = 1
    for x in range(k, 0, -2):
        res *= x
    return res


def detect_all_looped_cut(N, fm, min_k=4):
    """Detect whether connected quartic multigraph fm admits an all-looped k-cut (k >= min_k)."""
    has_loop = [any(fm[4 * u + f] // 4 == u for f in range(4)) for u in range(N)]
    non_loop = [u for u in range(N) if not has_loop[u]]
    if len(non_loop) < 2:
        return None
    clean_adj = {u: [] for u in non_loop}
    for u in non_loop:
        for f in range(4):
            v = fm[4 * u + f] // 4
            if not has_loop[v] and v != u:
                clean_adj[u].append(v)
    comps = []
    seen = set()
    for u in non_loop:
        if u not in seen:
            c = []
            st = [u]
            seen.add(u)
            while st:
                x = st.pop()
                c.append(x)
                for y in clean_adj[x]:
                    if y not in seen:
                        seen.add(y)
                        st.append(y)
            comps.append(tuple(c))
    if len(comps) < 2:
        return None
    chains = []
    used_lv = set()
    for u in non_loop:
        for f in range(4):
            m = fm[4 * u + f]
            if has_loop[m // 4] and (m // 4) not in used_lv:
                cvs = []
                cur_in = m
                while has_loop[cur_in // 4]:
                    w = cur_in // 4
                    cvs.append(w)
                    exits = [4 * w + fw for fw in range(4) if (4 * w + fw) != cur_in and fm[4 * w + fw] // 4 != w]
                    if len(exits) != 1:
                        return None  # double self-loop at N=1
                    cur_in = fm[exits[0]]
                v_end = cur_in // 4
                used_lv.update(cvs)
                chains.append((u, v_end, tuple(cvs)))

    def is_conn(vset):
        s0 = next(iter(vset))
        vis = {s0}
        st = [s0]
        while st:
            x = st.pop()
            for f in range(4):
                nb = fm[4 * x + f] // 4
                if nb in vset and nb not in vis:
                    vis.add(nb)
                    st.append(nb)
        return len(vis) == len(vset)

    mc = len(comps)
    for r in range(1, mc // 2 + 1):
        for sub in itertools.combinations(range(mc), r):
            SA = {u for ci in sub for u in comps[ci]}
            SB = set(non_loop) - SA
            VA, VB = set(SA), set(SB)
            cross = []
            for u, v, cvs in chains:
                if u in SA and v in SA:
                    VA.update(cvs)
                elif u in SB and v in SB:
                    VB.update(cvs)
                else:
                    cross.append(cvs)
            if len(cross) >= min_k and is_conn(VA) and is_conn(VB):
                return len(cross)
    return None


def canon_multigraph(N, fm):
    loops = [0] * N
    adj = [[0] * N for _ in range(N)]
    for h in range(4 * N):
        m = fm[h]
        if h < m:
            u, v = h // 4, m // 4
            if u == v:
                loops[u] += 1
            else:
                adj[u][v] += 1
                adj[v][u] += 1
    sigs = [(loops[u], tuple(sorted(adj[u]))) for u in range(N)]
    groups = defaultdict(list)
    for u, s in enumerate(sigs):
        groups[s].append(u)
    keys = sorted(groups.keys())

    def gen_orders(idx):
        if idx == len(keys):
            yield ()
            return
        for p in itertools.permutations(groups[keys[idx]]):
            for rest in gen_orders(idx + 1):
                yield p + rest

    best = None
    for perm in gen_orders(0):
        cl = tuple(loops[u] for u in perm)
        ca = tuple(tuple(adj[u][v] for v in perm) for u in perm)
        cand = (cl, ca)
        if best is None or cand > best:
            best = cand
    return best


def verify_stage2_double_factorial_and_census():
    print("[2/6] Verifying Corollary 1.4 double-factorial injection & complete N <= 8 census (2,136 pairings)...")

    def formula_M0(N):
        m = N - 4
        ans = (2 * m - 3) * double_fact(2 * m - 3)
        for a in range(1, m - 1):
            ans -= double_fact(2 * a - 1) * double_fact(2 * m - 3 - 2 * a)
        return ans

    def iota_N(N, mate0):
        L0 = 2 * (N - 4)
        j0 = mate0[0]
        assert 2 <= j0 <= L0 - 2

        def phi(x):
            if x == 0:
                return 0
            if 1 <= x <= j0 - 1:
                return x + 2
            if x == j0:
                return j0 + 4
            return x + 6

        L = 2 * N
        mate = [-1] * L
        for x in range(L0):
            mate[phi(x)] = phi(mate0[x])
        for a, b in ((1, 2), (j0 + 2, j0 + 3), (j0 + 5, j0 + 6), (L - 2, L - 1)):
            assert mate[a] == -1 and mate[b] == -1
            mate[a] = b
            mate[b] = a
        return tuple(mate)

    def pi_N(N, mate):
        L = 2 * N
        j0 = mate[0] - 4
        L0 = 2 * (N - 4)
        assert 2 <= j0 <= L0 - 2
        for a, b in ((1, 2), (j0 + 2, j0 + 3), (j0 + 5, j0 + 6), (L - 2, L - 1)):
            assert mate[a] == b and mate[b] == a

        def phi(x):
            if x == 0:
                return 0
            if 1 <= x <= j0 - 1:
                return x + 2
            if x == j0:
                return j0 + 4
            return x + 6

        inv = {phi(x): x for x in range(L0)}
        return tuple(inv[mate[phi(x)]] for x in range(L0))

    def matching_to_fm(N, mate):
        L = 2 * N
        pos_to_tet = [None] * L
        seen = [False] * L
        tid = 0
        for i in range(L):
            if not seen[i]:
                j = mate[i]
                seen[i] = seen[j] = True
                pos_to_tet[i] = (tid, 0)
                pos_to_tet[j] = (tid, 2)
                tid += 1
        fm = [0] * (4 * N)
        for pos in range(L):
            t1, o1 = pos_to_tet[pos]
            t2, o2 = pos_to_tet[(pos + 1) % L]
            h1, h2 = 4 * t1 + o1 + 1, 4 * t2 + o2
            fm[h1] = h2
            fm[h2] = h1
        return tuple(fm)

    expected_M0 = {6: 1, 7: 8, 8: 69, 9: 696}
    for N, exp_val in expected_M0.items():
        assert formula_M0(N) == exp_val
        assert exp_val >= (N - 5) * double_fact(2 * N - 11)
        L0 = 2 * (N - 4)
        m0_list = []
        for pairs in gen_matchings(list(range(L0))):
            mate0 = [0] * L0
            for a, b in pairs:
                mate0[a] = b
                mate0[b] = a
            j0 = mate0[0]
            if 2 <= j0 <= L0 - 2 and any(mate0[x] > j0 for x in range(1, j0)):
                m0_list.append(tuple(mate0))
        assert len(m0_list) == exp_val
        imgs = set()
        for tau0 in m0_list:
            tau = iota_N(N, tau0)
            assert pi_N(N, tau) == tau0
            imgs.add(tau)
            fm = matching_to_fm(N, tau)
            assert detect_all_looped_cut(N, fm, min_k=4) == 4
        assert len(imgs) == exp_val

    # Load N <= 8 census files and verify accountability & 0 false positives:
    d17 = json.loads((WORKLOGS_DIR / "exact-euler-sphere-probabilities-n1-7.json").read_text())
    n8_p = json.loads((WORKLOGS_DIR / "euler-matching-support-n8-pairings.json").read_text())["pairings"]
    n8_ck = {
        r["pairing"]: r
        for r in (
            json.loads(line)
            for line in (WORKLOGS_DIR / "euler-matching-support-n8-checkpoints.jsonl").read_text().splitlines()
        )
    }
    neg_hom = {
        (r["N"], r["pairing"]): r
        for r in (
            json.loads(line)
            for line in (WORKLOGS_DIR / "sphere-negative-homology-n6-8-checkpoints.jsonl").read_text().splitlines()
        )
    }

    counts_by_n = Counter(r["N"] for r in d17["pairings"])
    assert [counts_by_n[n] for n in range(1, 8)] == [1, 2, 4, 10, 28, 97, 359]
    assert sum(counts_by_n.values()) == 501 and len(n8_p) == 1635

    all_records = []
    for r in d17["pairings"]:
        N, pid, fm = r["N"], r["pairing"], r["face_mates"]
        has_s3 = r["sphere_all"] > 0
        has_qhs = True if has_s3 else any(h["free_rank"] == 0 for h in neg_hom[(N, pid)]["homology_histogram"])
        all_records.append((N, pid, fm, has_s3, has_qhs))
    for r in n8_p:
        N, pid, fm = 8, r["pairing"], r["face_mates"]
        has_s3 = bool(n8_ck[pid]["witness_isosig"])
        has_qhs = True if has_s3 else any(h["free_rank"] == 0 for h in neg_hom[(N, pid)]["homology_histogram"])
        all_records.append((N, pid, fm, has_s3, has_qhs))
    assert len(all_records) == 2136

    qhs_pos_cnt = 0
    false_pos_4cut = 0
    s3_pos_2cut = 0
    qhs_neg_4cut_by_n = defaultdict(list)
    qhs_neg_all_by_n = defaultdict(list)

    for N, pid, fm, has_s3, has_qhs in all_records:
        c4 = detect_all_looped_cut(N, fm, min_k=4)
        c2 = detect_all_looped_cut(N, fm, min_k=2)
        if has_qhs:
            qhs_pos_cnt += 1
            if c4 is not None:
                false_pos_4cut += 1
        else:
            qhs_neg_all_by_n[N].append(pid)
            if c4 is not None:
                qhs_neg_4cut_by_n[N].append(pid)
        if has_s3 and c2 == 2 and c4 is None:
            s3_pos_2cut += 1

    assert qhs_pos_cnt == 2120
    assert false_pos_4cut == 0
    assert s3_pos_2cut == 87
    assert qhs_neg_all_by_n[6] == [75] and qhs_neg_4cut_by_n[6] == [75]
    assert sorted(qhs_neg_all_by_n[7]) == [182, 288] and sorted(qhs_neg_4cut_by_n[7]) == [182, 288]
    assert len(qhs_neg_all_by_n[8]) == 13
    assert sorted(qhs_neg_4cut_by_n[8]) == [264, 654, 798, 818, 1083, 1160, 1274, 1310, 1346, 1357]

    # Verify 1370 contracts via proper 3-dipole (6,7) to D_{6,75}, and 114 & 1383 cross-smooth via loop-free 2-dipole to D_{6,75}:
    sig_6_75 = canon_multigraph(6, neg_hom[(6, 75)]["face_mates"])
    fm_1370 = neg_hom[(8, 1370)]["face_mates"]
    assert sum(1 for f in range(4) if fm_1370[4 * 6 + f] // 4 == 7) == 3
    e6 = next(4 * 6 + f for f in range(4) if fm_1370[4 * 6 + f] // 4 != 7)
    e7 = next(4 * 7 + f for f in range(4) if fm_1370[4 * 7 + f] // 4 != 6)
    fm_1370_red = list(fm_1370[:24])
    m6, m7 = fm_1370[e6], fm_1370[e7]
    fm_1370_red[m6], fm_1370_red[m7] = m7, m6
    assert canon_multigraph(6, fm_1370_red) == sig_6_75

    for pid_rem, (u_d, v_d) in ((114, (1, 2)), (1383, (5, 7))):
        fm_r = neg_hom[(8, pid_rem)]["face_mates"]
        assert all(fm_r[4 * w + f] // 4 != w for w in (u_d, v_d) for f in range(4))
        assert sum(1 for f in range(4) if fm_r[4 * u_d + f] // 4 == v_d) == 2
        eu = [4 * u_d + f for f in range(4) if fm_r[4 * u_d + f] // 4 != v_d]
        ev = [4 * v_d + f for f in range(4) if fm_r[4 * v_d + f] // 4 != u_d]
        kept = [w for w in range(8) if w not in (u_d, v_d)]
        remap = {w: i for i, w in enumerate(kept)}
        hit_75 = False
        for pairs_uv in (((eu[0], ev[0]), (eu[1], ev[1])), ((eu[0], ev[1]), (eu[1], ev[0]))):
            br = {a: b for a, b in pairs_uv}
            br.update({b: a for a, b in pairs_uv})
            fm6 = [0] * 24
            for w in kept:
                for f in range(4):
                    cur = fm_r[4 * w + f]
                    while cur in br:
                        cur = fm_r[br[cur]]
                    fm6[4 * remap[w] + f] = 4 * remap[cur // 4] + (cur % 4)
            if canon_multigraph(6, fm6) == sig_6_75:
                hit_75 = True
        assert hit_75

    print("      OK: |M_0(N-4)| = 1, 8, 69, 696 inverted; 0/2,120 false positives; 13/16 direct (14/16 + 2 via 2-dipole).")
    return all_records, neg_hom


def verify_stage3_two_cut_nonmonotonicity(all_records, neg_hom):
    print("[3/6] Verifying Proposition 1.5 (63 two-triangle 2-cut interfaces & N=8 pairing 580 S^3 healing)...")

    # 3a. 63 valid genus-0 two-triangle exterior interfaces at eps_1 = -1 (45 self-closable, 18 self-folded):
    RAYS2 = [(u, c, d) for u in (0, 1) for c in (1, 2, 3) for d in (1, 2, 3) if c != d]
    RIDX2 = {r: i for i, r in enumerate(RAYS2)}
    OPP2 = tuple(RIDX2[(u, d, c)] for (u, c, d) in RAYS2)
    SIDE2 = tuple(RIDX2[(u, c, next(x for x in (1, 2, 3) if x != c and x != d))] for (u, c, d) in RAYS2)
    S0 = {(1, 2): 1, (2, 3): 1, (3, 1): 1, (2, 1): -1, (3, 2): -1, (1, 3): -1}
    RSGN2 = tuple((1 if u == 0 else -1) * S0[(c, d)] for (u, c, d) in RAYS2)

    UEDGES2 = [(u, a, b) for u in (0, 1) for a in (1, 2, 3) for b in range(a + 1, 4)]
    taus2 = []
    for m in gen_matchings(UEDGES2):
        tau = [0] * 12
        for (u1, a1, b1), (u2, a2, b2) in m:
            r1 = RIDX2[(u1, a1, b1)]
            r1o = OPP2[r1]
            r2a = RIDX2[(u2, a2, b2)]
            r2b = OPP2[r2a]
            m1, m1o = (r2a, r2b) if RSGN2[r2a] == -RSGN2[r1] else (r2b, r2a)
            tau[r1] = m1
            tau[m1] = r1
            tau[r1o] = m1o
            tau[m1o] = r1o
        taus2.append(tuple(tau))
    assert len(taus2) == 15

    # Build 3 orientation-reversing direct self-closures (0,0) <-> (1,0) via q in EVEN_PERMS:
    self_closures = []
    for q in EVEN_PERMS:
        fv = (1, 2, 3)
        mp = {fv[k]: fv[q[k]] for k in range(3)}
        tc = [0] * 12
        sid = [0] * 12
        eid = 0
        for c in fv:
            for d in fv:
                if c != d:
                    r0 = RIDX2[(0, c, d)]
                    r1 = RIDX2[(1, mp[c], mp[d])]
                    tc[r0] = r1
                    tc[r1] = r0
                    sid[r0] = eid
                    sid[r1] = eid
            eid += 1
        assert eid == 3
        self_closures.append((tuple(tc), tuple(sid)))

    total_63 = 0
    closable_45 = 0
    failed_18 = 0
    for tau in taus2:
        seen = [False] * 12
        circs = []
        r2c = [0] * 12
        for i in range(12):
            if not seen[i]:
                cid = len(circs)
                comp = []
                st = [i]
                seen[i] = True
                while st:
                    x = st.pop()
                    comp.append(x)
                    r2c[x] = cid
                    for y in (tau[x], SIDE2[x]):
                        if not seen[y]:
                            seen[y] = True
                            st.append(y)
                circs.append(tuple(comp))
        nc = len(circs)
        for part in set_partitions(nc):
            total_63 += 1
            nX = len(part)
            c_to_blk = [0] * nc
            for bi, blk in enumerate(part):
                for cid in blk:
                    c_to_blk[cid] = bi
            ok_any = False
            folds_here = 0
            bad_chis_here = 0
            for tc, sid in self_closures:
                s2 = [False] * 12
                r2v = [0] * 12
                nv = 0
                for i in range(12):
                    if not s2[i]:
                        st = [i]
                        s2[i] = True
                        while st:
                            x = st.pop()
                            r2v[x] = nv
                            for y in (tau[x], tc[x]):
                                if not s2[y]:
                                    s2[y] = True
                                    st.append(y)
                        nv += 1
                if any(r2v[i] == r2v[OPP2[i]] for i in range(12)):
                    folds_here += 1
                    continue
                uf = list(range(nX + nv + 3))

                def fnd(x):
                    while uf[x] != x:
                        uf[x] = uf[uf[x]]
                        x = uf[x]
                    return x

                for r in range(12):
                    vx = c_to_blk[r2c[r]]
                    vv = nX + r2v[r]
                    ve = nX + nv + sid[r]
                    if fnd(vx) != fnd(vv):
                        uf[fnd(vx)] = fnd(vv)
                    if fnd(ve) != fnd(vv):
                        uf[fnd(ve)] = fnd(vv)
                cm = defaultdict(int)
                for xi in range(nX):
                    cm[fnd(xi)] += 2 - len(part[xi])
                for vi in range(nv):
                    cm[fnd(nX + vi)] += 1
                for ei in range(3):
                    cm[fnd(nX + nv + ei)] -= 1
                if all(v == 2 for v in cm.values()):
                    ok_any = True
                    break
                if any(v in (0, -2) for v in cm.values()):
                    bad_chis_here += 1
            if ok_any:
                closable_45 += 1
            else:
                assert folds_here == 0 and bad_chis_here == 3
                failed_18 += 1
    assert (total_63, closable_45, failed_18) == (63, 45, 18)

    # 3b. Verify N=8 pairing 580 splices D_{6,75} across a 2-edge cut yet heals into S^3:
    fm_580 = next(fm for N, pid, fm, _, _ in all_records if N == 8 and pid == 580)
    VA = (2, 3, 4, 5, 6, 7)
    cross_h = [4 * u + f for u in VA for f in range(4) if (fm_580[4 * u + f] // 4) not in VA]
    assert len(cross_h) == 2
    remap = {u: i for i, u in enumerate(VA)}
    fm_A = [0] * 24
    for u in VA:
        for f in range(4):
            h = 4 * u + f
            m = fm_580[h]
            if (m // 4) in VA:
                fm_A[4 * remap[u] + f] = 4 * remap[m // 4] + (m % 4)
            else:
                other = cross_h[1] if h == cross_h[0] else cross_h[0]
                fm_A[4 * remap[u] + f] = 4 * remap[other // 4] + (other % 4)
    assert canon_multigraph(6, fm_A) == canon_multigraph(6, neg_hom[(6, 75)]["face_mates"])

    gls_580 = [
        ((0, 0), (0, 1), (0, 2, 1)), ((0, 2), (1, 0), (0, 2, 1)),
        ((1, 1), (1, 2), (0, 2, 1)), ((0, 3), (2, 0), (1, 0, 2)),
        ((1, 3), (2, 1), (0, 2, 1)), ((2, 2), (3, 0), (0, 2, 1)),
        ((2, 3), (4, 0), (0, 2, 1)), ((3, 1), (5, 0), (0, 2, 1)),
        ((4, 1), (5, 1), (0, 2, 1)), ((5, 2), (5, 3), (0, 2, 1)),
        ((3, 2), (6, 0), (0, 2, 1)), ((4, 2), (6, 1), (2, 1, 0)),
        ((6, 2), (6, 3), (0, 2, 1)), ((3, 3), (7, 0), (0, 2, 1)),
        ((4, 3), (7, 1), (2, 1, 0)), ((7, 2), (7, 3), (0, 2, 1)),
    ]
    for (u, fu), (v, fv), _ in gls_580:
        assert fm_580[4 * u + fu] == 4 * v + fv
    res_580 = check_closed_3manifold(8, [1] * 8, gls_580)
    assert res_580 == (2, 10, 0, (), True)

    print("      OK: 63 two-triangle interfaces -> 45 closable / 18 link-obstructed (chi in {0,-2}, 0 folds); N=8 pairing 580 heals D_{6,75} into S^3.")


def verify_stage4_two_dipole_orbits_and_interfaces():
    print("[4/6] Verifying Theorem 2 (18 proper 2-dipole blocks -> 4 orbits, 3,622 interfaces, Orbit I Q-pushouts)...")

    # 4a. Check all 18 coherently oriented 2-dipole blocks (eps_0 = +1, eps_1 in {+1, -1}) and order-16 gauge orbits:
    # Represent a block by its 8-corner, 12-local-edge face pairings on (0,2)<->(1,2) and (0,3)<->(1,3):
    all_18 = []
    for eps1 in (-1, 1):
        perms = EVEN_PERMS if eps1 == -1 else ODD_PERMS
        for p2 in perms:
            for p3 in perms:
                all_18.append((eps1, p2, p3))
    assert len(all_18) == 18

    # Order-16 dipole gauge action generated by:
    # - tau_01_u0: swap corners 0 <-> 1 on Delta_0 (flips eps_0; re-normalize by flipping both signs!)
    # - tau_01_u1: swap corners 0 <-> 1 on Delta_1 (flips eps_1!)
    # - tau_23_both: swap corners 2 <-> 3 on BOTH Delta_0 and Delta_1 (swaps face 2 <-> face 3, flips both signs -> preserved!)
    # - swap_u: swap Delta_0 <-> Delta_1 (and re-normalize eps_0 = +1 if eps_1 == -1)
    def apply_corner_perm_block(eps1, p2, p3, pi0, pi1, swap_tets):
        # Build explicit corner-map dictionary for faces 2 and 3:
        fmaps = {}
        for f, p in ((2, p2), (3, p3)):
            fv = FACE_VERTS[f]
            fmaps[f] = {fv[k]: fv[p[k]] for k in range(3)}
        # Under new corners c'_0 = pi0[c_0], c'_1 = pi1[c_1]:
        inv0 = {pi0[c]: c for c in range(4)}
        inv1 = {pi1[c]: c for c in range(4)}
        sgn0 = 1 if sum(1 for a in range(4) for b in range(a + 1, 4) if pi0[a] > pi0[b]) % 2 == 0 else -1
        sgn1 = 1 if sum(1 for a in range(4) for b in range(a + 1, 4) if pi1[a] > pi1[b]) % 2 == 0 else -1
        new_eps0, new_eps1 = sgn0 * 1, sgn1 * eps1
        new_p = {}
        for f_new in (2, 3):
            # Old face on tet 0 missing inv0[f_new] is face f_old = inv0[f_new]:
            f_old = inv0[f_new]
            assert f_old in (2, 3) and inv1[f_new] == f_old
            mp_old = fmaps[f_old]
            fv_new = FACE_VERTS[f_new]
            if not swap_tets:
                mp_new = {c0p: pi1[mp_old[inv0[c0p]]] for c0p in fv_new}
            else:
                inv_mp_old = {v: k for k, v in mp_old.items()}
                mp_new = {c1p: pi0[inv_mp_old[inv1[c1p]]] for c1p in fv_new}
            new_p[f_new] = tuple(fv_new.index(mp_new[fv_new[k]]) for k in range(3))
        if swap_tets:
            new_eps0, new_eps1 = new_eps1, new_eps0
        if new_eps0 == -1:
            new_eps1 = -new_eps1
        return (new_eps1, new_p[2], new_p[3])

    gauge_elems = []
    for p0 in ((0, 1, 2, 3), (1, 0, 2, 3)):
        for p1 in ((0, 1, 2, 3), (1, 0, 2, 3)):
            for p23 in ((0, 1, 2, 3), (0, 1, 3, 2)):
                q0 = tuple(p23[p0[i]] for i in range(4))
                q1 = tuple(p23[p1[i]] for i in range(4))
                for sw in (False, True):
                    gauge_elems.append((q0, q1, sw))
    assert len(gauge_elems) == 16

    orbits_18 = []
    seen_18 = set()
    for blk in all_18:
        if blk not in seen_18:
            orb = {apply_corner_perm_block(*blk, *g) for g in gauge_elems}
            orbits_18.append(orb)
            seen_18.update(orb)
    assert len(orbits_18) == 4 and sorted(len(o) for o in orbits_18) == [2, 4, 4, 8]

    ORBIT_REPS = [
        ("Orbit I", (-1, (0, 1, 2), (0, 1, 2)), 2, 4, 7, (1, 1, 1, 1), 1, 2),
        ("Orbit II", (-1, (0, 1, 2), (1, 2, 0)), 8, 2, 6, (1, 1), 0, 0),
        ("Orbit III", (-1, (1, 2, 0), (1, 2, 0)), 4, 2, 6, (1, 1), 0, 0),
        ("Orbit IV", (-1, (1, 2, 0), (2, 0, 1)), 4, 3, 6, (1, 0, 1), 1, 1),
    ]
    for _, rep, expected_sz, _, _, _, _, _ in ORBIT_REPS:
        matched_orb = [o for o in orbits_18 if rep in o]
        assert len(matched_orb) == 1 and len(matched_orb[0]) == expected_sz

    # 4b. Build 24-ray exterior coordinates & verify all 18 blocks have 0 folded edges and genus-0 links:
    EXT_FACES = ((0, 0), (0, 1), (1, 0), (1, 1))
    RAYS = [(u, f, c, d) for u, f in EXT_FACES for c in FACE_VERTS[f] for d in FACE_VERTS[f] if c != d]
    RAY_IDX = {r: idx for idx, r in enumerate(RAYS)}
    OPP = tuple(RAY_IDX[(u, f, d, c)] for (u, f, c, d) in RAYS)
    SIDE = tuple(RAY_IDX[(u, f, c, next(x for x in FACE_VERTS[f] if x != c and x != d))] for (u, f, c, d) in RAYS)

    def ray_sign_minus1(idx):
        u, f, c, d = RAYS[idx]
        fv = FACE_VERTS[f]
        s0 = 1 if (fv.index(d) - fv.index(c)) % 3 == 1 else -1
        return (1 if u == 0 else -1) * s0

    RSIGN = tuple(ray_sign_minus1(i) for i in range(24))

    def analyze_B2_minus1(p2, p3):
        vp = list(range(8))
        ep = list(range(12))
        es = [1] * 12

        def vf(x):
            while vp[x] != x:
                x = vp[x]
            return x

        def ef(x):
            s = 1
            while ep[x] != x:
                s *= es[x]
                x = ep[x]
            return x, s

        lparent = {}
        tparent = {}

        def lf(x):
            while lparent.setdefault(x, x) != x:
                lparent[x] = lparent[lparent[x]]
                x = lparent[x]
            return x

        def tf(x):
            while tparent.setdefault(x, x) != x:
                tparent[x] = tparent[tparent[x]]
                x = tparent[x]
            return x

        for u in (0, 1):
            for c in range(4):
                tf((u, c))
                for d in range(4):
                    if d != c:
                        lf((u, c, d))

        for f, p in ((2, p2), (3, p3)):
            fv = FACE_VERTS[f]
            mp = [fv[p[k]] for k in range(3)]
            for k in range(3):
                if vf(fv[k]) != vf(4 + mp[k]):
                    vp[vf(4 + mp[k])] = vf(fv[k])
                if tf((0, fv[k])) != tf((1, mp[k])):
                    tparent[tf((1, mp[k]))] = tf((0, fv[k]))
                for k2 in range(3):
                    if k2 != k:
                        r1, r2 = lf((0, fv[k], fv[k2])), lf((1, mp[k], mp[k2]))
                        if r1 != r2:
                            lparent[r1] = r2
            for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                e0, s0 = EDGE_INDEX[(fv[i1], fv[i2])]
                e1, s1 = EDGE_INDEX[(mp[i1], mp[i2])]
                r0, sr0 = ef(e0)
                r1, sr1 = ef(6 + e1)
                if r0 != r1:
                    ep[r1] = r0
                    es[r1] = s0 * s1 * sr0 * sr1
                else:
                    assert sr0 * sr1 == s0 * s1

        vroots = {vf(i) for i in range(8)}
        eroots = {ef(i)[0] for i in range(12)}
        bdry_eroots = {
            ef(6 * u + EDGE_INDEX[(FACE_VERTS[f][i1], FACE_VERTS[f][i2])][0])[0]
            for u, f in EXT_FACES
            for i1, i2 in ((0, 1), (1, 2), (2, 0))
        }
        chi_B2 = len(vroots) - len(eroots) + 4
        chi_dB2 = len(vroots) - len(bdry_eroots) + 4

        by_lv = defaultdict(list)
        for idx, (u, f, c, d) in enumerate(RAYS):
            by_lv[lf((u, c, d))].append(idx)
        assert len(by_lv) == 12 and all(len(v) == 2 for v in by_lv.values())
        tau_B = [0] * 24
        for a, b in by_lv.values():
            tau_B[a] = b
            tau_B[b] = a
        comp_roots = sorted({tf((u, c)) for u in (0, 1) for c in range(4)})
        r_idx_map = {r: k for k, r in enumerate(comp_roots)}
        r2b = tuple(r_idx_map[tf((RAYS[i][0], RAYS[i][2]))] for i in range(24))
        # Verify every component of L(B_2) has genus 0 (V2 - E2 + F2 == 2 - b):
        comp_tris = defaultdict(list)
        for u in (0, 1):
            for c in range(4):
                comp_tris[r_idx_map[tf((u, c))]].append((u, c))
        seen = set()
        b_counts = [0] * len(comp_roots)
        for i in range(24):
            if i not in seen:
                b_counts[r2b[i]] += 1
                st = [i]
                seen.add(i)
                while st:
                    x = st.pop()
                    for y in (tau_B[x], SIDE[x]):
                        if y not in seen:
                            seen.add(y)
                            st.append(y)
        for ci, tris in comp_tris.items():
            F2 = len(tris)
            int_s2 = sum(1 for u, c in tris for f in (2, 3) if f != c)
            bd_s2 = sum(1 for u, c in tris for f in (0, 1) if f != c)
            V2 = len({lf((u, c, d)) for u, c in tris for d in range(4) if d != c})
            assert V2 - (int_s2 // 2 + bd_s2) + F2 == 2 - b_counts[ci]
        chi_B = tuple(2 - b for b in b_counts)
        return len(vroots), len(eroots), chi_B, chi_B2, chi_dB2, tuple(tau_B), r2b

    orbit_data = []
    for name, (_, p2, p3), _, exp_V, exp_E, exp_chiB, exp_chi3, exp_chid in ORBIT_REPS:
        nV, nE, chi_B, chi3, chid, tau_B, r2b = analyze_B2_minus1(p2, p3)
        assert (nV, nE, tuple(sorted(chi_B)), chi3, chid) == (
            exp_V, exp_E, tuple(sorted(exp_chiB)), exp_chi3, exp_chid
        )
        orbit_data.append((name, p2, p3, tau_B, r2b, chi_B))

    # 4c. Sweep all 10,395 exterior involutions x 4 orbits -> 3,622 valid interfaces:
    UEDGES = [(u, f, a, b) for u, f in EXT_FACES for a in sorted(FACE_VERTS[f]) for b in sorted(FACE_VERTS[f]) if a < b]
    all_taus = []
    for m in gen_matchings(UEDGES):
        tau = [0] * 24
        for (u1, f1, a1, b1), (u2, f2, a2, b2) in m:
            r1 = RAY_IDX[(u1, f1, a1, b1)]
            r1o = OPP[r1]
            r2a = RAY_IDX[(u2, f2, a2, b2)]
            r2b = OPP[r2a]
            m1, m1o = (r2a, r2b) if RSIGN[r2a] == -RSIGN[r1] else (r2b, r2a)
            tau[r1] = m1
            tau[m1] = r1
            tau[r1o] = m1o
            tau[m1o] = r1o
        all_taus.append(tuple(tau))
    assert len(all_taus) == 10395

    tau_circs = []
    for tau in all_taus:
        seen = [False] * 24
        circs = []
        r2c = [0] * 24
        for i in range(24):
            if not seen[i]:
                cid = len(circs)
                comp = []
                st = [i]
                seen[i] = True
                while st:
                    x = st.pop()
                    comp.append(x)
                    r2c[x] = cid
                    for y in (tau[x], SIDE[x]):
                        if not seen[y]:
                            seen[y] = True
                            st.append(y)
                circs.append(tuple(comp))
        tau_circs.append((circs, tuple(r2c)))

    cross_smoothings = []
    for mode in ("x1", "x2"):
        f1_0 = 0 if mode == "x1" else 1
        f1_1 = 1 if mode == "x1" else 0
        for q0 in EVEN_PERMS:
            for q1 in EVEN_PERMS:
                tau_c = [0] * 24
                side_id = [0] * 24
                eid = 0
                for f0, f1, q in ((0, f1_0, q0), (1, f1_1, q1)):
                    fv0, fv1 = FACE_VERTS[f0], FACE_VERTS[f1]
                    mp = {fv0[k]: fv1[q[k]] for k in range(3)}
                    for c in fv0:
                        for d in fv0:
                            if c != d:
                                r0 = RAY_IDX[(0, f0, c, d)]
                                r1 = RAY_IDX[(1, f1, mp[c], mp[d])]
                                tau_c[r0] = r1
                                tau_c[r1] = r0
                                side_id[r0] = eid
                                side_id[r1] = eid
                        eid += 1
                assert eid == 6 and all(RSIGN[tau_c[i]] == -RSIGN[i] for i in range(24))
                cross_smoothings.append((mode, q0, q1, tuple(tau_c), tuple(side_id)))
    assert len(cross_smoothings) == 18

    def check_orbit1_Q_epimorphism(tau_X, ray_to_c, part, tau_c0):
        """Verify H_1(X_univ U B_2; Q) ->> H_1(X_univ / sigma_pillow; Q) preserving all 24 [L_r]."""
        nX = len(part)
        c_to_blk = [0] * (max(ray_to_c) + 1)
        for bi, blk in enumerate(part):
            for cid in blk:
                c_to_blk[cid] = bi
        # K_full (Orbit I: p2=p3=(0,1,2)):
        NV = 1 + nX + 8
        vp = list(range(NV))

        def vf(x):
            while vp[x] != x:
                vp[x] = vp[vp[x]]
                x = vp[x]
            return x

        for r_idx, (u, f, c, _) in enumerate(RAYS):
            if vf(1 + c_to_blk[ray_to_c[r_idx]]) != vf(1 + nX + 4 * u + c):
                vp[vf(1 + nX + 4 * u + c)] = vf(1 + c_to_blk[ray_to_c[r_idx]])
        for c in range(4):
            if vf(1 + nX + c) != vf(1 + nX + 4 + c):
                vp[vf(1 + nX + 4 + c)] = vf(1 + nX + c)

        ep = list(range(12))
        es = [1] * 12

        def ef(x):
            s = 1
            while ep[x] != x:
                s *= es[x]
                x = ep[x]
            return x, s

        def eu(a, b, rel):
            ra, sa = ef(a)
            rb, sb = ef(b)
            if ra != rb:
                ep[rb] = ra
                es[rb] = rel * sa * sb

        for r in range(24):
            r2 = tau_X[r]
            if r < r2:
                u1, _, c1, d1 = RAYS[r]
                u2, _, c2, d2 = RAYS[r2]
                e1, s1 = EDGE_INDEX[(c1, d1)]
                e2, s2 = EDGE_INDEX[(c2, d2)]
                eu(6 * u1 + e1, 6 * u2 + e2, s1 * s2)
        for f in (2, 3):
            fv = FACE_VERTS[f]
            for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                ei, _ = EDGE_INDEX[(fv[i1], fv[i2])]
                eu(ei, 6 + ei, 1)

        edges_f = [(vf(0), vf(1 + bi)) for bi in range(nX)]
        er_to_eid = {}
        for x in range(12):
            rx, _ = ef(x)
            if rx not in er_to_eid:
                u = rx // 6
                a, b = TET_EDGES[rx % 6]
                er_to_eid[rx] = len(edges_f)
                edges_f.append((vf(1 + nX + 4 * u + a), vf(1 + nX + 4 * u + b)))
        vroots_f = sorted({vf(z) for z in range(NV)})
        tc = {v: v for v in vroots_f}
        tree_f = set()
        for eid, (vt, vh) in enumerate(edges_f):
            if tc[vt] != tc[vh]:
                tree_f.add(eid)
                old = tc[vh]
                for vv in vroots_f:
                    if tc[vv] == old:
                        tc[vv] = tc[vt]
        g_f = {}
        ng_f = 0
        for eid in range(len(edges_f)):
            if eid not in tree_f:
                ng_f += 1
                g_f[eid] = ng_f

        def ew_f(eid, sgn=1):
            if eid in tree_f:
                return ()
            g = g_f[eid]
            return (g if sgn == 1 else -g,)

        def tew_f(u, a, b):
            ei, si = EDGE_INDEX[(a, b)]
            rx, sx = ef(6 * u + ei)
            return ew_f(er_to_eid[rx], si * sx)

        rels_f = [
            free_reduce(tew_f(u, FACE_VERTS[f][0], FACE_VERTS[f][1])
                        + tew_f(u, FACE_VERTS[f][1], FACE_VERTS[f][2])
                        + tew_f(u, FACE_VERTS[f][2], FACE_VERTS[f][0]))
            for u, f in ((0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1))
        ]
        L_f = [
            free_reduce(ew_f(c_to_blk[ray_to_c[ri]], 1) + tew_f(u, c, d) + ew_f(c_to_blk[ray_to_c[OPP[ri]]], -1))
            for ri, (u, _, c, d) in enumerate(RAYS)
        ]

        # K_sm (sigma_pillow):
        vps = list(range(1 + nX))

        def vfs(x):
            while vps[x] != x:
                vps[x] = vps[vps[x]]
                x = vps[x]
            return x

        for r in range(24):
            b1, b2 = 1 + c_to_blk[ray_to_c[r]], 1 + c_to_blk[ray_to_c[tau_c0[r]]]
            if vfs(b1) != vfs(b2):
                vps[vfs(b2)] = vfs(b1)
        rp = list(range(24))

        def rf(x):
            while rp[x] != x:
                rp[x] = rp[rp[x]]
                x = rp[x]
            return x

        for r in range(24):
            for y in (tau_X[r], tau_c0[r]):
                if rf(r) != rf(y):
                    rp[rf(y)] = rf(r)
        edges_s = [(vfs(0), vfs(1 + bi)) for bi in range(nX)]
        r2sme = {}
        for r in range(24):
            rr, ro = rf(r), rf(OPP[r])
            if rr not in r2sme:
                eid = len(edges_s)
                edges_s.append((vfs(1 + c_to_blk[ray_to_c[r]]), vfs(1 + c_to_blk[ray_to_c[OPP[r]]])))
                r2sme[rr] = (eid, 1)
                r2sme[ro] = (eid, -1)
        vroots_s = sorted({vfs(z) for z in range(1 + nX)})
        tcs = {v: v for v in vroots_s}
        tree_s = set()
        for eid, (vt, vh) in enumerate(edges_s):
            if tcs[vt] != tcs[vh]:
                tree_s.add(eid)
                old = tcs[vh]
                for vv in vroots_s:
                    if tcs[vv] == old:
                        tcs[vv] = tcs[vt]
        g_s = {}
        ng_s = 0
        for eid in range(len(edges_s)):
            if eid not in tree_s:
                ng_s += 1
                g_s[eid] = ng_s

        def ew_s(eid, sgn=1):
            if eid in tree_s:
                return ()
            g = g_s[eid]
            return (g if sgn == 1 else -g,)

        def rw_s(ri):
            eid, sgn = r2sme[rf(ri)]
            return ew_s(eid, sgn)

        rels_s = [
            free_reduce(
                rw_s(RAY_IDX[(0, f, FACE_VERTS[f][0], FACE_VERTS[f][1])])
                + rw_s(RAY_IDX[(0, f, FACE_VERTS[f][1], FACE_VERTS[f][2])])
                + rw_s(RAY_IDX[(0, f, FACE_VERTS[f][2], FACE_VERTS[f][0])])
            )
            for f in (0, 1)
        ]
        L_s = [
            free_reduce(ew_s(c_to_blk[ray_to_c[ri]], 1) + rw_s(ri) + ew_s(c_to_blk[ray_to_c[OPP[ri]]], -1))
            for ri in range(24)
        ]

        def w2v(w, n):
            v = [0] * n
            for lit in w:
                if lit > 0:
                    v[lit - 1] += 1
                else:
                    v[-lit - 1] -= 1
            return v

        W_rows = [[Fraction(x) for x in w2v(r, ng_s)] for r in rels_s if r]
        piv_cols = []
        rk = 0
        for c in range(ng_s):
            piv = next((i for i in range(rk, len(W_rows)) if W_rows[i][c] != 0), None)
            if piv is None:
                continue
            W_rows[rk], W_rows[piv] = W_rows[piv], W_rows[rk]
            pv = W_rows[rk][c]
            for j in range(c, ng_s):
                W_rows[rk][j] /= pv
            for i in range(len(W_rows)):
                if i != rk and W_rows[i][c] != 0:
                    fac = W_rows[i][c]
                    for j in range(c, ng_s):
                        W_rows[i][j] -= fac * W_rows[rk][j]
            piv_cols.append(c)
            rk += 1
        free_cols = [c for c in range(ng_s) if c not in piv_cols]
        dim_sm = len(free_cols)

        def proj(vec):
            v = [Fraction(x) for x in vec]
            for ri, pc in enumerate(piv_cols):
                if v[pc] != 0:
                    fac = v[pc]
                    for j in range(ng_s):
                        v[j] -= fac * W_rows[ri][j]
            return [v[c] for c in free_cols]

        AB = []
        L_s_proj = []
        for r in rels_f:
            AB.append([Fraction(x) for x in w2v(r, ng_f)] + [Fraction(0)] * dim_sm)
        for ri in range(24):
            bp = proj(w2v(L_s[ri], ng_s))
            L_s_proj.append(bp)
            AB.append([Fraction(x) for x in w2v(L_f[ri], ng_f)] + bp)
        rk_A = 0
        m = len(AB)
        for c in range(ng_f):
            piv = next((i for i in range(rk_A, m) if AB[i][c] != 0), None)
            if piv is None:
                continue
            AB[rk_A], AB[piv] = AB[piv], AB[rk_A]
            pv = AB[rk_A][c]
            for j in range(c, ng_f + dim_sm):
                AB[rk_A][j] /= pv
            for i in range(m):
                if i != rk_A and AB[i][c] != 0:
                    fac = AB[i][c]
                    for j in range(c, ng_f + dim_sm):
                        AB[i][j] -= fac * AB[rk_A][j]
            rk_A += 1
        for i in range(rk_A, m):
            if any(AB[i][ng_f + j] != 0 for j in range(dim_sm)):
                return False, -1
        # Compute rank of L_s_proj:
        A_im = [r[:] for r in L_s_proj]
        rk_im = 0
        for c in range(dim_sm):
            piv = next((i for i in range(rk_im, len(A_im)) if A_im[i][c] != 0), None)
            if piv is None:
                continue
            A_im[rk_im], A_im[piv] = A_im[piv], A_im[rk_im]
            pv = A_im[rk_im][c]
            for j in range(c, dim_sm):
                A_im[rk_im][j] /= pv
            for i in range(len(A_im)):
                if i != rk_im and A_im[i][c] != 0:
                    fac = A_im[i][c]
                    for j in range(c, dim_sm):
                        A_im[i][j] -= fac * A_im[rk_im][j]
            rk_im += 1
        dv = len(vroots_s) - len(vroots_f)
        de = len(edges_f) - len(edges_s)
        assert dv in (0, 1, 2) and dv + de == 2
        r_g0_pos = RAY_IDX[(0, 0, 2, 3)]
        r_g0_neg = RAY_IDX[(0, 0, 3, 2)]
        r_g1_pos = RAY_IDX[(0, 1, 2, 3)]
        erel = 1 if rf(r_g0_pos) == rf(r_g1_pos) else (-1 if rf(r_g0_neg) == rf(r_g1_pos) else 0)
        assert (dv, erel) in ((0, 1), (1, -1), (2, 0))
        # Track the transverse bigon's two directed 2->3 edges before flattening.
        edge23, _ = EDGE_INDEX[(2, 3)]
        alpha0, orientation0 = ef(edge23)
        alpha1, orientation1 = ef(6 + edge23)
        original_relation = orientation0 * orientation1 if alpha0 == alpha1 else 0
        assert (dv, original_relation) in ((0, 0), (1, -1), (2, 1))
        return (rk_im + (ng_f - rk_A) >= dim_sm), dv

    parts_cache = {nc: tuple(set_partitions(nc)) for nc in range(2, 14, 2)}
    expected_ifaces = {
        "Orbit I": (2528, 2528, 0),
        "Orbit II": (266, 266, 0),
        "Orbit III": (282, 282, 0),
        "Orbit IV": (546, 512, 34),
    }
    o1_dv_counts = [0, 0, 0]

    for name, p2, p3, tau_B, r2b, chi_B in orbit_data:
        valid_ifaces = 0
        closable = 0
        failures = 0
        for t_idx, tau_X in enumerate(all_taus):
            seen = [False] * 24
            r2vo = [0] * 24
            n_vorb = 0
            for i in range(24):
                if not seen[i]:
                    st = [i]
                    seen[i] = True
                    while st:
                        x = st.pop()
                        r2vo[x] = n_vorb
                        for y in (tau_B[x], tau_X[x]):
                            if not seen[y]:
                                seen[y] = True
                                st.append(y)
                    n_vorb += 1
            if any(r2vo[i] == r2vo[OPP[i]] for i in range(24)):
                continue
            circs, ray_to_c = tau_circs[t_idx]
            nc = len(circs)
            if (sum(chi_B) - nc + n_vorb) % 2 != 0 or sum(chi_B) + nc + n_vorb - 12 < 2:
                continue
            for part in parts_cache[nc]:
                nX = len(part)
                if sum(chi_B) + 2 * nX - nc + n_vorb - 12 < 2:
                    continue
                c_to_blk = [0] * nc
                for bi, blk in enumerate(part):
                    for cid in blk:
                        c_to_blk[cid] = bi
                nB = len(chi_B)
                uf = list(range(nB + nX + n_vorb))

                def find(x):
                    while uf[x] != x:
                        uf[x] = uf[uf[x]]
                        x = uf[x]
                    return x

                for r in range(24):
                    vb = r2b[r]
                    vx = nB + c_to_blk[ray_to_c[r]]
                    vv = nB + nX + r2vo[r]
                    if find(vb) != find(vv):
                        uf[find(vb)] = find(vv)
                    if find(vx) != find(vv):
                        uf[find(vx)] = find(vv)
                chi_map = defaultdict(int)
                for bi in range(nB):
                    chi_map[find(bi)] += chi_B[bi]
                for xi in range(nX):
                    chi_map[find(nB + xi)] += 2 - len(part[xi])
                for vi in range(n_vorb):
                    chi_map[find(nB + nX + vi)] += 1
                seen_s = [False] * 24
                for r in range(24):
                    if not seen_s[r]:
                        seen_s[r] = True
                        seen_s[SIDE[r]] = True
                        chi_map[find(r2b[r])] -= 1
                if not all(v == 2 for v in chi_map.values()):
                    continue

                valid_ifaces += 1
                sms_to_try = (cross_smoothings[0],) if name == "Orbit I" else cross_smoothings
                found_sm = False
                for mode, q0, q1, tau_c, side_id in sms_to_try:
                    s2 = [False] * 24
                    r2v = [0] * 24
                    nv2 = 0
                    for i in range(24):
                        if not s2[i]:
                            st = [i]
                            s2[i] = True
                            while st:
                                x = st.pop()
                                r2v[x] = nv2
                                for y in (tau_X[x], tau_c[x]):
                                    if not s2[y]:
                                        s2[y] = True
                                        st.append(y)
                            nv2 += 1
                    if any(r2v[i] == r2v[OPP[i]] for i in range(24)):
                        continue
                    if 2 * nX - nc + nv2 - 6 < 2:
                        continue
                    uf2 = list(range(nX + nv2 + 6))

                    def find2(x):
                        while uf2[x] != x:
                            uf2[x] = uf2[uf2[x]]
                            x = uf2[x]
                        return x

                    for r in range(24):
                        vx = c_to_blk[ray_to_c[r]]
                        vv = nX + r2v[r]
                        ve = nX + nv2 + side_id[r]
                        if find2(vx) != find2(vv):
                            uf2[find2(vx)] = find2(vv)
                        if find2(ve) != find2(vv):
                            uf2[find2(ve)] = find2(vv)
                    cm2 = defaultdict(int)
                    for xi in range(nX):
                        cm2[find2(xi)] += 2 - len(part[xi])
                    for vi in range(nv2):
                        cm2[find2(nX + vi)] += 1
                    for ei in range(6):
                        cm2[find2(nX + nv2 + ei)] -= 1
                    if all(v == 2 for v in cm2.values()):
                        found_sm = True
                        break
                if found_sm:
                    closable += 1
                    if name == "Orbit I":
                        q_ok, dv = check_orbit1_Q_epimorphism(tau_X, ray_to_c, part, cross_smoothings[0][3])
                        assert q_ok
                        o1_dv_counts[dv] += 1
                else:
                    failures += 1
        assert (valid_ifaces, closable, failures) == expected_ifaces[name]

    assert tuple(o1_dv_counts) == (1783, 109, 636)
    print("      OK: 18 blocks -> Orbits 2+8+4+4; 3,622 interfaces -> 2528/2528 (1783+109+636), 266/266, 282/282, 512/546 (34 fails).")


def verify_stage5_dehn_surgery_and_looped_2dipole_witnesses(all_records, neg_hom):
    print("[5/6] Verifying explicit S^3 smoothing counterexamples (Orbits II-IV) & looped 2-dipoles...")

    def evaluate_witness_and_smoothings(nX, signs_X, int_X, ext_map, p2, p3):
        d0, d1 = nX, nX + 1
        signs_all = list(signs_X) + [1, -1]
        gl_full = list(int_X) + [((d0, 2), (d1, 2), p2), ((d0, 3), (d1, 3), p3)]
        for (u, f), (tx, fx, p) in ext_map.items():
            du = d0 if u == 0 else d1
            gl_full.append(((du, f), (tx, fx), p))
        res_full = check_closed_3manifold(nX + 2, signs_all, gl_full)
        assert res_full is not None and res_full[4] is True  # certified pi_1 == {1}!

        sm_valid = []
        for mode in ("x1", "x2"):
            f1_0 = 0 if mode == "x1" else 1
            f1_1 = 1 if mode == "x1" else 0
            for q0 in EVEN_PERMS:
                for q1 in EVEN_PERMS:
                    gl_sm = list(int_X)
                    for f0, f1, q in ((0, f1_0, q0), (1, f1_1, q1)):
                        tx0, fx0, p0 = ext_map[(0, f0)]
                        tx1, fx1, p1 = ext_map[(1, f1)]
                        p0_inv = [0, 0, 0]
                        for k in range(3):
                            p0_inv[p0[k]] = k
                        p_sm = tuple(p1[q[p0_inv[m]]] for m in range(3))
                        gl_sm.append(((tx0, fx0), (tx1, fx1), p_sm))
                    res_s = check_closed_3manifold(nX, signs_X, gl_sm)
                    if res_s is not None:
                        sm_valid.append((mode, q0, q1, res_s[2], res_s[3]))
        return res_full, sm_valid

    # 5a0. Minimal N=3 loop-free Orbit I Delta V = 1 witness (M' ~= RP^3 -> M = X / sigma_pillow ~= S^3):
    ext_o1_rp3 = {
        (0, 0): (0, 0, (0, 2, 1)),
        (0, 1): (0, 1, (2, 1, 0)),
        (1, 0): (0, 2, (1, 2, 0)),
        (1, 1): (0, 3, (1, 2, 0)),
    }
    gl_o1_full = [((1, 2), (2, 2), (0, 1, 2)), ((1, 3), (2, 3), (0, 1, 2))]
    for (u, f), (tx, fx, p) in ext_o1_rp3.items():
        gl_o1_full.append(((1 + u, f), (tx, fx), p))
    rf_o1_rp3 = check_closed_3manifold(3, [1, 1, -1], gl_o1_full)
    assert rf_o1_rp3 == (1, 4, 0, (2,), False)
    gl_o1_sm = []
    for f0, f1, q in ((0, 0, (0, 1, 2)), (1, 1, (0, 1, 2))):
        tx0, fx0, p0 = ext_o1_rp3[(0, f0)]
        tx1, fx1, p1 = ext_o1_rp3[(1, f1)]
        p0_inv = [0, 0, 0]
        for k in range(3):
            p0_inv[p0[k]] = k
        p_sm = tuple(p1[q[p0_inv[m]]] for m in range(3))
        gl_o1_sm.append(((tx0, fx0), (tx1, fx1), p_sm))
    rs_o1_rp3 = check_closed_3manifold(1, [1], gl_o1_sm)
    assert rs_o1_rp3 == (2, 3, 0, (), True)

    # 5a. Orbit II N=5 completely loop-free 1-vertex S^3 witness -> unique valid cross-smoothing has H_1 = Z_4:
    int_X_o2 = [
        ((2, 0), (1, 1), (1, 2, 0)),
        ((2, 1), (0, 1), (1, 2, 0)),
        ((1, 2), (0, 3), (0, 2, 1)),
        ((2, 2), (0, 2), (0, 1, 2)),
    ]
    ext_o2 = {
        (0, 0): (0, 0, (0, 1, 2)),
        (0, 1): (2, 3, (2, 1, 0)),
        (1, 0): (1, 3, (0, 2, 1)),
        (1, 1): (1, 0, (2, 1, 0)),
    }
    assert all(ta != tb for (ta, _), (tb, _), _ in int_X_o2)  # completely loop-free!
    rf_o2, sm_o2 = evaluate_witness_and_smoothings(3, [-1, -1, 1], int_X_o2, ext_o2, (0, 1, 2), (1, 2, 0))
    assert rf_o2 == (1, 6, 0, (), True)
    assert sm_o2 == [("x1", (0, 1, 2), (0, 1, 2), 0, (4,))]

    # 5b. Orbit III N=4 minimal 1-vertex S^3 witness -> 6 valid cross-smoothings all in {Z_3, Z_5, Z_8}:
    int_X_o3 = [((0, 0), (0, 1), (2, 1, 0)), ((1, 3), (1, 0), (0, 2, 1))]
    ext_o3 = {
        (0, 0): (0, 2, (1, 0, 2)),
        (0, 1): (0, 3, (0, 2, 1)),
        (1, 0): (1, 1, (2, 1, 0)),
        (1, 1): (1, 2, (1, 0, 2)),
    }
    rf_o3, sm_o3 = evaluate_witness_and_smoothings(2, [1, -1], int_X_o3, ext_o3, (1, 2, 0), (1, 2, 0))
    assert rf_o3 == (1, 5, 0, (), True)
    assert len(sm_o3) == 6
    assert sorted({(b1s, ts) for _, _, _, b1s, ts in sm_o3}) == [(0, (3,)), (0, (5,)), (0, (8,))]

    # Orbit III can change the number of components. The identity x1 pairing
    # puts faces 0 and 1 of each exterior tetrahedron together separately.
    ident = (0, 1, 2)
    p3_cycle = (1, 2, 0)
    exterior = [((i, 2), (i, 3), (0, 2, 1)) for i in range(2)]
    banks = [
        ((2, 0), (0, 0), (1, 0, 2)), ((3, 0), (0, 1), ident),
        ((2, 1), (1, 0), (1, 0, 2)), ((3, 1), (1, 1), (2, 0, 1)),
    ]
    whole = exterior + banks + [((2, f), (3, f), p3_cycle) for f in (2, 3)]
    assert check_closed_3manifold(4, [1, 1, 1, -1], whole)[4]
    for i in range(2):
        left, right = banks[2*i:2*i+2]
        assert left[1] == (i, 0) and right[1] == (i, 1)
        induced = tuple(right[2][left[2].index(a)] for a in range(3))
        # Renumber this separate one-tetrahedron component by zero.
        component = [((0, 2), (0, 3), exterior[i][2]),
                     ((0, 0), (0, 1), induced)]
        assert check_closed_3manifold(1, [1], component)[4]

    # 5c. Orbit IV N=5 1-vertex S^3 witness with connected 3-tet X -> ZERO valid cross-smoothings (even disconnected, since X is connected!):
    int_X_o4 = [
        ((1, 3), (1, 1), (1, 0, 2)),
        ((2, 3), (1, 0), (0, 2, 1)),
        ((2, 1), (2, 0), (0, 2, 1)),
        ((0, 3), (1, 2), (1, 2, 0)),
    ]
    ext_o4 = {
        (0, 0): (0, 0, (2, 0, 1)),
        (0, 1): (2, 2, (2, 1, 0)),
        (1, 0): (0, 1, (2, 1, 0)),
        (1, 1): (0, 2, (1, 0, 2)),
    }
    rf_o4, sm_o4 = evaluate_witness_and_smoothings(3, [-1, 1, 1], int_X_o4, ext_o4, (1, 2, 0), (2, 0, 1))
    assert rf_o4 == (1, 6, 0, (), True)
    assert sm_o4 == []

    # 5d. Looped proper 2-dipole graph-level obstruction (N=8 pairings 373 & 476) + full 4,529 census check:
    fm_373 = next(fm for N, pid, fm, _, _ in all_records if N == 8 and pid == 373)
    gls_373 = [
        ((0, 0), (0, 1), (0, 2, 1)), ((0, 2), (1, 0), (0, 2, 1)),
        ((0, 3), (1, 1), (0, 2, 1)), ((1, 2), (2, 0), (2, 1, 0)),
        ((1, 3), (3, 0), (1, 0, 2)), ((2, 1), (3, 1), (0, 2, 1)),
        ((2, 2), (4, 0), (2, 1, 0)), ((2, 3), (5, 0), (1, 0, 2)),
        ((3, 2), (6, 0), (2, 1, 0)), ((4, 1), (6, 1), (1, 0, 2)),
        ((4, 2), (6, 2), (2, 1, 0)), ((5, 1), (6, 3), (2, 1, 0)),
        ((3, 3), (7, 0), (1, 0, 2)), ((4, 3), (7, 1), (2, 1, 0)),
        ((5, 2), (7, 2), (1, 0, 2)), ((5, 3), (7, 3), (2, 1, 0)),
    ]
    for (u, fu), (v, fv), _ in gls_373:
        assert fm_373[4 * u + fu] == 4 * v + fv
    assert check_closed_3manifold(8, [1] * 8, gls_373) == (2, 10, 0, (), True)

    # Index all 2,136 canonical pairings for exact graph-level 2-dipole census verification:
    db = {}
    for N, pid, fm, has_s3, has_qhs in all_records:
        cg = canon_multigraph(N, fm)
        if has_s3:
            sup = {"S3": True, "Z": True, "F2": True, "F3": True, "Q": True}
        else:
            hist = neg_hom[(N, pid)]["homology_histogram"]
            has_f2 = any(h["free_rank"] == 0 and all(x % 2 != 0 for x in h["invariant_factors"]) for h in hist)
            has_f3 = any(h["free_rank"] == 0 and all(x % 3 != 0 for x in h["invariant_factors"]) for h in hist)
            sup = {"S3": False, "Z": False, "F2": has_f2, "F3": has_f3, "Q": has_qhs}
        db[(N, cg)] = (pid, sup, fm)

    sig_6_95 = canon_multigraph(6, neg_hom[(6, 95)]["face_mates"])
    total_2dip = 0
    lf_2dip = 0
    conv_fails_lf = 0
    conv_fails_all3 = []
    fwd_fails = 0

    for (N, _), (pid, sup, fm) in sorted(db.items()):
        if N < 3:
            continue
        loops = [sum(1 for f in range(4) if fm[4 * u + f] // 4 == u) // 2 for u in range(N)]
        for u in range(N):
            for v in range(u + 1, N):
                if sum(1 for f in range(4) if fm[4 * u + f] // 4 == v) == 2:
                    total_2dip += 1
                    is_lf = (loops[u] == 0 and loops[v] == 0)
                    if is_lf:
                        lf_2dip += 1
                    eu = [4 * u + f for f in range(4) if fm[4 * u + f] // 4 != v]
                    ev = [4 * v + f for f in range(4) if fm[4 * v + f] // 4 != u]
                    kept = [w for w in range(N) if w not in (u, v)]
                    remap = {w: i for i, w in enumerate(kept)}
                    sm_comps = {}
                    for sname, puv in (
                        ("x1", ((eu[0], ev[0]), (eu[1], ev[1]))),
                        ("x2", ((eu[0], ev[1]), (eu[1], ev[0]))),
                        ("eq", ((eu[0], eu[1]), (ev[0], ev[1]))),
                    ):
                        br = {a: b for a, b in puv}
                        br.update({b: a for a, b in puv})
                        nfm = [0] * (4 * (N - 2))
                        for w in kept:
                            for f in range(4):
                                cur = fm[4 * w + f]
                                while cur in br:
                                    cur = fm[br[cur]]
                                nfm[4 * remap[w] + f] = 4 * remap[cur // 4] + (cur % 4)
                        seen_c = [False] * (N - 2)
                        comps = []
                        for s in range(N - 2):
                            if not seen_c[s]:
                                comp = []
                                q = deque([s])
                                seen_c[s] = True
                                while q:
                                    x = q.popleft()
                                    comp.append(x)
                                    for f in range(4):
                                        nb = nfm[4 * x + f] // 4
                                        if not seen_c[nb]:
                                            seen_c[nb] = True
                                            q.append(nb)
                                rmc = {w: idx for idx, w in enumerate(sorted(comp))}
                                cfm = [0] * (4 * len(comp))
                                for w in sorted(comp):
                                    for f in range(4):
                                        m = nfm[4 * w + f]
                                        cfm[4 * rmc[w] + f] = 4 * rmc[m // 4] + (m % 4)
                                comps.append((len(comp), canon_multigraph(len(comp), cfm)))
                        sm_comps[sname] = comps
                    if N == 8 and pid in (373, 476) and (u, v) == (0, 1):
                        for sname in ("x1", "x2", "eq"):
                            assert sm_comps[sname] == [(6, sig_6_95)]
                    for cls in ("S3", "Z", "F2", "F3", "Q"):
                        d_s = sup[cls]
                        x1_s = all(db[mc][1][cls] for mc in sm_comps["x1"])
                        x2_s = all(db[mc][1][cls] for mc in sm_comps["x2"])
                        eq_s = all(db[mc][1][cls] for mc in sm_comps["eq"])
                        if (x1_s or x2_s) and not d_s:
                            fwd_fails += 1
                        if d_s and not (x1_s or x2_s):
                            if is_lf:
                                conv_fails_lf += 1
                        if d_s and not (x1_s or x2_s or eq_s):
                            conv_fails_all3.append((N, pid, (u, v), cls))

    assert (total_2dip, lf_2dip, conv_fails_lf, fwd_fails) == (4529, 3737, 0, 59)
    assert conv_fails_all3 == [
        (8, 373, (0, 1), "S3"),
        (8, 373, (0, 1), "Z"),
        (8, 476, (0, 1), "S3"),
        (8, 476, (0, 1), "Z"),
    ]
    print("      OK: Orbit II N=5 S^3->Z_4, Orbit III N=4 S^3->{Z_3,Z_5,Z_8}, Orbit IV N=5 S^3->empty, 373/476 & 4,529 2-dipoles verified.")


def verify_stage6_all_prime_quantifier_swap(neg_hom):
    print("[6/6] Verifying Theorem 3 (exhaustive D_{6,95} replay, Z_2 & Z_3 witnesses, & N=6,7,8 probability gaps)...")

    fm_95 = neg_hom[(6, 95)]["face_mates"]

    # 6a. Certify explicit Z_2 and Z_3 completions on D_{6,95}:
    gls_z2 = [
        ((0, 0), (1, 0), (0, 2, 1)), ((0, 1), (1, 1), (0, 2, 1)),
        ((0, 2), (2, 0), (0, 2, 1)), ((0, 3), (3, 0), (0, 2, 1)),
        ((1, 2), (4, 0), (2, 1, 0)), ((2, 1), (4, 1), (1, 0, 2)),
        ((2, 2), (4, 2), (2, 1, 0)), ((3, 1), (4, 3), (0, 2, 1)),
        ((1, 3), (5, 0), (2, 0, 1)), ((2, 3), (5, 1), (1, 2, 0)),
        ((3, 2), (5, 2), (1, 2, 0)), ((3, 3), (5, 3), (1, 2, 0)),
    ]
    gls_z3 = [
        ((0, 0), (1, 0), (0, 2, 1)), ((0, 1), (1, 1), (0, 2, 1)),
        ((0, 2), (2, 0), (0, 2, 1)), ((0, 3), (3, 0), (1, 0, 2)),
        ((1, 2), (4, 0), (1, 0, 2)), ((2, 1), (4, 1), (1, 0, 2)),
        ((2, 2), (4, 2), (2, 1, 0)), ((3, 1), (4, 3), (2, 1, 0)),
        ((1, 3), (5, 0), (2, 1, 0)), ((2, 3), (5, 1), (0, 2, 1)),
        ((3, 2), (5, 2), (1, 0, 2)), ((3, 3), (5, 3), (2, 1, 0)),
    ]
    for gls in (gls_z2, gls_z3):
        for (u, fu), (v, fv), _ in gls:
            assert fm_95[4 * u + fu] == 4 * v + fv
    assert check_closed_3manifold(6, [1, 1, 1, 1, 1, -1], gls_z2)[:4] == (2, 8, 0, (2,))
    assert check_closed_3manifold(6, [1, 1, 1, 1, 1, 1], gls_z3)[:4] == (2, 8, 0, (3,))

    # 6b. Exhaustive pure-Python replay of D_{6,95} confirming ZERO ZHS^3 completions:
    N = 6
    pairs = [(h // 4, h % 4, fm_95[h] // 4, fm_95[h] % 4) for h in range(24) if h < fm_95[h]]
    rem = list(pairs)
    ordered = []
    vis = {0}
    cnt = Counter()
    while rem:
        bi = max(
            range(len(rem)),
            key=lambda i: ((rem[i][0] in vis) + (rem[i][2] in vis), cnt[rem[i][0]] + cnt[rem[i][2]]),
        )
        p = rem.pop(bi)
        ordered.append(p)
        vis.update((p[0], p[2]))
        cnt[p[0]] += 1
        cnt[p[2]] += 1

    # Gauge-fix signs on one vertex of each of the 3 disjoint double edges (0,1), (2,4), (3,5):
    gauge_fixed = {0, 2, 3}
    free_vs = [u for u in range(N) if u not in gauge_fixed]
    mfd_count = 0
    realized_h1 = set()

    for sbits in itertools.product((1, -1), repeat=len(free_vs)):
        signs = [1] * N
        for u, sb in zip(free_vs, sbits):
            signs[u] = sb
        chosen = [None] * 12

        def dfs(step, ufe, esgn, uft, tcnt, teint, tv2d, uflv):
            nonlocal mfd_count
            if step == 12:
                gls = [((u, fu), (v, fv), chosen[i]) for i, (u, fu, v, fv) in enumerate(ordered)]
                res = check_closed_3manifold(6, signs, gls)
                if res is not None:
                    mfd_count += 1
                    realized_h1.add((res[2], res[3]))
                    assert not (res[2] == 0 and res[3] == ())
                return
            u, fu, v, fv = ordered[step]
            perms = EVEN_PERMS if signs[u] != signs[v] else ODD_PERMS
            u_vs = FACE_VERTS[fu]
            for p in perms:
                ufe2 = ufe[:]
                esgn2 = esgn[:]
                v_img = tuple(FACE_VERTS[fv][p[k]] for k in range(3))
                ok = True
                for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                    eu, su = EDGE_INDEX[(u_vs[i1], u_vs[i2])]
                    ev, sv = EDGE_INDEX[(v_img[i1], v_img[i2])]
                    x, sru = 6 * u + eu, 1
                    while ufe2[x] != x:
                        sru *= esgn2[x]
                        x = ufe2[x]
                    y, srv = 6 * v + ev, 1
                    while ufe2[y] != y:
                        srv *= esgn2[y]
                        y = ufe2[y]
                    rel = su * sv * sru * srv
                    if x == y:
                        if rel != 1:
                            ok = False
                            break
                    else:
                        ufe2[y] = x
                        esgn2[y] = rel
                if not ok:
                    continue
                uft2, tcnt2, teint2, tv2d2, uflv2 = uft[:], tcnt[:], teint[:], tv2d[:], uflv[:]
                touched = []
                for k in range(3):
                    tu, tv = 4 * u + u_vs[k], 4 * v + v_img[k]
                    ru, rv = tu, tv
                    while uft2[ru] != ru:
                        ru = uft2[ru]
                    while uft2[rv] != rv:
                        rv = uft2[rv]
                    if ru != rv:
                        uft2[rv] = ru
                        tcnt2[ru] += tcnt2[rv]
                        teint2[ru] += teint2[rv] + 1
                        tv2d2[ru] += tv2d2[rv]
                    else:
                        teint2[ru] += 1
                    touched.append(ru)
                    for k2 in range(3):
                        if k2 != k:
                            l1, l2 = 4 * tu + u_vs[k2], 4 * tv + v_img[k2]
                            while uflv2[l1] != l1:
                                l1 = uflv2[l1]
                            while uflv2[l2] != l2:
                                l2 = uflv2[l2]
                            if l1 != l2:
                                uflv2[l2] = l1
                                rc = tu
                                while uft2[rc] != rc:
                                    rc = uft2[rc]
                                tv2d2[rc] -= 1
                for r0 in touched:
                    while uft2[r0] != r0:
                        r0 = uft2[r0]
                    if 3 * tcnt2[r0] == 2 * teint2[r0] and (tv2d2[r0] - teint2[r0] + tcnt2[r0] != 2):
                        ok = False
                        break
                if not ok:
                    continue
                chosen[step] = p
                dfs(step + 1, ufe2, esgn2, uft2, tcnt2, teint2, tv2d2, uflv2)

        dfs(0, list(range(36)), [1] * 36, list(range(24)), [1] * 24, [0] * 24, [3] * 24, list(range(96)))

    assert mfd_count == 697 and len(realized_h1) == 10
    assert (0, (2,)) in realized_h1 and (0, (3,)) in realized_h1 and (0, ()) not in realized_h1

    # 6c. Verify all 7 bipartite pairings in QHS^3 \ ZHS^3 for N <= 8 realize both order 2 and order 3, and check exact gaps:
    bip_ids_8 = [1477, 1501, 1536, 1551, 1624, 1634]
    mass_8 = 0
    for (n_k, pid_k), rec in sorted(neg_hom.items()):
        qhs_orders = {math.prod(h["invariant_factors"]) for h in rec["homology_histogram"] if h["free_rank"] == 0}
        if qhs_orders:
            assert 1 not in qhs_orders and 2 in qhs_orders and 3 in qhs_orders
            if n_k == 8:
                assert pid_k in bip_ids_8
                mass_8 += rec["matching_mass"]

    assert neg_hom[(6, 95)]["matching_mass"] == 82
    assert Fraction(82, double_fact(11)) == Fraction(82, 10395)
    assert neg_hom[(7, 182)]["matching_mass"] + neg_hom[(7, 288)]["matching_mass"] == 42
    assert Fraction(double_fact(13) - 42, double_fact(13)) == Fraction(45031, 45045)
    assert mass_8 == 5536 and math.gcd(5536, double_fact(15)) == 1
    assert Fraction(mass_8, double_fact(15)) == Fraction(5536, 2027025)

    print("      OK: D_{6,95} exhaustively ZHS^3-negative with Z_2 & Z_3 witnesses; N=6,7,8 gaps 82/10395, 0, 5536/2027025 verified.")


def main():
    t0 = time.time()
    print("=== Front D (Round 2) Standalone Pure-Python Verification ===")
    verify_stage1_all_looped_4cut()
    all_records, neg_hom = verify_stage2_double_factorial_and_census()
    verify_stage3_two_cut_nonmonotonicity(all_records, neg_hom)
    verify_stage4_two_dipole_orbits_and_interfaces()
    verify_stage5_dehn_surgery_and_looped_2dipole_witnesses(all_records, neg_hom)
    verify_stage6_all_prime_quantifier_swap(neg_hom)
    print(f"=== ALL CHECKS PASSED ({time.time() - t0:.2f}s) ===")


if __name__ == "__main__":
    main()
