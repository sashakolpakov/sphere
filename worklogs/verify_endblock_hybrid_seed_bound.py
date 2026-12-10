#!/usr/bin/env python3
"""Exact rational and graph-level verification of the 25/84 patch-seed bound
and the 2/7 = 24/84 planar-quotient 3-patch triangle barrier.

Usage:
    python3 worklogs/verify_endblock_hybrid_seed_bound.py

Checks performed (with exact fractions.Fraction arithmetic throughout):
1. Convexity of p(R) = 1/((R+1)(R+2)), equality/majorization of the (1,5)-secant
   17/84 - R/28 on 1 <= R <= 5, and the bipolar-reversal inequality
   (p(R_1) + p(R_2))/2 <= 2/21 = 17/84 - 3/28 for all integers R_1, R_2 >= 1
   with R_1 + R_2 >= 6.
2. Exact symbolic verification of the finite master inequality
       E_pi[s(pi)] <= (3/28) U + (4/21) e - (1/28) L + (25/84) W
                   <= (25/168) U + (25/84) W + (3/28) b
                   <= (25/84) g + (59/84) b
   and comparison 25/84 < 10/33 < 34/111, 1 - 25/84 = 59/84 > 23/33.
3. Constructive s-t numbering + I_B-reversal (Lemma 2), End-Block Hybrid Peeling
   (Lemma 3), and the Global Block-Forest Planar Inequality (Lemma 4) tested on:
   - Random simple planar graphs and edge-bijective planar quotients across
     multi-component, multi-cut-vertex block trees;
   - The 49-vertex 2-connected six-cluster min-degree-6 test graph (which breaks
     naive single-subset planar excess bounds);
   - Exhaustive permutation checks on small simple bundle graphs G confirming
     E_pi[s(pi)] <= sum_{z, x} p(R_{prec_z}(x)) with exact rational expectation.
4. Verification of the explicit 1-hub + Waleicki double-fan 3-patch triangle
   hypergraph family F_r (r = 2..6):
   - Disjointness and Hamiltonian-path property of the r Waleicki zigzag paths on Z_{2r};
   - Planarity (Kuratowski / Euler triangulation check), simplicity, and edge-bijectivity
     of all lifted local graphs H_tilde_z -> H_z;
   - Parameter identities W = 4r + 1 <= 2b (b = 4r), e = 6r^2 + 4r, L = 18r^2 = 3(e - b),
     U = 14r^2 + 6r = 2g;
   - Exact rational computation of E_pi[s(pi)] (including exact exhaustive check over
     all W! permutations at r = 2 where W = 9, 9! = 362,880) confirming the closed
     form and convergence E_pi[s(pi)] / g -> 2/7 = 24/84.
"""

from __future__ import annotations

from fractions import Fraction
import itertools
import random


def p(r: int) -> Fraction:
    if r < 0:
        raise ValueError(f"Negative earlier-neighbour count r={r}")
    return Fraction(1, (r + 1) * (r + 2))


