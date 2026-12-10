#!/usr/bin/env python3
"""
Standalone pure-Python verifier for:
  worklogs/three-dipole-equivalence-and-euler-support-obstructions.md

Uses ONLY the Python 3 standard library (zero external dependencies).
Verifies:
  1. Lemma 1.1: All 54 orientable 2-tetrahedron 3-dipole blocks have 0 reversed folded edges,
     3 boundary 3D edge classes, chi(C_B) = 2 * E(B) - 7, and partition into 13 (S_3 x C_2)-orbits
     with exactly 9 genus-0 valid orbits (39 blocks: 27 with eps_1 = -1, 12 with eps_1 = +1)
     and 4 genus-1 invalid orbits (15 blocks: 1 closed torus + 14 once-punctured tori).
  2. Lemmas 2.1, 2.2 & Theorem 1: Exactly 15 admissible orientable opp_end-commuting exterior
     involutions tau_X exist for each eps_1 in {+1, -1}, producing 153 valid boundary interfaces
     (B, tau_X, Pi_X). Every one of the 153 interfaces admits an orientation-compatible direct
     face map sigma_B : G_0 -> G_1 closing C_X into S^2 links without folded edges and admitting
     an explicit surjective group homomorphism
         Phi_univ : pi_1(X_univ U B, v_root) ->> pi_1(X_univ / sigma_B, v_root)
     preserving all 12 boundary loops L_i.
  3. Cross-check against saved repository N <= 8 negative-pairing & support records (when present):
     confirms 0 topological support mismatches across all 3-dipole edges.
  4. Lemmas 3.1, 3.2, 3.3 & Theorem 2:
     - Self-contained pure-Python symmetry-reduced exhaustive 3-manifold and integer Smith Normal
       Form H_1(M; Z) verification on D_{6,75}, D_{7,182}, and D_{6,95}, plus direct verification
       of |Aut|, e(D), rooted station matching masses M_0 = 3, 14, 82, and 3-dipole-freeness.
     - Exact Raney forest count M_0 * (N_0 / (2m + N_0)) * comb(4m + 2N_0, m) and 100% confluent
       round-trip recovery under linear 4-block reduction.
     - Caterpillar binary 3-dipole tree construction and simultaneous 3-dipole leaf-stripping
       recovery confirming exact Fibonacci counts F_m of pairwise non-isomorphic quartic pairings
       for m = 1..5.
  5. Theorem 3:
     - Universal self-loop Stokes boundary identity d(F_1) = +-d(F_0) across all 3 orientable
       1-tetrahedron self-loop gluings (ball, twist+, twist-).
     - Explicit V = 4 right-angled 16-cell triangulation on K_{4,4} (N = 8, girth 4) with all
       12 edges of degree 4 realizing RP^3 (H_1 = Z_2, |pi_1| = 16/8 = 2).
"""

from collections import Counter, deque
import itertools
import json
import math
from pathlib import Path
import time

FACE_VERTS = (
    (1, 2, 3),  # face 0 (outward +1 on +(0,1,2,3))
    (0, 3, 2),  # face 1 (outward +1 on +(0,1,2,3))
    (0, 1, 3),  # face 2 (outward +1 on +(0,1,2,3))
    (0, 2, 1),  # face 3 (outward +1 on +(0,1,2,3))
)

EVEN_PERMS = ((0, 1, 2), (1, 2, 0), (2, 0, 1))
ODD_PERMS = ((0, 2, 1), (2, 1, 0), (1, 0, 2))

TET_EDGES = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
EDGE_INDEX = {}
for _idx, (_a, _b) in enumerate(TET_EDGES):
    EDGE_INDEX[(_a, _b)] = (_idx, 1)
    EDGE_INDEX[(_b, _a)] = (_idx, -1)

D_6_75 = [1, 0, 4, 8, 2, 12, 16, 20, 3, 13, 17, 21, 5, 9, 15, 14, 6, 10, 19, 18, 7, 11, 23, 22]
D_7_182 = [1, 0, 4, 8, 2, 6, 5, 12, 3, 16, 20, 24, 7, 17, 21, 25, 9, 13, 19, 18, 10, 14, 23, 22, 11, 15, 27, 26]
D_6_95 = [4, 5, 8, 12, 0, 1, 16, 20, 2, 17, 18, 21, 3, 19, 22, 23, 6, 9, 10, 13, 7, 11, 14, 15]


def all_set_partitions(seq):
    if not seq:
        yield []
        return
    first, rest = seq[0], seq[1:]
    for part in all_set_partitions(rest):
        yield [[first]] + part
        for i in range(len(part)):
            yield part[:i] + [[first] + part[i]] + part[i + 1:]


