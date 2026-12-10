#!/usr/bin/env python3
"""
Standalone exact rational verifier for:
  worklogs/stellar-schnyder-first-occurrence-seed-bound.md

Pure Python standard library only (exact fractions.Fraction arithmetic).
Verifies:
  1. Proposition 1 (Max-Neighbor Grow): exact partial-fraction telescoping identities
     for all d_0 in 2..25 and constructive maximum-adjacency growth on 300 planar and
     non-planar connected graphs (both |S_0| = 1 and |S_0| >= 2).
  2. Lemma 2 (Constructive Schnyder woods & 3 rooted linear extensions): canonical peeling,
     3-tree partition (T_1, T_2, T_3), counterclockwise sector rule
     `out_1 -> (in_3)* -> out_2 -> (in_1)* -> out_3 -> (in_2)*`, DAG acyclicity of
     H_rev^(2) and H_rev^(1), and precedence properties of prec^(1), prec^(2), prec^(3)
     across 150 simple maximal plane triangulations (including Apollonian, icosahedral,
     and geodesic triangulations).
  3. Lemma 1, Lemma 3, and Theorem 1 (End-to-end 13/45 bundle-seed algorithm):
     - Exact rational algebraic verification of all Lemma 3 and Theorem 1 inequalities;
     - Full constructive execution of duplicate-rooted component chaining (Lemma 1),
       multiplicity-aware Case-A peeling, and Case-B 4-order optimization (Quotient
       Max-Neighbor Grow on Q_B + 3 Stellar-Schnyder orders on B) across triangulated,
       quadrangulated/pentagonal (ell_0 >= 4), non-3-connected 2-connected, and internal
       multi-copy (r_x >= 2, including boundary copies on {a_2, a_3}) plane blocks;
     - Exact W! permutation expectation check confirming
         E_pi[s(pi)] <= sum_z sum_x p(R_{prec_z}(x)) <= (13/90) U + (13/45) W + (2/15) b
       on multi-patch 3-patch triangle diagrams with disconnected duplicate lifts.
  4. Proposition 2 (Projective-plane partner-symmetric 2/7 & all-order 4/21 barrier P_r):
     Explicit construction over PG(2, F_p) for primes p = 4r - 1 in {7, 11, 19, 23}
     with Hierholzer Euler-tour alternating 2r-regular symmetric equators, verifying:
     - |C_abs| = p + 1 = 4r and exact matrix identity A^2 == J + p I;
     - Symmetric equatorial factor u in Q_z <=> z in Q_u with |Q_z| = |P_z| = 2r;
     - Every link H_z connected (W_split == W), edge bijection on planar lifts, and
       exact partner-multiplicity symmetry |phi_u^{-1}(c(u,v))| == |phi_v^{-1}(c(v,u))|;
     - Uniform-pi ratio E_pi[s(pi)] / g strictly exceeding 1/4 = 0.25 at p = 19, 23 on
       its convergence to 2/7 = 24/84, and adversarial deterministic vertex orders
       exceeding 4/21 - O(r^{-1/3}).
"""

from collections import deque
from fractions import Fraction
from itertools import permutations
import random
import time


def p_score(r: int) -> Fraction:
    assert r >= 0
    return Fraction(1, (r + 1) * (r + 2))


# ---------------------------------------------------------------------------
# Suite 1: Proposition 1 (Max-Neighbor Grow)
# ---------------------------------------------------------------------------


def max_neighbor_grow(adj: dict[int, set[int]], s0: set[int]) -> tuple[list[int], dict[int, int]]:
    placed = set(s0)
    rem = set(adj.keys()) - placed
    order_x = []
    r_map = {}
    while rem:
        best_u = None
        best_r = -1
        for u in sorted(rem):
            r = len(adj[u] & placed)
            if r > best_r:
                best_r = r
                best_u = u
        assert best_u is not None and best_r >= 1, "Graph Q is not connected to S_0!"
        order_x.append(best_u)
        r_map[best_u] = best_r
        placed.add(best_u)
        rem.remove(best_u)
    return order_x, r_map


def verify_suite_1_proposition_1() -> None:
    print("[Suite 1] Verifying Proposition 1 (Max-Neighbor Grow identities & 300 graphs)...")
    for d0 in range(2, 26):
        lam = {}
        for s in range(1, d0 - 1):
            lam[s] = Fraction(2, (d0 + 2) * (s + 1) * (s + 2) * (s + 3))
        lam[d0 - 1] = Fraction(1, d0 * (d0 + 1) * (d0 + 2))
        assert all(v > 0 for v in lam.values())
        for r in range(1, d0):
            lhs = sum((d0 + s + 1 - 2 * r) * lam[s] for s in range(r, d0))
            assert lhs == p_score(r) - p_score(d0), f"Multiplier mismatch at d0={d0}, r={r}"
        tot = p_score(d0) + sum((s + 1) * lam[s] for s in range(1, d0))
        assert tot == Fraction(2, 3 * (d0 + 2)), f"Telescoping total mismatch at d0={d0}"

    rng = random.Random(20261210)
    for trial in range(300):
        d0 = rng.choice([2, 3, 4, 5, 6, 7])
        n = rng.randint(d0 + 2, d0 + 18)
        s0_size = 1 if trial % 2 == 0 else rng.randint(2, min(4, n - 1))
        adj = {i: set() for i in range(n)}
        # Build connected base tree
        for i in range(1, n):
            j = rng.randrange(i)
            adj[i].add(j)
            adj[j].add(i)
        # Ensure deg_Q(u) >= d0 for all u in X = {s0_size .. n-1}
        for u in range(s0_size, n):
            cands = [w for w in range(n) if w != u and w not in adj[u]]
            rng.shuffle(cands)
            need = max(0, d0 - len(adj[u]))
            for w in cands[:need]:
                adj[u].add(w)
                adj[w].add(u)
            # Optionally add a few extra edges
            for w in cands[need : need + rng.randint(0, 2)]:
                adj[u].add(w)
                adj[w].add(u)

        s0 = set(range(s0_size))
        order_x, r_map = max_neighbor_grow(adj, s0)
        kp = len(order_x)
        counts = {}
        for r in r_map.values():
            counts[r] = counts.get(r, 0) + 1
        for s in range(1, d0):
            lhs = sum((d0 + s + 1 - 2 * r) * counts.get(r, 0) for r in range(1, s + 1))
            rhs = (s + 1) * kp - (1 if s0_size == 1 and kp >= 1 else 0)
            assert lhs <= rhs, f"Inequality failed at d0={d0}, s={s}: {lhs} > {rhs}"
        sc = sum(p_score(r) for r in r_map.values())
        cap = Fraction(2, 3 * (d0 + 2)) * kp
        if s0_size == 1 and kp >= 1:
            assert sc < cap
        else:
            assert sc <= cap
    print("  Suite 1 passed (d_0 = 2..25 identities + 300 graph executions).")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 2 (Constructive Schnyder Woods & CCW Sector Decomposition)
# ---------------------------------------------------------------------------