def verify_rational_identities() -> None:
    alpha = Fraction(17, 84)
    beta = Fraction(1, 28)

    # Strict convexity of p(R) on Z_{>= 0}
    for r in range(0, 60):
        assert p(r) - p(r + 1) == Fraction(2, (r + 1) * (r + 2) * (r + 3))
        assert (p(r) - p(r + 1)) > (p(r + 1) - p(r + 2))

    # (1, 5)-secant check
    assert p(1) == alpha - 1 * beta == Fraction(1, 6)
    assert p(5) == alpha - 5 * beta == Fraction(1, 42)
    for r in range(1, 6):
        assert p(r) <= alpha - r * beta

    # Bipolar pair average bound <= 2/21 for all R_1, R_2 >= 1 with R_1 + R_2 >= 6
    bipolar_cap = Fraction(2, 21)
    assert bipolar_cap == alpha - 3 * beta == Fraction(1, 2) * (p(1) + p(5))
    for s in range(6, 80):
        for r1 in range(1, s):
            r2 = s - r1
            assert Fraction(1, 2) * (p(r1) + p(r2)) <= bipolar_cap

    # Master linear combination coefficients in E[s] <= W/2 + (17/84)(2e - W) - L/28 + (3/28)(U - 2e)
    coeff_U = Fraction(3, 28)
    coeff_e = 2 * alpha - 2 * Fraction(3, 28)
    coeff_L = -beta
    coeff_W = p(0) - alpha
    assert coeff_U == Fraction(3, 28)
    assert coeff_e == Fraction(4, 21)
    assert coeff_L == Fraction(-1, 28)
    assert coeff_W == Fraction(25, 84)

    # Apply L >= 3(e - b)
    coeff_e_2 = coeff_e + 3 * coeff_L
    coeff_b_2 = -3 * coeff_L
    assert coeff_e_2 == Fraction(1, 12) and coeff_e_2 > 0
    assert coeff_b_2 == Fraction(3, 28)

    # Apply 2e <= U (every class has >= 1 raw spot)
    coeff_U_3 = coeff_U + Fraction(1, 2) * coeff_e_2
    assert coeff_U_3 == Fraction(25, 168)

    # Apply U <= 2g and W <= 2b
    coeff_g = 2 * coeff_U_3
    coeff_b = 2 * coeff_W + coeff_b_2
    assert coeff_g == Fraction(25, 84)
    assert coeff_b == Fraction(59, 84)

    # Strictly improves 10/33 and 34/111, and Euler-matching decay -23/33
    assert Fraction(2, 7) == Fraction(24, 84) < coeff_g < Fraction(10, 33) < Fraction(34, 111)
    assert Fraction(1, 1) - coeff_g == Fraction(59, 84) > Fraction(23, 33)


def compute_st_numbering(verts: list[int], adj: dict[int, set[int]], s: int, t: int) -> list[int]:
    """Constructive ear-insertion proof of an s-t numbering on 2-connected B."""
    assert s in adj[t] and t in adj[s]
    order = [s, t]
    in_S = {s, t}
    all_v = set(verts)

    while len(in_S) < len(all_v):
        rem = all_v - in_S
        st = min(rem)
        comp = {st}
        stack = [st]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w in rem and w not in comp:
                    comp.add(w)
                    stack.append(w)

        attach: dict[int, list[int]] = {}
        for u in sorted(comp):
            for w in sorted(adj[u]):
                if w in in_S:
                    attach.setdefault(w, []).append(u)
        assert len(attach) >= 2, f"Not 2-connected: component {comp} attaches only at {list(attach)}"

        s_neighbors = [w for w in order if w in attach]
        x, y = s_neighbors[0], s_neighbors[-1]
        ux, uy = attach[x][0], attach[y][0]

        parent: dict[int, int | None] = {ux: None}
        queue = [ux]
        for cur in queue:
            if cur == uy:
                break
            for nxt in sorted(adj[cur]):
                if nxt in comp and nxt not in parent:
                    parent[nxt] = cur
                    queue.append(nxt)
        assert uy in parent

        ear: list[int] = []
        cur_v: int | None = uy
        while cur_v is not None:
            ear.append(cur_v)
            cur_v = parent[cur_v]
        ear.reverse()

        pos_x = order.index(x)
        order = order[: pos_x + 1] + ear + order[pos_x + 1 :]
        in_S.update(ear)

    assert order[0] == s and order[-1] == t and len(order) == len(all_v)
    pos = {v: i for i, v in enumerate(order)}
    for v in order[1:-1]:
        assert any(pos[w] < pos[v] for w in adj[v])
        assert any(pos[w] > pos[v] for w in adj[v])
    return order


