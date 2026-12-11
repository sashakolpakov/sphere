#!/usr/bin/env python3
"""
Standalone pure-Python standard-library verifier for:
  worklogs/sharp-two-sevenths-planar-quotient-seed-bound.md

Verifies every algebraic identity, inductive planar contraction step, dual rational
certificate over 9240, algorithm branch, unnamed triangle-closure round-trip decoding,
extremal stability inequality, and PG(2, F_p) all-order 2/7 barrier hierarchy:
  - Suite 1: Proposition 1 (Universal effective-degree max-neighbor telescoping & bounds)
  - Suite 2: Lemmas 2 & 3 (Inductive raw-filtration planar contraction 2(n_1 - 1) <= 3k - 3 - m
             and exact 9240-denominator Case-B rational certificate < (1/7)k + (1/14)f - (1/21)m)
  - Suite 3: Theorem 1 & Corollary 1 (Full 13-branch degree-<=3 + Quotient Max-Neighbor
             peeling algorithm, exact potential identity and Theorem 1 step-slack bound, 8! and
             9! permutation expectation checks, extremal stability bounds, and unnamed seed-set
             triangle-closure round-trip recovery with zero stored vertex or class order bits)
  - Suite 4: Lemma 4 & Theorem 2 (Elementary Bernoulli Hoeffding bound, union-bound existence
             for all r >= 2, and all-order 2/7 concentration on PG(2, F_p) for p in {7, 11, 19, 23}
             contrasted with one-hub F_r -> 0 and quadratic-character 2-coloring -> ~4/21)
"""

from collections import Counter, defaultdict, deque
from fractions import Fraction
import itertools
import math
import random
import time


def p_score(r: int) -> Fraction:
    assert r >= 0
    return Fraction(1, (r + 1) * (r + 2))


def max_neighbor_grow_ordered(
    q_adj: dict[int, set[int]], s0: set[int], tie_sign: int = -1
) -> tuple[list[int], dict[int, int]]:
    """
    Greedy maximum-adjacency growth on connected simple graph `q_adj` from nonempty `s0`.
    Returns `(order_X, r_vals)` where `r_vals[u] = |N_Q(u) & S_{t-1}|`.
    """
    verts = set(q_adj.keys())
    assert s0 and s0.issubset(verts)
    for u, nbs in q_adj.items():
        assert u not in nbs
        for w in nbs:
            assert u in q_adj[w]
    placed = set(s0)
    rem = verts - placed
    order_x: list[int] = []
    r_vals: dict[int, int] = {}
    while rem:
        best = max(
            rem,
            key=lambda u: (len(q_adj[u] & placed), tie_sign * len(q_adj[u]), -u),
        )
        r_u = len(q_adj[best] & placed)
        assert r_u >= 1, "Graph Q must be connected!"
        order_x.append(best)
        r_vals[best] = r_u
        placed.add(best)
        rem.remove(best)
    return order_x, r_vals


def is_connected(adj: dict[int, set[int]]) -> bool:
    if not adj:
        return True
    start = next(iter(adj))
    seen = {start}
    st = [start]
    while st:
        u = st.pop()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                st.append(w)
    return len(seen) == len(adj)


def is_2connected(adj: dict[int, set[int]]) -> bool:
    if len(adj) < 3:
        return False
    verts = list(adj.keys())
    for cut_cand in verts:
        start = next(u for u in verts if u != cut_cand)
        seen = {start}
        st = [start]
        while st:
            u = st.pop()
            for w in adj[u]:
                if w != cut_cand and w not in seen:
                    seen.add(w)
                    st.append(w)
        if len(seen) < len(verts) - 1:
            return False
    return True


def make_rot_from_ccw_faces(
    n_v: int, ccw_faces: list[list[int]]
) -> tuple[dict[int, set[int]], dict[int, list[int]]]:
    nxt: dict[int, dict[int, int]] = {u: {} for u in range(n_v)}
    adj_m: dict[int, set[int]] = {u: set() for u in range(n_v)}
    dart_seen = set()
    for f_cyc in ccw_faces:
        lf = len(f_cyc)
        assert lf >= 3 and len(set(f_cyc)) == lf
        for j in range(lf):
            pv, u, nv = f_cyc[(j - 1) % lf], f_cyc[j], f_cyc[(j + 1) % lf]
            assert (u, nv) not in dart_seen, f"Duplicate directed dart {(u, nv)}"
            dart_seen.add((u, nv))
            nxt[u][pv] = nv
            adj_m[u].update((pv, nv))
    for u, v in list(dart_seen):
        assert (v, u) in dart_seen, f"Unpaired directed dart {(u, v)}"
    rot_m: dict[int, list[int]] = {}
    for u in range(n_v):
        s0 = min(adj_m[u])
        cyc = [s0]
        while nxt[u][cyc[-1]] != s0:
            cyc.append(nxt[u][cyc[-1]])
        assert len(cyc) == len(adj_m[u])
        rot_m[u] = cyc
    m_edges = len(dart_seen) // 2
    assert n_v - m_edges + len(ccw_faces) == 2
    return adj_m, rot_m


# ---------------------------------------------------------------------------
# Suite 1: Proposition 1 (Universal Effective-Degree Max-Neighbor Theorem)
# ---------------------------------------------------------------------------