def constructive_schnyder_wood(
    n: int,
    ccw_int_faces: list[tuple[int, int, int]],
    a1: int,
    a2: int,
    a3: int,
    stats: dict[str, int] | None = None,
) -> tuple[list[int], list[int], list[int], dict[int, int], dict[int, int], dict[int, int]]:
    """
    Given the `2n - 5` interior counterclockwise triangles `ccw_int_faces` of a simple
    maximal plane triangulation on `0..n-1` with CCW outer face boundary `(a1, a2, a3)`
    (so `a1 -> a2 -> a3 -> a1` runs CCW around the bounded interior), construct `(p1, p2, p3)`
    and `(ord1, ord2, ord3)` exactly as in Lemma 2 and verify every structural invariant.
    """
    if n == 3:
        return [a1, a2, a3], [a1, a3, a2], [a1, a2, a3], {}, {}, {}

    adj = {i: set() for i in range(n)}
    nxt_ccw = {i: {} for i in range(n)}
    for x, y, z in ccw_int_faces:
        adj[x].update((y, z))
        adj[y].update((x, z))
        adj[z].update((x, y))
        nxt_ccw[x][y] = z
        nxt_ccw[y][z] = x
        nxt_ccw[z][x] = y

    f_act = set(ccw_int_faces)
    v_act = set(range(n))
    p1: dict[int, int] = {}
    p2: dict[int, int] = {}
    p3: dict[int, int] = {}
    peel_rev = []

    for step in range(n, 2, -1):
        dir_edges = set()
        for x, y, z in f_act:
            dir_edges.add((x, y))
            dir_edges.add((y, z))
            dir_edges.add((z, x))
        bdry_ccw = {}
        for u, w in dir_edges:
            if (w, u) not in dir_edges:
                bdry_ccw[u] = w
        # Walk CCW from a2 around interior back to a1 (`a1 -> a2` closes it), then reverse for CW C_k from a1 to a2
        assert bdry_ccw[a1] == a2
        c_ccw = [a2]
        while bdry_ccw[c_ccw[-1]] != a2:
            c_ccw.append(bdry_ccw[c_ccw[-1]])
        assert c_ccw[-1] == a1
        c_cw = list(reversed(c_ccw))
        assert c_cw[0] == a1 and c_cw[-1] == a2
        c_set = set(c_cw)
        pos_c = {v: i for i, v in enumerate(c_cw)}

        if step == n:
            chosen = a3
            assert c_cw == [a1, a3, a2]
        else:
            mk = len(c_cw) - 1
            # Follow the exact minimal-chord rule of Lemma 2:
            chords = []
            for i in range(mk + 1):
                for w in adj[c_cw[i]]:
                    if w in v_act and w in c_set:
                        j = pos_c[w]
                        if j - i >= 2 and (i, j) != (0, mk):
                            chords.append((j - i, i, j))
            if mk == 2 or not chords:
                chosen = c_cw[1]
            else:
                if stats is not None:
                    stats["chord_peels"] = stats.get("chord_peels", 0) + 1
                chords.sort()
                _, i_min, _ = chords[0]
                chosen = c_cw[i_min + 1]
            act_on_c = {w for w in adj[chosen] if w in v_act and w in c_set}
            r_idx = pos_c[chosen]
            assert act_on_c == {c_cw[r_idx - 1], c_cw[r_idx + 1]}

        r_idx = pos_c[chosen]
        w0 = c_cw[r_idx - 1]
        wt = c_cw[r_idx + 1]
        if step < n:
            p1[chosen] = w0
            p2[chosen] = wt
        for w in adj[chosen]:
            if w in v_act and w != w0 and w != wt:
                p3[w] = chosen

        peel_rev.append(chosen)
        v_act.remove(chosen)
        f_act = {f for f in f_act if chosen not in f}

    v_int = [v for v in range(n) if v not in (a1, a2, a3)]
    # Verify (1): 3n - 9 interior edges partitioned into 3 directed trees rooted at a1, a2, a3
    int_edges_seen = set()
    for c_idx, (pmap, root_c) in enumerate(((p1, a1), (p2, a2), (p3, a3)), start=1):
        assert set(pmap.keys()) == set(v_int)
        for v in v_int:
            cur = v
            steps = 0
            while cur != root_c:
                assert cur in pmap, f"Tree T_{c_idx} landed at wrong outer vertex {cur}"
                cur = pmap[cur]
                steps += 1
                assert steps <= n, f"Cycle in T_{c_idx}"
            e_undir = (min(v, pmap[v]), max(v, pmap[v]))
            assert e_undir not in int_edges_seen
            int_edges_seen.add(e_undir)
    assert len(int_edges_seen) == 3 * n - 9

    # Verify (2): CCW sector rule around every interior vertex
    for v in v_int:
        wheel = [p1[v]]
        while nxt_ccw[v][wheel[-1]] != p1[v]:
            wheel.append(nxt_ccw[v][wheel[-1]])
        assert len(wheel) == len(adj[v])
        labels = []
        for w in wheel:
            if w == p1[v]:
                labels.append("out_1")
            elif w == p2[v]:
                labels.append("out_2")
            elif w == p3[v]:
                labels.append("out_3")
            elif p1.get(w) == v:
                labels.append("in_1")
            elif p2.get(w) == v:
                labels.append("in_2")
            elif p3.get(w) == v:
                labels.append("in_3")
            else:
                raise AssertionError("Unclassified interior incidence")
        i1, i2, i3 = labels.index("out_1"), labels.index("out_2"), labels.index("out_3")
        assert 0 == i1 < i2 < i3
        assert all(x == "in_3" for x in labels[i1 + 1 : i2])
        assert all(x == "in_1" for x in labels[i2 + 1 : i3])
        assert all(x == "in_2" for x in labels[i3 + 1 :])

    # Verify (3): Acyclicity of H_rev^(2), H_rev^(1) and construction of ord1, ord2, ord3
    def topo_sort(verts: list[int], dir_edges_list: list[tuple[int, int]], priority: list[int]) -> list[int]:
        vset = set(verts)
        indeg = {u: 0 for u in verts}
        out = {u: [] for u in verts}
        for u, w in dir_edges_list:
            if u in vset and w in vset and u != w:
                out[u].append(w)
                indeg[w] += 1
        prio_rank = {u: idx for idx, u in enumerate(priority)}
        ready = sorted([u for u in verts if indeg[u] == 0], key=lambda x: prio_rank.get(x, 999999))
        q = deque(ready)
        res = []
        while q:
            u = q.popleft()
            res.append(u)
            newly = []
            for w in out[u]:
                indeg[w] -= 1
                if indeg[w] == 0:
                    newly.append(w)
            for w in sorted(newly, key=lambda x: prio_rank.get(x, 999999)):
                q.append(w)
        assert len(res) == len(verts), "Cycle detected in Schnyder orientation!"
        return res

    ord3 = [a1, a2] + list(reversed(peel_rev))
    assert ord3[0] == a1 and ord3[1] == a2 and ord3[-1] == a3

    # (H_rev^(2))^{-1}
    e_ord2 = (
        [(p1[v], v) for v in v_int]
        + [(p3[v], v) for v in v_int]
        + [(v, p2[v]) for v in v_int]
        + [(a3, a2), (a1, a3), (a1, a2)]
    )
    ord2 = topo_sort(list(range(n)), e_ord2, [a1, a3])

    # Check H_rev^(1) itself is acyclic on all n vertices, then build ord1 by prepending a1
    e_hrev1 = (
        [(v, p2[v]) for v in v_int]
        + [(v, p3[v]) for v in v_int]
        + [(p1[v], v) for v in v_int]
        + [(a1, a3), (a3, a2), (a1, a2)]
    )
    _ = topo_sort(list(range(n)), e_hrev1, [a1])
    e_ord1_no_a1 = [(w, u) for (u, w) in e_hrev1 if u != a1 and w != a1]
    rest1 = topo_sort([u for u in range(n) if u != a1], e_ord1_no_a1, [a2, a3])
    ord1 = [a1] + rest1

    # Check all Lemma 2(3) precedence claims
    pos1 = {u: i for i, u in enumerate(ord1)}
    pos2 = {u: i for i, u in enumerate(ord2)}
    pos3 = {u: i for i, u in enumerate(ord3)}
    assert ord1[0] == a1 and pos1[a1] < pos1[a2] < pos1[a3]
    assert ord2[0] == a1 and ord2[-1] == a2 and pos2[a1] < pos2[a3]
    assert ord3[0] == a1 and ord3[-1] == a3 and pos3[a1] < pos3[a2]
    for v in v_int:
        assert pos3[p1[v]] < pos3[v] and pos3[p2[v]] < pos3[v] and pos3[v] < pos3[p3[v]]
        assert pos2[p1[v]] < pos2[v] and pos2[p3[v]] < pos2[v] and pos2[v] < pos2[p2[v]]
        assert pos1[p2[v]] < pos1[v] and pos1[p3[v]] < pos1[v]
        if p1[v] != a1:
            assert pos1[v] < pos1[p1[v]]
    return ord1, ord2, ord3, p1, p2, p3


def verify_suite_2_lemma_2() -> None:
    print("[Suite 2] Verifying Lemma 2 (Constructive Schnyder woods on 150+ triangulations)...")
    stats: dict[str, int] = {}

    # 1. Explicit 5-connected 12-vertex icosahedron (all 20 choices of outer face)
    ico_ccw = [
        (0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 1),
        (1, 6, 2), (2, 6, 7), (2, 7, 3), (3, 7, 8), (3, 8, 4),
        (4, 8, 9), (4, 9, 5), (5, 9, 10), (5, 10, 1), (1, 10, 6),
        (11, 7, 6), (11, 8, 7), (11, 9, 8), (11, 10, 9), (11, 6, 10),
    ]
    for f_idx, (oa, ob, oc) in enumerate(ico_ccw):
        # Reversing outer face `(oa, ob, oc)` makes `(oa, oc, ob)` run CCW around the remaining 19 interior triangles
        int_ico = [t for i, t in enumerate(ico_ccw) if i != f_idx]
        constructive_schnyder_wood(12, int_ico, oa, oc, ob, stats=stats)

    # 2. Explicit 42-vertex geodesic-subdivided icosahedron (min degree 5, 80 faces, non-stacked; 10 outer faces)
    mid_cache: dict[tuple[int, int], int] = {}
    nxt_v = 12
    geo_ccw: list[tuple[int, int, int]] = []
    for a, b, c in ico_ccw:
        pts = []
        for x, y in ((a, b), (b, c), (c, a)):
            key = (min(x, y), max(x, y))
            if key not in mid_cache:
                mid_cache[key] = nxt_v
                nxt_v += 1
            pts.append(mid_cache[key])
        mab, mbc, mca = pts
        geo_ccw.extend([(a, mab, mca), (mab, b, mbc), (mca, mbc, c), (mab, mbc, mca)])
    assert nxt_v == 42 and len(geo_ccw) == 80
    for f_idx in range(0, 80, 8):
        oa, ob, oc = geo_ccw[f_idx]
        int_geo = [t for i, t in enumerate(geo_ccw) if i != f_idx]
        constructive_schnyder_wood(42, int_geo, oa, oc, ob, stats=stats)

    # 3. 120 trials: n=3, Apollonian/stacked, and diagonal-flipped non-stacked triangulations
    rng = random.Random(7711)
    outer_edges = {(0, 1), (1, 2), (0, 2)}
    for trial in range(120):
        n = 3 if trial == 0 else rng.randint(6, 34)
        if n == 3:
            int_faces: list[tuple[int, int, int]] = []
        else:
            int_faces = [(0, 1, 3), (1, 2, 3), (2, 0, 3)]
            for v in range(4, n):
                idx = 0 if trial == 1 else rng.randrange(len(int_faces))
                a, b, c = int_faces.pop(idx)
                int_faces.extend([(a, b, v), (b, c, v), (c, a, v)])
            if trial >= 40:
                # Apply random valid diagonal flips to destroy stacked degree-3 vertices and create chords
                edges_now = set(outer_edges)
                for a, b, c in int_faces:
                    for x, y in ((a, b), (b, c), (c, a)):
                        edges_now.add((min(x, y), max(x, y)))
                for _ in range(3 * n):
                    dart_owner = {}
                    for f_i, (a, b, c) in enumerate(int_faces):
                        dart_owner[(a, b)] = (f_i, c)
                        dart_owner[(b, c)] = (f_i, a)
                        dart_owner[(c, a)] = (f_i, b)
                    flippable = []
                    for (a, b), (f1, c) in dart_owner.items():
                        if a < b and (a, b) not in outer_edges and (b, a) in dart_owner:
                            f2, d = dart_owner[(b, a)]
                            cd = (min(c, d), max(c, d))
                            if c != d and cd not in edges_now:
                                flippable.append((a, b, c, d, f1, f2))
                    if not flippable:
                        break
                    a, b, c, d, f1, f2 = rng.choice(flippable)
                    for idx_del in sorted((f1, f2), reverse=True):
                        int_faces.pop(idx_del)
                    int_faces.extend([(d, b, c), (c, a, d)])
                    edges_now.remove((a, b))
                    edges_now.add((min(c, d), max(c, d)))
        constructive_schnyder_wood(n, int_faces, 0, 1, 2, stats=stats)
    assert stats.get("chord_peels", 0) > 0, "Minimal-span chord branch in Lemma 2 was not exercised!"
    print(
        f"  Suite 2 passed (150 triangulations: icosahedral, 42-vertex geodesic, flipped & Apollonian; "
        f"{stats['chord_peels']} minimal-chord peels)."
    )