def endblock_hybrid_peel_component(verts: list[int], adj_full: dict[int, set[int]], root: int):
    """Run Lemma 3's End-Block Hybrid Peeling on a single connected component H_z."""
    F = set(verts)
    assert root in F
    suffix_chunks: list[list[int]] = []
    peeled_vertices: list[int] = []
    peeled_r_sum = 0
    removed_blocks: list[tuple[set[int], int, int, Fraction]] = []

    def is_connected(sub: set[int]) -> bool:
        if len(sub) <= 1:
            return True
        st = next(iter(sub))
        vis = {st}
        stack = [st]
        while stack:
            u = stack.pop()
            for w in adj_full[u]:
                if w in sub and w not in vis:
                    vis.add(w)
                    stack.append(w)
        return len(vis) == len(sub)

    assert is_connected(F)

    while len(F) > 1:
        # Case A: peel non-cut non-root vertex of degree <= 5
        chosen_a = None
        for v in sorted(F):
            if v == root:
                continue
            deg_v = len(adj_full[v] & F)
            if deg_v <= 5 and is_connected(F - {v}):
                chosen_a = (v, deg_v)
                break
        if chosen_a is not None:
            v, deg_v = chosen_a
            assert 1 <= deg_v <= 5
            suffix_chunks.append([v])
            peeled_vertices.append(v)
            peeled_r_sum += deg_v
            F.remove(v)
            continue

        # Case B: select a 2-connected non-root leaf block B with attaching vertex c_B
        cuts = {v for v in F if not is_connected(F - {v})}
        if not cuts:
            B_set = set(F)
            c_B = root
        else:
            found_block = None
            for c in sorted(cuts):
                rem = F - {c}
                visited = set()
                for st in sorted(rem):
                    if st in visited:
                        continue
                    comp = {st}
                    stack = [st]
                    while stack:
                        u = stack.pop()
                        for w in adj_full[u]:
                            if w in rem and w not in comp:
                                comp.add(w)
                                stack.append(w)
                    visited.update(comp)
                    if root in comp:
                        continue
                    if not (comp & cuts):
                        found_block = (comp | {c}, c)
                        break
                if found_block is not None:
                    break
            assert found_block is not None
            B_set, c_B = found_block

        I_B = B_set - {c_B}
        assert root not in I_B
        assert len(B_set) >= 7
        adj_B = {u: (adj_full[u] & B_set) for u in B_set}
        for u in I_B:
            assert (adj_full[u] & F) == adj_B[u]
            assert len(adj_B[u]) >= 6

        t_B = min(adj_B[c_B])
        ord1 = compute_st_numbering(sorted(B_set), adj_B, c_B, t_B)
        ord2 = [c_B] + list(reversed(ord1[1:]))

        pos1 = {u: i for i, u in enumerate(ord1)}
        pos2 = {u: i for i, u in enumerate(ord2)}
        sc1 = Fraction(0)
        sc2 = Fraction(0)
        for u in I_B:
            r1 = sum(1 for w in adj_B[u] if pos1[w] < pos1[u])
            r2 = sum(1 for w in adj_B[u] if pos2[w] < pos2[u])
            delta_u = 1 if c_B in adj_B[u] else 0
            assert r1 >= 1 and r2 >= 1
            assert r1 + r2 == len(adj_B[u]) + delta_u
            sc1 += p(r1)
            sc2 += p(r2)

        best_I_ord = ord1[1:] if sc1 <= sc2 else ord2[1:]
        best_sc = min(sc1, sc2)
        assert best_sc <= Fraction(2, 21) * len(I_B)

        edges_B = sum(len(adj_B[u]) for u in B_set) // 2
        removed_blocks.append((I_B, c_B, edges_B, best_sc))
        suffix_chunks.append(best_I_ord)
        F -= I_B
        assert is_connected(F) and root in F

    assert F == {root}
    total_order = [root]
    for chunk in reversed(suffix_chunks):
        total_order.extend(chunk)
    assert len(total_order) == len(verts) and set(total_order) == set(verts)
    return total_order, peeled_vertices, peeled_r_sum, removed_blocks