def free_reduce(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def inv_word(w):
    return tuple(-x for x in reversed(w))


def make_free_product_reducer(sub_map, torsion_gen=None, torsion_order=None):
    """Exact reduced normal form in F_r or (Z / k Z) * F_r."""
    def reduce_word(w):
        expanded = []
        for lit in w:
            g = abs(lit)
            if g in sub_map:
                rep = sub_map[g]
                expanded.extend(rep if lit > 0 else inv_word(rep))
            else:
                expanded.append(lit)
        if torsion_gen is None:
            return free_reduce(expanded)
        k = torsion_order
        stack = []
        for lit in expanded:
            if abs(lit) == torsion_gen:
                exp = (1 if lit > 0 else -1) % k
                if stack and stack[-1][0] == "t":
                    new_exp = (stack[-1][1] + exp) % k
                    stack.pop()
                    if new_exp != 0:
                        stack.append(("t", new_exp))
                elif exp != 0:
                    stack.append(("t", exp))
            else:
                if stack and stack[-1][0] == "f" and stack[-1][1] == -lit:
                    stack.pop()
                else:
                    stack.append(("f", lit))
        out = []
        for kind, val in stack:
            if kind == "t":
                out.extend([torsion_gen] * val)
            else:
                out.append(val)
        return tuple(out)

    return reduce_word


def snf_h1(rel_matrix, num_gens):
    """Exact integer Smith Normal Form returning (free_rank, invariant_factors_tuple)."""
    if num_gens == 0:
        return 0, ()
    M = [row[:] for row in rel_matrix if any(x != 0 for x in row)]
    m = len(M)
    n = num_gens
    diag = []
    i = 0
    while i < m and i < n:
        best = None
        br = bc = -1
        for r in range(i, m):
            for c in range(i, n):
                val = abs(M[r][c])
                if val != 0 and (best is None or val < best):
                    best = val
                    br, bc = r, c
        if best is None:
            break
        if br != i:
            M[i], M[br] = M[br], M[i]
        if bc != i:
            for r in range(m):
                M[r][i], M[r][bc] = M[r][bc], M[r][i]
        changed = True
        while changed:
            changed = False
            piv = M[i][i]
            for c in range(i + 1, n):
                if M[i][c] != 0:
                    q = M[i][c] // piv
                    for r in range(i, m):
                        M[r][c] -= q * M[r][i]
                    if M[i][c] != 0:
                        for r in range(i, m):
                            M[r][i], M[r][c] = M[r][c], M[r][i]
                        changed = True
                        break
            if changed:
                continue
            piv = M[i][i]
            for r in range(i + 1, m):
                if M[r][i] != 0:
                    q = M[r][i] // piv
                    for c in range(i, n):
                        M[r][c] -= q * M[i][c]
                    if M[r][i] != 0:
                        M[i], M[r] = M[r], M[i]
                        changed = True
                        break
        diag.append(abs(M[i][i]))
        i += 1
    free_rk = n - len(diag)
    d = [x for x in diag if x != 1]
    for a in range(len(d)):
        for b in range(a + 1, len(d)):
            g = math.gcd(d[a], d[b])
            l = (d[a] // g) * d[b]
            d[a], d[b] = g, l
    return free_rk, tuple(sorted(x for x in d if x > 1))


def compute_h1_cellular(n, pairs, pair_maps):
    """Compute (V, E, free_rank, invariant_factors) of a closed 3-manifold triangulation."""
    v_par = list(range(4 * n))

    def v_find(x):
        while v_par[x] != x:
            v_par[x] = v_par[v_par[x]]
            x = v_par[x]
        return x

    for (u, fu, v, fv), v_img in zip(pairs, pair_maps):
        u_vs = FACE_VERTS[fu]
        for a, b in zip(u_vs, v_img):
            ra, rb = v_find(4 * u + a), v_find(4 * v + b)
            if ra != rb:
                v_par[rb] = ra

    v_roots = sorted({v_find(x) for x in range(4 * n)})
    v_id = {r: idx for idx, r in enumerate(v_roots)}
    V = len(v_roots)

    e_par = list(range(6 * n))
    e_sgn = [1] * (6 * n)

    def e_find(x):
        s = 1
        while e_par[x] != x:
            s *= e_sgn[x]
            x = e_par[x]
        return x, s

    for (u, fu, v, _), v_img in zip(pairs, pair_maps):
        u_vs = FACE_VERTS[fu]
        for i1, i2 in ((0, 1), (1, 2), (2, 0)):
            eu_idx, su = EDGE_INDEX[(u_vs[i1], u_vs[i2])]
            ev_idx, sv = EDGE_INDEX[(v_img[i1], v_img[i2])]
            ru, s_ru = e_find(6 * u + eu_idx)
            rv, s_rv = e_find(6 * v + ev_idx)
            rel = su * sv * s_ru * s_rv
            if ru != rv:
                e_par[rv] = ru
                e_sgn[rv] = rel
            else:
                assert rel == 1

    e_roots = sorted({e_find(x)[0] for x in range(6 * n)})
    e_id = {r: idx for idx, r in enumerate(e_roots)}
    E = len(e_roots)

    edge_ends = [None] * E
    for u in range(n):
        for idx, (a, b) in enumerate(TET_EDGES):
            r, s = e_find(6 * u + idx)
            eid = e_id[r]
            if edge_ends[eid] is None:
                va = v_id[v_find(4 * u + a)]
                vb = v_id[v_find(4 * u + b)]
                edge_ends[eid] = (va, vb) if s == 1 else (vb, va)

    comp = list(range(V))
    tree_edges = set()
    for eid, (va, vb) in enumerate(edge_ends):
        ca, cb = comp[va], comp[vb]
        if ca != cb:
            tree_edges.add(eid)
            for w in range(V):
                if comp[w] == cb:
                    comp[w] = ca
    assert len(tree_edges) == V - 1

    gen_edges = [eid for eid in range(E) if eid not in tree_edges]
    gen_idx = {eid: g for g, eid in enumerate(gen_edges)}
    num_gens = len(gen_edges)

    rels_ab = []
    for (u, fu, _, _), _ in zip(pairs, pair_maps):
        u_vs = FACE_VERTS[fu]
        ab = [0] * num_gens
        for i1, i2 in ((0, 1), (1, 2), (2, 0)):
            eu_idx, su = EDGE_INDEX[(u_vs[i1], u_vs[i2])]
            r, s_ru = e_find(6 * u + eu_idx)
            eid = e_id[r]
            if eid in gen_idx:
                ab[gen_idx[eid]] += su * s_ru
        rels_ab.append(ab)

    rk, invs = snf_h1(rels_ab, num_gens)
    return V, E, rk, invs


# ==============================================================================
# SECTION 1 & 2: 54 ORIENTABLE 3-DIPOLE BLOCKS & ALL 153 PUSHOUT EPIMORPHISMS
# ==============================================================================

def verify_sections_1_and_2():
    print("[1/5] Verifying Lemma 1.1 (54 orientable 3-dipole blocks, chi = 2E - 7, 13 orbits)...")
    ends = []
    end_idx = {}
    for u in (0, 1):
        for c in (1, 2, 3):
            for d in (1, 2, 3):
                if d != c:
                    end_idx[(u, c, d)] = len(ends)
                    ends.append((u, c, d))
    side_pair = [0] * 12
    for u in (0, 1):
        for c in (1, 2, 3):
            ds = [d for d in (1, 2, 3) if d != c]
            i1, i2 = end_idx[(u, c, ds[0])], end_idx[(u, c, ds[1])]
            side_pair[i1] = i2
            side_pair[i2] = i1
    opp_end = [end_idx[(u, d, c)] for (u, c, d) in ends]
    base_sign = {}
    for c, (dt, dh) in ((1, (2, 3)), (2, (3, 1)), (3, (1, 2))):
        base_sign[(c, dt)] = -1
        base_sign[(c, dh)] = +1

    pairs = [(0, 1, 1, 1), (0, 2, 1, 2), (0, 3, 1, 3)]
    side_lvs = {}
    for u in range(2):
        for c in range(4):
            T = 4 * u + c
            for f in range(4):
                if f != c:
                    ds = [d for d in range(4) if d != c and d != f]
                    side_lvs[(T, f)] = (4 * T + ds[0], 4 * T + ds[1])

    def encode_block(eps1, c_maps):
        dm = {}
        for f_idx, cm in zip((1, 2, 3), c_maps):
            uvs = FACE_VERTS[f_idx]
            dm[f_idx] = tuple(sorted((uvs[k], cm[k]) for k in range(3)))
        return (eps1, dm[1], dm[2], dm[3])

    def apply_sym(blk_code, pi_tuple, do_swap):
        eps1, m1, m2, m3 = blk_code
        dm = {1: dict(m1), 2: dict(m2), 3: dict(m3)}
        pi = {0: 0, 1: pi_tuple[0], 2: pi_tuple[1], 3: pi_tuple[2]}
        new_dm = {pi[f]: {pi[a]: pi[b] for a, b in dm[f].items()} for f in (1, 2, 3)}
        if do_swap:
            new_dm = {f: {b: a for a, b in new_dm[f].items()} for f in (1, 2, 3)}
        return (
            eps1,
            tuple(sorted(new_dm[1].items())),
            tuple(sorted(new_dm[2].items())),
            tuple(sorted(new_dm[3].items())),
        )

    all_54 = {}
    valid_blocks = []

    for eps1 in (-1, 1):
        perms = ODD_PERMS if eps1 == 1 else EVEN_PERMS
        for p1, p2, p3 in itertools.product(perms, repeat=3):
            c_maps = tuple(tuple(FACE_VERTS[f][k] for k in pf) for f, pf in ((1, p1), (2, p2), (3, p3)))
            e_par = list(range(12))
            e_sgn = [1] * 12

            def ef(x):
                s = 1
                while e_par[x] != x:
                    s *= e_sgn[x]
                    x = e_par[x]
                return x, s

            for (u, fu, v, _), v_img in zip(pairs, c_maps):
                uvs = FACE_VERTS[fu]
                for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                    e1, s1 = EDGE_INDEX[(uvs[i1], uvs[i2])]
                    e2, s2 = EDGE_INDEX[(v_img[i1], v_img[i2])]
                    ru, sru = ef(6 * u + e1)
                    rv, srv = ef(6 * v + e2)
                    rel = s1 * s2 * sru * srv
                    if ru == rv:
                        assert rel == 1, "Unexpected folded reversed edge in orientable 3-dipole!"
                    else:
                        e_par[rv] = ru
                        e_sgn[rv] = rel

            all_eroots = {ef(x)[0] for x in range(12)}
            bdry_eroots = {ef(6 * u + EDGE_INDEX[(c, d)][0])[0] for u, c, d in ends}
            assert len(bdry_eroots) == 3, f"Expected 3 boundary edge classes, got {len(bdry_eroots)}"
            num_e = len(all_eroots)

            t_par = list(range(8))
            t_cnt, t_eint, t_v2d = [1] * 8, [0] * 8, [3] * 8
            t_members = [[i] for i in range(8)]
            lv_par, side_glued = list(range(32)), [False] * 32

            def tf(x):
                while t_par[x] != x:
                    x = t_par[x]
                return x

            def lvf(x):
                while lv_par[x] != x:
                    x = lv_par[x]
                return x

            for (u, fu, v, fv), v_img in zip(pairs, c_maps):
                uvs = FACE_VERTS[fu]
                for ic in range(3):
                    a, b = uvs[ic], v_img[ic]
                    T1, T2 = 4 * u + a, 4 * v + b
                    side_glued[4 * T1 + fu] = True
                    side_glued[4 * T2 + fv] = True
                    mlv = 0
                    for jc in range(3):
                        if jc != ic:
                            la, lb = lvf(4 * T1 + uvs[jc]), lvf(4 * T2 + v_img[jc])
                            if la != lb:
                                lv_par[lb] = la
                                mlv += 1
                    tc1, tc2 = tf(T1), tf(T2)
                    if tc1 == tc2:
                        t_eint[tc1] += 1
                        t_v2d[tc1] -= mlv
                    else:
                        t_par[tc2] = tc1
                        t_cnt[tc1] += t_cnt[tc2]
                        t_eint[tc1] += t_eint[tc2] + 1
                        t_v2d[tc1] += t_v2d[tc2] - mlv
                        t_members[tc1].extend(t_members[tc2])

            troots = sorted({tf(x) for x in range(8)})
            chi_total = sum(t_v2d[tc] + t_eint[tc] - 2 * t_cnt[tc] for tc in troots)
            assert chi_total == 2 * num_e - 7, f"chi(C_B)={chi_total} != 2*E-7={2*num_e-7}"

            ok_g0 = True
            for tc in troots:
                t, ei, v2 = t_cnt[tc], t_eint[tc], t_v2d[tc]
                if 3 * t - 2 * ei == 0:
                    if v2 + ei - 2 * t != 2:
                        ok_g0 = False
                        break
                else:
                    adj_b = {}
                    for T in t_members[tc]:
                        c = T & 3
                        for f in range(4):
                            if f != c and not side_glued[4 * T + f]:
                                l1, l2 = side_lvs[(T, f)]
                                r1, r2 = lvf(l1), lvf(l2)
                                adj_b.setdefault(r1, []).append(r2)
                                adj_b.setdefault(r2, []).append(r1)
                    b, seen_b = 0, set()
                    for sv in adj_b:
                        if sv not in seen_b:
                            b += 1
                            seen_b.add(sv)
                            st = [sv]
                            while st:
                                cur = st.pop()
                                for nb in adj_b[cur]:
                                    if nb not in seen_b:
                                        seen_b.add(nb)
                                        st.append(nb)
                    if v2 + ei - 2 * t + b != 2:
                        ok_g0 = False
                        break

            all_54[encode_block(eps1, c_maps)] = (eps1, num_e, chi_total, ok_g0)
            if not ok_g0:
                continue

            lv_of_end = [lvf(4 * (4 * u + c) + d) for (u, c, d) in ends]
            by_lv = {}
            for idx, lval in enumerate(lv_of_end):
                by_lv.setdefault(lval, []).append(idx)
            tau_b = [0] * 12
            for i1, i2 in by_lv.values():
                tau_b[i1] = i2
                tau_b[i2] = i1
            end_sign = [(1 if u == 0 else eps1) * base_sign[(c, d)] for (u, c, d) in ends]
            for i in range(12):
                assert end_sign[i] == -end_sign[tau_b[i]]

            open_tcs = [tc for tc in troots if 3 * t_cnt[tc] - 2 * t_eint[tc] > 0]
            tc_map = {tc: idx for idx, tc in enumerate(open_tcs)}
            end_tc_b = [tc_map[tf(4 * u + c)] for (u, c, _) in ends]
            chi_b = [t_v2d[tc] + t_eint[tc] - 2 * t_cnt[tc] for tc in open_tcs]
            b_edge_rep = []
            for u, c, d in ends:
                ei, es = EDGE_INDEX[(c, d)]
                r, sr = ef(6 * u + ei)
                b_edge_rep.append((r, es * sr))
            valid_blocks.append((eps1, c_maps, tuple(tau_b), tuple(end_tc_b), tuple(chi_b), tuple(b_edge_rep)))

    visited = set()
    orbits = []
    for code in sorted(all_54):
        if code not in visited:
            orb = {apply_sym(code, pt, sw) for pt in itertools.permutations((1, 2, 3)) for sw in (False, True)}
            visited |= orb
            orbits.append(orb)

    assert len(all_54) == 54
    assert len(orbits) == 13
    assert len(valid_blocks) == 39
    assert sum(1 for b in valid_blocks if b[0] == -1) == 27
    assert sum(1 for b in valid_blocks if b[0] == 1) == 12
    valid_orbits = [o for o in orbits if all_54[next(iter(o))][3]]
    assert len(valid_orbits) == 9
    print("      OK: 54 blocks -> 13 (S_3 x C_2)-orbits, chi(C_B) = 2E - 7, 9 valid genus-0 orbits (39 blocks).")

    print("[2/5] Verifying Lemmas 2.1, 2.2 & Theorem 1 (all 153 universal pushout epimorphisms)...")

    def build_full_presentation(tau_x, end_tc_x, nx_c, c_maps):
        N_V = 1 + nx_c + 8
        vp = list(range(N_V))

        def vf(z):
            while vp[z] != z:
                z = vp[z]
            return z

        def vu(a, b):
            ra, rb = vf(a), vf(b)
            if ra != rb:
                vp[rb] = ra

        for u in (0, 1):
            for c in (1, 2, 3):
                d = 2 if c != 2 else 1
                vu(1 + end_tc_x[end_idx[(u, c, d)]], 1 + nx_c + 4 * u + c)
        for (u, fu, v, _), v_img in zip(pairs, c_maps):
            uvs = FACE_VERTS[fu]
            for ic in range(3):
                vu(1 + nx_c + 4 * u + uvs[ic], 1 + nx_c + 4 * v + v_img[ic])

        ep = list(range(12))
        es = [1] * 12

        def ef(x):
            s = 1
            while ep[x] != x:
                s *= es[x]
                x = ep[x]
            return x, s

        def eu(x, y, rel_sgn):
            rx, sx = ef(x)
            ry, sy = ef(y)
            if rx != ry:
                ep[ry] = rx
                es[ry] = rel_sgn * sx * sy
            else:
                assert sx * sy == rel_sgn

        for i in range(12):
            j = tau_x[i]
            u1, c1, d1 = ends[i]
            u2, c2, d2 = ends[j]
            e1, s1 = EDGE_INDEX[(c1, d1)]
            e2, s2 = EDGE_INDEX[(c2, d2)]
            eu(6 * u1 + e1, 6 * u2 + e2, s1 * s2)
        for (u, fu, v, _), v_img in zip(pairs, c_maps):
            uvs = FACE_VERTS[fu]
            for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                e1, s1 = EDGE_INDEX[(uvs[i1], uvs[i2])]
                e2, s2 = EDGE_INDEX[(v_img[i1], v_img[i2])]
                eu(6 * u + e1, 6 * v + e2, s1 * s2)

        edges = [(vf(0), vf(1 + c)) for c in range(nx_c)]
        tet_eroot_to_eid = {}
        for x in range(12):
            rx, _ = ef(x)
            if rx not in tet_eroot_to_eid:
                u = rx // 6
                a, b = TET_EDGES[rx % 6]
                tet_eroot_to_eid[rx] = len(edges)
                edges.append((vf(1 + nx_c + 4 * u + a), vf(1 + nx_c + 4 * u + b)))

        vroots = sorted({vf(z) for z in range(N_V)})
        tc = {v: v for v in vroots}
        tree = set()
        for eid, (vt, vh) in enumerate(edges):
            if tc[vt] != tc[vh]:
                tree.add(eid)
                old = tc[vh]
                for vv in vroots:
                    if tc[vv] == old:
                        tc[vv] = tc[vt]

        gen_id = {}
        ng = 0
        for eid in range(len(edges)):
            if eid not in tree:
                ng += 1
                gen_id[eid] = ng

        def edge_word(eid, sgn=1):
            if eid in tree:
                return ()
            g = gen_id[eid]
            return (g if sgn == 1 else -g,)

        def tet_edge_word(u, a, b):
            ei, si = EDGE_INDEX[(a, b)]
            rx, sx = ef(6 * u + ei)
            return edge_word(tet_eroot_to_eid[rx], si * sx)

        rels = []
        for uf, ff in ((0, 0), (1, 0), (0, 1), (0, 2), (0, 3)):
            uvs = FACE_VERTS[ff]
            rels.append(
                free_reduce(
                    tet_edge_word(uf, uvs[0], uvs[1])
                    + tet_edge_word(uf, uvs[1], uvs[2])
                    + tet_edge_word(uf, uvs[2], uvs[0])
                )
            )

        L_full = []
        for i in range(12):
            u_i, c_i, d_i = ends[i]
            d_other = next(x for x in (1, 2, 3) if x != d_i)
            ct = end_tc_x[i]
            ch = end_tc_x[end_idx[(u_i, d_i, d_other)]]
            L_full.append(free_reduce(edge_word(ct, 1) + tet_edge_word(u_i, c_i, d_i) + edge_word(ch, -1)))
        return ng, rels, L_full

    def build_sm_presentation(sef, end_tc_x, nx_c, v1):
        vsm_par = list(range(nx_c + 1))

        def vsm_f(z):
            while vsm_par[z] != z:
                z = vsm_par[z]
            return z

        for ai, a in enumerate((1, 2, 3)):
            b = v1[ai]
            c0 = end_tc_x[end_idx[(0, a, 2 if a != 2 else 1)]] + 1
            c1 = end_tc_x[end_idx[(1, b, 2 if b != 2 else 1)]] + 1
            r0, r1 = vsm_f(c0), vsm_f(c1)
            if r0 != r1:
                vsm_par[r1] = r0

        sm_edges = [(vsm_f(0), vsm_f(c_i + 1)) for c_i in range(nx_c)]
        end_to_sme = {}
        for i in range(12):
            ri = sef(i)
            ro = sef(opp_end[i])
            if ri not in end_to_sme:
                eid = len(sm_edges)
                u_i, c_i, d_i = ends[i]
                d_other = next(x for x in (1, 2, 3) if x != d_i)
                vt = vsm_f(end_tc_x[i] + 1)
                vh = vsm_f(end_tc_x[end_idx[(u_i, d_i, d_other)]] + 1)
                sm_edges.append((vt, vh))
                end_to_sme[ri] = (eid, 1)
                end_to_sme[ro] = (eid, -1)

        v_roots_sm = sorted({vsm_f(z) for z in range(nx_c + 1)})
        tcomp = {v: v for v in v_roots_sm}
        sm_tree = set()
        for eid, (vt, vh) in enumerate(sm_edges):
            if tcomp[vt] != tcomp[vh]:
                sm_tree.add(eid)
                old = tcomp[vh]
                for vv in v_roots_sm:
                    if tcomp[vv] == old:
                        tcomp[vv] = tcomp[vt]

        sm_gen = {}
        ng_sm = 0
        for eid in range(len(sm_edges)):
            if eid not in sm_tree:
                ng_sm += 1
                sm_gen[eid] = ng_sm

        def sm_edge_word(eid, sgn=1):
            if eid in sm_tree:
                return ()
            g = sm_gen[eid]
            return (g if sgn == 1 else -g,)

        def sm_word_for_end(i):
            eid, sgn = end_to_sme[sef(i)]
            return sm_edge_word(eid, sgn)

        rel_g0 = free_reduce(
            sm_word_for_end(end_idx[(0, 1, 2)])
            + sm_word_for_end(end_idx[(0, 2, 3)])
            + sm_word_for_end(end_idx[(0, 3, 1)])
        )

        sub_map = {}
        torsion_gen = None
        torsion_order = None
        elim_g = None
        if len(rel_g0) > 0:
            cnts = Counter(abs(lit) for lit in rel_g0)
            unit_gens = [g for g, c_g in cnts.items() if c_g == 1]
            if unit_gens:
                elim_g = unit_gens[0]
                pos = next(idx for idx, lit in enumerate(rel_g0) if abs(lit) == elim_g)
                inv_AB = inv_word(rel_g0[pos + 1:]) + inv_word(rel_g0[:pos])
                sub_map[elim_g] = free_reduce(inv_AB if rel_g0[pos] > 0 else inv_word(inv_AB))
            else:
                assert len(set(rel_g0)) == 1
                torsion_gen = abs(rel_g0[0])
                torsion_order = len(rel_g0)

        eval_ksm = make_free_product_reducer(sub_map, torsion_gen, torsion_order)
        assert eval_ksm(rel_g0) == ()
        surviving_gens = [g for g in range(1, ng_sm + 1) if g != elim_g]

        L_sm = []
        for i in range(12):
            u_i, c_i, d_i = ends[i]
            d_other = next(x for x in (1, 2, 3) if x != d_i)
            ct = end_tc_x[i]
            ch = end_tc_x[end_idx[(u_i, d_i, d_other)]]
            L_sm.append(eval_ksm(sm_edge_word(ct, 1) + sm_word_for_end(i) + sm_edge_word(ch, -1)))
        return surviving_gens, torsion_gen, eval_ksm, L_sm

    def eval_phi(word, phi, eval_ksm):
        out = []
        for lit in word:
            w = phi[abs(lit)]
            out.extend(w if lit > 0 else inv_word(w))
        return eval_ksm(out)

    def is_surjective(phi_images, surviving_gens, eval_ksm):
        targets = {(g,) for g in surviving_gens}
        if not targets:
            return True
        pool = []
        for w in phi_images:
            for cand in (eval_ksm(w), eval_ksm(inv_word(w))):
                if cand and cand not in pool:
                    pool.append(cand)
        seen = {()} | set(pool)
        if targets.issubset(seen):
            return True
        q = deque(pool)
        while q and len(seen) < 2000:
            cur = q.popleft()
            if len(cur) > 6:
                continue
            for step in pool:
                nxt = eval_ksm(cur + step)
                if nxt not in seen:
                    seen.add(nxt)
                    if targets.issubset(seen):
                        return True
                    q.append(nxt)
        return targets.issubset(seen)

    def solve_epimorphism(ng_full, rels_full, L_full, surviving_gens, eval_ksm, L_sm):
        eqs = [(L_full[i], L_sm[i]) for i in range(12)] + [(r, ()) for r in rels_full]
        atoms = [()]
        for g in surviving_gens:
            atoms.extend([(g,), (-g,)])
        for w in L_sm:
            for cw in (w, eval_ksm(inv_word(w))):
                if cw not in atoms:
                    atoms.append(cw)
        cand_pool = list(atoms)
        for a in atoms[:7]:
            for b in atoms[:7]:
                ab = eval_ksm(a + b)
                if ab not in cand_pool:
                    cand_pool.append(ab)

        def search(phi_cur):
            phi = dict(phi_cur)
            prog = True
            while prog:
                prog = False
                for lhs, rhs in eqs:
                    unks = [idx for idx, lit in enumerate(lhs) if abs(lit) not in phi]
                    if len(unks) == 0:
                        if eval_phi(lhs, phi, eval_ksm) != rhs:
                            return None
                    elif len(unks) == 1:
                        pos = unks[0]
                        gu = abs(lhs[pos])
                        Aw = eval_phi(lhs[:pos], phi, eval_ksm)
                        Bw = eval_phi(lhs[pos + 1:], phi, eval_ksm)
                        val = eval_ksm(inv_word(Aw) + rhs + inv_word(Bw))
                        phi[gu] = val if lhs[pos] > 0 else eval_ksm(inv_word(val))
                        prog = True
            if len(phi) == ng_full:
                for lhs, rhs in eqs:
                    if eval_phi(lhs, phi, eval_ksm) != rhs:
                        return None
                if is_surjective([phi[g] for g in range(1, ng_full + 1)], surviving_gens, eval_ksm):
                    return phi
                return None
            next_g = next(g for g in range(1, ng_full + 1) if g not in phi)
            for cw in cand_pool:
                phi[next_g] = cw
                res = search(phi)
                if res is not None:
                    return res
            return None

        return search({})

    sig_profiles = {}
    for eps1 in (1, -1):
        sigs = ODD_PERMS if eps1 == 1 else EVEN_PERMS
        sp_list = []
        for sig in sigs:
            v1 = tuple((1, 2, 3)[k] for k in sig)
            tau_s = [0] * 12
            for ai, a in enumerate((1, 2, 3)):
                b = v1[ai]
                for dai, da in enumerate((1, 2, 3)):
                    if da != a:
                        db = v1[dai]
                        i0, i1 = end_idx[(0, a, da)], end_idx[(1, b, db)]
                        tau_s[i0], tau_s[i1] = i1, i0
            sp_list.append((v1, tuple(tau_s)))
        sig_profiles[eps1] = sp_list

    tau_x_per_eps = {}
    checked = 0
    verified = 0
    free_cnt = 0
    torsion_cnt = 0

    for eps1 in (-1, 1):
        end_sign = [(1 if u == 0 else eps1) * base_sign[(c, d)] for (u, c, d) in ends]
        pos_ends = [i for i in range(12) if end_sign[i] == 1]
        neg_ends = [i for i in range(12) if end_sign[i] == -1]
        blks_eps = [b for b in valid_blocks if b[0] == eps1]
        cnt_tau = 0

        for perm_neg in itertools.permutations(neg_ends):
            tau_x = [0] * 12
            for p_i, n_i in zip(pos_ends, perm_neg):
                tau_x[p_i], tau_x[n_i] = n_i, p_i
            if any(tau_x[opp_end[i]] != opp_end[tau_x[i]] for i in range(12)):
                continue
            if any(tau_x[i] == opp_end[i] for i in range(12)):
                continue
            cnt_tau += 1

            x_cycles, end_to_xcyc, seen = [], [0] * 12, [False] * 12
            for i in range(12):
                if not seen[i]:
                    cyc, cur = [], i
                    while not seen[cur]:
                        seen[cur] = True
                        cyc.append(cur)
                        nxt = side_pair[cur]
                        seen[nxt] = True
                        cyc.append(nxt)
                        cur = tau_x[nxt]
                    for e in cyc:
                        end_to_xcyc[e] = len(x_cycles)
                    x_cycles.append(cyc)

            for part in all_set_partitions(list(range(len(x_cycles)))):
                xcyc_to_comp, chi_x = [0] * len(x_cycles), [0] * len(part)
                for comp_id, clist in enumerate(part):
                    chi_x[comp_id] = 2 - len(clist)
                    for cid in clist:
                        xcyc_to_comp[cid] = comp_id
                end_tc_x = [xcyc_to_comp[end_to_xcyc[i]] for i in range(12)]
                if any(end_tc_x[i] != end_tc_x[tau_x[i]] for i in range(12)):
                    continue

                for _, c_maps, tau_b, end_tc_b, chi_b, b_edge_rep in blks_eps:
                    m_ep = list(range(12))

                    def mef(z):
                        while m_ep[z] != z:
                            z = m_ep[z]
                        return z

                    for i in range(12):
                        r1, r2 = mef(i), mef(tau_x[i])
                        if r1 != r2:
                            m_ep[r2] = r1
                        for j in range(i + 1, 12):
                            if b_edge_rep[i] == b_edge_rep[j]:
                                for a, b in ((i, j), (opp_end[i], opp_end[j])):
                                    r1, r2 = mef(a), mef(b)
                                    if r1 != r2:
                                        m_ep[r2] = r1
                    if any(mef(i) == mef(opp_end[i]) for i in range(12)):
                        continue

                    nb_c, nx_c = len(chi_b), len(chi_x)
                    uf = list(range(nb_c + nx_c + 12))

                    def fu(z):
                        while uf[z] != z:
                            z = uf[z]
                        return z

                    def uu(a, b):
                        ra, rb = fu(a), fu(b)
                        if ra != rb:
                            uf[rb] = ra

                    for i in range(12):
                        en = nb_c + nx_c + i
                        uu(en, end_tc_b[i])
                        uu(en, nb_c + end_tc_x[i])
                        uu(en, nb_c + nx_c + side_pair[i])
                        uu(en, nb_c + nx_c + tau_b[i])
                        uu(en, nb_c + nx_c + tau_x[i])
                    seen_o, orb = [False] * 12, {}
                    for i in range(12):
                        if not seen_o[i]:
                            cur = i
                            while not seen_o[cur]:
                                seen_o[cur] = True
                                cur = tau_b[cur]
                                if not seen_o[cur]:
                                    seen_o[cur] = True
                                    cur = tau_x[cur]
                            orb[fu(nb_c + nx_c + i)] = orb.get(fu(nb_c + nx_c + i), 0) + 1
                    sp = {}
                    for i in range(12):
                        if i < side_pair[i]:
                            sp[fu(nb_c + nx_c + i)] = sp.get(fu(nb_c + nx_c + i), 0) + 1
                    ch = {}
                    for bc in range(nb_c):
                        ch[fu(bc)] = ch.get(fu(bc), 0) + chi_b[bc]
                    for xc in range(nx_c):
                        ch[fu(nb_c + xc)] = ch.get(fu(nb_c + xc), 0) + chi_x[xc]
                    if not all(c_val + orb.get(rc, 0) - sp.get(rc, 0) == 2 for rc, c_val in ch.items()):
                        continue

                    checked += 1
                    ng_full, rels_full, L_full = build_full_presentation(tau_x, end_tc_x, nx_c, c_maps)

                    ok_this = False
                    for v1, tau_s in sig_profiles[eps1]:
                        s_ep = list(range(12))

                        def sef(z):
                            while s_ep[z] != z:
                                z = s_ep[z]
                            return z

                        for i in range(12):
                            for a, b in ((i, tau_x[i]), (i, tau_s[i]), (opp_end[i], opp_end[tau_s[i]])):
                                ra, rb = sef(a), sef(b)
                                if ra != rb:
                                    s_ep[rb] = ra
                        if any(sef(i) == sef(opp_end[i]) for i in range(12)):
                            continue

                        uf2 = list(range(nx_c + 12))

                        def f2(z):
                            while uf2[z] != z:
                                z = uf2[z]
                            return z

                        def u2(a, b):
                            ra, rb = f2(a), f2(b)
                            if ra != rb:
                                uf2[rb] = ra

                        for i in range(12):
                            en = nx_c + i
                            u2(en, end_tc_x[i])
                            u2(en, nx_c + side_pair[i])
                            u2(en, nx_c + tau_x[i])
                            u2(en, nx_c + tau_s[i])
                        seen_o2, orb2 = [False] * 12, {}
                        for i in range(12):
                            if not seen_o2[i]:
                                cur = i
                                while not seen_o2[cur]:
                                    seen_o2[cur] = True
                                    cur = tau_s[cur]
                                    if not seen_o2[cur]:
                                        seen_o2[cur] = True
                                        cur = tau_x[cur]
                                orb2[f2(nx_c + i)] = orb2.get(f2(nx_c + i), 0) + 1
                        sp2 = {}
                        for i in range(6):
                            if i < side_pair[i]:
                                sp2[f2(nx_c + i)] = sp2.get(f2(nx_c + i), 0) + 1
                        ch2 = {}
                        for xc in range(nx_c):
                            ch2[f2(xc)] = ch2.get(f2(xc), 0) + chi_x[xc]
                        if not all(c_val + orb2.get(rc, 0) - sp2.get(rc, 0) == 2 for rc, c_val in ch2.items()):
                            continue

                        surviving_gens, t_gen, eval_ksm, L_sm = build_sm_presentation(sef, end_tc_x, nx_c, v1)
                        phi = solve_epimorphism(ng_full, rels_full, L_full, surviving_gens, eval_ksm, L_sm)
                        if phi is not None:
                            ok_this = True
                            if t_gen is None:
                                free_cnt += 1
                            else:
                                torsion_cnt += 1
                            break

                    assert ok_this, f"Failed universal epimorphism on {eps1}, {c_maps}"
                    verified += 1

        tau_x_per_eps[eps1] = cnt_tau

    assert tau_x_per_eps == {-1: 15, 1: 15}
    assert checked == 153 and verified == 153
    assert free_cnt == 151 and torsion_cnt == 2
    print(f"      OK: tau_X counts = {tau_x_per_eps}; all {verified}/153 interfaces verified (151 free, 2 torsion free-product).")


# ==============================================================================
# SECTION 3: CENSUS CROSS-CHECK, BASE SEEDS, RANEY FORESTS & CATERPILLAR TREES
# ==============================================================================

def multigraph_key_canonical(n, mates):
    """Canonical unlabelled quartic multigraph invariant (exact adjacency matrix max over S_n for n <= 16)."""
    adj = [[0] * n for _ in range(n)]
    for h in range(4 * n):
        m = mates[h]
        if h < m:
            u, v = h // 4, m // 4
            adj[u][v] += 1
            if u != v:
                adj[v][u] += 1
    # Exact canonical adjacency matrix maximizing over all within-WL-color-class permutations:
    colors = [(adj[u][u], tuple(sorted(adj[u][v] for v in range(n) if v != u))) for u in range(n)]
    for _ in range(n):
        colors = [
            (colors[u], tuple(sorted((adj[u][v], colors[v]) for v in range(n) if adj[u][v] > 0)))
            for u in range(n)
        ]
    cmap = {c: idx for idx, c in enumerate(sorted(set(colors)))}
    cids = [cmap[c] for c in colors]
    groups = {}
    for u, cid in enumerate(cids):
        groups.setdefault(cid, []).append(u)
    ordered_groups = [groups[k] for k in sorted(groups)]
    best = None
    for prod in itertools.product(*(itertools.permutations(g) for g in ordered_groups)):
        p = [u for tup in prod for u in tup]
        mat = tuple(adj[p[i]][p[j]] for i in range(n) for j in range(i, n))
        if best is None or mat > best:
            best = mat
    return best


def compute_aut_and_euler_transitions(n, mates):
    """Compute exact half-edge automorphism count |Aut(F)| and single-circuit transition count e(F)."""
    # 1. Single-circuit unoriented transitions e(F) (3^n total transition choices):
    # At each vertex u, its 4 half-edges 4u..4u+3 can be paired in 3 ways:
    local_pairings = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))
    e_count = 0
    for choice in itertools.product(local_pairings, repeat=n):
        in_mate = [0] * (4 * n)
        for u, ((a, b), (c, d)) in enumerate(choice):
            base = 4 * u
            in_mate[base + a] = base + b
            in_mate[base + b] = base + a
            in_mate[base + c] = base + d
            in_mate[base + d] = base + c
        seen = [False] * (4 * n)
        cur = 0
        steps = 0
        while not seen[cur]:
            seen[cur] = True
            nxt = in_mate[cur]
            seen[nxt] = True
            cur = mates[nxt]
            steps += 1
        if steps == 2 * n:
            e_count += 1

    # 2. Exact half-edge automorphisms |Aut(F)| (bijections pi of 0..4n-1 mapping vertices to vertices
    #    and commuting with `mates`):
    adj = [[0] * n for _ in range(n)]
    for h in range(4 * n):
        adj[h // 4][mates[h] // 4] += 1
    perms4 = list(itertools.permutations(range(4)))
    aut_count = 0
    for v_perm in itertools.permutations(range(n)):
        if any(adj[u][v] != adj[v_perm[u]][v_perm[v]] for u in range(n) for v in range(u, n)):
            continue
        # Count local facet permutations on each vertex (or vertex pair / self-loop)!
        # Since `mates` pairs half-edges:
        # - For each self-loop on u (`fa <-> fb`), image loop on u' has 2 orientations; if u has 2 loops, 2!*2^2 = 8.
        # - For each unordered pair {u, v} (u < v) with k = adj[u][v] > 0 parallel edges between u and v,
        #   there are `k!` bijections from the k edges on {u, v} to the k edges on {v_perm[u], v_perm[v]}!
        ways = 1
        for u in range(n):
            loops_u = adj[u][u] // 2
            if loops_u == 1:
                ways *= 2
            elif loops_u == 2:
                ways *= 8
            for v in range(u + 1, n):
                k = adj[u][v]
                if k > 1:
                    ways *= math.factorial(k)
        aut_count += ways

    assert (4 * n * e_count) % aut_count == 0
    mass = (4 * n * e_count) // aut_count
    return aut_count, e_count, mass


def find_all_rooted_matchings_for_graph(n, target_mates):
    """Find all rooted 2n-station matchings whose quartic quotient is isomorphic to target_mates."""
    target_key = multigraph_key_canonical(n, target_mates)
    L = 2 * n

    def gen_matchings(rem):
        if not rem:
            yield []
            return
        first = rem[0]
        for idx in range(1, len(rem)):
            partner = rem[idx]
            rest = rem[1:idx] + rem[idx + 1:]
            for sub in gen_matchings(rest):
                yield [(first, partner)] + sub

    found = []
    for pairs in gen_matchings(list(range(L))):
        mate = [0] * L
        tet_of_pos = [0] * L
        slots = []
        for tid, (i, j) in enumerate(pairs):
            mate[i] = j
            mate[j] = i
            tet_of_pos[i] = (tid, 0)  # incoming at i -> 4*tid + 0, outgoing at i -> 4*tid + 1
            tet_of_pos[j] = (tid, 2)  # incoming at j -> 4*tid + 2, outgoing at j -> 4*tid + 3
            slots.append((i, j))
        fm = [0] * (4 * n)
        for pos in range(L):
            tid1, off1 = tet_of_pos[pos]
            tid2, off2 = tet_of_pos[(pos + 1) % L]
            h_out = 4 * tid1 + off1 + 1
            h_in = 4 * tid2 + off2
            fm[h_out] = h_in
            fm[h_in] = h_out
        if multigraph_key_canonical(n, fm) == target_key:
            found.append(tuple(mate))
    return found


def verify_seed_homology_pure_python(n, mates):
    pairs = []
    for h in range(4 * n):
        m = mates[h]
        if h < m:
            pairs.append((h // 4, h % 4, m // 4, m % 4))

    rem_pairs = list(pairs)
    ordered_pairs = []
    seen_tets = {0}
    used_faces = Counter()
    while rem_pairs:
        best_idx = max(
            range(len(rem_pairs)),
            key=lambda idx: (
                (rem_pairs[idx][0] in seen_tets) + (rem_pairs[idx][2] in seen_tets),
                used_faces[rem_pairs[idx][0]] + used_faces[rem_pairs[idx][2]],
            ),
        )
        p = rem_pairs.pop(best_idx)
        ordered_pairs.append(p)
        seen_tets.add(p[0])
        seen_tets.add(p[2])
        used_faces[p[0]] += 1
        used_faces[p[2]] += 1

    first_tet_step = {0: -1}
    new_tets_at_step = [[] for _ in range(2 * n)]
    visit_rank = {0: 0}
    for step, (u, _, v, _) in enumerate(ordered_pairs):
        for w in (u, v):
            if w not in first_tet_step:
                first_tet_step[w] = step
                visit_rank[w] = len(visit_rank)
                new_tets_at_step[step].append(w)

    gauge_pos_eps = [False] * n
    gauge_pos_eps[0] = True
    used_in_double = {0}
    for u in range(n):
        for f in range(4):
            if mates[4 * u + f] // 4 == u:
                gauge_pos_eps[u] = True
                used_in_double.add(u)
    by_pair = {}
    for u, fu, v, fv in pairs:
        if u != v:
            by_pair.setdefault((min(u, v), max(u, v)), []).append((u, fu, v, fv))
    for (u, v), plist in sorted(by_pair.items()):
        if len(plist) >= 2 and u not in used_in_double and v not in used_in_double:
            used_in_double.update((u, v))
            gauge_pos_eps[u if visit_rank[u] < visit_rank[v] else v] = True

    side_lvs = {}
    for u in range(n):
        for c in range(4):
            T = 4 * u + c
            for f in range(4):
                if f != c:
                    ds = [d for d in range(4) if d != c and d != f]
                    side_lvs[(T, f)] = (4 * T + ds[0], 4 * T + ds[1])

    eps = [0] * n
    eps[0] = 1
    chosen_maps = [None] * (2 * n)
    v_par = list(range(4 * n))
    v_sz = [1] * (4 * n)
    e_par = list(range(6 * n))
    e_sgn = [1] * (6 * n)
    e_open = [2] * (6 * n)
    t_par = list(range(4 * n))
    t_cnt, t_eint, t_v2d = [1] * (4 * n), [0] * (4 * n), [3] * (4 * n)
    lv_par = list(range(16 * n))
    side_glued = [False] * (16 * n)
    t_members = [[i] for i in range(4 * n)]

    def v_root(x):
        while v_par[x] != x:
            x = v_par[x]
        return x

    def e_root(x):
        s = 1
        while e_par[x] != x:
            s *= e_sgn[x]
            x = e_par[x]
        return x, s

    def t_root(x):
        while t_par[x] != x:
            x = t_par[x]
        return x

    def lv_root(x):
        while lv_par[x] != x:
            x = lv_par[x]
        return x

    def check_2d_comp(tc):
        t, e_int, v2 = t_cnt[tc], t_eint[tc], t_v2d[tc]
        if 3 * t == 2 * e_int:
            return (v2 + e_int - 2 * t == 2) and (v_sz[v_root(t_members[tc][0])] == t)
        adj_b = {}
        for T in t_members[tc]:
            c = T & 3
            base = 4 * T
            for f in range(4):
                if f != c and not side_glued[base + f]:
                    l1, l2 = side_lvs[(T, f)]
                    r1, r2 = lv_root(l1), lv_root(l2)
                    adj_b.setdefault(r1, []).append(r2)
                    adj_b.setdefault(r2, []).append(r1)
        b, seen_b = 0, set()
        for sv in adj_b:
            if sv not in seen_b:
                b += 1
                seen_b.add(sv)
                st = [sv]
                while st:
                    cur = st.pop()
                    for nb in adj_b[cur]:
                        if nb not in seen_b:
                            seen_b.add(nb)
                            st.append(nb)
        return (v2 + e_int - 2 * t + b) == 2

    h1_set = set()
    valid_count = 0

    def backtrack(step, v_cnt, e_cnt, closed_e_cnt):
        nonlocal valid_count
        rem = 2 * n - step
        if closed_e_cnt + (1 if rem > 0 else 0) > v_cnt + n or e_cnt < n + 1:
            return
        if step == 2 * n:
            if e_cnt - v_cnt != n:
                return
            _, _, rk, invs = compute_h1_cellular(n, ordered_pairs, chosen_maps)
            valid_count += 1
            h1_set.add((rk, invs))
            return

        new_t = new_tets_at_step[step]

        def assign_new_tets(idx):
            if idx < len(new_t):
                w = new_t[idx]
                for s_val in ((1,) if gauge_pos_eps[w] else (1, -1)):
                    eps[w] = s_val
                    assign_new_tets(idx + 1)
                eps[w] = 0
                return

            u, fu, v, fv = ordered_pairs[step]
            perms = ODD_PERMS if eps[u] == eps[v] else EVEN_PERMS
            u_vs = FACE_VERTS[fu]
            fv_vs = FACE_VERTS[fv]

            for p in perms:
                v_img = (fv_vs[p[0]], fv_vs[p[1]], fv_vs[p[2]])
                chosen_maps[step] = v_img
                e_undo, v_undo, t_undo, lv_undo, sg_undo = [], [], [], [], []
                nv_cnt, ne_cnt, nclosed_e = v_cnt, e_cnt, closed_e_cnt
                ok = True

                for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                    eu_idx, su = EDGE_INDEX[(u_vs[i1], u_vs[i2])]
                    ev_idx, sv = EDGE_INDEX[(v_img[i1], v_img[i2])]
                    ru, s_ru = e_root(6 * u + eu_idx)
                    rv, s_rv = e_root(6 * v + ev_idx)
                    rel = su * sv * s_ru * s_rv
                    if ru == rv:
                        if rel != 1:
                            ok = False
                            break
                        e_undo.append(("close", ru, e_open[ru]))
                        e_open[ru] -= 2
                        if e_open[ru] == 0:
                            nclosed_e += 1
                    else:
                        e_undo.append(("merge", rv, ru, e_open[ru]))
                        e_par[rv] = ru
                        e_sgn[rv] = rel
                        e_open[ru] += e_open[rv] - 2
                        ne_cnt -= 1
                        if e_open[ru] == 0:
                            nclosed_e += 1

                if ok and (nclosed_e + (1 if rem - 1 > 0 else 0) > nv_cnt + n or ne_cnt < n + 1):
                    ok = False

                touched_t = []
                if ok:
                    for ic in range(3):
                        a, b = u_vs[ic], v_img[ic]
                        T1, T2 = 4 * u + a, 4 * v + b
                        ra, rb = v_root(T1), v_root(T2)
                        if ra != rb:
                            if v_sz[ra] < v_sz[rb]:
                                ra, rb = rb, ra
                            v_undo.append((rb, ra, v_sz[ra]))
                            v_par[rb] = ra
                            v_sz[ra] += v_sz[rb]
                            nv_cnt -= 1

                        s1, s2 = 4 * T1 + fu, 4 * T2 + fv
                        side_glued[s1] = True
                        side_glued[s2] = True
                        sg_undo.append((s1, s2))

                        mlv = 0
                        for jc in range(3):
                            if jc != ic:
                                la = lv_root(4 * T1 + u_vs[jc])
                                lb = lv_root(4 * T2 + v_img[jc])
                                if la != lb:
                                    lv_undo.append(lb)
                                    lv_par[lb] = la
                                    mlv += 1

                        tc1, tc2 = t_root(T1), t_root(T2)
                        if tc1 == tc2:
                            t_undo.append(("same", tc1, t_eint[tc1], t_v2d[tc1]))
                            t_eint[tc1] += 1
                            t_v2d[tc1] -= mlv
                            if tc1 not in touched_t:
                                touched_t.append(tc1)
                        else:
                            if len(t_members[tc1]) < len(t_members[tc2]):
                                tc1, tc2 = tc2, tc1
                            t_undo.append(("merge", tc1, tc2, t_cnt[tc1], t_eint[tc1], t_v2d[tc1], len(t_members[tc1])))
                            t_par[tc2] = tc1
                            t_cnt[tc1] += t_cnt[tc2]
                            t_eint[tc1] += t_eint[tc2] + 1
                            t_v2d[tc1] += t_v2d[tc2] - mlv
                            t_members[tc1].extend(t_members[tc2])
                            if tc1 not in touched_t:
                                touched_t.append(tc1)

                    if nclosed_e + (1 if rem - 1 > 0 else 0) > nv_cnt + n:
                        ok = False
                    if ok:
                        for tc in touched_t:
                            if not check_2d_comp(t_root(tc)):
                                ok = False
                                break

                if ok:
                    backtrack(step + 1, nv_cnt, ne_cnt, nclosed_e)

                for item in reversed(t_undo):
                    if item[0] == "same":
                        _, tc1, oei, ov2 = item
                        t_eint[tc1] = oei
                        t_v2d[tc1] = ov2
                    else:
                        _, tc1, tc2, oc, oei, ov2, old_len = item
                        t_par[tc2] = tc2
                        t_cnt[tc1] = oc
                        t_eint[tc1] = oei
                        t_v2d[tc1] = ov2
                        del t_members[tc1][old_len:]
                for lb in reversed(lv_undo):
                    lv_par[lb] = lb
                for s1, s2 in reversed(sg_undo):
                    side_glued[s1] = False
                    side_glued[s2] = False
                for rb, ra, osz in reversed(v_undo):
                    v_par[rb] = rb
                    v_sz[ra] = osz
                for item in reversed(e_undo):
                    if item[0] == "close":
                        _, ru, oop = item
                        e_open[ru] = oop
                    else:
                        _, rv, ru, oop = item
                        e_par[rv] = rv
                        e_sgn[rv] = 1
                        e_open[ru] = oop

        assign_new_tets(0)

    backtrack(0, 4 * n, 6 * n, 0)
    return valid_count, sorted(h1_set)


def verify_census_3dipoles_if_present():
    root = Path(__file__).resolve().parent
    p_17 = root / "exact-euler-sphere-probabilities-n1-7.json"
    p_neg = root / "sphere-negative-homology-n6-8-checkpoints.jsonl"
    p_m8 = root / "euler-matching-support-n8-pairings.json"
    p_c8 = root / "euler-matching-support-n8-checkpoints.jsonl"
    if not all(p.exists() for p in (p_17, p_neg, p_m8, p_c8)):
        print("[3/5] Saved N <= 8 checkpoint files not present; skipping optional census cross-check.")
        return

    print("[3/5] Cross-checking all 791 3-dipole reductions across saved N = 3..8 repository records...")
    d17 = json.loads(p_17.read_text())
    neg68 = {
        (r["N"], r["pairing"]): r
        for line in p_neg.read_text().splitlines()
        if line.strip()
        for r in [json.loads(line)]
    }
    meta8 = json.loads(p_m8.read_text())
    ckpt8 = {
        r["pairing"]: r
        for line in p_c8.read_text().splitlines()
        if line.strip()
        for r in [json.loads(line)]
    }

    by_sig = {}
    all_pairings = []
    for p in d17["pairings"]:
        n_v, pid, mates = p["N"], p["pairing"], p["face_mates"]
        sph = p["sphere_all"] > 0
        if sph:
            zhs = f2hs = qhs = True
        else:
            nr = neg68[(n_v, pid)]
            zhs = nr["counts"]["integral_homology_sphere"] > 0
            f2hs = nr["counts"]["mod2_homology_sphere"] > 0
            qhs = any(h["free_rank"] == 0 for h in nr["homology_histogram"])
        sig = multigraph_key_canonical(n_v, mates)
        by_sig[(n_v, sig)] = (pid, sph, zhs, f2hs, qhs)
        all_pairings.append((n_v, pid, mates, sph, zhs, f2hs, qhs))

    for p in meta8["pairings"]:
        n_v, pid, mates = 8, p["pairing"], p["face_mates"]
        sph = ckpt8[pid]["status"] == "supported"
        if sph:
            zhs = f2hs = qhs = True
        else:
            nr = neg68[(8, pid)]
            zhs = nr["counts"]["integral_homology_sphere"] > 0
            f2hs = nr["counts"]["mod2_homology_sphere"] > 0
            qhs = any(h["free_rank"] == 0 for h in nr["homology_histogram"])
        sig = multigraph_key_canonical(n_v, mates)
        by_sig[(n_v, sig)] = (pid, sph, zhs, f2hs, qhs)
        all_pairings.append((n_v, pid, mates, sph, zhs, f2hs, qhs))

    checked_3dipoles = 0
    neg_reductions = 0
    for n_v, pid, mates, sph, zhs, f2hs, qhs in all_pairings:
        if n_v <= 2:
            continue
        adj = [[0] * n_v for _ in range(n_v)]
        for h in range(4 * n_v):
            adj[h // 4][mates[h] // 4] += 1
        for u in range(n_v):
            for v in range(u + 1, n_v):
                if adj[u][v] == 3:
                    checked_3dipoles += 1
                    hu = next(4 * u + f for f in range(4) if mates[4 * u + f] // 4 != v)
                    hv = next(4 * v + f for f in range(4) if mates[4 * v + f] // 4 != u)
                    ext_u, ext_v = mates[hu], mates[hv]
                    keep = [w for w in range(n_v) if w not in (u, v)]
                    remap = {old: idx for idx, old in enumerate(keep)}
                    new_mates = [0] * (4 * (n_v - 2))
                    for old_w in keep:
                        nw = remap[old_w]
                        for f in range(4):
                            m_old = mates[4 * old_w + f]
                            target = ext_v if m_old == hu else (ext_u if m_old == hv else m_old)
                            new_mates[4 * nw + f] = 4 * remap[target // 4] + (target % 4)
                    sm_sig = multigraph_key_canonical(n_v - 2, new_mates)
                    _, sm_sph, sm_zhs, sm_f2hs, sm_qhs = by_sig[(n_v - 2, sm_sig)]
                    assert (sph, zhs, f2hs, qhs) == (sm_sph, sm_zhs, sm_f2hs, sm_qhs), (
                        f"Support mismatch on ({n_v}, {pid})"
                    )
                    if not sph:
                        neg_reductions += 1

    assert checked_3dipoles == 791
    print(f"      OK: verified all {checked_3dipoles} 3-dipoles across N = 3..8 (0 mismatches; {neg_reductions} sphere-negative reductions).")


def verify_section_3():
    print("[4/5] Verifying Lemmas 3.1, 3.2, 3.3 & Theorem 2 (pure-Python base seeds, Raney forests, caterpillar trees)...")
    t0 = time.time()

    # 1. Pure-Python verification of D_{6,75}, D_{7,182}, D_{6,95}:
    for name, n, fm, exp_aut, exp_e, exp_mass in (
        ("D_{6,75}", 6, D_6_75, 768, 96, 3),
        ("D_{7,182}", 7, D_7_182, 384, 192, 14),
        ("D_{6,95}", 6, D_6_95, 96, 328, 82),
    ):
        # Connected, 4-regular involution, 3-dipole-free:
        assert len(fm) == 4 * n and all(fm[fm[h]] == h and fm[h] != h for h in range(4 * n))
        adj = [[0] * n for _ in range(n)]
        for h in range(4 * n):
            adj[h // 4][fm[h] // 4] += 1
        assert all(adj[u][v] < 3 for u in range(n) for v in range(u + 1, n)), f"{name} has a 3-dipole!"
        aut_c, e_c, mass_c = compute_aut_and_euler_transitions(n, fm)
        assert (aut_c, e_c, mass_c) == (exp_aut, exp_e, exp_mass), f"{name}: {(aut_c, e_c, mass_c)}"

    # Direct rooted matching enumeration on N_0 = 6 for D_{6,75} and D_{6,95}:
    m_6_75 = find_all_rooted_matchings_for_graph(6, D_6_75)
    m_6_95 = find_all_rooted_matchings_for_graph(6, D_6_95)
    assert len(m_6_75) == 3 and len(m_6_95) == 82
    for mate in m_6_75 + m_6_95:
        L = len(mate)
        # Verify zero cyclic or linear 4-blocks:
        assert not any(mate[u] == (u + 2) % L and mate[(u + 1) % L] == (u + 3) % L for u in range(L))

    cnt_75, h1_75 = verify_seed_homology_pure_python(6, D_6_75)
    assert cnt_75 > 0 and h1_75 == [(1, ()), (2, ())]

    cnt_182, h1_182 = verify_seed_homology_pure_python(7, D_7_182)
    assert cnt_182 > 0 and h1_182 == [(1, ()), (1, (2,)), (1, (3,)), (2, ())]

    cnt_95, h1_95 = verify_seed_homology_pure_python(6, D_6_95)
    expected_h1_95 = [
        (0, (2,)),
        (0, (2, 2)),
        (0, (3,)),
        (0, (3, 3)),
        (0, (6,)),
        (0, (9,)),
        (0, (15,)),
        (1, ()),
        (1, (2,)),
        (1, (3,)),
    ]
    assert cnt_95 > 0 and h1_95 == expected_h1_95

    # 2. Raney forest bijection & linear 4-block confluence test:
    def reduce_linear_4blocks(mate):
        cur = list(mate)
        while True:
            found = next((u for u in range(len(cur) - 3) if cur[u] == u + 2 and cur[u + 1] == u + 3), -1)
            if found == -1:
                return tuple(cur)
            rem = [idx for idx in range(len(cur)) if not (found <= idx <= found + 3)]
            remap = {old: new for new, old in enumerate(rem)}
            cur = [remap[cur[old]] for old in rem]

    def generate_raney_matchings(mate0, m):
        def trees(sz):
            if sz == 1:
                return [((), (), ())]
            out = []
            for s1 in range(sz):
                for s2 in range(sz - s1):
                    s3 = sz - 1 - s1 - s2
                    for f1 in forests(s1, 1):
                        for f2 in forests(s2, 1):
                            for f3 in forests(s3, 1):
                                out.append((f1[0], f2[0], f3[0]))
            return out

        memo = {}

        def forests(tot, k):
            key = (tot, k)
            if key in memo:
                return memo[key]
            if k == 1:
                if tot == 0:
                    res = [((),)]
                else:
                    res = [
                        ((t1,) + rest[0],)
                        for fsz in range(1, tot + 1)
                        for t1 in trees(fsz)
                        for rest in forests(tot - fsz, 1)
                    ]
                memo[key] = res
                return res
            res = [
                f1 + fr
                for b0 in range(tot + 1)
                for f1 in forests(b0, 1)
                for fr in forests(tot - b0, k - 1)
            ]
            memo[key] = res
            return res

        def realize(tr, pos):
            ch = []
            pa1 = pos
            cur = pa1 + 1
            for sub in tr[0]:
                cs, cur = realize(sub, cur)
                ch.extend(cs)
            pb1 = cur
            cur = pb1 + 1
            for sub in tr[1]:
                cs, cur = realize(sub, cur)
                ch.extend(cs)
            pa2 = cur
            cur = pa2 + 1
            for sub in tr[2]:
                cs, cur = realize(sub, cur)
                ch.extend(cs)
            pb2 = cur
            ch.extend(((pa1, pa2), (pb1, pb2)))
            return ch, pb2 + 1

        L0 = len(mate0)
        res = []
        for ft in forests(m, L0):
            cur = 0
            pos_old = [0] * L0
            ins = []
            for g in range(L0):
                for tr in ft[g]:
                    cs, cur = realize(tr, cur)
                    ins.extend(cs)
                pos_old[g] = cur
                cur += 1
            m_out = [0] * cur
            for i, j in enumerate(mate0):
                m_out[pos_old[i]] = pos_old[j]
            for a, b in ins:
                m_out[a] = b
                m_out[b] = a
            res.append(tuple(m_out))
        return res

    # Test m = 1 on all 82 matchings of D_{6,95} (N = 8 -> 82 * 12 = 984 distinct matchings!)
    gen_95_m1 = []
    for m0 in m_6_95:
        sub = generate_raney_matchings(m0, 1)
        for g in sub:
            assert reduce_linear_4blocks(g) == m0
        gen_95_m1.extend(sub)
    assert len(gen_95_m1) == 82 * 12 and len(set(gen_95_m1)) == 82 * 12

    # Also test m = 1, 2 on all 3 matchings of D_{6,75} (N = 8 -> 3*12 = 36; N = 10 -> 3*114 = 342!)
    for m_step in (1, 2):
        expected_75 = 3 * (6 * math.comb(4 * m_step + 12, m_step)) // (2 * m_step + 6)
        gen_75 = []
        for m0 in m_6_75:
            sub = generate_raney_matchings(m0, m_step)
            for g in sub:
                assert reduce_linear_4blocks(g) == m0
            gen_75.extend(sub)
        assert len(gen_75) == expected_75 and len(set(gen_75)) == expected_75

    # 3. Caterpillar binary 3-dipole trees on D_{6,75} for m = 1..5 -> exact Fibonacci F_m!
    def insert_3dipole_on_half_edge(n_cur, fm_cur, h_a):
        h_b = fm_cur[h_a]
        u_new, v_new = n_cur, n_cur + 1
        fm_new = list(fm_cur) + [0] * 8
        fm_new[h_a] = 4 * u_new + 0
        fm_new[4 * u_new + 0] = h_a
        fm_new[h_b] = 4 * v_new + 0
        fm_new[4 * v_new + 0] = h_b
        for f in (1, 2, 3):
            fm_new[4 * u_new + f] = 4 * v_new + f
            fm_new[4 * v_new + f] = 4 * u_new + f
        return n_cur + 2, fm_new, u_new

    def build_caterpillar_graph(n0, fm0, h_edge, bits):
        # `bits` = (b_1, ..., b_{s-1}), total nodes m = len(bits) + 1 + sum(bits)
        n_cur, fm_cur, u_spine = insert_3dipole_on_half_edge(n0, fm0, h_edge)
        for b_j in bits:
            if b_j == 1:
                # Spawn leaf 3-dipole on parallel edge `4 * u_spine + 2`:
                n_cur, fm_cur, _ = insert_3dipole_on_half_edge(n_cur, fm_cur, 4 * u_spine + 2)
            # Spawn continuing spine child on parallel edge `4 * u_spine + 1`:
            n_cur, fm_cur, u_spine = insert_3dipole_on_half_edge(n_cur, fm_cur, 4 * u_spine + 1)
        return n_cur, fm_cur

    fib = {1: 1, 2: 1, 3: 2, 4: 3, 5: 5}
    for m_nodes in range(1, 6):
        caterpillar_canons = set()
        bit_tuples = []
        for s_len in range(1, m_nodes + 1):
            r_ones = m_nodes - s_len
            if 0 <= r_ones <= s_len - 1:
                for ones_pos in itertools.combinations(range(s_len - 1), r_ones):
                    bits = tuple(1 if idx in ones_pos else 0 for idx in range(s_len - 1))
                    bit_tuples.append(bits)
        assert len(bit_tuples) == fib[m_nodes]
        for bits in bit_tuples:
            nc, fmc = build_caterpillar_graph(6, D_6_75, 2, bits)  # edge 2 <-> 4 is non-loop (0 -- 1)
            assert nc == 6 + 2 * m_nodes
            caterpillar_canons.add(multigraph_key_canonical(nc, fmc))
        assert len(caterpillar_canons) == fib[m_nodes], f"Expected {fib[m_nodes]} non-isomorphic graphs at m={m_nodes}, got {len(caterpillar_canons)}"

    print(
        f"      OK: pure-Python seed H_1 verified in {time.time() - t0:.2f}s; "
        f"Raney counts (984, 36, 342) and Fibonacci caterpillar trees F_1..F_5 = (1,1,2,3,5) verified."
    )


# ==============================================================================
# SECTION 4: GIRTH / SPHERICAL 16-CELL METRIC WITNESS & SELF-LOOP BOUNDARY LAW
# ==============================================================================

def verify_section_4():
    print("[5/5] Verifying Theorem 3 (orientable self-loop dF_1 = +-dF_0 law and K_{4,4} right-angled 16-cell RP^3)...")

    # 1. All 3 orientable 1-tetrahedron self-loop gluings on +Delta = +(0, 1, 2, 3) pairing face 2 <-> face 3:
    #    With outward-oriented FACE_VERTS, d(0,1,2,3) = +F_0 + F_1 + F_2 + F_3.
    #    Orientation-reversing maps F_2 -> F_3 on +Delta are the 3 ODD permutations, giving F_3 = -F_2
    #    in C_2 and hence d(F_0) + d(F_1) = 0, i.e., d(F_1) == -d(F_0) identically!
    u_vs = FACE_VERTS[2]
    fv_vs = FACE_VERTS[3]
    for p in ODD_PERMS:
        v_img = tuple(fv_vs[k] for k in p)
        ep = list(range(6))
        es = [1] * 6

        def ef(x):
            s = 1
            while ep[x] != x:
                s *= es[x]
                x = ep[x]
            return x, s

        for i1, i2 in ((0, 1), (1, 2), (2, 0)):
            e1, s1 = EDGE_INDEX[(u_vs[i1], u_vs[i2])]
            e2, s2 = EDGE_INDEX[(v_img[i1], v_img[i2])]
            r1, sr1 = ef(e1)
            r2, sr2 = ef(e2)
            rel = s1 * s2 * sr1 * sr2
            if r1 != r2:
                ep[r2] = r1
                es[r2] = rel
            else:
                assert rel == 1

        def face_boundary_chain(f_idx):
            fvs = FACE_VERTS[f_idx]
            vec = Counter()
            for i1, i2 in ((0, 1), (1, 2), (2, 0)):
                ei, si = EDGE_INDEX[(fvs[i1], fvs[i2])]
                r, sr = ef(ei)
                vec[r] += si * sr
            return {k: v for k, v in vec.items() if v != 0}

        df0 = face_boundary_chain(0)
        df1 = face_boundary_chain(1)
        neg_df0 = {k: -v for k, v in df0.items()}
        assert df1 == neg_df0, f"Expected dF_1 == -dF_0 on self-loop {v_img}, got {df1} vs {neg_df0}"

    # 2. Construct the explicit 16-cell / Z_2 quotient triangulation of RP^3 on D = K_{4,4} (N = 8, V = 4, E = 12):
    #    The 16-cell in R^4 has 8 vertices (+-e_1, +-e_2, +-e_3, +-e_4) and 16 orthant 3-simplices
    #    (s_1 e_1, s_2 e_2, s_3 e_3, s_4 e_4) for s in {+1, -1}^4, whose dual graph is Q_4 (bipartite by prod(s_i))!
    #    Quotienting by the antipodal map (-I) identifies s with -s:
    #      - 8 vertices (+-e_i) -> V = 4 vertices {0, 1, 2, 3}!
    #      - 16 orthants -> N = 8 tetrahedra (represented by s in {+1, -1}^4 with s_1 = +1),
    #        with orientation sign eps(s) = s_1 * s_2 * s_3 * s_4 = s_2 * s_3 * s_4!
    #      - Flipping sign of coordinate k in {1, 2, 3, 4} flips parity, and modulo (-I) EVERY even-parity
    #        rep meets EVERY odd-parity rep across exactly ONE of its 4 faces -> dual graph is K_{4,4}!!
    orthants = [(1, s2, s3, s4) for s2 in (1, -1) for s3 in (1, -1) for s4 in (1, -1)]
    orth_id = {s: idx for idx, s in enumerate(orthants)}

    def canon_orth(s):
        return s if s[0] == 1 else tuple(-x for x in s)

    k44_pairs = []
    k44_maps = []
    k44_mates = [0] * 32
    for u, s in enumerate(orthants):
        for f in range(4):
            s_nb = list(s)
            s_nb[f] = -s_nb[f]
            v = orth_id[canon_orth(tuple(s_nb))]
            k44_mates[4 * u + f] = 4 * v + f
            if (4 * u + f) < (4 * v + f):
                k44_pairs.append((u, f, v, f))
                # Corner c of every orthant maps to vertex c in {0, 1, 2, 3}, so face f glues by identity FACE_VERTS[f]!
                k44_maps.append(FACE_VERTS[f])

    # Verify dual graph is simple bipartite K_{4,4} (girth 4):
    even_tets = {u for u, s in enumerate(orthants) if s[1] * s[2] * s[3] == 1}
    odd_tets = set(range(8)) - even_tets
    assert len(even_tets) == 4 and len(odd_tets) == 4
    for u in even_tets:
        nbs = {k44_mates[4 * u + f] // 4 for f in range(4)}
        assert nbs == odd_tets

    # Verify coherent orientation, all-S^2 octahedral links (8 triangles each), V=4, E=12, all edge degrees == 4, H_1 = Z_2!
    orth_eps = [s[0] * s[1] * s[2] * s[3] for s in orthants]
    for u, f, v, fv in k44_pairs:
        assert f == fv and orth_eps[u] == -orth_eps[v], "Orientation mismatch on K_{4,4} RP^3!"

    # Explicit edge-degree and 2D vertex-link check on K_{4,4} RP^3:
    e_uf = list(range(48))
    for (u, f, v, _), v_img in zip(k44_pairs, k44_maps):
        uvs = FACE_VERTS[f]
        for i1, i2 in ((0, 1), (1, 2), (2, 0)):
            e1, _ = EDGE_INDEX[(uvs[i1], uvs[i2])]
            e2, _ = EDGE_INDEX[(v_img[i1], v_img[i2])]
            r1, r2 = e_uf[6 * u + e1], e_uf[6 * v + e2]
            while r1 != e_uf[r1]:
                r1 = e_uf[r1]
            while r2 != e_uf[r2]:
                r2 = e_uf[r2]
            if r1 != r2:
                e_uf[r2] = r1
    e_deg = Counter()
    for x in range(48):
        r = x
        while r != e_uf[r]:
            r = e_uf[r]
        e_deg[r] += 1
    assert len(e_deg) == 12 and all(d == 4 for d in e_deg.values()), f"Unexpected edge degrees: {e_deg}"

    t_uf = list(range(32))
    lv_uf = list(range(128))
    t_eint_k = [0] * 32
    t_cnt_k = [1] * 32
    t_v2_k = [3] * 32

    def tfk(z):
        while t_uf[z] != z:
            z = t_uf[z]
        return z

    def lvfk(z):
        while lv_uf[z] != z:
            z = lv_uf[z]
        return z

    for (u, f, v, _), v_img in zip(k44_pairs, k44_maps):
        uvs = FACE_VERTS[f]
        for ic in range(3):
            T1, T2 = 4 * u + uvs[ic], 4 * v + v_img[ic]
            mlv = 0
            for jc in range(3):
                if jc != ic:
                    la, lb = lvfk(4 * T1 + uvs[jc]), lvfk(4 * T2 + v_img[jc])
                    if la != lb:
                        lv_uf[lb] = la
                        mlv += 1
            c1, c2 = tfk(T1), tfk(T2)
            if c1 == c2:
                t_eint_k[c1] += 1
                t_v2_k[c1] -= mlv
            else:
                t_uf[c2] = c1
                t_cnt_k[c1] += t_cnt_k[c2]
                t_eint_k[c1] += t_eint_k[c2] + 1
                t_v2_k[c1] += t_v2_k[c2] - mlv
    k_troots = sorted({tfk(z) for z in range(32)})
    assert len(k_troots) == 4
    for rc in k_troots:
        assert (t_cnt_k[rc], t_eint_k[rc], t_v2_k[rc]) == (8, 12, 6)  # octahedron: chi = 6 - 12 + 8 = 2!

    V_rp3, E_rp3, rk_rp3, inv_rp3 = compute_h1_cellular(8, k44_pairs, k44_maps)
    assert (V_rp3, E_rp3, rk_rp3, inv_rp3) == (4, 12, 0, (2,))
    print("      OK: all 3 orientable self-loop gluings satisfy dF_1 == -dF_0; K_{4,4} right-angled 16-cell quotient realizes RP^3 (V=4, E=12, deg=4, octahedral S^2 links, H_1=Z_2).")


def main():
    t_start = time.time()
    print("=== Standalone Verification: three-dipole-equivalence-and-euler-support-obstructions ===")
    verify_sections_1_and_2()
    verify_census_3dipoles_if_present()
    verify_section_3()
    verify_section_4()
    print(f"=== ALL CHECKS PASSED ({time.time() - t_start:.2f}s) ===")


if __name__ == "__main__":
    main()
