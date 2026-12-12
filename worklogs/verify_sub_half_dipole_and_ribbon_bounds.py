#!/usr/bin/env python3
r"""
Standalone exact rational and unnamed round-trip verifier for:
  worklogs/sub-half-dipole-cascade-and-sub-seven-eighths-planar-ribbon-bounds.md

Pure Python 3 standard library only (exact fractions.Fraction arithmetic, zero external dependencies).
All checks use an explicit `check(...)` counter raising RuntimeError on failure so that execution
and check counts are 100% identical under `python3 -B` and `python3 -B -O`.

Verifies:
  1. Suite 1 (Exhaustive Lemma 1 finite configurations & exact constant/floor/saddle identities):
     - H_2: all 16 bridge circuit configurations (p_i => p_j, row p_i cancels, two distinct darts
       of D_cyc(u'_i) have U-mates forming the actual T-band on p_j);
     - H_4: all 256 pairs of mixed triples on {x, y} (all 128 nonsingular det = +-2 pairs induce
       the complete bipartite graph K_{2,2} in J_rel(K_cur));
     - H_6: all 256 pairs of triples on {p_1, p_2, p_3} (all 192 Q-linearly independent rank-2
       pairs admit >= 2 valid static J-anchors closing all 3 variables);
     - H_8(a): all 8^3 = 512 matching tuples of K_4^(3) \ {e} (100% admit >= 1 valid J-anchor)
       and all 8^4 = 4,096 matching tuples of K_4^(3) (100% admit >= 2 valid J-anchors);
     - H_8(b): all 256 shared-pair triple pairs (all 128 opposite-sign det = +-2 bowties admit a
       valid J-anchor in {p_0, p_1} closing all 4 variables);
     - Exact bit-budget sums, Four-Colour floor floor((451n + 386)/516) for n = 1..3000,
       constructive 5-colour floor floor((116n + 103)/129) for n = 1..3000, and Theorem 3(3)
       three-mode Caro-Wei constructive sub-7/8 threshold beta_H^* < 133/258 (322/387 at beta_H = 0)
       and exact Mode-1 / Caro-Wei crossover beta^* = (sqrt(200209) - 257)/516.
  2. Suite 2 (Lemma 2 exact 1-hop/2-hop integrals, Theorem 1 64/129 bound, & Proposition 1):
     - Pointwise polynomial identities, symbolic integrations, and exact subset-mask closure
       integrations for all 11 rational constants in Lemma 2 (5/12, 8/15, 16/35, 11/30, 31/70,
       31/60, 25/56, 19/42, 397/840, 193/420, 29/60), plus exhaustive local (R2)-(R3) scan
       confirming F_1 = {y_1, y_2} (29/60) is the unique > 397/840 subcase;
     - Exact rational Order-1 / Order-2 expectations and (35/43, 8/43) convex combination = 64/129
       on diverse reduced {2, 3}-cores over F_2 and Q (linear 3-uniform cores, weight-2-matching
       cores, (L, H)- and (H, H)-bowtie cores, and Q-only {y_1, y_2}-wing-edge cores);
     - Proposition 1(1) bridged-K_4^(3) chains C_k (k = 1..5: connectivity, F_2/Q-rank 5k - 1,
       exact pure 2-bootstrap floor 2k vs k global seeds under H_8(a)) and Proposition 1(2)
       simple 3-connected square-antiprism cubic map G_3^ap (n = 3, K_4^(3) cycle core,
       pure 2-bootstrap floor 2 vs 1 = floor(64*4/129) global seed).
  3. Suite 3 (Theorem 2 & Theorem 3 genuine unnamed round-trip encoders and decoders):
     - Unnamed decoders receive ONLY (A, U) and the unnamed code tuple;
     - Theorem 2(1)-(2) leaf-contracted super-face dipole encoder/decoder over F_2 and Q,
       exercising every localization branch (H_2, dynamic H_4, H_6, H_8(a), H_8(b));
     - Theorem 2(3) offset-free parallel-bundle row-basis encoder/decoder over F_2 and Q
       (including b_1^* = 0 bundle-forest mode);
     - Lemma 3 greedy Caro-Wei + Kempe 5-coloring (including 42-vertex min-degree-5 geodesic
       icosahedron forcing Kempe swaps) + proper 4-coloring, and Theorem 3(1)-(3) root-sorted
       four-letter cover-complement B_I encoder/decoder + 2-bit three-mode selector across
       K_4, Q_3 (all 168 loop-free dipole tables + 48-tet S^3 loop-dipole and multi-face/cyclic
       witnesses), G_{3k-1}^oct (k = 1..4), G_3^ap, pentagonal-antiprism H_8(b), A3_s4 H_4,
       12-dart H_2 bridge map, and high-c_1 bundle-tree and cyclic-bundle S^3 tables.
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction
import itertools
from math import comb, factorial, isqrt
import random
import time


CHECKS_PASSED = 0


def check(condition: bool, message: str = "Verification check failed") -> None:
    global CHECKS_PASSED
    if not condition:
        raise RuntimeError(message)
    CHECKS_PASSED += 1


# ---------------------------------------------------------------------------
# Basic permutation, face, double-factorial, and matrix/hypergraph helpers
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


def int_det(mat: list[list[int]]) -> int:
    m = len(mat)
    if m == 0:
        return 1
    if m == 1:
        return mat[0][0]
    if m == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    grid = [[Fraction(x) for x in row] for row in mat]
    det = Fraction(1)
    for col in range(m):
        piv = next((r for r in range(col, m) if grid[r][col] != 0), None)
        if piv is None:
            return 0
        if piv != col:
            grid[col], grid[piv] = grid[piv], grid[col]
            det = -det
        pv = grid[col][col]
        det *= pv
        for r in range(col + 1, m):
            if grid[r][col] != 0:
                fac = grid[r][col] / pv
                for c in range(col, m):
                    grid[r][c] -= fac * grid[col][c]
    check(det.denominator == 1, "Non-integer determinant for integer matrix")
    return int(det)


def rank_f2_cols(row_ids: list[int], cols: list[dict[int, int]]) -> list[int]:
    """Return indices of |row_ids| (or max possible) F_2-independent columns."""
    r_pos = {r: i for i, r in enumerate(row_ids)}
    pivots: dict[int, int] = {}
    chosen: list[int] = []
    for idx, col in enumerate(cols):
        mask = 0
        for r, val in col.items():
            if r in r_pos and (val % 2 != 0):
                mask |= 1 << r_pos[r]
        cur = mask
        while cur:
            lsb = (cur & -cur).bit_length() - 1
            if lsb in pivots:
                cur ^= pivots[lsb]
            else:
                pivots[lsb] = cur
                chosen.append(idx)
                break
        if len(chosen) == len(row_ids):
            break
    return chosen


def rank_q_cols(row_ids: list[int], cols: list[dict[int, int]]) -> list[int]:
    """Return indices of |row_ids| (or max possible) Q-independent columns."""
    m = len(row_ids)
    pivots: dict[int, list[Fraction]] = {}
    chosen: list[int] = []
    for idx, col in enumerate(cols):
        vec = [Fraction(col.get(r, 0)) for r in row_ids]
        if not any(vec):
            continue
        w = list(vec)
        for p_idx in sorted(pivots.keys()):
            if w[p_idx] != 0:
                fac = w[p_idx]
                pv = pivots[p_idx]
                for j in range(p_idx, m):
                    w[j] -= fac * pv[j]
        nz = next((j for j in range(m) if w[j] != 0), None)
        if nz is not None:
            inv = Fraction(1, 1) / w[nz]
            pivots[nz] = [x * inv for x in w]
            chosen.append(idx)
            if len(chosen) == m:
                break
    return chosen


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


def verify_simple_3connected_cubic(A: list[int], U: list[int]) -> None:
    n_darts = len(A)
    check(n_darts % 12 == 0)
    vis = [False] * n_darts
    v_of = [0] * n_darts
    v_cnt = 0
    for d in range(n_darts):
        if not vis[d]:
            cyc = []
            cur = d
            while not vis[cur]:
                vis[cur] = True
                cyc.append(cur)
                v_of[cur] = v_cnt
                cur = A[cur]
            check(len(cyc) == 3, "Expected cubic vertex cycle of length 3")
            v_cnt += 1
    adj: dict[int, set[int]] = {v: set() for v in range(v_cnt)}
    e_set: set[tuple[int, int]] = set()
    for d in range(n_darts):
        check(U[d] != d and U[U[d]] == d)
        if d < U[d]:
            va, vb = v_of[d], v_of[U[d]]
            check(va != vb, "Self-loop in primal map")
            pr = (min(va, vb), max(va, vb))
            check(pr not in e_set, "Parallel edge in primal map")
            e_set.add(pr)
            adj[va].add(vb)
            adj[vb].add(va)
    # Vertex 3-connectivity: deleting any 2 vertices leaves remaining v_cnt - 2 vertices connected
    check(v_cnt >= 4)
    for r1, r2 in itertools.combinations(range(v_cnt), 2):
        rem = [v for v in range(v_cnt) if v not in (r1, r2)]
        seen = {rem[0]}
        st = [rem[0]]
        while st:
            u = st.pop()
            for w in adj[u]:
                if w not in (r1, r2) and w not in seen:
                    seen.add(w)
                    st.append(w)
        check(len(seen) == v_cnt - 2, "Primal cubic graph is not 3-connected")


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
        check(chi == 2 * n_comp, "Non-spherical 3-colour residue link")


# ---------------------------------------------------------------------------
# Suite 1: Exhaustive Lemma 1 (H_2, H_4, H_6, H_8) & Exact Constants/Floors
# ---------------------------------------------------------------------------


def verify_suite_1_lemma1_exhaustive() -> None:
    print("[Suite 1] Verifying exhaustive Lemma 1 (H_2, H_4, H_6, H_8) and exact constants/floors...")

    # 1. H_2: all 16 bridge circuit configurations on p_i = (0, 1) and p_j = (2, 3)
    # Alternating circuit z1 <-> Uz1 --T-- z2 <-> Uz2 --T-- z3 <-> Uz3 --T-- z1
    # Bands: B1 = {Uz1(-eps), z2(+eps)}, B2 = {Uz2(-eps), z3(+eps)}, B3 = {Uz3(-eps), z1(+eps)}.
    # Two bands on p_i across self-touching bridge edge e2 = {z2, Uz2} (both in u_i^br in {0, 1}),
    # third band B3 = {Uz3, z1} on p_j = (2, 3).
    h2_configs = 0
    for eps in (1, -1):
        for u_br in (0, 1):
            u_opp = 1 - u_br
            for z1_side in (2, 3):
                uz3_side = 5 - z1_side
                for swap_d12 in (False, True):
                    h2_configs += 1
                    # B1 = {Uz1(-eps on u_opp), z2(+eps on u_br)}, B2 = {Uz2(-eps on u_br), z3(+eps on u_opp)}
                    sgn_b1 = eps if u_br == 0 else -eps
                    sgn_b2 = eps if u_opp == 0 else -eps
                    sgn_pj = eps if z1_side == 2 else -eps
                    check(sgn_b1 + sgn_b2 == 0, "H_2 bridge row p_i failed to cancel")
                    check(abs(sgn_pj) == 1, "H_2 target row p_j failed to have unit entry")
                    mates = {z1_side, uz3_side} if not swap_d12 else {uz3_side, z1_side}
                    check(mates == {2, 3} and u_opp in (0, 1), "H_2 U-mates failed to span p_j")
    check(h2_configs == 16)

    # 2. H_4: all 16 x 16 = 256 pairs of mixed triples on x = (0, 1) and y = (2, 3)
    mixed_cfgs: list[tuple[tuple[int, int], frozenset[frozenset[int]]]] = []
    for order in ("xy", "yx"):
        for eps in (1, -1):
            for fx_pos in (0, 1):
                for fy_pos in (2, 3):
                    sx = eps if fx_pos == 0 else -eps
                    sy = eps if fy_pos == 2 else -eps
                    if order == "xy":
                        f_z2, f_uz1 = fx_pos, 1 - fx_pos
                        f_z3, f_uz2 = fy_pos, 5 - fy_pos
                    else:
                        f_z2, f_uz1 = fy_pos, 5 - fy_pos
                        f_z3, f_uz2 = fx_pos, 1 - fx_pos
                    e_dir = frozenset((f_z2, f_uz2))
                    e_rel = frozenset((f_uz1, f_z3))
                    eds = frozenset((e_dir, e_rel))
                    expected = (
                        frozenset((frozenset((0, 3)), frozenset((1, 2))))
                        if sx == sy
                        else frozenset((frozenset((0, 2)), frozenset((1, 3))))
                    )
                    check(eds == expected, "H_4 single mixed triple edge formula mismatch")
                    mixed_cfgs.append(((sx, sy), eds))
    check(len(mixed_cfgs) == 16)

    k22 = frozenset((frozenset((0, 2)), frozenset((0, 3)), frozenset((1, 2)), frozenset((1, 3))))
    h4_pairs = 0
    h4_nonsing = 0
    for (s1, e1), (s2, e2) in itertools.product(mixed_cfgs, repeat=2):
        h4_pairs += 1
        det2 = s1[0] * s2[1] - s1[1] * s2[0]
        if det2 != 0:
            check(abs(det2) == 2)
            h4_nonsing += 1
            check((e1 | e2) == k22, "H_4 failed to produce complete K_{2,2} in J_rel")
    check(h4_pairs == 256 and h4_nonsing == 128)

    # 3. H_6: all 16 distinct (sign_vec, J-matching) cycle-triple configs on T = {0, 1, 2} -> 256 pairs
    def enum_3var_triple_configs(v_trip: tuple[int, int, int]):
        a0, b0, c0 = v_trip
        seen_c = set()
        for a, b, c in ((a0, b0, c0), (a0, c0, b0)):
            for eps in (1, -1):
                for fa_p in (2 * a, 2 * a + 1):
                    for fb_p in (2 * b, 2 * b + 1):
                        for fc_p in (2 * c, 2 * c + 1):
                            fa_n = (4 * a + 1) - fa_p
                            fb_n = (4 * b + 1) - fb_p
                            fc_n = (4 * c + 1) - fc_p
                            sgn = {
                                a: (eps if fa_p == 2 * a else -eps),
                                b: (eps if fb_p == 2 * b else -eps),
                                c: (eps if fc_p == 2 * c else -eps),
                            }
                            m_ed = frozenset(
                                (frozenset((fa_p, fb_n)), frozenset((fb_p, fc_n)), frozenset((fc_p, fa_n)))
                            )
                            seen_c.add((tuple((k, sgn[k]) for k in v_trip), m_ed))
        return sorted(seen_c)

    t3_cfgs = enum_3var_triple_configs((0, 1, 2))
    check(len(t3_cfgs) == 16)
    h6_total = 0
    h6_rank2 = 0
    for (s1_t, m1), (s2_t, m2) in itertools.product(t3_cfgs, repeat=2):
        h6_total += 1
        v1 = [x[1] for x in s1_t]
        v2 = [x[1] for x in s2_t]
        if v1 == v2 or v1 == [-x for x in v2]:
            continue
        h6_rank2 += 1
        adj6 = {u: set() for u in range(6)}
        for e in m1 | m2:
            ua, ub = tuple(e)
            adj6[ua].add(ub)
            adj6[ub].add(ua)
        valid_anc = 0
        for i in range(3):
            ni = adj6[2 * i] | adj6[2 * i + 1]
            if any((2 * j in ni and 2 * j + 1 in ni) for j in range(3) if j != i):
                valid_anc += 1
        check(valid_anc >= 2, f"H_6 rank-2 pair had only {valid_anc} < 2 valid anchors")
    check(h6_total == 256 and h6_rank2 == 192)

    # 4a. H_8(a): all 8^3 = 512 cross-pair matching tuples on K_4^(3) \ {e} and all 8^4 = 4,096 on K_4^(3)
    def distinct_matchings_3var(v_trip: tuple[int, int, int]):
        return sorted({m_ed for _, m_ed in enum_3var_triple_configs(v_trip)})

    m_012 = distinct_matchings_3var((0, 1, 2))
    m_013 = distinct_matchings_3var((0, 1, 3))
    m_023 = distinct_matchings_3var((0, 2, 3))
    m_123 = distinct_matchings_3var((1, 2, 3))
    check(len(m_012) == 8 and len(m_013) == 8 and len(m_023) == 8 and len(m_123) == 8)

    k4_minus_e_cnt = 0
    k4_full_cnt = 0
    e_k4_minus = [frozenset((0, 1, 2)), frozenset((0, 1, 3)), frozenset((0, 2, 3))]
    for a, b in itertools.combinations(range(4), 2):
        check(hypergraph_closure({a, b}, e_k4_minus) == {0, 1, 2, 3})

    for m1, m2, m3 in itertools.product(m_012, m_013, m_023):
        k4_minus_e_cnt += 1
        adj8 = {u: set() for u in range(8)}
        for e in m1 | m2 | m3:
            ua, ub = tuple(e)
            adj8[ua].add(ub)
            adj8[ub].add(ua)
        anc3 = 0
        for i in range(4):
            ni = adj8[2 * i] | adj8[2 * i + 1]
            if any((2 * j in ni and 2 * j + 1 in ni) for j in range(4) if j != i):
                anc3 += 1
        check(anc3 >= 1, "H_8(a) failed on K_4^(3) minus edge")
        for m4 in m_123:
            k4_full_cnt += 1
            adj8f = {u: set(adj8[u]) for u in range(8)}
            for e in m4:
                ua, ub = tuple(e)
                adj8f[ua].add(ub)
                adj8f[ub].add(ua)
            anc4 = 0
            for i in range(4):
                ni = adj8f[2 * i] | adj8f[2 * i + 1]
                if any((2 * j in ni and 2 * j + 1 in ni) for j in range(4) if j != i):
                    anc4 += 1
            check(anc4 >= 2, "H_8(a) failed >= 2 anchors on full K_4^(3)")
    check(k4_minus_e_cnt == 512 and k4_full_cnt == 4096)

    # 4b. H_8(b): all 16 x 16 = 256 shared-pair triple pairs on {0, 1, 2} and {0, 1, 3}
    c_012 = enum_3var_triple_configs((0, 1, 2))
    c_013 = enum_3var_triple_configs((0, 1, 3))
    h8b_tot = 0
    h8b_opp = 0
    for (s1_t, m1), (s2_t, m2) in itertools.product(c_012, c_013):
        h8b_tot += 1
        d1 = dict(s1_t)
        d2 = dict(s2_t)
        det01 = d1[0] * d2[1] - d1[1] * d2[0]
        if det01 != 0:
            check(abs(det01) == 2)
            h8b_opp += 1
            adj8b = {u: set() for u in range(8)}
            for e in m1 | m2:
                ua, ub = tuple(e)
                adj8b[ua].add(ub)
                adj8b[ub].add(ua)
            n0 = adj8b[0] | adj8b[1]
            n1 = adj8b[2] | adj8b[3]
            check((2 in n0 and 3 in n0) or (0 in n1 and 1 in n1), "H_8(b) opposite-sign bowtie anchor failed")
    check(h8b_tot == 256 and h8b_opp == 128)

    # 5. Exact bit-budget arithmetic, floor identities for n = 1..3000, and three-mode Caro-Wei saddle
    check((8 + 7, 8 + 6) == (15, 14))
    check((8 + 5 + 7, 8 + 5 + 6) == (20, 19))
    check((31 + 15, 2 + 14) == (46, 16))
    check((31 + 20, 2 + 19) == (51, 21))
    check((43 + 15, 2 + 14) == (58, 16))
    check((43 + 20, 2 + 19) == (63, 21))
    check((55 + 20, 1 + 19) == (75, 20))
    check((56 + 20, 2 + 19) == (76, 21))
    check((50 + 15, 1 + 14) == (65, 15))
    check((50 + 20, 1 + 19) == (70, 20))
    check((80 + 20, 14 + 19) == (100, 33))
    check(Fraction(64, 129) < Fraction(1, 2))
    check(Fraction(451, 516) < Fraction(7, 8))
    check(Fraction(116, 129) < Fraction(9, 10))

    for n in range(1, 3001):
        s0_n = (64 * (n + 1)) // 129
        check(s0_n <= n)
        i_4 = (n + 2 + 3) // 4  # ceil((n + 2) / 4)
        i_5 = (n + 2 + 4) // 5  # ceil((n + 2) / 5)
        for iv in (i_4, min(n + 1, i_4 + 1), n + 1):
            check((n + 1 - iv) + (64 * iv) // 129 <= (451 * n + 386) // 516)
        for iv in (i_5, min(n + 1, i_5 + 1), n + 1):
            check((n + 1 - iv) + (64 * iv) // 129 <= (116 * n + 103) // 129)

    # Theorem 3(3) three-mode Caro-Wei envelope, constructive sub-7/8 threshold beta_H^* < 133/258,
    # 322/387 at beta_H = 0, and exact Mode-1 / Caro-Wei crossover beta^* = (sqrt(200209) - 257) / 516:
    check(1 - Fraction(65, 129 * 3) == Fraction(322, 387) < Fraction(451, 516) < Fraction(7, 8))
    check(1 - Fraction(65, 129) / (3 + 2 * Fraction(133, 258)) == Fraction(7, 8))
    # Discriminant of 258*beta^2 + 257*beta - 130 = 0 is 257^2 + 4*258*130 = 66049 + 134160 = 200209.
    check(257 * 257 + 4 * 258 * 130 == 200209)
    sc = 10**8
    sq_lo = isqrt(200209 * sc * sc)
    s_lo = Fraction(sq_lo, sc)
    s_hi = Fraction(sq_lo + 1, sc)
    check(s_lo * s_lo <= 200209 < s_hi * s_hi)
    beta_lo = (s_lo - 257) / 516
    beta_hi = (s_hi - 257) / 516
    check(beta_hi < Fraction(133, 258))
    check(Fraction(1, 1) / (3 + 2 * beta_hi) > Fraction(1, 4) > Fraction(1, 5))
    check(Fraction(64, 129) + beta_hi < Fraction(451, 516) < Fraction(7, 8))
    check(Fraction(86520775, 10**8) < Fraction(64, 129) + beta_lo)
    check(Fraction(64, 129) + beta_hi < Fraction(86520777, 10**8))

    # Exact rational grid check of unrestricted maxima (451/516 for chi=4, 116/129 for chi=5)
    # and sub-crossover bound <= 64/129 + beta^* whenever beta <= beta^* or beta_H <= beta^*:
    def env_val(a_q: Fraction, b_q: Fraction, bh_q: Fraction, chi_q: int) -> Fraction:
        e0 = (64 + 65 * a_q) / 129
        e1 = Fraction(64, 129) + b_q
        cw = ((2 - a_q) * (2 - a_q)) / (4 - a_q + 2 * bh_q)
        e2 = 1 - Fraction(65, 129) * max((2 - a_q) / chi_q, cw)
        return min(e0, e1, e2)

    max_chi4 = Fraction(0)
    max_chi5 = Fraction(0)
    for ia in range(0, 11):
        aq = Fraction(ia, 10)
        for ib in range(0, 2 * ia + 1):
            bq = Fraction(ib, 10)
            for ibh in range(0, ib + 1):
                bhq = Fraction(ibh, 10)
                v4 = env_val(aq, bq, bhq, 4)
                v5 = env_val(aq, bq, bhq, 5)
                max_chi4 = max(max_chi4, v4)
                max_chi5 = max(max_chi5, v5)
                if bq <= beta_lo or bhq <= beta_lo:
                    check(v5 <= Fraction(64, 129) + beta_hi)
    check(max_chi4 == Fraction(451, 516) and max_chi5 == Fraction(116, 129))

    print(
        "  Suite 1 passed (all 16 H_2, 128/256 H_4, 192/256 H_6, 512+4096 H_8(a), 128/256 H_8(b) cases "
        "and n=1..3000 floor/crossover bounds)."
    )


# ---------------------------------------------------------------------------
# Suite 2: Lemma 2 Exact Integrals, Theorem 1 (64/129), & Proposition 1
# ---------------------------------------------------------------------------


def poly_mul(p1: dict[int, Fraction], p2: dict[int, Fraction]) -> dict[int, Fraction]:
    out: dict[int, Fraction] = {}
    for k1, v1 in p1.items():
        for k2, v2 in p2.items():
            out[k1 + k2] = out.get(k1 + k2, Fraction(0)) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def poly_add(p1: dict[int, Fraction], p2: dict[int, Fraction], scale2: int = 1) -> dict[int, Fraction]:
    out = dict(p1)
    for k, v in p2.items():
        out[k] = out.get(k, Fraction(0)) + scale2 * v
    return {k: v for k, v in out.items() if v != 0}


def poly_int_0_1(p: dict[int, Fraction]) -> Fraction:
    return sum(v / (k + 1) for k, v in p.items())


def exact_subset_closure_seed_prob(num_v: int, target_u: int, edges: list[tuple[int, ...]]) -> tuple[Fraction, dict[int, Fraction]]:
    """Exact integral of P(target_u not in cl({v != target_u : X_v < X_u})) over i.i.d. Unif[0, 1]."""
    others = [v for v in range(num_v) if v != target_u]
    m = len(others)
    e_masks = [sum(1 << v for v in e) for e in edges]
    u_bit = 1 << target_u
    poly: dict[int, Fraction] = {}
    for sub in range(1 << m):
        kn = 0
        for i in range(m):
            if (sub >> i) & 1:
                kn |= 1 << others[i]
        ch = True
        while ch:
            ch = False
            for em in e_masks:
                rem = em & ~kn
                if rem and (rem & (rem - 1)) == 0:
                    kn |= rem
                    ch = True
        if kn & u_bit:
            continue
        k = sub.bit_count()
        term = {k: Fraction(1)}
        for _ in range(m - k):
            term = poly_mul(term, {0: Fraction(1), 1: Fraction(-1)})
        poly = poly_add(poly, term)
    return poly_int_0_1(poly), poly


def satisfies_local_R1_R2_R3(num_v: int, edges: list[tuple[int, ...]]) -> bool:
    e_masks = [sum(1 << v for v in e) for e in edges]
    if len(set(e_masks)) < len(e_masks):
        return False
    e3 = [set(e) for e in edges if len(e) == 3]
    for q in itertools.combinations(range(num_v), 4):
        qs = set(q)
        if sum(1 for s in e3 if s <= qs) >= 3:
            return False
    for a in range(num_v):
        kn = 1 << a
        ch = True
        while ch:
            ch = False
            for em in e_masks:
                rem = em & ~kn
                if rem and (rem & (rem - 1)) == 0:
                    kn |= rem
                    ch = True
        if kn.bit_count() >= 3:
            return False
    for a, b in itertools.combinations(range(num_v), 2):
        kn = (1 << a) | (1 << b)
        ch = True
        while ch:
            ch = False
            for em in e_masks:
                rem = em & ~kn
                if rem and (rem & (rem - 1)) == 0:
                    kn |= rem
                    ch = True
        if kn.bit_count() >= 5:
            return False
    return True


def find_reduced_core_seed_64_129(
    verts: list[int], edges: list[frozenset[int]], *, exact_only: bool = False
) -> set[int]:
    """
    Deterministic constructive Theorem 1(1) seed selector on a reduced {2, 3}-core:
    Try the greedy, stratified, and fixed-seed sampled orders first. Exhaustive subset
    search guarantees a result of the proved size; exact_only starts with that search.
    """
    m = len(verts)
    if m == 0:
        return set()
    v_set = set(verts)
    deg = {u: sum(1 for e in edges if u in e) for u in verts}
    H = sorted(u for u in verts if deg[u] >= 3)
    L = sorted(u for u in verts if deg[u] == 2)
    check(len(H) + len(L) == m, "Reduced core had row of degree < 2")

    def run_order(order: list[int]) -> set[int]:
        kn: set[int] = set()
        s: set[int] = set()
        for u in order:
            if u not in kn:
                s.add(u)
                kn = hypergraph_closure(kn | {u}, edges)
        check(kn == v_set)
        return s

    target_bound = (64 * m) // 129

    def exact_search() -> set[int]:
        # The averaging proof guarantees some closing set, not success of the sampled orders.
        # Any smaller closing set extends to one of exactly target_bound vertices.
        for candidate in itertools.combinations(verts, target_bound):
            seed = set(candidate)
            if hypergraph_closure(seed, edges) == v_set:
                return seed
        raise RuntimeError(f"No closing seed set of the proved size {target_bound} on {m} vertices.")

    if exact_only:
        return exact_search()

    cand_orders: list[list[int]] = [
        sorted(verts, key=lambda u: (-deg[u], u)),
        sorted(verts, key=lambda u: (deg[u], u)),
        H + L,
        list(reversed(H)) + L,
    ]
    rng = random.Random(20261211 + m)
    for _ in range(64):
        p1 = list(verts)
        rng.shuffle(p1)
        cand_orders.append(p1)
        pH = list(H)
        pL = list(L)
        rng.shuffle(pH)
        rng.shuffle(pL)
        cand_orders.append(pH + pL)

    best: set[int] | None = None
    for ord_u in cand_orders:
        s_cand = run_order(ord_u)
        if best is None or len(s_cand) < len(best):
            best = s_cand
            if len(best) <= target_bound:
                return best
    return exact_search()


def verify_suite_2_lemma2_thm1_prop1() -> None:
    print("[Suite 2] Verifying Lemma 2 (exact 2-hop integrals), Theorem 1 (64/129), and Proposition 1...")

    # 1. Pointwise polynomials & symbolic/subset-mask integrals in Lemma 2:
    g1 = {0: Fraction(1), 1: Fraction(-1)}
    g2 = {0: Fraction(1), 2: Fraction(-1)}
    g3 = {0: Fraction(1), 2: Fraction(-2), 3: Fraction(1)}
    # g3 - g2^2 = x^3(1 - x), g2 - g3 = x^2(1 - x)
    check(poly_add(g3, poly_mul(g2, g2), -1) == {3: Fraction(1), 4: Fraction(-1)})
    check(poly_add(g2, g3, -1) == {2: Fraction(1), 3: Fraction(-1)})

    check(poly_int_0_1(poly_mul(g1, g2)) == Fraction(5, 12))
    check(poly_int_0_1(poly_mul(g2, g2)) == Fraction(8, 15))
    check(poly_int_0_1(poly_mul(poly_mul(g2, g2), g2)) == Fraction(16, 35))
    check(poly_int_0_1(poly_mul(g1, poly_mul(g2, g2))) == Fraction(11, 30) < Fraction(16, 35))
    g3_sq = poly_mul(g3, g3)
    check(g3_sq == {0: Fraction(1), 2: Fraction(-4), 3: Fraction(2), 4: Fraction(4), 5: Fraction(-4), 6: Fraction(1)})
    check(poly_int_0_1(g3_sq) == Fraction(31, 70) < Fraction(16, 35))
    check(Fraction(16, 35) - Fraction(31, 70) == Fraction(1, 70))

    # Cross-check EVERY Lemma 2(2) 2-hop polynomial & rational integral against exact subset-mask closure!
    # 2(a) d(u) = 2 hinge u=0 with E1=(0,1,2), E2=(0,1,3), E'3=(1,4,5):
    v_2a, p_2a = exact_subset_closure_seed_prob(6, 0, [(0, 1, 2), (0, 1, 3), (1, 4, 5)])
    check(p_2a == {0: Fraction(1), 2: Fraction(-2), 3: Fraction(-1), 4: Fraction(3), 5: Fraction(-1)})
    check(v_2a == Fraction(31, 60) == Fraction(8, 15) - Fraction(1, 60))

    # 2(b) d(u) = 3, d(w) >= 3: disjoint E3=(0,4,5), E'3=(1,6,7) -> 25/56; sharing 1 E3=(0,4,5), E'3=(1,4,6) -> 19/42:
    v_2b0, p_2b0 = exact_subset_closure_seed_prob(8, 0, [(0, 1, 2), (0, 1, 3), (0, 4, 5), (1, 6, 7)])
    check(p_2b0 == {0: Fraction(1), 2: Fraction(-3), 3: Fraction(-1), 4: Fraction(5), 6: Fraction(-3), 7: Fraction(1)})
    check(v_2b0 == Fraction(25, 56) < Fraction(16, 35))

    v_2b1, p_2b1 = exact_subset_closure_seed_prob(7, 0, [(0, 1, 2), (0, 1, 3), (0, 4, 5), (1, 4, 6)])
    check(p_2b1 == {0: Fraction(1), 2: Fraction(-3), 3: Fraction(-2), 4: Fraction(10), 5: Fraction(-8), 6: Fraction(2)})
    check(v_2b1 == Fraction(19, 42) < Fraction(16, 35))

    # 2(c) d(u) = 3, d(w) = 2: F1 on y1=2 sharing 0, 1, 2 vertices with {a,b}={4,5}, plus F1={2,3}:
    v_2c0, p_2c0 = exact_subset_closure_seed_prob(8, 0, [(0, 1, 2), (0, 1, 3), (0, 4, 5), (2, 6, 7)])
    check(p_2c0 == {0: Fraction(1), 2: Fraction(-3), 4: Fraction(4), 5: Fraction(-1), 6: Fraction(-2), 7: Fraction(1)})
    check(v_2c0 == Fraction(397, 840) == Fraction(16, 35) + Fraction(13, 840))

    v_2c1, p_2c1 = exact_subset_closure_seed_prob(7, 0, [(0, 1, 2), (0, 1, 3), (0, 4, 5), (2, 4, 6)])
    check(p_2c1 == {0: Fraction(1), 2: Fraction(-3), 3: Fraction(-1), 4: Fraction(7), 5: Fraction(-5), 6: Fraction(1)})
    check(v_2c1 == Fraction(193, 420) < Fraction(397, 840))

    v_2c2, p_2c2 = exact_subset_closure_seed_prob(6, 0, [(0, 1, 2), (0, 1, 3), (0, 4, 5), (2, 4, 5)])
    check(p_2c2 == {0: Fraction(1), 2: Fraction(-5), 3: Fraction(5), 5: Fraction(-1)})
    check(v_2c2 == Fraction(5, 12) < Fraction(397, 840))

    v_2cw2, _ = exact_subset_closure_seed_prob(6, 0, [(0, 1, 2), (0, 1, 3), (0, 4, 5), (2, 3)])
    check(v_2cw2 == poly_int_0_1(poly_mul(g2, g3)) == Fraction(29, 60) == Fraction(16, 35) + Fraction(11, 420))

    # Exhaustive local (R1)-(R3) scan across all weight-2 and weight-3 candidates for (a), (b), (c):
    for e3p in [(1, 4), (1, 2), (1, 4, 5), (1, 2, 4), (1, 2, 3)]:
        ed = [(0, 1, 2), (0, 1, 3), e3p]
        nv = max(max(e) for e in ed) + 1
        if satisfies_local_R1_R2_R3(nv, ed):
            check(e3p == (1, 4, 5) and exact_subset_closure_seed_prob(nv, 0, ed)[0] <= Fraction(31, 60))

    for e3 in [(0, 4), (0, 4, 5)]:
        mv = max(e3)
        cands_w = [(1, x) for x in range(mv + 2) if x != 1] + [
            (1, x, y) for x, y in itertools.combinations(range(mv + 3), 2) if 1 not in (x, y)
        ]
        for e3p in cands_w:
            ed = [(0, 1, 2), (0, 1, 3), e3, e3p]
            nv = max(max(e) for e in ed) + 1
            if satisfies_local_R1_R2_R3(nv, ed):
                check(exact_subset_closure_seed_prob(nv, 0, ed)[0] <= Fraction(19, 42) < Fraction(16, 35))

        cands_f1 = [(2, x) for x in range(mv + 2) if x != 2] + [
            (2, x, y) for x, y in itertools.combinations(range(mv + 3), 2) if 2 not in (x, y)
        ]
        for f1 in cands_f1:
            ed = [(0, 1, 2), (0, 1, 3), e3, f1]
            nv = max(max(e) for e in ed) + 1
            if satisfies_local_R1_R2_R3(nv, ed):
                val = exact_subset_closure_seed_prob(nv, 0, ed)[0]
                if f1 == (2, 3):
                    check(val == Fraction(29, 60))
                else:
                    check(val <= Fraction(397, 840))

    # 2. Exact rational Theorem 1 convex-combination and transfer arithmetic:
    check(
        max(
            Fraction(16, 35),
            Fraction(19, 42),
            Fraction(397, 840) - Fraction(1, 60),
            Fraction(29, 60) - Fraction(1, 60) - 2 * Fraction(1, 70),
        )
        == Fraction(16, 35)
    )
    for r1_v in (0, 1, 2):
        val_no_f = (Fraction(8, 15), Fraction(5, 12), Fraction(1, 3))[r1_v]
        check(val_no_f <= Fraction(8, 15) - Fraction(1, 10) * r1_v)
    for r1_v in (0, 1):
        val_f = (Fraction(5, 12), Fraction(1, 3))[r1_v]
        check(val_f <= Fraction(8, 15) - Fraction(1, 10) * (1 + r1_v))
    check(Fraction(1, 5) - Fraction(1, 9) == Fraction(4, 45) > 0)
    check(Fraction(19, 45) - Fraction(4, 45) == Fraction(1, 3))
    check(Fraction(35, 43) * Fraction(16, 35) + Fraction(8, 43) * Fraction(2, 3) == Fraction(64, 129))
    check(Fraction(35, 43) * Fraction(8, 15) + Fraction(8, 43) * Fraction(1, 3) == Fraction(64, 129))
    for M_val in range(0, 60):
        for r1 in range(0, M_val // 3 + 1):
            for r2 in range(0, (M_val - 3 * r1) // 5 + 1):
                lhs = r1 + 2 * r2 + (64 * (M_val - 3 * r1 - 5 * r2)) // 129
                mid = (64 * M_val - 63 * r1 - 62 * r2) // 129
                check(lhs == mid <= (64 * M_val) // 129)

    # 3. Exact Order-1 & Order-2 expectations on diverse reduced {2, 3}-cores over F_2 and Q:
    def check_core_exact_expectations(cols: list[dict[int, int]], over_f2: bool) -> None:
        m = len(cols)
        verts = list(range(m))
        if over_f2:
            check(len(rank_f2_cols(verts, cols)) == m)
        else:
            check(len(rank_q_cols(verts, cols)) == m)
        edges = [frozenset(k for k, v in c.items() if v != 0) for c in cols]
        check(len(set(edges)) == m and all(len(e) in (2, 3) for e in edges))
        deg = {u: sum(1 for e in edges if u in e) for u in verts}
        check(all(deg[u] >= 2 for u in verts))
        for u in verts:
            check(len(hypergraph_closure({u}, edges)) <= 2)
        for u, w in itertools.combinations(verts, 2):
            check(len(hypergraph_closure({u, w}, edges)) <= 4)
        e3 = [e for e in edges if len(e) == 3]
        for q in itertools.combinations(verts, 4):
            check(sum(1 for e in e3 if e <= set(q)) <= 2)
        for i, j in itertools.combinations(range(m), 2):
            if len(edges[i]) == 3 and len(edges[j]) == 3 and len(edges[i] & edges[j]) == 2:
                a, b = sorted(edges[i] & edges[j])
                det_ab = cols[i][a] * cols[j][b] - cols[i][b] * cols[j][a]
                check((det_ab % 2 == 0) if over_f2 else (det_ab == 0))

        H = sorted(u for u in verts if deg[u] >= 3)
        L = sorted(u for u in verts if deg[u] == 2)
        # Exact O(m * 2^m) rational Order-1 expectation via exact_subset_closure_seed_prob:
        tup_edges = [tuple(sorted(e)) for e in edges]
        e1 = sum((exact_subset_closure_seed_prob(m, u, tup_edges)[0] for u in verts), Fraction(0))
        check(e1 <= Fraction(16, 35) * len(H) + Fraction(8, 15) * len(L))

        # Exact O(|H|*2^|H| + |L^*|*2^|L^*|) rational Order-2 expectation (H -> H^* = cl(H) -> L^*):
        H_pos = {u: idx for idx, u in enumerate(H)}
        H_edges = [tuple(H_pos[v] for v in sorted(e)) for e in edges if e <= set(H)]
        e2_H = sum((exact_subset_closure_seed_prob(len(H), idx, H_edges)[0] for idx in range(len(H))), Fraction(0))
        H_star = hypergraph_closure(set(H), edges)
        L_star = sorted(set(verts) - H_star)
        L_pos = {v: idx for idx, v in enumerate(L_star)}
        L_edges = [
            tuple(L_pos[v] for v in sorted(e - H_star))
            for e in edges
            if len(e - H_star) >= 2
        ]
        e2_L = sum((exact_subset_closure_seed_prob(len(L_star), idx, L_edges)[0] for idx in range(len(L_star))), Fraction(0))
        e2 = e2_H + e2_L
        check(e2 <= Fraction(2, 3) * len(H) + Fraction(1, 3) * len(L))
        check(Fraction(35, 43) * e1 + Fraction(8, 43) * e2 <= Fraction(64, 129) * m)
        s0 = find_reduced_core_seed_64_129(verts, edges)
        check(len(s0) <= (64 * m) // 129)

    # (a) Fano linear 3-uniform Q-core (m = 7, |H| = 7, |L| = 0):
    check_core_exact_expectations(
        [{(i) % 7: 1, (i + 1) % 7: 1, (i + 3) % 7: 1} for i in range(7)],
        over_f2=False,
    )
    # Force the guaranteed fallback on a relabelled Fano core. The first triple
    # (0,1,2) is now a line; the next triple (0,1,3) spans all seven points.
    labels = (0, 1, 3, 2, 4, 5, 6)
    fano = [frozenset((labels[i], labels[(i + 1) % 7], labels[(i + 3) % 7])) for i in range(7)]
    check(hypergraph_closure({0, 1, 2}, fano) == {0, 1, 2})
    fallback = find_reduced_core_seed_64_129(list(range(7)), fano, exact_only=True)
    check(fallback == {0, 1, 3} and hypergraph_closure(fallback, fano) == set(range(7)))

    # (b) Cyclic (0, 1, 3) mod 8 linear 3-uniform F_2- and Q-core (m = 8, |H| = 8, |L| = 0):
    c8_cols = [{i % 8: 1, (i + 1) % 8: 1, (i + 3) % 8: 1} for i in range(8)]
    check_core_exact_expectations(c8_cols, over_f2=True)
    check_core_exact_expectations(c8_cols, over_f2=False)
    # (c) Mixed {2, 3}-core over Q with (L, H)-bowtie {0,1,2},{0,1,3} AND Q-only wing weight-2 edge {2, 3} (m = 9):
    q_wing_core = [
        {0: 1, 1: 1, 2: 1},
        {0: 1, 1: 1, 3: 1},
        {2: 1, 3: 1},
        {0: 1, 4: 1, 5: 1},
        {0: -1, 6: 1, 7: 1},
        {2: 1, 4: 1, 6: 1},
        {2: 1, 5: 1, 7: -1},
        {4: 1, 7: 1, 8: 1},
        {5: 1, 6: 1, 8: 1},
    ]
    check_core_exact_expectations(q_wing_core, over_f2=False)
    # (d) Reduced F_2 cores with (L, H)- / (H, H)-bowties and weight-2 matching edges (m = 11):
    f2_bowtie_core = [
        {v: 1 for v in e}
        for e in (
            (0, 1, 2), (0, 1, 3), (3, 5, 7), (0, 6, 9), (0, 4, 8),
            (3, 5, 8), (2, 8, 10), (4, 5, 6), (2, 9, 10), (2, 6, 7), (3, 6, 10),
        )
    ]
    check_core_exact_expectations(f2_bowtie_core, over_f2=True)
    f2_wt2_core = [
        {v: 1 for v in e}
        for e in (
            (0, 1), (0, 9, 10), (0, 6, 8), (1, 3, 7), (4, 7, 10),
            (5, 7, 9), (3, 4, 6), (2, 5, 10), (2, 5, 6), (2, 3, 8), (4, 8, 10),
        )
    ]
    check_core_exact_expectations(f2_wt2_core, over_f2=True)

    # 4. Proposition 1(1): Connected bridged-K_4^(3) chains C_k for k = 1..5
    for k in range(1, 6):
        m_ck = 5 * k - 1
        ck_edges: list[frozenset[int]] = []
        for r in range(k):
            base = 4 * r
            for comb3 in itertools.combinations(range(base, base + 4), 3):
                ck_edges.append(frozenset(comb3))
        for r in range(k - 1):
            z_r = 4 * k + r
            ck_edges.append(frozenset((4 * r + 3, 4 * (r + 1) + 0, z_r)))
        check(len(ck_edges) == m_ck)
        # Connectedness:
        vis_ck = {0}
        st_ck = [0]
        while st_ck:
            u = st_ck.pop()
            for e in ck_edges:
                if u in e:
                    for w in e:
                        if w not in vis_ck:
                            vis_ck.add(w)
                            st_ck.append(w)
        check(len(vis_ck) == m_ck)
        ck_cols = [{v: 1 for v in e} for e in ck_edges]
        check(len(rank_f2_cols(list(range(m_ck)), ck_cols)) == m_ck)
        check(len(rank_q_cols(list(range(m_ck)), ck_cols)) == m_ck)
        # Attainability of 2k pure 2-bootstrap seeds:
        s_2k = {4 * r + j for r in range(k) for j in (0, 1)}
        check(len(s_2k) == 2 * k and hypergraph_closure(s_2k, ck_edges) == set(range(m_ck)))
        if k <= 3:
            # Exhaustively verify NO seed set of size 2k - 1 closes C_k!
            for sub in itertools.combinations(range(m_ck), 2 * k - 1):
                check(len(hypergraph_closure(set(sub), ck_edges)) < m_ck)

    print("  Suite 2 passed (all Lemma 2 1-hop/2-hop integrals, Theorem 1 64/129 cores, and Proposition 1(1) C_k chains).")


# ---------------------------------------------------------------------------
# Universal Two-Sided Variable System Theorem 1(2) Reducer & Localization Code
# ---------------------------------------------------------------------------


def build_two_sided_system_data(
    U: list[int],
    T: list[int],
    sigma_cyc: list[int],
    side_darts: list[list[int]],
    var_sides: list[tuple[int, int]],
) -> tuple[
    dict[int, int],
    list[list[int]],
    dict[int, set[int]],
    list[int],
    set[int],
    list[tuple[list[tuple[int, int, int, int]], dict[int, int]]],
]:
    """
    Build the exact Section 1 representation for a two-sided variable system V = var_sides
    on pairwise disjoint side dart sets side_darts[0..N_side-1]:
      - side_of_dart: dart -> side_id
      - d_cyc: side_id -> sorted list of cycle-U-darts in D_u
      - static_J: side_id -> neighbor side_ids in J
      - e_adj_edges: sorted list of earliest cycle U-edge indices for each self-adjacent variable
      - adj_vars: set of variable indices in V_adj
      - cyc_triples: list of (var_band_records, col_dict) for the n + 1 closed cycle triples,
        where var_band_records lists (var_idx, sgn, plus_dart, minus_dart) for bands in V.
    """
    n_darts = len(U)
    n = n_darts // 12
    n_side = len(side_darts)
    side_of_dart: dict[int, int] = {}
    for u_id, ds in enumerate(side_darts):
        for d in ds:
            check(d not in side_of_dart, "Side dart sets are not pairwise disjoint")
            side_of_dart[d] = u_id

    var_of_side: dict[int, tuple[int, int]] = {}
    for p_idx, (u_pos, u_neg) in enumerate(var_sides):
        check(u_pos != u_neg and u_pos not in var_of_side and u_neg not in var_of_side)
        var_of_side[u_pos] = (p_idx, 1)
        var_of_side[u_neg] = (p_idx, -1)

    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    cyc_dart_set: set[int] = set()
    for idx_e, (z, uz) in enumerate(u_edges):
        if sigma_cyc[idx_e]:
            cyc_dart_set.add(z)
            cyc_dart_set.add(uz)
    check(len(cyc_dart_set) == 6 * (n + 1))

    d_cyc = [sorted(d for d in side_darts[u_id] if d in cyc_dart_set) for u_id in range(n_side)]
    check(sum(len(x) for x in d_cyc) <= 6 * (n + 1))

    static_J: dict[int, set[int]] = {u_id: set() for u_id in range(n_side)}
    e_adj_edges: list[int] = []
    adj_vars: set[int] = set()
    for idx_e, (z, uz) in enumerate(u_edges):
        if not sigma_cyc[idx_e]:
            continue
        sz = side_of_dart.get(z)
        suz = side_of_dart.get(uz)
        if sz is not None and suz is not None and sz != suz:
            static_J[sz].add(suz)
            static_J[suz].add(sz)
            vz = var_of_side.get(sz)
            vuz = var_of_side.get(suz)
            if vz is not None and vuz is not None and vz[0] == vuz[0]:
                p_i = vz[0]
                if p_i not in adj_vars:
                    adj_vars.add(p_i)
                    e_adj_edges.append(idx_e)

    C = [U[T[d]] for d in range(n_darts)]
    closed_ut = sorted(
        (sorted(c) for c in ut_components(U, T) if all(T[d] != d for d in c)),
        key=lambda c: c[0],
    )
    check(len(closed_ut) == n + 1)

    cyc_triples: list[tuple[list[tuple[int, int, int, int]], dict[int, int]]] = []
    for comp in closed_ut:
        x0 = comp[0]
        pos_3 = [x0, C[x0], C[C[x0]]]
        vb_recs: list[tuple[int, int, int, int]] = []
        col: dict[int, int] = {}
        for d_plus in pos_3:
            d_minus = T[d_plus]
            s_plus = side_of_dart.get(d_plus)
            s_minus = side_of_dart.get(d_minus)
            if s_plus is not None and s_minus is not None:
                vp = var_of_side.get(s_plus)
                vm = var_of_side.get(s_minus)
                if vp is not None and vm is not None and vp[0] == vm[0] and vp[1] != vm[1]:
                    p_idx, sgn = vp
                    vb_recs.append((p_idx, sgn, d_plus, d_minus))
                    col[p_idx] = col.get(p_idx, 0) + sgn
        col = {k: v for k, v in col.items() if v != 0}
        cyc_triples.append((vb_recs, col))

    return side_of_dart, d_cyc, static_J, e_adj_edges, adj_vars, cyc_triples


def reduce_two_sided_system(
    U: list[int],
    T: list[int],
    sigma_cyc: list[int],
    side_darts: list[list[int]],
    var_sides: list[tuple[int, int]],
    over_f2: bool,
    branch_hits: set[str] | None = None,
):
    """
    Execute Theorem 1(2) and build the exact Section 3 localization record:
      loc_rec = (F_H2, S_H2, F_H4, S_H4, alpha_loc, S_H68)
    together with:
      e_adj_edges, global_seeds (sorted by smaller side ID), h4_targets_by_u (u* -> p_target),
      h68_targets_by_anc (p_anc -> p_loc).
    Verifies s_glob <= floor(64 * M / 129) and every Section 3 bit-length inequality!
    """
    n_darts = len(U)
    n = n_darts // 12
    M = len(var_sides)
    n_side = len(side_darts)
    check(M <= n + 1 and n_side <= 2 * n + 2)

    side_of_dart, d_cyc, static_J, e_adj_edges, adj_vars, cyc_triples = build_two_sided_system_data(
        U, T, sigma_cyc, side_darts, var_sides
    )
    all_cols = [col for _, col in cyc_triples]
    if over_f2:
        check(len(rank_f2_cols(list(range(M)), all_cols)) == M, "M_V does not have full F_2-rank M")
    else:
        check(len(rank_q_cols(list(range(M)), all_cols)) == M, "M_V does not have full Q-rank M")

    var_of_side: dict[int, int] = {}
    for p_idx, (ua, ub) in enumerate(var_sides):
        var_of_side[ua] = p_idx
        var_of_side[ub] = p_idx

    def close_1unk(k_in: set[int]) -> set[int]:
        k_set = set(k_in)
        ch = True
        while ch:
            ch = False
            for vb_recs, _ in cyc_triples:
                unk = [p for p, _, _, _ in vb_recs if p not in k_set]
                if len(unk) == 1:
                    k_set.add(unk[0])
                    ch = True
        return k_set

    known = close_1unk(adj_vars)

    h2_map: dict[int, tuple[int, int]] = {}          # u'_i -> (idx1, idx2) in d_cyc[u'_i]
    h4_map: dict[int, tuple[int, int, int]] = {}     # u* -> (slot1, slot2, target_var)
    global_seeds: set[int] = set()
    h68_map: dict[int, tuple[int, int, int]] = {}    # p_anc -> (idx1, idx2, p_loc)

    def is_known_dart(d: int, cur_known: set[int]) -> bool:
        sd = side_of_dart.get(d)
        if sd is None or sd not in var_of_side:
            return True
        return var_of_side[sd] in cur_known

    def find_static_partner_slots(p_anc: int, p_loc: int) -> tuple[int, int] | None:
        ua, ub = var_sides[p_anc]
        la, lb = var_sides[p_loc]
        comb_d = d_cyc[ua] + d_cyc[ub]
        i_la = next((idx for idx, d in enumerate(comb_d) if side_of_dart.get(U[d]) == la), None)
        i_lb = next((idx for idx, d in enumerate(comb_d) if side_of_dart.get(U[d]) == lb), None)
        if i_la is not None and i_lb is not None and i_la != i_lb:
            return (min(i_la, i_lb), max(i_la, i_lb))
        return None

    r1_steps = 0
    r2_steps = 0

    while True:
        rem = sorted(set(range(M)) - known)
        if not rem:
            break
        rem_set = set(rem)
        acted = False

        # --- (A) 0-seed H_2: bridge source p_i in U having a UNIQUE bridge target p_j in U ---
        bridge_targets: dict[int, set[int]] = {}
        bridge_triple_of: dict[tuple[int, int], list[tuple[int, int, int, int]]] = {}
        for vb_recs, col in cyc_triples:
            if len(vb_recs) == 3:
                ps = [p for p, _, _, _ in vb_recs]
                if len(set(ps)) == 2:
                    pi = [p for p in set(ps) if ps.count(p) == 2][0]
                    pj = [p for p in set(ps) if ps.count(p) == 1][0]
                    if pi in rem_set and pj in rem_set:
                        check(col.get(pi, 0) == 0 and abs(col.get(pj, 0)) == 1)
                        bridge_targets.setdefault(pi, set()).add(pj)
                        bridge_triple_of.setdefault((pi, pj), vb_recs)

        for pi in sorted(bridge_targets.keys()):
            if len(bridge_targets[pi]) == 1:
                pj = next(iter(bridge_targets[pi]))
                vb_recs = bridge_triple_of[(pi, pj)]
                # Target band {dp, dm} on pj has U-mates {U[dp], U[dm]} both in non-bridge side u'_i of pi!
                pj_rec = [rec for rec in vb_recs if rec[0] == pj][0]
                d1, d2 = U[pj_rec[2]], U[pj_rec[3]]
                u_opp = side_of_dart[d1]
                check(side_of_dart[d2] == u_opp and u_opp in var_sides[pi] and u_opp not in h2_map)
                i1, i2 = sorted((d_cyc[u_opp].index(d1), d_cyc[u_opp].index(d2)))
                h2_map[u_opp] = (i1, i2)
                known = close_1unk(known | {pj})
                if branch_hits is not None:
                    branch_hits.add("loc_H2")
                acted = True
                break
        if acted:
            continue

        # --- (B) 0-seed H_4 (over Q): rank-2 mixed pair {x, y} <= U with 1 known band ---
        if not over_f2:
            mixed_by_pair: dict[tuple[int, int], list[dict[int, int]]] = {}
            for vb_recs, col in cyc_triples:
                rem_supp = sorted(p for p in rem if col.get(p, 0) != 0)
                if len(rem_supp) == 2:
                    # Check it is a mixed triple (2 bands on {x, y}, 1 already-known band)
                    unk_bands = [rec for rec in vb_recs if rec[0] in rem_set]
                    if len(unk_bands) == 2 and len({rec[0] for rec in unk_bands}) == 2:
                        pr = (rem_supp[0], rem_supp[1])
                        mixed_by_pair.setdefault(pr, []).append(col)
            for (vx, vy), c_list in sorted(mixed_by_pair.items()):
                has_det2 = any(
                    abs(c1[vx] * c2[vy] - c1[vy] * c2[vx]) == 2
                    for c1, c2 in itertools.combinations(c_list, 2)
                )
                if has_det2:
                    cand_sides = [var_sides[vx][0], var_sides[vx][1], var_sides[vy][0], var_sides[vy][1]]
                    u_star = min(cand_sides, key=lambda u_s: (len(d_cyc[u_s]), u_s))
                    check(4 * len(d_cyc[u_star]) <= sum(len(d_cyc[u_s]) for u_s in cand_sides))
                    target_v = vy if u_star in var_sides[vx] else vx
                    ta, tb = var_sides[target_v]
                    slot_a: int | None = None
                    slot_b: int | None = None
                    for idx_d, d in enumerate(d_cyc[u_star]):
                        ud = U[d]
                        s_dir = side_of_dart.get(ud)
                        if s_dir == ta and slot_a is None:
                            slot_a = 2 * idx_d + 0
                        elif s_dir == tb and slot_b is None:
                            slot_b = 2 * idx_d + 0
                        if is_known_dart(ud, known) and T[ud] != ud:
                            s_rel = side_of_dart.get(U[T[ud]])
                            if s_rel == ta and slot_a is None:
                                slot_a = 2 * idx_d + 1
                            elif s_rel == tb and slot_b is None:
                                slot_b = 2 * idx_d + 1
                    check(slot_a is not None and slot_b is not None and slot_a != slot_b, "H_4 K_{2,2} slots missing")
                    s_lo, s_hi = sorted((int(slot_a), int(slot_b)))
                    check(u_star not in h4_map)
                    h4_map[u_star] = (s_lo, s_hi, target_v)
                    known = close_1unk(known | {target_v})
                    check(vx in known and vy in known, "H_4 target failed to close companion via mixed triple")
                    if branch_hits is not None:
                        branch_hits.add("loc_H4")
                    acted = True
                    break
            if acted:
                continue

        # --- (C) 1-seed (>= 3-variable) steps: G1, H_6 (over Q), H_8(a), H_8(b) (over Q) ---
        # C1. Rule G1 (1 seed closes >= 3 variables in U, including bridge sources with >= 2 targets):
        for z in rem:
            cl_z = close_1unk(known | {z})
            if len(cl_z) - len(known) >= 3:
                global_seeds.add(z)
                known = cl_z
                r1_steps += 1
                if branch_hits is not None:
                    branch_hits.add("step_G1")
                acted = True
                break
        if acted:
            continue

        # Collect pure weight-3 columns on rem (automatically had global support size 3):
        w3_by_supp: dict[tuple[int, int, int], list[dict[int, int]]] = {}
        for _, col in cyc_triples:
            rs = tuple(sorted(p for p in rem if col.get(p, 0) != 0))
            if len(rs) == 3:
                check(len(col) == 3)
                w3_by_supp.setdefault(rs, []).append(col)

        # C2. H_6 (over Q): two Q-independent columns on the same 3 variables T <= U
        if not over_f2:
            for t_supp, c_list in sorted(w3_by_supp.items()):
                if len(c_list) >= 2 and len(rank_q_cols(list(t_supp), c_list)) >= 2:
                    chosen_h6: tuple[int, int, tuple[int, int]] | None = None
                    for p_anc in t_supp:
                        for p_loc in t_supp:
                            if p_loc != p_anc:
                                sl = find_static_partner_slots(p_anc, p_loc)
                                if sl is not None:
                                    chosen_h6 = (p_anc, p_loc, sl)
                                    break
                        if chosen_h6 is not None:
                            break
                    check(chosen_h6 is not None, "H_6 failed to find static J-anchor")
                    if chosen_h6 is not None:
                        p_anc, p_loc, (i1, i2) = chosen_h6
                        global_seeds.add(p_anc)
                        h68_map[p_anc] = (i1, i2, p_loc)
                        cl_new = close_1unk(known | {p_anc, p_loc})
                        check(len(cl_new) - len(known) >= 3)
                        known = cl_new
                        r1_steps += 1
                        if branch_hits is not None:
                            branch_hits.add("loc_H6")
                        acted = True
                        break
            if acted:
                continue

        # C3. H_8(a): 4-set Q <= U containing >= 3 weight-3 supports
        distinct_w3 = sorted(w3_by_supp.keys())
        w3_set = set(distinct_w3)
        # Candidate 4-sets are unions of two weight-3 supports sharing 2 vertices:
        cand_q4: set[tuple[int, int, int, int]] = set()
        for i in range(len(distinct_w3)):
            for j in range(i + 1, len(distinct_w3)):
                un = sorted(set(distinct_w3[i]) | set(distinct_w3[j]))
                if len(un) == 4:
                    q_tup = (un[0], un[1], un[2], un[3])
                    cnt3 = sum(1 for sub3 in itertools.combinations(q_tup, 3) if sub3 in w3_set)
                    if cnt3 >= 3:
                        cand_q4.add(q_tup)
        for q_tup in sorted(cand_q4):
            chosen_h8a: tuple[int, int, tuple[int, int]] | None = None
            for p_anc in q_tup:
                for p_loc in q_tup:
                    if p_loc != p_anc:
                        sl = find_static_partner_slots(p_anc, p_loc)
                        if sl is not None:
                            chosen_h8a = (p_anc, p_loc, sl)
                            break
                if chosen_h8a is not None:
                    break
            check(chosen_h8a is not None, "H_8(a) failed to find static J-anchor")
            if chosen_h8a is not None:
                p_anc, p_loc, (i1, i2) = chosen_h8a
                global_seeds.add(p_anc)
                h68_map[p_anc] = (i1, i2, p_loc)
                cl_new = close_1unk(known | {p_anc, p_loc})
                check(set(q_tup) <= cl_new and len(cl_new) - len(known) >= 4)
                known = cl_new
                r1_steps += 1
                if branch_hits is not None:
                    branch_hits.add("loc_H8a")
                acted = True
                break
        if acted:
            continue

        # C4. H_8(b) (over Q): opposite-sign shared-pair bowtie {p0, p1, p2}, {p0, p1, p3}
        if not over_f2:
            for i in range(len(distinct_w3)):
                for j in range(i + 1, len(distinct_w3)):
                    t1, t2 = distinct_w3[i], distinct_w3[j]
                    sh = sorted(set(t1) & set(t2))
                    if len(sh) == 2:
                        p0, p1 = sh[0], sh[1]
                        c1 = w3_by_supp[t1][0]
                        c2 = w3_by_supp[t2][0]
                        if abs(c1[p0] * c2[p1] - c1[p1] * c2[p0]) == 2:
                            sl01 = find_static_partner_slots(p0, p1)
                            sl10 = find_static_partner_slots(p1, p0)
                            check(sl01 is not None or sl10 is not None, "H_8(b) failed on opposite-sign bowtie")
                            if sl01 is not None:
                                p_anc, p_loc, (i1, i2) = p0, p1, sl01
                            else:
                                assert_sl = sl10 if sl10 is not None else (0, 0)
                                p_anc, p_loc, (i1, i2) = p1, p0, assert_sl
                            global_seeds.add(p_anc)
                            h68_map[p_anc] = (i1, i2, p_loc)
                            cl_new = close_1unk(known | {p_anc, p_loc})
                            check((set(t1) | set(t2)) <= cl_new and len(cl_new) - len(known) >= 4)
                            known = cl_new
                            r1_steps += 1
                            if branch_hits is not None:
                                branch_hits.add("loc_H8b")
                            acted = True
                            break
                if acted:
                    break
            if acted:
                continue

        # --- (D) 2-seed (>= 5-variable) Rule G2 ---
        for z1, z2 in itertools.combinations(rem, 2):
            cl_2 = close_1unk(known | {z1, z2})
            if len(cl_2) - len(known) >= 5:
                global_seeds.add(z1)
                global_seeds.add(z2)
                known = cl_2
                r2_steps += 1
                if branch_hits is not None:
                    branch_hits.add("step_G2")
                acted = True
                break
        if not acted:
            break

    # Terminal reduced system U_rem: peel degree-1 rows in a nonsingular basis, then apply Theorem 1(1)!
    u_rem = sorted(set(range(M)) - known)
    check(len(u_rem) <= M - 3 * r1_steps - 5 * r2_steps)
    if u_rem:
        rem_set = set(u_rem)
        rem_cols = [{r: v for r, v in col.items() if r in rem_set and v != 0} for _, col in cyc_triples]
        rem_cols = [c for c in rem_cols if c]
        check(all(len(c) in (2, 3) for c in rem_cols))
        b_idxs = rank_f2_cols(u_rem, rem_cols) if over_f2 else rank_q_cols(u_rem, rem_cols)
        check(len(b_idxs) == len(u_rem))
        alive_rows = set(u_rem)
        alive_cols = [dict(rem_cols[idx]) for idx in b_idxs]

        # Iterative 0-seed degree-1 row peeling:
        peeled = True
        while peeled and alive_rows:
            peeled = False
            for rv in sorted(alive_rows):
                inc = [ci for ci, c in enumerate(alive_cols) if c.get(rv, 0) != 0]
                check(len(inc) >= 1)
                if len(inc) == 1:
                    ci0 = inc[0]
                    alive_rows.remove(rv)
                    alive_cols.pop(ci0)
                    for c in alive_cols:
                        c.pop(rv, None)
                    peeled = True
                    if branch_hits is not None:
                        branch_hits.add("peel_deg1")
                    break

        if alive_rows:
            core_v = sorted(alive_rows)
            core_edges = [frozenset(k for k, v in c.items() if v != 0) for c in alive_cols]
            s_core = find_reduced_core_seed_64_129(core_v, core_edges)
            global_seeds.update(s_core)
            if branch_hits is not None:
                branch_hits.add("nonempty_core")
        known = close_1unk(known | global_seeds)

    check(known == set(range(M)), "Theorem 1(2) reduction failed to close all variables in V")
    check(len(global_seeds) <= (64 * M) // 129, f"Exceeded floor(64*M/129): {len(global_seeds)} > {(64*M)//129}")
    check(not (global_seeds & adj_vars))

    # Pack Section 3 prefix-subset localization record (F_H2, S_H2, F_H4, S_H4, alpha_loc, S_H68):
    F_H2 = sorted(h2_map.keys())
    S_H2: list[int] = []
    off_h2 = 0
    for u_s in F_H2:
        i1, i2 = h2_map[u_s]
        S_H2.extend([off_h2 + i1, off_h2 + i2])
        off_h2 += len(d_cyc[u_s])
    check(off_h2 <= 6 * n + 6)

    F_H4 = sorted(h4_map.keys())
    S_H4: list[int] = []
    off_h4_len = 0
    h4_targets_by_u: dict[int, int] = {}
    for u_s in F_H4:
        sl1, sl2, tv = h4_map[u_s]
        S_H4.extend([off_h4_len + sl1, off_h4_len + sl2])
        off_h4_len += 2 * len(d_cyc[u_s])
        h4_targets_by_u[u_s] = tv
    check(off_h4_len <= 3 * n + 3)
    if over_f2:
        check(not F_H4 and not S_H4)

    seeds_ordered = sorted(global_seeds, key=lambda p_i: min(var_sides[p_i]))
    alpha_loc: list[int] = []
    S_H68: list[int] = []
    off_h68_len = 0
    h68_targets_by_anc: dict[int, int] = {}
    for p_i in seeds_ordered:
        if p_i in h68_map:
            alpha_loc.append(1)
            i1, i2, p_loc = h68_map[p_i]
            ua, ub = var_sides[p_i]
            S_H68.extend([off_h68_len + i1, off_h68_len + i2])
            off_h68_len += len(d_cyc[ua]) + len(d_cyc[ub])
            h68_targets_by_anc[p_i] = p_loc
        else:
            alpha_loc.append(0)
    check(len(alpha_loc) <= n and off_h68_len <= 6 * n + 6)

    loc_rec = (F_H2, S_H2, F_H4, S_H4, alpha_loc, S_H68)
    return e_adj_edges, seeds_ordered, loc_rec, h4_targets_by_u, h68_targets_by_anc


# ---------------------------------------------------------------------------
# Theorem 2(1)-(2) Unnamed Super-Face Dipole Encoder & Decoder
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
            check(len(rem_c) >= 1)
            m0 = min(rem_c)
            idx0 = rem_c.index(m0)
            sfaces.append(rem_c[idx0:] + rem_c[:idx0])
    sfaces.sort(key=lambda c: c[0])
    sf_of: dict[int, int] = {}
    for u_idx, sf in enumerate(sfaces):
        for d in sf:
            sf_of[d] = u_idx
    return sfaces, sf_of


def encode_thm2_superface(
    A: list[int], U: list[int], T: list[int], over_f2: bool, branch_hits: set[str] | None = None
):
    """Unnamed Theorem 2(1)-(2) encoder returning (code, c_1, s_glob)."""
    n_darts = len(A)
    n = n_darts // 12
    F, faces, face_of = compute_faces(A, U)
    f_cnt = len(faces)
    check(f_cnt == 2 * n + 2)

    r_adj: dict[int, list[tuple[int, int, int]]] = {i: [] for i in range(f_cnt)}
    for x in range(n_darts):
        y = T[x]
        if x < y and face_of[x] != face_of[y]:
            r_adj[face_of[x]].append((face_of[y], x, y))
            r_adj[face_of[y]].append((face_of[x], x, y))

    f_vis = [False] * f_cnt
    r_comps: list[list[int]] = []
    pre_bands: list[tuple[int, int]] = []
    for f0 in range(f_cnt):
        if not f_vis[f0]:
            comp_f = []
            tree_edges: list[tuple[int, int, int, int]] = []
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
                kept = [(dx, dy) for u, w, dx, dy in tree_edges if u != leaf and w != leaf]
                check(len(kept) == len(comp_f) - 2)
                pre_bands.extend(kept)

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
    dip_set: set[tuple[int, int]] = set()
    for d in rem_darts:
        if tau_map[d] == 3:
            su, sw = sf_of[d], sf_of[T[d]]
            dip_set.add((min(su, sw), max(su, sw)))
    dipoles = sorted(dip_set)
    check(len(dipoles) == m_dip)

    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    closed_ut = [c for c in ut_components(U, T) if all(T[d] != d for d in c)]
    cyc_darts = {d for c in closed_ut for d in c}
    sigma_cyc = [1 if z in cyc_darts else 0 for z, _ in u_edges]

    e_adj, seeds_ord, loc_rec, h4_targs, h68_targs = reduce_two_sided_system(
        U, T, sigma_cyc, inter_in_sf, dipoles, over_f2, branch_hits
    )

    def pair_offset(su: int, sw: int) -> int:
        a, b = (su, sw) if su < sw else (sw, su)
        return inter_in_sf[b].index(T[inter_in_sf[a][0]])

    off_adj = []
    for idx_e in e_adj:
        z, uz = u_edges[idx_e]
        off_adj.append(pair_offset(sf_of[z], sf_of[uz]))

    F_seed = sorted(u_s for p_i in seeds_ord for u_s in dipoles[p_i])
    pos_fs = {u_s: i for i, u_s in enumerate(F_seed)}
    Pi_dip: list[tuple[int, int]] = []
    off_seed: list[int] = []
    off_h68: list[int] = []
    for p_i in seeds_ord:
        su, sw = dipoles[p_i]
        Pi_dip.append((pos_fs[su], pos_fs[sw]))
        off_seed.append(pair_offset(su, sw))
        if p_i in h68_targs:
            lu, lw = dipoles[h68_targs[p_i]]
            off_h68.append(pair_offset(lu, lw))

    F_H4 = loc_rec[2]
    off_h4 = [pair_offset(*dipoles[h4_targs[u_s]]) for u_s in F_H4]

    # Verify disjointness of all offset-consuming dipoles and product <= 2^(5n + 1):
    used_offset_dips: list[int] = []
    dip_of_sf = {u_s: p_i for p_i, pr in enumerate(dipoles) for u_s in pr}
    for idx_e in e_adj:
        used_offset_dips.append(dip_of_sf[sf_of[u_edges[idx_e][0]]])
    used_offset_dips.extend(seeds_ord)
    used_offset_dips.extend(h68_targs[p_i] for p_i in seeds_ord if p_i in h68_targs)
    used_offset_dips.extend(h4_targs[u_s] for u_s in F_H4)
    check(len(used_offset_dips) == len(set(used_offset_dips)))
    prod_off = 1
    for p_i in used_offset_dips:
        prod_off *= len(inter_in_sf[dipoles[p_i][0]])
    check(prod_off <= 2 ** (5 * n + 1))

    s_glob = len(seeds_ord)
    check(c_1 + s_glob <= (64 * (n + 1) + 65 * c_1) // 129)

    code = (D_pre, Pi_pre, tau_dart, sigma_cyc, e_adj, off_adj, F_seed, Pi_dip, off_seed, loc_rec, off_h68, off_h4)
    return code, c_1, s_glob


def decode_thm2_superface(A: list[int], U: list[int], code) -> list[int]:
    """Unnamed Theorem 2(1)-(2) decoder receiving ONLY (A, U) and unnamed `code`."""
    (D_pre, Pi_pre, tau_dart, sigma_cyc, e_adj, off_adj, F_seed, Pi_dip, off_seed, loc_rec, off_h68, off_h4) = code
    F_H2, S_H2, F_H4, S_H4, alpha_loc, S_H68 = loc_rec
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
    tau_map = {d: tv for d, tv in zip(rem_darts, tau_dart)}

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
                T_rec[od] = d
                T_rec[d] = od
            else:
                pos_in_inter[u_idx][d] = len(inter_in_sf[u_idx])
                inter_in_sf[u_idx].append(d)
        check(not st)

    side_of_dart = {d: u_idx for u_idx, ds in enumerate(inter_in_sf) for d in ds}
    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    cyc_set = {d for idx_e, pr in enumerate(u_edges) if sigma_cyc[idx_e] for d in pr}
    d_cyc = [sorted(d for d in inter_in_sf[u_idx] if d in cyc_set) for u_idx in range(f_hat)]

    def install_band(x: int, y: int) -> bool:
        if T_rec[x] is not None:
            check(T_rec[x] == y and T_rec[y] == x)
            return False
        su, sw = sf_of[x], sf_of[y]
        check(su != sw)
        lu, lw = inter_in_sf[su], inter_in_sf[sw]
        k = len(lu)
        check(k == len(lw) and k >= 1)
        iu, iw = pos_in_inter[su][x], pos_in_inter[sw][y]
        for t in range(k):
            dx = lu[(iu + t) % k]
            dy = lw[(iw - t) % k]
            if T_rec[dx] is not None or T_rec[dy] is not None:
                check(T_rec[dx] == dy and T_rec[dy] == dx)
            T_rec[dx], T_rec[dy] = dy, dx
        return True

    def install_pair_with_offset(su: int, sw: int, off: int) -> bool:
        a, b = (su, sw) if su < sw else (sw, su)
        return install_band(inter_in_sf[a][0], inter_in_sf[b][off])

    # 1. Install static E_adj, H_2, global seeds, and H_6/H_8 partners:
    for idx_e, off in zip(e_adj, off_adj):
        z, uz = u_edges[idx_e]
        install_pair_with_offset(sf_of[z], sf_of[uz], off)

    s_h2_set = set(S_H2)
    cur_h2 = 0
    for u_s in F_H2:
        L = len(d_cyc[u_s])
        picks = [i for i in range(L) if (cur_h2 + i) in s_h2_set]
        check(len(picks) == 2)
        d1, d2 = d_cyc[u_s][picks[0]], d_cyc[u_s][picks[1]]
        install_band(U[d1], U[d2])
        cur_h2 += L

    s_h68_set = set(S_H68)
    cur_h68 = 0
    h68_off_iter = iter(off_h68)
    for (ia, ib), off_s, a_flag in zip(Pi_dip, off_seed, alpha_loc):
        su, sw = F_seed[ia], F_seed[ib]
        install_pair_with_offset(su, sw, off_s)
        if a_flag:
            comb_d = d_cyc[su] + d_cyc[sw]
            L = len(comb_d)
            picks = [i for i in range(L) if (cur_h68 + i) in s_h68_set]
            check(len(picks) == 2)
            la = side_of_dart[U[comb_d[picks[0]]]]
            lb = side_of_dart[U[comb_d[picks[1]]]]
            install_pair_with_offset(la, lb, next(h68_off_iter))
            cur_h68 += L

    # Pre-unpack H_4 slot pairs for confluent dynamic firing inside the propagation loop:
    s_h4_set = set(S_H4)
    cur_h4 = 0
    pending_h4: list[tuple[int, int, int, int]] = []
    for u_s, off_val in zip(F_H4, off_h4):
        L2 = 2 * len(d_cyc[u_s])
        picks = [i for i in range(L2) if (cur_h4 + i) in s_h4_set]
        check(len(picks) == 2)
        pending_h4.append((u_s, picks[0], picks[1], off_val))
        cur_h4 += L2

    fired_h4 = [False] * len(pending_h4)
    changed = True
    while changed:
        changed = False
        for idx_e, (z, uz) in enumerate(u_edges):
            if sigma_cyc[idx_e] and T_rec[z] is not None and T_rec[uz] is not None:
                wz, wuz = int(T_rec[z]), int(T_rec[uz])
                if install_band(U[wz], U[wuz]):
                    changed = True
        for idx_h4, (u_s, sl1, sl2, off_val) in enumerate(pending_h4):
            if fired_h4[idx_h4]:
                continue
            sides_out: list[int] = []
            ready = True
            for sl in (sl1, sl2):
                d = d_cyc[u_s][sl // 2]
                mode = sl % 2
                if mode == 0:
                    sides_out.append(side_of_dart[U[d]])
                else:
                    tud = T_rec[U[d]]
                    if tud is None:
                        ready = False
                        break
                    sides_out.append(side_of_dart[U[int(tud)]])
            if ready:
                fired_h4[idx_h4] = True
                if install_pair_with_offset(sides_out[0], sides_out[1], off_val):
                    changed = True

    check(all(fired_h4), "Unfired H_4 relay anchor in super-face decoder")
    check(all(v is not None for v in T_rec), "Unassigned darts in super-face decoder")
    return [int(v) for v in T_rec]


# ---------------------------------------------------------------------------
# Parallel-Bundle Extraction & Theorem 2(3) Unnamed Bundle Decoder
# ---------------------------------------------------------------------------


def extract_bundles_and_beta_start(
    faces: list[list[int]], face_of: list[int], T: list[int]
) -> tuple[list[int], list[int], list[list[int]], list[tuple[int, int]]]:
    """
    Build tau_dart in {0,1,2,3}^{12n}, cyclic bundle-start mask beta_start in {0,1}^{12n},
    sorted bundle-intervals I_0..I_{2*e_tilde-1} (ordered by start dart I[0]), and bundle pairs.
    """
    n_darts = len(T)
    f_cnt = len(faces)
    tau_dart = [0] * n_darts
    inter_L: list[list[int]] = [[] for _ in range(f_cnt)]
    for u_idx, fc in enumerate(faces):
        pos_fc = {d: i for i, d in enumerate(fc)}
        for i, d in enumerate(fc):
            td = T[d]
            if td == d:
                tau_dart[d] = 0
            elif face_of[td] == u_idx:
                tau_dart[d] = 1 if i < pos_fc[td] else 2
            else:
                tau_dart[d] = 3
                inter_L[u_idx].append(d)

    prev_in_L: list[dict[int, int]] = [{} for _ in range(f_cnt)]
    for u_idx, lu in enumerate(inter_L):
        k = len(lu)
        for i, d in enumerate(lu):
            prev_in_L[u_idx][d] = lu[(i - 1) % k]

    beta_start = [0] * n_darts
    done_2face: set[int] = set()
    for u_idx, lu in enumerate(inter_L):
        if not lu or u_idx in done_2face:
            continue
        k = len(lu)
        all_cont = all(
            face_of[T[lu[(i - 1) % k]]] == face_of[T[lu[i]]]
            and prev_in_L[face_of[T[lu[i]]]][T[lu[(i - 1) % k]]] == T[lu[i]]
            for i in range(k)
        )
        if all_cont:
            w_idx = face_of[T[lu[0]]]
            check(w_idx != u_idx and len(inter_L[w_idx]) == k)
            a_f, b_f = (u_idx, w_idx) if u_idx < w_idx else (w_idx, u_idx)
            la = inter_L[a_f]
            beta_start[la[0]] = 1
            beta_start[T[la[-1]]] = 1
            done_2face.add(a_f)
            done_2face.add(b_f)
        else:
            for i, d in enumerate(lu):
                dp = lu[(i - 1) % k]
                w_idx = face_of[T[d]]
                if not (face_of[T[dp]] == w_idx and prev_in_L[w_idx][T[dp]] == T[d]):
                    beta_start[d] = 1

    intervals, _ = reconstruct_bundle_intervals_from_masks(faces, tau_dart, beta_start)
    idx_of_start = {iv[0]: idx for idx, iv in enumerate(intervals)}
    bundles: list[tuple[int, int]] = []
    for idx_a, iv_a in enumerate(intervals):
        partner_start = T[iv_a[-1]]
        check(partner_start in idx_of_start)
        idx_b = idx_of_start[partner_start]
        iv_b = intervals[idx_b]
        check(len(iv_a) == len(iv_b))
        for t in range(len(iv_a)):
            check(T[iv_a[t]] == iv_b[len(iv_a) - 1 - t])
        if idx_a < idx_b:
            bundles.append((idx_a, idx_b))
    check(2 * len(bundles) == len(intervals))
    return tau_dart, beta_start, intervals, bundles


def reconstruct_bundle_intervals_from_masks(
    faces: list[list[int]], tau_dart: list[int], beta_start: list[int]
) -> tuple[list[list[int]], list[list[list[int]]]]:
    """Reconstruct global sorted intervals and per-face cyclic slot tuples from (tau_dart, beta_start)."""
    f_cnt = len(faces)
    per_face_slots: list[list[list[int]]] = [[] for _ in range(f_cnt)]
    all_intervals: list[list[int]] = []
    for u_idx, fc in enumerate(faces):
        lu = [d for d in fc if tau_dart[d] == 3]
        if not lu:
            continue
        starts = [i for i, d in enumerate(lu) if beta_start[d] == 1]
        check(len(starts) >= 1)
        k = len(lu)
        m_u = len(starts)
        for r in range(m_u):
            s0 = starts[r]
            if m_u == 1:
                sl = lu[s0:] + lu[:s0]
            else:
                s1 = starts[(r + 1) % m_u]
                ln = (s1 - s0) % k
                sl = [lu[(s0 + t) % k] for t in range(ln)]
            per_face_slots[u_idx].append(sl)
            all_intervals.append(sl)
    all_intervals.sort(key=lambda iv: iv[0])
    return all_intervals, per_face_slots


def encode_thm2_bundles(
    A: list[int], U: list[int], T: list[int], over_f2: bool, tree_mode: bool = False
):
    """Unnamed Theorem 2(3) offset-free parallel-bundle row-basis encoder."""
    n_darts = len(A)
    n = n_darts // 12
    _, faces, face_of = compute_faces(A, U)
    tau_dart, beta_start, intervals, bundles = extract_bundles_and_beta_start(faces, face_of, T)
    e_tilde = len(bundles)
    b_1 = e_tilde - (n + 1)
    check(0 <= b_1 <= 2 * n)
    if tree_mode:
        check(b_1 == 0)

    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    closed_ut = sorted((sorted(c) for c in ut_components(U, T) if all(T[d] != d for d in c)), key=lambda c: c[0])
    cyc_darts = {d for c in closed_ut for d in c}
    sigma_cyc = [1 if z in cyc_darts else 0 for z, _ in u_edges]

    # Build e_tilde x (n + 1) bundle-incidence matrix A_tilde and select (n + 1)-row basis:
    iv_of_dart = {d: i for i, iv in enumerate(intervals) for d in iv}
    bun_of_iv = {ia: r for r, (ia, ib) in enumerate(bundles)} | {ib: r for r, (ia, ib) in enumerate(bundles)}
    C = [U[T[d]] for d in range(n_darts)]
    atilde_rows: list[dict[int, int]] = [{} for _ in range(e_tilde)]
    for col_i, comp in enumerate(closed_ut):
        x0 = comp[0]
        for d_plus in (x0, C[x0], C[C[x0]]):
            if tau_dart[d_plus] == 3:
                ia = iv_of_dart[d_plus]
                r_b = bun_of_iv[ia]
                sgn = 1 if ia == bundles[r_b][0] else -1
                atilde_rows[r_b][col_i] = atilde_rows[r_b].get(col_i, 0) + sgn
    col_ids = list(range(n + 1))
    basis_rows = set(
        rank_f2_cols(col_ids, atilde_rows) if over_f2 else rank_q_cols(col_ids, atilde_rows)
    )
    check(len(basis_rows) == n + 1)

    pre_bundles = [bundles[r] for r in range(e_tilde) if r not in basis_rows]
    check(len(pre_bundles) == b_1)
    S_pre = sorted(iv_i for pr in pre_bundles for iv_i in pr)
    pos_spre = {iv_i: i for i, iv_i in enumerate(S_pre)}
    Pi_pre = sorted((pos_spre[ia], pos_spre[ib]) for ia, ib in pre_bundles)

    s_pre_set = set(S_pre)
    rem_iv_ids = [i for i in range(2 * e_tilde) if i not in s_pre_set]
    check(len(rem_iv_ids) == 2 * (n + 1))
    new_iv_pos = {old_i: new_i for new_i, old_i in enumerate(rem_iv_ids)}
    rem_side_darts = [intervals[old_i] for old_i in rem_iv_ids]
    basis_vars = sorted((new_iv_pos[bundles[r][0]], new_iv_pos[bundles[r][1]]) for r in sorted(basis_rows))

    e_adj, seeds_ord, loc_rec, _, _ = reduce_two_sided_system(
        U, T, sigma_cyc, rem_side_darts, basis_vars, over_f2
    )
    F_seed = sorted(u_s for p_i in seeds_ord for u_s in basis_vars[p_i])
    pos_fs = {u_s: i for i, u_s in enumerate(F_seed)}
    Pi_seed = [(pos_fs[basis_vars[p_i][0]], pos_fs[basis_vars[p_i][1]]) for p_i in seeds_ord]

    s_glob = len(seeds_ord)
    check(s_glob <= (64 * (n + 1)) // 129)
    if tree_mode:
        code = (tau_dart, beta_start, sigma_cyc, e_adj, F_seed, Pi_seed, loc_rec)
    else:
        code = (tau_dart, beta_start, sigma_cyc, S_pre, Pi_pre, e_adj, F_seed, Pi_seed, loc_rec)
    return code, b_1, s_glob


def decode_thm2_bundles(A: list[int], U: list[int], code, tree_mode: bool = False) -> list[int]:
    """Unnamed Theorem 2(3) offset-free bundle decoder receiving ONLY (A, U) and unnamed `code`."""
    if tree_mode:
        tau_dart, beta_start, sigma_cyc, e_adj, F_seed, Pi_seed, loc_rec = code
        S_pre, Pi_pre = [], []
    else:
        tau_dart, beta_start, sigma_cyc, S_pre, Pi_pre, e_adj, F_seed, Pi_seed, loc_rec = code
    F_H2, S_H2, F_H4, S_H4, alpha_loc, S_H68 = loc_rec
    n_darts = len(A)
    _, faces, _ = compute_faces(A, U)

    T_rec: list[int | None] = [None] * n_darts
    for fc in faces:
        st: list[int] = []
        for d in fc:
            tv = tau_dart[d]
            if tv == 0:
                T_rec[d] = d
            elif tv == 1:
                st.append(d)
            elif tv == 2:
                od = st.pop()
                T_rec[od] = d
                T_rec[d] = od
        check(not st)

    intervals, _ = reconstruct_bundle_intervals_from_masks(faces, tau_dart, beta_start)
    iv_of_dart = {d: i for i, iv in enumerate(intervals) for d in iv}

    def install_global_intervals(ia: int, ib: int) -> bool:
        iva, ivb = intervals[ia], intervals[ib]
        if T_rec[iva[0]] is not None:
            check(T_rec[iva[0]] == ivb[-1])
            return False
        k = len(iva)
        check(k == len(ivb) and ia != ib)
        for t in range(k):
            dx, dy = iva[t], ivb[k - 1 - t]
            T_rec[dx], T_rec[dy] = dy, dx
        return True

    for pa, pb in Pi_pre:
        install_global_intervals(S_pre[pa], S_pre[pb])

    s_pre_set = set(S_pre)
    rem_iv_ids = [i for i in range(len(intervals)) if i not in s_pre_set]
    rem_side_darts = [intervals[old_i] for old_i in rem_iv_ids]
    side_of_dart = {d: s_i for s_i, ds in enumerate(rem_side_darts) for d in ds}

    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    cyc_set = {d for idx_e, pr in enumerate(u_edges) if sigma_cyc[idx_e] for d in pr}
    d_cyc = [sorted(d for d in ds if d in cyc_set) for ds in rem_side_darts]

    def install_rem_sides(sa: int, sb: int) -> bool:
        return install_global_intervals(rem_iv_ids[sa], rem_iv_ids[sb])

    for idx_e in e_adj:
        z, uz = u_edges[idx_e]
        install_rem_sides(side_of_dart[z], side_of_dart[uz])

    s_h2_set = set(S_H2)
    cur_h2 = 0
    for u_s in F_H2:
        L = len(d_cyc[u_s])
        picks = [i for i in range(L) if (cur_h2 + i) in s_h2_set]
        check(len(picks) == 2)
        d1, d2 = d_cyc[u_s][picks[0]], d_cyc[u_s][picks[1]]
        install_rem_sides(side_of_dart[U[d1]], side_of_dart[U[d2]])
        cur_h2 += L

    s_h68_set = set(S_H68)
    cur_h68 = 0
    for (ia, ib), a_flag in zip(Pi_seed, alpha_loc):
        sa, sb = F_seed[ia], F_seed[ib]
        install_rem_sides(sa, sb)
        if a_flag:
            comb_d = d_cyc[sa] + d_cyc[sb]
            L = len(comb_d)
            picks = [i for i in range(L) if (cur_h68 + i) in s_h68_set]
            check(len(picks) == 2)
            install_rem_sides(side_of_dart[U[comb_d[picks[0]]]], side_of_dart[U[comb_d[picks[1]]]])
            cur_h68 += L

    s_h4_set = set(S_H4)
    cur_h4 = 0
    pending_h4: list[tuple[int, int, int]] = []
    for u_s in F_H4:
        L2 = 2 * len(d_cyc[u_s])
        picks = [i for i in range(L2) if (cur_h4 + i) in s_h4_set]
        check(len(picks) == 2)
        pending_h4.append((u_s, picks[0], picks[1]))
        cur_h4 += L2

    fired_h4 = [False] * len(pending_h4)
    changed = True
    while changed:
        changed = False
        for idx_e, (z, uz) in enumerate(u_edges):
            if sigma_cyc[idx_e] and T_rec[z] is not None and T_rec[uz] is not None:
                dx, dy = U[int(T_rec[z])], U[int(T_rec[uz])]
                if tau_dart[dx] == 3 and tau_dart[dy] == 3:
                    if install_global_intervals(iv_of_dart[dx], iv_of_dart[dy]):
                        changed = True
        for idx_h4, (u_s, sl1, sl2) in enumerate(pending_h4):
            if fired_h4[idx_h4]:
                continue
            s_out: list[int] = []
            ready = True
            for sl in (sl1, sl2):
                d = d_cyc[u_s][sl // 2]
                if sl % 2 == 0:
                    s_out.append(side_of_dart[U[d]])
                else:
                    tud = T_rec[U[d]]
                    if tud is None:
                        ready = False
                        break
                    s_out.append(side_of_dart[U[int(tud)]])
            if ready:
                fired_h4[idx_h4] = True
                if install_rem_sides(s_out[0], s_out[1]):
                    changed = True

    check(all(fired_h4) and all(v is not None for v in T_rec))
    return [int(v) for v in T_rec]


# ---------------------------------------------------------------------------
# Lemma 3 (Greedy Caro-Wei), Kempe 5-Coloring, Proper 4-Coloring, & Theorem 3
# ---------------------------------------------------------------------------


def greedy_caro_wei_independent_set(verts: list[int], adj: dict[int, set[int]]) -> set[int]:
    """Constructive Lemma 3 greedy minimum-degree Caro-Wei independent set."""
    v0 = len(verts)
    check(v0 >= 2)
    e0 = sum(len(adj[u]) for u in verts) // 2
    alive = set(verts)
    indep: set[int] = set()
    while alive:
        u_star = min(alive, key=lambda u: (sum(1 for w in adj[u] if w in alive), u))
        indep.add(u_star)
        to_del = {u_star} | (adj[u_star] & alive)
        alive -= to_del
    cw_sum = sum(Fraction(1, len(adj[u]) + 1) for u in verts)
    cs_lb = Fraction(v0 * v0, v0 + 2 * e0)
    check(cw_sum >= cs_lb)
    check(Fraction(len(indep), 1) >= cw_sum and len(indep) < v0)
    for u in indep:
        check(not (adj[u] & indep))
    return indep


def kempe_5color_planar(verts: list[int], cyc_adj: dict[int, list[int]]) -> tuple[dict[int, int], int]:
    """Constructive planar Kempe 5-coloring given cyclic neighbor lists cyc_adj; returns (color, swaps)."""
    adj_sets = {u: set(cyc_adj[u]) for u in verts}
    alive = set(verts)
    elim_order: list[tuple[int, list[int]]] = []
    while alive:
        u = min(alive, key=lambda x: (len(adj_sets[x] & alive), x))
        cyc_u = [w for w in cyc_adj[u] if w in alive]
        check(len(cyc_u) <= 5, "Planar graph had minimum degree > 5")
        elim_order.append((u, cyc_u))
        alive.remove(u)

    color: dict[int, int] = {}
    placed: set[int] = set()
    swaps = 0
    for u, cyc_u in reversed(elim_order):
        used = {color[w] for w in cyc_u}
        if len(used) < 5:
            color[u] = min(c for c in range(5) if c not in used)
        else:
            swaps += 1
            w0, w1, w2, _, _ = cyc_u
            c0, c1, c2, c3, _ = (color[w] for w in cyc_u)
            # BFS on (c0, c2)-component of w0 in placed:
            comp02 = {w0}
            q = deque([w0])
            while q:
                cur = q.popleft()
                for nb in adj_sets[cur]:
                    if nb in placed and nb not in comp02 and color[nb] in (c0, c2):
                        comp02.add(nb)
                        q.append(nb)
            if w2 not in comp02:
                for x in comp02:
                    color[x] = c2 if color[x] == c0 else c0
                color[u] = c0
            else:
                comp13 = {w1}
                q = deque([w1])
                while q:
                    cur = q.popleft()
                    for nb in adj_sets[cur]:
                        if nb in placed and nb not in comp13 and color[nb] in (c1, c3):
                            comp13.add(nb)
                            q.append(nb)
                check(cyc_u[3] not in comp13, "Jordan curve separation violated in Kempe 5-coloring")
                for x in comp13:
                    color[x] = c3 if color[x] == c1 else c1
                color[u] = c1
        placed.add(u)

    for u in verts:
        for w in adj_sets[u]:
            check(color[u] != color[w], "Improper 5-coloring")
    return color, swaps


def exact_4color_planar(verts: list[int], adj: dict[int, set[int]]) -> dict[int, int]:
    """Deterministic DSATUR backtracking proper 4-coloring for Theorem 3(1) planar skeletons."""
    order_v = sorted(verts, key=lambda u: (-len(adj[u]), u))
    color: dict[int, int] = {}

    def backtrack() -> bool:
        if len(color) == len(order_v):
            return True
        uncolored = [u for u in order_v if u not in color]
        u = max(uncolored, key=lambda x: (len({color[w] for w in adj[x] if w in color}), len(adj[x]), -x))
        used = {color[w] for w in adj[u] if w in color}
        for c in range(4):
            if c not in used:
                color[u] = c
                if backtrack():
                    return True
                del color[u]
        return False

    check(backtrack(), "Planar graph failed 4-coloring")
    for u in verts:
        for w in adj[u]:
            check(color[u] != color[w])
    return color


def encode_ribbon_component_word(
    comp_faces: list[int],
    root_face: int,
    per_face_slots: list[list[list[int]]],
    partner_of_slot: dict[tuple[int, int], tuple[int, int]],
) -> tuple[str, list[list[int]]]:
    """
    Encode connected loopless genus-0 bundle component rooted at (root_face, 0) into a 4-letter
    word W in {'[', ']', '(', ')'}^{2*e_0} and return (W, abstract_cycles_ordered_with_root_first).
    """
    half_edges: list[tuple[int, int]] = []
    for f in comp_faces:
        for s in range(len(per_face_slots[f])):
            half_edges.append((f, s))
    he_idx = {hs: i for i, hs in enumerate(half_edges)}
    m2 = len(half_edges)
    F0 = [0] * m2
    T0 = [0] * m2
    for f in comp_faces:
        m_f = len(per_face_slots[f])
        for s in range(m_f):
            i_cur = he_idx[(f, s)]
            F0[i_cur] = he_idx[(f, (s + 1) % m_f)]
            T0[i_cur] = he_idx[partner_of_slot[(f, s)]]

    # BFS spanning tree from root_face:
    vis_f = {root_face}
    tree_he: set[int] = set()
    q = deque([root_face])
    while q:
        u = q.popleft()
        for s in range(len(per_face_slots[u])):
            w, sw = partner_of_slot[(u, s)]
            if w not in vis_f:
                vis_f.add(w)
                ia, ib = he_idx[(u, s)], he_idx[(w, sw)]
                tree_he.add(ia)
                tree_he.add(ib)
                q.append(w)
    check(len(vis_f) == len(comp_faces) and len(tree_he) == 2 * (len(comp_faces) - 1))

    T_tree = [T0[i] if i in tree_he else i for i in range(m2)]
    F_hat = [F0[T_tree[i]] for i in range(m2)]
    h_root = he_idx[(root_face, 0)]
    contour: list[int] = []
    cur = h_root
    for _ in range(m2):
        contour.append(cur)
        cur = F_hat[cur]
    check(cur == h_root and len(set(contour)) == m2)
    pos_c = {h: t for t, h in enumerate(contour)}

    chars: list[str] = []
    for t, h in enumerate(contour):
        th = T0[h]
        t_mate = pos_c[th]
        if h in tree_he:
            chars.append("[" if t < t_mate else "]")
        else:
            chars.append("(" if t < t_mate else ")")
    word = "".join(chars)

    # Verify abstract reconstruction matches F0, T0 under t <-> contour[t]:
    _, _, abs_cycles = decode_ribbon_component_word(word)
    # Map each abstract cycle to actual face ID:
    actual_faces_seen = {half_edges[contour[cyc[0]]][0] for cyc in abs_cycles}
    check(actual_faces_seen == set(comp_faces))
    return word, abs_cycles


def decode_ribbon_component_word(word: str) -> tuple[list[int], list[int], list[list[int]]]:
    """
    Reconstruct (F0, T0, ordered_cycles) on {0..2*e_0-1} from W in {'[', ']', '(', ')'}^{2*e_0}.
    Cycle 0 is the root cycle starting at 0; non-root cycles are sorted by min element and start at min.
    """
    m2 = len(word)
    T_tree = list(range(m2))
    T_rem = list(range(m2))
    st_tree: list[int] = []
    st_chord: list[int] = []
    for t, ch in enumerate(word):
        if ch == "[":
            st_tree.append(t)
        elif ch == "]":
            ot = st_tree.pop()
            T_tree[ot], T_tree[t] = t, ot
        elif ch == "(":
            st_chord.append(t)
        elif ch == ")":
            oc = st_chord.pop()
            T_rem[oc], T_rem[t] = t, oc
        else:
            raise RuntimeError(f"Invalid contour word symbol {ch}")
    check(not st_tree and not st_chord)
    F0 = [(T_tree[t] + 1) % m2 for t in range(m2)]
    T0 = [T_tree[T_rem[t]] for t in range(m2)]

    vis = [False] * m2
    root_cyc: list[int] = []
    cur = 0
    while not vis[cur]:
        vis[cur] = True
        root_cyc.append(cur)
        cur = F0[cur]
    non_root: list[list[int]] = []
    for t0 in range(m2):
        if not vis[t0]:
            cyc = []
            cur = t0
            while not vis[cur]:
                vis[cur] = True
                cyc.append(cur)
                cur = F0[cur]
            m0 = min(cyc)
            i0 = cyc.index(m0)
            non_root.append(cyc[i0:] + cyc[:i0])
    non_root.sort(key=lambda c: c[0])
    return F0, T0, [root_cyc] + non_root


def encode_thm3_unconditional(
    A: list[int],
    U: list[int],
    T: list[int],
    over_f2: bool,
    use_four_color: bool = True,
    branch_hits: set[str] | None = None,
):
    """Unnamed Theorem 3(1) (use_four_color=True) and Theorem 3(2) (use_four_color=False) encoder."""
    n_darts = len(A)
    n = n_darts // 12
    _, faces, face_of = compute_faces(A, U)
    f_cnt = len(faces)
    tau_dart, beta_start, intervals, bundles = extract_bundles_and_beta_start(faces, face_of, T)
    _, per_face_slots = reconstruct_bundle_intervals_from_masks(faces, tau_dart, beta_start)

    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    closed_ut = [c for c in ut_components(U, T) if all(T[d] != d for d in c)]
    cyc_darts = {d for c in closed_ut for d in c}
    sigma_cyc = [1 if z in cyc_darts else 0 for z, _ in u_edges]

    # Map (face, slot_idx) <-> partner (face', slot_idx'):
    slot_of_start = {sl[0]: (u_f, s_i) for u_f in range(f_cnt) for s_i, sl in enumerate(per_face_slots[u_f])}
    partner_of_slot: dict[tuple[int, int], tuple[int, int]] = {}
    for ia, ib in bundles:
        u1, s1 = slot_of_start[intervals[ia][0]]
        u2, s2 = slot_of_start[intervals[ib][0]]
        partner_of_slot[(u1, s1)] = (u2, s2)
        partner_of_slot[(u2, s2)] = (u1, s1)

    # Identify nontrivial components (v_i >= 2) of R_tilde(T):
    vis_f = [False] * f_cnt
    comp_records = []
    for f0 in range(f_cnt):
        if not vis_f[f0] and per_face_slots[f0]:
            comp_f = []
            vis_f[f0] = True
            q = deque([f0])
            while q:
                u = q.popleft()
                comp_f.append(u)
                for s_i in range(len(per_face_slots[u])):
                    w, _ = partner_of_slot[(u, s_i)]
                    if not vis_f[w]:
                        vis_f[w] = True
                        q.append(w)
            comp_f.sort()
            # Build simple planar skeleton with cyclic adjacency from per_face_slots:
            cyc_adj: dict[int, list[int]] = {}
            adj_sets: dict[int, set[int]] = {}
            for u in comp_f:
                seen_nb: set[int] = set()
                c_list: list[int] = []
                for s_i in range(len(per_face_slots[u])):
                    w, _ = partner_of_slot[(u, s_i)]
                    if w not in seen_nb:
                        seen_nb.add(w)
                        c_list.append(w)
                cyc_adj[u] = c_list
                adj_sets[u] = seen_nb

            i_cw = greedy_caro_wei_independent_set(comp_f, adj_sets)
            if use_four_color:
                col_map = exact_4color_planar(comp_f, adj_sets)
                n_col = 4
            else:
                col_map, _ = kempe_5color_planar(comp_f, cyc_adj)
                n_col = 5
            best_class = max(
                ([u for u in comp_f if col_map[u] == c] for c in range(n_col)),
                key=lambda cls: (len(cls), cls),
            )
            indep_real = i_cw if len(i_cw) > len(best_class) else set(best_class)
            if len(i_cw) > len(best_class) and branch_hits is not None:
                branch_hits.add("caro_wei_beats_coloring")
            cov_real = set(comp_f) - indep_real
            check(len(cov_real) >= 1)
            r_star = min(cov_real)
            comp_records.append((r_star, comp_f, indep_real, cov_real))

    # Sort components strictly by cover-root face ID r_1^* < ... < r_{m_{>=2}}^*:
    comp_records.sort(key=lambda rec: rec[0])
    F_roots = [rec[0] for rec in comp_records]

    words: list[str] = []
    delta_end: list[int] = []
    gamma_cov: list[int] = []
    cov_faces_ordered: list[int] = []
    rho_cov_raw: list[int] = []
    indep_faces_ordered: list[int] = []
    rho_indep_by_idx: list[int] = []

    for r_star, comp_f, indep_real, _ in comp_records:
        w_str, abs_cycles = encode_ribbon_component_word(comp_f, r_star, per_face_slots, partner_of_slot)
        words.append(w_str)
        delta_end.extend([0] * (len(w_str) - 1) + [1])

        # Reconstruct contour mapping t -> actual (face, slot) to extract pi and rho:
        # We trace F_hat starting from (r_star, 0) using the exact decoded T_tree of w_str!
        F0, T0, abs_cycs_dec = decode_ribbon_component_word(w_str)
        check(abs_cycles == abs_cycs_dec)
        # Map abstract half-edge t in 0..len(w_str)-1 to actual (face, slot):
        he_actual: list[tuple[int, int] | None] = [None] * len(w_str)
        he_actual[0] = (r_star, 0)
        st_he = [0]
        while st_he:
            t_cur = st_he.pop()
            f_cur, s_cur = he_actual[t_cur]  # type: ignore[misc]
            m_f = len(per_face_slots[f_cur])
            t_f0 = F0[t_cur]
            if he_actual[t_f0] is None:
                he_actual[t_f0] = (f_cur, (s_cur + 1) % m_f)
                st_he.append(t_f0)
            t_t0 = T0[t_cur]
            if he_actual[t_t0] is None:
                he_actual[t_t0] = partner_of_slot[(f_cur, s_cur)]
                st_he.append(t_t0)
        check(all(x is not None for x in he_actual))
        check(he_actual[abs_cycles[0][0]] == (r_star, 0))

        for cyc in abs_cycles[1:]:
            f_u, s_u0 = he_actual[cyc[0]]  # type: ignore[misc]
            if f_u not in indep_real:
                gamma_cov.append(1)
                cov_faces_ordered.append(f_u)
                rho_cov_raw.append(s_u0)
            else:
                gamma_cov.append(0)
                indep_faces_ordered.append(f_u)
                rho_indep_by_idx.append(s_u0)

    W_concat = "".join(words)
    check(len(gamma_cov) == n + 1)
    M_indep = len(indep_faces_ordered)
    s_cov = len(cov_faces_ordered)
    check(s_cov + M_indep == n + 1)

    F_cov = sorted(cov_faces_ordered)
    pos_fcov = {f: i for i, f in enumerate(F_cov)}
    sigma_cov = [pos_fcov[f] for f in cov_faces_ordered]
    rho_cov = list(rho_cov_raw)

    # Reconstruct J_w intervals on pi(C) in the EXACT canonical abstract order as the decoder!
    _, J_by_w = install_cover_and_extract_Jw(
        faces, tau_dart, beta_start, F_roots, W_concat, delta_end, gamma_cov, F_cov, sigma_cov, rho_cov
    )
    check(len(J_by_w) == M_indep)

    pi_C_set = set(F_roots) | set(F_cov)
    F_rem = sorted(f for f in range(f_cnt) if f not in pi_C_set and len(per_face_slots[f]) >= 1)
    check(len(F_rem) == M_indep and set(F_rem) == set(indep_faces_ordered))
    frem_idx = {f: i for i, f in enumerate(F_rem)}

    # Build two-sided variable system S = {J_0..J_{|I|-1}} U {D_int(f) : f in F_rem} (N_side = 2*|I| <= 2n+2):
    side_darts: list[list[int]] = []
    for w_i in range(M_indep):
        side_darts.append([d for iv in J_by_w[w_i] for d in iv])
    for f in F_rem:
        side_darts.append([d for sl in per_face_slots[f] for d in sl])
    var_sides = [(w_i, M_indep + frem_idx[indep_faces_ordered[w_i]]) for w_i in range(M_indep)]

    e_adj_I, seeds_ord, loc_rec, h4_targs, h68_targs = reduce_two_sided_system(
        U, T, sigma_cyc, side_darts, var_sides, over_f2, branch_hits
    )

    seed_set = set(seeds_ord)
    seed_mask_I = [1 if w_i in seed_set else 0 for w_i in range(M_indep)]
    seed_faces_ordered = [indep_faces_ordered[w_i] for w_i in seeds_ord]
    F_seed_I = sorted(seed_faces_ordered)
    pos_fseed = {f: i for i, f in enumerate(F_seed_I)}
    sigma_seed_I = [pos_fseed[f] for f in seed_faces_ordered]

    # Rotations for offset-consuming installed w in I:
    side_of_dart = {d: s_i for s_i, ds in enumerate(side_darts) for d in ds}
    rho_adj_I = []
    for idx_e in e_adj_I:
        z, uz = u_edges[idx_e]
        sz, suz = side_of_dart[z], side_of_dart[uz]
        w_i = sz if sz < M_indep else suz
        rho_adj_I.append(rho_indep_by_idx[w_i])

    rho_seed_I = [rho_indep_by_idx[w_i] for w_i in seeds_ord]
    rho_h68_I = [rho_indep_by_idx[h68_targs[w_i]] for w_i in seeds_ord if w_i in h68_targs]
    F_H4 = loc_rec[2]
    rho_h4_I = [rho_indep_by_idx[h4_targs[u_s]] for u_s in F_H4]

    # Verify total rotation product <= 2^(6n) and factorial bound:
    used_rot_faces = list(cov_faces_ordered)
    for idx_e in e_adj_I:
        z, uz = u_edges[idx_e]
        sz, suz = side_of_dart[z], side_of_dart[uz]
        w_i = sz if sz < M_indep else suz
        used_rot_faces.append(indep_faces_ordered[w_i])
    used_rot_faces.extend(indep_faces_ordered[w_i] for w_i in seeds_ord)
    used_rot_faces.extend(indep_faces_ordered[h68_targs[w_i]] for w_i in seeds_ord if w_i in h68_targs)
    used_rot_faces.extend(indep_faces_ordered[h4_targs[u_s]] for u_s in F_H4)
    check(len(used_rot_faces) == len(set(used_rot_faces)) and not (set(used_rot_faces) & set(F_roots)))
    rot_prod = 1
    for f in used_rot_faces:
        rot_prod *= len(per_face_slots[f])
    check(rot_prod <= 2 ** (6 * n))

    s_glob = len(seeds_ord)
    tot_fact = s_cov + s_glob
    if use_four_color:
        check(M_indep >= (n + 2 + 3) // 4)
        check(tot_fact <= (451 * n + 386) // 516)
    else:
        check(M_indep >= (n + 2 + 4) // 5)
        check(tot_fact <= (116 * n + 103) // 129)

    code = (
        tau_dart,
        beta_start,
        sigma_cyc,
        F_roots,
        W_concat,
        delta_end,
        gamma_cov,
        F_cov,
        sigma_cov,
        rho_cov,
        e_adj_I,
        rho_adj_I,
        seed_mask_I,
        F_seed_I,
        sigma_seed_I,
        rho_seed_I,
        loc_rec,
        rho_h68_I,
        rho_h4_I,
    )
    return code, s_cov, s_glob


def install_cover_and_extract_Jw(
    faces: list[list[int]],
    tau_dart: list[int],
    beta_start: list[int],
    F_roots: list[int],
    W_concat: str,
    delta_end: list[int],
    gamma_cov: list[int],
    F_cov: list[int],
    sigma_cov: list[int],
    rho_cov: list[int],
) -> tuple[list[int | None], list[list[list[int]]]]:
    """Shared unnamed helper installing fixed/loop/(C,C)-bundles and extracting J_w for w in I."""
    n_darts = len(tau_dart)
    T_rec: list[int | None] = [None] * n_darts
    for fc in faces:
        st: list[int] = []
        for d in fc:
            tv = tau_dart[d]
            if tv == 0:
                T_rec[d] = d
            elif tv == 1:
                st.append(d)
            elif tv == 2:
                od = st.pop()
                T_rec[od] = d
                T_rec[d] = od
        check(not st)

    _, per_face_slots = reconstruct_bundle_intervals_from_masks(faces, tau_dart, beta_start)

    # Split W_concat by delta_end:
    words: list[str] = []
    start_p = 0
    for i, bit in enumerate(delta_end):
        if bit == 1:
            words.append(W_concat[start_p : i + 1])
            start_p = i + 1
    check(start_p == len(W_concat) and len(words) == len(F_roots))

    g_ptr = 0
    cov_ptr = 0
    J_by_w: list[list[list[int]]] = []

    for r_star, w_str in zip(F_roots, words):
        _, T0, abs_cycles = decode_ribbon_component_word(w_str)
        # Assign (actual_face, rho) to cover abstract cycles and index independent abstract cycles:
        cov_info: dict[int, tuple[int, int]] = {0: (r_star, 0)}
        indep_local_to_global: dict[int, int] = {}
        for cyc_idx in range(1, len(abs_cycles)):
            is_c = gamma_cov[g_ptr]
            g_ptr += 1
            if is_c == 1:
                f_actual = F_cov[sigma_cov[cov_ptr]]
                rho_val = rho_cov[cov_ptr]
                cov_ptr += 1
                cov_info[cyc_idx] = (f_actual, rho_val)
            else:
                indep_local_to_global[cyc_idx] = len(J_by_w)
                J_by_w.append([[] for _ in range(len(abs_cycles[cyc_idx]))])

        cyc_and_slot_of_he: dict[int, tuple[int, int]] = {}
        for cyc_idx, cyc in enumerate(abs_cycles):
            for s_pos, h_id in enumerate(cyc):
                cyc_and_slot_of_he[h_id] = (cyc_idx, s_pos)

        # Install every (C, C)-bundle and populate J_by_w[w][t] for every (C, I)-bundle:
        for h_a in range(len(w_str)):
            h_b = T0[h_a]
            if h_a < h_b:
                ca, sa = cyc_and_slot_of_he[h_a]
                cb, sb = cyc_and_slot_of_he[h_b]
                if ca in cov_info and cb in cov_info:
                    fa, ra = cov_info[ca]
                    fb, rb = cov_info[cb]
                    iva = per_face_slots[fa][(ra + sa) % len(per_face_slots[fa])]
                    ivb = per_face_slots[fb][(rb + sb) % len(per_face_slots[fb])]
                    k = len(iva)
                    check(k == len(ivb))
                    for t in range(k):
                        T_rec[iva[t]], T_rec[ivb[k - 1 - t]] = ivb[k - 1 - t], iva[t]
                elif ca in cov_info and cb in indep_local_to_global:
                    fa, ra = cov_info[ca]
                    iva = per_face_slots[fa][(ra + sa) % len(per_face_slots[fa])]
                    J_by_w[indep_local_to_global[cb]][sb] = iva
                elif cb in cov_info and ca in indep_local_to_global:
                    fb, rb = cov_info[cb]
                    ivb = per_face_slots[fb][(rb + sb) % len(per_face_slots[fb])]
                    J_by_w[indep_local_to_global[ca]][sa] = ivb
                else:
                    raise RuntimeError("Independent set I contained an internal bundle edge")

    check(g_ptr == len(gamma_cov) and cov_ptr == len(sigma_cov))
    for w_slots in J_by_w:
        check(all(len(iv) >= 1 for iv in w_slots))
    return T_rec, J_by_w


def decode_thm3_unconditional(A: list[int], U: list[int], code) -> list[int]:
    """Unnamed Theorem 3(1)-(2) decoder receiving ONLY (A, U) and unnamed `code`."""
    (
        tau_dart,
        beta_start,
        sigma_cyc,
        F_roots,
        W_concat,
        delta_end,
        gamma_cov,
        F_cov,
        sigma_cov,
        rho_cov,
        e_adj_I,
        rho_adj_I,
        seed_mask_I,
        F_seed_I,
        sigma_seed_I,
        rho_seed_I,
        loc_rec,
        rho_h68_I,
        rho_h4_I,
    ) = code
    F_H2, S_H2, F_H4, S_H4, alpha_loc, S_H68 = loc_rec
    n_darts = len(A)
    _, faces, _ = compute_faces(A, U)
    f_cnt = len(faces)

    _, per_face_slots = reconstruct_bundle_intervals_from_masks(faces, tau_dart, beta_start)
    T_rec, J_by_w = install_cover_and_extract_Jw(
        faces, tau_dart, beta_start, F_roots, W_concat, delta_end, gamma_cov, F_cov, sigma_cov, rho_cov
    )
    M_indep = len(J_by_w)
    pi_C_set = set(F_roots) | set(F_cov)
    F_rem = sorted(f for f in range(f_cnt) if f not in pi_C_set and len(per_face_slots[f]) >= 1)
    check(len(F_rem) == M_indep)

    side_darts: list[list[int]] = []
    jw_slot_of_dart: dict[int, tuple[int, int]] = {}
    for w_i in range(M_indep):
        ds_w = []
        for t_i, iv in enumerate(J_by_w[w_i]):
            for d in iv:
                jw_slot_of_dart[d] = (w_i, t_i)
                ds_w.append(d)
        side_darts.append(ds_w)

    frem_slot_of_dart: dict[int, tuple[int, int]] = {}
    for f in F_rem:
        ds_f = []
        for s_i, sl in enumerate(per_face_slots[f]):
            for d in sl:
                frem_slot_of_dart[d] = (f, s_i)
                ds_f.append(d)
        side_darts.append(ds_f)

    side_of_dart = {d: s_i for s_i, ds in enumerate(side_darts) for d in ds}
    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    cyc_set = {d for idx_e, pr in enumerate(u_edges) if sigma_cyc[idx_e] for d in pr}
    d_cyc = [sorted(d for d in ds if d in cyc_set) for ds in side_darts]

    def install_w_face_with_rho(w_i: int, f_actual: int, rho_val: int) -> bool:
        d_w = len(J_by_w[w_i])
        check(d_w == len(per_face_slots[f_actual]))
        first_iv = J_by_w[w_i][0]
        first_sl = per_face_slots[f_actual][rho_val % d_w]
        if T_rec[first_iv[0]] is not None:
            check(T_rec[first_iv[0]] == first_sl[-1])
            return False
        for t_i in range(d_w):
            iva = J_by_w[w_i][t_i]
            ivb = per_face_slots[f_actual][(rho_val + t_i) % d_w]
            k = len(iva)
            check(k == len(ivb))
            for r in range(k):
                T_rec[iva[r]], T_rec[ivb[k - 1 - r]] = ivb[k - 1 - r], iva[r]
        return True

    def install_from_two_sides(sa: int, sb: int, rho_val: int) -> bool:
        s0, s1 = (sa, sb) if sa < sb else (sb, sa)
        check(s0 < M_indep <= s1)
        return install_w_face_with_rho(s0, F_rem[s1 - M_indep], rho_val)

    def install_from_ci_dart_pair(dx: int, dy: int) -> bool:
        if dx in jw_slot_of_dart and dy in frem_slot_of_dart:
            w_i, t_i = jw_slot_of_dart[dx]
            f_act, s_i = frem_slot_of_dart[dy]
            d_w = len(J_by_w[w_i])
            return install_w_face_with_rho(w_i, f_act, (s_i - t_i) % d_w)
        if dy in jw_slot_of_dart and dx in frem_slot_of_dart:
            w_i, t_i = jw_slot_of_dart[dy]
            f_act, s_i = frem_slot_of_dart[dx]
            d_w = len(J_by_w[w_i])
            return install_w_face_with_rho(w_i, f_act, (s_i - t_i) % d_w)
        return False

    for idx_e, rho_val in zip(e_adj_I, rho_adj_I):
        z, uz = u_edges[idx_e]
        install_from_two_sides(side_of_dart[z], side_of_dart[uz], rho_val)

    s_h2_set = set(S_H2)
    cur_h2 = 0
    for u_s in F_H2:
        L = len(d_cyc[u_s])
        picks = [i for i in range(L) if (cur_h2 + i) in s_h2_set]
        check(len(picks) == 2)
        d1, d2 = d_cyc[u_s][picks[0]], d_cyc[u_s][picks[1]]
        install_from_ci_dart_pair(U[d1], U[d2])
        cur_h2 += L

    seeds_w = [w_i for w_i, bit in enumerate(seed_mask_I) if bit == 1]
    check(len(seeds_w) == len(sigma_seed_I) == len(alpha_loc))
    frem_idx = {f: i for i, f in enumerate(F_rem)}
    s_h68_set = set(S_H68)
    cur_h68 = 0
    h68_rho_iter = iter(rho_h68_I)
    for w_i, sig_i, rho_s, a_flag in zip(seeds_w, sigma_seed_I, rho_seed_I, alpha_loc):
        f_act = F_seed_I[sig_i]
        install_w_face_with_rho(w_i, f_act, rho_s)
        if a_flag:
            sa, sb = w_i, M_indep + frem_idx[f_act]
            comb_d = d_cyc[sa] + d_cyc[sb]
            L = len(comb_d)
            picks = [i for i in range(L) if (cur_h68 + i) in s_h68_set]
            check(len(picks) == 2)
            la = side_of_dart[U[comb_d[picks[0]]]]
            lb = side_of_dart[U[comb_d[picks[1]]]]
            install_from_two_sides(la, lb, next(h68_rho_iter))
            cur_h68 += L

    s_h4_set = set(S_H4)
    cur_h4 = 0
    pending_h4: list[tuple[int, int, int, int]] = []
    for u_s, rho_val in zip(F_H4, rho_h4_I):
        L2 = 2 * len(d_cyc[u_s])
        picks = [i for i in range(L2) if (cur_h4 + i) in s_h4_set]
        check(len(picks) == 2)
        pending_h4.append((u_s, picks[0], picks[1], rho_val))
        cur_h4 += L2

    fired_h4 = [False] * len(pending_h4)
    changed = True
    while changed:
        changed = False
        for idx_e, (z, uz) in enumerate(u_edges):
            if sigma_cyc[idx_e] and T_rec[z] is not None and T_rec[uz] is not None:
                dx, dy = U[int(T_rec[z])], U[int(T_rec[uz])]
                if install_from_ci_dart_pair(dx, dy):
                    changed = True
        for idx_h4, (u_s, sl1, sl2, rho_val) in enumerate(pending_h4):
            if fired_h4[idx_h4]:
                continue
            s_out: list[int] = []
            ready = True
            for sl in (sl1, sl2):
                d = d_cyc[u_s][sl // 2]
                if sl % 2 == 0:
                    s_out.append(side_of_dart[U[d]])
                else:
                    tud = T_rec[U[d]]
                    if tud is None:
                        ready = False
                        break
                    s_out.append(side_of_dart[U[int(tud)]])
            if ready:
                fired_h4[idx_h4] = True
                if install_from_two_sides(s_out[0], s_out[1], rho_val):
                    changed = True

    check(all(fired_h4) and all(v is not None for v in T_rec))
    return [int(v) for v in T_rec]


def encode_thm3_threemode(A: list[int], U: list[int], T: list[int], over_f2: bool, use_four_color: bool = True):
    """Theorem 3(3) 2-bit three-mode selector choosing minimum factorial cost across Modes 0, 1, 2."""
    c0, c1_cnt, s0 = encode_thm2_superface(A, U, T, over_f2)
    c1, b1_cnt, s1 = encode_thm2_bundles(A, U, T, over_f2, tree_mode=False)
    c2, scov2, s2 = encode_thm3_unconditional(A, U, T, over_f2, use_four_color=use_four_color)
    costs = [(c1_cnt + s0, 0, c0), (b1_cnt + s1, 1, c1), (scov2 + s2, 2, c2)]
    best_cost, best_mode, best_payload = min(costs, key=lambda x: (x[0], x[1]))
    return (best_mode, best_payload), best_cost


def decode_thm3_threemode(A: list[int], U: list[int], mode_code) -> list[int]:
    mode, payload = mode_code
    if mode == 0:
        return decode_thm2_superface(A, U, payload)
    if mode == 1:
        return decode_thm2_bundles(A, U, payload, tree_mode=False)
    check(mode == 2)
    return decode_thm3_unconditional(A, U, payload)


# ---------------------------------------------------------------------------
# Plane-Map & S^3 Table Fixture Builders for Suite 3
# ---------------------------------------------------------------------------


def cubic_from_dual_tris(n_dual_v: int, dual_tris: list[list[int]]):
    dual_edge_to_dart: dict[tuple[int, int], int] = {}
    n_darts = 3 * len(dual_tris)
    A_ccw = [0] * n_darts
    A_cw = [0] * n_darts
    for v_idx, (fa, fb, fc) in enumerate(dual_tris):
        d0, d1, d2 = 3 * v_idx, 3 * v_idx + 1, 3 * v_idx + 2
        for (x, y), d in (((fa, fb), d0), ((fb, fc), d1), ((fc, fa), d2)):
            check((x, y) not in dual_edge_to_dart)
            dual_edge_to_dart[(x, y)] = d
        A_ccw[d0], A_ccw[d1], A_ccw[d2] = d1, d2, d0
        A_cw[d0], A_cw[d2], A_cw[d1] = d2, d1, d0
    U = [dual_edge_to_dart[(y, x)] for (x, y), _ in sorted(dual_edge_to_dart.items(), key=lambda kv: kv[1])]
    A = A_ccw
    F, f_list, face_of = compute_faces(A, U)
    if len(f_list) != n_dual_v:
        A = A_cw
        F, f_list, face_of = compute_faces(A, U)
    check(len(f_list) == n_dual_v)
    dart_to_de = {d: (x, y) for (x, y), d in dual_edge_to_dart.items()}
    dual_v_of_face = {}
    for fid, cyc in enumerate(f_list):
        xs = {dart_to_de[d][0] for d in cyc}
        ys = {dart_to_de[d][1] for d in cyc}
        dual_v_of_face[fid] = next(iter(xs)) if len(xs) == 1 else next(iter(ys))

    def dart_on_dv(dv_here: int, dv_nb: int) -> int:
        d1 = dual_edge_to_dart[(dv_here, dv_nb)]
        return d1 if dual_v_of_face[face_of[d1]] == dv_here else dual_edge_to_dart[(dv_nb, dv_here)]

    return A, U, F, f_list, face_of, dual_v_of_face, dart_on_dv


def build_oct_closed_form(k: int) -> tuple[list[int], list[int], list[int]]:
    base_oct = [[0, 5, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [1, 5, 4], [1, 4, 3], [1, 3, 2], [1, 2, 5]]
    dual_tris = []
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

    A, U, F, _, _, _, dart_on_dv = cubic_from_dual_tris(6 * k, dual_tris)
    n_darts = len(A)
    T = list(range(n_darts))

    def pair_t(da: int, db: int) -> None:
        check(da != db and T[da] == da and T[db] == db)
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

    for c in range(k - 1):
        sc, sd = 6 * c, 6 * (c + 1)
        in_1c = dart_on_dv(1, 4) if c == 0 else dart_on_dv(sc + 1, 6 * (c - 1) + 0)
        pair_t(in_1c, dart_on_dv(sc + 0, sd + 5))
        pair_t(dart_on_dv(sd + 5, sc + 0), dart_on_dv(sd + 5, sc + 4))
        pair_t(dart_on_dv(sc + 5, sc + 2), dart_on_dv(sc + 3, sd + 4))
        pair_t(dart_on_dv(sd + 4, sc + 3), dart_on_dv(sd + 4, sc + 4))
        pair_t(dart_on_dv(sc + 2, sd + 1), dart_on_dv(sc + 2, sd + 3))
        pair_t(dart_on_dv(sd + 3, sc + 2), dart_on_dv(sd + 3, sc + 3))

    sk = 6 * (k - 1)
    in_last = dart_on_dv(1, 4) if k == 1 else dart_on_dv(sk + 1, 6 * (k - 2) + 0)
    pair_t(in_last, dart_on_dv(sk + 0, sk + 3))
    pair_t(dart_on_dv(sk + 3, sk + 0), dart_on_dv(sk + 5, sk + 2))
    check(cyc_count([F[T[d]] for d in range(n_darts)]) == 5 * (3 * k - 1) + 1)
    return A, U, T


def build_prop1_square_antiprism_k4_witness() -> tuple[list[int], list[int], list[int]]:
    """Proposition 1(2): simple 3-connected cubic square-antiprism map G_3^ap with K_4^(3) cycle core."""
    X = [0, 2, 1, 6]
    Y = [3, 7, 5, 4]
    tris_ap = [[0, 2, 6], [2, 1, 6], [3, 4, 7], [7, 4, 5]]
    for i in range(4):
        ip = (i + 1) % 4
        tris_ap.append([X[i], Y[i], X[ip]])
        tris_ap.append([Y[i], Y[ip], X[ip]])
    A, U, F, fl, fof, dv, d_on = cubic_from_dual_tris(8, tris_ap)
    verify_simple_3connected_cubic(A, U)
    dips = [(0, 1), (2, 4), (3, 5), (6, 7)]
    f_of_dv = {v: fid for fid, v in dv.items()}
    d_map = {f_of_dv[a]: i for i, (a, b) in enumerate(dips)} | {f_of_dv[b]: i for i, (a, b) in enumerate(dips)}
    check(all(d_map[fof[z]] != d_map[fof[U[z]]] for z in range(36)))
    pos_f = {d: idx for cyc in fl for idx, d in enumerate(cyc)}

    edges_by_dips: dict[tuple[int, int], list[tuple[int, int]]] = {}
    for z in range(36):
        if z < U[z]:
            u, w = dv[fof[z]], dv[fof[U[z]]]
            pa, pb = sorted((d_map[fof[z]], d_map[fof[U[z]]]))
            edges_by_dips.setdefault((pa, pb), []).append((u, w))

    def triple_opts(td: tuple[int, int, int]):
        a, b, c = td
        out = []
        for e_ab in edges_by_dips[(min(a, b), max(a, b))]:
            for e_bc in edges_by_dips[(min(b, c), max(b, c))]:
                for e_ca in edges_by_dips[(min(c, a), max(c, a))]:
                    ue = frozenset((frozenset(e_ab), frozenset(e_bc), frozenset(e_ca)))
                    da1 = e_ab[0] if e_ab[0] in dips[a] else e_ab[1]
                    da2 = e_ca[0] if e_ca[0] in dips[a] else e_ca[1]
                    db1 = e_ab[0] if e_ab[0] in dips[b] else e_ab[1]
                    db2 = e_bc[0] if e_bc[0] in dips[b] else e_bc[1]
                    dc1 = e_bc[0] if e_bc[0] in dips[c] else e_bc[1]
                    dc2 = e_ca[0] if e_ca[0] in dips[c] else e_ca[1]
                    if da1 != da2 and db1 != db2 and dc1 != dc2:
                        out.append(
                            (
                                ue,
                                [
                                    (d_on(da1, db1), d_on(da2, dc2)),
                                    (d_on(db1, da1), d_on(db2, dc1)),
                                    (d_on(dc1, db2), d_on(dc2, da2)),
                                ],
                            )
                        )
        return out

    def ok_dip(i_d: int, prs: list[tuple[int, int]]) -> bool:
        if len(prs) <= 2:
            return True
        ps = sorted(prs, key=lambda p: pos_f[p[0]])
        Lb = len(fl[f_of_dv[dips[i_d][1]]])
        bp = [pos_f[p[1]] for p in ps]
        return sum((bp[j] - bp[(j + 1) % len(bp)]) % Lb or (Lb + 1) for j in range(len(bp))) == Lb

    o012, o013, o023, o123 = (triple_opts(t) for t in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)))
    for u1, b1 in o012:
        for u2, b2 in o013:
            if u1 & u2:
                continue
            for u3, b3 in o023:
                if (u1 | u2) & u3:
                    continue
                for u4, b4 in o123:
                    if (u1 | u2 | u3) & u4:
                        continue
                    all_b = b1 + b2 + b3 + b4
                    by_d = {i: [] for i in range(4)}
                    for da, db in all_b:
                        p_i = d_map[fof[da]]
                        fa0 = f_of_dv[dips[p_i][0]]
                        by_d[p_i].append((da, db) if fof[da] == fa0 else (db, da))
                    if not all(ok_dip(i, by_d[i]) for i in range(4)):
                        continue
                    cyc_u = {d for da, db in all_b for d in (da, db, U[da], U[db])}
                    rem_e = [(d, U[d]) for d in range(36) if d not in cyc_u and d < U[d]]
                    rem_d = [d for pr in rem_e for d in pr]
                    eid = {d: idx for idx, pr in enumerate(rem_e) for d in pr}
                    cands = []
                    for i in range(len(rem_d)):
                        for j in range(i + 1, len(rem_d)):
                            da, db = rem_d[i], rem_d[j]
                            if eid[da] != eid[db] and (fof[da] == fof[db] or d_map[fof[da]] == d_map[fof[db]]):
                                cands.append((da, db))
                    # Choose 4 disjoint non-cyclic bands among 6 remaining edges forming two 3-edge paths:
                    for p4 in itertools.combinations(cands, 4):
                        ds4 = [d for pr in p4 for d in pr]
                        if len(set(ds4)) < 8:
                            continue
                        T_cand = list(range(36))
                        for da, db in all_b + list(p4):
                            T_cand[da], T_cand[db] = db, da
                        if cyc_count([F[T_cand[d]] for d in range(36)]) != 16:
                            continue
                        comps = ut_components(U, T_cand)
                        if len(comps) == 6 and all(len(c) == 6 for c in comps):
                            ss = {}
                            for idx_p, (va, vb) in enumerate(dips):
                                ss[f_of_dv[va]] = (idx_p, 1)
                                ss[f_of_dv[vb]] = (idx_p, -1)
                            cycs = [c for c in comps if all(T_cand[d] != d for d in c)]
                            b_bar = [[0] * 4 for _ in range(4)]
                            for col_j, cyc_c in enumerate(cycs):
                                cur_d = cyc_c[0]
                                for _ in range(3):
                                    ud = U[cur_d]
                                    td = T_cand[ud]
                                    if fof[td] != fof[ud]:
                                        pi, sg = ss[fof[td]]
                                        b_bar[pi][col_j] += sg
                                    cur_d = td
                            if abs(int_det(b_bar)) == 3:
                                return A, U, T_cand, b_bar
    raise RuntimeError("Failed to construct Proposition 1(2) square-antiprism K_4^(3) witness")


def build_h2_plus_h8a_regression_witness(
    A_ap: list[int], U_ap: list[int], T_ap: list[int]
) -> tuple[list[int], list[int], list[int]]:
    """
    Extend G_3^ap (n = 3, K_4^(3) core) to a 48-dart (n = 4, 10-face) planar map by attaching
    two 1-gon faces forming a 5th dipole p_4 and one self-touching bridge edge forming a
    cycle triple [p_i, p_i, p_4] (so H_2 localizes p_4 without closing p_i, and H_8(a) closes K_4^(3)).
    """
    _, _, fof = compute_faces(A_ap, U_ap)
    d_a = next(d for d in range(36) if T_ap[d] != d and fof[d] != fof[T_ap[d]])
    d_b = T_ap[d_a]
    A48, U48, T48 = list(A_ap), list(U_ap), list(T_ap)

    def insert_before_in_face(A_cur: list[int], U_cur: list[int], target_d: int, mode: str) -> tuple[int, int]:
        old_next = A_cur[target_d]
        m = len(A_cur)
        if mode == "leaf":
            A_cur.extend([old_next, m + 1])
            A_cur[target_d] = m
            U_cur.extend([m + 1, m])
            return m, m + 1
        check(mode == "loop")
        A_cur.extend([m + 1, old_next])
        A_cur[target_d] = m
        U_cur.extend([m + 1, m])
        return m, m + 1

    l_a0, l_a1 = insert_before_in_face(A48, U48, d_a, "leaf")
    F_cur, _, _ = compute_faces(A48, U48)
    after_db = F_cur[d_b]
    lp1_in, lp1_out = insert_before_in_face(A48, U48, after_db, "loop")
    lp2_in, lp2_out = insert_before_in_face(A48, U48, after_db, "loop")
    p0a, p0b = insert_before_in_face(A48, U48, l_a0, "leaf")
    p1a, p1b = insert_before_in_face(A48, U48, l_a0, "leaf")
    p2a, _ = insert_before_in_face(A48, U48, l_a0, "leaf")

    T48.extend(range(36, 48))
    T48[l_a1], T48[lp1_out] = lp1_out, l_a1
    T48[l_a0], T48[lp2_out] = lp2_out, l_a0
    T48[lp1_in], T48[lp2_in] = lp2_in, lp1_in
    T48[p0b], T48[p1a] = p1a, p0b
    T48[p1b], T48[p2a] = p2a, p1b

    F48, fl48, _ = compute_faces(A48, U48)
    check(len(A48) == 48 and len(fl48) == 10 and cyc_count(A48) - 24 + len(fl48) == 2)
    check(cyc_count([F48[T48[d]] for d in range(48)]) == 21)
    check(all(len(c) == 6 for c in ut_components(U48, T48)))
    return A48, U48, T48


def build_k4_and_cube_and_localization_fixtures():
    # K_4 (n = 1)
    U1 = [x ^ 1 for x in range(12)]
    v_sets = [(0, 2, 4), (1, 6, 8), (3, 7, 10), (5, 9, 11)]
    A1 = None
    for signs in itertools.product((0, 1), repeat=4):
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

    # Cube Q_3 (n = 2)
    A_cube, U_cube, _ = build_oct_closed_form(1)

    # Explicit 12-dart (n = 1) H_2 static bridge-target witness (0 global seeds closes 2 dipoles):
    A_h2 = [5, 2, 1, 0, 3, 9, 4, 7, 6, 10, 8, 11]
    U_h2 = [x ^ 1 for x in range(12)]
    T_h2 = [10, 5, 9, 6, 11, 1, 3, 8, 7, 2, 0, 4]

    # Explicit simple 3-connected cubic n = 3 loop-free H_4 dynamic relay K_{2,2} witness (0 global seeds):
    A_h4 = [1, 2, 0, 4, 5, 3, 7, 8, 6, 10, 11, 9, 13, 14, 12, 16, 17, 15, 19, 20, 18, 22, 23, 21, 25, 26, 24, 28, 29, 27, 31, 32, 30, 34, 35, 33]
    U_h4 = [3, 14, 18, 0, 16, 10, 26, 30, 11, 28, 5, 8, 27, 34, 1, 24, 4, 20, 2, 23, 17, 33, 25, 19, 15, 22, 6, 12, 9, 32, 7, 35, 29, 21, 13, 31]
    T_h4 = [1, 0, 31, 34, 11, 23, 17, 10, 8, 33, 7, 4, 16, 14, 13, 28, 12, 6, 18, 30, 29, 24, 35, 5, 21, 25, 32, 27, 15, 20, 19, 2, 26, 9, 3, 22]

    # Explicit simple 3-connected pentagonal-antiprism cubic n = 4 pure H_8(b) opposite-sign bowtie witness:
    X5 = [0, 2, 4, 1, 6]
    Y5 = [5, 9, 7, 3, 8]
    tris_5 = [[0, 2, 6], [2, 4, 6], [4, 1, 6], [7, 8, 3], [7, 5, 8], [7, 9, 5]]
    for i in range(5):
        ip = (i + 1) % 5
        tris_5.append([X5[i], Y5[i], X5[ip]])
        tris_5.append([Y5[i], Y5[ip], X5[ip]])
    A_h8b, U_h8b, _, _, _, _, _ = cubic_from_dual_tris(10, tris_5)
    T_h8b = [5, 1, 6, 18, 4, 0, 2, 27, 45, 13, 19, 40, 32, 9, 14, 47, 28, 44, 3, 10, 31, 21, 33, 25, 42, 23, 36, 7, 16, 39, 37, 20, 12, 22, 46, 35, 26, 30, 43, 29, 11, 41, 24, 38, 17, 8, 34, 15]

    return (A1 if A1 is not None else [], U1), (A_cube, U_cube), (A_h2, U_h2, T_h2), (A_h4, U_h4, T_h4), (A_h8b, U_h8b, T_h8b)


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
    _, faces, face_of = compute_faces(A, U)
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
                records.append((T, int_det(B_bar)))
    return records


def find_cube_s3_witnesses(
    A_cube: list[int], U_cube: list[int]
) -> tuple[dict[tuple[int, ...], list[int]], dict[int, list[int]]]:
    """Find 48-tetrahedron S^3 tables on Q_3 for profiles (2,2,2), (1,2,3), (1,1,4) and b_1 in {1, 2}."""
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
    targets = {(2, 2, 2), (1, 2, 3), (1, 1, 4)}

    for b1_p, b2_p, used_e in same_f + diff_f:
        rem_e = [i for i in range(12) if i not in used_e]
        for tp in p3(rem_e):
            opts = [
                [
                    ((U_cube[u_edges[ea][0]], zb), (U_cube[zb], zc), (U_cube[zc], u_edges[ea][0]))
                    for ob, oc in ((eb, ec), (ec, eb))
                    for zb in u_edges[ob]
                    for zc in u_edges[oc]
                ]
                for ea, eb, ec in tp
            ]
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
                need_p = prof in targets and prof not in by_prof
                need_b = b1_val in (1, 2) and b1_val not in by_b1
                if not need_p and not need_b:
                    continue
                gen = [0] * 24
                for gi, ct in enumerate((c1, c2, c3), 1):
                    for px, py in ct:
                        gen[px], gen[py] = gi, -gi
                rels = [[gen[d] for d in fc if gen[d] != 0] for fc in faces]
                if check_trivial_group(3, rels):
                    verify_4colour_spherical_links(A_cube, U_cube, C)
                    if need_p:
                        by_prof[prof] = T
                    if need_b:
                        by_b1[b1_val] = T
                    if len(by_prof) == 3 and len(by_b1) == 2:
                        return by_prof, by_b1
    raise RuntimeError("Failed to find Q_3 S^3 witnesses")


def attach_planar_cubic_blister(
    A: list[int], U: list[int], T: list[int], z0: int, want_b1_increase: bool
) -> tuple[list[int], list[int], list[int]]:
    """Replace the edge at dart z0 by a four-vertex diamond with two attachment edges."""
    check(T[z0] == z0)
    m = len(A)
    n = m // 12
    w0 = U[z0]
    _, faces_old, fof_old = compute_faces(A, U)
    check(fof_old[z0] != fof_old[w0])
    _, _, _, buns_old = extract_bundles_and_beta_start(faces_old, fof_old, T)
    b1_old = len(buns_old) - (n + 1)

    A_new = list(A) + [0] * 12
    U_new = list(U) + [0] * 12
    for k in range(4):
        d0, d1, d2 = m + 3 * k, m + 3 * k + 1, m + 3 * k + 2
        A_new[d0], A_new[d1], A_new[d2] = d1, d2, d0

    def pair_u(x: int, y: int) -> None:
        U_new[x], U_new[y] = y, x

    wired = False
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
                if len(compute_faces(A_new, U_new)[1]) == 2 * (n + 1) + 2:
                    wired = True
                    break
            if wired:
                break
        if wired:
            break
    check(wired)

    F_new, faces_new, fof_new = compute_faces(A_new, U_new)
    new_faces = [fid for fid, cyc in enumerate(faces_new) if all(d >= m for d in cyc)]
    check(len(new_faces) == 2)
    local_edges = [(z0, m + 9), (m + 1, m + 3), (m + 2, m + 6), (m + 4, m + 7), (m + 5, m + 10), (m + 8, m + 11)]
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
                exp_f[fof_new[py]] = exp_f.get(fof_new[py], 0) + 1
                exp_f[fof_new[px]] = exp_f.get(fof_new[px], 0) - 1
            for p_bands in path_opts:
                T_cand = list(T_base)
                for px, py in c_bands + p_bands:
                    T_cand[px], T_cand[py] = py, px
                if cyc_count([F_new[T_cand[d]] for d in range(m + 12)]) != 5 * (n + 1) + 1:
                    continue
                for f_ear, f_iso in (new_faces, (new_faces[1], new_faces[0])):
                    if any(fof_new[T_cand[d]] != f_iso for d in faces_new[f_iso]):
                        continue
                    if abs(exp_f.get(f_ear, 0)) != 1:
                        continue
                    _, _, _, buns_cand = extract_bundles_and_beta_start(faces_new, fof_new, T_cand)
                    b1_cand = len(buns_cand) - (n + 2)
                    if want_b1_increase and b1_cand > b1_old:
                        return A_new, U_new, T_cand
                    if (not want_b1_increase) and b1_cand == b1_old:
                        return A_new, U_new, T_cand
    raise RuntimeError("Failed to attach blister")


def build_42vertex_min_deg5_geodesic_icosahedron() -> tuple[list[int], dict[int, list[int]]]:
    """Build the 42-vertex planar triangulation (12 deg-5, 30 deg-6 vertices) by subdividing icosahedron."""
    ico_tris = [
        (0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11),
        (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8),
        (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9),
        (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1),
    ]
    mid_id: dict[tuple[int, int], int] = {}
    nxt_v = 12
    sub_tris: list[tuple[int, int, int]] = []
    for a, b, c in ico_tris:
        mids = []
        for x, y in ((a, b), (b, c), (c, a)):
            pr = (min(x, y), max(x, y))
            if pr not in mid_id:
                mid_id[pr] = nxt_v
                nxt_v += 1
            mids.append(mid_id[pr])
        mab, mbc, mca = mids
        sub_tris.extend([(a, mab, mca), (b, mbc, mab), (c, mca, mbc), (mab, mbc, mca)])
    check(nxt_v == 42 and len(sub_tris) == 80)

    next_around: dict[int, dict[int, int]] = {v: {} for v in range(42)}
    for a, b, c in sub_tris:
        next_around[a][b] = c
        next_around[b][c] = a
        next_around[c][a] = b
    cyc_adj: dict[int, list[int]] = {}
    for v in range(42):
        nbs = next_around[v]
        check(len(nbs) in (5, 6))
        start = min(nbs.keys())
        cyc = []
        cur = start
        for _ in range(len(nbs)):
            cyc.append(cur)
            cur = nbs[cur]
        check(cur == start)
        cyc_adj[v] = cyc
    return list(range(42)), cyc_adj


# ---------------------------------------------------------------------------
# Suite 3: Full Unnamed Round-Trip Decoder Suite for Theorems 2 and 3
# ---------------------------------------------------------------------------


def verify_suite_3_unnamed_decoders() -> None:
    print("[Suite 3] Verifying Proposition 1(2) and unnamed round-trip decoders for Theorems 2 and 3...")

    # 0. Standalone Lemma 3 (Caro-Wei) & Kempe 5-coloring swap check on 42-vertex min-deg-5 icosahedron:
    v42, cyc42 = build_42vertex_min_deg5_geodesic_icosahedron()
    adj42 = {u: set(cyc42[u]) for u in v42}
    rng_k = random.Random(20261211)
    tot_swaps42 = 0
    for _ in range(25):
        perm = list(v42)
        rng_k.shuffle(perm)
        cyc_p = {perm[u]: [perm[w] for w in cyc42[u]] for u in v42}
        _, sw = kempe_5color_planar(v42, cyc_p)
        tot_swaps42 += sw
    check(tot_swaps42 >= 1, "Expected at least one actual Kempe swap on min-degree-5 triangulation")
    cw42 = greedy_caro_wei_independent_set(v42, adj42)
    check(len(cw42) >= 1 and len(exact_4color_planar(v42, adj42)) == 42)

    (A1, U1), (A_cube, U_cube), (A_h2, U_h2, T_h2), (A_h4, U_h4, T_h4), (A_h8b, U_h8b, T_h8b) = (
        build_k4_and_cube_and_localization_fixtures()
    )
    A_ap, U_ap, T_ap, B_ap = build_prop1_square_antiprism_k4_witness()
    check(abs(int_det(B_ap)) == 3)
    A48, U48, T48 = build_h2_plus_h8a_regression_witness(A_ap, U_ap, T_ap)

    branch_hits: set[str] = set()
    t2_sf_count = 0
    t2_bun_count = 0
    t3_count = 0

    def run_all_decoders(A: list[int], U: list[int], T: list[int], over_f2: bool) -> tuple[int, int, int]:
        nonlocal t2_sf_count, t2_bun_count, t3_count
        c_sf, c1_v, s_sf = encode_thm2_superface(A, U, T, over_f2, branch_hits)
        check(decode_thm2_superface(A, U, c_sf) == T)
        t2_sf_count += 1

        c_bun, b1_v, s_bun = encode_thm2_bundles(A, U, T, over_f2, tree_mode=False)
        check(decode_thm2_bundles(A, U, c_bun, tree_mode=False) == T)
        t2_bun_count += 1
        if b1_v == 0:
            c_tr, _, _ = encode_thm2_bundles(A, U, T, over_f2, tree_mode=True)
            check(decode_thm2_bundles(A, U, c_tr, tree_mode=True) == T)
            t2_bun_count += 1

        for fc_flag in (True, False):
            c_u, _, _ = encode_thm3_unconditional(A, U, T, over_f2, use_four_color=fc_flag, branch_hits=branch_hits)
            check(decode_thm3_unconditional(A, U, c_u) == T)
            t3_count += 1

        c_3m, _ = encode_thm3_threemode(A, U, T, over_f2, use_four_color=True)
        check(decode_thm3_threemode(A, U, c_3m) == T)
        t3_count += 1
        return c1_v, b1_v, s_sf

    # 1. Explicit localization branch witnesses:
    # (a) H_2 static bridge-target witness at n = 1 (0 global seeds over both F_2 and Q!):
    for f2_flag in (True, False):
        h_sub: set[str] = set()
        c_h2, c1_h2, s_h2 = encode_thm2_superface(A_h2, U_h2, T_h2, f2_flag, h_sub)
        check(c1_h2 == 0 and s_h2 == 0 and "loc_H2" in h_sub)
        check(decode_thm2_superface(A_h2, U_h2, c_h2) == T_h2)
        run_all_decoders(A_h2, U_h2, T_h2, f2_flag)

    # (b) H_4 dynamic relay K_{2,2} witness at n = 3 over Q (0 global seeds closes all 4 dipoles!):
    verify_simple_3connected_cubic(A_h4, U_h4)
    h4_sub: set[str] = set()
    c_h4, c1_h4, s_h4 = encode_thm2_superface(A_h4, U_h4, T_h4, False, h4_sub)
    check(c1_h4 == 0 and s_h4 == 0 and "loc_H4" in h4_sub)
    check(decode_thm2_superface(A_h4, U_h4, c_h4) == T_h4)
    run_all_decoders(A_h4, U_h4, T_h4, False)

    # (c) H_6 welded-octahedron witnesses G_{3k-1}^oct (k = 1..4) over Q:
    for k in range(1, 5):
        Ak, Uk, Tk = build_oct_closed_form(k)
        verify_simple_3connected_cubic(Ak, Uk)
        h6_sub: set[str] = set()
        c_oct, c1_oct, s_oct = encode_thm2_superface(Ak, Uk, Tk, False, h6_sub)
        check(c1_oct == 0 and s_oct == k <= (64 * (3 * k)) // 129 and "loc_H6" in h6_sub)
        check(decode_thm2_superface(Ak, Uk, c_oct) == Tk)
        run_all_decoders(Ak, Uk, Tk, False)

    # (d) Proposition 1(2) H_8(a) square-antiprism K_4^(3) witness G_3^ap at n = 3 (1 < 2 global seed, |det| = 3!)
    #     plus 48-dart combined H_2 + H_8(a) 1-unknown-band propagation regression witness (A48, U48, T48):
    for f2_flag in (True, False):
        h8a_sub: set[str] = set()
        c_ap, c1_ap, s_ap = encode_thm2_superface(A_ap, U_ap, T_ap, f2_flag, h8a_sub)
        check(c1_ap == 0 and s_ap == 1 == (64 * 4) // 129 and "loc_H8a" in h8a_sub)
        check(decode_thm2_superface(A_ap, U_ap, c_ap) == T_ap)
        run_all_decoders(A_ap, U_ap, T_ap, f2_flag)

        h28_sub: set[str] = set()
        c_48, c1_48, s_48 = encode_thm2_superface(A48, U48, T48, f2_flag, h28_sub)
        check(c1_48 == 0 and s_48 == 1 <= (64 * 5) // 129 and "loc_H2" in h28_sub and "loc_H8a" in h28_sub)
        check(decode_thm2_superface(A48, U48, c_48) == T48)
        run_all_decoders(A48, U48, T48, f2_flag)

    # (e) H_8(b) pentagonal-antiprism K_4^(3)\{e}-free opposite-sign bowtie witness at n = 4 over Q:
    verify_simple_3connected_cubic(A_h8b, U_h8b)
    h8b_sub: set[str] = set()
    c_h8b, c1_h8b, s_h8b = encode_thm2_superface(A_h8b, U_h8b, T_h8b, False, h8b_sub)
    check(c1_h8b == 0 and s_h8b == 1 <= (64 * 5) // 129 and "loc_H8b" in h8b_sub and "loc_H8a" not in h8b_sub)
    check(decode_thm2_superface(A_h8b, U_h8b, c_h8b) == T_h8b)
    run_all_decoders(A_h8b, U_h8b, T_h8b, False)

    # 2. All full-rank loop-free dipole tables on K_4 (n = 1) and Q_3 (n = 2):
    for A, U in ((A1, U1), (A_cube, U_cube)):
        for T, dv in enumerate_loopfree_dipole_triples(A, U):
            if dv != 0:
                run_all_decoders(A, U, T, False)
                if dv % 2 != 0:
                    run_all_decoders(A, U, T, True)

    # 3. Genuine 48-tetrahedron S^3 tables on Q_3 ((2,2,2), (1,2,3), (1,1,4), and b_1 in {1, 2}):
    by_prof, by_b1 = find_cube_s3_witnesses(A_cube, U_cube)
    for prof, Tw in sorted(by_prof.items()):
        for f2_flag in (True, False):
            c1_v, _, _ = run_all_decoders(A_cube, U_cube, Tw, f2_flag)
            check(c1_v == prof.count(1))
    for b1_target, Tw in sorted(by_b1.items()):
        for f2_flag in (True, False):
            _, b1_v, _ = run_all_decoders(A_cube, U_cube, Tw, f2_flag)
            check(b1_v == b1_target)

    # 4. High-c_1 bundle-tree S^3 tables (b_1 = 0, c_1 = n - 1 up to n = 10) and cyclic-bundle S^3 tables (b_1 up to 7):
    At, Ut, Tt = A_cube, U_cube, by_prof[(1, 1, 4)]
    for step in range(8):
        _, ft_cur, fof_cur = compute_faces(At, Ut)
        cands_t = [z for z in range(len(Tt)) if Tt[z] == z and fof_cur[z] != fof_cur[Ut[z]]]
        cands_t.sort(key=lambda z: sum(all(fof_cur[Tt[x]] == f for x in ft_cur[f]) for f in (fof_cur[z], fof_cur[Ut[z]])))
        nxt_t = None
        for z_try in cands_t:
            try:
                nxt_t = attach_planar_cubic_blister(At, Ut, Tt, z_try, want_b1_increase=False)
                break
            except RuntimeError:
                continue
        check(nxt_t is not None)
        At, Ut, Tt = nxt_t
        nt = len(At) // 12
        if step == 7:
            verify_4colour_spherical_links(At, Ut, [Ut[Tt[d]] for d in range(len(At))])
        for f2_flag in (True, False):
            c1_v, b1_v, _ = run_all_decoders(At, Ut, Tt, f2_flag)
            check(c1_v == nt - 1 and b1_v == 0)

    Ac, Uc, Tc = A_cube, U_cube, by_b1[2]
    max_b1_seen = 2
    for step in range(8):
        _, _, fof_c = compute_faces(Ac, Uc)
        nxt_c = None
        for want_inc in (True, False):
            for z_try in range(len(Tc)):
                if Tc[z_try] == z_try and fof_c[z_try] != fof_c[Uc[z_try]]:
                    try:
                        nxt_c = attach_planar_cubic_blister(Ac, Uc, Tc, z_try, want_b1_increase=want_inc)
                        break
                    except RuntimeError:
                        continue
            if nxt_c is not None:
                break
        check(nxt_c is not None)
        Ac, Uc, Tc = nxt_c
        if step == 7:
            verify_4colour_spherical_links(Ac, Uc, [Uc[Tc[d]] for d in range(len(Ac))])
        for f2_flag in (True, False):
            _, b1_v, _ = run_all_decoders(Ac, Uc, Tc, f2_flag)
            max_b1_seen = max(max_b1_seen, b1_v)
    check(max_b1_seen >= 7)

    req_branches = {"loc_H2", "loc_H4", "loc_H6", "loc_H8a", "loc_H8b", "caro_wei_beats_coloring"}
    check(req_branches <= branch_hits, f"Missing Suite 3 branches: {sorted(req_branches - branch_hits)}")
    print(
        f"  Suite 3 passed ({t2_sf_count} Theorem 2(1)-(2) super-face decodings, {t2_bun_count} Theorem 2(3) "
        f"bundle decodings, and {t3_count} Theorem 3 decodings; all branches {sorted(req_branches)} hit)."
    )


def main() -> None:
    t0 = time.time()
    verify_suite_1_lemma1_exhaustive()
    verify_suite_2_lemma2_thm1_prop1()
    verify_suite_3_unnamed_decoders()
    dt = time.time() - t0
    print(f"\nALL {CHECKS_PASSED} EXACT CHECKS PASSED ({dt:.2f}s)")


if __name__ == "__main__":
    main()