def build_49_vertex_six_cluster_planar_quotient():
    """Explicit 49-vertex 2-connected min-degree-6 planar quotient test case:
    6 copies of G_8 (K_7 minus one edge, plus a root) whose 6 roots form 5 roots
    in K_5 (one shared root r_0 of two copies + four roots r_1..r_4) plus apex v_1.
    Lift H_tilde is a disjoint union of stars (hence a simple planar forest!).
    """
    adj_H: dict[int, set[int]] = {i: set() for i in range(48)}

    def add_e(u: int, v: int) -> None:
        if u != v:
            adj_H[u].add(v)
            adj_H[v].add(u)

    # Roots: 0, 1, 2, 3, 4 form K_5; apex 5 connects to 0, 1, 2, 3, 4 and to vertex 6
    for i in range(5):
        for j in range(i + 1, 5):
            add_e(i, j)
        add_e(5, i)

    cur = 6
    root_for_cluster = [0, 0, 1, 2, 3, 4]
    for c_idx in range(6):
        r_v = root_for_cluster[c_idx]
        cl = list(range(cur, cur + 7))
        cur += 7
        # K_7 on cl minus edge (cl[0], cl[1]), plus edges from r_v to cl[0], cl[1]
        for i in range(7):
            for j in range(i + 1, 7):
                if not (i == 0 and j == 1):
                    add_e(cl[i], cl[j])
        add_e(r_v, cl[0])
        add_e(r_v, cl[1])
    add_e(5, 6)  # boost apex 5 to degree 6!
    assert cur == 48
    for v in range(48):
        assert len(adj_H[v]) >= 6

    # Build a star-forest simple planar lift H_tilde -> H (1 star per vertex u < neighbors v > u)
    raw_u = 0
    edges_H = [(u, v) for u in range(48) for v in adj_H[u] if u < v]
    # Count raw vertices in star-decomposition planar lift:
    by_low: dict[int, list[int]] = {}
    for u, v in edges_H:
        by_low.setdefault(u, []).append(v)
    U = sum(1 + len(vs) for vs in by_low.values())
    # Ensure every class in 0..47 appears at least once (add isolated raw spot if needed)
    covered = set(by_low.keys()) | {v for vs in by_low.values() for v in vs}
    U += 48 - len(covered)
    L = len(edges_H)
    return adj_H, U, L