# ---------------------------------------------------------------------------
# Suite 3: Lemma 1, Lemma 3, and Theorem 1 (End-to-end 13/45 algorithm)
# ---------------------------------------------------------------------------


def biconnected_leaf_block_avoiding_root(adj_f: dict[int, set[int]], root: int) -> tuple[set[int], int]:
    r"""
    Given a connected graph `adj_f` (`|V| >= 2`) in which every noncut nonroot vertex has
    degree >= 4, return `(V_B, c_B)` where `B` is either `(V(F), root)` if `F` is 2-connected,
    or a leaf block `B` of `F` with cut vertex `c_B` and `root not in V_B \ {c_B}`.
    """
    verts = sorted(adj_f.keys())
    # Find all cut vertices directly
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

    # Test each cut vertex c: if a connected component K of F \ {c} avoids root and contains no other cut vertex of F,
    # then V_B = K union {c} is a leaf block avoiding root in its interior!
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
    raise AssertionError("Every block-cut tree with >= 1 cut vertex has a leaf block avoiding root!")


def induce_plane_block_faces(
    v_b: set[int], rot_ccw: dict[int, list[int]]
) -> list[list[int]]:
    r"""
    Given a 2-connected induced subgraph `B` (`v_b`) of a plane graph specified by its CCW
    rotation system `rot_ccw` (around each vertex, neighbors listed in CCW order!), recover
    all facial boundary simple cycles of `B` via standard dart-tracing:
      To traverse faces with the face interior on the LEFT (so bounded faces are CCW cycles
      and the single unbounded outer face is CW, which we identify or re-embed on S^2!):
      At dart `u -> v`, the next dart keeping the face on the LEFT turns CLOCKWISE around `v`
      from `u` (i.e. predecessor of `u` in `rot_ccw[v]`)!
    Wait: let's check on K_4 embedded with 0=(0,0), 1=(4,0), 2=(2,4), 3=(2,1):
      - `rot_ccw[0] = [1, 3, 2]` (angle 0 -> angle ~26 deg -> angle ~63 deg)
      - Start with dart `0 -> 1`. At `1=(4,0)`, neighbors are `2=(2,4)` [116 deg], `3=(2,1)` [153 deg], `0=(0,0)` [180 deg], so `rot_ccw[1] = [2, 3, 0]`.
      - Predecessor of `0` in `rot_ccw[1]` is `3`! Next dart: `1 -> 3`.
      - At `3=(2,1)`, `rot_ccw[3] = [0, 1, 2]` (`0` at 206 deg, `1` at 333 deg, `2` at 90 deg -> `[2, 0, 1]`). Predecessor of `1` in `rot_ccw[3]` is `0`! Next dart: `3 -> 0` -> face `[0, 1, 3]` (CCW interior triangle)!!
      - Start with dart `1 -> 0`. At `0`, predecessor of `1` in `[1, 3, 2]` is `2` -> `0 -> 2` -> `2 -> 1` = `[1, 0, 2]` (CW outer boundary, i.e., CCW on the sphere around the outer disk)!!
    EVERY single face traced by `next_dart(u -> v) = (v -> pred_in_rot_ccw[v](u))` is oriented
    CCW around its OWN spherical face interior! So choosing ANY face `sigma_0` as outer face
    means `sigma_0` is currently oriented CCW around `sigma_0`'s interior (= CW around `B \ sigma_0`),
    so REVERSING `sigma_0` orients `sigma_0` CCW around `B \ sigma_0`, while ALL OTHER faces
    `sigma != sigma_0` are ALREADY oriented CCW around their bounded interiors!!
    """
    sub_rot = {u: [w for w in rot_ccw[u] if w in v_b] for u in v_b}
    pred_map = {}
    for u, cyc in sub_rot.items():
        d = len(cyc)
        assert d >= 2
        pred_map[u] = {cyc[i]: cyc[(i - 1) % d] for i in range(d)}

    used_darts = set()
    faces = []
    for u in sorted(v_b):
        for v in sub_rot[u]:
            if (u, v) in used_darts:
                continue
            f = []
            cu, cv = u, v
            while (cu, cv) not in used_darts:
                used_darts.add((cu, cv))
                f.append(cu)
                cu, cv = cv, pred_map[cv][cu]
            assert len(set(f)) == len(f) and len(f) >= 3, f"Non-simple face {f} in 2-connected block!"
            faces.append(f)
    # Check Euler on S^2: |V| - |E| + |F| == 2
    m_edges = len(used_darts) // 2
    assert len(v_b) - m_edges + len(faces) == 2
    return faces