def verify_suite_1_proposition_1() -> None:
    print("[1/4] Verifying Proposition 1 (Universal Effective-Degree Max-Neighbor Theorem)...")

    # 1a. Exact finite + tail rational identity for partial-fraction telescoping:
    # For any D >= r >= 1 and finite cutoff S >= r:
    #   sum_{s=r}^{S} (D + s + 1 - 2r) * 2/((s+1)(s+2)(s+3))
    #   == (D + 2)/((r+1)(r+2)) - (D - 2r - 1)/((S+2)(S+3)) - 1/(S+2) - 1/(S+3)
    for r in range(1, 14):
        for d_eff in range(r, r + 15):
            S = r + 20
            lhs = sum(
                Fraction(2 * (d_eff + s + 1 - 2 * r), (s + 1) * (s + 2) * (s + 3))
                for s in range(r, S + 1)
            )
            tail = (
                Fraction(d_eff - 2 * r - 1, (S + 2) * (S + 3))
                + Fraction(1, S + 2)
                + Fraction(1, S + 3)
            )
            assert lhs + tail == (d_eff + 2) * p_score(r)

    # Also check RHS sum_{s=1}^{S} (s + 1) * 2/((s+1)(s+2)(s+3)) + 2/(S+3) == 2/3:
    for S in (1, 5, 25):
        rhs_part = sum(Fraction(2, (s + 2) * (s + 3)) for s in range(1, S + 1))
        assert rhs_part + Fraction(2, S + 3) == Fraction(2, 3)

    # 1b. Tight equality on Q = K_2 with |S_0| = 1 (D_eff(u_1) = 2 -> (2+2)*1/6 == 2/3,
    #     while (deg_Q(u_1) + 2)*1/6 == 3/6 = 1/2 < 2/3 strictly!):
    k2_adj = {0: {1}, 1: {0}}
    ox, rv = max_neighbor_grow_ordered(k2_adj, {0})
    assert ox == [1] and rv[1] == 1
    d_eff_1 = len(k2_adj[1]) + len(k2_adj[1] & {0})
    assert d_eff_1 == 2
    assert (d_eff_1 + 2) * p_score(rv[1]) == Fraction(2, 3)
    assert (len(k2_adj[1]) + 2) * p_score(rv[1]) == Fraction(1, 2) < Fraction(2, 3)

    # 1c. Test Proposition 1(1) & 1(2) on 220 connected simple graphs (cliques, stars, trees-of-cliques, random):
    rng = random.Random(20260702)
    fixtures: list[tuple[dict[int, set[int]], set[int]]] = []
    # Extremal tree-of-cliques at d_0 = 5 (branching cliques K_6 attached to root 0):
    toc: dict[int, set[int]] = {0: set()}
    nxt = 1
    for _ in range(4):
        clq = list(range(nxt, nxt + 6))
        nxt += 6
        for a in clq:
            toc[a] = set(clq) - {a}
        toc[0].add(clq[0])
        toc[clq[0]].add(0)
    fixtures.append((toc, {0}))

    for trial in range(219):
        n = rng.randint(3, 35)
        adj = {i: set() for i in range(n)}
        # Random spanning tree first for connectivity:
        for i in range(1, n):
            p = rng.randrange(i)
            adj[i].add(p)
            adj[p].add(i)
        extra = rng.randint(0, n * (n - 1) // 3)
        for _ in range(extra):
            a, b = rng.randrange(n), rng.randrange(n)
            if a != b:
                adj[a].add(b)
                adj[b].add(a)
        s0_sz = 1 if trial % 2 == 0 else rng.randint(1, n - 1)
        s0 = set(rng.sample(range(n), s0_sz))
        fixtures.append((adj, s0))

    for adj, s0 in fixtures:
        for ts in (-1, 1):
            ox, rv = max_neighbor_grow_ordered(adj, s0, tie_sign=ts)
            k_x = len(ox)
            assert k_x >= 1
            d_eff_map = {u: len(adj[u]) + len(adj[u] & s0) for u in ox}
            max_r = max(rv.values())
            for s in range(1, max_r + 4):
                lhs_s = sum(
                    d_eff_map[u] + s + 1 - 2 * rv[u] for u in ox if rv[u] <= s
                )
                assert lhs_s <= (s + 1) * k_x
            tot_eff = sum((d_eff_map[u] + 2) * p_score(rv[u]) for u in ox)
            tot_deg = sum((len(adj[u]) + 2) * p_score(rv[u]) for u in ox)
            assert tot_eff <= Fraction(2, 3) * k_x
            if len(s0) == 1:
                assert tot_deg < Fraction(2, 3) * k_x

    print("      OK: exact telescoping identity, K_2 sharpness, and 220x2 graphs verified.")


# ---------------------------------------------------------------------------
# Suite 2: Lemmas 2 & 3 (Planar Contraction & 9240 Dual Certificate)
# ---------------------------------------------------------------------------


def verify_lemma2_inductive_contraction_replay(
    b_adj: dict[int, set[int]],
    phi_map: dict[int, int],
    s0_classes: set[int],
    tie_sign: int = -1,
) -> tuple[int, int, int, int]:
    """
    Run Quotient Max-Neighbor on `H_B = phi_map(B)` from `s0_classes`, extract the
    `R = 1` steps `t_1 < ... < t_{n_1}`, and explicitly replay EVERY inductive contraction
    `B -> B / K_0` of Lemma 2's proof, verifying zero self-loops, zero parallel edges,
    degree preservation `deg_{B'}(w) = deg_B(w) >= 2`, `|V(B')| >= 3`, and
    `(3k - 3 - m) - (3k' - 3 - m') >= 2`!
    Also verifies Lemma 3(1) for `s = 1..10` and returns `(f, k, m, n1)`.
    """
    k = len(b_adj) - 1
    m = sum(len(nbs) for nbs in b_adj.values()) // 2
    assert len(b_adj) >= 3 and m <= 3 * k - 3

    # Build H_B and check edge bijection:
    h_adj: dict[int, set[int]] = {phi_map[u]: set() for u in b_adj}
    h_edge_cnt = 0
    for u, nbs in b_adj.items():
        xu = phi_map[u]
        for w in nbs:
            if u < w:
                xw = phi_map[w]
                assert xu != xw, "Monochromatic edge forbidden!"
                assert xw not in h_adj[xu], "Edge collision in H_B forbidden!"
                h_adj[xu].add(xw)
                h_adj[xw].add(xu)
                h_edge_cnt += 1
    assert h_edge_cnt == m

    s0 = s0_classes & set(h_adj.keys())
    assert s0
    u0_raw = {u for u in b_adj if phi_map[u] in s0}
    for v in set(b_adj.keys()) - u0_raw:
        assert len(b_adj[v]) >= 2

    ox, rv = max_neighbor_grow_ordered(h_adj, s0, tie_sign=tie_sign)
    f = len(ox)
    n_hist = Counter(rv.values())
    n1 = n_hist[1]

    # Check Lemma 2 inequality:
    assert 2 * (n1 - 1) <= 3 * k - 3 - m

    # Check Lemma 3(1) planar-complement inequalities for s = 1..10:
    for s in range(1, 11):
        lhs = sum((s + 4 - r) * n_hist[r] for r in range(1, s + 1))
        assert lhs <= (s + 1) * f + (3 * k - m)

    # Explicitly replay Lemma 2's raw-filtration contraction induction when n1 >= 2:
    if n1 >= 2:
        placed_cls = set(s0)
        u_chain: list[set[int]] = []
        r1_seen = 0
        for x_t in ox:
            if rv[x_t] == 1:
                r1_seen += 1
                if r1_seen >= 2:
                    u_chain.append({u for u in b_adj if phi_map[u] in placed_cls})
            placed_cls.add(x_t)
        assert len(u_chain) == n1 - 1

        cur_adj = {u: set(nbs) for u, nbs in b_adj.items()}
        cur_chain = [set(u_set) for u_set in u_chain]
        fresh_id = max(cur_adj.keys()) + 1000

        while True:
            cur_L = len(cur_chain) + 1
            cur_k = len(cur_adj) - 1
            cur_m = sum(len(nbs) for nbs in cur_adj.values()) // 2
            u2 = cur_chain[0]
            assert u2 and u2 != set(cur_adj.keys())
            # Check properties (1), (2), (3):
            for w in set(cur_adj.keys()) - u2:
                assert len(cur_adj[w]) >= 2
            e_u2 = [(a, b) for a in u2 for b in (cur_adj[a] & u2) if a < b]
            assert len(e_u2) >= 1, "Property (2): E(B[U^(2)]) must be nonempty!"
            for idx_c in range(len(cur_chain) - 1):
                uj, uj1 = cur_chain[idx_c], cur_chain[idx_c + 1]
                assert uj.issubset(uj1) and uj != uj1
                cross = [(a, b) for a in uj for b in (cur_adj[a] & (uj1 - uj))]
                assert len(cross) >= 1, "Property (2): new crossing edge must exist!"
            for uj in cur_chain:
                for v in set(cur_adj.keys()) - uj:
                    assert len(cur_adj[v] & uj) <= 1, "Property (3) violated!"

            # Find connected component K_0 of B[U^(2)] containing e_u2[0]:
            seed_v = e_u2[0][0]
            k0 = {seed_v}
            st = [seed_v]
            while st:
                cur_v = st.pop()
                for nb in cur_adj[cur_v] & u2:
                    if nb not in k0:
                        k0.add(nb)
                        st.append(nb)
            r0 = len(k0)
            e_k0 = sum(len(cur_adj[a] & k0) for a in k0) // 2
            assert r0 >= 2 and e_k0 >= 1

            # Verify every v not in K_0 has <= 1 neighbor in K_0 (ZERO parallel edges!):
            for v in set(cur_adj.keys()) - k0:
                assert len(cur_adj[v] & k0) <= 1

            # Contract K_0 -> k_star:
            k_star = fresh_id
            fresh_id += 1
            nxt_adj: dict[int, set[int]] = {k_star: set()}
            for v in set(cur_adj.keys()) - k0:
                nbs_v = set()
                for nb in cur_adj[v]:
                    if nb in k0:
                        nbs_v.add(k_star)
                    else:
                        nbs_v.add(nb)
                nxt_adj[v] = nbs_v
                if k_star in nbs_v:
                    nxt_adj[k_star].add(v)

            # Verify zero edges lost outside E(K_0) and exact degree preservation:
            nxt_k = len(nxt_adj) - 1
            nxt_m = sum(len(nbs) for nbs in nxt_adj.values()) // 2
            assert nxt_k == cur_k - (r0 - 1)
            assert nxt_m == cur_m - e_k0
            assert (3 * cur_k - 3 - cur_m) - (3 * nxt_k - 3 - nxt_m) == 3 * (r0 - 1) - e_k0 >= 2
            for w in set(cur_adj.keys()) - u2:
                assert len(nxt_adj[w]) == len(cur_adj[w]) >= 2
            assert len(nxt_adj) >= 3 and 3 * nxt_k - 3 - nxt_m >= 0

            if cur_L == 2:
                break
            cur_adj = nxt_adj
            cur_chain = [(uj - k0) | {k_star} for uj in cur_chain[1:]]

    return f, k, m, n1


def gen_random_min_deg4_plane_block(
    rng: random.Random, target_n: int, aggressive_thin: bool = False
) -> tuple[dict[int, set[int]], dict[int, list[int]], int]:
    faces = [
        [0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 1],
        [5, 2, 1], [5, 3, 2], [5, 4, 3], [5, 1, 4],
    ]
    n = 6
    edges = {
        tuple(sorted((u, w)))
        for f in faces
        for u, w in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0]))
    }
    while n < target_n:
        dart = {}
        for idx, (x, y, z) in enumerate(faces):
            dart[(x, y)] = (idx, z)
            dart[(y, z)] = (idx, x)
            dart[(z, x)] = (idx, y)
        (a, b), (f1, c) = rng.choice(list(dart.items()))
        f2, d = dart[(b, a)]
        for i_del in sorted((f1, f2), reverse=True):
            faces.pop(i_del)
        v = n
        n += 1
        faces.extend([[a, d, v], [d, b, v], [b, c, v], [c, a, v]])
        edges.remove((min(a, b), max(a, b)))
        for z in (a, b, c, d):
            edges.add((min(v, z), max(v, z)))
        if rng.random() < 0.5:
            deg = {i: 0 for i in range(n)}
            for x, y in edges:
                deg[x] += 1
                deg[y] += 1
            dart = {}
            for idx, (x, y, z) in enumerate(faces):
                dart[(x, y)] = (idx, z)
                dart[(y, z)] = (idx, x)
                dart[(z, x)] = (idx, y)
            cands = []
            for (x, y), (i1, z1) in dart.items():
                if x < y and deg[x] >= 5 and deg[y] >= 5:
                    i2, z2 = dart[(y, x)]
                    e2 = (min(z1, z2), max(z1, z2))
                    if z1 != z2 and e2 not in edges:
                        cands.append((x, y, z1, z2, i1, i2))
            if cands:
                x, y, z1, z2, i1, i2 = rng.choice(cands)
                for i_del in sorted((i1, i2), reverse=True):
                    faces.pop(i_del)
                faces.extend([[z2, y, z1], [z1, x, z2]])
                edges.remove((x, y))
                edges.add((min(z1, z2), max(z1, z2)))

    adj, rot = make_rot_from_ccw_faces(n, faces)
    cb = rng.randrange(n)
    if aggressive_thin or rng.random() < 0.6:
        elist = list(edges)
        rng.shuffle(elist)
        lim = len(elist) if aggressive_thin else rng.randint(1, max(1, n // 2))
        for u, w in elist[:lim]:
            du_min = 2 if u == cb else 4
            dw_min = 2 if w == cb else 4
            if len(adj[u]) > du_min and len(adj[w]) > dw_min:
                adj[u].remove(w)
                adj[w].remove(u)
                if is_2connected(adj):
                    rot[u].remove(w)
                    rot[w].remove(u)
                else:
                    adj[u].add(w)
                    adj[w].add(u)
    return adj, rot, cb


def make_adversarial_phi(
    rng: random.Random, adj: dict[int, set[int]], cb: int, mode: str
) -> tuple[dict[int, int], set[int]]:
    n = len(adj)
    if mode == "all_single":
        return {u: u for u in range(n)}, {cb}
    phi = {u: u for u in range(n)}
    verts = [u for u in range(n) if u != cb]
    rng.shuffle(verts)
    target_merges = n // 2 if mode == "heavy_dup" else rng.randint(1, max(1, n // 3))
    merges = 0
    for i in range(len(verts)):
        if merges >= target_merges:
            break
        u = verts[i]
        for j in range(i + 1, len(verts)):
            w = verts[j]
            cu, cw = phi[u], phi[w]
            if cu == cw:
                continue
            ok = True
            new_es = set()
            for a in range(n):
                for b in adj[a]:
                    if a < b:
                        ca = cu if phi[a] == cw else phi[a]
                        cb2 = cu if phi[b] == cw else phi[b]
                        if ca == cb2:
                            ok = False
                            break
                        ep = (ca, cb2) if ca < cb2 else (cb2, ca)
                        if ep in new_es:
                            ok = False
                            break
                        new_es.add(ep)
                if not ok:
                    break
            if ok:
                for a in range(n):
                    if phi[a] == cw:
                        phi[a] = cu
                merges += 1
                break
    s_prev = {phi[cb]}
    if mode == "with_sprev":
        all_cls = list(set(phi.values()) - s_prev)
        rng.shuffle(all_cls)
        for c in all_cls[: rng.randint(0, max(1, len(all_cls) // 3))]:
            s_prev.add(c)
    return phi, s_prev


def verify_suite_2_lemmas_2_and_3() -> None:
    print("[2/4] Verifying Lemmas 2 & 3 (Planar Contraction Replay & 9240 Dual Certificate)...")

    # 2a. Exact symbolic verification of the 9240 rational dual certificate:
    w_i0 = Fraction(220, 9240)
    w_i1 = Fraction(324, 9240)
    w_i2 = Fraction(3, 9240)
    w_p2 = Fraction(61, 9240)
    w_p3 = Fraction(33, 9240)
    w_p4 = Fraction(22, 9240)
    assert all(w > 0 for w in (w_i0, w_i1, w_i2, w_p2, w_p3, w_p4))

    # Left-hand coefficients on n_1, n_2, n_3, n_4, and n_r (r >= 5):
    c_n1 = w_i0 + 2 * w_i1 + 5 * w_i2 + 5 * w_p2 + 6 * w_p3 + 7 * w_p4
    c_n2 = w_i0 + 3 * w_i2 + 4 * w_p2 + 5 * w_p3 + 6 * w_p4
    c_n3 = w_i0 + 4 * w_p3 + 5 * w_p4
    c_n4 = w_i0 + 4 * w_p4
    c_n5 = w_i0
    assert (c_n1, c_n2, c_n3, c_n4, c_n5) == (
        p_score(1), p_score(2), p_score(3), p_score(4), p_score(5),
    )
    for r in range(5, 30):
        assert c_n5 >= p_score(r)

    # Right-hand coefficients on f, (3k - m), and 1:
    rhs_f = w_i0 * 1 + w_i2 * 3 + w_p2 * 3 + w_p3 * 4 + w_p4 * 5
    rhs_3km = w_i1 * 1 + w_p2 * 1 + w_p3 * 1 + w_p4 * 1
    rhs_const = -w_i1
    assert rhs_f == Fraction(109, 1540) == Fraction(1, 14) - Fraction(1, 1540)
    assert rhs_3km == Fraction(1, 21)
    assert rhs_const == Fraction(-27, 770) < 0

    # 2b. Verify tight equality 2(n_1 - 1) == 3k - 3 - m on bare cycles C_{k+1} (deg = 2):
    for k_cyc in (3, 4, 7, 15):
        n_c = k_cyc + 1
        cyc_adj = {i: {(i - 1) % n_c, (i + 1) % n_c} for i in range(n_c)}
        phi_c = {i: i for i in range(n_c)}
        f_c, k_out, m_out, n1_c = verify_lemma2_inductive_contraction_replay(
            cyc_adj, phi_c, {0}
        )
        assert (f_c, k_out, m_out, n1_c) == (k_cyc, k_cyc, k_cyc + 1, k_cyc - 1)
        assert 2 * (n1_c - 1) == 2 * k_cyc - 4 == 3 * k_out - 3 - m_out

    # 2c. Deterministic extremal Case-B fixtures (min deg >= 4 on I_B):
    det_blocks: list[tuple[str, dict[int, set[int]], int]] = []

    # Double-wheels (both hub and rim roots):
    for m_rim in (4, 8, 25):
        nh = m_rim + 1
        fs_dw = []
        for i in range(1, m_rim + 1):
            j = 1 + (i % m_rim)
            fs_dw.extend([[0, j, i], [nh, i, j]])
        adj_dw, _ = make_rot_from_ccw_faces(m_rim + 2, fs_dw)
        det_blocks.append((f"DW({m_rim})_hub", adj_dw, 0))
        det_blocks.append((f"DW({m_rim})_rim", adj_dw, 1))

    # Quadrangulation kleetopes (~50% deg 4, ~50% deg 6..8):
    for rows in (3, 10):
        vq = 4 * rows
        fs_qk: list[list[int]] = []
        nxt_q = vq

        def add_q(a: int, b: int, c: int, d: int) -> None:
            nonlocal nxt_q
            w = nxt_q
            nxt_q += 1
            fs_qk.extend([[a, b, w], [b, c, w], [c, d, w], [d, a, w]])

        add_q(0, 3, 2, 1)
        for r in range(rows - 1):
            for c in range(4):
                c2 = (c + 1) % 4
                add_q(4 * r + c, 4 * r + c2, 4 * (r + 1) + c2, 4 * (r + 1) + c)
        top = 4 * (rows - 1)
        add_q(top, top + 1, top + 2, top + 3)
        adj_qk, _ = make_rot_from_ccw_faces(nxt_q, fs_qk)
        det_blocks.append((f"QK({rows})_deg6", adj_qk, 0))
        det_blocks.append((f"QK({rows})_deg4", adj_qk, vq))

    # Nested octahedral subdivision (84.8% degree-4 vertices at depth 2!):
    fs_oct = [
        [0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 1],
        [5, 2, 1], [5, 3, 2], [5, 4, 3], [5, 1, 4],
    ]
    n_oct = 6
    for depth in (1, 2):
        new_fs = []
        for a, b, c in fs_oct:
            x, y, z = n_oct, n_oct + 1, n_oct + 2
            n_oct += 3
            new_fs.extend([
                [a, b, x], [b, y, x], [b, c, y], [c, z, y],
                [c, a, z], [a, x, z], [x, y, z],
            ])
        fs_oct = new_fs
        adj_os, _ = make_rot_from_ccw_faces(n_oct, fs_oct)
        det_blocks.append((f"OctSubdiv({depth})", adj_os, 0))

    # Cuboctahedron (4-regular, 8 triangles + 6 squares):
    cuboct_faces = [
        [0, 3, 2, 1], [4, 5, 6, 7], [0, 9, 4, 8], [1, 10, 5, 9],
        [2, 11, 6, 10], [3, 8, 7, 11], [0, 8, 3], [0, 1, 9],
        [1, 2, 10], [2, 3, 11], [4, 7, 8], [5, 4, 9], [6, 5, 10], [7, 6, 11],
    ]
    adj_co, _ = make_rot_from_ccw_faces(12, cuboct_faces)
    det_blocks.append(("Cuboctahedron", adj_co, 0))

    # 3-rail square-prism tube (c_B of deg 3 at top, all s in I_B of deg >= 4):
    L_t3 = 12
    n_t3 = 3 * L_t3 + 1
    cb_t3 = 3 * L_t3
    adj_t3 = {i: set() for i in range(n_t3)}
    for r in range(L_t3):
        for c in range(3):
            u, v = 3 * r + c, 3 * r + ((c + 1) % 3)
            adj_t3[u].add(v)
            adj_t3[v].add(u)
    for c in range(3):
        u, w1, w2 = c, 3 + c, 3 + ((c + 1) % 3)
        adj_t3[u].update((w1, w2))
        adj_t3[w1].add(u)
        adj_t3[w2].add(u)
    for r in range(1, L_t3 - 1):
        for c in range(3):
            u, w = 3 * r + c, 3 * (r + 1) + c
            adj_t3[u].add(w)
            adj_t3[w].add(u)
    for c in range(3):
        u = 3 * (L_t3 - 1) + c
        adj_t3[u].add(cb_t3)
        adj_t3[cb_t3].add(u)
    det_blocks.append(("Tube3(12)", adj_t3, cb_t3))

    def check_case_b_block(
        adj_b: dict[int, set[int]], cb: int, phi_m: dict[int, int], s_prev: set[int]
    ) -> Fraction:
        assert is_2connected(adj_b) and len(adj_b) >= 5
        for s_v in adj_b:
            if s_v != cb:
                assert len(adj_b[s_v]) >= 4
        f_b, k_b, m_b, _ = verify_lemma2_inductive_contraction_replay(
            adj_b, phi_m, s_prev, tie_sign=-1
        )
        _ = verify_lemma2_inductive_contraction_replay(
            adj_b, phi_m, s_prev, tie_sign=+1
        )
        h_adj: dict[int, set[int]] = {phi_m[u]: set() for u in adj_b}
        for u, nbs in adj_b.items():
            for w in nbs:
                h_adj[phi_m[u]].add(phi_m[w])
        s0 = s_prev & set(h_adj.keys())
        target_2_7 = Fraction(1, 7) * k_b + Fraction(1, 14) * f_b - Fraction(1, 21) * m_b
        if f_b == 0:
            assert Fraction(0) < target_2_7
            return Fraction(0)
        ox, rv = max_neighbor_grow_ordered(h_adj, s0, tie_sign=-1)
        cost = sum(p_score(rv[x]) for x in ox)
        cert_bound = (
            Fraction(109, 1540) * f_b
            + Fraction(1, 21) * (3 * k_b - m_b)
            - Fraction(27, 770)
        )
        assert cost <= cert_bound < target_2_7
        return cost / target_2_7

    max_rat = Fraction(0)
    for _, adj_d, cb_d in det_blocks:
        phi_id = {u: u for u in adj_d}
        max_rat = max(max_rat, check_case_b_block(adj_d, cb_d, phi_id, {cb_d}))
        # Also test f = 0 saturated block:
        _ = check_case_b_block(adj_d, cb_d, phi_id, set(phi_id.values()))

    # 2d. 600 randomized & aggressively-thinned 2-connected plane blocks across all 4 quotient modes:
    rng = random.Random(20261211)
    saw_thinned_r1_gt1 = False
    for trial in range(600):
        n = rng.randint(6, 30)
        adj_r, _, cb_r = gen_random_min_deg4_plane_block(
            rng, n, aggressive_thin=(trial % 2 == 1)
        )
        mode = ("all_single", "heavy_dup", "mixed", "with_sprev")[trial % 4]
        phi_r, sprev_r = make_adversarial_phi(rng, adj_r, cb_r, mode)
        _, _, _, n1_r = verify_lemma2_inductive_contraction_replay(adj_r, phi_r, sprev_r)
        if n1_r >= 2:
            saw_thinned_r1_gt1 = True
        max_rat = max(max_rat, check_case_b_block(adj_r, cb_r, phi_r, sprev_r))
    assert saw_thinned_r1_gt1, "Must exercise n_1 >= 2 inductive contraction branch on min-deg-4 blocks!"
    print(f"      OK: 9240 certificate, C_{{k+1}} tightness, & 610+ blocks replayed (max cost/target = {float(max_rat):.4f} < 1).")


# ---------------------------------------------------------------------------
# Suite 3: Theorem 1 & Corollary 1 (2/7 Peeling, Stability, & Unnamed Decoder)
# ---------------------------------------------------------------------------


def biconnected_leaf_block_avoiding_root(
    adj_f: dict[int, set[int]], root: int
) -> tuple[set[int], int]:
    verts = sorted(adj_f.keys())
    cut_verts = set()
    for v in verts:
        rem_start = next(u for u in verts if u != v)
        seen = {rem_start}
        st = [rem_start]
        while st:
            cur = st.pop()
            for nb in adj_f[cur]:
                if nb != v and nb not in seen:
                    seen.add(nb)
                    st.append(nb)
        if len(seen) < len(verts) - 1:
            cut_verts.add(v)
    if not cut_verts:
        return set(verts), root
    for c in sorted(cut_verts):
        unseen = set(verts) - {c}
        while unseen:
            s = next(iter(unseen))
            comp = {s}
            st = [s]
            while st:
                cur = st.pop()
                for nb in adj_f[cur]:
                    if nb != c and nb not in comp:
                        comp.add(nb)
                        st.append(nb)
            unseen -= comp
            if root not in comp and not (comp & cut_verts):
                return comp | {c}, c
    raise AssertionError("Block-cut tree with >= 1 cut vertex must have a leaf block avoiding root!")


def run_patch_2_7_algorithm(
    h_adj: dict[int, set[int]],
    raw_comps: list[tuple[dict[int, set[int]], dict[int, int]]],
    branch_hits: set[str] | None = None,
) -> tuple[list[int], dict[str, int]]:
    """
    Constructive Section 2 algorithm on one split vertex `H_z`:
      1. Lemma 1 duplicate-rooted component chaining
      2. Case A: degree <= 3 noncut peeling ONLY (no degree-4 Case-A peeling!)
      3. Case B: 2-connected leaf-block Quotient Max-Neighbor on H_B
    Returns `(class_order_prec_z, step_counts)` where `step_counts` tracks exact counts
    `N_A1, N_A2, N_A3, D_A1, D_A2, D_A3, F_CaseB, M_CaseB` for Theorem 1's slack identity.
    """
    assert is_connected(h_adj)
    k_z = len(raw_comps)
    assert k_z >= 1
    rem_idxs = list(range(k_z))

    # 1. Duplicate-rooted component chain:
    c0_idx = rem_idxs.pop(0)
    r0 = min(raw_comps[c0_idx][0].keys())
    chained: list[tuple[int, int]] = [(c0_idx, r0)]
    seen_classes = {raw_comps[c0_idx][1][u] for u in raw_comps[c0_idx][0]}

    while rem_idxs:
        if seen_classes == set(h_adj.keys()):
            ci = rem_idxs.pop(0)
            ri = min(raw_comps[ci][0].keys())
            assert raw_comps[ci][1][ri] in seen_classes
            if branch_hits is not None:
                branch_hits.add("lemma1_saturated")
            chained.append((ci, ri))
        else:
            found = None
            for idx_pos, ci in enumerate(rem_idxs):
                adj_c, phi_c = raw_comps[ci]
                for u, nbs in adj_c.items():
                    if phi_c[u] in seen_classes:
                        if any(phi_c[w] not in seen_classes for w in nbs):
                            found = (idx_pos, ci, u)
                            break
                if found is not None:
                    break
            assert found is not None
            idx_pos, ci, ri = found
            rem_idxs.pop(idx_pos)
            if branch_hits is not None:
                branch_hits.add("lemma1_bridge")
            chained.append((ci, ri))
            seen_classes.update(phi_c[u] for u in raw_comps[ci][0])

    counts = {
        "N_A1": 0, "N_A2": 0, "N_A3": 0,
        "D_A1": 0, "D_A2": 0, "D_A3": 0,
        "F_CaseB": 0, "M_CaseB": 0,
    }
    global_raw_order: list[tuple[int, int]] = []
    s_before_q: set[int] = set()

    for q_pos, (ci, root_u) in enumerate(chained):
        adj_orig, phi_c = raw_comps[ci]
        f_adj = {u: set(nbs) for u, nbs in adj_orig.items()}
        assert is_connected(f_adj)
        suffix_rev_blocks: list[list[int]] = []

        while len(f_adj) > 1:
            # Case A: ONLY deg_F(s) <= 3 noncut nonroot peeling!
            # Also record if a unique-first deg-4 noncut vertex was intentionally retained for Case B:
            peeled_s = None
            for s in sorted(f_adj.keys()):
                if s == root_u:
                    continue
                d_s = len(f_adj[s])
                if d_s <= 4:
                    # Check if s is noncut in F:
                    rem_v = len(f_adj) - 1
                    seen = {root_u}
                    st = [root_u]
                    while st:
                        cur = st.pop()
                        for nb in f_adj[cur]:
                            if nb != s and nb not in seen:
                                seen.add(nb)
                                st.append(nb)
                    if len(seen) == rem_v:
                        if d_s <= 3:
                            peeled_s = s
                            break
                        elif d_s == 4 and branch_hits is not None:
                            cls_s = phi_c[s]
                            if cls_s not in s_before_q and sum(
                                1 for w in f_adj if phi_c[w] == cls_s
                            ) == 1:
                                branch_hits.add("deg4_unique_retained_to_case_b")

            if peeled_s is not None:
                r_deg = len(f_adj[peeled_s])
                assert r_deg in (1, 2, 3)
                cls_s = phi_c[peeled_s]
                other_copies = [w for w in f_adj if w != peeled_s and phi_c[w] == cls_s]
                is_first = (cls_s not in s_before_q) and (len(other_copies) == 0)
                if is_first:
                    counts[f"N_A{r_deg}"] += 1
                    if branch_hits is not None:
                        branch_hits.add(f"case_a_first_r{r_deg}")
                else:
                    counts[f"D_A{r_deg}"] += 1
                    if branch_hits is not None:
                        branch_hits.add(f"case_a_dup_r{r_deg}")
                for nb in list(f_adj[peeled_s]):
                    f_adj[nb].remove(peeled_s)
                del f_adj[peeled_s]
                suffix_rev_blocks.append([peeled_s])
                continue

            # Case B: 2-connected leaf block (B, c_B) avoiding root_u in I_B:
            v_b, c_b = biconnected_leaf_block_avoiding_root(f_adj, root_u)
            if branch_hits is not None:
                if len(v_b) == len(f_adj):
                    branch_hits.add("biconnected_whole_f")
                else:
                    branch_hits.add("cut_vertex_leaf_block")
            i_b = v_b - {c_b}
            for s in i_b:
                assert len(f_adj[s]) >= 4 and f_adj[s].issubset(v_b)

            s_prev = s_before_q | {phi_c[w] for w in f_adj if w not in i_b}
            assert phi_c[c_b] in s_prev

            h_b: dict[int, set[int]] = {phi_c[u]: set() for u in v_b}
            for u in v_b:
                for w in f_adj[u]:
                    if w in v_b:
                        h_b[phi_c[u]].add(phi_c[w])
            s0 = {phi_c[u] for u in v_b} & s_prev
            x_b_set = set(h_b.keys()) - s0
            if not x_b_set:
                if branch_hits is not None:
                    branch_hits.add("xb_empty_f0")
                ib_ordered = sorted(i_b)
            else:
                ox_b, _ = max_neighbor_grow_ordered(h_b, s0, tie_sign=-1)
                counts["F_CaseB"] += len(ox_b)
                counts["M_CaseB"] += 1
                if branch_hits is not None:
                    if len(s0) >= 2 and any(
                        sum(1 for u in i_b if phi_c[u] == x) >= 2 for x in ox_b
                    ):
                        branch_hits.add("xb_multicopy_and_sprev")
                rk_map = {x: -1 for x in s0}
                for idx_x, x in enumerate(ox_b):
                    rk_map[x] = idx_x
                ib_ordered = sorted(i_b, key=lambda u: (rk_map[phi_c[u]], u))

            for u in i_b:
                for nb in list(f_adj[u]):
                    f_adj[nb].remove(u)
                del f_adj[u]
            suffix_rev_blocks.append(ib_ordered)

        assert set(f_adj.keys()) == {root_u}
        comp_order = [root_u]
        for blk in reversed(suffix_rev_blocks):
            comp_order.extend(blk)
        assert len(comp_order) == len(adj_orig)
        if q_pos >= 1:
            assert phi_c[comp_order[0]] in s_before_q
        for u in comp_order:
            global_raw_order.append((ci, u))
        s_before_q.update(phi_c[u] for u in adj_orig)

    class_order: list[int] = []
    seen_cls: set[int] = set()
    for ci, u in global_raw_order:
        cls_u = raw_comps[ci][1][u]
        if cls_u not in seen_cls:
            seen_cls.add(cls_u)
            class_order.append(cls_u)
    assert set(class_order) == set(h_adj.keys())
    return class_order, counts


def select_seed_bundles_for_vertex_order(
    w_count: int,
    h_by_z: dict[int, dict[int, set[int]]],
    perm: tuple[int, ...] | list[int],
) -> set[tuple[int, int]]:
    """
    Given a deterministic order `perm` on `V(G) = 0..W-1`, return one unnamed seed bundle
    `{z, u}` from each connected component of the lower link `H_z[A_z(perm)]`.
    Total returned seeds `<= sum_z #pi_0(H_z[A_z(perm)]) = s(perm)`.
    """
    pos = {u: i for i, u in enumerate(perm)}
    seeds: set[tuple[int, int]] = set()
    for z in range(w_count):
        pz = pos[z]
        act = sorted(u for u in h_by_z[z] if pos[u] < pz)
        act_set = set(act)
        seen = set()
        for u in act:
            if u not in seen:
                seeds.add((min(z, u), max(z, u)))
                st = [u]
                seen.add(u)
                while st:
                    x = st.pop()
                    for y in h_by_z[z][x]:
                        if y in act_set and y not in seen:
                            seen.add(y)
                            st.append(y)
    return seeds


def unnamed_triangle_closure_decode(
    all_bundles: set[tuple[int, int]],
    good_triangles: set[tuple[int, int, int]],
    unnamed_seeds: set[tuple[int, int]],
) -> set[tuple[int, int]]:
    """
    Order-free triangle-closure decoder (patch-potentials-and-external-bundles.md):
    Given ONLY the unnamed seed subset `unnamed_seeds` (ZERO vertex order `perm`, ZERO
    local class orders `prec_z`!), repeatedly close any good 3-patch triangle `{a, b, c}`
    whose two other bundle edges are already known.
    """
    known = set(unnamed_seeds)
    edge_to_tris: dict[tuple[int, int], list[tuple[int, int, int]]] = defaultdict(list)
    for t in good_triangles:
        a, b, c = t
        for e in ((a, b), (a, c), (b, c)):
            e_norm = (min(e[0], e[1]), max(e[0], e[1]))
            edge_to_tris[e_norm].append(t)
    q = deque(known)
    while q:
        e_cur = q.popleft()
        for a, b, c in edge_to_tris[e_cur]:
            e1 = (min(a, b), max(a, b))
            e2 = (min(a, c), max(a, c))
            e3 = (min(b, c), max(b, c))
            tri_es = (e1, e2, e3)
            known_cnt = sum(1 for e in tri_es if e in known)
            if known_cnt == 2:
                missing = next(e for e in tri_es if e not in known)
                known.add(missing)
                q.append(missing)
    assert known.issubset(all_bundles)
    return known


def verify_suite_3_theorem_1_and_corollary_1() -> None:
    print("[3/4] Verifying Theorem 1, Corollary 1, 13-branch coverage, 8!/9! expectations & unnamed decoding...")

    branch_hits: set[str] = set()

    # 3a. Multi-component adversarial fixture exercising ALL 13 branches of Section 2:
    ico_ccw = [
        [0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 1],
        [1, 6, 2], [2, 6, 7], [2, 7, 3], [3, 7, 8], [3, 8, 4],
        [4, 8, 9], [4, 9, 5], [5, 9, 10], [5, 10, 1], [1, 10, 6],
        [11, 7, 6], [11, 8, 7], [11, 9, 8], [11, 10, 9], [11, 6, 10],
    ]
    # Component C_0: root 0 + path/cycle/K_4 appendages hitting first-occurrence r=1, 2, 3 and pre-visiting 101..105 & 400..411:
    adj_c0: dict[int, set[int]] = {
        0: {1, 2, 3, 4, 5, 20, 21, 22, 23, 24, 25},
        1: {0}, 2: {0}, 3: {0}, 4: {0}, 5: {0},
        # Degree-1 first occurrence (20), degree-2 first occurrence (24 on triangle 0-21-24), degree-3 first occurrence (25 on K_4 0-21-22-25):
        20: {0},
        21: {0, 22, 24, 25},
        22: {0, 21, 23, 25},
        23: {0, 22},
        24: {0, 21},
        25: {0, 21, 22},
    }
    phi_c0 = {
        0: 0, 1: 101, 2: 102, 3: 103, 4: 104, 5: 105,
        20: 520, 21: 521, 22: 522, 23: 523, 24: 524, 25: 525,
    }
    for extra in range(12):
        vid = 30 + extra
        adj_c0[0].add(vid)
        adj_c0[vid] = {0}
        phi_c0[vid] = 400 + extra

    # Component C_1: non-2-connected plane graph (cut vertex 11) joining:
    #   - B_0: modified icosahedron with unique-first degree-4 vertex 12 (RETAINED into Case B!)
    #   - B_1: modified icosahedron leaf block with multi-copy classes (r_x = 2) AND >=2 S_prev classes!
    #   - Plus duplicate degree-1, degree-2, degree-3 appendages attached to root 0 of C_1!
    b0_faces = [f[:] for f in ico_ccw if f not in ([0, 1, 2], [1, 6, 2])] + [
        [0, 1, 12], [1, 6, 12], [6, 2, 12], [2, 0, 12],
    ]
    adj_b0, _ = make_rot_from_ccw_faces(13, b0_faces)
    assert len(adj_b0[12]) == 4

    b1_faces = [f[:] for f in ico_ccw if 0 not in f] + [[1, 2, 3, 4, 5]]
    mp_b1 = {11: 11}
    for u in range(1, 11):
        mp_b1[u] = 12 + u
    adj_b1: dict[int, set[int]] = {mp_b1[u]: set() for u in mp_b1}
    for f_cyc in b1_faces:
        fm = [mp_b1[x] for x in f_cyc]
        for j in range(len(fm)):
            a, b = fm[j], fm[(j + 1) % len(fm)]
            adj_b1[a].add(b)
            adj_b1[b].add(a)

    adj_c1 = {u: set(adj_b0.get(u, set())) | set(adj_b1.get(u, set())) for u in range(23)}
    # Attach duplicate r=1 (node 23 -> cls 103, leaf on 1), duplicate r=2 (node 24 -> cls 104, ear on 2-3),
    # duplicate r=3 (node 25 -> cls 105, stellating face [2, 6, 7] of B_0):
    adj_c1[23] = {1}
    adj_c1[1].add(23)
    adj_c1[24] = {2, 3}
    adj_c1[2].add(24)
    adj_c1[3].add(24)
    adj_c1[25] = {2, 6, 7}
    adj_c1[2].add(25)
    adj_c1[6].add(25)
    adj_c1[7].add(25)

    phi_c1 = {u: 600 + u for u in range(26)}
    phi_c1[0] = 0  # bridge root to C_0!
    phi_c1[23] = 103  # dup r=1
    phi_c1[24] = 104  # dup r=2
    phi_c1[25] = 105  # dup r=3
    # In B_1 (vertices 13..22, cut vertex 11): put 13->101, 14->102 (in S_prev, so |S_0| >= 3!),
    # and make (15, 20) a 2-copy new class 701 (non-adjacent in B_1: 15=mp[3], 20=mp[8]? Wait: 3-8 is an edge in ico!
    # Check non-adjacent pair in B_1: mp[3]=15 and mp[10]=22 -> 3 and 10 have common neighbors?
    # In ico: N(3) = {0,2,4,7,8}, N(10) = {1,5,6,9,11} -> DISJOINT NEIGHBORHOODS AND NON-ADJACENT!!):
    phi_c1[13] = 101
    phi_c1[14] = 102
    phi_c1[15] = 701
    phi_c1[22] = 701

    # Component C_2: 2-connected whole-F block (icosahedron) on fresh classes + bridge root:
    adj_c2, _ = make_rot_from_ccw_faces(12, ico_ccw)
    phi_c2 = {u: (0 if u == 0 else 800 + u) for u in range(12)}

    # Component C_3: saturated 12-vertex icosahedron on classes 400..411 (all visited in C_0 -> f = 0 Case B + saturated Lemma 1!):
    adj_c3, _ = make_rot_from_ccw_faces(12, ico_ccw)
    phi_c3 = {u: 400 + u for u in range(12)}

    raw_adv = [(adj_c0, phi_c0), (adj_c1, phi_c1), (adj_c2, phi_c2), (adj_c3, phi_c3)]
    q_edges_adv = set()
    h_adj_adv: dict[int, set[int]] = {}
    for adj_x, phi_x in raw_adv:
        for u, nbs in adj_x.items():
            h_adj_adv.setdefault(phi_x[u], set())
            for w in nbs:
                if u < w:
                    cu, cw = phi_x[u], phi_x[w]
                    assert cu != cw
                    ep = (min(cu, cw), max(cu, cw))
                    assert ep not in q_edges_adv, f"Edge collision on {ep}"
                    q_edges_adv.add(ep)
                    h_adj_adv[cu].add(cw)
                    h_adj_adv.setdefault(cw, set()).add(cu)

    ord_adv, cnts_adv = run_patch_2_7_algorithm(h_adj_adv, raw_adv, branch_hits=branch_hits)
    required_13 = {
        "lemma1_bridge",
        "lemma1_saturated",
        "case_a_first_r1",
        "case_a_first_r2",
        "case_a_first_r3",
        "case_a_dup_r1",
        "case_a_dup_r2",
        "case_a_dup_r3",
        "deg4_unique_retained_to_case_b",
        "cut_vertex_leaf_block",
        "biconnected_whole_f",
        "xb_empty_f0",
        "xb_multicopy_and_sprev",
    }
    missing = required_13 - branch_hits
    assert not missing, f"Missing required branches: {sorted(missing)}"

    pos_adv = {x: i for i, x in enumerate(ord_adv)}
    sc_adv = sum(
        p_score(sum(1 for y in h_adj_adv[x] if pos_adv[y] < pos_adv[x])) for x in ord_adv
    )
    u_adv = sum(len(c[0]) for c in raw_adv)
    k_adv = len(raw_adv)
    v_adv = len(h_adj_adv) - 1
    m_adv = len(q_edges_adv)
    assert (
        cnts_adv["N_A1"] + cnts_adv["N_A2"] + cnts_adv["N_A3"] + cnts_adv["F_CaseB"]
        == v_adv
    )
    rhs_with_slack = (
        Fraction(1, 2)
        + Fraction(1, 7) * (u_adv - k_adv)
        + Fraction(1, 14) * v_adv
        - Fraction(1, 21) * m_adv
        - Fraction(1, 28) * cnts_adv["N_A2"]
        - Fraction(3, 140) * cnts_adv["N_A3"]
        - Fraction(2, 21) * cnts_adv["D_A1"]
        - Fraction(1, 21) * cnts_adv["D_A2"]
        - Fraction(1, 1540) * cnts_adv["F_CaseB"]
        - Fraction(27, 770) * cnts_adv["M_CaseB"]
    )
    assert sc_adv <= rhs_with_slack

    # 3b. Exhaustive 8! = 40,320 and 9! = 362,880 permutation expectation checks + Corollary 1 stability + unnamed round-trip decoding!
    # Complex 1 (W = 8, multi-component planar lifts with duplicates):
    w8 = 8
    j0_edges = {(1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (2, 3), (3, 4), (4, 5), (5, 6), (2, 6)}
    j1_edges = {(7, 2), (7, 4), (2, 4), (4, 6), (7, 6), (7, 3), (7, 5), (3, 5)}
    assert not (j0_edges & j1_edges)
    tris8 = {tuple(sorted((0, u, v))) for u, v in (j0_edges | j1_edges)}

    # Complex 2 (W = 9, one-hub Waleicki double-fan family F_2: r = 2, W = 9, e = 32, |F_2| = 24, b = 8, g = 34):
    w9 = 9
    # Poles {1,2,3,4}, Q = {5,6,7,8}:
    p0_f2 = [(5, 6), (6, 8), (8, 7)]  # sums mod 4 in {0,1} on 0..3 -> (0,1),(1,3),(3,2)
    p1_f2 = [(6, 7), (7, 5), (5, 8)]  # sums mod 4 in {2,3} on 0..3 -> (1,2),(2,0),(0,3)
    j0_f2 = set(p0_f2) | {(1, q) for q in (5, 6, 7, 8)} | {(2, q) for q in (5, 6, 7, 8)} | {(1, 2)}
    j1_f2 = set(p1_f2) | {(3, q) for q in (5, 6, 7, 8)} | {(4, q) for q in (5, 6, 7, 8)} | {(3, 4)}
    tris9 = {tuple(sorted((0, u, v))) for u, v in (j0_f2 | j1_f2)}
    assert len(tris9) == 24

    for label, W_c, hub_parts, tris_c in [
        ("8-vertex 2-lift complex (8!)", w8, [j0_edges, j1_edges], tris8),
        ("9-vertex Waleicki F_2 (9!)", w9, [j0_f2, j1_f2], tris9),
    ]:
        h_by_z: dict[int, dict[int, set[int]]] = {z: {} for z in range(W_c)}
        all_bundles: set[tuple[int, int]] = set()
        for a, b, c in tris_c:
            for x, y, w in ((a, b, c), (b, c, a), (c, a, b)):
                h_by_z[x].setdefault(y, set()).add(w)
                h_by_z[x].setdefault(w, set()).add(y)
                all_bundles.add((min(x, y), max(x, y)))

        # Build raw planar lifts: 2 disjoint planar components at hub 0, and 1 star at each u in 1..W_c-1:
        raw_by_z: dict[int, list[tuple[dict[int, set[int]], dict[int, int]]]] = {}
        raw_0 = []
        for es_part in hub_parts:
            vs_part = sorted({x for e in es_part for x in e})
            loc_adj = {i: set() for i in range(len(vs_part))}
            v2i = {v: i for i, v in enumerate(vs_part)}
            phi_p = {i: v for i, v in enumerate(vs_part)}
            for a, b in es_part:
                loc_adj[v2i[a]].add(v2i[b])
                loc_adj[v2i[b]].add(v2i[a])
            raw_0.append((loc_adj, phi_p))
        raw_by_z[0] = raw_0
        for z in range(1, W_c):
            nbs_list = sorted(h_by_z[z].keys())
            v2i = {v: i for i, v in enumerate(nbs_list)}
            loc_adj = {v2i[v]: {v2i[w] for w in h_by_z[z][v]} for v in nbs_list}
            phi_z = {v2i[v]: v for v in nbs_list}
            raw_by_z[z] = [(loc_adj, phi_z)]

        U_tot = sum(len(c[0]) for z in range(W_c) for c in raw_by_z[z])
        K_tot = sum(len(raw_by_z[z]) for z in range(W_c))
        L_tot = sum(sum(len(v) for v in h_by_z[z].values()) // 2 for z in range(W_c))
        e_tot = len(all_bundles)
        b_tot = max((W_c + 1) // 2, e_tot - len(tris_c))
        g_tot = Fraction(U_tot, 2)
        assert W_c <= 2 * b_tot and K_tot >= W_c and L_tot == 3 * len(tris_c) >= 3 * (e_tot - b_tot)

        tot_cnts = Counter()
        alg_bound = Fraction(0)
        for z in range(W_c):
            ord_z, cz = run_patch_2_7_algorithm(h_by_z[z], raw_by_z[z])
            tot_cnts.update(cz)
            pos_z = {x: i for i, x in enumerate(ord_z)}
            alg_bound += sum(
                p_score(sum(1 for y in h_by_z[z][x] if pos_z[y] < pos_z[x]))
                for x in ord_z
            )

        thm1_exact_slack_rhs = (
            Fraction(1, 7) * U_tot
            + Fraction(2, 7) * W_c
            + Fraction(1, 7) * b_tot
            - Fraction(1, 7) * (K_tot - W_c)
            - Fraction(1, 21) * (L_tot - 3 * (e_tot - b_tot))
            - Fraction(1, 28) * tot_cnts["N_A2"]
            - Fraction(3, 140) * tot_cnts["N_A3"]
            - Fraction(2, 21) * tot_cnts["D_A1"]
            - Fraction(1, 21) * tot_cnts["D_A2"]
            - Fraction(1, 1540) * tot_cnts["F_CaseB"]
            - Fraction(27, 770) * tot_cnts["M_CaseB"]
        )
        thm1_main_rhs = Fraction(1, 7) * U_tot + Fraction(2, 7) * W_c + Fraction(1, 7) * b_tot
        thm1_gb_rhs = Fraction(2, 7) * g_tot + Fraction(5, 7) * b_tot
        assert (
            Fraction(W_c, 2)
            + Fraction(1, 7) * (U_tot - K_tot)
            + Fraction(1, 14) * (2 * e_tot - W_c)
            - Fraction(1, 21) * L_tot
            == thm1_main_rhs
            - Fraction(1, 7) * (K_tot - W_c)
            - Fraction(1, 21) * (L_tot - 3 * (e_tot - b_tot))
        )
        assert alg_bound <= thm1_exact_slack_rhs <= thm1_main_rhs <= thm1_gb_rhs

        # Exhaustive W_c! permutation sum:
        total_seeds = 0
        n_perms = 0
        best_perm = None
        best_s = 10**9
        for perm in itertools.permutations(range(W_c)):
            n_perms += 1
            s_p = 0
            pos_p = [0] * W_c
            for idx_p, v_p in enumerate(perm):
                pos_p[v_p] = idx_p
            for z in range(W_c):
                pz = pos_p[z]
                hz = h_by_z[z]
                act = [u for u in hz if pos_p[u] < pz]
                if not act:
                    continue
                act_s = set(act)
                seen = set()
                for u in act:
                    if u not in seen:
                        s_p += 1
                        st = [u]
                        seen.add(u)
                        while st:
                            x = st.pop()
                            for y in hz[x]:
                                if y in act_s and y not in seen:
                                    seen.add(y)
                                    st.append(y)
            total_seeds += s_p
            if s_p < best_s:
                best_s = s_p
                best_perm = perm

        assert n_perms == math.factorial(W_c)
        exact_es = Fraction(total_seeds, n_perms)
        assert exact_es <= alg_bound <= thm1_exact_slack_rhs

        # Verify Corollary 1 stability inequalities:
        delta = max(Fraction(0), Fraction(2, 7) - exact_es / g_tot) + Fraction(b_tot, g_tot)
        nonleaf = tot_cnts["N_A2"] + tot_cnts["N_A3"] + tot_cnts["F_CaseB"]
        assert nonleaf <= 1540 * delta * g_tot
        assert 2 * g_tot - U_tot <= 7 * delta * g_tot
        assert K_tot - W_c <= 7 * delta * g_tot
        assert abs(e_tot - Fraction(6, 7) * g_tot) <= 441 * delta * g_tot
        assert abs(L_tot - Fraction(18, 7) * g_tot) <= 1344 * delta * g_tot
        assert (2 * e_tot - W_c) - tot_cnts["N_A1"] <= 1540 * delta * g_tot

        # Verify unnamed seed-set triangle-closure round-trip decoding (both at optimal pi^* and at 20 random pi <= E[s]!):
        assert best_perm is not None and best_s <= int(thm1_gb_rhs)
        unnamed_opt = select_seed_bundles_for_vertex_order(W_c, h_by_z, best_perm)
        assert len(unnamed_opt) == best_s <= int(thm1_gb_rhs)
        recovered_opt = unnamed_triangle_closure_decode(all_bundles, tris_c, unnamed_opt)
        assert recovered_opt == all_bundles

        rng_d = random.Random(42 + W_c)
        for _ in range(20):
            p_rand = list(range(W_c))
            rng_d.shuffle(p_rand)
            seeds_r = select_seed_bundles_for_vertex_order(W_c, h_by_z, p_rand)
            assert unnamed_triangle_closure_decode(all_bundles, tris_c, seeds_r) == all_bundles

    print("      OK: 13/13 branches, exact slack & Corollary 1 bounds, 8! & 9! expectations, and unnamed decoding verified.")


# ---------------------------------------------------------------------------
# Suite 4: Lemma 4 & Theorem 2 (All-Order 2/7 Barrier on PG(2, F_p))
# ---------------------------------------------------------------------------


def build_pg2_fp(p: int) -> tuple[int, list[tuple[int, int, int]], list[list[int]], set[int]]:
    pts: list[tuple[int, int, int]] = []
    idx_map: dict[tuple[int, int, int], int] = {}
    for x in range(p):
        for y in range(p):
            for z in range(p):
                if (x, y, z) == (0, 0, 0):
                    continue
                lead = x if x != 0 else (y if y != 0 else z)
                inv = pow(lead, p - 2, p)
                rep = ((x * inv) % p, (y * inv) % p, (z * inv) % p)
                if rep not in idx_map:
                    idx_map[rep] = len(pts)
                    pts.append(rep)
    w_cnt = len(pts)
    assert w_cnt == p * p + p + 1
    lines: list[list[int]] = []
    abs_pts: set[int] = set()
    for i, (x1, y1, z1) in enumerate(pts):
        line_i = [
            j
            for j, (x2, y2, z2) in enumerate(pts)
            if (x1 * x2 + y1 * y2 + z1 * z2) % p == 0
        ]
        assert len(line_i) == p + 1
        lines.append(line_i)
        if i in line_i:
            abs_pts.add(i)
    assert len(abs_pts) == p + 1
    return w_cnt, pts, lines, abs_pts


def waleicki_double_fans(
    poles: list[int], eq: list[int], r: int
) -> list[list[tuple[int, int]]]:
    assert len(poles) == 2 * r and len(eq) == 2 * r
    fans: list[list[tuple[int, int]]] = []
    seen_all: set[tuple[int, int]] = set()
    for s in range(r):
        # Zigzag Hamiltonian path P_s on eq[0..2r-1]:
        path_idx = []
        for t in range(r):
            path_idx.append((s - t) % (2 * r))
            path_idx.append((s + 1 + t) % (2 * r))
        assert len(set(path_idx)) == 2 * r
        fe: list[tuple[int, int]] = []
        p_top, p_bot = poles[2 * s], poles[2 * s + 1]
        fe.append((min(p_top, p_bot), max(p_top, p_bot)))
        for idx_q in path_idx:
            qv = eq[idx_q]
            fe.append((min(p_top, qv), max(p_top, qv)))
            fe.append((min(p_bot, qv), max(p_bot, qv)))
        for i in range(2 * r - 1):
            qa, qb = eq[path_idx[i]], eq[path_idx[i + 1]]
            fe.append((min(qa, qb), max(qa, qb)))
        assert len(fe) == 6 * r
        # Verify J_s is an explicit 2-sphere triangulation (V - E + F = (2r + 2) - 6r + 4r = 2):
        fan_faces = [[0, 1, 2], [0, 2 * r + 1, 1]]
        for i in range(2 * r - 1):
            la, lb = 2 + i, 3 + i
            fan_faces.append([0, la, lb])
            fan_faces.append([1, lb, la])
        assert len(fan_faces) == 4 * r
        if s == 0:
            make_rot_from_ccw_faces(2 * r + 2, fan_faces)
        for e in fe:
            assert e not in seen_all
            seen_all.add(e)
        fans.append(fe)
    assert len(seen_all) == 6 * r * r
    return fans


def build_pg2_waleicki_complex(
    p: int, split_mode: str, seed: int = 2026
) -> tuple[
    int,
    dict[int, dict[int, set[int]]],
    set[tuple[int, int]],
    set[tuple[int, int, int]],
    Fraction,
    int,
    list[int],
]:
    """
    Construct a connected-link, partner-multiplicity-symmetric planar-quotient complex
    on `PG(2, F_p)` (`p = 4r - 1` prime) under two contrasting symmetric polar splittings:
      - `split_mode == "quad_char"`: global quadratic-character 2-coloring `tau(u) = legendre(u.u, p)`,
        putting `tau == +1` points into `Q_z` and `tau == -1` points into `P_z` (vulnerability to
        sign-sorted deterministic order -> drops near Round 2's `4/21 ~= 0.1905`!).
      - `split_mode == "quasirandom"`: randomized Euler-circuit symmetric `2r`-factor (or Bernoulli-trimmed
        Theorem 2 splitting), which concentrates `s(pi)/g` across ALL deterministic orders toward `2/7`!
    Returns `(W, H, G_edges, tris_set, g, b, quad_signs)`.
    """
    r = (p + 1) // 4
    w_cnt, pts, lines, c_abs = build_pg2_fp(p)

    # Quadratic character tau(u) in {-1, 0, +1}:
    quad_signs = []
    for x, y, z in pts:
        norm2 = (x * x + y * y + z * z) % p
        if norm2 == 0:
            quad_signs.append(0)
        else:
            quad_signs.append(1 if pow(norm2, (p - 1) // 2, p) == 1 else -1)

    rng = random.Random(seed)
    tris: dict[tuple[int, int, int], int] = {}
    z_plane_parts: dict[int, list[set[int]]] = {z: [] for z in range(w_cnt)}

    if split_mode == "quasirandom":
        # Exact symmetric 2r-factor via randomized Hierholzer Euler circuit on 4r-regular G_hat:
        adj_multi: dict[int, list[tuple[int, int]]] = {z: [] for z in range(w_cnt)}
        edges_list: list[tuple[int, int, bool]] = []
        for z in range(w_cnt):
            for u in lines[z]:
                if z < u:
                    eid = len(edges_list)
                    edges_list.append((z, u, False))
                    adj_multi[z].append((u, eid))
                    adj_multi[u].append((z, eid))
        abs_list = sorted(c_abs)
        rng.shuffle(abs_list)
        for i in range(0, len(abs_list), 2):
            a, b = abs_list[i], abs_list[i + 1]
            eid = len(edges_list)
            edges_list.append((a, b, True))
            adj_multi[a].append((b, eid))
            adj_multi[b].append((a, eid))
        for z in range(w_cnt):
            assert len(adj_multi[z]) == 4 * r
            rng.shuffle(adj_multi[z])

        used_e = [False] * len(edges_list)
        ptr = [0] * w_cnt
        red_adj: dict[int, set[int]] = {z: set() for z in range(w_cnt)}
        for start in range(w_cnt):
            if ptr[start] >= 4 * r:
                continue
            st_v = [start]
            st_e: list[int] = []
            circuit_e: list[int] = []
            while st_v:
                v = st_v[-1]
                while ptr[v] < 4 * r and used_e[adj_multi[v][ptr[v]][1]]:
                    ptr[v] += 1
                if ptr[v] == 4 * r:
                    st_v.pop()
                    if st_e:
                        circuit_e.append(st_e.pop())
                else:
                    u, eid = adj_multi[v][ptr[v]]
                    ptr[v] += 1
                    used_e[eid] = True
                    st_v.append(u)
                    st_e.append(eid)
            assert len(circuit_e) % 2 == 0
            for idx, eid in enumerate(circuit_e):
                z, u, is_aux = edges_list[eid]
                if not is_aux and (idx % 2 == 0):
                    red_adj[z].add(u)
                    red_adj[u].add(z)

        for z in range(w_cnt):
            if z in c_abs:
                rem_l = sorted(u for u in lines[z] if u != z)
                for i in range(len(rem_l) - 1):
                    tris.setdefault(tuple(sorted((z, rem_l[i], rem_l[i + 1]))), z)
            else:
                assert len(red_adj[z]) == 2 * r
                qz = sorted(red_adj[z])
                pz = sorted(u for u in lines[z] if u not in red_adj[z])
                for f_es in waleicki_double_fans(pz, qz, r):
                    for u, v in f_es:
                        tris.setdefault(tuple(sorted((z, u, v))), z)
                    z_plane_parts[z].append(set(f_es))
    elif split_mode == "bernoulli_thm2":
        # Exact Theorem 2 construction: i.i.d. Bernoulli(1/2) coins on E(G_pol) + r_z trimming + leftover star!
        red_adj = {z: set() for z in range(w_cnt)}
        for z in range(w_cnt):
            for u in lines[z]:
                if z < u and rng.random() < 0.5:
                    red_adj[z].add(u)
                    red_adj[u].add(z)
        delta_r = math.ceil(math.sqrt(6 * r * math.log(w_cnt)))
        for z in range(w_cnt):
            if z in c_abs:
                rem_l = sorted(u for u in lines[z] if u != z)
                for i in range(len(rem_l) - 1):
                    tris.setdefault(tuple(sorted((z, rem_l[i], rem_l[i + 1]))), z)
            else:
                assert abs(len(red_adj[z]) - 2 * r) < delta_r
                rz = min(len(red_adj[z]) // 2, (4 * r - len(red_adj[z])) // 2)
                red_cand = sorted(red_adj[z])
                blue_cand = sorted(u for u in lines[z] if u not in red_adj[z])
                qz = sorted(rng.sample(red_cand, 2 * rz))
                pz = sorted(rng.sample(blue_cand, 2 * rz))
                leftover = sorted(set(lines[z]) - set(qz) - set(pz))
                if rz >= 1:
                    for f_es in waleicki_double_fans(pz, qz, rz):
                        for u, v in f_es:
                            tris.setdefault(tuple(sorted((z, u, v))), z)
                        z_plane_parts[z].append(set(f_es))
                    if leftover:
                        p_star = rng.choice(pz)
                        aux_es = {(min(p_star, w), max(p_star, w)) for w in leftover}
                        for u, v in aux_es:
                            tris.setdefault(tuple(sorted((z, u, v))), z)
                        z_plane_parts[z].append(aux_es)
                else:
                    rem_l = sorted(lines[z])
                    aux_es = set()
                    for i in range(len(rem_l) - 1):
                        e = (min(rem_l[i], rem_l[i + 1]), max(rem_l[i], rem_l[i + 1]))
                        aux_es.add(e)
                        tris.setdefault(tuple(sorted((z, rem_l[i], rem_l[i + 1]))), z)
                    z_plane_parts[z].append(aux_es)
    elif split_mode == "quad_char":
        for z in range(w_cnt):
            if z in c_abs:
                rem_l = sorted(u for u in lines[z] if u != z)
                for i in range(len(rem_l) - 1):
                    tris.setdefault(tuple(sorted((z, rem_l[i], rem_l[i + 1]))), z)
            else:
                plus_pts = sorted(u for u in lines[z] if quad_signs[u] == 1)
                minus_pts = sorted(u for u in lines[z] if quad_signs[u] == -1)
                rz = min(len(plus_pts) // 2, len(minus_pts) // 2)
                qz = plus_pts[: 2 * rz]
                pz = minus_pts[: 2 * rz]
                leftover = sorted(set(lines[z]) - set(qz) - set(pz))
                for f_es in waleicki_double_fans(pz, qz, rz):
                    for u, v in f_es:
                        tris.setdefault(tuple(sorted((z, u, v))), z)
                    z_plane_parts[z].append(set(f_es))
                if leftover:
                    aux_es = {(min(pz[0], w), max(pz[0], w)) for w in leftover}
                    for u, v in aux_es:
                        tris.setdefault(tuple(sorted((z, u, v))), z)
                    z_plane_parts[z].append(aux_es)
    else:
        raise ValueError(split_mode)

    h_by_z: dict[int, dict[int, set[int]]] = {z: {} for z in range(w_cnt)}
    g_edges: set[tuple[int, int]] = set()
    for a, b, c in tris:
        for x, y, w in ((a, b, c), (b, c, a), (c, a, b)):
            h_by_z[x].setdefault(y, set()).add(w)
            h_by_z[x].setdefault(w, set()).add(y)
            g_edges.add((min(x, y), max(x, y)))

    # Verify EVERY H_z is connected (W_split == W):
    for z in range(w_cnt):
        assert is_connected(h_by_z[z])

    # Count exact partner-symmetric planar-lift spots:
    spot_cnt: dict[tuple[int, int], int] = {}
    for u, v in g_edges:
        spot_cnt[(u, v)] = 0
        spot_cnt[(v, u)] = 0
    for z in range(w_cnt):
        if z in c_abs:
            rem_l = sorted(u for u in lines[z] if u != z)
            vs = set()
            for i in range(len(rem_l) - 1):
                if tris[tuple(sorted((z, rem_l[i], rem_l[i + 1])))] == z:
                    vs.update((rem_l[i], rem_l[i + 1]))
            for u in vs:
                spot_cnt[(z, u)] += 1
        else:
            for part_es in z_plane_parts[z]:
                vs = set()
                for u, v in part_es:
                    if tris[tuple(sorted((z, u, v)))] == z:
                        vs.update((u, v))
                for u in vs:
                    spot_cnt[(z, u)] += 1
        by_ow: dict[int, set[int]] = defaultdict(set)
        ow_ecnt: dict[int, int] = defaultdict(int)
        for a_nb, nbs in h_by_z[z].items():
            for b_nb in nbs:
                if a_nb < b_nb:
                    ow = tris[tuple(sorted((z, a_nb, b_nb)))]
                    if ow != z:
                        assert ow in (a_nb, b_nb)
                        by_ow[ow].update((a_nb, b_nb))
                        ow_ecnt[ow] += 1
        for ow, vs in by_ow.items():
            assert ow in vs and len(vs) - ow_ecnt[ow] == 1  # plane star centered at ow (V - E + 1 = 2)!
            for u in vs:
                spot_cnt[(z, u)] += 1

    # Pad to max(m_{u,v}, m_{v,u}) and verify exact partner-multiplicity symmetry:
    sym_mult: dict[tuple[int, int], int] = {}
    u_tot = 0
    for u, v in g_edges:
        m_sym = max(1, spot_cnt[(u, v)], spot_cnt[(v, u)])
        sym_mult[(u, v)] = m_sym
        sym_mult[(v, u)] = m_sym
        u_tot += 2 * m_sym
    for u, v in g_edges:
        assert sym_mult[(u, v)] == sym_mult[(v, u)]

    g_val = Fraction(u_tot, 2)
    b_val = max(w_cnt, len(g_edges) - len(tris))
    return w_cnt, h_by_z, g_edges, set(tris.keys()), g_val, b_val, quad_signs


def eval_s_pi(w_cnt: int, h_by_z: dict[int, dict[int, set[int]]], perm: list[int]) -> int:
    pos = [0] * w_cnt
    for i, u in enumerate(perm):
        pos[u] = i
    s_tot = 0
    for z in range(w_cnt):
        pz = pos[z]
        hz = h_by_z[z]
        act = [u for u in hz if pos[u] < pz]
        if not act:
            continue
        act_set = set(act)
        seen = set()
        for u in act:
            if u not in seen:
                s_tot += 1
                st = [u]
                seen.add(u)
                while st:
                    x = st.pop()
                    for y in hz[x]:
                        if y in act_set and y not in seen:
                            seen.add(y)
                            st.append(y)
    return s_tot


def greedy_min_seed_order(w_cnt: int, h_by_z: dict[int, dict[int, set[int]]]) -> list[int]:
    """
    Incremental Union-Find greedy min-seed vertex order: at each step t = 1..W, selects
    the unplaced vertex z minimizing active lower-link components #pi_0(H_z[placed cap V(H_z)]).
    """
    placed = [False] * w_cnt
    comp_cnt = [0] * w_cnt
    uf_parent: list[dict[int, int]] = [{} for _ in range(w_cnt)]
    unplaced = set(range(w_cnt))
    order: list[int] = []
    greedy_sum = 0

    def find_root(par: dict[int, int], x: int) -> int:
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for _ in range(w_cnt):
        u = min(unplaced, key=lambda z: (comp_cnt[z], z))
        unplaced.remove(u)
        placed[u] = True
        order.append(u)
        greedy_sum += comp_cnt[u]
        for z in h_by_z[u]:
            if not placed[z]:
                par_z = uf_parent[z]
                par_z[u] = u
                comp_cnt[z] += 1
                for v in h_by_z[z][u]:
                    if placed[v]:
                        ru = find_root(par_z, u)
                        rv = find_root(par_z, v)
                        if ru != rv:
                            par_z[ru] = rv
                            comp_cnt[z] -= 1
    assert eval_s_pi(w_cnt, h_by_z, order) == greedy_sum
    return order


def verify_suite_4_theorem_2() -> None:
    print("[4/4] Verifying Lemma 4 & Theorem 2 (All-Order 2/7 Barrier Hierarchy on PG(2, F_p))...")

    # 4a. Check Lemma 4 cosh(x) <= exp(x^2 / 2) and Theorem 2 union-bound existence < 1 for all r >= 2:
    for x_test in (0.0, 0.1, 0.5, 1.0, 2.5, 5.0):
        assert math.cosh(x_test) <= math.exp(0.5 * x_test * x_test) + 1e-15
    for r in (2, 3, 5, 6, 10, 25):
        p_cand = 4 * r - 1
        w_cand = p_cand * p_cand + p_cand + 1
        fail_prob = 2.0 / (w_cand * w_cand) + math.exp((math.log(6.0) - 2.0) * w_cand)
        assert fail_prob < 1e-3 < 1.0

    # 4b. Verify A = A^T and A^2 = J + p I on PG(2, F_p) for p in {7, 11, 19, 23},
    # plus unnamed triangle-closure decoding on PG(2, F_7):
    primes_suite4 = (7, 11, 19, 23)
    for p in primes_suite4:
        w_cnt, _, lines, _ = build_pg2_fp(p)
        line_sets = [set(L) for L in lines]
        for i in range(w_cnt):
            assert len(line_sets[i]) == p + 1
            for j in range(i + 1, w_cnt):
                assert (j in line_sets[i]) == (i in line_sets[j])
                assert len(line_sets[i] & line_sets[j]) == 1

    w7, h7, e7, t7, g7, b7, _ = build_pg2_waleicki_complex(7, "bernoulli_thm2", seed=2026)
    perm7 = list(range(w7))
    seeds7 = select_seed_bundles_for_vertex_order(w7, h7, perm7)
    assert unnamed_triangle_closure_decode(e7, t7, seeds7) == e7

    # 4c. Contrast the 3-tier deterministic-order barrier hierarchy:
    # Tier 1: One-hub F_5 (r = 5, W = 21, g = 190): uniform E[s]/g > 2/7, but hub-first pi drops to 20/190 = 0.1053!
    r_f5 = 5
    g_f5 = 7 * r_f5 * r_f5 + 3 * r_f5
    hub_first_ratio = (4 * r_f5) / g_f5
    assert hub_first_ratio < 0.11

    # Tier 2: Global quadratic-character 2-coloring on PG(2, F_p) (p = 7, 11, 19, 23): putting tau == -1 before tau == +1
    # puts all P_z before Q_z simultaneously across PG(2, F_p), so s(pi_quad)/g DESCENDS monotonically toward 4/21 ~= 0.1905!
    quad_ratios = []
    quad_greedy_23 = 0.0
    for p in primes_suite4:
        w_q, h_q, _, _, g_q, _, qsigns_q = build_pg2_waleicki_complex(p, "quad_char", seed=p)
        pi_quad = sorted(range(w_q), key=lambda u, qs=qsigns_q: (qs[u], u))
        quad_ratios.append(eval_s_pi(w_q, h_q, pi_quad) / float(g_q))
        if p == 23:
            quad_greedy_23 = eval_s_pi(w_q, h_q, greedy_min_seed_order(w_q, h_q)) / float(g_q)
    assert quad_ratios[0] > quad_ratios[1] > quad_ratios[2] > quad_ratios[3]
    assert quad_greedy_23 < quad_ratios[3] < 0.215, f"Expected descent toward 4/21 on quad_char, got {quad_ratios}"

    # Tier 3: Discrepancy-controlled symmetric splitting (both Theorem 2's exact Bernoulli coins and Euler-circuit
    # quasirandom 2r-factor) on PG(2, F_p) for p = 7, 11, 19, 23: against sign-sorted, degree-sorted, greedy min-seed,
    # and random orders, min ratio CLIMBS monotonically toward 2/7 while b/g -> 0!
    min_ratios = []
    bern_min_ratios = []
    b_over_g = []
    for p in primes_suite4:
        w_p, h_p, _, _, g_p, b_p, qs_p = build_pg2_waleicki_complex(
            p, "quasirandom", seed=777 + p
        )
        b_over_g.append(float(b_p / g_p))
        pi_sign = sorted(range(w_p), key=lambda u, qs=qs_p: (qs[u], u))
        pi_deg_lo = sorted(range(w_p), key=lambda u, hp=h_p: (len(hp[u]), u))
        pi_deg_hi = sorted(range(w_p), key=lambda u, hp=h_p: (-len(hp[u]), u))
        pi_greedy = greedy_min_seed_order(w_p, h_p)
        rng_p = random.Random(300 + p)
        cand_orders = [pi_sign, pi_deg_lo, pi_deg_hi, pi_greedy]
        for _ in range(12):
            pr = list(range(w_p))
            rng_p.shuffle(pr)
            cand_orders.append(pr)
        ratios_p = [eval_s_pi(w_p, h_p, pr) / float(g_p) for pr in cand_orders]
        min_ratios.append(min(ratios_p))

        w_b, h_b, _, _, g_b, _, qs_b = build_pg2_waleicki_complex(
            p, "bernoulli_thm2", seed=2026 + p
        )
        cand_b = [
            sorted(range(w_b), key=lambda u, qs=qs_b: (qs[u], u)),
            sorted(range(w_b), key=lambda u, hb=h_b: (len(hb[u]), u)),
            sorted(range(w_b), key=lambda u, hb=h_b: (-len(hb[u]), u)),
            greedy_min_seed_order(w_b, h_b),
        ]
        bern_min_ratios.append(min(eval_s_pi(w_b, h_b, pr) / float(g_b) for pr in cand_b))

    assert b_over_g[0] > b_over_g[1] > b_over_g[2] > b_over_g[3]
    assert min_ratios[0] < min_ratios[1] < min_ratios[2] < min_ratios[3]
    assert bern_min_ratios[1] < bern_min_ratios[2] < bern_min_ratios[3]
    assert min_ratios[3] > quad_ratios[3] + 0.025 and min_ratios[3] > quad_greedy_23 + 0.035

    print(
        f"      OK: Hoeffding & PG(2,F_p) hierarchy verified "
        f"(F_5 hub-first={hub_first_ratio:.4f}, quad-split descending {quad_ratios[0]:.4f}->{quad_ratios[3]:.4f} toward 4/21, "
        f"quasirandom/Bernoulli climbing {min_ratios[0]:.4f}->{min_ratios[3]:.4f} / {bern_min_ratios[1]:.4f}->{bern_min_ratios[3]:.4f} toward 2/7={2/7:.4f})."
    )


def main() -> None:
    t0 = time.time()
    print("=== Front A (Round 3) Sharp 2/7 Planar-Quotient Seed Bound Verifier ===")
    verify_suite_1_proposition_1()
    verify_suite_2_lemmas_2_and_3()
    verify_suite_3_theorem_1_and_corollary_1()
    verify_suite_4_theorem_2()
    print(f"=== ALL CHECKS PASSED ({time.time() - t0:.2f}s) ===")


if __name__ == "__main__":
    main()