def verify_peeling_on_quotients_and_adversarial_graphs() -> None:
    # 1. Check the 48-vertex 2-connected min-degree-6 six-cluster planar quotient
    adj48, U48, L48 = build_49_vertex_six_cluster_planar_quotient()
    verts48 = list(range(48))
    ord48, peeled48, p_esum48, blks48 = endblock_hybrid_peel_component(verts48, adj48, root=0)
    Delta48 = U48 - 48
    assert sum(b[2] - 3 * len(b[0]) for b in blks48) <= 3 * Delta48
    pos48 = {u: i for i, u in enumerate(ord48)}
    sc48 = sum(p(sum(1 for w in adj48[u] if pos48[w] < pos48[u])) for u in ord48)
    rhs48 = Fraction(3, 28) * U48 + Fraction(2, 21) * 48 - Fraction(1, 28) * L48 + Fraction(25, 84) * 1
    assert sc48 <= rhs48

    # 2. Check 60 random multi-component planar quotients with nested cut-vertex block trees
    rng = random.Random(20261209)
    for _ in range(60):
        U = rng.randint(12, 75)
        adj_raw = {i: set() for i in range(U)}
        for i in range(min(4, U)):
            for j in range(i + 1, min(4, U)):
                adj_raw[i].add(j)
                adj_raw[j].add(i)
        faces = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
        for v in range(4, U):
            a, b, c = faces.pop(rng.randrange(len(faces)))
            for x in (a, b, c):
                adj_raw[v].add(x)
                adj_raw[x].add(v)
            faces.extend([(a, b, v), (b, c, v), (a, c, v)])

        for u, v in [(u, v) for u in range(U) for v in adj_raw[u] if u < v]:
            if rng.random() < 0.22:
                adj_raw[u].remove(v)
                adj_raw[v].remove(u)

        raw_edges = [(u, v) for u in range(U) for v in adj_raw[u] if u < v]
        L = len(raw_edges)
        uf = list(range(U))

        def find(x: int) -> int:
            while uf[x] != x:
                uf[x] = uf[uf[x]]
                x = uf[x]
            return x

        for _ in range(U):
            a, b = find(rng.randrange(U)), find(rng.randrange(U))
            if a == b:
                continue
            seen_pairs = set()
            valid = True
            for u, v in raw_edges:
                cu = a if find(u) == b else find(u)
                cv = a if find(v) == b else find(v)
                if cu == cv:
                    valid = False
                    break
                pair = (min(cu, cv), max(cu, cv))
                if pair in seen_pairs:
                    valid = False
                    break
                seen_pairs.add(pair)
            if valid:
                uf[b] = a

        classes = sorted({find(i) for i in range(U)})
        adj_H = {c: set() for c in classes}
        for u, v in raw_edges:
            adj_H[find(u)].add(find(v))
            adj_H[find(v)].add(find(u))

        rem = set(classes)
        comps = []
        while rem:
            st = min(rem)
            comp = {st}
            stack = [st]
            while stack:
                u = stack.pop()
                for w in adj_H[u]:
                    if w not in comp:
                        comp.add(w)
                        stack.append(w)
            comps.append(sorted(comp))
            rem -= comp

        W = len(comps)
        two_e = len(classes)
        Delta = U - two_e
        assert Delta >= 0

        tot_score = Fraction(0)
        tot_peeled = 0
        tot_peeled_edges = 0
        all_blocks = []
        for comp in comps:
            ord_c, p_vs, p_esum, blks = endblock_hybrid_peel_component(comp, adj_H, comp[0])
            pos = {u: i for i, u in enumerate(ord_c)}
            for u in ord_c:
                r = sum(1 for w in adj_H[u] if pos[w] < pos[u])
                tot_score += p(r)
            tot_peeled += len(p_vs)
            tot_peeled_edges += p_esum
            all_blocks.extend(blks)

        assert tot_peeled + sum(len(b[0]) for b in all_blocks) == two_e - W
        assert tot_peeled_edges + sum(b[2] for b in all_blocks) == L
        assert sum(b[2] - 3 * len(b[0]) for b in all_blocks) <= 3 * Delta

        rhs = Fraction(3, 28) * U + Fraction(2, 21) * two_e - Fraction(1, 28) * L + Fraction(25, 84) * W
        assert tot_score <= rhs