def stellar_schnyder_three_orders_on_block(
    v_b: set[int],
    rot_ccw: dict[int, list[int]],
    c_b: int,
    prefer_nontri_outer: bool = True,
    branch_hits: set[str] | None = None,
    phi_c: dict[int, int] | None = None,
    i_b: set[int] | None = None,
) -> list[list[int]]:
    faces = induce_plane_block_faces(v_b, rot_ccw)
    has_pentagon = any(len(f) >= 5 for f in faces)
    if has_pentagon and branch_hits is not None:
        branch_hits.add("pentagon_face_ell5")
    inc_faces = [idx for idx, f in enumerate(faces) if c_b in f]
    if prefer_nontri_outer:
        inc_faces.sort(key=lambda idx: (-len(faces[idx]), idx))
    else:
        inc_faces.sort(key=lambda idx: (len(faces[idx]), idx))
    f0_idx = inc_faces[0]
    # Reversing faces[f0_idx] makes it CCW around the bounded complement `B \ sigma_0`!
    f0_ccw_around_B = list(reversed(faces[f0_idx]))
    pos_cb = f0_ccw_around_B.index(c_b)
    f0_rot = f0_ccw_around_B[pos_cb:] + f0_ccw_around_B[:pos_cb]

    b_list = sorted(v_b)
    to_loc = {u: i for i, u in enumerate(b_list)}
    n_real = len(b_list)
    a1 = to_loc[c_b]
    n_hat = n_real
    ccw_int_tris: list[tuple[int, int, int]] = []

    if len(f0_rot) == 3:
        if branch_hits is not None:
            branch_hits.add("ell0_eq_3")
            if has_pentagon:
                branch_hits.add("pentagon_with_ell0_3")
            if phi_c is not None and i_b is not None:
                c_a2 = phi_c[f0_rot[1]]
                c_a3 = phi_c[f0_rot[2]]
                r_a2 = sum(1 for u in i_b if phi_c[u] == c_a2)
                r_a3 = sum(1 for u in i_b if phi_c[u] == c_a3)
                if r_a2 >= 2 and r_a3 >= 2 and c_a2 != c_a3:
                    branch_hits.add("ell0_3_boundary_multicopy_a2_and_a3")
        a2 = to_loc[f0_rot[1]]
        a3 = to_loc[f0_rot[2]]
    else:
        if branch_hits is not None:
            branch_hits.add("ell0_ge_4")
            if len(f0_rot) == 5:
                branch_hits.add("pentagon_with_ell0_5")
        a2 = to_loc[f0_rot[1]]
        z0 = n_hat
        n_hat += 1
        a3 = z0
        # Inside sigma_0 (the outer face), `f0_rot = [v_0=a1, v_1=a2, v_2, ..., v_{l0-1}]` goes CCW around B.
        # Deleting the outer triangle `(a1, a2, z0)` leaves the `l0 - 1` interior triangles
        # `(z0, v_1, v_2), (z0, v_2, v_3), ..., (z0, v_{l0-1}, v_0)` — check CCW orientation!
        # Along `v_0 -> v_1` (bottom outer edge, interior above), `v_1 -> v_2 -> ... -> v_0` goes CCW around B,
        # so `(v_j, v_{j+1}, z0)`? Wait: let's check edge cancellation with interior faces!
        # Along `v_1 -> v_2`, the interior face of B adjacent to `{v_1, v_2}` traverses `v_2 -> v_1` (opposite dart!),
        # so the triangle with `z0` MUST traverse `v_1 -> v_2`, i.e., `(v_1, v_2, z0)` = `(z0, v_1, v_2)`!!
        # Check `(a1, a2, a3) = (v_0, v_1, z0)`: outer boundary CCW around interior of G_hat must have darts
        # `v_0 -> v_1`, `v_1 -> z0`, `z0 -> v_0`!
        # In `(z0, v_1, v_2)`, dart is `z0 -> v_1` (OPPOSITE to `v_1 -> z0`? Wait: if `v_1 -> z0` is the single unmatched outer boundary dart,
        # then `(z0, v_1, v_2)` has `z0 -> v_1`, so `v_1 -> z0` IS UNMATCHED? NO: in `bdry_ccw`, we look for `(u, w) in dir_edges` with `(w, u) not in dir_edges`,
        # so the interior triangle containing `{v_1, z0}` MUST have dart `v_1 -> z0`!!
        # Let's check: `(v_1, z0, v_2)`?! If `(v_1, z0, v_2)` has `v_2 -> v_1`, that DUPLICATES `v_2 -> v_1` from B's interior!
        # Wait: why did `f0_ccw_around_B` have `v_1 -> v_2`?
        # Remember in `induce_plane_block_faces`, ALL faces `f` were traced with `used_darts` (EACH directed dart `(x, y)` used ONCE across ALL faces, including `faces[f0_idx]`!).
        # Therefore, `faces[f0_idx]` (BEFORE reversing!) used the darts NOT used by the other faces!
        # When we REVERSED `faces[f0_idx]` to get `f0_rot = [v_0, v_1, ..., v_{l0-1}]`, `v_j -> v_{j+1}` IS THE EXACT OPPOSITE OF `faces[f0_idx]`, meaning `v_j -> v_{j+1}` WAS ALREADY USED BY AN INTERIOR FACE OF B!!
        # SO THE NEW TRIANGLES INSIDE `sigma_0` MUST USE `faces[f0_idx]`'S OWN ORIGINAL DARTS `v_{j+1} -> v_j` (NOT `v_j -> v_{j+1}`!!)!
        # Let's check that! With original darts `v_{j+1} -> v_j` for `j = 1 .. l0 - 1`:
        # Triangle `(z0, v_{j+1}, v_j)` has darts:
        #   - `v_{j+1} -> v_j` (cancels `v_j -> v_{j+1}` of interior of B!),
        #   - `v_j -> z0` and `z0 -> v_{j+1}` (cancel each other for `j = 2 .. l0 - 1`!),
        # leaving ONLY `v_1 -> z0` (at `j = 1`) and `z0 -> v_0` (at `j = l0 - 1`), PLUS `v_0 -> v_1` from interior of B = **`v_0 -> v_1 -> z0 -> v_0` = `(a1 -> a2 -> a3 -> a1)`**!!
        L0 = len(f0_rot)
        for j in range(1, L0):
            vj = to_loc[f0_rot[j]]
            vjp1 = to_loc[f0_rot[(j + 1) % L0]]
            ccw_int_tris.append((z0, vjp1, vj))

    for idx, f in enumerate(faces):
        if idx == f0_idx:
            continue
        Lf = len(f)
        if Lf == 3:
            ccw_int_tris.append((to_loc[f[0]], to_loc[f[1]], to_loc[f[2]]))
        else:
            zf = n_hat
            n_hat += 1
            for j in range(Lf):
                ccw_int_tris.append((zf, to_loc[f[j]], to_loc[f[(j + 1) % Lf]]))

    assert len(ccw_int_tris) == 2 * n_hat - 5
    o1, o2, o3, _, _, _ = constructive_schnyder_wood(n_hat, ccw_int_tris, a1, a2, a3)
    return [[b_list[u] for u in o if u < n_real] for o in (o1, o2, o3)]


def run_patch_13_45_algorithm(
    h_adj: dict[int, set[int]],
    raw_comps: list[tuple[dict[int, set[int]], dict[int, list[int]], dict[int, int]]],
    prefer_nontri_outer: bool = True,
    branch_hits: set[str] | None = None,
) -> list[int]:
    """
    Execute the complete Section 1 + Section 3 algorithm on a connected local quotient graph `h_adj`
    and its plane lift `raw_comps` (a list of `(adj_comp, rot_ccw_comp, phi_comp)` connected simple plane components).
    Returns the local class order `prec_z` on `V(h_adj)` and asserts Lemma 1 & Lemma 3 at every step!
    """
    kz = len(raw_comps)
    used_comps = [False] * kz
    chain: list[tuple[int, int]] = []  # (comp_idx, root_raw_vertex)

    # Lemma 1 chaining
    used_comps[0] = True
    r1 = min(raw_comps[0][0].keys())
    chain.append((0, r1))
    visited_classes = {raw_comps[0][2][r1]} | {raw_comps[0][2][u] for u in raw_comps[0][0]}

    for _ in range(1, kz):
        if visited_classes == set(h_adj.keys()):
            if branch_hits is not None:
                branch_hits.add("lemma1_saturated")
            nxt_idx = next(i for i in range(kz) if not used_comps[i])
            rq = min(raw_comps[nxt_idx][0].keys())
            assert raw_comps[nxt_idx][2][rq] in visited_classes
        else:
            if branch_hits is not None:
                branch_hits.add("lemma1_bridge")
            found = None
            for i in range(kz):
                if used_comps[i]:
                    continue
                adj_c, _, phi_c = raw_comps[i]
                for u in sorted(adj_c.keys()):
                    if phi_c[u] in visited_classes:
                        found = (i, u)
                        break
                if found is not None:
                    break
            assert found is not None, "Connected H_z failed duplicate-rooted chaining!"
            nxt_idx, rq = found
        used_comps[nxt_idx] = True
        chain.append((nxt_idx, rq))
        visited_classes |= set(raw_comps[nxt_idx][2].values())

    s_before: set[int] = set()
    global_class_order: list[int] = []
    seen_global: set[int] = set()

    for comp_idx, r_tilde in chain:
        adj_c, rot_c, phi_c = raw_comps[comp_idx]
        cur_f = {u: set(nbs) for u, nbs in adj_c.items()}
        suffix_blocks: list[tuple[str, object]] = []

        while len(cur_f) > 1:
            # Test Case A
            chosen_a = None
            for s in sorted(cur_f.keys()):
                if s == r_tilde:
                    continue
                d_s = len(cur_f[s])
                if d_s > 4:
                    continue
                # Check noncut
                seen = {r_tilde}
                st = [r_tilde]
                while st:
                    cur = st.pop()
                    for nb in cur_f[cur]:
                        if nb != s and nb not in seen:
                            seen.add(nb)
                            st.append(nb)
                if len(seen) != len(cur_f) - 1:
                    continue
                cls = phi_c[s]
                same_cls_in_f = sum(1 for u in cur_f if phi_c[u] == cls)
                is_unique_first = (cls not in s_before) and (same_cls_in_f == 1)
                if d_s <= 3 or (d_s == 4 and is_unique_first):
                    if branch_hits is not None:
                        branch_hits.add("case_a1_le3" if d_s <= 3 else "case_a2_deg4_unique")
                    chosen_a = s
                    break
                elif d_s == 4 and branch_hits is not None:
                    branch_hits.add("deg4_dup_skipped_in_a")

            if chosen_a is not None:
                suffix_blocks.append(("A", chosen_a))
                for nb in list(cur_f[chosen_a]):
                    cur_f[nb].remove(chosen_a)
                del cur_f[chosen_a]
            else:
                v_b, c_b = biconnected_leaf_block_avoiding_root(cur_f, r_tilde)
                if branch_hits is not None:
                    branch_hits.add("cut_vertex_leaf_block" if len(v_b) < len(cur_f) else "biconnected_whole_f")
                i_b = v_b - {c_b}
                s_prev = s_before | {phi_c[u] for u in (set(cur_f.keys()) - i_b)}
                if branch_hits is not None:
                    for u in i_b:
                        if sum(1 for w in cur_f[u] if w in v_b) == 4 and (
                            phi_c[u] in s_prev or sum(1 for u2 in i_b if phi_c[u2] == phi_c[u]) >= 2
                        ):
                            branch_hits.add("deg4_dup_retained_to_b")
                x_b = {phi_c[u] for u in i_b} - s_prev
                x_b1 = {x for x in x_b if sum(1 for u in i_b if phi_c[u] == x) == 1}
                x_b2 = x_b - x_b1
                for x in x_b1:
                    u_only = next(u for u in i_b if phi_c[u] == x)
                    assert sum(1 for w in cur_f[u_only] if w in v_b) >= 5

                # Order 0: Quotient Max-Neighbor Grow on Q_B
                if x_b:
                    hb_adj: dict[int, set[int]] = {}
                    for u in v_b:
                        cu = phi_c[u]
                        hb_adj.setdefault(cu, set())
                        for w in cur_f[u]:
                            if w in v_b:
                                cw = phi_c[w]
                                hb_adj[cu].add(cw)
                    x_fast = sorted(x for x in x_b if len(hb_adj[x] & s_prev) >= 2)
                    if x_fast and branch_hits is not None:
                        branch_hits.add("x_fast_nonempty")
                    x_rem = x_b - set(x_fast)
                    # Build Q_B with root -1 representing phi(V(B)) & s_prev
                    qb_adj: dict[int, set[int]] = {-1: set()}
                    for x in x_b:
                        qb_adj[x] = set()
                    for cu, nbs in hb_adj.items():
                        u_q = -1 if cu in s_prev else cu
                        for cw in nbs:
                            w_q = -1 if cw in s_prev else cw
                            if u_q != w_q:
                                qb_adj[u_q].add(w_q)
                                qb_adj[w_q].add(u_q)
                    for y in x_rem:
                        assert len(qb_adj[y]) >= 5
                    ord_rem, _ = max_neighbor_grow(qb_adj, {-1} | set(x_fast))
                    x_ord_mng = x_fast + ord_rem
                else:
                    if branch_hits is not None:
                        branch_hits.add("xb_empty_f0")
                    x_ord_mng = []

                mng_raw_ib = [u for u in sorted(i_b) if phi_c[u] in s_prev]
                for x in x_ord_mng:
                    mng_raw_ib.extend(u for u in sorted(i_b) if phi_c[u] == x)

                # Orders 1, 2, 3: Stellar-Schnyder on B
                ss_orders_vb = stellar_schnyder_three_orders_on_block(
                    v_b,
                    rot_c,
                    c_b,
                    prefer_nontri_outer=prefer_nontri_outer,
                    branch_hits=branch_hits,
                    phi_c=phi_c,
                    i_b=i_b,
                )
                cand_ib_orders = [mng_raw_ib] + [[u for u in o if u != c_b] for o in ss_orders_vb]

                # Evaluate exact quotient score on X_B for each of the 4 candidate orders and assert Lemma 3!
                m_b = sum(sum(1 for w in cur_f[u] if w in v_b) for u in v_b) // 2
                k_b = len(i_b)
                f_b = len(x_b)
                best_ib = None
                best_xb_sc = None
                scores_4 = []
                for cand_ib in cand_ib_orders:
                    seen_loc = set(s_prev)
                    loc_cls_seq = []
                    for u in cand_ib:
                        cx = phi_c[u]
                        if cx not in seen_loc:
                            seen_loc.add(cx)
                            loc_cls_seq.append(cx)
                    assert set(loc_cls_seq) == x_b
                    # Count quotient neighbors in s_prev | earlier_in_loc_cls_seq
                    active_prev = set(s_prev)
                    sc_val = Fraction(0)
                    for cx in loc_cls_seq:
                        r_q = len(h_adj[cx] & active_prev)
                        sc_val += p_score(r_q)
                        active_prev.add(cx)
                    scores_4.append(sc_val)
                    if best_xb_sc is None or sc_val < best_xb_sc:
                        best_xb_sc = sc_val
                        best_ib = cand_ib

                assert scores_4[0] <= Fraction(2, 21) * f_b
                if f_b > 0:
                    assert min(scores_4[1:]) < (
                        Fraction(1, 15) * len(x_b1)
                        + Fraction(109, 1260) * len(x_b2)
                        + Fraction(11, 210) * (3 * k_b - m_b)
                    )
                assert best_xb_sc <= Fraction(13, 90) * k_b + Fraction(1, 15) * f_b - Fraction(2, 45) * m_b

                suffix_blocks.append(("B", best_ib))
                for u in i_b:
                    for nb in list(cur_f[u]):
                        cur_f[nb].remove(u)
                    del cur_f[u]

        assert set(cur_f.keys()) == {r_tilde}
        comp_raw_order = [r_tilde]
        for kind, payload in reversed(suffix_blocks):
            if kind == "A":
                comp_raw_order.append(payload)
            else:
                comp_raw_order.extend(payload)

        for u in comp_raw_order:
            cx = phi_c[u]
            if cx not in seen_global:
                seen_global.add(cx)
                global_class_order.append(cx)
        s_before |= set(phi_c.values())

    assert len(global_class_order) == len(h_adj)
    return global_class_order


