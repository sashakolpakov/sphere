#!/usr/bin/env python3
r"""
Standalone pure-Python standard-library verifier for Front D (Round 3):
  worklogs/all-k-looped-cuts-planar-bipartite-spheres-and-crown-obstruction.md

Verifies with zero external dependencies (and zero bare `assert` statements, so all
checks remain active under `python3 -O`):
  1. Lemma 1.2 & Theorem 1: discrete disk-cap link identities (V, E, F, chi, b_out),
     midline-slit Euler identity on S_tau \ N(Gamma_mid), outer surface component
     bound c_out >= k/2 - d (and c_out == k/2 two-triangle 2-spheres at d = 0),
     rank bounds over Q, F_2, F_3, F_5 across exhaustive k = 2 (150/150 across d=0,1,2)
     and stratified k in {4, 6, 8} across all 0 <= d <= k, plus multi-cut tree witnesses.
  2. Proposition 1.3 & Corollary 1.4: exact-threshold S^3 sharpness family M_k^sharp
     (m = k/2 + 1 self-loops, d = k/2 - 1 direct edges, closed-form E = 3r + 3 1-simplex
     partition for r >= 3, and HLT Todd-Coxeter pi_1 == {1}) for all even k in {4..20};
     the 10-tetrahedron S^3 torsion-healing completion D_{10,heal} splicing D_{6,95}
     across 3 self-loops + 1 direct edge; and exact unpinned 4-loop star enumeration
     across all (2N-1)!! Euler matchings for N = 6, 7, 8 confirming sum S(tau) =
     N * |M_0(N-4)| (6, 56, 552) and |M_*(N)| = (3, 42, 512).
  3. Theorem 2: 2-vertex-connectivity & >= 4-bigon law, Klein four-group (RD, RB, BD)
     XOR table, zero-search canonical S^3 triangulation M_can(D) with V = 2 + c_med(D),
     E = N + 2 + c_med(D), 4-corner distinctness, and pi_1 == {1} across all 27/27
     planar loop-free bipartite pairings in the N <= 8 census (plus non-census N = 10, 12, 14
     planar 4-regular bipartite multigraphs), and complete 35-pairing N <= 8 bipartite
     planarity dichotomy (27 planar vs. 8 nonplanar = 7/7 torsion-obstructed + 1625).
  4. Theorem 3: unique N = 10 simple bipartite 4-regular crown pairing D_{10,crown} =
     K_{5,5} \ M_5: |Aut| = 240, Euler circuits e(D) = 26,304, rooted matching mass
     4,384, 20 sign orbits, exhaustive 3,296 closed orientable completions across 15
     integral homology groups (zero in ZHS^3 or Z_2), and from-table
     verification of explicit H_1 ~= Z_3 and H_1 ~= Z_4 (+) Z_4 witnesses.
"""
from collections import Counter, defaultdict, deque
import itertools
import json
import math
from pathlib import Path
import random
import time

WORKLOGS_DIR = Path(__file__).resolve().parent


def check(cond, msg=""):
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILED: {msg}")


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

TRI_CYCLE_POS = {}
for _c in range(4):
    _a0, _a1, _a2 = FACE_VERTS[_c]
    TRI_CYCLE_POS[(_c, 1)] = ((_a2, _a0, _a1), (_a0, _a1, _a2), (_a1, _a2, _a0))
    TRI_CYCLE_POS[(_c, -1)] = ((_a2, _a1, _a0), (_a1, _a0, _a2), (_a0, _a2, _a1))

ROLE_TABLE = {
    0: {1: "RD", 2: "RB", 3: "BD"},
    1: {0: "RD", 3: "RB", 2: "BD"},
    2: {0: "RB", 1: "BD", 3: "RD"},
    3: {0: "BD", 2: "RD", 1: "RB"},
}


def double_fact(n):
    res = 1
    for x in range(n, 0, -2):
        res *= x
    return res


def rank_int_small(rows):
    """Exact Q-rank of a small integer matrix via fraction-free elimination."""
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
                row_i, row_rk = A[i], A[rk]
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


def rank_mod_p(rows, p):
    """Exact F_p-rank of a small integer matrix for prime p."""
    if not rows or not rows[0]:
        return 0
    A = [[x % p for x in r] for r in rows]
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
        inv_pv = pow(A[rk][c], -1, p)
        for j in range(c, n):
            A[rk][j] = (A[rk][j] * inv_pv) % p
        for i in range(m):
            if i != rk and A[i][c] != 0:
                fac = A[i][c]
                for j in range(c, n):
                    A[i][j] = (A[i][j] - fac * A[rk][j]) % p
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
    """Exact integer Smith Normal Form returning (betti_rank, sorted_torsion_gt_1)."""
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


def todd_coxeter_is_trivial(ng, rels, max_cosets=4000):
    """Exact HLT Todd-Coxeter coset enumeration of {1} in <1..ng | rels>."""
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
            check(rep(table[b][inv_col(c)]) == a, "Todd-Coxeter inverse consistency failed")
        for r in rels:
            cur = a
            for lit in r:
                cur = rep(table[cur][col(lit)])
            check(cur == a, "Todd-Coxeter relator trace failed")
    return len(alive) == 1


def check_closed_3manifold(N, signs, gluings, check_pi1=True):
    """
    Verify from first principles that (N, signs, gluings) is a connected closed
    orientable 3-manifold Delta-complex triangulation (2N orientation-reversing
    face pairings covering all 4N faces once, no folded 1-simplex, every 2D
    vertex link homeomorphic to S^2).
    Returns (V, E, b1, tors, is_pi1_trivial) or None if invalid.
    """
    if len(gluings) != 2 * N:
        return None
    used_faces = set()
    adj = defaultdict(list)
    for (ta, fa), (tb, fb), p in gluings:
        check((ta, fa) != (tb, fb), "Self-glued face")
        check((ta, fa) not in used_faces and (tb, fb) not in used_faces, "Duplicate face in gluings")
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
    check(V - E + N == 0, f"3-manifold Euler identity V-E+N=0 violated: V={V}, E={E}, N={N}")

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
    triv_pi1 = bool(check_pi1 and b1 == 0 and tors == () and todd_coxeter_is_trivial(ng, rels))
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


def detect_all_looped_4cut(N, fm):
    """Verify existence of an all-looped 4-cut between connected shores V_A, V_B."""
    is_loop_v = [False] * N
    nonloop_nbs = [[] for _ in range(N)]
    for u in range(N):
        loops_here = 0
        for f in range(4):
            h = 4 * u + f
            v = fm[h] // 4
            if v == u:
                loops_here += 1
            else:
                nonloop_nbs[u].append((h, fm[h], v))
        if loops_here == 2 and len(nonloop_nbs[u]) == 2:
            is_loop_v[u] = True
    # Trace maximal self-loop chains between non-loop core vertices
    core_vs = [u for u in range(N) if not is_loop_v[u]]
    if len(core_vs) < 2:
        return False
    vis_loop = [False] * N
    chains = []  # (core_a, core_b, loop_len)
    core_direct = defaultdict(int)
    for u in core_vs:
        for h, m, v in nonloop_nbs[u]:
            if not is_loop_v[v]:
                if h < m:
                    core_direct[(min(u, v), max(u, v))] += 1
            elif not vis_loop[v]:
                chain_vs = [v]
                vis_loop[v] = True
                prev_h = m
                cur = v
                while True:
                    (h1, m1, nb1), (h2, m2, nb2) = nonloop_nbs[cur]
                    nxt_m, nxt_v = (m2, nb2) if h1 == prev_h else (m1, nb1)
                    if not is_loop_v[nxt_v]:
                        end_core = nxt_v
                        break
                    if vis_loop[nxt_v]:
                        end_core = -1
                        break
                    vis_loop[nxt_v] = True
                    chain_vs.append(nxt_v)
                    prev_h = nxt_m
                    cur = nxt_v
                if end_core != -1:
                    chains.append((u, end_core))
    for mask in range(0, (1 << (len(core_vs) - 1))):
        sideA = {core_vs[0]}
        for idx in range(1, len(core_vs)):
            if (mask >> (idx - 1)) & 1:
                sideA.add(core_vs[idx])
        sideB = set(core_vs) - sideA
        if not sideB:
            continue
        if any((a in sideA) != (b in sideA) for (a, b) in core_direct):
            continue
        cross_chains = sum(1 for a, b in chains if (a in sideA) != (b in sideA))
        if cross_chains != 4:
            continue
        # Check D[V_A] (plus internal loop chains) and D[V_B] connected
        for shore in (sideA, sideB):
            adj_s = defaultdict(set)
            for (a, b) in core_direct:
                if a in shore and b in shore:
                    adj_s[a].add(b)
                    adj_s[b].add(a)
            for a, b in chains:
                if a in shore and b in shore:
                    adj_s[a].add(b)
                    adj_s[b].add(a)
            start = next(iter(shore))
            q = [start]
            seen = {start}
            while q:
                x = q.pop()
                for y in adj_s[x]:
                    if y not in seen:
                        seen.add(y)
                        q.append(y)
            if len(seen) != len(shore):
                break
        else:
            return True
    return False


