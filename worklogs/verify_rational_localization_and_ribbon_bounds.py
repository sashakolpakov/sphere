#!/usr/bin/env python3
"""
Standalone pure-Python verifier for:
  worklogs/rational-dipole-localization-and-unconditional-ribbon-bounds.md

Requires only the Python 3 standard library (exact fractions.Fraction arithmetic).
All checks use an explicit `check(...)` helper so they remain active under `python3 -O`.

Verifies:
  1. Suite 1 (Lemma 1, Proposition 1, and exact constant/floor inequalities):
     - Exhaustive verification of Lemma 1 (Tripartite H_6 dual-graph localization) across all
       816 3-cycle multisets (256 rank-3 configurations, all with |det S| = 4 and universal
       anchor-to-both-mates localization in H_6);
     - Exact binomial, Vandermonde, factorial/double-factorial, m <= 2^(m-1), floor/ceiling
       (floor((9n+8)/10) and floor((14n+13)/15)), and exponent-accounting checks;
     - Proposition 1: closed-form simple 3-connected cubic plane maps G_{3k-1}^oct (k = 1..5,
       with G_2^oct = Q_3 loop-free at k = 1) checking simplicity, vertex 3-connectivity,
       |det B_bar| = 4^k, nu_3(B_bar|_{U_core}) = k = (n + 1)/3, and 2k support-seed floor.
  2. Suite 2 (Theorem 1 unnamed Vandermonde S_loc super-face Q-decoder):
     - Unnamed round-trip encoding and decoding across G_{3k-1}^oct (k = 1..5, confirming
       r_4 = k and s_global = k <= floor((n + 1)/2) vs 2k in Round 2), K_4, non-cubic n = 1
       bridge/self-loop c_1 = 1 tables, Q_3, non-native odd/even-det n = 3 dipole tables,
       Q_3 loop-dipole (2,2,2) and multi-face (1,2,3), (1,1,4) 48-tetrahedron S^3 tables,
       plus full 5-branch unit coverage of `find_q_localized_core_seeds`.
  3. Suite 3 (Theorem 2 unnamed parallel-bundle row-basis & J_bun localization decoder):
     - Checks 0 <= b_1(R_tilde) <= 2*c_1 - c_{>=3} and n + 1 <= e_tilde <= 3n + 1, and runs
       offset-free unnamed round-trip decoding over both F_2 and Q across high-c_1 bundle-tree
       S^3 tables (n = 2..12, c_1 = n, b_1 = 0 -> s_global <= floor((n+1)/2)), cyclic 48-tet
       Q_3 S^3 tables (b_1 = 1, 2), non-cubic n = 1 bridge/self-loop tables, high-c_1 cyclic
       S^3 tables (up to n = 12, c_1 = 12, b_1 = 9, 288 tetrahedra), and G_{3k-1}^oct.
  4. Suite 4 (Lemmas 2-3 & Theorem 3 unnamed root-sorted planar 5-coloring vertex-cover decoder):
     - Standalone round-trip checks of Lemma 2 (4-letter spanning-tree contour & chord code
       F_0 = F_hat_0 * T_{T_0}) and Lemma 3 (constructive Kempe 5-coloring on the 42-vertex
       minimum-degree-5 geodesic icosahedron triangulation forcing actual Kempe chain swaps);
     - Unnamed round-trip encoding and decoding over both F_2 and Q across all loop-free,
       loop-dipole, non-cubic n = 1 bridge/self-loop, multi-component, bundle-tree, and
       high-c_1 cyclic S^3 planar ribbon tables, verifying s_cov + s_seed <= floor((9n + 8)/10)
       over F_2 and <= floor((14n + 13)/15) over Q.
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction
import itertools
from math import comb, factorial
import random
import time


def check(condition: bool, message: str = "Verification check failed") -> None:
    if not condition:
        raise AssertionError(message)


# ---------------------------------------------------------------------------
# Basic permutation, face, double-factorial, and hypergraph/rank utilities
# ---------------------------------------------------------------------------


def double_fact(k: int) -> int:
    if k <= 0:
        return 1
    res = 1
    for val in range(k, 0, -2):
        res *= val
    return res


def cyc_count(perm: list[int]) -> int:
    m = len(perm)
    vis = [False] * m
    cnt = 0
    for i in range(m):
        if not vis[i]:
            cnt += 1
            cur = i
            while not vis[cur]:
                vis[cur] = True
                cur = perm[cur]
    return cnt


def compute_faces(A: list[int], U: list[int]) -> tuple[list[int], list[list[int]], list[int]]:
    n_darts = len(A)
    ai = [0] * n_darts
    for i, x in enumerate(A):
        ai[x] = i
    F = [ai[U[x]] for x in range(n_darts)]
    vis = [False] * n_darts
    faces: list[list[int]] = []
    face_of = [0] * n_darts
    for d in range(n_darts):
        if not vis[d]:
            cyc = []
            cur = d
            while not vis[cur]:
                vis[cur] = True
                cyc.append(cur)
                face_of[cur] = len(faces)
                cur = F[cur]
            faces.append(cyc)
    return F, faces, face_of


def ut_components(U: list[int], T: list[int]) -> list[list[int]]:
    n_darts = len(U)
    vis = [False] * n_darts
    comps: list[list[int]] = []
    for d in range(n_darts):
        if not vis[d]:
            comp = []
            st = [d]
            vis[d] = True
            while st:
                u = st.pop()
                comp.append(u)
                for w in (U[u], T[u]):
                    if not vis[w]:
                        vis[w] = True
                        st.append(w)
            comps.append(comp)
    return comps


def hypergraph_closure(seed: set[int], edges: list[frozenset[int]]) -> set[int]:
    known = set(seed)
    changed = True
    while changed:
        changed = False
        for e in edges:
            diff = e - known
            if len(diff) == 1:
                known.update(diff)
                changed = True
    return known


def shortest_berge_cycle_seed(verts: set[int], distinct_triples: list[frozenset[int]]) -> set[int]:
    v_list = sorted(verts)
    e_list = list(distinct_triples)
    adj: dict[tuple[str, int], list[tuple[str, int]]] = {("v", x): [] for x in v_list}
    for idx, e in enumerate(e_list):
        check(len(e) == 3, "Expected 3-uniform hyperedge in Berge cycle search")
        adj[("e", idx)] = []
        for x in sorted(e):
            adj[("v", x)].append(("e", idx))
            adj[("e", idx)].append(("v", x))

    best_len = 10**9
    best_cycle: list[tuple[str, int]] | None = None
    for x0 in v_list:
        start = ("v", x0)
        dist = {start: 0}
        par: dict[tuple[str, int], tuple[str, int] | None] = {start: None}
        q = deque([start])
        while q:
            u = q.popleft()
            du = dist[u]
            if 2 * du + 1 >= best_len:
                break
            for w in adj[u]:
                if w not in dist:
                    dist[w] = du + 1
                    par[w] = u
                    q.append(w)
                elif par[u] != w:
                    anc_u = []
                    cu: tuple[str, int] | None = u
                    while cu is not None:
                        anc_u.append(cu)
                        cu = par[cu]
                    anc_w = []
                    cw: tuple[str, int] | None = w
                    set_u = set(anc_u)
                    while cw is not None and cw not in set_u:
                        anc_w.append(cw)
                        cw = par[cw]
                    check(cw is not None, "Missing LCA in Berge cycle BFS")
                    idx_lca = anc_u.index(cw)
                    cyc = anc_u[: idx_lca + 1] + list(reversed(anc_w))
                    if len(cyc) < best_len:
                        best_len = len(cyc)
                        best_cycle = cyc

    check(best_cycle is not None and best_len % 2 == 0, "No simple cycle found in I(B_set)")
    k = best_len // 2
    check(k >= 3, f"Linearity forbids 4-cycles; got k={k}")
    s1 = {node[1] for node in best_cycle if node[0] == "v"}
    check(len(s1) == k and len(hypergraph_closure(s1, e_list)) >= 2 * k, "Berge cycle 2k closure failed")
    return s1


def extract_f2_basis(edges: list[frozenset[int]]) -> list[frozenset[int]]:
    pivots: dict[int, int] = {}
    chosen: list[frozenset[int]] = []
    for e in edges:
        mask = 0
        for x in e:
            mask |= 1 << x
        cur = mask
        for p_bit, p_vec in pivots.items():
            if (cur >> p_bit) & 1:
                cur ^= p_vec
        if cur:
            pivots[cur.bit_length() - 1] = cur
            chosen.append(e)
    return chosen


def find_f2_sharp_half_seed(verts: set[int], edges: list[frozenset[int]]) -> set[int]:
    m = len(verts)
    if m == 0:
        return set()
    check(all(len(e) in (2, 3) and e <= verts for e in edges), "Invalid F2 support sizes")
    basis = extract_f2_basis(edges)
    check(len(basis) == m, f"Expected F2 rank {m}, got {len(basis)}")

    deg: dict[int, list[frozenset[int]]] = {x: [] for x in verts}
    for e in basis:
        for x in e:
            deg[x].append(e)
    for x in sorted(verts):
        check(len(deg[x]) >= 1, "Zero row in F2 basis")
        if len(deg[x]) == 1:
            ev = deg[x][0]
            s0 = find_f2_sharp_half_seed(verts - {x}, [e for e in basis if e != ev])
            check(hypergraph_closure(s0, edges) == verts and len(s0) <= m // 2)
            return s0

    pairs = [e for e in basis if len(e) == 2]
    if pairs:
        s1 = {min(pairs[0])}
    else:
        s1 = None
        seen_pairs: dict[tuple[int, int], frozenset[int]] = {}
        for e in basis:
            a, b, c = sorted(e)
            for pr in ((a, b), (a, c), (b, c)):
                if pr in seen_pairs:
                    s1 = set(pr)
                    break
                seen_pairs[pr] = e
            if s1 is not None:
                break
        if s1 is None:
            s1 = shortest_berge_cycle_seed(verts, basis)

    k1 = hypergraph_closure(s1, basis)
    check(len(k1) >= 2 * len(s1), "F2 step failed 2-for-1 expansion")
    u1 = verts - k1
    proj = [frozenset(e & u1) for e in basis if len(e & u1) >= 2]
    s0 = s1 | find_f2_sharp_half_seed(u1, proj)
    check(hypergraph_closure(s0, edges) == verts and len(s0) <= m // 2)
    return s0


def extract_q_basis_columns(row_ids: list[int], cols: list[dict[int, Fraction]]) -> list[dict[int, Fraction]]:
    m = len(row_ids)
    pivots: dict[int, list[Fraction]] = {}
    chosen: list[dict[int, Fraction]] = []
    for col in cols:
        vec = [col.get(r, Fraction(0)) for r in row_ids]
        if not any(vec):
            continue
        w = list(vec)
        for p_idx in sorted(pivots):
            if w[p_idx] != 0:
                fac = w[p_idx]
                p_vec = pivots[p_idx]
                for j in range(p_idx, m):
                    w[j] -= fac * p_vec[j]
        nz = next((j for j in range(m) if w[j] != 0), None)
        if nz is not None:
            inv = Fraction(1, 1) / w[nz]
            pivots[nz] = [val * inv for val in w]
            chosen.append({r: col[r] for r in row_ids if col.get(r, Fraction(0)) != 0})
            if len(chosen) == m:
                break
    return chosen


def compute_exact_nu3_q(verts: set[int], cols: list[dict[int, Fraction]]) -> int:
    by_supp: dict[frozenset[int], list[dict[int, Fraction]]] = {}
    for col in cols:
        supp = frozenset(r for r in verts if col.get(r, Fraction(0)) != 0)
        if len(supp) == 3:
            by_supp.setdefault(supp, []).append(col)
    t3_list = [
        supp
        for supp, c_list in by_supp.items()
        if len(c_list) >= 3 and len(extract_q_basis_columns(sorted(supp), c_list)) == 3
    ]

    def max_pack(idx: int, used: set[int]) -> int:
        if idx == len(t3_list):
            return 0
        best = max_pack(idx + 1, used)
        t = t3_list[idx]
        if not (t & used):
            best = max(best, 1 + max_pack(idx + 1, used | set(t)))
        return best

    return max_pack(0, set())


def find_q_unlocalized_berge_seed(verts: set[int], cols: list[dict[int, Fraction]]) -> set[int]:
    """Plain Round-2 Theorem 1 seed finder over Q: |S_0| <= floor(2 * |verts| / 3) (used in Theorem 3)."""
    m = len(verts)
    if m == 0:
        return set()
    v_sorted = sorted(verts)
    all_supps = [
        frozenset(r for r in verts if c.get(r, Fraction(0)) != 0)
        for c in cols
        if any(c.get(r, Fraction(0)) != 0 for r in verts)
    ]
    check(all(len(s) in (2, 3) for s in all_supps), "Invalid Q support sizes")
    basis_cols = extract_q_basis_columns(v_sorted, cols)
    check(len(basis_cols) == m, f"Expected Q rank {m}, got {len(basis_cols)}")
    b_supps = [frozenset(c.keys()) for c in basis_cols]
    b_set = list(dict.fromkeys(b_supps))

    row_deg = {x: [] for x in v_sorted}
    for j, e in enumerate(b_supps):
        for x in e:
            row_deg[x].append(j)
    for x in v_sorted:
        if len(row_deg[x]) == 1:
            j_only = row_deg[x][0]
            s0 = find_q_unlocalized_berge_seed(
                verts - {x}, [c for idx, c in enumerate(basis_cols) if idx != j_only]
            )
            check(hypergraph_closure(s0, all_supps) == verts and len(s0) <= (2 * m) // 3)
            return s0

    pairs = [e for e in b_supps if len(e) == 2]
    used_case4 = False
    if pairs:
        s1 = {min(pairs[0])}
    else:
        s1 = None
        seen_p: dict[tuple[int, int], frozenset[int]] = {}
        for e in b_set:
            a, b, c = sorted(e)
            for pr in ((a, b), (a, c), (b, c)):
                if pr in seen_p:
                    s1 = set(pr)
                    break
                seen_p[pr] = e
            if s1 is not None:
                break
        if s1 is None:
            counts: dict[frozenset[int], int] = {}
            for e in b_supps:
                counts[e] = counts.get(e, 0) + 1
            mult3 = [e for e, cnt in counts.items() if cnt >= 3]
            if mult3:
                s1 = set(sorted(mult3[0])[:2])
                used_case4 = True
            else:
                s1 = shortest_berge_cycle_seed(verts, b_set)

    k1 = hypergraph_closure(s1, b_set)
    check(len(k1) >= (3 if used_case4 else 2 * len(s1)))
    u1 = verts - k1
    proj_cols = []
    for c in basis_cols:
        pc = {r: val for r, val in c.items() if r in u1 and val != 0}
        if pc:
            proj_cols.append(pc)
    s0 = s1 | find_q_unlocalized_berge_seed(u1, proj_cols)
    check(hypergraph_closure(s0, all_supps) == verts and len(s0) <= (2 * m) // 3)
    return s0


def int_det(mat: list[list[int]]) -> int:
    m = len(mat)
    cols = [
        {r: Fraction(mat[r][c]) for r in range(m) if mat[r][c] != 0}
        for c in range(m)
    ]
    # Exact Gaussian elimination determinant over Fraction:
    a = [[Fraction(mat[r][c]) for c in range(m)] for r in range(m)]
    det = Fraction(1)
    for col in range(m):
        piv = next((r for r in range(col, m) if a[r][col] != 0), None)
        if piv is None:
            return 0
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            det = -det
        pv = a[col][col]
        det *= pv
        for r in range(col + 1, m):
            if a[r][col] != 0:
                fac = a[r][col] / pv
                for c in range(col, m):
                    a[r][c] -= fac * a[col][c]
    check(det.denominator == 1)
    _ = cols
    return int(det)


def check_trivial_group(num_gens: int, relators: list[list[int]]) -> bool:
    def red(w: list[int]) -> list[int]:
        st: list[int] = []
        for x in w:
            if st and st[-1] == -x:
                st.pop()
            else:
                st.append(x)
        while len(st) >= 2 and st[0] == -st[-1]:
            st.pop()
            st.pop(0)
        return st

    rels = [r for r in (red(x) for x in relators) if r]
    alive = set(range(1, num_gens + 1))
    ch = True
    while ch and alive:
        ch = False
        rels = [r for r in (red(x) for x in rels) if r]
        for r in sorted(rels, key=len):
            cnt: dict[int, int] = {}
            for x in r:
                cnt[abs(x)] = cnt.get(abs(x), 0) + 1
            hit = next(((i, x) for i, x in enumerate(r) if cnt[abs(x)] == 1 and abs(x) in alive), None)
            if hit is not None:
                idx, x = hit
                g = abs(x)
                tail = r[idx + 1 :] + r[:idx]
                sub = [-y for y in reversed(tail)] if x > 0 else tail
                alive.remove(g)
                nrels = []
                for r2 in rels:
                    nr: list[int] = []
                    for y in r2:
                        if y == g:
                            nr.extend(sub)
                        elif y == -g:
                            nr.extend([-z for z in reversed(sub)])
                        else:
                            nr.append(y)
                    fr = red(nr)
                    if fr:
                        nrels.append(fr)
                rels = nrels
                ch = True
                break
    return len(alive) == 0


def verify_4colour_spherical_links(A: list[int], U: list[int], C: list[int]) -> None:
    m2 = len(A)
    perms = [list(range(m2)), A, U, C]
    invs = []
    for p in perms:
        ip = [0] * m2
        for i, x in enumerate(p):
            ip[x] = i
        invs.append(ip)
    for omit in range(4):
        a, b, c = [k for k in range(4) if k != omit]
        q1 = [invs[a][perms[b][x]] for x in range(m2)]
        q2 = [invs[a][perms[c][x]] for x in range(m2)]
        q3 = [invs[b][perms[c][x]] for x in range(m2)]
        vis = [False] * m2
        n_comp = 0
        for d in range(m2):
            if not vis[d]:
                n_comp += 1
                st = [d]
                vis[d] = True
                while st:
                    u = st.pop()
                    for w in (q1[u], q2[u]):
                        if not vis[w]:
                            vis[w] = True
                            st.append(w)
        chi = 2 * m2 - 3 * m2 + cyc_count(q1) + cyc_count(q2) + cyc_count(q3)
        check(chi == 2 * n_comp, f"Non-spherical 3-colour residue link (omit={omit})")


# ---------------------------------------------------------------------------
# Proposition 1: Closed-form simple 3-connected cubic family G_{3k-1}^oct
# ---------------------------------------------------------------------------


def build_3connected_oct_witness(k: int) -> tuple[list[int], list[int], list[int], list[tuple[int, int]]]:
    """
    Construct the simple 3-connected cubic plane map G_{3k-1}^oct (n = 3k - 1, 6k faces,
    12k - 4 vertices, 18k - 6 edges) and closed-form table T_k in D_Q^loop(G_{3k-1}^oct)
    (loop-free in D_Q(Q_3) when k = 1) with |det B_bar| = 4^k and nu_3(B_bar|_{U_core}) = k.
    """
    base_oct = [
        [0, 5, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5],
        [1, 5, 4], [1, 4, 3], [1, 3, 2], [1, 2, 5],
    ]
    dual_tris: list[list[int]] = []
    for c in range(k):
        sh = 6 * c
        for t in base_oct:
            if c < k - 1 and t in ([0, 2, 3], [0, 3, 4]):
                continue
            if c > 0 and t in ([1, 5, 4], [1, 4, 3]):
                continue
            dual_tris.append([sh + u for u in t])

    for c in range(k - 1):
        sc, sd = 6 * c, 6 * (c + 1)
        X = [sc + 0, sc + 2, sc + 3, sc + 4]
        Y = [sd + 1, sd + 3, sd + 4, sd + 5]
        for i in range(4):
            ip = (i + 1) % 4
            dual_tris.append([X[i], X[ip], Y[i]])
            dual_tris.append([Y[ip], Y[i], X[ip]])

    dual_edge_to_dart: dict[tuple[int, int], int] = {}
    n_darts = 3 * len(dual_tris)
    A_ccw = [0] * n_darts
    A_cw = [0] * n_darts
    for v_idx, (fa, fb, fc) in enumerate(dual_tris):
        d0, d1, d2 = 3 * v_idx, 3 * v_idx + 1, 3 * v_idx + 2
        for (x, y), d in (((fa, fb), d0), ((fb, fc), d1), ((fc, fa), d2)):
            dual_edge_to_dart[(x, y)] = d
        A_ccw[d0], A_ccw[d1], A_ccw[d2] = d1, d2, d0
        A_cw[d0], A_cw[d2], A_cw[d1] = d2, d1, d0
    U = [dual_edge_to_dart[(y, x)] for (x, y), _ in sorted(dual_edge_to_dart.items(), key=lambda kv: kv[1])]
    A = A_ccw
    F, f_list, face_of = compute_faces(A, U)
    if len(f_list) != 6 * k:
        A = A_cw
        F, f_list, face_of = compute_faces(A, U)
    check(len(f_list) == 6 * k, "Oct-weld face count mismatch")

    dart_to_de = {d: (x, y) for (x, y), d in dual_edge_to_dart.items()}
    dual_v_of_face: dict[int, int] = {}
    face_of_dual_v: dict[int, int] = {}
    for fid, cyc in enumerate(f_list):
        xs = {dart_to_de[d][0] for d in cyc}
        ys = {dart_to_de[d][1] for d in cyc}
        dv = next(iter(xs)) if len(xs) == 1 else next(iter(ys))
        dual_v_of_face[fid] = dv
        face_of_dual_v[dv] = fid

    def dart_on_dv(dv_here: int, dv_nb: int) -> int:
        d1 = dual_edge_to_dart[(dv_here, dv_nb)]
        if dual_v_of_face[face_of[d1]] == dv_here:
            return d1
        d2 = dual_edge_to_dart[(dv_nb, dv_here)]
        check(dual_v_of_face[face_of[d2]] == dv_here, "Dual-vertex face orientation mismatch")
        return d2

    T = list(range(n_darts))

    def pair_t(da: int, db: int) -> None:
        check(da != db and T[da] == da and T[db] == db, f"Dart collision at {da}, {db}")
        T[da], T[db] = db, da

    for c in range(k):
        sh = 6 * c
        pair_t(dart_on_dv(sh + 0, sh + 4), dart_on_dv(sh + 1, sh + 5))
        pair_t(dart_on_dv(sh + 4, sh + 0), dart_on_dv(sh + 2, sh + 3))
        pair_t(dart_on_dv(sh + 3, sh + 2), dart_on_dv(sh + 5, sh + 1))

        pair_t(dart_on_dv(sh + 0, sh + 2), dart_on_dv(sh + 1, sh + 3))
        pair_t(dart_on_dv(sh + 2, sh + 0), dart_on_dv(sh + 4, sh + 5))
        pair_t(dart_on_dv(sh + 5, sh + 4), dart_on_dv(sh + 3, sh + 1))

        pair_t(dart_on_dv(sh + 1, sh + 2), dart_on_dv(sh + 0, sh + 5))
        pair_t(dart_on_dv(sh + 2, sh + 1), dart_on_dv(sh + 4, sh + 3))
        pair_t(dart_on_dv(sh + 3, sh + 4), dart_on_dv(sh + 5, sh + 0))

    if k == 1:
        pair_t(dart_on_dv(1, 4), dart_on_dv(0, 3))
        pair_t(dart_on_dv(3, 0), dart_on_dv(5, 2))
    else:
        for c in range(k - 1):
            sc, sd = 6 * c, 6 * (c + 1)
            in_on_1c = dart_on_dv(1, 4) if c == 0 else dart_on_dv(sc + 1, 6 * (c - 1) + 0)
            pair_t(in_on_1c, dart_on_dv(sc + 0, sd + 5))
            pair_t(dart_on_dv(sd + 5, sc + 0), dart_on_dv(sd + 5, sc + 4))

            pair_t(dart_on_dv(sc + 5, sc + 2), dart_on_dv(sc + 3, sd + 4))
            pair_t(dart_on_dv(sd + 4, sc + 3), dart_on_dv(sd + 4, sc + 4))

            pair_t(dart_on_dv(sc + 2, sd + 1), dart_on_dv(sc + 2, sd + 3))
            pair_t(dart_on_dv(sd + 3, sc + 2), dart_on_dv(sd + 3, sc + 3))

        sl = 6 * (k - 1)
        in_last = dart_on_dv(sl + 1, 6 * (k - 2) + 0)
        pair_t(in_last, dart_on_dv(sl + 0, sl + 3))
        pair_t(dart_on_dv(sl + 3, sl + 0), dart_on_dv(sl + 5, sl + 2))

    M_k = []
    for c in range(k):
        sh = 6 * c
        for u, w in ((0, 1), (2, 4), (3, 5)):
            fa, fb = face_of_dual_v[sh + u], face_of_dual_v[sh + w]
            M_k.append((min(fa, fb), max(fa, fb)))
    return A, U, T, M_k


def verify_simple_3connected_cubic(A: list[int], U: list[int]) -> None:
    """Verify (A, U) is a simple, vertex-3-connected cubic graph."""
    n_darts = len(A)
    vis = [False] * n_darts
    v_of = [0] * n_darts
    n_verts = 0
    for d in range(n_darts):
        if not vis[d]:
            cyc = []
            cur = d
            while not vis[cur]:
                vis[cur] = True
                cyc.append(cur)
                v_of[cur] = n_verts
                cur = A[cur]
            check(len(cyc) == 3, f"Non-cubic vertex of degree {len(cyc)}")
            n_verts += 1

    adj: dict[int, set[int]] = {v: set() for v in range(n_verts)}
    edges: set[tuple[int, int]] = set()
    for d in range(n_darts):
        if d < U[d]:
            va, vb = v_of[d], v_of[U[d]]
            check(va != vb, "Self-loop edge in cubic map")
            pr = (min(va, vb), max(va, vb))
            check(pr not in edges, "Parallel edge in cubic map")
            edges.add(pr)
            adj[va].add(vb)
            adj[vb].add(va)

    check(n_verts >= 4, "3-connected cubic graph requires >= 4 vertices")
    for u in range(n_verts):
        for w in range(u + 1, n_verts):
            rem = [x for x in range(n_verts) if x != u and x != w]
            seen = {rem[0]}
            st = [rem[0]]
            while st:
                cur = st.pop()
                for nb in adj[cur]:
                    if nb != u and nb != w and nb not in seen:
                        seen.add(nb)
                        st.append(nb)
            check(len(seen) == n_verts - 2, f"Vertex cut {{{u}, {w}}} disconnects cubic map")


# ---------------------------------------------------------------------------
# Theorem 1 Unnamed Vandermonde S_loc Super-Face Q-Encoder & Decoder
# ---------------------------------------------------------------------------


def build_super_faces_from_pre(
    F: list[int], n_darts: int, D_pre: list[int], Pi_pre: list[tuple[int, int]]
) -> tuple[list[list[int]], dict[int, int]]:
    d_pre_set = set(D_pre)
    T_pre = list(range(n_darts))
    for ia, ib in Pi_pre:
        x, y = D_pre[ia], D_pre[ib]
        T_pre[x], T_pre[y] = y, x
    F_hat = [F[T_pre[x]] for x in range(n_darts)]
    vis = [False] * n_darts
    sfaces: list[list[int]] = []
    for d in range(n_darts):
        if not vis[d]:
            cyc = []
            cur = d
            while not vis[cur]:
                vis[cur] = True
                cyc.append(cur)
                cur = F_hat[cur]
            rem_c = [x for x in cyc if x not in d_pre_set]
            check(len(rem_c) >= 1, "Every super-face under F_pre must meet D \\ D_pre")
            m0 = min(rem_c)
            idx0 = rem_c.index(m0)
            sfaces.append(rem_c[idx0:] + rem_c[:idx0])
    sfaces.sort(key=lambda c: c[0])
    sf_of = {d: u_idx for u_idx, sf in enumerate(sfaces) for d in sf}
    return sfaces, sf_of


def build_simple_cycle_graph_on_units(
    u_edges: list[tuple[int, int]],
    sigma_cyc: list[int],
    d_ignore: set[int],
    unit_of_dart: dict[int, int],
    num_units: int,
) -> dict[int, set[int]]:
    adj: dict[int, set[int]] = {u: set() for u in range(num_units)}
    for idx_e, (z, uz) in enumerate(u_edges):
        if not sigma_cyc[idx_e] or z in d_ignore or uz in d_ignore:
            continue
        u1 = unit_of_dart.get(z, -1)
        u2 = unit_of_dart.get(uz, -1)
        if u1 >= 0 and u2 >= 0 and u1 != u2:
            adj[u1].add(u2)
            adj[u2].add(u1)
    return adj


def find_q_localized_core_seeds(
    verts: set[int],
    cols: list[dict[int, Fraction]],
    dipoles: list[tuple[int, int]],
    j_adj: dict[int, set[int]],
    branch_hits: set[str] | None = None,
) -> tuple[set[int], list[tuple[int, int]]]:
    """
    Theorem 1 recursive Q-seed finder with Case-4 Lemma 1 localization on j_adj.
    Returns (global_seeds, localized_pairs) with |global_seeds| <= floor((|verts| - r_4)/2).
    """
    m = len(verts)
    if m == 0:
        return set(), []
    v_sorted = sorted(verts)
    all_supps = [
        frozenset(r for r in verts if c.get(r, Fraction(0)) != 0)
        for c in cols
        if any(c.get(r, Fraction(0)) != 0 for r in verts)
    ]
    check(all(len(s) in (2, 3) for s in all_supps), "Expected {2,3}-supports in Q core")
    basis_cols = extract_q_basis_columns(v_sorted, cols)
    check(len(basis_cols) == m, f"Expected Q-rank {m}, got {len(basis_cols)}")
    b_supps = [frozenset(c.keys()) for c in basis_cols]
    b_set = list(dict.fromkeys(b_supps))

    row_deg = {x: [] for x in v_sorted}
    for j, e in enumerate(b_supps):
        for x in e:
            row_deg[x].append(j)
    for x in v_sorted:
        if len(row_deg[x]) == 1:
            if branch_hits is not None:
                branch_hits.add("loc_case1_deg1")
            j_only = row_deg[x][0]
            rem_basis = [c for idx, c in enumerate(basis_cols) if idx != j_only]
            g0, loc0 = find_q_localized_core_seeds(verts - {x}, rem_basis, dipoles, j_adj, branch_hits)
            check(hypergraph_closure(g0 | {p2 for _, p2 in loc0}, all_supps) == verts)
            check(len(g0) <= (m - len(loc0)) // 2)
            return g0, loc0

    pairs = [e for e in b_supps if len(e) == 2]
    loc_here: list[tuple[int, int]] = []
    if pairs:
        if branch_hits is not None:
            branch_hits.add("loc_case2_pair")
        g_here = {min(pairs[0])}
        s1 = set(g_here)
    else:
        s1 = None
        seen_p: dict[tuple[int, int], frozenset[int]] = {}
        for e in b_set:
            a, b, c = sorted(e)
            for pr in ((a, b), (a, c), (b, c)):
                if pr in seen_p:
                    if branch_hits is not None:
                        branch_hits.add("loc_case3_shared_pair")
                    s1 = set(pr)
                    break
                seen_p[pr] = e
            if s1 is not None:
                break
        if s1 is not None:
            g_here = set(s1)
        else:
            counts: dict[frozenset[int], int] = {}
            for e in b_supps:
                counts[e] = counts.get(e, 0) + 1
            mult3 = [e for e, cnt in counts.items() if cnt >= 3]
            if mult3:
                if branch_hits is not None:
                    branch_hits.add("loc_case4_tripartite_h6")
                tm = sorted(mult3[0])
                check(len(tm) == 3)
                p1 = min(
                    tm,
                    key=lambda p: (
                        len(j_adj[dipoles[p][0]]) + len(j_adj[dipoles[p][1]]),
                        dipoles[p],
                    ),
                )
                fa1, fb1 = dipoles[p1]
                nb_p1 = (j_adj[fa1] | j_adj[fb1]) - {fa1, fb1}
                cands_p2 = [
                    p for p in tm
                    if p != p1 and dipoles[p][0] in nb_p1 and dipoles[p][1] in nb_p1
                ]
                check(bool(cands_p2), f"Lemma 1 localization failed on triple {tm}")
                p2 = cands_p2[0]
                g_here = {p1}
                loc_here = [(p1, p2)]
                s1 = {p1, p2}
            else:
                if branch_hits is not None:
                    branch_hits.add("loc_case5_berge_cycle")
                s1 = shortest_berge_cycle_seed(verts, b_set)
                g_here = set(s1)

    k1 = hypergraph_closure(s1, b_set)
    check(len(k1) >= (3 if loc_here else 2 * len(g_here)))
    u1 = verts - k1
    proj_cols = []
    for c in basis_cols:
        pc = {r: val for r, val in c.items() if r in u1 and val != 0}
        if pc:
            check(len(pc) in (2, 3))
            proj_cols.append(pc)
    g_sub, loc_sub = find_q_localized_core_seeds(u1, proj_cols, dipoles, j_adj, branch_hits)
    g_tot = g_here | g_sub
    loc_tot = loc_here + loc_sub
    check(hypergraph_closure(g_tot | {p2 for _, p2 in loc_tot}, all_supps) == verts)
    check(len(g_tot) <= (m - len(loc_tot)) // 2)
    return g_tot, loc_tot


def encode_thm1_localized_superface_q(
    A: list[int], U: list[int], T: list[int], branch_hits: set[str] | None = None
):
    n_darts = len(A)
    n = n_darts // 12
    F, faces, face_of = compute_faces(A, U)
    f_cnt = len(faces)
    check(f_cnt == 2 * n + 2)

    r_adj: dict[int, list[tuple[int, int, int]]] = {i: [] for i in range(f_cnt)}
    for x in range(n_darts):
        y = T[x]
        if x < y:
            fx, fy = face_of[x], face_of[y]
            if fx != fy:
                r_adj[fx].append((fy, x, y))
                r_adj[fy].append((fx, x, y))
    f_vis = [False] * f_cnt
    r_comps = []
    pre_bands = []
    for f0 in range(f_cnt):
        if not f_vis[f0]:
            comp_f = []
            tree_edges = []
            f_vis[f0] = True
            q = deque([f0])
            while q:
                u = q.popleft()
                comp_f.append(u)
                for w, dx, dy in r_adj[u]:
                    if not f_vis[w]:
                        f_vis[w] = True
                        tree_edges.append((u, w, dx, dy))
                        q.append(w)
            r_comps.append(comp_f)
            if len(comp_f) >= 3:
                t_deg = {u: 0 for u in comp_f}
                for u, w, _, _ in tree_edges:
                    t_deg[u] += 1
                    t_deg[w] += 1
                leaf = min(u for u in comp_f if t_deg[u] == 1)
                pre_bands.extend((dx, dy) for u, w, dx, dy in tree_edges if u != leaf and w != leaf)

    check(len(r_comps) == n + 1)
    c_1 = sum(1 for c in r_comps if len(c) == 1)
    check(len(pre_bands) == c_1)
    D_pre = sorted(d for pr in pre_bands for d in pr)
    d_pre_set = set(D_pre)
    pos_dpre = {d: i for i, d in enumerate(D_pre)}
    Pi_pre = sorted((pos_dpre[x], pos_dpre[y]) for x, y in pre_bands)

    sfaces, sf_of = build_super_faces_from_pre(F, n_darts, D_pre, Pi_pre)
    f_hat = len(sfaces)
    check(f_hat == 2 * n + 2 - c_1)

    tau_map: dict[int, int] = {}
    inter_in_sf: list[list[int]] = [[] for _ in range(f_hat)]
    for u_idx, sf in enumerate(sfaces):
        pos_sf = {d: i for i, d in enumerate(sf)}
        for i, d in enumerate(sf):
            td = T[d]
            if td == d:
                tau_map[d] = 0
            elif sf_of[td] == u_idx:
                tau_map[d] = 1 if i < pos_sf[td] else 2
            else:
                tau_map[d] = 3
                inter_in_sf[u_idx].append(d)

    rem_darts = sorted(set(range(n_darts)) - d_pre_set)
    tau_dart = [tau_map[d] for d in rem_darts]

    m_dip = n + 1 - c_1
    dipoles = sorted(
        {(min(sf_of[d], sf_of[T[d]]), max(sf_of[d], sf_of[T[d]])) for d in rem_darts if tau_map[d] == 3}
    )
    check(len(dipoles) == m_dip)
    dip_of_sf = {}
    for p_idx, (su, sw) in enumerate(dipoles):
        dip_of_sf[su] = p_idx
        dip_of_sf[sw] = p_idx

    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    comps_ut = ut_components(U, T)
    closed_ut = [c for c in comps_ut if all(T[d] != d for d in c)]
    check(len(closed_ut) == n + 1)
    cyc_darts = {d for c in closed_ut for d in c}
    sigma_cyc = [1 if z in cyc_darts else 0 for z, _ in u_edges]

    jhat_adj = build_simple_cycle_graph_on_units(u_edges, sigma_cyc, d_pre_set, sf_of, f_hat)
    check(sum(len(s) for s in jhat_adj.values()) <= 6 * (n + 1))

    E_adj: list[int] = []
    off_adj: list[int] = []
    adj_dipoles: set[int] = set()
    for idx_e, (z, uz) in enumerate(u_edges):
        if z in d_pre_set or uz in d_pre_set:
            continue
        sz, suz = sf_of[z], sf_of[uz]
        if sz != suz and dip_of_sf.get(sz, -1) == dip_of_sf.get(suz, -2):
            p_i = dip_of_sf[sz]
            if p_i not in adj_dipoles:
                adj_dipoles.add(p_i)
                E_adj.append(idx_e)
                off_adj.append(inter_in_sf[suz].index(T[inter_in_sf[sz][0]]))

    C = [U[T[d]] for d in range(n_darts)]
    init_dipoles = set(adj_dipoles)
    pairs_2: list[frozenset[int]] = []
    arrows_1to1: list[tuple[int, int]] = []
    triples_3: list[frozenset[int]] = []
    bhat_cols: list[dict[int, Fraction]] = []
    for comp in closed_ut:
        x0 = min(comp)
        dip_bands = []
        for d in (x0, C[x0], C[C[x0]]):
            if d in d_pre_set or tau_map[d] != 3:
                continue
            su, sw = sf_of[d], sf_of[T[d]]
            p_i = dip_of_sf[su]
            fa, fb = dipoles[p_i]
            dip_bands.append((p_i, 1 if (su == fa and sw == fb) else -1))
        r_dip = len(dip_bands)
        col_vec: dict[int, Fraction] = {}
        for p_i, sgn in dip_bands:
            col_vec[p_i] = col_vec.get(p_i, Fraction(0)) + Fraction(sgn)
        col_vec = {k: val for k, val in col_vec.items() if val != 0}
        bhat_cols.append(col_vec)
        if r_dip == 1:
            init_dipoles.add(dip_bands[0][0])
        elif r_dip == 2:
            if dip_bands[0][0] != dip_bands[1][0]:
                pairs_2.append(frozenset((dip_bands[0][0], dip_bands[1][0])))
            else:
                check(dip_bands[0][0] in adj_dipoles or not col_vec)
        elif r_dip == 3:
            d_list = [p for p, _ in dip_bands]
            dist_d = set(d_list)
            if len(dist_d) == 3:
                triples_3.append(frozenset(dist_d))
            elif len(dist_d) == 2:
                p_i = [dp for dp in dist_d if d_list.count(dp) == 2][0]
                p_j = [dp for dp in dist_d if d_list.count(dp) == 1][0]
                arrows_1to1.append((p_i, p_j))
                if p_i not in adj_dipoles:
                    check(p_i not in col_vec and set(col_vec.keys()) == {p_j})
            else:
                check(next(iter(dist_d)) in adj_dipoles)

    def close_dips(s_in: set[int]) -> set[int]:
        k_set = set(s_in)
        ch = True
        while ch:
            ch = False
            for src, dst in arrows_1to1:
                if src in k_set and dst not in k_set:
                    k_set.add(dst)
                    ch = True
            for e2 in pairs_2 + triples_3:
                diff = e2 - k_set
                if len(diff) == 1:
                    k_set.update(diff)
                    ch = True
        return k_set

    known = close_dips(init_dipoles)
    red0_seeds: set[int] = set()
    while True:
        rem = set(range(m_dip)) - known
        if not rem:
            break
        pick = None
        for src, dst in arrows_1to1:
            if dst in rem:
                pick = src
                break
        if pick is None:
            for e2 in pairs_2:
                if e2 & rem:
                    pick = min(e2 & rem)
                    break
        if pick is None:
            for t3 in triples_3:
                if len(t3 & rem) == 2:
                    pick = min(t3 & rem)
                    break
        if pick is None:
            break
        red0_seeds.add(pick)
        nk = close_dips(known | {pick})
        check(len(nk) - len(known) >= 2)
        known = nk

    rem_core = set(range(m_dip)) - known
    core_global: set[int] = set()
    loc_pairs: list[tuple[int, int]] = []
    if rem_core:
        core_cols = []
        for col in bhat_cols:
            rc = {r: val for r, val in col.items() if r in rem_core and val != 0}
            if rc:
                check(len(rc) == 3)
                core_cols.append(rc)
        core_global, loc_pairs = find_q_localized_core_seeds(
            rem_core, core_cols, dipoles, jhat_adj, branch_hits
        )

    global_seeds = red0_seeds | core_global
    loc_dip_set = {p2 for _, p2 in loc_pairs}
    check(close_dips(init_dipoles | global_seeds | loc_dip_set) == set(range(m_dip)))
    check(not (adj_dipoles & global_seeds) and not (adj_dipoles & loc_dip_set) and not (global_seeds & loc_dip_set))

    r_4 = len(loc_pairs)
    s_global = len(global_seeds)
    check(s_global <= (m_dip - r_4) // 2 <= m_dip // 2)
    check(c_1 + s_global <= (n + 1 + c_1) // 2)

    F_seed = sorted(sf_u for p_i in global_seeds for sf_u in dipoles[p_i])
    pos_fseed = {sf_u: i for i, sf_u in enumerate(F_seed)}
    loc_map = dict(loc_pairs)
    entries = []
    for p_i in sorted(global_seeds):
        su, sw = dipoles[p_i]
        off = inter_in_sf[sw].index(T[inter_in_sf[su][0]])
        entries.append(((pos_fseed[su], pos_fseed[sw]), off, p_i))
    entries.sort(key=lambda e: e[0])
    Pi_dip = [e[0] for e in entries]
    off_seed = [e[1] for e in entries]
    alpha_anc = [1 if e[2] in loc_map else 0 for e in entries]

    S_loc: list[int] = []
    off_loc: list[int] = []
    b_offset = 0
    prod_offsets = 1
    for idx_e in E_adj:
        prod_offsets *= len(inter_in_sf[sf_of[u_edges[idx_e][0]]])
    for (ia, _), _, p1 in entries:
        prod_offsets *= len(inter_in_sf[F_seed[ia]])
        if p1 not in loc_map:
            continue
        p2 = loc_map[p1]
        fa1, fb1 = dipoles[p1]
        nb_sorted = sorted((jhat_adj[fa1] | jhat_adj[fb1]) - {fa1, fb1})
        w_m = len(nb_sorted)
        su2, sw2 = dipoles[p2]
        i_m, j_m = nb_sorted.index(su2), nb_sorted.index(sw2)
        check(0 <= i_m < j_m < w_m)
        S_loc.extend([b_offset + i_m, b_offset + j_m])
        off_loc.append(inter_in_sf[sw2].index(T[inter_in_sf[su2][0]]))
        prod_offsets *= len(inter_in_sf[su2])
        b_offset += w_m

    check(b_offset <= 2 * (n + 1), f"W_tot={b_offset} exceeded 2(n+1)={2*(n+1)}")
    check(len(S_loc) == 2 * r_4 and all(0 <= x <= 2 * n + 1 for x in S_loc))
    check(prod_offsets <= 2 ** (5 * n + 1), "Combined offset product exceeded 2^(5n+1)")

    code = (
        D_pre, Pi_pre, tau_dart, sigma_cyc, E_adj, off_adj,
        F_seed, Pi_dip, off_seed, alpha_anc, S_loc, off_loc,
    )
    return code, c_1, s_global, r_4


def decode_thm1_localized_superface_q(A: list[int], U: list[int], code) -> list[int]:
    """Unnamed Theorem 1 Decoder using ONLY (A, U) and code."""
    (
        D_pre, Pi_pre, tau_dart, sigma_cyc, E_adj, off_adj,
        F_seed, Pi_dip, off_seed, alpha_anc, S_loc, off_loc,
    ) = code
    n_darts = len(A)
    F, _, _ = compute_faces(A, U)
    d_pre_set = set(D_pre)
    T_rec: list[int | None] = [None] * n_darts
    for ia, ib in Pi_pre:
        x, y = D_pre[ia], D_pre[ib]
        T_rec[x], T_rec[y] = y, x

    sfaces, sf_of = build_super_faces_from_pre(F, n_darts, D_pre, Pi_pre)
    f_hat = len(sfaces)
    rem_darts = sorted(set(range(n_darts)) - d_pre_set)
    check(len(rem_darts) == len(tau_dart))
    tau_map = {d: t for d, t in zip(rem_darts, tau_dart)}

    inter_in_sf: list[list[int]] = [[] for _ in range(f_hat)]
    pos_in_inter: list[dict[int, int]] = [{} for _ in range(f_hat)]
    for u_idx, sf in enumerate(sfaces):
        st: list[int] = []
        for d in sf:
            tv = tau_map[d]
            if tv == 0:
                T_rec[d] = d
            elif tv == 1:
                st.append(d)
            elif tv == 2:
                od = st.pop()
                T_rec[od], T_rec[d] = d, od
            else:
                check(tv == 3)
                pos_in_inter[u_idx][d] = len(inter_in_sf[u_idx])
                inter_in_sf[u_idx].append(d)
        check(not st)

    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    jhat_adj = build_simple_cycle_graph_on_units(u_edges, sigma_cyc, d_pre_set, sf_of, f_hat)

    def install_sf_band(x: int, y: int) -> bool:
        if T_rec[x] is not None:
            check(T_rec[x] == y and T_rec[y] == x)
            return False
        su, sw = sf_of[x], sf_of[y]
        check(su != sw)
        lu, lw = inter_in_sf[su], inter_in_sf[sw]
        check(len(lu) == len(lw) and len(lu) >= 1)
        k = len(lu)
        iu, iw = pos_in_inter[su][x], pos_in_inter[sw][y]
        for t in range(k):
            dx, dy = lu[(iu + t) % k], lw[(iw - t) % k]
            if T_rec[dx] is not None or T_rec[dy] is not None:
                check(T_rec[dx] == dy and T_rec[dy] == dx)
            T_rec[dx], T_rec[dy] = dy, dx
        return True

    for idx_e, off in zip(E_adj, off_adj):
        z, uz = u_edges[idx_e]
        install_sf_band(inter_in_sf[sf_of[z]][0], inter_in_sf[sf_of[uz]][off])

    for (ia, ib), off in zip(Pi_dip, off_seed):
        su, sw = F_seed[ia], F_seed[ib]
        install_sf_band(inter_in_sf[su][0], inter_in_sf[sw][off])

    s_loc_set = set(S_loc)
    b_offset = 0
    loc_idx = 0
    for (ia, ib), is_anc in zip(Pi_dip, alpha_anc):
        if not is_anc:
            continue
        fa1, fb1 = F_seed[ia], F_seed[ib]
        nb_sorted = sorted((jhat_adj[fa1] | jhat_adj[fb1]) - {fa1, fb1})
        w_m = len(nb_sorted)
        hits = sorted(x - b_offset for x in s_loc_set if b_offset <= x < b_offset + w_m)
        check(len(hits) == 2, "S_loc slice did not contain exactly two indices")
        su2, sw2 = nb_sorted[hits[0]], nb_sorted[hits[1]]
        install_sf_band(inter_in_sf[su2][0], inter_in_sf[sw2][off_loc[loc_idx]])
        loc_idx += 1
        b_offset += w_m
    check(loc_idx == len(off_loc))

    ch = True
    while ch:
        ch = False
        for idx_e, (z, uz) in enumerate(u_edges):
            if sigma_cyc[idx_e] and T_rec[z] is not None and T_rec[uz] is not None:
                if install_sf_band(U[T_rec[z]], U[T_rec[uz]]):
                    ch = True
    check(all(val is not None for val in T_rec), "Theorem 1 decoder left unassigned darts")
    return [int(val) for val in T_rec]


# ---------------------------------------------------------------------------
# Parallel-bundle extraction & Theorem 2 Unnamed Bundle Decoder
# ---------------------------------------------------------------------------


def reconstruct_intervals_from_masks(
    faces: list[list[int]], tau_dart: list[int], beta_start: list[int]
) -> tuple[list[list[int]], list[list[int]]]:
    raw_ivs: list[tuple[int, int, list[int]]] = []
    per_face_starts: list[list[int]] = [[] for _ in range(len(faces))]
    for u, cyc in enumerate(faces):
        m0 = min(cyc)
        i0 = cyc.index(m0)
        lin = cyc[i0:] + cyc[:i0]
        lu = [d for d in lin if tau_dart[d] == 3]
        if not lu:
            continue
        starts = [i for i, d in enumerate(lu) if beta_start[d] == 1]
        check(len(starts) >= 1, "Non-empty inter-face list missing start mark")
        m_u = len(starts)
        for r in range(m_u):
            s_idx = starts[r]
            e_idx = starts[(r + 1) % m_u]
            if m_u == 1:
                iv = lu[s_idx:] + lu[:s_idx]
            elif s_idx < e_idx:
                iv = lu[s_idx:e_idx]
            else:
                iv = lu[s_idx:] + lu[:e_idx]
            raw_ivs.append((iv[0], u, iv))
            per_face_starts[u].append(iv[0])

    raw_ivs.sort(key=lambda item: item[0])
    all_intervals = [item[2] for item in raw_ivs]
    idx_by_start = {item[0]: idx for idx, item in enumerate(raw_ivs)}
    face_slots = [[idx_by_start[sd] for sd in per_face_starts[u]] for u in range(len(faces))]
    return all_intervals, face_slots


def extract_bundles_and_beta_start(
    faces: list[list[int]], face_of: list[int], T: list[int]
) -> tuple[list[int], list[int], list[list[int]], list[tuple[int, int]]]:
    n_darts = len(T)
    f_cnt = len(faces)
    tau_dart = [0] * n_darts
    inter_lists: list[list[int]] = [[] for _ in range(f_cnt)]

    for u, cyc in enumerate(faces):
        m0 = min(cyc)
        i0 = cyc.index(m0)
        lin = cyc[i0:] + cyc[:i0]
        pos_lin = {d: i for i, d in enumerate(lin)}
        for i, d in enumerate(lin):
            td = T[d]
            if td == d:
                tau_dart[d] = 0
            elif face_of[td] == u:
                tau_dart[d] = 1 if i < pos_lin[td] else 2
            else:
                tau_dart[d] = 3
                inter_lists[u].append(d)

    next_inter: dict[int, int] = {}
    prev_inter: dict[int, int] = {}
    for lu in inter_lists:
        q = len(lu)
        for i, d in enumerate(lu):
            next_inter[d] = lu[(i + 1) % q]
            prev_inter[d] = lu[(i - 1) % q]

    visited_inter: set[int] = set()
    beta_start = [0] * n_darts
    raw_pairs: list[tuple[list[int], list[int]]] = []
    for u in range(f_cnt):
        for d0 in inter_lists[u]:
            if d0 in visited_inter:
                continue
            start_x = d0
            while True:
                px = prev_inter[start_x]
                if px == d0:
                    break
                if T[px] == next_inter[T[start_x]]:
                    start_x = px
                else:
                    break
            x_chain = [start_x]
            while True:
                nx = next_inter[x_chain[-1]]
                if nx == start_x:
                    break
                if T[nx] == prev_inter[T[x_chain[-1]]]:
                    x_chain.append(nx)
                else:
                    break
            y_chain = [T[x] for x in reversed(x_chain)]
            for x, y in zip(x_chain, y_chain):
                visited_inter.add(x)
                visited_inter.add(y)
            beta_start[x_chain[0]] = 1
            beta_start[y_chain[0]] = 1
            raw_pairs.append((x_chain, y_chain))

    dec_intervals, face_slots = reconstruct_intervals_from_masks(faces, tau_dart, beta_start)
    idx_of_start = {iv[0]: idx for idx, iv in enumerate(dec_intervals)}
    bundles = []
    for xc, yc in raw_pairs:
        ia, ib = idx_of_start[xc[0]], idx_of_start[yc[0]]
        check(dec_intervals[ia] == xc and dec_intervals[ib] == yc)
        bundles.append((min(ia, ib), max(ia, ib)))
    bundles.sort()

    # Check topological Euler bounds on R_tilde:
    n = n_darts // 12
    c_1 = sum(1 for sl in face_slots if not sl)
    r_adj = {u: [] for u in range(f_cnt)}
    for ia, ib in bundles:
        ua, ub = face_of[dec_intervals[ia][0]], face_of[dec_intervals[ib][0]]
        r_adj[ua].append(ub)
        r_adj[ub].append(ua)
    f_vis = [False] * f_cnt
    c_ge3 = 0
    comp_cnt = 0
    for u0 in range(f_cnt):
        if not f_vis[u0]:
            comp_cnt += 1
            comp = [u0]
            f_vis[u0] = True
            q = deque([u0])
            while q:
                u = q.popleft()
                for w in r_adj[u]:
                    if not f_vis[w]:
                        f_vis[w] = True
                        comp.append(w)
                        q.append(w)
            if len(comp) >= 3:
                c_ge3 += 1
    check(comp_cnt == n + 1)
    e_tilde = len(bundles)
    b_1 = e_tilde - (n + 1)
    check(0 <= b_1 <= 2 * c_1 - c_ge3 <= 2 * c_1)
    check(n + 1 <= e_tilde <= n + 1 + 2 * c_1 - c_ge3 <= 3 * n + 1)
    return tau_dart, beta_start, dec_intervals, bundles


def encode_thm2_bundle_decoder(A: list[int], U: list[int], T: list[int], mod2: bool):
    n_darts = len(A)
    n = n_darts // 12
    _, faces, face_of = compute_faces(A, U)
    tau_dart, beta_start, intervals, bundles = extract_bundles_and_beta_start(faces, face_of, T)
    e_tilde = len(bundles)
    b_1 = e_tilde - (n + 1)

    iv_of_dart = {d: idx_iv for idx_iv, iv in enumerate(intervals) for d in iv}
    bun_of_iv: dict[int, int] = {}
    for b_idx, (ia, ib) in enumerate(bundles):
        bun_of_iv[ia] = b_idx
        bun_of_iv[ib] = b_idx

    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    comps_ut = ut_components(U, T)
    closed_ut = [c for c in comps_ut if all(T[d] != d for d in c)]
    cyc_darts = {d for c in closed_ut for d in c}
    sigma_cyc = [1 if z in cyc_darts else 0 for z, _ in u_edges]

    C = [U[T[d]] for d in range(n_darts)]
    atilde_cols: list[dict[int, Fraction]] = []
    for comp in closed_ut:
        x0 = min(comp)
        col: dict[int, Fraction] = {}
        for d in (x0, C[x0], C[C[x0]]):
            if tau_dart[d] != 3:
                continue
            ia = iv_of_dart[d]
            b_i = bun_of_iv[ia]
            fa_iv, _ = bundles[b_i]
            sgn = 1 if ia == fa_iv else -1
            col[b_i] = col.get(b_i, Fraction(0)) + Fraction(sgn)
        atilde_cols.append({k: val for k, val in col.items() if val != 0})

    row_basis: list[int] = []
    if mod2:
        pivots_f2: dict[int, int] = {}
        for r_idx in range(e_tilde):
            mask = 0
            for c_idx, col in enumerate(atilde_cols):
                if int(col.get(r_idx, Fraction(0))) % 2 != 0:
                    mask |= 1 << c_idx
            x = mask
            for p_bit, p_vec in pivots_f2.items():
                if (x >> p_bit) & 1:
                    x ^= p_vec
            if x:
                pivots_f2[x.bit_length() - 1] = x
                row_basis.append(r_idx)
                if len(row_basis) == n + 1:
                    break
    else:
        pivots_q: dict[int, list[Fraction]] = {}
        for r_idx in range(e_tilde):
            w = [atilde_cols[c_idx].get(r_idx, Fraction(0)) for c_idx in range(n + 1)]
            if not any(w):
                continue
            for p_i in sorted(pivots_q):
                if w[p_i] != 0:
                    fac = w[p_i]
                    pv = pivots_q[p_i]
                    for j in range(p_i, n + 1):
                        w[j] -= fac * pv[j]
            nz = next((j for j in range(n + 1) if w[j] != 0), None)
            if nz is not None:
                inv = Fraction(1, 1) / w[nz]
                pivots_q[nz] = [val * inv for val in w]
                row_basis.append(r_idx)
                if len(row_basis) == n + 1:
                    break
    check(len(row_basis) == n + 1, "Failed to extract (n+1)-row basis of A_tilde")

    b_rows_set = set(row_basis)
    pre_bundles = [bundles[idx] for idx in range(e_tilde) if idx not in b_rows_set]
    check(len(pre_bundles) == b_1)
    S_pre = sorted(iv_i for pr in pre_bundles for iv_i in pr)
    pos_spre = {iv_i: i for i, iv_i in enumerate(S_pre)}
    Pi_pre = sorted((pos_spre[ia], pos_spre[ib]) for ia, ib in pre_bundles)

    s_pre_set = set(S_pre)
    rem_ivs = [idx for idx in range(2 * e_tilde) if idx not in s_pre_set]
    check(len(rem_ivs) == 2 * (n + 1))
    rem_pos_of_iv = {iv_idx: pos for pos, iv_idx in enumerate(rem_ivs)}

    rem_bundles = sorted(
        (rem_pos_of_iv[bundles[b_idx][0]], rem_pos_of_iv[bundles[b_idx][1]])
        for b_idx in row_basis
    )
    rem_bun_of_pos = {}
    for rb_idx, (pa, pb) in enumerate(rem_bundles):
        rem_bun_of_pos[pa] = rb_idx
        rem_bun_of_pos[pb] = rb_idx

    rem_unit_of_dart = {
        d: rem_pos_of_iv[iv_idx]
        for d, iv_idx in iv_of_dart.items()
        if iv_idx not in s_pre_set
    }
    jbun_adj = build_simple_cycle_graph_on_units(u_edges, sigma_cyc, set(), rem_unit_of_dart, 2 * (n + 1))
    check(sum(len(s) for s in jbun_adj.values()) <= 6 * (n + 1))

    E_adj_bun: list[int] = []
    adj_rb: set[int] = set()
    for idx_e, (z, uz) in enumerate(u_edges):
        pz = rem_unit_of_dart.get(z, -1)
        puz = rem_unit_of_dart.get(uz, -1)
        if pz >= 0 and puz >= 0 and pz != puz and rem_bun_of_pos[pz] == rem_bun_of_pos[puz]:
            rb_i = rem_bun_of_pos[pz]
            if rb_i not in adj_rb:
                adj_rb.add(rb_i)
                E_adj_bun.append(idx_e)

    init_rb = set(adj_rb)
    pairs_2: list[frozenset[int]] = []
    arrows_1to1: list[tuple[int, int]] = []
    triples_3: list[frozenset[int]] = []
    bmat_cols: list[dict[int, Fraction]] = []
    for comp in closed_ut:
        x0 = min(comp)
        rb_bands = []
        for d in (x0, C[x0], C[C[x0]]):
            pz = rem_unit_of_dart.get(d, -1)
            if pz < 0:
                continue
            rb_i = rem_bun_of_pos[pz]
            pa, _ = rem_bundles[rb_i]
            rb_bands.append((rb_i, 1 if pz == pa else -1))
        r_b = len(rb_bands)
        cvec: dict[int, Fraction] = {}
        for rb_i, sgn in rb_bands:
            cvec[rb_i] = cvec.get(rb_i, Fraction(0)) + Fraction(sgn)
        cvec = {k: val for k, val in cvec.items() if val != 0}
        bmat_cols.append(cvec)
        if r_b == 1:
            init_rb.add(rb_bands[0][0])
        elif r_b == 2:
            if rb_bands[0][0] != rb_bands[1][0]:
                pairs_2.append(frozenset((rb_bands[0][0], rb_bands[1][0])))
            else:
                check(rb_bands[0][0] in adj_rb or not cvec)
        elif r_b == 3:
            dl = [p for p, _ in rb_bands]
            dd = set(dl)
            if len(dd) == 3:
                triples_3.append(frozenset(dd))
            elif len(dd) == 2:
                p_i = [dp for dp in dd if dl.count(dp) == 2][0]
                p_j = [dp for dp in dd if dl.count(dp) == 1][0]
                arrows_1to1.append((p_i, p_j))
                if p_i not in adj_rb:
                    check(p_i not in cvec and set(cvec.keys()) == {p_j})
            else:
                check(next(iter(dd)) in adj_rb)

    def close_rb(s_in: set[int]) -> set[int]:
        k_set = set(s_in)
        ch = True
        while ch:
            ch = False
            for src, dst in arrows_1to1:
                if src in k_set and dst not in k_set:
                    k_set.add(dst)
                    ch = True
            for e2 in pairs_2 + triples_3:
                diff = e2 - k_set
                if len(diff) == 1:
                    k_set.update(diff)
                    ch = True
        return k_set

    known = close_rb(init_rb)
    red0_seeds: set[int] = set()
    while True:
        rem = set(range(n + 1)) - known
        if not rem:
            break
        pick = None
        for src, dst in arrows_1to1:
            if dst in rem:
                pick = src
                break
        if pick is None:
            for e2 in pairs_2:
                if e2 & rem:
                    pick = min(e2 & rem)
                    break
        if pick is None:
            for t3 in triples_3:
                if len(t3 & rem) == 2:
                    pick = min(t3 & rem)
                    break
        if pick is None:
            break
        red0_seeds.add(pick)
        nk = close_rb(known | {pick})
        check(len(nk) - len(known) >= 2)
        known = nk

    rem_core = set(range(n + 1)) - known
    loc_pairs: list[tuple[int, int]] = []
    if rem_core:
        if mod2:
            core_t3 = [t3 for t3 in triples_3 if t3 <= rem_core]
            core_global = find_f2_sharp_half_seed(rem_core, core_t3)
        else:
            core_cols = []
            for col in bmat_cols:
                rc = {r: val for r, val in col.items() if r in rem_core and val != 0}
                if rc:
                    check(len(rc) == 3)
                    core_cols.append(rc)
            core_global, loc_pairs = find_q_localized_core_seeds(rem_core, core_cols, rem_bundles, jbun_adj)
    else:
        core_global = set()

    global_seeds = red0_seeds | core_global
    check(len(global_seeds) <= (n + 1 - len(loc_pairs)) // 2 <= (n + 1) // 2)

    S_seed = sorted(pos_u for rb_i in global_seeds for pos_u in rem_bundles[rb_i])
    pos_sseed = {pos_u: i for i, pos_u in enumerate(S_seed)}
    loc_map = dict(loc_pairs)
    entries = sorted(
        ((pos_sseed[rem_bundles[rb_i][0]], pos_sseed[rem_bundles[rb_i][1]]), rb_i)
        for rb_i in global_seeds
    )
    Pi_seed = [e[0] for e in entries]
    alpha_anc = [1 if e[1] in loc_map else 0 for e in entries]
    S_loc: list[int] = []
    b_offset = 0
    for _, rb1 in entries:
        if rb1 not in loc_map:
            continue
        rb2 = loc_map[rb1]
        pa1, pb1 = rem_bundles[rb1]
        nb_sorted = sorted((jbun_adj[pa1] | jbun_adj[pb1]) - {pa1, pb1})
        pa2, pb2 = rem_bundles[rb2]
        S_loc.extend([b_offset + nb_sorted.index(pa2), b_offset + nb_sorted.index(pb2)])
        b_offset += len(nb_sorted)
    check(b_offset <= 2 * (n + 1) and all(0 <= x <= 2 * n + 1 for x in S_loc))

    code = (tau_dart, beta_start, sigma_cyc, S_pre, Pi_pre, E_adj_bun, S_seed, Pi_seed, alpha_anc, S_loc)
    return code, b_1, len(global_seeds), len(loc_pairs)


def decode_thm2_bundle_decoder(A: list[int], U: list[int], code) -> list[int]:
    """Unnamed Theorem 2 Decoder using ONLY (A, U) and code (zero offsets)."""
    tau_dart, beta_start, sigma_cyc, S_pre, Pi_pre, E_adj_bun, S_seed, Pi_seed, alpha_anc, S_loc = code
    n_darts = len(A)
    _, faces, _ = compute_faces(A, U)
    T_rec: list[int | None] = [None] * n_darts

    for cyc in faces:
        m0 = min(cyc)
        i0 = cyc.index(m0)
        lin = cyc[i0:] + cyc[:i0]
        st: list[int] = []
        for d in lin:
            tv = tau_dart[d]
            if tv == 0:
                T_rec[d] = d
            elif tv == 1:
                st.append(d)
            elif tv == 2:
                od = st.pop()
                T_rec[od], T_rec[d] = d, od
        check(not st)

    intervals, _ = reconstruct_intervals_from_masks(faces, tau_dart, beta_start)
    iv_of_dart = {d: idx for idx, iv in enumerate(intervals) for d in iv}

    def install_bun_idx(ia: int, ib: int) -> bool:
        iva, ivb = intervals[ia], intervals[ib]
        if T_rec[iva[0]] is not None:
            check(T_rec[iva[0]] == ivb[-1] and T_rec[ivb[-1]] == iva[0])
            return False
        check(len(iva) == len(ivb))
        k = len(iva)
        for t in range(k):
            dx, dy = iva[t], ivb[k - 1 - t]
            T_rec[dx], T_rec[dy] = dy, dx
        return True

    for ia, ib in Pi_pre:
        install_bun_idx(S_pre[ia], S_pre[ib])

    s_pre_set = set(S_pre)
    rem_ivs = [idx for idx in range(len(intervals)) if idx not in s_pre_set]
    rem_pos_of_iv = {iv_idx: pos for pos, iv_idx in enumerate(rem_ivs)}
    rem_unit_of_dart = {d: rem_pos_of_iv[iv_idx] for d, iv_idx in iv_of_dart.items() if iv_idx not in s_pre_set}

    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    jbun_adj = build_simple_cycle_graph_on_units(u_edges, sigma_cyc, set(), rem_unit_of_dart, len(rem_ivs))

    for idx_e in E_adj_bun:
        z, uz = u_edges[idx_e]
        install_bun_idx(iv_of_dart[z], iv_of_dart[uz])

    for ia, ib in Pi_seed:
        install_bun_idx(rem_ivs[S_seed[ia]], rem_ivs[S_seed[ib]])

    s_loc_set = set(S_loc)
    b_offset = 0
    for (ia, ib), is_anc in zip(Pi_seed, alpha_anc):
        if not is_anc:
            continue
        pa1, pb1 = S_seed[ia], S_seed[ib]
        nb_sorted = sorted((jbun_adj[pa1] | jbun_adj[pb1]) - {pa1, pb1})
        w_m = len(nb_sorted)
        hits = sorted(x - b_offset for x in s_loc_set if b_offset <= x < b_offset + w_m)
        check(len(hits) == 2)
        install_bun_idx(rem_ivs[nb_sorted[hits[0]]], rem_ivs[nb_sorted[hits[1]]])
        b_offset += w_m

    ch = True
    while ch:
        ch = False
        for idx_e, (z, uz) in enumerate(u_edges):
            if sigma_cyc[idx_e] and T_rec[z] is not None and T_rec[uz] is not None:
                nx, ny = U[T_rec[z]], U[T_rec[uz]]
                if T_rec[nx] is None:
                    if install_bun_idx(iv_of_dart[nx], iv_of_dart[ny]):
                        ch = True
    check(all(val is not None for val in T_rec), "Theorem 2 decoder left unassigned darts")
    return [int(val) for val in T_rec]


# ---------------------------------------------------------------------------
# Lemmas 2-3 and Theorem 3 Unnamed Root-Sorted Planar 5-Coloring Decoder
# ---------------------------------------------------------------------------


def kempe_5color_planar_simple(
    verts: list[int], adj_input: dict[int, set[int]], swap_counter: list[int] | None = None
) -> dict[int, int]:
    adj = {u: set(adj_input[u]) & set(verts) for u in verts}
    alive = set(verts)
    elim_stack: list[tuple[int, list[int]]] = []
    while alive:
        cands = [x for x in alive if len(adj[x]) <= 5]
        check(bool(cands), "Planar graph had minimum degree >= 6")
        u = min(cands, key=lambda x: (len(adj[x]), x))
        nbs = sorted(adj[u])
        elim_stack.append((u, nbs))
        alive.remove(u)
        for w in nbs:
            adj[w].remove(u)

    col: dict[int, int] = {}
    cur_adj: dict[int, set[int]] = {u: set() for u in verts}
    while elim_stack:
        u, nbs = elim_stack.pop()
        for w in nbs:
            cur_adj[u].add(w)
            cur_adj[w].add(u)
        used = {col[w] for w in nbs}
        if len(used) < 5:
            col[u] = min(c for c in range(5) if c not in used)
            continue
        if swap_counter is not None:
            swap_counter[0] += 1
        swapped = False
        for i in range(5):
            for j in range(i + 1, 5):
                wi, wj = nbs[i], nbs[j]
                ci, cj = col[wi], col[wj]
                comp = {wi}
                q = deque([wi])
                while q:
                    x = q.popleft()
                    for y in cur_adj[x]:
                        if y != u and y not in comp and col[y] in (ci, cj):
                            comp.add(y)
                            q.append(y)
                if wj not in comp:
                    for x in comp:
                        col[x] = cj if col[x] == ci else ci
                    col[u] = ci
                    swapped = True
                    break
            if swapped:
                break
        check(swapped, "Kempe 5-coloring failed (non-planar obstruction)")

    for u in verts:
        check(0 <= col[u] < 5)
        for w in adj_input[u]:
            if w in col:
                check(col[u] != col[w], "Improper 5-coloring edge")
    return col


def decode_double_dyck_rooted_ribbon(word: str) -> tuple[list[list[int]], list[int]]:
    m2 = len(word)
    t_tree = list(range(m2))
    t_all = list(range(m2))
    st_sq: list[int] = []
    st_rd: list[int] = []
    for idx, ch in enumerate(word):
        if ch == "[":
            st_sq.append(idx)
        elif ch == "]":
            op = st_sq.pop()
            t_tree[op], t_tree[idx] = idx, op
            t_all[op], t_all[idx] = idx, op
        elif ch == "(":
            st_rd.append(idx)
        elif ch == ")":
            op = st_rd.pop()
            t_all[op], t_all[idx] = idx, op
        else:
            raise AssertionError(f"Unexpected Lemma 2 symbol {ch}")
    check(not st_sq and not st_rd, "Unbalanced brackets in Lemma 2 word")

    f_perm = [(t_tree[t] + 1) % m2 for t in range(m2)]
    vis = [False] * m2
    abs_v_cycles: list[list[int]] = []
    for h0 in range(m2):
        if not vis[h0]:
            cyc = []
            cur = h0
            while not vis[cur]:
                vis[cur] = True
                cyc.append(cur)
                cur = f_perm[cur]
            abs_v_cycles.append(cyc)
    return abs_v_cycles, t_all


def encode_double_dyck_rooted_ribbon(
    v_rot: dict[int, list[int]], edge_mate: dict[int, int], root_he: int
) -> tuple[str, list[list[int]], dict[int, tuple[int, int]]]:
    v_of_he: dict[int, int] = {}
    f_rot: dict[int, int] = {}
    for v_id, cyc in v_rot.items():
        m = len(cyc)
        for i, h in enumerate(cyc):
            v_of_he[h] = v_id
            f_rot[h] = cyc[(i + 1) % m]

    vis_v = {v_of_he[root_he]}
    tree_hes: set[int] = set()
    st_v = [v_of_he[root_he]]
    while st_v:
        u = st_v.pop()
        for h in v_rot[u]:
            mh = edge_mate[h]
            w = v_of_he[mh]
            if w not in vis_v:
                vis_v.add(w)
                tree_hes.add(h)
                tree_hes.add(mh)
                st_v.append(w)
    check(len(vis_v) == len(v_rot), "Ribbon component not connected")

    tour: list[int] = []
    cur = root_he
    while not tour or cur != root_he:
        tour.append(cur)
        t_cur = edge_mate[cur] if cur in tree_hes else cur
        cur = f_rot[t_cur]
    check(len(tour) == sum(len(cyc) for cyc in v_rot.values()), "F_hat failed to be a single cycle")

    pos_in_tour = {h: idx for idx, h in enumerate(tour)}
    chars = []
    for idx, h in enumerate(tour):
        midx = pos_in_tour[edge_mate[h]]
        if h in tree_hes:
            chars.append("[" if idx < midx else "]")
        else:
            chars.append("(" if idx < midx else ")")
    word = "".join(chars)

    abs_v_cycles, t_all = decode_double_dyck_rooted_ribbon(word)
    check(len(abs_v_cycles) == len(v_rot))
    for idx, h in enumerate(tour):
        check(tour[t_all[idx]] == edge_mate[h], "Lemma 2 edge pairing mismatch")
    orig_he_to_abs = {
        tour[abs_h]: (av, slot_idx)
        for av, acyc in enumerate(abs_v_cycles)
        for slot_idx, abs_h in enumerate(acyc)
    }
    return word, abs_v_cycles, orig_he_to_abs


def encode_thm3_vertex_cover_decoder(A: list[int], U: list[int], T: list[int], mod2: bool):
    n_darts = len(A)
    n = n_darts // 12
    _, faces, face_of = compute_faces(A, U)
    f_cnt = len(faces)

    tau_dart, beta_start, intervals, bundles = extract_bundles_and_beta_start(faces, face_of, T)
    _, face_slots = reconstruct_intervals_from_masks(faces, tau_dart, beta_start)

    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    comps_ut = ut_components(U, T)
    closed_ut = [c for c in comps_ut if all(T[d] != d for d in c)]
    cyc_darts = {d for c in closed_ut for d in c}
    sigma_cyc = [1 if z in cyc_darts else 0 for z, _ in u_edges]

    face_of_iv = [face_of[iv[0]] for iv in intervals]
    edge_mate: dict[int, int] = {}
    simp_adj: dict[int, set[int]] = {u: set() for u in range(f_cnt)}
    for ia, ib in bundles:
        edge_mate[ia] = ib
        edge_mate[ib] = ia
        ua, ub = face_of_iv[ia], face_of_iv[ib]
        check(ua != ub)
        simp_adj[ua].add(ub)
        simp_adj[ub].add(ua)

    f_vis = [False] * f_cnt
    comp_records = []
    for u0 in range(f_cnt):
        if f_vis[u0]:
            continue
        f_vis[u0] = True
        if not face_slots[u0]:
            continue
        comp_u = [u0]
        q = deque([u0])
        while q:
            u = q.popleft()
            for w in simp_adj[u]:
                if not f_vis[w]:
                    f_vis[w] = True
                    comp_u.append(w)
                    q.append(w)
        check(len(comp_u) >= 2)
        col_map = kempe_5color_planar_simple(comp_u, simp_adj)
        by_col = {c: [u for u in comp_u if col_map[u] == c] for c in range(5)}
        indep_set = set(max(by_col.values(), key=len))
        check(len(indep_set) >= (len(comp_u) + 4) // 5)
        cov_set = set(comp_u) - indep_set
        check(len(cov_set) >= 1)
        r_star = min(cov_set)
        comp_records.append((r_star, comp_u, cov_set, indep_set))

    comp_records.sort(key=lambda rec: rec[0])
    F_roots = [rec[0] for rec in comp_records]
    check(F_roots == sorted(F_roots) and len(set(F_roots)) == len(F_roots))

    words: list[str] = []
    delta_end: list[int] = []
    gamma_cov: list[int] = []
    cov_faces_ordered: list[int] = []
    rho_cov_ordered: list[int] = []
    indep_actual_faces: list[int] = []
    indep_rhos: list[int] = []
    ci_slot_of_c_iv: dict[int, tuple[int, int]] = {}

    for r_star, comp_u, cov_set, indep_set in comp_records:
        v_rot = {u: face_slots[u] for u in comp_u}
        root_he = face_slots[r_star][0]
        w_str, abs_v_cycles, orig_he_to_abs = encode_double_dyck_rooted_ribbon(v_rot, edge_mate, root_he)
        words.append(w_str)
        delta_end.extend([0] * (len(w_str) - 1) + [1])

        abs_to_face: dict[int, int] = {}
        abs_to_rho: dict[int, int] = {}
        for u in comp_u:
            for actual_slot, iv_idx in enumerate(face_slots[u]):
                av, abs_slot = orig_he_to_abs[iv_idx]
                if abs_slot == 0:
                    abs_to_face[av] = u
                    abs_to_rho[av] = actual_slot
        check(abs_to_face[0] == r_star and abs_to_rho[0] == 0)

        abs_to_indep_idx: dict[int, int] = {}
        for av in range(1, len(abs_v_cycles)):
            u = abs_to_face[av]
            if u in cov_set:
                gamma_cov.append(1)
                cov_faces_ordered.append(u)
                rho_cov_ordered.append(abs_to_rho[av])
            else:
                gamma_cov.append(0)
                w_idx = len(indep_actual_faces)
                abs_to_indep_idx[av] = w_idx
                indep_actual_faces.append(u)
                indep_rhos.append(abs_to_rho[av])

        for u in indep_set:
            for iv_w in face_slots[u]:
                iv_c = edge_mate[iv_w]
                check(face_of_iv[iv_c] in cov_set)
                av_w, slot_t = orig_he_to_abs[iv_w]
                ci_slot_of_c_iv[iv_c] = (abs_to_indep_idx[av_w], slot_t)

    W_concat = "".join(words)
    check(len(W_concat) == 2 * len(bundles) <= 6 * n + 2)
    check(len(gamma_cov) == n + 1)
    num_indep = len(indep_actual_faces)
    s_cov = len(cov_faces_ordered)
    check(s_cov == (n + 1) - num_indep and num_indep >= (n + 6) // 5)

    F_cov = sorted(cov_faces_ordered)
    pos_fcov = {u: i for i, u in enumerate(F_cov)}
    sigma_cov = [pos_fcov[u] for u in cov_faces_ordered]

    indep_idx_of_face = {u: idx for idx, u in enumerate(indep_actual_faces)}
    iv_of_dart = {d: idx for idx, iv in enumerate(intervals) for d in iv}
    E_adj_I: list[int] = []
    rho_adj_I: list[int] = []
    adj_indep: set[int] = set()
    for idx_e, (z, uz) in enumerate(u_edges):
        if not sigma_cyc[idx_e]:
            continue
        iv_z = iv_of_dart.get(z, -1)
        iv_uz = iv_of_dart.get(uz, -1)
        if iv_z < 0 or iv_uz < 0:
            continue
        for iv_c_cand, iv_i_cand in ((iv_z, iv_uz), (iv_uz, iv_z)):
            if iv_c_cand in ci_slot_of_c_iv and face_of_iv[iv_i_cand] in indep_idx_of_face:
                w_c, _ = ci_slot_of_c_iv[iv_c_cand]
                w_i = indep_idx_of_face[face_of_iv[iv_i_cand]]
                if w_c == w_i and w_c not in adj_indep:
                    adj_indep.add(w_c)
                    E_adj_I.append(idx_e)
                    rho_adj_I.append(indep_rhos[w_c])

    C_perm = [U[T[d]] for d in range(n_darts)]
    init_indep = set(adj_indep)
    pairs_2: list[frozenset[int]] = []
    arrows_1to1: list[tuple[int, int]] = []
    triples_3: list[frozenset[int]] = []
    bi_cols: list[dict[int, Fraction]] = []
    for comp in closed_ut:
        x0 = min(comp)
        i_bands: list[tuple[int, int]] = []
        for d in (x0, C_perm[x0], C_perm[C_perm[x0]]):
            if tau_dart[d] != 3:
                continue
            fd, ftd = face_of[d], face_of[T[d]]
            if fd in indep_idx_of_face:
                i_bands.append((indep_idx_of_face[fd], 1))
            elif ftd in indep_idx_of_face:
                i_bands.append((indep_idx_of_face[ftd], -1))
        r_i = len(i_bands)
        cvec: dict[int, Fraction] = {}
        for wi, sgn in i_bands:
            cvec[wi] = cvec.get(wi, Fraction(0)) + Fraction(sgn)
        cvec = {k: val for k, val in cvec.items() if val != 0}
        bi_cols.append(cvec)
        if r_i == 1:
            init_indep.add(i_bands[0][0])
        elif r_i == 2:
            if i_bands[0][0] != i_bands[1][0]:
                pairs_2.append(frozenset((i_bands[0][0], i_bands[1][0])))
            else:
                check(i_bands[0][0] in adj_indep or not cvec)
        elif r_i == 3:
            dl = [p for p, _ in i_bands]
            dd = set(dl)
            if len(dd) == 3:
                triples_3.append(frozenset(dd))
            elif len(dd) == 2:
                p_i = [dp for dp in dd if dl.count(dp) == 2][0]
                p_j = [dp for dp in dd if dl.count(dp) == 1][0]
                arrows_1to1.append((p_i, p_j))
                if p_i not in adj_indep:
                    check(p_i not in cvec and set(cvec.keys()) == {p_j})
            else:
                check(next(iter(dd)) in adj_indep)

    def close_indep(s_in: set[int]) -> set[int]:
        k_set = set(s_in)
        ch = True
        while ch:
            ch = False
            for src, dst in arrows_1to1:
                if src in k_set and dst not in k_set:
                    k_set.add(dst)
                    ch = True
            for e2 in pairs_2 + triples_3:
                diff = e2 - k_set
                if len(diff) == 1:
                    k_set.update(diff)
                    ch = True
        return k_set

    known = close_indep(init_indep)
    seed_indep: set[int] = set()
    while True:
        rem = set(range(num_indep)) - known
        if not rem:
            break
        pick = None
        for src, dst in arrows_1to1:
            if dst in rem:
                pick = src
                break
        if pick is None:
            for e2 in pairs_2:
                if e2 & rem:
                    pick = min(e2 & rem)
                    break
        if pick is None:
            for t3 in triples_3:
                if len(t3 & rem) == 2:
                    pick = min(t3 & rem)
                    break
        if pick is None:
            break
        seed_indep.add(pick)
        nk = close_indep(known | {pick})
        check(len(nk) - len(known) >= 2)
        known = nk

    rem_core = set(range(num_indep)) - known
    if rem_core:
        if mod2:
            core_t3 = [t3 for t3 in triples_3 if t3 <= rem_core]
            extra = find_f2_sharp_half_seed(rem_core, core_t3)
        else:
            core_cols = []
            for col in bi_cols:
                rc = {r: val for r, val in col.items() if r in rem_core and val != 0}
                if rc:
                    check(len(rc) == 3)
                    core_cols.append(rc)
            extra = find_q_unlocalized_berge_seed(rem_core, core_cols)
        seed_indep.update(extra)
        known = close_indep(known | extra)

    check(known == set(range(num_indep)) and not (seed_indep & adj_indep))
    s_seed = len(seed_indep)
    if mod2:
        check(s_seed <= num_indep // 2)
        check(s_cov + s_seed <= (9 * n + 8) // 10)
    else:
        check(s_seed <= (2 * num_indep) // 3)
        check(s_cov + s_seed <= (14 * n + 13) // 15)

    seed_mask_I = [1 if wi in seed_indep else 0 for wi in range(num_indep)]
    seed_w_sorted = sorted(seed_indep)
    seed_faces = [indep_actual_faces[wi] for wi in seed_w_sorted]
    rho_seed = [indep_rhos[wi] for wi in seed_w_sorted]
    F_seed_I = sorted(seed_faces)
    pos_fseed_I = {u: i for i, u in enumerate(F_seed_I)}
    sigma_seed_I = [pos_fseed_I[u] for u in seed_faces]

    # Check rotation-product bound <= 2^(6n):
    rot_faces = list(cov_faces_ordered) + [indep_actual_faces[wi] for wi in sorted(adj_indep)] + list(seed_faces)
    check(len(rot_faces) == len(set(rot_faces)) and not (set(rot_faces) & set(F_roots)))
    rot_prod = 1
    for rf in rot_faces:
        rot_prod *= len(face_slots[rf])
    check(rot_prod <= 2 ** (6 * n), "Rotation product exceeded 2^(6n)")

    code = (
        tau_dart, beta_start, sigma_cyc,
        F_roots, W_concat, delta_end, gamma_cov,
        F_cov, sigma_cov, rho_cov_ordered,
        E_adj_I, rho_adj_I,
        seed_mask_I, F_seed_I, sigma_seed_I, rho_seed,
    )
    return code, s_cov, s_seed, num_indep


def decode_thm3_vertex_cover_decoder(A: list[int], U: list[int], code) -> list[int]:
    """Unnamed Theorem 3 Round-Trip Decoder using ONLY (A, U) and code."""
    (
        tau_dart, beta_start, sigma_cyc,
        F_roots, W_concat, delta_end, gamma_cov,
        F_cov, sigma_cov, rho_cov_ordered,
        E_adj_I, rho_adj_I,
        seed_mask_I, F_seed_I, sigma_seed_I, rho_seed,
    ) = code
    n_darts = len(A)
    _, faces, face_of = compute_faces(A, U)
    T_rec: list[int | None] = [None] * n_darts

    for cyc in faces:
        m0 = min(cyc)
        i0 = cyc.index(m0)
        lin = cyc[i0:] + cyc[:i0]
        st: list[int] = []
        for d in lin:
            tv = tau_dart[d]
            if tv == 0:
                T_rec[d] = d
            elif tv == 1:
                st.append(d)
            elif tv == 2:
                od = st.pop()
                T_rec[od], T_rec[d] = d, od
        check(not st)

    intervals, face_slots = reconstruct_intervals_from_masks(faces, tau_dart, beta_start)
    iv_of_dart = {d: idx for idx, iv in enumerate(intervals) for d in iv}
    slot_pos_on_face = {
        iv_idx: (u, s_idx)
        for u, sls in enumerate(face_slots)
        for s_idx, iv_idx in enumerate(sls)
    }

    def install_bun_idx(ia: int, ib: int) -> bool:
        iva, ivb = intervals[ia], intervals[ib]
        if T_rec[iva[0]] is not None:
            check(T_rec[iva[0]] == ivb[-1])
            return False
        check(len(iva) == len(ivb))
        k = len(iva)
        for t in range(k):
            dx, dy = iva[t], ivb[k - 1 - t]
            T_rec[dx], T_rec[dy] = dy, dx
        return True

    comp_words: list[str] = []
    start = 0
    for idx, bit in enumerate(delta_end):
        if bit == 1:
            comp_words.append(W_concat[start : idx + 1])
            start = idx + 1
    check(len(comp_words) == len(F_roots))

    g_ptr = 0
    cov_ptr = 0
    indep_bundles: list[list[int]] = []
    ci_slot_of_c_iv: dict[int, tuple[int, int]] = {}
    cov_faces_set = set(F_roots) | set(F_cov)

    for comp_i, w_str in enumerate(comp_words):
        abs_v_cycles, t_all = decode_double_dyck_rooted_ribbon(w_str)
        av_of_he = {}
        aslot_of_he = {}
        for av, acyc in enumerate(abs_v_cycles):
            for s_idx, he in enumerate(acyc):
                av_of_he[he] = av
                aslot_of_he[he] = s_idx

        cov_face_of_av: dict[int, tuple[int, int]] = {0: (F_roots[comp_i], 0)}
        indep_idx_of_av: dict[int, int] = {}
        for av in range(1, len(abs_v_cycles)):
            is_cov = gamma_cov[g_ptr]
            g_ptr += 1
            if is_cov:
                u_face = F_cov[sigma_cov[cov_ptr]]
                u_rho = rho_cov_ordered[cov_ptr]
                cov_ptr += 1
                cov_face_of_av[av] = (u_face, u_rho)
            else:
                w_idx = len(indep_bundles)
                indep_idx_of_av[av] = w_idx
                indep_bundles.append([-1] * len(abs_v_cycles[av]))

        for he in range(len(w_str)):
            mhe = t_all[he]
            if he > mhe:
                continue
            av1, av2 = av_of_he[he], av_of_he[mhe]
            s1, s2 = aslot_of_he[he], aslot_of_he[mhe]
            if av1 in cov_face_of_av and av2 in cov_face_of_av:
                f1, r1 = cov_face_of_av[av1]
                f2, r2 = cov_face_of_av[av2]
                iv1 = face_slots[f1][(r1 + s1) % len(face_slots[f1])]
                iv2 = face_slots[f2][(r2 + s2) % len(face_slots[f2])]
                install_bun_idx(iv1, iv2)
            elif av1 in cov_face_of_av and av2 in indep_idx_of_av:
                f1, r1 = cov_face_of_av[av1]
                iv1 = face_slots[f1][(r1 + s1) % len(face_slots[f1])]
                w2 = indep_idx_of_av[av2]
                indep_bundles[w2][s2] = iv1
                ci_slot_of_c_iv[iv1] = (w2, s2)
            else:
                check(av2 in cov_face_of_av and av1 in indep_idx_of_av)
                f2, r2 = cov_face_of_av[av2]
                iv2 = face_slots[f2][(r2 + s2) % len(face_slots[f2])]
                w1 = indep_idx_of_av[av1]
                indep_bundles[w1][s1] = iv2
                ci_slot_of_c_iv[iv2] = (w1, s1)

    registered_w: set[int] = set()

    def register_indep_vertex(w_idx: int, actual_face: int, rho_w: int) -> bool:
        if w_idx in registered_w:
            return False
        registered_w.add(w_idx)
        d_w = len(indep_bundles[w_idx])
        check(len(face_slots[actual_face]) == d_w)
        changed_any = False
        for t in range(d_w):
            iv_w = face_slots[actual_face][(rho_w + t) % d_w]
            iv_c = indep_bundles[w_idx][t]
            if install_bun_idx(iv_w, iv_c):
                changed_any = True
        return changed_any

    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    for idx_e, rho_w in zip(E_adj_I, rho_adj_I):
        z, uz = u_edges[idx_e]
        iv_z, iv_uz = iv_of_dart.get(z, -1), iv_of_dart.get(uz, -1)
        check(iv_z >= 0 and iv_uz >= 0, "E_adj_I edge must join two inter-face bundle-intervals")
        if iv_z in ci_slot_of_c_iv and face_of[uz] not in cov_faces_set:
            w_idx, _ = ci_slot_of_c_iv[iv_z]
            register_indep_vertex(w_idx, face_of[uz], rho_w)
        else:
            w_idx, _ = ci_slot_of_c_iv[iv_uz]
            register_indep_vertex(w_idx, face_of[z], rho_w)

    seed_w_list = [wi for wi, bit in enumerate(seed_mask_I) if bit == 1]
    for ptr, wi in enumerate(seed_w_list):
        register_indep_vertex(wi, F_seed_I[sigma_seed_I[ptr]], rho_seed[ptr])

    ch = True
    while ch:
        ch = False
        for idx_e, (z, uz) in enumerate(u_edges):
            if sigma_cyc[idx_e] and T_rec[z] is not None and T_rec[uz] is not None:
                nx, ny = U[T_rec[z]], U[T_rec[uz]]
                if T_rec[nx] is None or T_rec[ny] is None:
                    iv_x, iv_y = iv_of_dart[nx], iv_of_dart[ny]
                    if iv_x in ci_slot_of_c_iv:
                        w_idx, slot_t = ci_slot_of_c_iv[iv_x]
                        f_w, slot_s = slot_pos_on_face[iv_y]
                    else:
                        w_idx, slot_t = ci_slot_of_c_iv[iv_y]
                        f_w, slot_s = slot_pos_on_face[iv_x]
                    d_w = len(face_slots[f_w])
                    rho_w = (slot_s - slot_t) % d_w
                    if register_indep_vertex(w_idx, f_w, rho_w):
                        ch = True

    check(all(val is not None for val in T_rec), "Theorem 3 decoder left unassigned darts")
    return [int(val) for val in T_rec]


# ---------------------------------------------------------------------------
# Fast fixture builders (K_4, Q_3, S^3 multi-face/cyclic witnesses, blisters)
# ---------------------------------------------------------------------------


def all_matchings(items: list[int]):
    if not items:
        yield []
        return
    first = items[0]
    for i in range(1, len(items)):
        for sub in all_matchings(items[1:i] + items[i + 1 :]):
            yield [(first, items[i])] + sub


def enumerate_loopfree_dipole_triples(A: list[int], U: list[int]):
    n_darts = len(A)
    n = n_darts // 12
    F, faces, face_of = compute_faces(A, U)
    num_fixed = 2 * n - 2
    records = []
    for M in all_matchings(list(range(2 * n + 2))):
        diffs = [len(faces[fa]) - len(faces[fb]) for fa, fb in M]
        s_abs = sum(abs(df) for df in diffs)
        if s_abs > num_fixed or (num_fixed - s_abs) % 2 != 0:
            continue
        rem_even = (num_fixed - s_abs) // 2
        for extra in itertools.product(range(rem_even + 1), repeat=n + 1):
            if sum(extra) != rem_even:
                continue
            ks = []
            ok = True
            for (fa, fb), df, ex in zip(M, diffs, extra):
                ka, kb = max(0, df) + ex, max(0, -df) + ex
                if len(faces[fa]) - ka < 1:
                    ok = False
                    break
                ks.append((ka, kb))
            if not ok:
                continue
            choice_lists = []
            for (fa, fb), (ka, kb) in zip(M, ks):
                fa_c, fb_c = faces[fa], faces[fb]
                k_act = len(fa_c) - ka
                opts = []
                for fix_a in itertools.combinations(fa_c, ka):
                    sa = set(fix_a)
                    la = [x for x in fa_c if x not in sa]
                    for fix_b in itertools.combinations(fb_c, kb):
                        sb = set(fix_b)
                        lb = [x for x in fb_c if x not in sb]
                        for off in range(k_act):
                            opts.append([(la[i], lb[(off - i) % k_act]) for i in range(k_act)])
                choice_lists.append(opts)
            for prod_choice in itertools.product(*choice_lists):
                T = list(range(n_darts))
                for pairs in prod_choice:
                    for x, y in pairs:
                        T[x], T[y] = y, x
                C = [U[T[x]] for x in range(n_darts)]
                bad = False
                c3 = 0
                for x in range(n_darts):
                    cx = C[x]
                    if cx == x or C[cx] == x:
                        bad = True
                        break
                    c3x = C[C[cx]]
                    if c3x == x:
                        c3 += 1
                    elif C[C[C[c3x]]] != x:
                        bad = True
                        break
                if bad or c3 != 6 * (n + 1):
                    continue
                comps = ut_components(U, T)
                if len(comps) != 2 * n or not all(len(c) == 6 for c in comps):
                    continue
                closed = [c for c in comps if all(T[u] != u for u in c)]
                B_bar = [[0] * (n + 1) for _ in range(n + 1)]
                for col, pt in enumerate(closed):
                    x = min(pt)
                    pos = {x, C[x], C[C[x]]}
                    for d in pt:
                        if d < T[d]:
                            sgn = 1 if d in pos else -1
                            fd, ftd = face_of[d], face_of[T[d]]
                            for row, (fa, fb) in enumerate(M):
                                if fd == fa and ftd == fb:
                                    B_bar[row][col] += sgn
                                elif fd == fb and ftd == fa:
                                    B_bar[row][col] -= sgn
                records.append((T, M, int_det(B_bar), B_bar))
    return records


def build_k4_and_cube_fixtures() -> tuple[tuple[list[int], list[int]], tuple[list[int], list[int]]]:
    U1 = [x ^ 1 for x in range(12)]
    v_sets = [(0, 2, 4), (1, 6, 8), (3, 7, 10), (5, 9, 11)]
    A1 = None
    for signs in itertools.product([0, 1], repeat=4):
        cand = [0] * 12
        for (a, b, c), s in zip(v_sets, signs):
            if s == 0:
                cand[a], cand[b], cand[c] = b, c, a
            else:
                cand[a], cand[c], cand[b] = c, b, a
        if len(compute_faces(cand, U1)[1]) == 4:
            A1 = cand
            break
    check(A1 is not None)

    edges_cube = [(v, v ^ (1 << b)) for v in range(8) for b in range(3) if v < (v ^ (1 << b))]
    coords = [((1 if (v >> 0) & 1 else -1), (1 if (v >> 1) & 1 else -1), (1 if (v >> 2) & 1 else -1)) for v in range(8)]
    v_darts: list[list[tuple[int, int]]] = [[] for _ in range(8)]
    for idx_e, (v_i, w_i) in enumerate(edges_cube):
        v_darts[v_i].append((2 * idx_e, w_i))
        v_darts[w_i].append((2 * idx_e + 1, v_i))
    A_cube = [0] * 24
    for v_i in range(8):
        (d0, w0), (d1, w1), (d2, _) = v_darts[v_i]
        vec0 = tuple(coords[w0][k] - coords[v_i][k] for k in range(3))
        vec1 = tuple(coords[w1][k] - coords[v_i][k] for k in range(3))
        cr = (
            vec0[1] * vec1[2] - vec0[2] * vec1[1],
            vec0[2] * vec1[0] - vec0[0] * vec1[2],
            vec0[0] * vec1[1] - vec0[1] * vec1[0],
        )
        if cr[0] * coords[v_i][0] + cr[1] * coords[v_i][1] + cr[2] * coords[v_i][2] > 0:
            A_cube[d0], A_cube[d1], A_cube[d2] = d1, d2, d0
        else:
            A_cube[d0], A_cube[d2], A_cube[d1] = d2, d1, d0
    U_cube = [x ^ 1 for x in range(24)]
    return (A1, U1), (A_cube, U_cube)


def find_cube_s3_witnesses(
    A_cube: list[int], U_cube: list[int]
) -> tuple[dict[tuple[int, ...], list[int]], dict[int, list[int]]]:
    """
    Find genuine 48-tetrahedron S^3 tables on Q_3 covering:
      - R(T) component size profiles (2,2,2), (1,2,3), and (1,1,4), AND
      - cyclic bundle Betti numbers b_1(R_tilde) in {1, 2}.
    """
    F, faces, face_of = compute_faces(A_cube, U_cube)
    ai = [0] * 24
    for i, x in enumerate(A_cube):
        ai[x] = i
    u_edges = [(z, U_cube[z]) for z in range(24) if z < U_cube[z]]

    def p3(lst):
        if not lst:
            yield []
            return
        f0 = lst[0]
        for i in range(1, len(lst)):
            for j in range(i + 1, len(lst)):
                rest = [lst[k] for k in range(1, len(lst)) if k != i and k != j]
                for sub in p3(rest):
                    yield [(f0, lst[i], lst[j])] + sub

    path_cands = []
    for e2_idx, (z2, uz2) in enumerate(u_edges):
        for x2, ux2 in ((z2, uz2), (uz2, z2)):
            for x1 in faces[face_of[ux2]]:
                e1_idx = next(i for i, e in enumerate(u_edges) if x1 in e)
                if e1_idx == e2_idx:
                    continue
                for ux3 in faces[face_of[x2]]:
                    e3_idx = next(i for i, e in enumerate(u_edges) if ux3 in e)
                    if e3_idx in (e1_idx, e2_idx):
                        continue
                    if face_of[ux2] == face_of[x2]:
                        cyc = faces[face_of[x2]]
                        i1, i2, i3, i4 = cyc.index(x1), cyc.index(ux2), cyc.index(x2), cyc.index(ux3)
                        if len({i1, i2, i3, i4}) < 4:
                            continue
                        a, b = min(i1, i2), max(i1, i2)
                        if (a < i3 < b) ^ (a < i4 < b):
                            continue
                    path_cands.append(((x1, ux2), (x2, ux3), {e1_idx, e2_idx, e3_idx}))

    same_f = [c for c in path_cands if face_of[c[0][1]] == face_of[c[1][0]]]
    diff_f = [c for c in path_cands if face_of[c[0][1]] != face_of[c[1][0]]]
    rng = random.Random(77)
    rng.shuffle(same_f)
    rng.shuffle(diff_f)

    by_prof: dict[tuple[int, ...], list[int]] = {}
    by_b1: dict[int, list[int]] = {}
    target_profs = {(2, 2, 2), (1, 2, 3), (1, 1, 4)}

    for b1_p, b2_p, used_e in same_f + diff_f:
        rem_e = [i for i in range(12) if i not in used_e]
        for tp in p3(rem_e):
            opts = []
            for ea, eb, ec in tp:
                za = u_edges[ea][0]
                opts.append(
                    [
                        ((U_cube[za], zb), (U_cube[zb], zc), (U_cube[zc], za))
                        for ob, oc in ((eb, ec), (ec, eb))
                        for zb in u_edges[ob]
                        for zc in u_edges[oc]
                    ]
                )
            for c1, c2, c3 in itertools.product(*opts):
                T = list(range(24))
                for x, y in (b1_p, b2_p) + c1 + c2 + c3:
                    T[x], T[y] = y, x
                if cyc_count([F[T[d]] for d in range(24)]) != 11:
                    continue
                C = [U_cube[T[d]] for d in range(24)]
                if cyc_count([ai[C[d]] for d in range(24)]) != 11:
                    continue

                f_adj = {i: set() for i in range(6)}
                for d in range(24):
                    if T[d] != d:
                        f_adj[face_of[d]].add(face_of[T[d]])
                f_vis = set()
                csz = []
                for f0 in range(6):
                    if f0 not in f_vis:
                        comp = {f0}
                        st = [f0]
                        while st:
                            cf = st.pop()
                            for nf in f_adj[cf]:
                                if nf not in comp:
                                    comp.add(nf)
                                    st.append(nf)
                        f_vis |= comp
                        csz.append(len(comp))
                prof = tuple(sorted(csz))
                if len(prof) != 3:
                    continue
                _, _, _, buns = extract_bundles_and_beta_start(faces, face_of, T)
                b1_val = len(buns) - 3
                need_prof = prof in target_profs and prof not in by_prof
                need_b1 = b1_val in (1, 2) and b1_val not in by_b1
                if not need_prof and not need_b1:
                    continue
                gen = [0] * 24
                for gi, ct in enumerate((c1, c2, c3), 1):
                    for px, py in ct:
                        gen[px], gen[py] = gi, -gi
                rels = [[gen[d] for d in fc if gen[d] != 0] for fc in faces]
                if check_trivial_group(3, rels):
                    verify_4colour_spherical_links(A_cube, U_cube, C)
                    if need_prof:
                        by_prof[prof] = T
                    if need_b1:
                        by_b1[b1_val] = T
                    if len(by_prof) == 3 and len(by_b1) == 2:
                        return by_prof, by_b1
    raise AssertionError("Failed to locate all Q_3 S^3 profiles and b_1 witnesses")


def attach_planar_cubic_blister(
    A: list[int], U: list[int], T: list[int], z0: int, want_b1_increase: bool
) -> tuple[list[int], list[int], list[int]]:
    """
    Insert a simple 3-connected 4-vertex cubic diamond into edge (z0, U[z0]) at fixed dart z0,
    preserving P(T') = 1, g(K_{T'}) = 0, and increasing c_1 by +1 (either preserving b_1 or
    strictly increasing b_1).
    """
    check(T[z0] == z0)
    m = len(A)
    n = m // 12
    w0 = U[z0]
    _, faces_old, face_of_old = compute_faces(A, U)
    check(face_of_old[z0] != face_of_old[w0])
    _, _, _, buns_old = extract_bundles_and_beta_start(faces_old, face_of_old, T)
    b1_old = len(buns_old) - (n + 1)

    A_new = list(A) + [0] * 12
    U_new = list(U) + [0] * 12
    for k in range(4):
        d0, d1, d2 = m + 3 * k, m + 3 * k + 1, m + 3 * k + 2
        A_new[d0], A_new[d1], A_new[d2] = d1, d2, d0

    def pair_u(x: int, y: int) -> None:
        U_new[x], U_new[y] = y, x

    found_wiring = False
    for u1_ord in ((m + 3, m + 4, m + 5), (m + 3, m + 5, m + 4)):
        for u2_ord in ((m + 6, m + 7, m + 8), (m + 6, m + 8, m + 7)):
            for u3_ord in ((m + 9, m + 10, m + 11), (m + 9, m + 11, m + 10)):
                A_new[u1_ord[0]], A_new[u1_ord[1]], A_new[u1_ord[2]] = u1_ord[1], u1_ord[2], u1_ord[0]
                A_new[u2_ord[0]], A_new[u2_ord[1]], A_new[u2_ord[2]] = u2_ord[1], u2_ord[2], u2_ord[0]
                A_new[u3_ord[0]], A_new[u3_ord[1]], A_new[u3_ord[2]] = u3_ord[1], u3_ord[2], u3_ord[0]
                pair_u(w0, m + 0)
                pair_u(m + 1, m + 3)
                pair_u(m + 2, m + 6)
                pair_u(m + 4, m + 7)
                pair_u(m + 5, m + 10)
                pair_u(m + 8, m + 11)
                pair_u(m + 9, z0)
                F_new, faces_new, face_of_new = compute_faces(A_new, U_new)
                if len(faces_new) == 2 * (n + 1) + 2:
                    found_wiring = True
                    break
            if found_wiring:
                break
        if found_wiring:
            break
    check(found_wiring, "Diamond blister wiring failed")

    F_new, faces_new, face_of_new = compute_faces(A_new, U_new)
    new_faces = [fid for fid, cyc in enumerate(faces_new) if all(d >= m for d in cyc)]
    check(len(new_faces) == 2)
    local_edges = [
        (z0, m + 9), (m + 1, m + 3), (m + 2, m + 6),
        (m + 4, m + 7), (m + 5, m + 10), (m + 8, m + 11),
    ]
    T_base = list(T) + list(range(m, m + 12))
    T_base[m + 0] = m + 0

    for cyc_idxs in itertools.combinations(range(6), 3):
        path_idxs = [i for i in range(6) if i not in cyc_idxs]
        ea, eb, ec = [local_edges[i] for i in cyc_idxs]
        za = ea[0]
        cyc_opts = [
            ((U_new[za], zb), (U_new[zb], zc), (U_new[zc], za))
            for ob, oc in ((eb, ec), (ec, eb))
            for zb in ob
            for zc in oc
        ]
        pe = [local_edges[i] for i in path_idxs]
        path_opts = [
            ((x1, uxm), (xm, ux3))
            for mid_i in range(3)
            for i1, i2 in [tuple(j for j in range(3) if j != mid_i)]
            for xm, uxm in (pe[mid_i], (pe[mid_i][1], pe[mid_i][0]))
            for x1 in pe[i1]
            for ux3 in pe[i2]
        ]
        for c_bands in cyc_opts:
            exp_f: dict[int, int] = {}
            for px, py in c_bands:
                exp_f[face_of_new[py]] = exp_f.get(face_of_new[py], 0) + 1
                exp_f[face_of_new[px]] = exp_f.get(face_of_new[px], 0) - 1
            for p_bands in path_opts:
                T_cand = list(T_base)
                for px, py in c_bands + p_bands:
                    T_cand[px], T_cand[py] = py, px
                if cyc_count([F_new[T_cand[d]] for d in range(m + 12)]) != 5 * (n + 1) + 1:
                    continue
                for f_ear, f_iso in (new_faces, (new_faces[1], new_faces[0])):
                    if any(face_of_new[T_cand[d]] != f_iso for d in faces_new[f_iso]):
                        continue
                    if abs(exp_f.get(f_ear, 0)) != 1:
                        continue
                    _, _, _, buns_cand = extract_bundles_and_beta_start(faces_new, face_of_new, T_cand)
                    b1_cand = len(buns_cand) - (n + 2)
                    if want_b1_increase and b1_cand > b1_old:
                        return A_new, U_new, T_cand
                    if (not want_b1_increase) and b1_cand == b1_old:
                        return A_new, U_new, T_cand
    raise AssertionError(f"No valid blister found (want_b1_increase={want_b1_increase})")


# ---------------------------------------------------------------------------
# Verification Suites 1-4
# ---------------------------------------------------------------------------


def verify_suite_1() -> None:
    print("[Suite 1] Verifying Lemma 1 (256-case H_6), exact constants/floors, and Proposition 1 (all-k nu_3 = k)...")
    # 1. Exhaustive Lemma 1 verification across all 16 directed 6-cycles and all 816 3-cycle multisets:
    valid_cycles = []
    for dip_ord in ((0, 1, 2), (0, 2, 1)):
        for s0, s1, s2 in itertools.product((1, -1), repeat=3):
            signs = {0: s0, 1: s1, 2: s2}
            enters = {d: (2 * d if signs[d] == 1 else 2 * d + 1) for d in (0, 1, 2)}
            exits = {d: (2 * d + 1 if signs[d] == 1 else 2 * d) for d in (0, 1, 2)}
            u_edges = tuple(
                sorted(
                    (min(exits[dip_ord[i]], enters[dip_ord[(i + 1) % 3]]),
                     max(exits[dip_ord[i]], enters[dip_ord[(i + 1) % 3]]))
                    for i in range(3)
                )
            )
            valid_cycles.append((u_edges, (s0, s1, s2)))
    check(len(valid_cycles) == 16)

    total_multisets = 0
    rank3_count = 0
    for c1, c2, c3 in itertools.combinations_with_replacement(valid_cycles, 3):
        total_multisets += 1
        (e1, s1), (e2, s2), (e3, s3) = c1, c2, c3
        det = (
            s1[0] * (s2[1] * s3[2] - s2[2] * s3[1])
            - s1[1] * (s2[0] * s3[2] - s2[2] * s3[0])
            + s1[2] * (s2[0] * s3[1] - s2[1] * s3[0])
        )
        adj = {u: set() for u in range(6)}
        for es in (e1, e2, e3):
            for a, b in es:
                adj[a].add(b)
                adj[b].add(a)
        if det == 0:
            continue
        rank3_count += 1
        check(abs(det) == 4, f"Expected |det| = 4, got {det}")
        for d1 in (0, 1, 2):
            nb_d1 = adj[2 * d1] | adj[2 * d1 + 1]
            check(
                any((2 * d2 in nb_d1 and 2 * d2 + 1 in nb_d1) for d2 in (0, 1, 2) if d2 != d1),
                "Lemma 1 localization failed",
            )
    check(total_multisets == 816 and rank3_count == 256)

    # 2. Exact constant, binomial, Vandermonde, factorial/double-factorial, and floor/ceiling identities:
    check((31 + 3, 2 + 1) == (34, 3))
    check((43 + 3, 2 + 1) == (46, 3))
    check((55 + 3, 1 + 1) == (58, 2))
    check((24 + 12 + 6 + 6 + 2, 0 + 0 + 0 + 0 + 1) == (50, 1))
    check((50 + 3, 1 + 1) == (53, 2))
    check((24 + 12 + 6 + 6 + 6 + 2, 0 + 0 + 0 + 1 + 0 + 1) == (56, 2))
    check((56 + 3, 2 + 1) == (59, 3))
    check(
        (24 + 12 + 6 + 2 + 12 + 6 + 1 + 2 + 6 + 1 + 2 + 6, 0 + 0 + 0 + 2 + 4 + 2 + 1 + 2 + 0 + 1 + 2 + 0)
        == (80, 14)
    )
    for m in range(1, 100):
        check(m <= 2 ** (m - 1))
    for a in range(0, 14):
        check(factorial(a) <= double_fact(2 * a - 1))
        for b in range(0, 14):
            check(factorial(a) * factorial(b) <= factorial(a + b) <= double_fact(2 * (a + b) - 1))
            check(double_fact(2 * a - 1) * double_fact(2 * b - 1) <= double_fact(2 * (a + b) - 1))
    for n in range(1, 501):
        check((n + 1) // 2 <= n)
        if n <= 30:
            check(sum(comb(2 * n + 2, 2 * r) for r in range(n + 2)) == 2 ** (2 * n + 1))
        i_min = (n + 2 + 4) // 5  # ceil((n + 2) / 5)
        check(n + 1 - (i_min + 1) // 2 == (9 * n + 8) // 10)
        check(n + 1 - (i_min + 2) // 3 == (14 * n + 13) // 15)
        four_colour_min = (n + 5) // 4
        check(n + 1 - (four_colour_min + 1) // 2 == (7 * n + 6) // 8)
        check(n + 1 - (four_colour_min + 2) // 3 == (11 * n + 10) // 12)

    # 3. Proposition 1: G_{3k-1}^oct for k = 1..5 (and exhaustive Q_3 census at k = 1):
    _, (A_cube, U_cube) = build_k4_and_cube_fixtures()
    recs_cube = enumerate_loopfree_dipole_triples(A_cube, U_cube)
    nu3_cube_hits = 0
    for _, _, dv, b_bar in recs_cube:
        if dv != 0:
            cols = [{r: Fraction(b_bar[r][c]) for r in range(3) if b_bar[r][c] != 0} for c in range(3)]
            if compute_exact_nu3_q({0, 1, 2}, cols) == 1:
                check(abs(dv) == 4)
                nu3_cube_hits += 1
    check(len(recs_cube) == 168 and nu3_cube_hits == 24)

    for k in range(1, 6):
        n = 3 * k - 1
        Ak, Uk, Tk, Mk = build_3connected_oct_witness(k)
        check(len(Ak) == 12 * n)
        verify_simple_3connected_cubic(Ak, Uk)
        Fk, faces_k, fof_k = compute_faces(Ak, Uk)
        check(len(faces_k) == 6 * k == 2 * n + 2)
        comps_k = ut_components(Uk, Tk)
        check(len(comps_k) == 2 * n and all(len(c) == 6 for c in comps_k))
        closed_k = [c for c in comps_k if all(Tk[d] != d for d in c)]
        check(len(closed_k) == 3 * k == n + 1)
        check(cyc_count([Fk[Tk[d]] for d in range(12 * n)]) == 5 * n + 1)
        if k == 1:
            check(all(fof_k[d] != fof_k[Tk[d]] for d in range(24) if Tk[d] != d))

        # Check B_bar determinant = +-4^k, M_adj = empty, and nu_3 = k:
        dip_of_f = {}
        for idx_p, (fa, fb) in enumerate(Mk):
            dip_of_f[fa] = (idx_p, 1)
            dip_of_f[fb] = (idx_p, -1)
        for z in range(12 * n):
            if z < Uk[z]:
                check(
                    fof_k[z] == fof_k[Uk[z]] or dip_of_f[fof_k[z]][0] != dip_of_f[fof_k[Uk[z]]][0],
                    "Expected M_adj = empty on G_{3k-1}^oct",
                )
        Ck = [Uk[Tk[d]] for d in range(12 * n)]
        b_mat = [[0] * (3 * k) for _ in range(3 * k)]
        q_cols = []
        supps = []
        for col_i, pt in enumerate(closed_k):
            x0 = min(pt)
            cdict: dict[int, Fraction] = {}
            for d in (x0, Ck[x0], Ck[Ck[x0]]):
                if fof_k[d] != fof_k[Tk[d]]:
                    p_i, sgn = dip_of_f[fof_k[d]]
                    b_mat[p_i][col_i] += sgn
                    cdict[p_i] = cdict.get(p_i, Fraction(0)) + Fraction(sgn)
            q_cols.append(cdict)
            supps.append(frozenset(cdict.keys()))
        check(abs(int_det(b_mat)) == 4**k)
        check(compute_exact_nu3_q(set(range(3 * k)), q_cols) == k)
        check(len(set(supps)) == k and all(len(s) == 3 for s in set(supps)))

    print("  Suite 1 passed (all 256 rank-3 H_6 cases, all constants/floors, and k=1..5 simple 3-connected nu_3=k family).")


def verify_suite_2(
    k4_fix, cube_fix, cube_profs: dict[tuple[int, ...], list[int]]
) -> None:
    print("[Suite 2] Verifying Theorem 1 (Unnamed Vandermonde S_loc Super-Face Q-Decoder)...")
    (A1, U1), (A_cube, U_cube) = k4_fix, cube_fix
    branch_hits: set[str] = set()
    decoded_cnt = 0

    # 1. All-k simple 3-connected cubic family G_{3k-1}^oct (k = 1..5):
    for k in range(1, 6):
        Ak, Uk, Tk, _ = build_3connected_oct_witness(k)
        code, c1, s_glob, r4 = encode_thm1_localized_superface_q(Ak, Uk, Tk, branch_hits)
        check(c1 == 0 and r4 == k and s_glob == k <= (3 * k) // 2)
        check(decode_thm1_localized_superface_q(Ak, Uk, code) == Tk)
        decoded_cnt += 1

    # 2. All full-Q-rank loop-free tables on K_4 (n=1) and Cube Q_3 (n=2):
    for A, U in ((A1, U1), (A_cube, U_cube)):
        for T, _, dv, _ in enumerate_loopfree_dipole_triples(A, U):
            if dv != 0:
                code, c1, s_glob, r4 = encode_thm1_localized_superface_q(A, U, T, branch_hits)
                check(c1 == 0 and s_glob <= ((len(A) // 12) + 1 - r4) // 2)
                check(decode_thm1_localized_superface_q(A, U, code) == T)
                decoded_cnt += 1

    # 3. Loop-dipole (2,2,2) and multi-face (1,2,3), (1,1,4) 48-tetrahedron S^3 tables on Q_3:
    for prof, Tw in sorted(cube_profs.items()):
        code, c1, _, _ = encode_thm1_localized_superface_q(A_cube, U_cube, Tw, branch_hits)
        check(c1 == prof.count(1))
        check(decode_thm1_localized_superface_q(A_cube, U_cube, code) == Tw)
        decoded_cnt += 1

    # 4. Non-native n = 3 odd-det (det = 7) and even-det (det = -12) dipole tables, plus non-cubic n = 1
    #    bridge/self-loop c_1 = 1, b_1 in {0, 1} tables:
    A3_s4 = [i + 1 if i % 3 < 2 else i - 2 for i in range(36)]
    U3_s4 = [
        3, 14, 18, 0, 16, 10, 26, 30, 11, 28, 5, 8, 27, 34, 1, 24, 4, 20,
        2, 23, 17, 33, 25, 19, 15, 22, 6, 12, 9, 32, 7, 35, 29, 21, 13, 31,
    ]
    T3_odd = [
        1, 0, 29, 34, 7, 18, 19, 4, 8, 23, 32, 15, 20, 14, 13, 11, 16, 21,
        5, 6, 12, 17, 30, 9, 35, 25, 28, 33, 26, 2, 22, 31, 10, 27, 3, 24,
    ]
    T3_even = [
        1, 0, 2, 34, 11, 18, 19, 10, 32, 23, 7, 4, 12, 14, 13, 15, 29, 25,
        5, 6, 31, 24, 35, 9, 21, 17, 28, 33, 26, 16, 30, 20, 8, 27, 3, 22,
    ]
    for T3_cur in (T3_odd, T3_even):
        code3, c1_3, sg3, r4_3 = encode_thm1_localized_superface_q(A3_s4, U3_s4, T3_cur, branch_hits)
        check(c1_3 == 0 and sg3 <= (4 - r4_3) // 2)
        check(decode_thm1_localized_superface_q(A3_s4, U3_s4, code3) == T3_cur)
        decoded_cnt += 1

    U1_nc = [1, 0, 3, 2, 5, 4, 7, 6, 9, 8, 11, 10]
    A1_nc = [8, 9, 11, 10, 0, 5, 2, 4, 6, 1, 3, 7]
    T1_nc_b0 = [6, 4, 10, 9, 1, 7, 0, 5, 11, 3, 2, 8]
    T1_nc_b1 = [4, 6, 10, 9, 0, 7, 1, 5, 11, 3, 2, 8]
    for T1_cur in (T1_nc_b0, T1_nc_b1):
        code1, c1_1, sg1, _ = encode_thm1_localized_superface_q(A1_nc, U1_nc, T1_cur, branch_hits)
        check(c1_1 == 1 and sg1 == 0)
        check(decode_thm1_localized_superface_q(A1_nc, U1_nc, code1) == T1_cur)
        decoded_cnt += 1

    # 5. Synthetic 17-dipole unit test exercising all 5 recursion branches of find_q_localized_core_seeds:
    syn_dips = [(2 * i, 2 * i + 1) for i in range(17)]
    syn_j: dict[int, set[int]] = {u: set() for u in range(34)}
    for a, b in ((15, 16), (17, 18), (19, 14), (15, 18), (19, 17), (16, 14)):
        syn_j[a].add(b)
        syn_j[b].add(a)
    syn_cols: list[dict[int, Fraction]] = [
        # Case 1 (row 2 has degree 1) + Case 2 (pair {0, 1}):
        {0: Fraction(1), 1: Fraction(1)},
        {0: Fraction(1), 1: Fraction(-1)},
        {0: Fraction(1), 1: Fraction(1), 2: Fraction(1)},
        # Case 3 (shared pair on {3, 4, 5, 6}):
        {3: Fraction(1), 4: Fraction(1), 5: Fraction(1)},
        {3: Fraction(1), 4: Fraction(1), 6: Fraction(1)},
        {3: Fraction(1), 5: Fraction(1), 6: Fraction(1)},
        {4: Fraction(1), 5: Fraction(1), 6: Fraction(1)},
        # Case 4 (multiplicity-3 rank-3 block on {7, 8, 9} with H_6 edges in syn_j):
        {7: Fraction(1), 8: Fraction(1), 9: Fraction(1)},
        {7: Fraction(-1), 8: Fraction(1), 9: Fraction(1)},
        {7: Fraction(1), 8: Fraction(-1), 9: Fraction(1)},
    ] + [
        # Case 5 (linear Fano plane on {10..16} of Q-rank 7, multiplicity 1):
        {10 + i: Fraction(1), 10 + (i + 1) % 7: Fraction(1), 10 + (i + 3) % 7: Fraction(1)}
        for i in range(7)
    ]
    g_syn, loc_syn = find_q_localized_core_seeds(set(range(17)), syn_cols, syn_dips, syn_j, branch_hits)
    check(len(loc_syn) == 1 and len(g_syn) <= (17 - 1) // 2)
    req_branches = {
        "loc_case1_deg1", "loc_case2_pair", "loc_case3_shared_pair",
        "loc_case4_tripartite_h6", "loc_case5_berge_cycle",
    }
    check(req_branches <= branch_hits, f"Missing localized Q branches: {sorted(req_branches - branch_hits)}")
    print(
        f"  Suite 2 passed ({decoded_cnt} unnamed Theorem 1 Q-decodings across k=1..5, n=1..3, and non-cubic c_1=1; "
        f"all 5 localized Q branches verified)."
    )


def verify_suite_3_and_4(
    k4_fix,
    cube_fix,
    cube_profs: dict[tuple[int, ...], list[int]],
    cube_b1: dict[int, list[int]],
) -> None:
    print("[Suites 3-4] Verifying Theorem 2 (bundle/J_bun), Lemmas 2-3 (Double-Dyck & Kempe 5-color), and Theorem 3 (9/10 & 14/15)...")
    (A1, U1), (A_cube, U_cube) = k4_fix, cube_fix

    # 1. Standalone Lemma 3 checks: 42-vertex geodesic icosahedron (degrees 5 and 6, min degree 5) forcing Kempe swaps!
    ico_tris = [
        (0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 1),
        (1, 6, 2), (2, 6, 7), (2, 7, 3), (3, 7, 8), (3, 8, 4),
        (4, 8, 9), (4, 9, 5), (5, 9, 10), (5, 10, 1), (1, 10, 6),
        (11, 7, 6), (11, 8, 7), (11, 9, 8), (11, 10, 9), (11, 6, 10),
    ]
    edge_mids: dict[tuple[int, int], int] = {}

    def get_mid(a: int, b: int) -> int:
        key = (min(a, b), max(a, b))
        if key not in edge_mids:
            edge_mids[key] = 12 + len(edge_mids)
        return edge_mids[key]

    geo_tris = []
    for a, b, c in ico_tris:
        ab, bc, ca = get_mid(a, b), get_mid(b, c), get_mid(c, a)
        geo_tris.extend([(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)])
    geo_adj: dict[int, set[int]] = {u: set() for u in range(42)}
    for a, b, c in geo_tris:
        for u, w in ((a, b), (b, c), (c, a)):
            geo_adj[u].add(w)
            geo_adj[w].add(u)
    check(sum(len(s) for s in geo_adj.values()) == 2 * (3 * 42 - 6) and min(len(s) for s in geo_adj.values()) == 5)
    swaps = [0]
    rng_k = random.Random(1)
    for _ in range(12):
        perm = list(range(42))
        rng_k.shuffle(perm)
        padj = {perm[u]: {perm[w] for w in geo_adj[u]} for u in range(42)}
        k_col = kempe_5color_planar_simple(list(range(42)), padj, swaps)
        max_ind = max(sum(1 for u in range(42) if k_col[u] == c) for c in range(5))
        check(max_ind >= (42 + 4) // 5)
    check(swaps[0] >= 1, "Expected Kempe swap branch to be exercised on min-degree-5 geodesic icosahedron")

    # 2. Build high-c_1 bundle-tree S^3 family (n = 2..12, c_1 = n, b_1 = 0) and cyclic S^3 family (n = 2..12, b_1 >= 1):
    tree_family = [(A_cube, U_cube, cube_profs[(1, 1, 4)])]
    for _ in range(10):
        At, Ut, Tt = tree_family[-1]
        _, _, fof_t = compute_faces(At, Ut)
        nxt_t = None
        for z_try in range(len(At)):
            if Tt[z_try] == z_try and fof_t[z_try] != fof_t[Ut[z_try]]:
                try:
                    nxt_t = attach_planar_cubic_blister(At, Ut, Tt, z_try, want_b1_increase=False)
                    break
                except AssertionError:
                    continue
        check(nxt_t is not None)
        tree_family.append(nxt_t)

    cyc_family = [(A_cube, U_cube, cube_b1[1]), (A_cube, U_cube, cube_b1[2])]
    for _ in range(10):
        Ac, Uc, Tc = cyc_family[-1]
        _, _, fof_c = compute_faces(Ac, Uc)
        nxt_c = None
        for want_inc in (True, False):
            for z_try in range(len(Ac)):
                if Tc[z_try] == z_try and fof_c[z_try] != fof_c[Uc[z_try]]:
                    try:
                        nxt_c = attach_planar_cubic_blister(Ac, Uc, Tc, z_try, want_b1_increase=want_inc)
                        break
                    except AssertionError:
                        continue
            if nxt_c is not None:
                break
        check(nxt_c is not None)
        cyc_family.append(nxt_c)

    thm2_cnt = 0
    thm3_cnt = 0

    # 3. Run Theorem 2 and Theorem 3 unnamed round-trip decoders across all families over F_2 and Q:
    for idx_t, (At, Ut, Tt) in enumerate(tree_family):
        nt = len(At) // 12
        if idx_t in (1, 5, 10):
            verify_4colour_spherical_links(At, Ut, [Ut[Tt[d]] for d in range(len(At))])
        for m2 in (True, False):
            c2, b1_v, sg2, _ = encode_thm2_bundle_decoder(At, Ut, Tt, mod2=m2)
            check(b1_v == 0 and sg2 <= (nt + 1) // 2 and len(c2[3]) == 0)
            check(decode_thm2_bundle_decoder(At, Ut, c2) == Tt)
            thm2_cnt += 1

            c3, scov3, sseed3, _ = encode_thm3_vertex_cover_decoder(At, Ut, Tt, mod2=m2)
            check(decode_thm3_vertex_cover_decoder(At, Ut, c3) == Tt)
            check(scov3 + sseed3 <= ((9 * nt + 8) // 10 if m2 else (14 * nt + 13) // 15))
            thm3_cnt += 1

    max_b1_seen = 0
    beat_n_plus_1 = False
    for idx_c, (Ac, Uc, Tc) in enumerate(cyc_family):
        nc = len(Ac) // 12
        if idx_c in (2, 6, 11):
            verify_4colour_spherical_links(Ac, Uc, [Uc[Tc[d]] for d in range(len(Ac))])
        for m2 in (True, False):
            c2, b1_v, sg2, _ = encode_thm2_bundle_decoder(Ac, Uc, Tc, mod2=m2)
            check(b1_v >= 1 and sg2 <= (nc + 1) // 2)
            check(decode_thm2_bundle_decoder(Ac, Uc, c2) == Tc)
            max_b1_seen = max(max_b1_seen, b1_v)
            thm2_cnt += 1

            c3, scov3, sseed3, _ = encode_thm3_vertex_cover_decoder(Ac, Uc, Tc, mod2=m2)
            check(decode_thm3_vertex_cover_decoder(Ac, Uc, c3) == Tc)
            if m2 and nc >= 10 and (9 * nc + 8) // 10 < nc:
                check(scov3 + sseed3 <= (9 * nc + 8) // 10 < nc)
                beat_n_plus_1 = True
            thm3_cnt += 1
    check(max_b1_seen >= 8 and beat_n_plus_1)

    # 4. Also test Theorem 2 & Theorem 3 on K_4, Q_3 loop-free/loop-dipole/multi-face, and G_{3k-1}^oct (k = 1..4):
    for A, U in ((A1, U1), (A_cube, U_cube)):
        for T, _, dv, _ in enumerate_loopfree_dipole_triples(A, U):
            if dv != 0:
                for m2 in ([True, False] if dv % 2 != 0 else [False]):
                    c2, b1_v, _, _ = encode_thm2_bundle_decoder(A, U, T, mod2=m2)
                    check(b1_v == 0 and decode_thm2_bundle_decoder(A, U, c2) == T)
                    thm2_cnt += 1
                    c3, _, _, _ = encode_thm3_vertex_cover_decoder(A, U, T, mod2=m2)
                    check(decode_thm3_vertex_cover_decoder(A, U, c3) == T)
                    thm3_cnt += 1

    for _, Tw in sorted(cube_profs.items()):
        for m2 in (True, False):
            c2, _, _, _ = encode_thm2_bundle_decoder(A_cube, U_cube, Tw, mod2=m2)
            check(decode_thm2_bundle_decoder(A_cube, U_cube, c2) == Tw)
            thm2_cnt += 1
            c3, _, _, _ = encode_thm3_vertex_cover_decoder(A_cube, U_cube, Tw, mod2=m2)
            check(decode_thm3_vertex_cover_decoder(A_cube, U_cube, c3) == Tw)
            thm3_cnt += 1

    for k in range(1, 5):
        Ak, Uk, Tk, _ = build_3connected_oct_witness(k)
        c2q, b1q, sgq, r4q = encode_thm2_bundle_decoder(Ak, Uk, Tk, mod2=False)
        check(b1q == 0 and r4q == k and sgq == k)
        check(decode_thm2_bundle_decoder(Ak, Uk, c2q) == Tk)
        thm2_cnt += 1
        c3q, _, _, _ = encode_thm3_vertex_cover_decoder(Ak, Uk, Tk, mod2=False)
        check(decode_thm3_vertex_cover_decoder(Ak, Uk, c3q) == Tk)
        thm3_cnt += 1

    # 5. Test Theorem 2 & Theorem 3 on non-native n = 3 odd/even-det tables and non-cubic n = 1 bridge/self-loop tables:
    A3_s4 = [i + 1 if i % 3 < 2 else i - 2 for i in range(36)]
    U3_s4 = [
        3, 14, 18, 0, 16, 10, 26, 30, 11, 28, 5, 8, 27, 34, 1, 24, 4, 20,
        2, 23, 17, 33, 25, 19, 15, 22, 6, 12, 9, 32, 7, 35, 29, 21, 13, 31,
    ]
    T3_odd = [
        1, 0, 29, 34, 7, 18, 19, 4, 8, 23, 32, 15, 20, 14, 13, 11, 16, 21,
        5, 6, 12, 17, 30, 9, 35, 25, 28, 33, 26, 2, 22, 31, 10, 27, 3, 24,
    ]
    T3_even = [
        1, 0, 2, 34, 11, 18, 19, 10, 32, 23, 7, 4, 12, 14, 13, 15, 29, 25,
        5, 6, 31, 24, 35, 9, 21, 17, 28, 33, 26, 16, 30, 20, 8, 27, 3, 22,
    ]
    for T3_cur, flags in ((T3_odd, (True, False)), (T3_even, (False,))):
        for m2 in flags:
            c2, b1_v, _, _ = encode_thm2_bundle_decoder(A3_s4, U3_s4, T3_cur, mod2=m2)
            check(b1_v == 0 and decode_thm2_bundle_decoder(A3_s4, U3_s4, c2) == T3_cur)
            thm2_cnt += 1
            c3, _, _, _ = encode_thm3_vertex_cover_decoder(A3_s4, U3_s4, T3_cur, mod2=m2)
            check(decode_thm3_vertex_cover_decoder(A3_s4, U3_s4, c3) == T3_cur)
            thm3_cnt += 1

    U1_nc = [1, 0, 3, 2, 5, 4, 7, 6, 9, 8, 11, 10]
    A1_nc = [8, 9, 11, 10, 0, 5, 2, 4, 6, 1, 3, 7]
    for T1_cur, exp_b1 in (
        ([6, 4, 10, 9, 1, 7, 0, 5, 11, 3, 2, 8], 0),
        ([4, 6, 10, 9, 0, 7, 1, 5, 11, 3, 2, 8], 1),
    ):
        for m2 in (True, False):
            c2, b1_v, _, _ = encode_thm2_bundle_decoder(A1_nc, U1_nc, T1_cur, mod2=m2)
            check(b1_v == exp_b1 and decode_thm2_bundle_decoder(A1_nc, U1_nc, c2) == T1_cur)
            thm2_cnt += 1
            c3, _, _, _ = encode_thm3_vertex_cover_decoder(A1_nc, U1_nc, T1_cur, mod2=m2)
            check(decode_thm3_vertex_cover_decoder(A1_nc, U1_nc, c3) == T1_cur)
            thm3_cnt += 1

    print(
        f"  Suite 3 passed ({thm2_cnt} offset-free Theorem 2 bundle/J_bun round-trip decodings over F_2 and Q; "
        f"max b_1(R_tilde)={max_b1_seen})."
    )
    print(
        f"  Suite 4 passed (Lemmas 2-3 verified with {swaps[0]} Kempe swaps; {thm3_cnt} unnamed Theorem 3 "
        f"root-sorted 5-coloring decodings verifying unconditional 9/10 and 14/15 bounds)."
    )


def main() -> None:
    t0 = time.time()
    verify_suite_1()
    k4_fix, cube_fix = build_k4_and_cube_fixtures()
    cube_profs, cube_b1 = find_cube_s3_witnesses(*cube_fix)
    verify_suite_2(k4_fix, cube_fix, cube_profs)
    verify_suite_3_and_4(k4_fix, cube_fix, cube_profs, cube_b1)
    dt = time.time() - t0
    print(f"\nALL CHECKS PASSED ({dt:.2f}s)")


if __name__ == "__main__":
    main()