def verify_suite_3_lemma_3_and_theorem_1() -> None:
    print("[Suite 3] Verifying Lemma 3, Theorem 1 algebra, non-triangulated multi-copy blocks & W! diagrams...")
    # 1. Exact rational algebraic checks for Lemma 3 & Theorem 1
    assert Fraction(1, 4) * Fraction(2, 21) + Fraction(3, 4) * Fraction(1, 15) == Fraction(31, 420)
    assert Fraction(1, 4) * Fraction(2, 21) + Fraction(3, 4) * Fraction(109, 1260) == Fraction(149, 1680)
    assert Fraction(3, 4) * Fraction(11, 210) == Fraction(11, 280) < Fraction(2, 45)
    assert Fraction(31, 420) + Fraction(2, 15) == Fraction(13, 90) + Fraction(1, 15) - Fraction(1, 252)
    assert Fraction(149, 1680) + Fraction(4, 15) == 2 * Fraction(13, 90) + Fraction(1, 15) - Fraction(1, 5040)
    for r in (1, 2, 3, 4):
        assert p_score(r) <= Fraction(13, 90) + Fraction(1, 15) - Fraction(2, 45) * r
    for r in (1, 2, 3):
        assert Fraction(0) < Fraction(13, 90) - Fraction(2, 45) * r
    assert Fraction(1, 2) - Fraction(13, 90) - Fraction(1, 15) == Fraction(13, 45)
    assert 2 * Fraction(13, 90) == Fraction(13, 45)
    assert 2 * Fraction(13, 45) + Fraction(2, 15) == Fraction(32, 45)
    assert Fraction(13, 45) + Fraction(32, 45) == Fraction(1)

    # 2. Build an explicit plane graph with non-3-connected quad faces (ell_0 = 4) AND internal multi-copy
    #    classes (r_x = 2, including boundary vertices) + disconnected 2nd raw component + Case-A degree-4 peel!
    #    Start from 2 parallel icosahedra glued at {0, 1} with edge {0, 1} deleted (22 raw vertices, 2 quad faces)!
    ico_faces_ccw = [
        (0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 1),
        (1, 6, 2), (2, 6, 7), (2, 7, 3), (3, 7, 8), (3, 8, 4),
        (4, 8, 9), (4, 9, 5), (5, 9, 10), (5, 10, 1), (1, 10, 6),
        (11, 7, 6), (11, 8, 7), (11, 9, 8), (11, 10, 9), (11, 6, 10),
    ]
    # Note (0, 1, 2) and (0, 5, 1) share {0, 1}; keep the other 18 triangles in two wedges + 2 quads!
    other_18 = [t for t in ico_faces_ccw if not (0 in t and 1 in t)]
    assert len(other_18) == 18
    poly_faces = []
    mps = []
    for b_idx in range(2):
        mp = {0: 0, 1: 1}
        for k in range(2, 12):
            mp[k] = 2 + 10 * b_idx + (k - 2)
        mps.append(mp)
        for x, y, z in other_18:
            poly_faces.append([mp[x], mp[y], mp[z]])
    # Two quad faces `(0, 5_0, 1, 2_1)` and `(0, 5_1, 1, 2_0)`:
    # Check orientation: in `(0, 1, 2)`, dart was `1 -> 2` and `2 -> 0`; in `(0, 5, 1)`, dart was `0 -> 5` and `5 -> 1`.
    # So `[0, 5_0, 1, 2_1]` has darts `0 -> 5_0 -> 1 -> 2_1 -> 0`!
    poly_faces.append([0, mps[0][5], 1, mps[1][2]])
    poly_faces.append([0, mps[1][5], 1, mps[0][2]])

    # Build rotation system `rot_ccw` from `poly_faces` (each face in `poly_faces` is CCW, so around u, edge `u -> v`
    # is followed CW by `u -> prev_on_face`, i.e., `prev_on_face` is followed CCW around `u` by `v`!):
    n_c1 = 22
    nxt_around = {u: {} for u in range(n_c1)}
    adj_c1 = {u: set() for u in range(n_c1)}
    for f in poly_faces:
        Lf = len(f)
        for j in range(Lf):
            prev_v = f[(j - 1) % Lf]
            u = f[j]
            nxt_v = f[(j + 1) % Lf]
            nxt_around[u][prev_v] = nxt_v
            adj_c1[u].update((prev_v, nxt_v))
    rot_c1 = {}
    for u in range(n_c1):
        start_nb = min(adj_c1[u])
        cyc = [start_nb]
        while nxt_around[u][cyc[-1]] != start_nb:
            cyc.append(nxt_around[u][cyc[-1]])
        assert len(cyc) == len(adj_c1[u])
        rot_c1[u] = cyc

    # Identify two non-adjacent distant pairs across wedges (`3` in wedge 0 with `18` in wedge 1; `4` in wedge 0 with `19` in wedge 1)
    # so `X_{B, >=2}` is nonempty (`r_x = 2`), while keeping quotient edges simple (no shared neighbor classes)!
    phi_c1 = {u: u for u in range(n_c1)}
    phi_c1[18] = 3
    phi_c1[21] = 5
    # Verify edge bijection (all raw edges map to distinct class pairs and distinct endpoint classes):
    q_edges = set()
    for u in range(n_c1):
        for w in adj_c1[u]:
            if u < w:
                cu, cw = phi_c1[u], phi_c1[w]
                assert cu != cw
                pair = (min(cu, cw), max(cu, cw))
                assert pair not in q_edges
                q_edges.add(pair)

    # Add a 2nd disconnected plane component `C_2` (a triangle `(0, 1, 2)` mapped to classes `(3, 22, 23)`, sharing class `3`!)
    adj_c2 = {0: {1, 2}, 1: {0, 2}, 2: {0, 1}}
    rot_c2 = {0: [1, 2], 1: [2, 0], 2: [0, 1]}
    phi_c2 = {0: 3, 1: 22, 2: 23}
    for u, w in ((0, 1), (1, 2), (0, 2)):
        pair = (min(phi_c2[u], phi_c2[w]), max(phi_c2[u], phi_c2[w]))
        assert pair not in q_edges
        q_edges.add(pair)

    h_adj: dict[int, set[int]] = {}
    for cu, cw in q_edges:
        h_adj.setdefault(cu, set()).add(cw)
        h_adj.setdefault(cw, set()).add(cu)

    branch_hits: set[str] = set()
    ord_z = run_patch_13_45_algorithm(
        h_adj, [(adj_c1, rot_c1, phi_c1), (adj_c2, rot_c2, phi_c2)], branch_hits=branch_hits
    )
    pos_z = {x: i for i, x in enumerate(ord_z)}
    patch_sc = sum(p_score(sum(1 for y in h_adj[x] if pos_z[y] < pos_z[x])) for x in ord_z)
    u_z = n_c1 + 3
    k_z = 2
    v_z = len(h_adj) - 1
    m_z = len(q_edges)
    assert patch_sc <= Fraction(1, 2) + Fraction(13, 90) * (u_z - k_z) + Fraction(1, 15) * v_z - Fraction(2, 45) * m_z

    # 2b. Full-coverage multi-component adversarial fixture exercising EVERY remaining Section 1 & Section 3 branch:
    #     - C_0: star on root class 0 + classes 101..105 and 400..411
    #     - C_1: non-2-connected plane graph (cut vertex 11) joining block B_0 (modified icosahedron with degree-4
    #            unique-first vertex 12 peeled in Case A(2)) and leaf block B_1 (pentagonal face [13,14,15,16,17],
    #            ell_sigma = 5, with 5 degree-4 duplicate vertices retained into Case B and non-empty x_fast!)
    #     - C_2: 42-vertex geodesic icosahedron (pure triangulation, ell_0 = 3) with multi-copy classes (r_x = 2)
    #            simultaneously hitting BOTH outer-triangle boundary vertices a_2 and a_3!
    #     - C_3: saturated 12-vertex icosahedron on classes 400..411 (all visited in C_0 -> Lemma 1 saturated branch + f = 0 Case B!)
    def make_rot_from_ccw_faces(n_v: int, ccw_faces: list[list[int]]) -> tuple[dict[int, set[int]], dict[int, list[int]]]:
        nxt = {u: {} for u in range(n_v)}
        adj_m = {u: set() for u in range(n_v)}
        for f_cyc in ccw_faces:
            Lf = len(f_cyc)
            for j in range(Lf):
                pv, u, nv = f_cyc[(j - 1) % Lf], f_cyc[j], f_cyc[(j + 1) % Lf]
                nxt[u][pv] = nv
                adj_m[u].update((pv, nv))
        rot_m = {}
        for u in range(n_v):
            s0 = min(adj_m[u])
            cyc = [s0]
            while nxt[u][cyc[-1]] != s0:
                cyc.append(nxt[u][cyc[-1]])
            assert len(cyc) == len(adj_m[u])
            rot_m[u] = cyc
        return adj_m, rot_m

    b0_faces = [list(f) for f in ico_faces_ccw if f not in ((0, 1, 2), (1, 6, 2))] + [
        [0, 1, 12],
        [1, 6, 12],
        [6, 2, 12],
        [2, 0, 12],
    ]
    adj_b0, rot_b0 = make_rot_from_ccw_faces(13, b0_faces)
    assert len(adj_b0[12]) == 4

    b1_faces_local = [list(f) for f in ico_faces_ccw if 0 not in f] + [[1, 2, 3, 4, 5]]
    mp_b1 = {11: 11}
    for u in range(1, 11):
        mp_b1[u] = 12 + u
    adj_b1 = {mp_b1[u]: set() for u in mp_b1}
    nxt_b1 = {mp_b1[u]: {} for u in mp_b1}
    for f_cyc in b1_faces_local:
        fm = [mp_b1[x] for x in f_cyc]
        Lf = len(fm)
        for j in range(Lf):
            pv, u, nv = fm[(j - 1) % Lf], fm[j], fm[(j + 1) % Lf]
            nxt_b1[u][pv] = nv
            adj_b1[u].update((pv, nv))
    rot_b1 = {}
    for u in adj_b1:
        s0 = min(adj_b1[u])
        cyc = [s0]
        while nxt_b1[u][cyc[-1]] != s0:
            cyc.append(nxt_b1[u][cyc[-1]])
        rot_b1[u] = cyc

    adj_comb = {u: set(adj_b0.get(u, set())) | set(adj_b1.get(u, set())) for u in range(23)}
    # Embed B_1 inside one incident face of cut vertex 11 in B_0 so the combined rotation at 11 is planar;
    # note `induce_plane_block_faces` restricts `rot_comb[11]` back to `B_0` or `B_1`, preserving every facial cycle!
    rot_comb = {
        u: (rot_b0[11] + rot_b1[11] if u == 11 else (rot_b0[u] if u in rot_b0 else rot_b1[u]))
        for u in range(23)
    }
    phi_comb = {u: u for u in range(23)}
    for idx_cls, u in enumerate((13, 14, 15, 16, 17), start=101):
        phi_comb[u] = idx_cls

    phi_c0 = {0: 0, 1: 101, 2: 102, 3: 103, 4: 104, 5: 105}
    rot_c0 = {0: [1, 2, 3, 4, 5], 1: [0], 2: [0], 3: [0], 4: [0], 5: [0]}
    adj_c0 = {u: set(nbs) for u, nbs in rot_c0.items()}
    for extra in range(12):
        vid = 6 + extra
        rot_c0[0].append(vid)
        rot_c0[vid] = [0]
        adj_c0[0].add(vid)
        adj_c0[vid] = {0}
        phi_c0[vid] = 400 + extra

    mid_cache_g: dict[tuple[int, int], int] = {}
    nxt_vg = 12
    geo_faces_all: list[list[int]] = []
    for a, b, c in ico_faces_ccw:
        pts = []
        for x, y in ((a, b), (b, c), (c, a)):
            key = (min(x, y), max(x, y))
            if key not in mid_cache_g:
                mid_cache_g[key] = nxt_vg
                nxt_vg += 1
            pts.append(mid_cache_g[key])
        mab, mbc, mca = pts
        geo_faces_all.extend([[a, mab, mca], [mab, b, mbc], [mca, mbc, c], [mab, mbc, mca]])
    adj_geo, rot_geo = make_rot_from_ccw_faces(42, geo_faces_all)
    # Pair all 5 northern-cap neighbours {12, 14, 16, 18, 20} of root 0 with the independent southern-cap
    # vertices {7, 8, 9, 10, 11} so BOTH outer-triangle boundary vertices a_2 and a_3 have r_x = 2!
    phi_geo = {
        0: 0,
        12: 201, 7: 201,
        14: 202, 8: 202,
        16: 203, 9: 203,
        18: 204, 10: 204,
        20: 205, 11: 205,
    }
    for u in range(42):
        if u not in phi_geo:
            phi_geo[u] = 300 + u

    adj_ico, rot_ico = make_rot_from_ccw_faces(12, [list(f) for f in ico_faces_ccw])
    phi_ico = {u: 400 + u for u in range(12)}

    raw_adv = [
        (adj_c0, rot_c0, phi_c0),
        (adj_comb, rot_comb, phi_comb),
        (adj_geo, rot_geo, phi_geo),
        (adj_ico, rot_ico, phi_ico),
    ]
    q_edges_adv = set()
    h_adj_adv: dict[int, set[int]] = {}
    for adj_x, _, phi_x in raw_adv:
        for u, nbs in adj_x.items():
            for w in nbs:
                if u < w:
                    cu, cw = phi_x[u], phi_x[w]
                    assert cu != cw
                    e_pair = (min(cu, cw), max(cu, cw))
                    assert e_pair not in q_edges_adv
                    q_edges_adv.add(e_pair)
                    h_adj_adv.setdefault(cu, set()).add(cw)
                    h_adj_adv.setdefault(cw, set()).add(cu)

    for pref_nontri in (True, False):
        ord_adv = run_patch_13_45_algorithm(
            h_adj_adv, raw_adv, prefer_nontri_outer=pref_nontri, branch_hits=branch_hits
        )
        pos_adv = {x: i for i, x in enumerate(ord_adv)}
        sc_adv = sum(p_score(sum(1 for y in h_adj_adv[x] if pos_adv[y] < pos_adv[x])) for x in ord_adv)
        u_adv = sum(len(c[0]) for c in raw_adv)
        k_adv = len(raw_adv)
        v_adv = len(h_adj_adv) - 1
        m_adv = len(q_edges_adv)
        assert (
            sc_adv
            <= Fraction(1, 2)
            + Fraction(13, 90) * (u_adv - k_adv)
            + Fraction(1, 15) * v_adv
            - Fraction(2, 45) * m_adv
        )

    # Also test pentagonal outer face ell_0 = 5 directly when c_B lies on the pentagon `[13, 14, 15, 16, 17]`:
    _ = stellar_schnyder_three_orders_on_block(
        set(adj_b1.keys()), rot_b1, 13, prefer_nontri_outer=True, branch_hits=branch_hits
    )
    _ = stellar_schnyder_three_orders_on_block(
        set(adj_b1.keys()), rot_b1, 13, prefer_nontri_outer=False, branch_hits=branch_hits
    )

    required_branches = {
        "lemma1_bridge",
        "lemma1_saturated",
        "case_a1_le3",
        "case_a2_deg4_unique",
        "deg4_dup_skipped_in_a",
        "deg4_dup_retained_to_b",
        "cut_vertex_leaf_block",
        "biconnected_whole_f",
        "x_fast_nonempty",
        "xb_empty_f0",
        "ell0_eq_3",
        "ell0_ge_4",
        "ell0_3_boundary_multicopy_a2_and_a3",
        "pentagon_face_ell5",
        "pentagon_with_ell0_5",
        "pentagon_with_ell0_3",
    }
    missing_branches = required_branches - branch_hits
    assert not missing_branches, f"Missing algorithm branch coverage: {sorted(missing_branches)}"

    # 3. Exhaustive 8! = 40,320 permutation verification on an 8-vertex 3-patch triangle hypergraph with duplicate lifts!
    W = 8
    # Construct a connected-link 3-patch triangle complex on 0..7:
    # Hub 0 carries TWO edge-disjoint planar subgraphs on {1..7}:
    #   J_0: wheel centered at 1 with rim 2-3-4-5-6-2 (`10` edges)
    #   J_1: star/triangles `(7, 2, 4), (7, 4, 6), (7, 3, 5)` (`6` edges on `{2,3,4,5,6,7}`, edge-disjoint from J_0!)
    j0_tris = [(1, 2, 3), (1, 3, 4), (1, 4, 5), (1, 5, 6), (1, 6, 2)]
    j0_edges = {(1,2),(1,3),(1,4),(1,5),(1,6),(2,3),(3,4),(4,5),(5,6),(2,6)}
    j1_edges = {(7,2),(7,4),(2,4),(4,6),(7,6),(7,3),(7,5),(3,5)}
    assert not (j0_edges & j1_edges)
    tris_3patch = set()
    for u, v in j0_edges | j1_edges:
        tris_3patch.add(tuple(sorted((0, u, v))))

    # Build H_z for z = 0..7
    h_all = {z: {} for z in range(W)}
    g_edges = set()
    for a, b_v, c in tris_3patch:
        for x, y, w in ((a, b_v, c), (b_v, a, c), (c, a, b_v)):
            h_all[x].setdefault(y, set()).add(w)
            h_all[x].setdefault(w, set()).add(y)
        for u, v in ((a, b_v), (b_v, c), (a, c)):
            g_edges.add((min(u, v), max(u, v)))

    # Build planar lifts `raw_comps_z` for each z = 0..7:
    # - For z = 0: component 1 = J_0 on {1..6}, component 2 = J_1 on {2..7} (disconnected 2-component lift with 5 duplicate spots!)
    rot_j0 = {
        1: [2, 3, 4, 5, 6],
        2: [1, 6, 3],
        3: [1, 2, 4],
        4: [1, 3, 5],
        5: [1, 4, 6],
        6: [1, 5, 2],
    }
    adj_j0 = {u: set(nbs) for u, nbs in rot_j0.items()}
    phi_j0 = {u: u for u in rot_j0}

    # J_1 has two triangles (7,2,4) and (7,4,6) sharing (7,4) + triangle (7,3,5) sharing vertex 7:
    rot_j1 = {
        7: [2, 4, 6, 3, 5],
        2: [4, 7],
        4: [7, 2, 6],
        6: [4, 7],
        3: [5, 7],
        5: [7, 3],
    }
    adj_j1 = {u: set(nbs) for u, nbs in rot_j1.items()}
    phi_j1 = {u: u for u in rot_j1}

    raw_lifts = {0: [(adj_j0, rot_j0, phi_j0), (adj_j1, rot_j1, phi_j1)]}
    for z in range(1, W):
        # At z in 1..7, H_z is a star centered at 0!
        leaves = sorted(h_all[z][0])
        rot_star = {0: leaves}
        for lf in leaves:
            rot_star[lf] = [0]
        adj_star = {u: set(nbs) for u, nbs in rot_star.items()}
        phi_star = {u: u for u in rot_star}
        raw_lifts[z] = [(adj_star, rot_star, phi_star)]

    U_tot = sum(sum(len(c[0]) for c in raw_lifts[z]) for z in range(W))
    L_tot = 3 * len(tris_3patch)
    e_tot = len(g_edges)
    b_tot = max((W + 1) // 2, e_tot - len(tris_3patch))

    order_bound = Fraction(0)
    for z in range(W):
        oz = run_patch_13_45_algorithm(h_all[z], raw_lifts[z])
        pz = {x: i for i, x in enumerate(oz)}
        order_bound += sum(p_score(sum(1 for y in h_all[z][x] if pz[y] < pz[x])) for x in oz)

    # Exact average of s(pi) over all 8! = 40,320 permutations pi of 0..7:
    total_seeds = 0
    n_perms = 0
    for pi in permutations(range(W)):
        rk = [0] * W
        for idx, v in enumerate(pi):
            rk[v] = idx
        for z in range(W):
            rz = rk[z]
            act = [u for u in h_all[z] if rk[u] < rz]
            if not act:
                continue
            act_set = set(act)
            seen = set()
            for u in act:
                if u not in seen:
                    total_seeds += 1
                    seen.add(u)
                    st = [u]
                    while st:
                        cur = st.pop()
                        for nb in h_all[z][cur]:
                            if nb in act_set and nb not in seen:
                                seen.add(nb)
                                st.append(nb)
        n_perms += 1
    assert n_perms == 40320
    exact_es = Fraction(total_seeds, n_perms)
    thm1_bound = Fraction(13, 90) * U_tot + Fraction(13, 45) * W + Fraction(2, 15) * b_tot
    assert exact_es <= order_bound <= thm1_bound
    print(f"  Suite 3 passed (8! exact E[s]={exact_es} <= alg_score={order_bound} <= Thm1={thm1_bound}).")


# ---------------------------------------------------------------------------
# Suite 4: Proposition 2 (Projective-plane partner-symmetric 2/7 & 4/21 barrier)
# ---------------------------------------------------------------------------


def build_pg2_fp(p: int):
    pts = []
    idx_map = {}
    for x in range(p):
        for y in range(p):
            for z in range(p):
                if (x, y, z) == (0, 0, 0):
                    continue
                f = x if x != 0 else (y if y != 0 else z)
                inv = pow(f, p - 2, p)
                rep = ((x * inv) % p, (y * inv) % p, (z * inv) % p)
                if rep not in idx_map:
                    idx_map[rep] = len(pts)
                    pts.append(rep)
    W = len(pts)
    assert W == p * p + p + 1
    lines = []
    abs_pts = set()
    for i, (x1, y1, z1) in enumerate(pts):
        L = [j for j, (x2, y2, z2) in enumerate(pts) if (x1 * x2 + y1 * y2 + z1 * z2) % p == 0]
        assert len(L) == p + 1
        lines.append(L)
        if i in L:
            abs_pts.add(i)
    assert len(abs_pts) == p + 1
    return W, lines, abs_pts


def waleicki_double_fans(poles: list[int], eq: list[int], r: int) -> list[list[tuple[int, int]]]:
    assert len(poles) == 2 * r and len(eq) == 2 * r
    fans = []
    seen_all = set()
    for s in range(r):
        fe = []
        for x in range(2 * r):
            for y in range(x + 1, 2 * r):
                if (x + y) % (2 * r) in (2 * s, 2 * s + 1):
                    fe.append((eq[x], eq[y]))
        assert len(fe) == 2 * r - 1
        p0, p1 = poles[2 * s], poles[2 * s + 1]
        for x in range(2 * r):
            fe.append((p0, eq[x]))
            fe.append((p1, eq[x]))
        fe.append((p0, p1))
        assert len(fe) == 6 * r
        for u, v in fe:
            e = (min(u, v), max(u, v))
            assert e not in seen_all
            seen_all.add(e)
        fans.append(fe)
    assert len(seen_all) == 6 * r * r
    return fans


def verify_suite_4_proposition_2() -> None:
    print("[Suite 4] Verifying Proposition 2 (Partner-symmetric PG(2, p) 2/7 & all-order 4/21 barrier)...")
    prev_ratio = Fraction(0)
    for r in (2, 3, 5, 6):
        p = 4 * r - 1
        W, lines, abs_pts = build_pg2_fp(p)

        # Verify A^2 == J + p * I identically for p in {7, 11}
        if p <= 11:
            line_sets = [set(L) for L in lines]
            for i in range(W):
                assert len(line_sets[i]) == p + 1
                for j in range(i + 1, W):
                    assert len(line_sets[i] & line_sets[j]) == 1

        # Hierholzer Euler-tour alternating red/blue symmetric 2r-factor
        adj_e = {i: [] for i in range(W)}
        edges = []
        for z in range(W):
            for u in lines[z]:
                if z < u:
                    eid = len(edges)
                    edges.append((z, u, False))
                    adj_e[z].append((u, eid))
                    adj_e[u].append((z, eid))
        abs_sorted = sorted(abs_pts)
        for k in range(0, 4 * r, 2):
            u, v = abs_sorted[k], abs_sorted[k + 1]
            eid = len(edges)
            edges.append((u, v, True))
            adj_e[u].append((v, eid))
            adj_e[v].append((u, eid))
        for i in range(W):
            assert len(adj_e[i]) == 4 * r

        used = [False] * len(edges)
        ptr = [0] * W
        red_eids = set()
        for start in range(W):
            while ptr[start] < len(adj_e[start]) and used[adj_e[start][ptr[start]][1]]:
                ptr[start] += 1
            if ptr[start] == len(adj_e[start]):
                continue
            st_v = [start]
            st_e = []
            circ = []
            while st_v:
                v = st_v[-1]
                while ptr[v] < len(adj_e[v]) and used[adj_e[v][ptr[v]][1]]:
                    ptr[v] += 1
                if ptr[v] == len(adj_e[v]):
                    st_v.pop()
                    if st_e:
                        circ.append(st_e.pop())
                else:
                    nb, eid = adj_e[v][ptr[v]]
                    ptr[v] += 1
                    used[eid] = True
                    st_v.append(nb)
                    st_e.append(eid)
            assert len(circ) % 2 == 0
            for idx, eid in enumerate(circ):
                if idx % 2 == 0:
                    red_eids.add(eid)

        q_eq = {i: set() for i in range(W)}
        for eid, (u, v, is_aux) in enumerate(edges):
            if not is_aux and eid in red_eids:
                q_eq[u].add(v)
                q_eq[v].add(u)
        for z in range(W):
            if z not in abs_pts:
                assert len(q_eq[z]) == 2 * r
                for u in q_eq[z]:
                    assert z in q_eq[u]

        # Build P_r and exact planar lifts (recording both raw spot multiplicities and raw planar lift edges)
        f_owner = {}
        f_set = set()
        raw_mult = {}
        raw_edges_by_z: dict[int, list[tuple[int, int]]] = {z: [] for z in range(W)}
        for z in range(W):
            if z not in abs_pts:
                eq = sorted(q_eq[z])
                poles = sorted(set(lines[z]) - q_eq[z])
                fans = waleicki_double_fans(poles, eq, r)
                for fan in fans:
                    vf = set()
                    for u, v in fan:
                        tri = tuple(sorted((z, u, v)))
                        if tri not in f_set:
                            f_set.add(tri)
                            f_owner[tri] = z
                            vf.add(u)
                            vf.add(v)
                            raw_edges_by_z[z].append((min(u, v), max(u, v)))
                    for u in vf:
                        raw_mult[(z, u)] = raw_mult.get((z, u), 0) + 1
            else:
                rem = [u for u in lines[z] if u != z]
                vf = set()
                for j in range(len(rem) - 1):
                    u, v = rem[j], rem[j + 1]
                    tri = tuple(sorted((z, u, v)))
                    if tri not in f_set:
                        f_set.add(tri)
                        f_owner[tri] = z
                        vf.add(u)
                        vf.add(v)
                        raw_edges_by_z[z].append((min(u, v), max(u, v)))
                for u in vf:
                    raw_mult[(z, u)] = raw_mult.get((z, u), 0) + 1

        star_centers = set()
        star_leaves = set()
        for (a, b_v, c), zp in f_owner.items():
            u, v = [x for x in (a, b_v, c) if x != zp]
            star_centers.add((u, zp))
            star_centers.add((v, zp))
            star_leaves.add((u, v, zp))
            star_leaves.add((v, u, zp))
            raw_edges_by_z[u].append((min(zp, v), max(zp, v)))
            raw_edges_by_z[v].append((min(zp, u), max(zp, u)))
        for u, zp in star_centers:
            raw_mult[(u, zp)] = raw_mult.get((u, zp), 0) + 1
        for u, v, _ in star_leaves:
            raw_mult[(u, v)] = raw_mult.get((u, v), 0) + 1

        h_adj = {z: {} for z in range(W)}
        g_edges = set()
        for a, b_v, c in f_set:
            for x, y, w in ((a, b_v, c), (b_v, a, c), (c, a, b_v)):
                h_adj[x].setdefault(y, set()).add(w)
                h_adj[x].setdefault(w, set()).add(y)
            for u, v in ((a, b_v), (b_v, c), (a, c)):
                g_edges.add((min(u, v), max(u, v)))

        # Verify all W links H_z are connected (W_split == W), vertex surjectivity, and exact planar-lift edge bijection
        line_sets_all = [set(L) for L in lines]
        for z in range(W):
            s0 = next(iter(h_adj[z]))
            seen = {s0}
            st = [s0]
            while st:
                cur = st.pop()
                for nb in h_adj[z][cur]:
                    if nb not in seen:
                        seen.add(nb)
                        st.append(nb)
            assert len(seen) == len(h_adj[z])
            for y in h_adj[z]:
                assert (z, y) in raw_mult and raw_mult[(z, y)] >= 1
            expected_hz_edges = {
                (min(y, w), max(y, w)) for y, nbs in h_adj[z].items() for w in nbs if y < w
            }
            assert len(raw_edges_by_z[z]) == len(expected_hz_edges)
            assert set(raw_edges_by_z[z]) == expected_hz_edges

        # Partner-symmetrized U, spot-multiplicity bounds, L >= 3(e - b), and exact uniform-pi lower bound
        sym_mult = {}
        for u, v in g_edges:
            assert (u, v) in raw_mult and (v, u) in raw_mult
            assert raw_mult[(u, v)] >= 1 and raw_mult[(v, u)] >= 1
            m_uv = max(raw_mult[(u, v)], raw_mult[(v, u)])
            sym_mult[(u, v)] = m_uv
            sym_mult[(v, u)] = m_uv
            if u not in abs_pts and v not in abs_pts:
                if v in line_sets_all[u]:
                    if v in q_eq[u]:
                        assert m_uv in (r + 1, r + 2)
                    else:
                        assert m_uv in (2, 3)
                else:
                    assert m_uv == 1

        l_raw = sum(len(raw_edges_by_z[z]) for z in range(W))
        b_val = max(W, len(g_edges) - len(f_set))
        assert l_raw == 3 * len(f_set) >= 3 * (len(g_edges) - b_val)

        u_sym = 2 * sum(sym_mult[(u, v)] for u, v in g_edges)
        g_val = Fraction(u_sym, 2)
        pure_leaves = sum(1 for z in range(W) for u, nbs in h_adj[z].items() if len(nbs) == 1)
        es_lb = Fraction(pure_leaves, 6)
        ratio = es_lb / g_val
        assert ratio > prev_ratio
        prev_ratio = ratio
        if p >= 19:
            assert ratio > Fraction(1, 4), f"Expected ratio > 1/4 at p={p}, got {float(ratio)}"

        # Test adversarial deterministic vertex orders (degree-desc, abs-first, BFS, random)
        if p <= 19:
            rng = random.Random(p)
            cand_pis = [
                sorted(range(W), key=lambda z: (-len(h_adj[z]), z)),
                sorted(abs_pts) + [z for z in range(W) if z not in abs_pts],
                list(range(W)),
                rng.sample(range(W), W),
            ]
            min_det = Fraction(1)
            for pi in cand_pis:
                rk = [0] * W
                for idx, v in enumerate(pi):
                    rk[v] = idx
                s_det = 0
                for z in range(W):
                    rz = rk[z]
                    act_set = {u for u in h_adj[z] if rk[u] < rz}
                    seen = set()
                    for u in act_set:
                        if u not in seen:
                            s_det += 1
                            seen.add(u)
                            st = [u]
                            while st:
                                cur = st.pop()
                                for nb in h_adj[z][cur]:
                                    if nb in act_set and nb not in seen:
                                        seen.add(nb)
                                        st.append(nb)
                min_det = min(min_det, Fraction(s_det, 1) / g_val)
            assert min_det > Fraction(4, 21)
        print(f"    p={p:2d} (r={r}, W={W:3d}): E[s]/g >= {float(ratio):.6f} (-> 2/7 = {2/7:.6f})")
    print("  Suite 4 passed.")


def main() -> None:
    t0 = time.time()
    verify_suite_1_proposition_1()
    verify_suite_2_lemma_2()
    verify_suite_3_lemma_3_and_theorem_1()
    verify_suite_4_proposition_2()
    dt = time.time() - t0
    print(f"\nALL CHECKS PASSED ({dt:.2f}s)")


if __name__ == "__main__":
    main()