# ==============================================================================
# SECTION 1: Lemma 1.2 & Theorem 1 (Partially-Looped k-Cuts & Multi-Cut Trees)
# ==============================================================================
def verify_section1_partially_looped_cuts():
    t0 = time.time()
    print("[1/4] Verifying Lemma 1.2 & Theorem 1 (partially-looped k-cuts over Q, F_2, F_3, F_5 + multi-cut trees)...", flush=True)
    S0 = {(1, 2): 1, (2, 3): 1, (3, 1): 1, (2, 1): -1, (3, 2): -1, (1, 3): -1}
    fv1_edges = tuple(EDGE_INDEX[(FACE_VERTS[1][i1], FACE_VERTS[1][i2])] for i1, i2 in ((0, 1), (1, 2), (2, 0)))
    fv0_edges = tuple(EDGE_INDEX[(FACE_VERTS[0][i1], FACE_VERTS[0][i2])] for i1, i2 in ((0, 1), (1, 2), (2, 0)))

    def verify_interface_batch(k_cut, m_loops, pairs_iter):
        d_dir = k_cut - m_loops
        U_RAYS = [(j, c, d) for j in range(k_cut) for c in (1, 2, 3) for d in (1, 2, 3) if c != d]
        U_IDX = {r: idx for idx, r in enumerate(U_RAYS)}
        U_OPP = tuple(U_IDX[(j, d, c)] for (j, c, d) in U_RAYS)
        U_SIDE = tuple(U_IDX[(j, c, next(x for x in (1, 2, 3) if x != c and x != d))] for (j, c, d) in U_RAYS)
        U_SIGN = tuple(S0[(c, d)] for (_, c, d) in U_RAYS)
        UEDGES = [(j, a, b) for j in range(k_cut) for a in (1, 2, 3) for b in range(a + 1, 4)]
        uidx = {e: i for i, e in enumerate(UEDGES)}
        side_lvs = {
            (4 * j + c, f): (
                4 * (4 * j + c) + [d for d in range(4) if d != c and d != f][0],
                4 * (4 * j + c) + [d for d in range(4) if d != c and d != f][1],
            )
            for j in range(k_cut) for c in range(4) for f in range(4) if f != c
        }

        valid_cnt = 0
        for ps, matching in pairs_iter:
            m_B = sum(1 for p in ps if p == (0, 2, 1))
            m_T = m_loops - m_B
            tau = [0] * (6 * k_cut)
            for (j1, a1, b1), (j2, a2, b2) in matching:
                r1 = U_IDX[(j1, a1, b1)]
                r1o = U_OPP[r1]
                r2a = U_IDX[(j2, a2, b2)]
                r2b = U_OPP[r2a]
                m1, m1o = (r2a, r2b) if U_SIGN[r2a] == -U_SIGN[r1] else (r2b, r2a)
                tau[r1], tau[m1], tau[r1o], tau[m1o] = m1, r1, m1o, r1o

            ufe = list(range(6 * k_cut))
            esgn = [1] * (6 * k_cut)

            def ef(x):
                s = 1
                while ufe[x] != x:
                    s *= esgn[x]
                    x = ufe[x]
                return x, s

            uft = list(range(4 * k_cut))
            uflv = list(range(16 * k_cut))

            def tf(x):
                while uft[x] != x:
                    x = uft[x]
                return x

            def lvf(x):
                while uflv[x] != x:
                    x = uflv[x]
                return x

            for j in range(m_loops):
                p = ps[j]
                uvs = FACE_VERTS[2]
                vimg = tuple(FACE_VERTS[3][p[q]] for q in range(3))
                for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                    eu, su = EDGE_INDEX[(uvs[i1], uvs[i2])]
                    ev, sv = EDGE_INDEX[(vimg[i1], vimg[i2])]
                    ru, sru = ef(6 * j + eu)
                    rv, srv = ef(6 * j + ev)
                    ufe[rv] = ru
                    esgn[rv] = su * sv * sru * srv
                for idx in range(3):
                    tu, tv = 4 * j + uvs[idx], 4 * j + vimg[idx]
                    if tf(tu) != tf(tv):
                        uft[tf(tv)] = tf(tu)
                    for idx2 in range(3):
                        if idx2 != idx:
                            l1, l2 = lvf(4 * tu + uvs[idx2]), lvf(4 * tv + vimg[idx2])
                            if l1 != l2:
                                uflv[l2] = l1

            folded = False
            for r in range(6 * k_cut):
                r2 = tau[r]
                if r < r2:
                    j1, c1, d1 = U_RAYS[r]
                    j2, c2, d2 = U_RAYS[r2]
                    e1, s1 = EDGE_INDEX[(c1, d1)]
                    e2, s2 = EDGE_INDEX[(c2, d2)]
                    ru, sru = ef(6 * j1 + e1)
                    rv, srv = ef(6 * j2 + e2)
                    rel = s1 * s2 * sru * srv
                    if ru == rv:
                        if rel != 1:
                            folded = True
                            break
                    else:
                        ufe[rv] = ru
                        esgn[rv] = rel
                    ra, rb = lvf(4 * (4 * j1 + c1) + d1), lvf(4 * (4 * j2 + c2) + d2)
                    if ra != rb:
                        uflv[rb] = ra
            if folded:
                continue

            # Vertex cycles n_circ of S_tau
            seen = [False] * (6 * k_cut)
            r2c = [0] * (6 * k_cut)
            nc = 0
            for i in range(6 * k_cut):
                if not seen[i]:
                    st = [i]
                    seen[i] = True
                    while st:
                        x = st.pop()
                        r2c[x] = nc
                        for y in (tau[x], U_SIDE[x]):
                            if not seen[y]:
                                seen[y] = True
                                st.append(y)
                    nc += 1

            # Build L_disc components (nc disks + 4*m_loops corner triangles of W)
            uf_c = list(range(nc + 4 * m_loops))

            def cf(x):
                while uf_c[x] != x:
                    x = uf_c[x]
                return x

            for T in range(4 * m_loops):
                if cf(nc + T) != cf(nc + tf(T)):
                    uf_c[cf(nc + T)] = cf(nc + tf(T))
            for j in range(m_loops):
                for c in (1, 2, 3):
                    xb = r2c[U_IDX[(j, c, 2 if c != 2 else 1)]]
                    if cf(xb) != cf(nc + 4 * j + c):
                        uf_c[cf(xb)] = cf(nc + 4 * j + c)

            comp_x = defaultdict(list)
            comp_w = defaultdict(list)
            for bi in range(nc):
                comp_x[cf(bi)].append(bi)
            for T in range(4 * m_loops):
                comp_w[cf(nc + T)].append(T)
            comp_dir_oe = defaultdict(list)
            for j in range(m_loops, k_cut):
                for c in (1, 2, 3):
                    ds = [d for d in (1, 2, 3) if d != c]
                    xb = r2c[U_IDX[(j, c, ds[0])]]
                    comp_dir_oe[cf(xb)].append((lvf(4 * (4 * j + c) + ds[0]), lvf(4 * (4 * j + c) + ds[1])))

            # Also compute exact b_0(S_tau \ N(Gamma_mid)) by connecting direct triangles across all 3 corners!
            uf_smid = list(uf_c)

            def csm(x):
                while uf_smid[x] != x:
                    x = uf_smid[x]
                return x

            for j in range(m_loops, k_cut):
                xbs_j = [r2c[U_IDX[(j, c, 2 if c != 2 else 1)]] for c in (1, 2, 3)]
                for xb2 in xbs_j[1:]:
                    if csm(xbs_j[0]) != csm(xb2):
                        uf_smid[csm(xb2)] = csm(xbs_j[0])
            b0_smid = len({csm(bi) for bi in range(nc)})

            # Compute c_alt on 3k half-edges
            uf_br = list(range(3 * k_cut))

            def fbr(x):
                while uf_br[x] != x:
                    x = uf_br[x]
                return x

            r_set = set()
            for eA, eB in matching:
                uf_br[fbr(uidx[eB])] = fbr(uidx[eA])
            for j in range(m_loops):
                if ps[j] == (0, 2, 1):
                    ia, ib = uidx[(j, 1, 2)], uidx[(j, 1, 3)]
                    r_set.add(ia)
                    r_set.add(ib)
                    uf_br[fbr(ib)] = fbr(ia)
            comps_br = defaultdict(list)
            for idx_u in range(3 * k_cut):
                comps_br[fbr(idx_u)].append(idx_u)
            c_alt = sum(1 for members in comps_br.values() if all(x in r_set for x in members))

            # Midline Euler check (holds EVEN BEFORE genus-0 filter!):
            # 2*(b0_smid - c_alt) == nc - k/2 + 2*g_prime, so 2*(b0_smid - c_alt) - (nc - k/2) is an even integer >= 0!
            two_g_prime = 2 * (b0_smid - c_alt) - (nc - k_cut // 2)
            check(two_g_prime >= 0 and two_g_prime % 2 == 0, f"Midline Euler identity failed: 2g'={two_g_prime}")

            all_crs = sorted(set(comp_x.keys()) | set(comp_w.keys()))
            c_L = len(all_crs)
            check(c_L - m_B >= b0_smid, "c_L' >= b_0(S_tau \\ N(Gamma_mid)) failed")
            if d_dir == 0:
                check(c_L - m_B == b0_smid, "c_L' == b_0(S_tau \\ N(Gamma_mid)) failed at d=0")

            ok_g0 = True
            b_out = 0
            V_tot = E_tot = F_tot = 0
            for cr in all_crs:
                xbs, wts = comp_x[cr], comp_w[cr]
                f_c = len(xbs) + len(wts)
                iws = ifs = 0
                oe = list(comp_dir_oe[cr])
                lvs_set = set()
                for r1, r2 in oe:
                    lvs_set.add(r1)
                    lvs_set.add(r2)
                for T in wts:
                    c = T & 3
                    for d in range(4):
                        if d != c:
                            lvs_set.add(lvf(4 * T + d))
                    for f in range(4):
                        if f != c:
                            if f == 0:
                                ifs += 1
                            elif f == 1:
                                l1, l2 = side_lvs[(T, 1)]
                                oe.append((lvf(l1), lvf(l2)))
                            else:
                                iws += 1
                e_c = (iws // 2) + ifs + len(oe)
                v_c = len(lvs_set)
                chi_v = v_c - e_c + f_c
                V_tot += v_c
                E_tot += e_c
                F_tot += f_c
                if not oe:
                    if chi_v != 2:
                        ok_g0 = False
                        break
                else:
                    badj = defaultdict(list)
                    for ib, (r1, r2) in enumerate(oe):
                        badj[r1].append((r2, ib))
                        badj[r2].append((r1, ib))
                    if any(len(inc) != 2 for inc in badj.values()):
                        ok_g0 = False
                        break
                    sb = set()
                    bc = 0
                    for ib, (r1, r2) in enumerate(oe):
                        if ib not in sb:
                            bc += 1
                            cv, ce = r1, ib
                            while ce not in sb:
                                sb.add(ce)
                                a, b = oe[ce]
                                nv = b if cv == a else a
                                nx = [eid for _, eid in badj[nv] if eid != ce]
                                if not nx:
                                    break
                                ce = nx[0]
                                cv = nv
                    if chi_v != 2 - bc:
                        ok_g0 = False
                        break
                    b_out += bc
            if not ok_g0:
                continue

            valid_cnt += 1
            check(V_tot == 3 * k_cut + 2 * m_B + 2 * c_alt, "V(L_disc) formula mismatch")
            check(E_tot == 6 * m_loops + 3 * k_cut, "E(L_disc) formula mismatch")
            check(F_tot == 4 * m_loops + nc, "F(L_disc) formula mismatch")
            check(V_tot - E_tot + F_tot == nc + 2 * c_alt - 2 * m_T == 2 * c_L - b_out, "chi(L_disc) mismatch")
            check(b_out >= (3 * k_cut) // 2 - 2 * d_dir + two_g_prime, "b_out lower bound mismatch")

            # Outer surface Sigma_out components and chain rank over Q, F_2, F_3, F_5
            f_uf = list(range(k_cut))

            def ff(x):
                while f_uf[x] != x:
                    x = f_uf[x]
                return x

            e_to_f = defaultdict(list)
            eroots = sorted(
                {ef(6 * j + ei)[0] for j in range(m_loops) for ei in range(6)}
                | {ef(6 * j + ei)[0] for j in range(m_loops, k_cut) for ei in (3, 4, 5)}
            )
            eid = {r: i for i, r in enumerate(eroots)}
            rows = []
            for j in range(k_cut):
                row = [0] * len(eroots)
                fedges = fv1_edges if j < m_loops else fv0_edges
                for eu, su in fedges:
                    re, sr = ef(6 * j + eu)
                    row[eid[re]] += su * sr
                    e_to_f[re].append(j)
                rows.append(row)
            for flist in e_to_f.values():
                for j2 in flist[1:]:
                    if ff(flist[0]) != ff(j2):
                        f_uf[ff(j2)] = ff(flist[0])
            comp_szs = Counter(ff(j) for j in range(k_cut))
            c_out = len(comp_szs)
            check(c_out >= k_cut // 2 - d_dir, "c_out >= k/2 - d failed")
            if d_dir == 0:
                check(c_out == k_cut // 2 and all(sz == 2 for sz in comp_szs.values()), "d=0 2-triangle S^2 decomposition failed")
                check(b_out == (3 * k_cut) // 2 and two_g_prime == 0, "d=0 b_out == 3k/2 or g'==0 failed")

            max_allowed_rk = k_cut - c_out
            check(max_allowed_rk <= k_cut // 2 + d_dir, "k - c_out <= k/2 + d failed")
            rk_q = rank_int_small(rows)
            check(rk_q <= max_allowed_rk, f"Q-rank {rk_q} exceeded {max_allowed_rk}")
            for prime_p in (2, 3, 5):
                rk_p = rank_mod_p(rows, prime_p)
                check(rk_p <= max_allowed_rk, f"F_{prime_p}-rank {rk_p} exceeded {max_allowed_rk}")
        return valid_cnt

    # 1a. Exhaustive k = 2 across all (m, d) in {(2,0), (1,1), (0,2)} (90 + 45 + 15 = 150 pairs)
    ue2 = [(j, a, b) for j in range(2) for a in (1, 2, 3) for b in range(a + 1, 4)]
    m2_all = list(gen_matchings(ue2))
    check(len(m2_all) == 15, "15 matchings at k=2")
    v_k2 = 0
    for ml2 in (2, 1, 0):
        v_k2 += verify_interface_batch(
            2, ml2,
            ((ps, m) for ps in itertools.combinations_with_replacement(ODD_PERMS, ml2) for m in m2_all),
        )
    check(v_k2 > 0, "k=2 valid interfaces")

    # 1b. Stratified random suite across k in {4, 6, 8} and all 0 <= d <= k
    rng = random.Random(20261211)
    tot_valid = v_k2
    for kc in (4, 6, 8):
        ue_k = [(j, a, b) for j in range(kc) for a in (1, 2, 3) for b in range(a + 1, 4)]
        trials = 1200 if kc == 4 else (900 if kc == 6 else 700)
        for ml in range(kc, -1, -1):
            batch = []
            for t in range(trials):
                m_T_target = t % (ml + 1) if ml > 0 else 0
                ps = [(0, 2, 1)] * (ml - m_T_target) + [rng.choice(ODD_PERMS[1:]) for _ in range(m_T_target)]
                rng.shuffle(ps)
                ue_copy = list(ue_k)
                rng.shuffle(ue_copy)
                m = tuple((ue_copy[2 * i], ue_copy[2 * i + 1]) for i in range(len(ue_copy) // 2))
                batch.append((ps, m))
            tot_valid += verify_interface_batch(kc, ml, batch)

    # 1c. Concrete multi-cut tree additivity check (Theorem 1(2)) on r = 1, 2, 3, 4 chain-disjoint all-looped 4-cuts:
    sg6 = [1, 1, 1, 1, 1, 1]
    gl6 = [
        ((2, 2), (2, 3), (0, 2, 1)), ((0, 0), (2, 0), (0, 2, 1)), ((2, 1), (1, 0), (0, 2, 1)),
        ((3, 2), (3, 3), (0, 2, 1)), ((0, 1), (3, 0), (0, 2, 1)), ((3, 1), (1, 1), (0, 2, 1)),
        ((4, 2), (4, 3), (0, 2, 1)), ((0, 2), (4, 0), (0, 2, 1)), ((4, 1), (1, 2), (2, 1, 0)),
        ((5, 2), (5, 3), (0, 2, 1)), ((0, 3), (5, 0), (0, 2, 1)), ((5, 1), (1, 3), (1, 0, 2)),
    ]
    r_base = check_closed_3manifold(6, sg6, gl6, check_pi1=False)
    check(r_base == (2, 8, 1, (), False), f"Base D_{{6,75}} S^1 x S^2 check failed: {r_base}")

    def build_r_cut_manifold(r_cuts):
        sg_tot = []
        gl_tot = []
        for i in range(r_cuts):
            off = 8 * i
            sg_tot.extend([1, 1, 1, 1, 1, 1, 1, -1])
            for (u, fu), (v, fv), p in gl6:
                if (u, fu) == (0, 1):
                    gl_tot.append(((off + 0, 1), (off + 7, 0), (0, 1, 2)))
                    gl_tot.append(((off + 6, 0), (off + 3, 0), (0, 2, 1)))
                else:
                    gl_tot.append(((off + u, fu), (off + v, fv), p))
            gl_tot.append(((off + 6, 1), (off + 7, 1), (0, 1, 2)))
            if i == 0:
                gl_tot.append(((off + 6, 2), (off + 7, 2), (0, 1, 2)))
            if i == r_cuts - 1:
                gl_tot.append(((off + 6, 3), (off + 7, 3), (0, 1, 2)))
        for i in range(r_cuts - 1):
            gl_tot.append(((8 * i + 6, 3), (8 * (i + 1) + 7, 2), (0, 1, 2)))
            gl_tot.append(((8 * i + 7, 3), (8 * (i + 1) + 6, 2), (0, 1, 2)))
        return len(sg_tot), sg_tot, gl_tot

    for r_cuts in (1, 2, 3, 4):
        Nr, sgr, glr = build_r_cut_manifold(r_cuts)
        res_r = check_closed_3manifold(Nr, sgr, glr, check_pi1=False)
        check(res_r == (3, 3 + 8 * r_cuts, r_cuts, (), False), f"Multi-cut r={r_cuts} failed: {res_r}")

    print(f"      -> Verified {tot_valid} genus-0 partial-looped interfaces across k in {{2,4,6,8}} + multi-cut r=1..4 [{time.time()-t0:.2f}s]", flush=True)


# ==============================================================================
# SECTION 2: Proposition 1.3 (Threshold Sharpness + D_{10,heal}) & Corollary 1.4
# ==============================================================================
def build_exact_threshold_s3(k_cut):
    check(k_cut >= 4 and k_cut % 2 == 0, "k_cut must be even >= 4")
    r = k_cut // 2 - 1
    if r == 1:
        sg = [1, -1, 1, 1, 1]
        gl = [((0, 0), (1, 0), (0, 1, 2))]
        for f in (1, 2, 3):
            w = 1 + f
            gl += [((w, 2), (w, 3), (0, 2, 1)), ((0, f), (w, 0), (0, 2, 1)), ((w, 1), (1, f), (0, 1, 2))]
        return len(sg), sg, gl

    sg = [1] * r + [-1] * r
    gl = []
    pw_all = (2, 1, 0) if r == 2 else (0, 2, 1)
    for i in range(r - 1):
        gl += [((i, 3), (i + 1, 2), pw_all), ((r + i, 3), (r + i + 1, 2), pw_all)]
    gl.append(((0, 2), (r, 2), (0, 1, 2)))
    for i in range(1, r - 1):
        gl.append(((i, 1), (r + i, 1), (0, 1, 2)))
    gl.append(((r - 1, 3), (2 * r - 1, 3), (0, 1, 2)))
    for bi in (0, r - 1):
        w0 = len(sg)
        sg.append(1)
        gl += [((w0, 2), (w0, 3), (0, 2, 1)), ((bi, 0), (w0, 0), (0, 2, 1)), ((w0, 1), (r + bi, 0), (0, 1, 2))]
        w1 = len(sg)
        sg.append(1)
        gl += [((w1, 2), (w1, 3), (0, 2, 1)), ((bi, 1), (w1, 0), (2, 1, 0)), ((w1, 1), (r + bi, 1), (2, 0, 1))]
    for i in range(1, r - 1):
        wm = len(sg)
        sg.append(1)
        gl += [((wm, 2), (wm, 3), (0, 2, 1)), ((i, 0), (wm, 0), (2, 1, 0)), ((wm, 1), (r + i, 0), (2, 0, 1))]
    return len(sg), sg, gl


def verify_section2_sharpness_and_star_mass():
    t0 = time.time()
    print("[2/4] Verifying Prop 1.3 (all-even-k threshold S^3 family + D_{10,heal}) & Cor 1.4 (unpinned 4-loop star mass)...", flush=True)

    # 2a. Exact-threshold S^3 family for all even k in {4, 6, ..., 20}
    for kc in range(4, 22, 2):
        Nk, sk, gk = build_exact_threshold_s3(kc)
        check(Nk == (3 * kc) // 2 - 1, "Threshold S^3 size formula")
        rk = check_closed_3manifold(Nk, sk, gk, check_pi1=True)
        check(rk is not None and rk[2] == 0 and rk[3] == () and rk[4] is True, f"M_{kc}^sharp S^3 check failed: {rk}")
        if kc == 4:
            check(rk[0] == 3 and rk[1] == 8, f"M_4^sharp (V,E) mismatch: {rk}")
        else:
            check(rk[0] == 1 and rk[1] == (3 * kc) // 2, f"M_{kc}^sharp 1-vertex (V,E) mismatch: {rk}")
        # Verify cut structure: r = kc//2 - 1 tets in V_A, r in V_B, m = kc//2 + 1 self-loops, d = kc//2 - 1 direct edges
        r = kc // 2 - 1
        va, vb = set(range(r)), set(range(r, 2 * r))
        loops_w = set(range(2 * r, Nk))
        check(len(loops_w) == kc // 2 + 1, "Loop count m = k/2 + 1")
        direct_cnt = sum(1 for (u, _), (v, _), _ in gk if (u in va and v in vb) or (u in vb and v in va))
        check(direct_cnt == kc // 2 - 1, "Direct edge count d = k/2 - 1")
        if r >= 3:
            # Verify the closed-form E = 3r + 3 1-simplex partition in Proposition 1.3(1)'s all-k proof
            ufe_s = list(range(6 * Nk))
            esgn_s = [1] * (6 * Nk)

            def efs(x):
                s = 1
                while ufe_s[x] != x:
                    s *= esgn_s[x]
                    x = ufe_s[x]
                return x, s

            for (ta, fa), (tb, fb), p in gk:
                u_vs = FACE_VERTS[fa]
                v_img = tuple(FACE_VERTS[fb][p[q]] for q in range(3))
                for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                    eu, su = EDGE_INDEX[(u_vs[i1], u_vs[i2])]
                    ev, sv = EDGE_INDEX[(v_img[i1], v_img[i2])]
                    ru, sru = efs(6 * ta + eu)
                    rv, srv = efs(6 * tb + ev)
                    if ru != rv:
                        ufe_s[rv] = ru
                        esgn_s[rv] = su * sv * sru * srv

            def same_dir(t1, e1, s1, t2, e2, s2):
                r1, sr1 = efs(6 * t1 + e1)
                r2, sr2 = efs(6 * t2 + e2)
                return r1 == r2 and (s1 * sr1 == s2 * sr2)

            for i in range(r):
                check(same_dir(0, 0, 1, i, 0, 1) and same_dir(0, 0, 1, r + i, 0, 1), "Spine edge S mismatch")
            check(same_dir(0, 1, -1, 0, 5, 1) and same_dir(0, 5, 1, 1, 2, -1), "a_0 seam edge mismatch")
            for i in range(1, r - 1):
                check(same_dir(i, 1, 1, i + 1, 2, 1), f"a_{i} seam edge mismatch")
            check(same_dir(r - 1, 1, -1, r - 1, 5, 1), "c_{r-1} cap edge mismatch")
            check(
                same_dir(0, 3, -1, 0, 4, -1) and same_dir(0, 3, -1, 1, 4, -1) and same_dir(0, 3, -1, 1, 5, -1),
                "l_0 weld-loop edge mismatch",
            )
            for i in range(1, r - 2):
                check(same_dir(i, 3, -1, i + 1, 4, -1) and same_dir(i, 3, -1, i + 1, 5, -1), f"l_{i} weld-loop edge mismatch")
            check(same_dir(r - 2, 3, 1, r - 1, 3, 1) and same_dir(r - 2, 3, 1, r - 1, 4, 1), "l_{r-2} weld-loop edge mismatch")
            distinct_named_roots = (
                {efs(0)[0], efs(2)[0], efs(1)[0], efs(6 * (r - 1) + 1)[0]}
                | {efs(6 * i + 1)[0] for i in range(1, r - 1)}
                | {efs(6 * i + 3)[0] for i in range(r - 1)}
                | {efs(6 * w + 0)[0] for w in range(2 * r, Nk)}
            )
            check(len(distinct_named_roots) == 3 * r + 3, "Named 3r+3 1-simplices not pairwise distinct")

    # 2b. Explicit N = 10 torsion-healing S^3 witness D_{10,heal} splicing D_{6,95} across (3, 1) 4-cut to tet 6
    p17 = json.loads((WORKLOGS_DIR / "exact-euler-sphere-probabilities-n1-7.json").read_text())
    fm95 = next(r["face_mates"] for r in p17["pairings"] if r["N"] == 6 and r["pairing"] == 95)
    signs_heal = [1] * 10
    gls_heal = [
        ((7, 2), (7, 3), (0, 2, 1)), ((8, 2), (8, 3), (0, 2, 1)), ((9, 2), (9, 3), (0, 2, 1)),
        ((0, 3), (7, 0), (0, 2, 1)), ((6, 1), (7, 1), (0, 2, 1)), ((6, 2), (8, 1), (0, 2, 1)),
        ((6, 3), (9, 1), (0, 2, 1)), ((0, 2), (6, 0), (2, 1, 0)), ((2, 0), (8, 0), (0, 2, 1)),
        ((3, 0), (9, 0), (0, 2, 1)), ((0, 0), (1, 0), (2, 1, 0)), ((0, 1), (1, 1), (1, 0, 2)),
        ((1, 2), (4, 0), (2, 1, 0)), ((2, 1), (4, 1), (1, 0, 2)), ((2, 2), (4, 2), (2, 1, 0)),
        ((3, 1), (4, 3), (0, 2, 1)), ((1, 3), (5, 0), (1, 0, 2)), ((2, 3), (5, 1), (2, 1, 0)),
        ((3, 2), (5, 2), (2, 1, 0)), ((3, 3), (5, 3), (1, 0, 2)),
    ]
    res_heal = check_closed_3manifold(10, signs_heal, gls_heal, check_pi1=True)
    check(res_heal == (2, 12, 0, (), True), f"D_{{10,heal}} S^3 check failed: {res_heal}")
    # Verify that the 10 internal edges on V_A = {0..5} in gls_heal match D_{6,95} \ {(0,2)<->(2,0), (0,3)<->(3,0)}
    int_va = {
        (min(4 * u + fu, 4 * v + fv), max(4 * u + fu, 4 * v + fv))
        for (u, fu), (v, fv), _ in gls_heal if u < 6 and v < 6
    }
    orig_95 = {(h, fm95[h]) for h in range(24) if h < fm95[h]}
    check(orig_95 - int_va == {(2, 8), (3, 12)} and len(int_va) == 10, "D_{10,heal} V_A subgraph mismatch with D_{6,95}")

    # 2c. Exact unpinned 4-loop star count across all (2N - 1)!! Euler matchings for N = 6, 7, 8
    expected_star = {
        6: (6, 3),     # (sum S(tau), |M_*(N)|)
        7: (56, 42),
        8: (552, 512),
    }
    for N in (6, 7, 8):
        L = 2 * N
        sum_s = 0
        cnt_mstar = 0
        for pairs in gen_matchings(list(range(L))):
            mate = [0] * L
            for a, b in pairs:
                mate[a] = b
                mate[b] = a
            stars = 0
            for i in range(L):
                j = mate[i]
                if i < j and 6 <= j - i <= L - 6:
                    if (
                        mate[(i - 1) % L] == (i - 2) % L
                        and mate[(i + 1) % L] == (i + 2) % L
                        and mate[(j - 1) % L] == (j - 2) % L
                        and mate[(j + 1) % L] == (j + 2) % L
                    ):
                        arc1 = set(range(i + 3, j - 2))
                        if any(mate[x] not in arc1 for x in arc1):
                            stars += 1
            if stars > 0:
                cnt_mstar += 1
                sum_s += stars
                # Verify every tau in M_*(N) induces an all-looped 4-cut
                pos_to_tet = [None] * L
                seen = [False] * L
                tid = 0
                for ii in range(L):
                    if not seen[ii]:
                        jj = mate[ii]
                        seen[ii] = seen[jj] = True
                        pos_to_tet[ii] = (tid, 0)
                        pos_to_tet[jj] = (tid, 2)
                        tid += 1
                fm_m = [0] * (4 * N)
                for pos in range(L):
                    t1, o1 = pos_to_tet[pos]
                    t2, o2 = pos_to_tet[(pos + 1) % L]
                    h1, h2 = 4 * t1 + o1 + 1, 4 * t2 + o2
                    fm_m[h1], fm_m[h2] = h2, h1
                check(detect_all_looped_4cut(N, fm_m), f"M_*({N}) matching missing all-looped 4-cut")
        m = N - 4
        m0 = (2 * m - 3) * double_fact(2 * m - 3) - sum(
            double_fact(2 * a - 1) * double_fact(2 * m - 3 - 2 * a) for a in range(1, m - 1)
        )
        check(sum_s == N * m0, f"First-moment identity failed at N={N}: {sum_s} vs {N * m0}")
        check((sum_s, cnt_mstar) == expected_star[N], f"Unpinned star counts mismatch at N={N}: {(sum_s, cnt_mstar)}")

    print(f"      -> Verified M_k^sharp (k=4..20), D_{{10,heal}} S^3 witness, and exact M_*(N) counts (3, 42, 512) [{time.time()-t0:.2f}s]", flush=True)


# ==============================================================================
# SECTION 3: Theorem 2 (Zero-Search Planar Bipartite S^3 & N <= 8 Dichotomy)
# ==============================================================================
def find_planar_embedding_2colored(N, fm):
    """
    Find a genus-0 rotation system for a connected loop-free bipartite 4-regular
    multigraph `fm`, verify Lemma 2.1 (N + 2 even-cycle 2-colorable faces, >= 4 bigons),
    and return (col_LR, cyc_aligned) or None if nonplanar.
    """
    col = {0: 0}
    q = [0]
    while q:
        u = q.pop()
        for f in range(4):
            v = fm[4 * u + f] // 4
            if v not in col:
                col[v] = 1 - col[u]
                q.append(v)
            else:
                check(col[v] != col[u], "Graph passed to find_planar_embedding_2colored is not bipartite")
    check(len(col) == N, "Graph is disconnected")

    # Verify 2-vertex-connectivity (Lemma 2.1(1))
    for cut_w in range(N):
        start = 1 if cut_w == 0 else 0
        vis = {start}
        st = [start]
        while st:
            x = st.pop()
            for f in range(4):
                y = fm[4 * x + f] // 4
                if y != cut_w and y not in vis:
                    vis.add(y)
                    st.append(y)
        check(len(vis) == N - 1, f"Cut-vertex {cut_w} found in connected 4-regular bipartite graph")

    rot = [None] * N
    nxt_dart = [-1] * (4 * N)
    found = []

    def search_rot(u):
        if found:
            return
        if u == N:
            seen = [False] * (4 * N)
            faces = []
            dart_right_face = [0] * (4 * N)
            for h in range(4 * N):
                if not seen[h]:
                    fid = len(faces)
                    f_darts = []
                    cur = h
                    while not seen[cur]:
                        seen[cur] = True
                        f_darts.append(cur)
                        dart_right_face[cur] = fid
                        cur = nxt_dart[fm[cur]]
                    faces.append(f_darts)
            if len(faces) == N + 2:
                found.append(([r[:] for r in rot], faces, dart_right_face))
            return

        h0 = 4 * u
        rest = [4 * u + 1, 4 * u + 2, 4 * u + 3]
        perms = list(itertools.permutations(rest))
        if u == 0:
            perms = [p for p in perms if p[0] < p[2]]
        for p in perms:
            cyc = [h0, p[0], p[1], p[2]]
            rot[u] = cyc
            for k in range(4):
                nxt_dart[cyc[k]] = cyc[(k + 1) % 4]
            if u >= 3:
                vis_d = [False] * (4 * N)
                closed_f = 0
                for hd in range(4 * (u + 1)):
                    if not vis_d[hd]:
                        cur = hd
                        while cur < 4 * (u + 1) and not vis_d[cur]:
                            vis_d[cur] = True
                            m = fm[cur]
                            if m >= 4 * (u + 1):
                                cur = -1
                                break
                            cur = nxt_dart[m]
                        if cur == hd:
                            closed_f += 1
                if closed_f + 4 * (N - 1 - u) < N + 2:
                    continue
            search_rot(u + 1)
            if found:
                return
        for k in range(4):
            nxt_dart[4 * u + k] = -1

    search_rot(0)
    if not found:
        return None

    rot_cw, faces, dart_right_face = found[0]
    # Check Lemma 2.1(2) properties on planar faces
    check(all(len(f) >= 2 and len(f) % 2 == 0 for f in faces), "Odd-length or 1-gon planar face")
    check(sum(4 - len(f) for f in faces) == 8, "Planar 4-regular sum(4 - deg(f)) == 8 failed")
    check(sum(1 for f in faces if len(f) == 2) >= 4, "Fewer than 4 bigon faces")

    dart_left_face = [dart_right_face[fm[h]] for h in range(4 * N)]
    f_adj = defaultdict(set)
    for h in range(4 * N):
        f1, f2 = dart_left_face[h], dart_right_face[h]
        check(f1 != f2, "Bridge face self-adjacency in 2-connected planar map")
        f_adj[f1].add(f2)
        f_adj[f2].add(f1)
    f_col = {0: 0}
    qf = [0]
    while qf:
        fa = qf.pop()
        for fb in f_adj[fa]:
            if fb not in f_col:
                f_col[fb] = 1 - f_col[fa]
                qf.append(fb)
            else:
                check(f_col[fb] != f_col[fa], "Planar dual not 2-colorable")

    cyc_aligned = []
    for w in range(N):
        c0, c1, c2, c3 = rot_cw[w]
        if col[w] == 0:
            seq = [c0, c1, c2, c3]
            if f_col[dart_right_face[seq[0]]] != 1:
                seq = [c1, c2, c3, c0]
            check([f_col[dart_right_face[seq[k]]] for k in range(4)] == [1, 0, 1, 0], "V_L sector coloring")
        else:
            seq = [c0, c3, c2, c1]
            if f_col[dart_left_face[seq[0]]] != 1:
                seq = [seq[1], seq[2], seq[3], seq[0]]
            check([f_col[dart_left_face[seq[k]]] for k in range(4)] == [1, 0, 1, 0], "V_R sector coloring")
        cyc_aligned.append(tuple(seq))
    return col, cyc_aligned


def build_and_verify_m_can(N, fm, col, cyc_aligned):
    def parity4(p):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j])
        return -1 if (inv & 1) else 1

    # Count straight-ahead geodesic circuits c_med(D)
    opp = {}
    for w in range(N):
        c = cyc_aligned[w]
        opp[c[0]], opp[c[2]] = c[2], c[0]
        opp[c[1]], opp[c[3]] = c[3], c[1]
    vis_e = set()
    c_med = 0
    for h in range(4 * N):
        e = (min(h, fm[h]), max(h, fm[h]))
        if e not in vis_e:
            c_med += 1
            cur = h
            while True:
                ec = (min(cur, fm[cur]), max(cur, fm[cur]))
                if ec in vis_e:
                    break
                vis_e.add(ec)
                cur = opp[fm[cur]]

    # Verify bit_0 invariance across every edge in model coordinates
    dart_to_model = {cyc_aligned[w][a]: (w, a) for w in range(N) for a in range(4)}
    uf_mod = list(range(4 * N))

    def fmod(x):
        while uf_mod[x] != x:
            x = uf_mod[x]
        return x

    for h in range(4 * N):
        if h < fm[h]:
            u, a = dart_to_model[h]
            v, b = dart_to_model[fm[h]]
            check((a ^ b) in (0, 2), "Model bit_0(a ^ b) == 0 violated")
            for r in (1, 2, 3):
                uf_mod[fmod(4 * v + (b ^ r))] = fmod(4 * u + (a ^ r))
    for w in range(N):
        check(len({fmod(4 * w + c) for c in range(4)}) == 4, "4-corner distinctness on Delta_w violated")

    # Build actual gluings on original `fm` numbering
    signs = [0] * N
    corner_role_on_fm = {}
    for w in range(N):
        pi_w = [h % 4 for h in cyc_aligned[w]]
        base_sgn = 1 if col[w] == 0 else -1
        signs[w] = base_sgn * parity4(pi_w)
        for f_m in range(4):
            f_act = pi_w[f_m]
            corner_role_on_fm[(w, f_act)] = {pi_w[c_m]: role for c_m, role in ROLE_TABLE[f_m].items()}

    gluings = []
    for h in range(4 * N):
        m = fm[h]
        if h < m:
            u, fu = h // 4, h % 4
            v, fv = m // 4, m % 4
            rmap_u = corner_role_on_fm[(u, fu)]
            rmap_v = corner_role_on_fm[(v, fv)]
            inv_v = {role: c_v for c_v, role in rmap_v.items()}
            u_vs = FACE_VERTS[fu]
            v_vs = FACE_VERTS[fv]
            v_pos = {c_v: idx for idx, c_v in enumerate(v_vs)}
            perm = tuple(v_pos[inv_v[rmap_u[u_vs[i]]]] for i in range(3))
            gluings.append(((u, fu), (v, fv), perm))

    # Recover clockwise rotations from the native face pairings and one root cycle.
    def start_at_zero(cycle):
        i = cycle.index(0)
        return cycle[i:] + cycle[:i]

    clockwise = []
    for w, darts in enumerate(cyc_aligned):
        faces = tuple(h % 4 for h in darts)
        clockwise.append(start_at_zero(faces if col[w] == 0 else faces[::-1]))

    neighbours = [[] for _ in range(N)]
    for (u, fu), (v, fv), perm in gluings:
        transport = [fv] * 4
        for i, face in enumerate(FACE_VERTS[fu]):
            transport[face] = FACE_VERTS[fv][perm[i]]
        neighbours[u].append((v, transport))
        neighbours[v].append((u, [transport.index(face) for face in range(4)]))

    recovered = {0: clockwise[0]}
    todo = [0]
    while todo:
        u = todo.pop()
        for v, transport in neighbours[u]:
            candidate = start_at_zero(tuple(transport[f] for f in reversed(recovered[u])))
            if v in recovered:
                check(recovered[v] == candidate, "Clockwise transports disagree on a circuit")
            else:
                recovered[v] = candidate
                todo.append(v)
    check([recovered.get(w) for w in range(N)] == clockwise, "Plane rotations were not recovered")

    res = check_closed_3manifold(N, signs, gluings, check_pi1=True)
    check(res is not None and res[2] == 0 and res[3] == () and res[4] is True, f"M_can S^3 failed: {res}")
    check(res[0] == 2 + c_med and res[1] == N + 2 + c_med, f"M_can (V,E) formula failed: {res} vs c_med={c_med}")


def verify_section3_planar_bipartite_theorem():
    t0 = time.time()
    print("[3/4] Verifying Theorem 2 (Klein V_4 XOR role table, M_can(D) on all 27 planar pairings + N=10,12,14, and N<=8 dichotomy)...", flush=True)

    # 3a. Verify Klein four-group XOR law RD(f)=f^1, RB(f)=f^2, BD(f)=f^3 and cyclic order (RD->RB->BD)
    for fm_i in range(4):
        check(ROLE_TABLE[fm_i] == {fm_i ^ 1: "RD", fm_i ^ 2: "RB", fm_i ^ 3: "BD"}, "Klein V_4 role law mismatch")
        cyc_roles = tuple(ROLE_TABLE[fm_i][c] for c in FACE_VERTS[fm_i])
        check(cyc_roles in (("RD", "RB", "BD"), ("RB", "BD", "RD"), ("BD", "RD", "RB")), f"Face {fm_i} cyclic role order mismatch: {cyc_roles}")

    # 3b. Complete N <= 8 census check across all 35 loop-free bipartite pairings (out of all 2,136 pairings)
    p17 = json.loads((WORKLOGS_DIR / "exact-euler-sphere-probabilities-n1-7.json").read_text())
    n8_data = json.loads((WORKLOGS_DIR / "euler-matching-support-n8-pairings.json").read_text())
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
    all_census = []
    for r in p17["pairings"]:
        N, pid, fm = r["N"], r["pairing"], r["face_mates"]
        hs3 = r["sphere_all"] > 0
        zhs = True if hs3 else any(h["free_rank"] == 0 and not h["invariant_factors"] for h in neg_hom[(N, pid)]["homology_histogram"])
        qhs = True if hs3 else any(h["free_rank"] == 0 for h in neg_hom[(N, pid)]["homology_histogram"])
        all_census.append((N, pid, fm, hs3, zhs, qhs))
    for r in n8_data["pairings"]:
        N, pid, fm = 8, r["pairing"], r["face_mates"]
        hs3 = bool(n8_ck[pid]["witness_isosig"])
        zhs = True if hs3 else any(h["free_rank"] == 0 and not h["invariant_factors"] for h in neg_hom[(N, pid)]["homology_histogram"])
        qhs = True if hs3 else any(h["free_rank"] == 0 for h in neg_hom[(N, pid)]["homology_histogram"])
        all_census.append((N, pid, fm, hs3, zhs, qhs))
    check(len(all_census) == 2136, f"Expected 2136 N<=8 pairings, got {len(all_census)}")

    all_torsion_obstructed = {(N, pid) for N, pid, _, _, zhs, qhs in all_census if qhs and not zhs}
    check(
        all_torsion_obstructed == {(6, 95), (8, 1477), (8, 1501), (8, 1536), (8, 1551), (8, 1624), (8, 1634)},
        f"Unexpected torsion-obstructed census set: {all_torsion_obstructed}",
    )

    planar_bip = []
    nonplanar_bip = []
    for N, pid, fm, hs3, zhs, qhs in all_census:
        if any(fm[h] // 4 == h // 4 for h in range(4 * N)):
            continue
        col = {0: 0}
        q = [0]
        bip = True
        while q:
            u = q.pop()
            for f in range(4):
                v = fm[4 * u + f] // 4
                if v not in col:
                    col[v] = 1 - col[u]
                    q.append(v)
                elif col[v] == col[u]:
                    bip = False
        if not bip:
            continue
        emb = find_planar_embedding_2colored(N, fm)
        if emb is not None:
            planar_bip.append((N, pid))
            check(hs3 and zhs and qhs, f"Planar bipartite {(N, pid)} marked non-S^3 in census")
            build_and_verify_m_can(N, fm, emb[0], emb[1])
        else:
            nonplanar_bip.append((N, pid, hs3, zhs, qhs))

    check(len(planar_bip) == 27 and len(nonplanar_bip) == 8, f"Expected 27 planar + 8 nonplanar, got {len(planar_bip)}, {len(nonplanar_bip)}")
    nonplanar_ids = {(N, pid) for N, pid, _, _, _ in nonplanar_bip}
    check(nonplanar_ids == all_torsion_obstructed | {(8, 1625)}, f"Nonplanar bipartite set mismatch: {nonplanar_ids}")
    k44_groups = {(h["free_rank"], tuple(h["invariant_factors"])) for h in neg_hom[(8, 1634)]["homology_histogram"]}
    expected_k44 = {
        (0, (2,)), (0, (2, 2)), (0, (2, 2, 2)), (0, (3,)), (0, (6,)), (0, (8,)),
        (1, ()), (1, (2, 2)), (1, (3,)), (1, (5,)), (2, (2,)), (3, ()),
    }
    check(k44_groups == expected_k44, f"K_{{4,4}} (1634) H_1 group set mismatch: {k44_groups}")

    # 3c. Verify M_can(D) on non-census N = 10, 12, 14 planar 4-regular bipartite bigon-necklace multigraphs
    for N_ring in (10, 12, 14):
        fm_ring = [0] * (4 * N_ring)
        for u in range(0, N_ring, 2):
            vp = (u + 1) % N_ring
            vm = (u - 1) % N_ring
            pairs_u = [(4 * u + 0, 4 * vp + 0), (4 * u + 1, 4 * vp + 1), (4 * u + 2, 4 * vm + 2), (4 * u + 3, 4 * vm + 3)]
            for a, b in pairs_u:
                fm_ring[a], fm_ring[b] = b, a
        col_ring = {w: (w & 1) for w in range(N_ring)}
        cyc_ring = [tuple(4 * w + k for k in range(4)) for w in range(N_ring)]
        # Independently verify planar face count F == N_ring + 2 on the clockwise rotation system
        nxt_cw = [0] * (4 * N_ring)
        for w in range(N_ring):
            cw = [4 * w + 0, 4 * w + 1, 4 * w + 2, 4 * w + 3] if (w % 2 == 0) else [4 * w + 0, 4 * w + 3, 4 * w + 2, 4 * w + 1]
            for k in range(4):
                nxt_cw[cw[k]] = cw[(k + 1) % 4]
        seen_d = [False] * (4 * N_ring)
        n_faces_ring = 0
        for hd in range(4 * N_ring):
            if not seen_d[hd]:
                n_faces_ring += 1
                cur = hd
                while not seen_d[cur]:
                    seen_d[cur] = True
                    cur = nxt_cw[fm_ring[cur]]
        check(n_faces_ring == N_ring + 2, f"Planar ring face count mismatch at N={N_ring}: {n_faces_ring}")
        build_and_verify_m_can(N_ring, fm_ring, col_ring, cyc_ring)

    print(f"      -> Verified M_can(D) on 27/27 census planar pairings + N=10,12,14 rings & 7/8 nonplanar torsion dichotomy [{time.time()-t0:.2f}s]", flush=True)


# ==============================================================================
# SECTION 4: Theorem 3 (N = 10 Crown Pairing K_{5,5} \ M_5 Exhaustive Census)
# ==============================================================================
def verify_section4_crown10_obstruction():
    t0 = time.time()
    print("[4/4] Verifying Theorem 3 (exhaustive N = 10 crown pairing K_{5,5} \\ M_5: |Aut|=240, mass=4384, 3296 completions)...", flush=True)

    N = 10
    crown_edges = [(u, 5 + v) for u in range(5) for v in range(5) if u != v]
    slots = [0] * N
    fm = [0] * (4 * N)
    for u, v in crown_edges:
        h1, h2 = 4 * u + slots[u], 4 * v + slots[v]
        slots[u] += 1
        slots[v] += 1
        fm[h1], fm[h2] = h2, h1

    # 4a. Exact Euler circuit count e(D_{10,crown}) across all 3^10 = 59,049 vertex transition systems
    TRANS = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))
    e_crown = 0
    int_mate = [0] * 40
    for t_choice in itertools.product(range(3), repeat=10):
        for u, tc in enumerate(t_choice):
            (a, b), (c, d) = TRANS[tc]
            int_mate[4 * u + a] = 4 * u + b
            int_mate[4 * u + b] = 4 * u + a
            int_mate[4 * u + c] = 4 * u + d
            int_mate[4 * u + d] = 4 * u + c
        cur = 0
        steps = 0
        while True:
            cur = int_mate[fm[cur]]
            steps += 1
            if cur == 0:
                break
        if steps == 20:
            e_crown += 1
    check(e_crown == 26304, f"Expected e(D_{{10,crown}})=26304, got {e_crown}")

    # 4b. Full automorphism group |Aut(D_{10,crown})| = 240 and 20 sign-vector orbits
    def perm_parity(p):
        inv = sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])
        return -1 if (inv & 1) else 1

    nb_to_face = [{} for _ in range(N)]
    for u in range(N):
        for f in range(4):
            nb_to_face[u][fm[4 * u + f] // 4] = f
    check(all(len(d) == 4 for d in nb_to_face), "Crown10 must be simple 4-regular")

    L_set, R_set = list(range(5)), list(range(5, 10))
    auts = []
    for swap in (False, True):
        for pL in itertools.permutations(R_set if swap else L_set):
            for pR in itertools.permutations(L_set if swap else R_set):
                tmap = [0] * N
                for u, img in zip(L_set, pL):
                    tmap[u] = img
                for v, img in zip(R_set, pR):
                    tmap[v] = img
                if any(tmap[v] not in nb_to_face[tmap[u]] for u in L_set for v in nb_to_face[u]):
                    continue
                fperms = [tuple(nb_to_face[tmap[u]][tmap[fm[4 * u + f] // 4]] for f in range(4)) for u in range(N)]
                flips = [perm_parity(pi) for pi in fperms]
                auts.append((tuple(tmap), tuple(fperms), tuple(flips)))
    check(len(auts) == 240, f"Expected |Aut|=240, got {len(auts)}")
    check((4 * N * e_crown) // len(auts) == 4384 and (4 * N * e_crown) % len(auts) == 0, "Rooted matching mass != 4384")

    seen_signs = set()
    sign_reps = []
    for sbits in itertools.product((1, -1), repeat=N - 1):
        svec = (1,) + sbits
        if svec in seen_signs:
            continue
        orbit = set()
        for tmap, _, flips in auts:
            img = [0] * N
            for u in range(N):
                img[tmap[u]] = svec[u] * flips[u]
            if img[0] == -1:
                img = [-x for x in img]
            orbit.add(tuple(img))
        seen_signs.update(orbit)
        sign_reps.append((svec, len(orbit)))
    check(len(sign_reps) == 20 and sum(sz for _, sz in sign_reps) == 512, "Sign orbit partition != 20 orbits summing to 512")

    # 4c. Order the 20 edges to close 4-cycles and degree-4 vertices early, with precomputed slice-copy DFS
    pairs = [(h // 4, h % 4, fm[h] // 4, fm[h] % 4) for h in range(4 * N) if h < fm[h]]
    rem = list(pairs)
    ordered = []
    vis = {0}
    cnt = Counter()
    adj_cur = [set() for _ in range(N)]
    while rem:
        def score(i):
            u, _, v, _ = rem[i]
            c4 = sum(1 for w1 in adj_cur[u] for w2 in adj_cur[v] if w2 in adj_cur[w1])
            return ((u in vis) + (v in vis), (cnt[u] == 3) + (cnt[v] == 3), c4, cnt[u] + cnt[v])
        bi = max(range(len(rem)), key=score)
        p = rem.pop(bi)
        ordered.append(p)
        vis.update((p[0], p[2]))
        cnt[p[0]] += 1
        cnt[p[2]] += 1
        adj_cur[p[0]].add(p[2])
        adj_cur[p[2]].add(p[0])

    M = 20
    v_max = 4
    e_max = 14
    step_ops = []
    for u, fu, v, fv in ordered:
        u_vs = FACE_VERTS[fu]
        ops_by_parity = []
        for perms in (EVEN_PERMS, ODD_PERMS):
            plist = []
            for p in perms:
                v_img = tuple(FACE_VERTS[fv][p[k]] for k in range(3))
                e_triples = []
                for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                    eu, su = EDGE_INDEX[(u_vs[i1], u_vs[i2])]
                    ev, sv = EDGE_INDEX[(v_img[i1], v_img[i2])]
                    e_triples.append((6 * u + eu, 6 * v + ev, su * sv))
                c_pairs = tuple((4 * u + u_vs[k], 4 * v + v_img[k]) for k in range(3))
                t_ops = []
                for k in range(3):
                    tu, tv = 4 * u + u_vs[k], 4 * v + v_img[k]
                    sA, sB = 4 * tu + fu, 4 * tv + fv
                    lk = tuple((4 * tu + u_vs[k2], 4 * tv + v_img[k2]) for k2 in range(3) if k2 != k)
                    t_ops.append((tu, tv, sA, sB, lk[0][0], lk[0][1], lk[1][0], lk[1][1]))
                plist.append((p, tuple(e_triples), c_pairs, tuple(t_ops)))
            ops_by_parity.append(tuple(plist))
        step_ops.append((u, fu, v, fv, ops_by_parity[0], ops_by_parity[1]))

    total_weighted_mfd = 0
    h1_counts = Counter()
    witness_z3 = None
    witness_z4x4 = None

    for signs, orb_sz in sign_reps:
        init_ns = [-1] * 160
        init_ps = [-1] * 160
        for w in range(N):
            for c in range(4):
                T = 4 * w + c
                (f0, _, _), (f1, _, _), (f2, _, _) = TRI_CYCLE_POS[(c, signs[w])]
                s0, s1, s2 = 4 * T + f0, 4 * T + f1, 4 * T + f2
                init_ns[s0], init_ns[s1], init_ns[s2] = s1, s2, s0
                init_ps[s1], init_ps[s2], init_ps[s0] = s0, s1, s2

        step_plist = [ev_ops if signs[u] != signs[v] else od_ops for (u, fu, v, fv, ev_ops, od_ops) in step_ops]
        chosen = [None] * M

        def dfs(step, v_cnt, e_cnt, closed_e, ufv, ufe, esgn, eopen, uft, tcnt, teint, tv2d, tb, uflv, ns, ps):
            nonlocal total_weighted_mfd, witness_z3, witness_z4x4
            if step == M:
                if e_cnt != N + v_cnt:
                    return
                gls = [((u, fu), (v, fv), chosen[i]) for i, (u, fu, v, fv) in enumerate(ordered)]
                res = check_closed_3manifold(N, signs, gls, check_pi1=False)
                check(res is not None, "Leaf passed incremental link solver yet failed check_closed_3manifold")
                total_weighted_mfd += orb_sz
                h1_counts[(res[2], res[3])] += orb_sz
                if res[2] == 0 and res[3] == (3,) and witness_z3 is None:
                    witness_z3 = (signs, gls)
                if res[2] == 0 and res[3] == (4, 4) and witness_z4x4 is None:
                    witness_z4x4 = (signs, gls)
                return

            rem_after = M - (step + 1)
            for p, e_triples, c_pairs, t_ops in step_plist[step]:
                ufe2 = ufe[:]
                esgn2 = esgn[:]
                eopen2 = eopen[:]
                ne_cnt = e_cnt
                nclosed_e = closed_e
                ok = True
                for x0, y0, s_prod in e_triples:
                    x, sru = x0, 1
                    while ufe2[x] != x:
                        sru *= esgn2[x]
                        x = ufe2[x]
                    y, srv = y0, 1
                    while ufe2[y] != y:
                        srv *= esgn2[y]
                        y = ufe2[y]
                    rel = s_prod * sru * srv
                    if x == y:
                        if rel != 1:
                            ok = False
                            break
                        eopen2[x] -= 2
                        if eopen2[x] == 0:
                            nclosed_e += 1
                    else:
                        ufe2[y] = x
                        esgn2[y] = rel
                        eopen2[x] += eopen2[y] - 2
                        ne_cnt -= 1
                        if eopen2[x] == 0:
                            nclosed_e += 1
                if not ok or ne_cnt < 11 or (ne_cnt - 3 * rem_after > e_max):
                    continue

                ufv2 = ufv[:]
                nv_cnt = v_cnt
                for a, b in c_pairs:
                    while ufv2[a] != a:
                        a = ufv2[a]
                    while ufv2[b] != b:
                        b = ufv2[b]
                    if a != b:
                        ufv2[b] = a
                        nv_cnt -= 1
                if (
                    nclosed_e + (1 if rem_after > 0 else 0) > 10 + (nv_cnt if nv_cnt < v_max else v_max)
                    or (nv_cnt - 3 * rem_after > v_max)
                    or abs((ne_cnt - nv_cnt) - 10) > 3 * rem_after
                ):
                    continue

                uft2 = uft[:]
                tcnt2 = tcnt[:]
                teint2 = teint[:]
                tv2d2 = tv2d[:]
                tb2 = tb[:]
                uflv2 = uflv[:]
                ns2 = ns[:]
                ps2 = ps[:]
                for tu, tv, sA, sB, la1, la2, lb1, lb2 in t_ops:
                    pA, nA = ps2[sA], ns2[sA]
                    pB, nB = ps2[sB], ns2[sB]
                    if nA == sA and nB == sB:
                        db = -2
                    elif nA == sA:
                        db = -1
                        ns2[pB] = nB
                        ps2[nB] = pB
                    elif nB == sB:
                        db = -1
                        ns2[pA] = nA
                        ps2[nA] = pA
                    elif nB == sA and nA == sB:
                        db = -1
                    elif nB == sA:
                        db = 0
                        ns2[pB] = nA
                        ps2[nA] = pB
                    elif nA == sB:
                        db = 0
                        ns2[pA] = nB
                        ps2[nB] = pA
                    else:
                        cur = nA
                        while cur != sB and cur != sA:
                            cur = ns2[cur]
                        db = 1 if cur == sB else -1
                        ns2[pA] = nB
                        ps2[nB] = pA
                        ns2[pB] = nA
                        ps2[nA] = pB
                    ns2[sA] = ns2[sB] = -1
                    ps2[sA] = ps2[sB] = -1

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
                        tb2[ru] += tb2[rv] + db
                    else:
                        teint2[ru] += 1
                        tb2[ru] += db

                    l1, l2 = la1, la2
                    while uflv2[l1] != l1:
                        l1 = uflv2[l1]
                    while uflv2[l2] != l2:
                        l2 = uflv2[l2]
                    if l1 != l2:
                        uflv2[l2] = l1
                        tv2d2[ru] -= 1

                    l1, l2 = lb1, lb2
                    while uflv2[l1] != l1:
                        l1 = uflv2[l1]
                    while uflv2[l2] != l2:
                        l2 = uflv2[l2]
                    if l1 != l2:
                        uflv2[l2] = l1
                        tv2d2[ru] -= 1

                    if tv2d2[ru] + teint2[ru] - 2 * tcnt2[ru] + tb2[ru] != 2:
                        ok = False
                        break
                    if tb2[ru] == 0 and 3 * tcnt2[ru] != 2 * teint2[ru]:
                        ok = False
                        break

                if not ok:
                    continue
                chosen[step] = p
                dfs(step + 1, nv_cnt, ne_cnt, nclosed_e, ufv2, ufe2, esgn2, eopen2, uft2, tcnt2, teint2, tv2d2, tb2, uflv2, ns2, ps2)

        dfs(
            0, 40, 60, 0,
            list(range(40)), list(range(60)), [1] * 60, [2] * 60,
            list(range(40)), [1] * 40, [0] * 40, [3] * 40, [1] * 40,
            list(range(160)), init_ns, init_ps,
        )

    expected_h1 = {
        (0, (3,)): 540,
        (0, (3, 3)): 720,
        (0, (6,)): 480,
        (0, (9,)): 480,
        (0, (15,)): 240,
        (0, (24,)): 240,
        (0, (3, 6)): 240,
        (0, (2, 6)): 40,
        (0, (4, 4)): 10,
        (0, (10,)): 6,
        (1, (2,)): 120,
        (1, ()): 100,
        (1, (3,)): 40,
        (1, (2, 2)): 35,
        (3, ()): 5,
    }
    check(total_weighted_mfd == 3296, f"Expected 3296 Crown10 completions, got {total_weighted_mfd}")
    check(dict(h1_counts) == expected_h1, f"Crown10 H_1 census mismatch: {dict(h1_counts)}")
    check((0, ()) not in h1_counts and (0, (2,)) not in h1_counts, "Crown10 unexpectedly admitted ZHS^3 or Z_2")
    check(witness_z3 is not None and witness_z4x4 is not None, "Missing Z_3 or Z_4 x Z_4 witness")

    rz3 = check_closed_3manifold(N, witness_z3[0], witness_z3[1], check_pi1=False)
    rz44 = check_closed_3manifold(N, witness_z4x4[0], witness_z4x4[1], check_pi1=False)
    check(rz3 == (2, 12, 0, (3,), False), f"Z_3 witness mismatch: {rz3}")
    check(rz44 == (2, 12, 0, (4, 4), False), f"Z_4 x Z_4 witness mismatch: {rz44}")
    check(math.gcd(3, 16) == 1, "Coprime torsion orders 3 and 16")

    print(f"      -> Verified Crown10 |Aut|=240, e=26304, mass=4384, all 3296 completions & 15 H_1 groups [{time.time()-t0:.2f}s]", flush=True)


def main():
    t_all = time.time()
    print("=== Front D (Round 3) Standalone Verification Suite ===", flush=True)
    verify_section1_partially_looped_cuts()
    verify_section2_sharpness_and_star_mass()
    verify_section3_planar_bipartite_theorem()
    verify_section4_crown10_obstruction()
    print(f"=== ALL FRONT D (ROUND 3) CHECKS PASSED [{time.time()-t_all:.2f}s] ===", flush=True)


if __name__ == "__main__":
    main()