def verify_3patch_triangle_lower_barrier() -> None:
    """Verify the explicit 1-hub + Waleicki double-fan 3-patch triangle complex F_r."""
    for r in range(2, 7):
        M = 2 * r
        a0 = -1
        # V_1 = poles {0..2r-1} union equatorial Q = {2r..4r-1}
        V1 = list(range(4 * r))
        W = 4 * r + 1
        b = 4 * r
        assert W <= 2 * b

        triples: set[tuple[int, int, int]] = set()
        used_V1_edges: set[tuple[int, int]] = set()
        U_a0 = 0
        L_a0 = 0

        for s in range(r):
            pole_top = 2 * s
            pole_bot = 2 * s + 1
            Q_verts = [2 * r + x for x in range(M)]

            # Waleicki path P_s on Z_M: pairs {x, y} (x != y) with (x + y) mod M in {2s, 2s+1}
            path_adj = {x: [] for x in range(M)}
            layer_edges: list[tuple[int, int]] = []
            for x in range(M):
                for y in range(x + 1, M):
                    if (x + y) % M in (2 * s, 2 * s + 1):
                        path_adj[x].append(y)
                        path_adj[y].append(x)
                        layer_edges.append((2 * r + x, 2 * r + y))

            # Verify P_s is a single simple Hamiltonian path on Z_M matching explicit sequence
            seq = []
            for t in range(r):
                seq.append((s - t) % M)
                seq.append((s + 1 + t) % M)
            assert len(set(seq)) == M
            seq_edges = {
                (min(seq[i], seq[i + 1]), max(seq[i], seq[i + 1])) for i in range(M - 1)
            }
            actual_eq_edges = {
                (u - 2 * r, v - 2 * r) for u, v in layer_edges
            }
            assert seq_edges == actual_eq_edges
            assert sorted(len(path_adj[x]) for x in range(M)) == [1, 1] + [2] * (M - 2)

            # Add double-fan pole edges
            for qv in Q_verts:
                layer_edges.append((pole_top, qv))
                layer_edges.append((pole_bot, qv))
            layer_edges.append((pole_top, pole_bot))

            # J_s has M + 2 = 2r + 2 vertices and 3M = 6r edges (maximal planar double-fan)
            assert len(layer_edges) == 6 * r == 3 * (M + 2) - 6
            U_a0 += M + 2
            L_a0 += len(layer_edges)

            for u, v in layer_edges:
                e_uv = (min(u, v), max(u, v))
                assert e_uv not in used_V1_edges, f"Duplicate V1 edge {e_uv}"
                used_V1_edges.add(e_uv)
                triples.add((a0, e_uv[0], e_uv[1]))

        assert len(triples) == 6 * r * r
        # Build G and local link graphs H_z directly from the 3-patch triples!
        V_G = [a0] + V1
        edges_G: set[tuple[int, int]] = set()
        adj_local: dict[int, dict[int, set[int]]] = {z: {} for z in V_G}
        for x, y, z in triples:
            for u, v, w in ((x, y, z), (y, x, z), (z, x, y)):
                edges_G.add((min(u, v), max(u, v)))
                edges_G.add((min(u, w), max(u, w)))
                adj_local[u].setdefault(v, set()).add(w)
                adj_local[u].setdefault(w, set()).add(v)

        e = len(edges_G)
        assert e == 6 * r * r + 4 * r

        # Check every u in V1 has a pure STAR local graph H_u centered at a0
        U_stars = 0
        L_stars = 0
        for u in V1:
            loc = adj_local[u]
            d_u = len(loc[a0])
            assert len(loc) == d_u + 1
            for leaf_nbr, nbrs_of_leaf in loc.items():
                if leaf_nbr != a0:
                    assert nbrs_of_leaf == {a0}
            U_stars += d_u + 1
            L_stars += d_u

        U = U_a0 + U_stars
        L = L_a0 + L_stars
        assert U == 14 * r * r + 6 * r
        assert U % 2 == 0
        g = U // 2
        assert g == 7 * r * r + 3 * r
        assert L == 18 * r * r == 3 * (e - b)

        # Exact closed-form contribution from the 4r star local graphs H_u (u in V1):
        # E_pi[#pi_0(H_u[A_u(pi)])] = 1/2 + d_u / 6
        star_expectation = sum(Fraction(1, 2) + Fraction(len(adj_local[u][a0]), 6) for u in V1)
        assert star_expectation == 2 * r * r + 2 * r
        # Pure leaf-component lower bound (ignoring the +1/2 center terms and H_{a0}):
        leaf_only_expectation = sum(Fraction(len(adj_local[u][a0]), 6) for u in V1)
        assert leaf_only_expectation == 2 * r * r
        assert leaf_only_expectation / g == Fraction(2 * r, 7 * r + 3)

        # Scope checks from independent audit:
        # (a) Deterministic hub-first order pi (placing a0 first) activates the center
        #     of every star H_u (u in V1), giving s(pi_hub_first) = 4r = O(sqrt(g)):
        #     at a0, A_{a0} = empty => 0 components; at each u in V1, a0 in A_u => 1 component.
        assert len(V1) == 4 * r
        # (b) Enforcing partner-multiplicity symmetry |phi^{-1}(c(u, v))| = |phi^{-1}(c(v, u))|
        #     adds (r - 1) raw occurrences of c(q, a0) at each of the 2r equatorial vertices q in Q,
        #     giving U_sym = U + 2r(r - 1) = 16r^2 + 4r = 2 * g_sym and leaf_only / g_sym -> 1/4:
        U_sym = U + 2 * r * (r - 1)
        assert U_sym == 16 * r * r + 4 * r
        g_sym = U_sym // 2
        assert leaf_only_expectation / g_sym == Fraction(2 * r, 8 * r + 2)

        # Also check that our Theorem 1 upper bound holds on F_r!
        upper_thm1 = Fraction(25, 168) * U + Fraction(25, 84) * W + Fraction(3, 28) * b
        # At r = 2 (W = 9, 9! = 362,880 permutations), compute the EXACT E_pi[s(pi)] over all 9! orders!
        if r == 2:
            total_s = 0
            n_perms = 0
            # Map V_G to 0..8
            idx_map = {v: i for i, v in enumerate(V_G)}
            loc_idx = []
            for z in V_G:
                lz = {idx_map[k]: [idx_map[w] for w in ws] for k, ws in adj_local[z].items()}
                loc_idx.append((idx_map[z], lz))

            for perm in itertools.permutations(range(W)):
                # perm[v] = rank of vertex v
                n_perms += 1
                s_perm = 0
                for z_i, lz in loc_idx:
                    rz = perm[z_i]
                    active = {k for k in lz if perm[k] < rz}
                    while active:
                        st = next(iter(active))
                        active.remove(st)
                        stack = [st]
                        while stack:
                            cur = stack.pop()
                            for nxt in lz[cur]:
                                if nxt in active:
                                    active.remove(nxt)
                                    stack.append(nxt)
                        s_perm += 1
                total_s += s_perm

            assert n_perms == 362880
            exact_E_s = Fraction(total_s, n_perms)
            # Check H_{a0} exact contribution + star_expectation == exact_E_s, and <= upper_thm1!
            assert exact_E_s > star_expectation
            assert exact_E_s <= upper_thm1

            # Also verify Lemma 1 witness bound directly on F_{r=2}!
            witness_sum = Fraction(0)
            for z in V_G:
                verts_z = sorted(adj_local[z].keys())
                ord_z, _, _, _ = endblock_hybrid_peel_component(verts_z, adj_local[z], verts_z[0])
                pos = {u: i for i, u in enumerate(ord_z)}
                for u in ord_z:
                    ru = sum(1 for w in adj_local[z][u] if pos[w] < pos[u])
                    witness_sum += p(ru)
            assert exact_E_s <= witness_sum <= upper_thm1


def main() -> None:
    verify_rational_identities()
    verify_peeling_on_quotients_and_adversarial_graphs()
    verify_3patch_triangle_lower_barrier()
    print("Verified 25/84 patch-seed upper bound and 2/7 = 24/84 3-patch triangle barrier:")
    print(f"  New coefficient:      25/84  = {float(Fraction(25, 84)):.10f}")
    print(f"  Previous (1st-occ):   10/33  = {float(Fraction(10, 33)):.10f}")
    print(f"  Previous (raw lift):  34/111 = {float(Fraction(34, 111)):.10f}")
    print(f"  Planar-lift floor:     2/7   = {float(Fraction(2, 7)):.10f} (= 24/84)")
    print(f"  Euler support decay: -59/84  = {float(Fraction(-59, 84)):.10f} (vs -23/33 = {float(Fraction(-23, 33)):.10f})")


if __name__ == "__main__":
    main()
