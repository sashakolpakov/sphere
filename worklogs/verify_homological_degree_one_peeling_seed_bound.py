#!/usr/bin/env python3
"""Standalone pure-Python standard-library verifier for:
worklogs/homological-degree-one-peeling-and-sub-two-sevenths-seed-bound.md

Verifies every lemma, proposition, theorem, symbolic (1, ln 2) identity,
pure-rational finite-S truncation certificate, unnamed port-implication
round-trip decoding, and structural barrier family using Python 3 standard
library modules only and explicit check(...) calls (so `python3 -B` and
`python3 -B -O` execute the exact same verification suite).
"""

from collections import deque
from fractions import Fraction
from itertools import combinations
import math
import random


CHECKS_PASSED = 0


def check(cond, msg):
    global CHECKS_PASSED
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILURE: {msg}")
    CHECKS_PASSED += 1


# ---------------------------------------------------------------------------
# Exact Q-linear algebra and graph / planar-rotation helpers
# ---------------------------------------------------------------------------


def p_cost(r):
    return Fraction(1, (r + 1) * (r + 2))


def delta2_p(r):
    return p_cost(r) - 2 * p_cost(r + 1) + p_cost(r + 2)


def rank_over_q(rows):
    """Exact Gaussian-elimination row rank over Q for sparse rows [{col: Fraction}]."""
    pivots = {}
    for row in rows:
        cur = {c: Fraction(v) for c, v in row.items() if v != 0}
        for pcol, prow in pivots.items():
            if pcol in cur:
                factor = cur[pcol]
                for c, pv in prow.items():
                    nv = cur.get(c, Fraction(0)) - factor * pv
                    if nv == 0:
                        cur.pop(c, None)
                    else:
                        cur[c] = nv
        if cur:
            pcol = min(cur.keys())
            pv = cur[pcol]
            pivots[pcol] = {c: v / pv for c, v in cur.items()}
    return len(pivots)


def connected_components(vertices, adj):
    seen = set()
    comps = []
    for v in vertices:
        if v not in seen:
            comp = []
            q = deque([v])
            seen.add(v)
            while q:
                u = q.popleft()
                comp.append(u)
                for w in adj.get(u, ()):
                    if w not in seen:
                        seen.add(w)
                        q.append(w)
            comps.append(comp)
    return comps


def closure_2bootstrap(edges, triangles, seeds):
    """Compute iterated 2-bootstrap triangle closure Cl_T(seeds)."""
    known = set(seeds)
    edge_set = set(edges)
    check(known.issubset(edge_set), "Seeds must be a subset of E(G)")
    changed = True
    while changed:
        changed = False
        for tri in triangles:
            hit = [f for f in tri if f in known]
            if len(hit) == 2:
                rem = [f for f in tri if f not in known]
                check(len(rem) == 1, "Triangle must have 3 distinct bundles")
                known.add(rem[0])
                changed = True
    return known


def verify_planar_rotation_system(vertices, edges, rotation):
    """Verify via Euler's polyhedral face count V - E + F = C + 1 (genus 0 on every
    connected component) that `rotation` ({v: [cyclic neighbors]}) is a valid simple
    planar combinatorial embedding of (vertices, edges).
    """
    vset = set(vertices)
    eset = set()
    adj = {v: set() for v in vset}
    for u, w in edges:
        check(u in vset and w in vset and u != w, f"Invalid edge {(u, w)}")
        e = frozenset((u, w))
        check(e not in eset, f"Parallel edge {(u, w)} in planar graph")
        eset.add(e)
        adj[u].add(w)
        adj[w].add(u)

    for v in vset:
        cyc = list(rotation.get(v, []))
        check(len(cyc) == len(adj[v]) and set(cyc) == adj[v],
              f"Rotation at {v} does not match adjacency")

    next_around = {}
    for v in vset:
        cyc = rotation[v]
        d = len(cyc)
        for i, w in enumerate(cyc):
            next_around[(v, w)] = cyc[(i + 1) % d]

    # Count facial walks on each non-isolated connected component
    comps = connected_components(vset, adj)
    for comp in comps:
        comp_edges = [e for e in eset if next(iter(e)) in comp]
        if not comp_edges:
            check(len(comp) == 1, "Edgeless component must have 1 vertex")
            continue
        darts = set()
        for e in comp_edges:
            u, w = tuple(e)
            darts.add((u, w))
            darts.add((w, u))
        visited = set()
        faces = 0
        for d0 in darts:
            if d0 not in visited:
                faces += 1
                cur = d0
                while cur not in visited:
                    visited.add(cur)
                    u, w = cur
                    # Twin dart is (w, u); follow next dart after u in rotation[w]
                    cur = (w, next_around[(w, u)])
                check(cur == d0, "Facial walk must close at starting dart")
        # Genus-0 identity for connected component: |V| - |E| + |F| == 2
        euler_char = len(comp) - len(comp_edges) + faces
        check(euler_char == 2,
              f"Non-planar rotation system: V={len(comp)}, E={len(comp_edges)}, F={faces}, V-E+F={euler_char}")


def double_fan_rotation(poles, path_seq, present_edges):
    """Build an explicit planar rotation system for any subgraph of a double-fan
    with poles (p1, p2) and equator path path_seq = [q_0, ..., q_{m-1}].
    Embed p1 at (0, +1), p2 at (0, -1), q_i at (i + 1, 0), and edge (p1, p2) routed
    around the left of q_0 at x = 0.
    """
    p1, p2 = poles
    eset = {frozenset(e) for e in present_edges}
    rot = {}

    # Around p1 at (0, +1) (clockwise): q_{m-1}, ..., q_0, p2
    cyc_p1 = []
    for q in reversed(path_seq):
        if frozenset((p1, q)) in eset:
            cyc_p1.append(q)
    if frozenset((p1, p2)) in eset:
        cyc_p1.append(p2)
    rot[p1] = cyc_p1

    # Around p2 at (0, -1) (clockwise): p1, q_0, ..., q_{m-1}
    cyc_p2 = []
    if frozenset((p1, p2)) in eset:
        cyc_p2.append(p1)
    for q in path_seq:
        if frozenset((p2, q)) in eset:
            cyc_p2.append(q)
    rot[p2] = cyc_p2

    # Around q_i (clockwise): p1 (up), q_{i+1} (right), p2 (down), q_{i-1} (left)
    m = len(path_seq)
    for i, q in enumerate(path_seq):
        cand = [p1]
        if i + 1 < m:
            cand.append(path_seq[i + 1])
        cand.append(p2)
        if i - 1 >= 0:
            cand.append(path_seq[i - 1])
        rot[q] = [w for w in cand if frozenset((q, w)) in eset]

    vs = {u for e in eset for u in e}
    return {v: rot[v] for v in vs}


def verify_series_parallel_or_rotation_planar(vertices, edges, explicit_rotation=None):
    """Rigorously certify simple planarity of (vertices, edges):
    - If `explicit_rotation` is provided, verify genus 0 directly via Euler's face
      count V - E + F = 2 on every non-isolated connected component.
    - Otherwise reduce by planarity-preserving degree-<=1 deletion and degree-2
      series-parallel suppression (G with deg(v)=2, N(v)={u,w} is planar iff
      (G \\ {v}) U {{u,w}} is planar) and check that all edges reduce completely.
    """
    vset = set(vertices)
    adj = {v: set() for v in vset}
    eset = set()
    for u, w in edges:
        check(u in vset and w in vset and u != w, f"Invalid raw edge {(u, w)}")
        e = frozenset((u, w))
        check(e not in eset, f"Parallel raw edge {(u, w)} in H_tilde")
        eset.add(e)
        adj[u].add(w)
        adj[w].add(u)

    if explicit_rotation is not None:
        verify_planar_rotation_system(vset, [tuple(e) for e in eset], explicit_rotation)
        return

    changed = True
    while changed:
        changed = False
        for v in sorted(list(adj.keys())):
            if v not in adj:
                continue
            d = len(adj[v])
            if d == 0:
                del adj[v]
                changed = True
            elif d == 1:
                u = next(iter(adj[v]))
                adj[u].remove(v)
                del adj[v]
                changed = True
            elif d == 2:
                u, w = tuple(adj[v])
                adj[u].remove(v)
                adj[w].remove(v)
                if w not in adj[u]:
                    adj[u].add(w)
                    adj[w].add(u)
                del adj[v]
                changed = True
    check(len(adj) == 0,
          f"Non-series-parallel raw component on {len(adj)} vertices requires explicit planar rotation certificate")


# ---------------------------------------------------------------------------
# Section 1: Order-free 2-bootstrap decoding and homological degree-1 peeling
# ---------------------------------------------------------------------------


class PatchedBundleComplex:
    """Explicit patched complete-meridian external-bundle complex (G, T, H_tilde)
    built from original patches by performing the exact local-class component
    splitting of patch-potentials-and-external-bundles.md (Section 1), together
    with unnamed local class charts, coherent spot serials, circular port rings,
    reversing offsets, and marked good 3-patch turns for testing actual
    port-implication decoding without passing vertex names or orders.
    """

    def __init__(
        self,
        orig_patches,
        orig_bundle_mults,
        orig_patch_triples,
        extra_bad=0,
        extra_genus=0,
        spot_index_overrides=None,
        patch_planar_rotations=None,
    ):
        orig_list = list(orig_patches)
        p_idx = {p: i for i, p in enumerate(orig_list)}
        overrides = dict(spot_index_overrides or {})
        rot_specs = dict(patch_planar_rotations or {})

        # Validate original-patch bundles (at most one per unordered pair of distinct original patches)
        canon_orig_mult = {}
        patch_classes = {p: [] for p in orig_list}
        patch_class_adj = {p: {} for p in orig_list}
        for (p, q), m in orig_bundle_mults.items():
            check(p != q and m >= 1, "Original bundles must join distinct patches with m >= 1")
            fpq = (p, q) if p_idx[p] < p_idx[q] else (q, p)
            check(fpq not in canon_orig_mult, f"Duplicate original-patch bundle {fpq}")
            canon_orig_mult[fpq] = m
            patch_classes[p].append((p, q))
            patch_classes[q].append((q, p))
            patch_class_adj[p][(p, q)] = set()
            patch_class_adj[q][(q, p)] = set()

        # Validate selected good 3-patch triangles (at most one per unordered triple of original patches)
        canon_orig_triples = []
        seen_orig_triples = set()
        for a, b_p, c in orig_patch_triples:
            ps = sorted([a, b_p, c], key=lambda x: p_idx[x])
            check(len(set(ps)) == 3, "Good 3-patch triangle must visit 3 distinct original patches")
            tkey = tuple(ps)
            check(tkey not in seen_orig_triples, "At most one selected triangle per original patch triple")
            seen_orig_triples.add(tkey)
            x, y, z = tkey
            for fpq in ((x, y), (y, z), (x, z)):
                check(fpq in canon_orig_mult, f"Triangle side {fpq} missing from original bundles")
            canon_orig_triples.append(tkey)
            patch_class_adj[x][(x, y)].add((x, z))
            patch_class_adj[x][(x, z)].add((x, y))
            patch_class_adj[y][(y, x)].add((y, z))
            patch_class_adj[y][(y, z)].add((y, x))
            patch_class_adj[z][(z, x)].add((z, y))
            patch_class_adj[z][(z, y)].add((z, x))

        # Split each original patch P into the connected components of its local class graph
        # (omitting patches with no external class), exactly as in patch-potentials Section 1!
        self.vertices = []
        class_to_split_v = {}
        for p in orig_list:
            if not patch_classes[p]:
                continue
            comps = connected_components(patch_classes[p], patch_class_adj[p])
            for comp_i, comp in enumerate(comps):
                sv = (p, comp_i)
                self.vertices.append(sv)
                for cls in comp:
                    class_to_split_v[cls] = sv

        self.W = len(self.vertices)
        v_idx = {v: i for i, v in enumerate(self.vertices)}
        self.v_idx = v_idx
        self.bundles = []
        self.mult = {}
        orig_to_split_bundle = {}
        g_adj = {v: set() for v in self.vertices}
        for (p, q), m in canon_orig_mult.items():
            u = class_to_split_v[(p, q)]
            v = class_to_split_v[(q, p)]
            check(u != v, "Split bundle endpoints lie in distinct original patches")
            f = (u, v) if v_idx[u] < v_idx[v] else (v, u)
            check(f not in self.mult, "Split bundle graph G must be simple")
            self.bundles.append(f)
            self.mult[f] = m
            orig_to_split_bundle[(p, q)] = f
            g_adj[u].add(v)
            g_adj[v].add(u)

        # Build 3-uniform triangle hypergraph T on E(G) and signed matrix M_T
        self.vertex_triples = []
        self.triangles = []
        self.matrix_rows = {f: {} for f in self.bundles}
        seen_triples = set()
        for t_id, (op_x, op_y, op_z) in enumerate(canon_orig_triples):
            sx = class_to_split_v[(op_x, op_y)]
            check(sx == class_to_split_v[(op_x, op_z)], "Turn corner classes lie in same split vertex")
            sy = class_to_split_v[(op_y, op_x)]
            check(sy == class_to_split_v[(op_y, op_z)], "Turn corner classes lie in same split vertex")
            sz = class_to_split_v[(op_z, op_x)]
            check(sz == class_to_split_v[(op_z, op_y)], "Turn corner classes lie in same split vertex")
            vs = sorted([sx, sy, sz], key=lambda w: v_idx[w])
            key = tuple(vs)
            check(key not in seen_triples, "At most one selected triangle per split triple")
            seen_triples.add(key)
            x, y, z = key
            f_xy = (x, y)
            f_yz = (y, z)
            f_xz = (x, z)
            self.vertex_triples.append(key)
            self.triangles.append((f_xy, f_yz, f_xz))
            # Simplicial boundary orientation (+1, +1, -1)
            self.matrix_rows[f_xy][t_id] = Fraction(1)
            self.matrix_rows[f_yz][t_id] = Fraction(1)
            self.matrix_rows[f_xz][t_id] = Fraction(-1)

        # Build planar-lifted spot graph H_tilde_z at every split vertex z
        # For each bundle f = (u, v) of multiplicity m, allocate m raw spots at u and m at v,
        # assigning each triangle T containing f to a valid spot index in 0..m-1 so every H_tilde_z
        # is simple and edge-bijective onto H_z.
        self.spots_at = {z: {} for z in self.vertices}
        self.spot_meta = {}
        spot_counter = 0
        for u, v in self.bundles:
            m = self.mult[(u, v)]
            u_spots = []
            v_spots = []
            for s_no in range(1, m + 1):
                su = spot_counter
                spot_counter += 1
                sv = spot_counter
                spot_counter += 1
                u_spots.append(su)
                v_spots.append(sv)
                # Unnamed local class identifiers: (patch_slot, local_class_id)
                self.spot_meta[su] = {"vertex": u, "partner_v": v, "serial": s_no, "true_mate": sv}
                self.spot_meta[sv] = {"vertex": v, "partner_v": u, "serial": s_no, "true_mate": su}
            self.spots_at[u][(u, v)] = u_spots
            self.spots_at[v][(v, u)] = v_spots

        self.U = spot_counter
        # Build explicit circular port rings and marked good 3-patch turns (spot-to-spot)
        # Each good 3-patch triangle T = (x, y, z) chooses one coherent mating copy per side:
        # s_xy <-> s_yx, s_yz <-> s_zy, s_zx <-> s_xz, linked by 3 directed marked turns:
        #   at y: port on s_yx -> port on s_yz
        #   at z: port on s_zy -> port on s_zx
        #   at x: port on s_xz -> port on s_xy
        self.raw_edges_at = {z: [] for z in self.vertices}
        self.port_count = {s: 0 for s in range(self.U)}
        self.marked_turns = {}  # (spot, out_port) -> (next_spot, in_port)
        self.true_port_mate = {}  # (spot, port) -> (mate_spot, mate_port)

        usage_cursor = {f: 0 for f in self.bundles}
        for t_id, (x, y, z) in enumerate(self.vertex_triples):
            op_triple = canon_orig_triples[t_id]
            f_xy, f_yz, f_xz = (x, y), (y, z), (x, z)
            op_xy = tuple(sorted((x[0], y[0]), key=lambda p: p_idx[p]))
            op_yz = tuple(sorted((y[0], z[0]), key=lambda p: p_idx[p]))
            op_xz = tuple(sorted((x[0], z[0]), key=lambda p: p_idx[p]))

            if (op_triple, op_xy) in overrides:
                i_xy = overrides[(op_triple, op_xy)]
            else:
                i_xy = usage_cursor[f_xy] % self.mult[f_xy]
                usage_cursor[f_xy] += 1

            if (op_triple, op_yz) in overrides:
                i_yz = overrides[(op_triple, op_yz)]
            else:
                i_yz = usage_cursor[f_yz] % self.mult[f_yz]
                usage_cursor[f_yz] += 1

            if (op_triple, op_xz) in overrides:
                i_xz = overrides[(op_triple, op_xz)]
            else:
                i_xz = usage_cursor[f_xz] % self.mult[f_xz]
                usage_cursor[f_xz] += 1

            s_xy = self.spots_at[x][(x, y)][i_xy]
            s_yx = self.spots_at[y][(y, x)][i_xy]
            s_yz = self.spots_at[y][(y, z)][i_yz]
            s_zy = self.spots_at[z][(z, y)][i_yz]
            s_zx = self.spots_at[z][(z, x)][i_xz]
            s_xz = self.spots_at[x][(x, z)][i_xz]

            self.raw_edges_at[x].append((t_id, s_xy, s_xz))
            self.raw_edges_at[y].append((t_id, s_yx, s_yz))
            self.raw_edges_at[z].append((t_id, s_zy, s_zx))

            # Allocate ports with reversing circular offset:
            # on spot s and mate spot s', port p on s mates with port p on s' (reversing orientation
            # normalized by starting port + orientation sign as in patch-potentials Section 2).
            p_xy = self._alloc_pair_port(s_xy, s_yx)
            p_yz = self._alloc_pair_port(s_yz, s_zy)
            p_zx = self._alloc_pair_port(s_zx, s_xz)

            self.marked_turns[(s_yx, p_xy)] = (s_yz, p_yz)
            self.marked_turns[(s_zy, p_yz)] = (s_zx, p_zx)
            self.marked_turns[(s_xz, p_zx)] = (s_xy, p_xy)

        # Rigorously certify simple planarity of EVERY raw spot graph H_tilde_z!
        for z in self.vertices:
            z_spots = [sp for sp_list in self.spots_at[z].values() for sp in sp_list]
            z_edges = [(s1, s2) for _, s1, s2 in self.raw_edges_at[z]]
            explicit_rot = None
            if z[0] in rot_specs:
                partner_spot_lookup = {}
                for (_, w_sv), sp_list in self.spots_at[z].items():
                    for copy_i, sp in enumerate(sp_list):
                        partner_spot_lookup[(w_sv[0], copy_i)] = sp
                spec_z = rot_specs[z[0]]
                if all(k in partner_spot_lookup for k in spec_z):
                    explicit_rot = {
                        partner_spot_lookup[k]: [partner_spot_lookup[nk] for nk in nbr_keys]
                        for k, nbr_keys in spec_z.items()
                    }
            verify_series_parallel_or_rotation_planar(z_spots, z_edges, explicit_rot)

        rk = rank_over_q(list(self.matrix_rows.values()))
        self.co_rank = len(self.bundles) - rk
        num_g_comps = len(connected_components(self.vertices, g_adj))
        check(self.W - num_g_comps <= self.co_rank and self.W <= 2 * self.co_rank,
              "Coboundary annihilation W - C <= e - rank_Q(M_T) and W <= 2(W - C) must hold")
        self.b = self.co_rank + extra_bad
        self.g = (self.U + 1) // 2 + extra_genus

    def _alloc_pair_port(self, s1, s2):
        check(self.port_count[s1] == self.port_count[s2], "Coherent bundle spots have equal port counts")
        p_idx = self.port_count[s1]
        self.port_count[s1] += 1
        self.port_count[s2] += 1
        self.true_port_mate[(s1, p_idx)] = (s2, p_idx)
        self.true_port_mate[(s2, p_idx)] = (s1, p_idx)
        return p_idx

    def unnamed_chart_and_decode(self, seed_bundles):
        """Export ONLY unnamed local class partitions, spot serials, port counts,
        marked turns, and the unnamed endpoint-class pairings of `seed_bundles`
        (shuffling all vertex and class labels randomly so zero vertex names or
        order bits leak!), then run the unchanged port-implication decoder and
        verify 100% recovery of all external spot pairings.
        """
        rng = random.Random(20261211)
        # Assign opaque local class IDs 0..(2e - 1) in shuffled order
        raw_classes = []
        for u, v in self.bundles:
            raw_classes.append((u, v, tuple(self.spots_at[u][(u, v)])))
            raw_classes.append((v, u, tuple(self.spots_at[v][(v, u)])))
        rng.shuffle(raw_classes)

        spot_to_cid = {}
        cid_spots_by_serial = {}
        endpoint_to_cid = {}
        for cid, (u, v, spots_tuple) in enumerate(raw_classes):
            endpoint_to_cid[(u, v)] = cid
            by_ser = {}
            for sp in spots_tuple:
                ser = self.spot_meta[sp]["serial"]
                spot_to_cid[sp] = cid
                by_ser[ser] = sp
            cid_spots_by_serial[cid] = by_ser

        # Initial seed registrations: ONLY unordered pairs of opaque class IDs!
        unnamed_seed_pairs = []
        for u, v in seed_bundles:
            unnamed_seed_pairs.append((endpoint_to_cid[(u, v)], endpoint_to_cid[(v, u)]))
        rng.shuffle(unnamed_seed_pairs)

        # Decoder state: known spot mates {spot: mate_spot}
        mate = {}

        def register_class_pair(cid1, cid2):
            smap1 = cid_spots_by_serial[cid1]
            smap2 = cid_spots_by_serial[cid2]
            check(set(smap1.keys()) == set(smap2.keys()), "Mated classes must have equal multiplicity")
            newly_added = False
            for ser, sp1 in smap1.items():
                sp2 = smap2[ser]
                if sp1 in mate:
                    check(mate[sp1] == sp2 and mate[sp2] == sp1, "Inconsistent spot registration")
                else:
                    mate[sp1] = sp2
                    mate[sp2] = sp1
                    newly_added = True
            return newly_added

        for cid1, cid2 in unnamed_seed_pairs:
            register_class_pair(cid1, cid2)

        # Unchanged port-implication scan on marked 3-patch turns:
        # Whenever a spot s1 is mated to s1' and (s1', p1) has a marked turn to (s2, p2)
        # where s2 is ALSO mated to s2', following the next marked turn from (s2', p2)
        # to (s3, p3) and looking backwards along the marked turn into (s1, p1) from (s3', p3)
        # identifies the exact mating spots s3 <-> s3', registering their entire bundle class!
        reverse_marked_turns = {dst: src for src, dst in self.marked_turns.items()}
        progress = True
        while progress:
            progress = False
            for (s1_p, p1), (s2, p2) in self.marked_turns.items():
                if s1_p in mate and s2 in mate:
                    s1 = mate[s1_p]
                    s2_p = mate[s2]
                    if (s2_p, p2) in self.marked_turns and (s1, p1) in reverse_marked_turns:
                        s3, p3 = self.marked_turns[(s2_p, p2)]
                        s3_p, p3_p = reverse_marked_turns[(s1, p1)]
                        check(p3 == p3_p, "Coherent port index mismatch on closing turn")
                        c3 = spot_to_cid[s3]
                        c3_p = spot_to_cid[s3_p]
                        if register_class_pair(c3, c3_p):
                            progress = True

        # Verify 100% recovery of all U spot pairings
        check(len(mate) == self.U, f"Unnamed decoder recovered {len(mate)} / {self.U} spots")
        for sp in range(self.U):
            check(mate[sp] == self.spot_meta[sp]["true_mate"], f"Wrong decoded mate at spot {sp}")


def peel_degree_one_bundles(complex_obj):
    """Execute Lemma 1(2) iterated degree-1 bundle peeling and verify every
    step-by-step invariant (co-rank invariance, subset-rank, U^bullet, L^bullet,
    K_quot, minimum degree >= 2).
    """
    active_edges = set(complex_obj.bundles)
    active_tids = set(range(len(complex_obj.triangles)))

    def current_rank(edges_sub, tids_sub):
        rows = []
        for f in edges_sub:
            rows.append({t: v for t, v in complex_obj.matrix_rows[f].items() if t in tids_sub})
        return rank_over_q(rows)

    init_corank = len(active_edges) - current_rank(active_edges, active_tids)
    check(init_corank == complex_obj.co_rank and init_corank <= complex_obj.b,
          "Initial co-rank must be <= b")

    peeled = []
    while True:
        # Compute current triangle degrees
        inc = {f: [] for f in active_edges}
        for tid in sorted(active_tids):
            for f in complex_obj.triangles[tid]:
                if f in inc:
                    inc[f].append(tid)
        deg1 = [f for f in sorted(active_edges) if len(inc[f]) == 1]
        if not deg1:
            break
        f_i = deg1[0]
        t_fi = inc[f_i][0]
        active_edges.remove(f_i)
        active_tids.remove(t_fi)
        peeled.append((f_i, t_fi))
        # Verify Lemma 1(2a) exact co-rank invariance at every single step!
        step_corank = len(active_edges) - current_rank(active_edges, active_tids)
        check(step_corank == init_corank,
              f"Co-rank changed at step {len(peeled)}: {step_corank} != {init_corank}")

    p_steps = len(peeled)
    inc_final = {f: [] for f in active_edges}
    for tid in sorted(active_tids):
        for f in complex_obj.triangles[tid]:
            check(f in inc_final, "Surviving triangle cannot contain peeled bundle")
            inc_final[f].append(tid)

    e0_set = sorted([f for f in active_edges if len(inc_final[f]) == 0])
    eb_set = sorted([f for f in active_edges if len(inc_final[f]) >= 2])
    check(len(e0_set) + len(eb_set) == len(active_edges), "No degree-1 bundle may remain")

    e0 = len(e0_set)
    eb = len(eb_set)
    b = complex_obj.b
    check(e0 <= b, f"e^bullet_0 = {e0} exceeded b = {b}")

    # Build quotient core H^bullet and raw core H_tilde^bullet
    h_quot_verts = {z: [] for z in complex_obj.vertices}
    h_quot_adj = {z: {} for z in complex_obj.vertices}
    for u, v in eb_set:
        h_quot_verts[u].append((u, v))
        h_quot_verts[v].append((v, u))
        h_quot_adj[u][(u, v)] = set()
        h_quot_adj[v][(v, u)] = set()

    for tid in sorted(active_tids):
        x, y, z = complex_obj.vertex_triples[tid]
        h_quot_adj[x][(x, y)].add((x, z))
        h_quot_adj[x][(x, z)].add((x, y))
        h_quot_adj[y][(y, x)].add((y, z))
        h_quot_adj[y][(y, z)].add((y, x))
        h_quot_adj[z][(z, x)].add((z, y))
        h_quot_adj[z][(z, y)].add((z, x))

    # Verify degree identity deg_{H^bullet_u}(c(u,v)) == deg_{H^bullet_v}(c(v,u)) == deg_{T^bullet}(f) >= 2
    for f in eb_set:
        u, v = f
        dt = len(inc_final[f])
        du = len(h_quot_adj[u][(u, v)])
        dv = len(h_quot_adj[v][(v, u)])
        check(du == dt and dv == dt and dt >= 2,
              f"Core degree mismatch on {f}: du={du}, dv={dv}, dt={dt}")

    # Count U^bullet, L^bullet, K_quot
    u_bullet = sum(2 * complex_obj.mult[f] for f in eb_set)
    l_bullet = 3 * len(active_tids)
    quot_edges_total = sum(
        sum(len(nbrs) for nbrs in h_quot_adj[z].values()) // 2
        for z in complex_obj.vertices
    )
    check(quot_edges_total == l_bullet, f"|E(H^bullet)|={quot_edges_total} != 3|T^bullet|={l_bullet}")
    check(u_bullet <= 2 * complex_obj.g - 2 * p_steps - 2 * e0,
          f"U^bullet={u_bullet} exceeded 2g - 2p - 2e0")
    check(l_bullet >= 3 * (eb - (b - e0)),
          f"L^bullet={l_bullet} < 3(e^bullet - (b - e0))")

    quot_comps = []
    for z in complex_obj.vertices:
        for comp in connected_components(h_quot_verts[z], h_quot_adj[z]):
            quot_comps.append((z, comp))
    k_quot = len(quot_comps)
    check(k_quot <= complex_obj.W + p_steps - 2 * e0,
          f"K_quot={k_quot} exceeded W + p - 2e0 = {complex_obj.W + p_steps - 2 * e0}")
    check(k_quot <= 2 * b + p_steps - 2 * e0,
          f"K_quot={k_quot} exceeded 2b + p - 2e0")

    # Verify homological subset-rank across ALL subsets S <= E^bullet (if eb <= 11)
    # and across E^bullet_{=2}, E^bullet_{>=3}, and 80 random subsets otherwise.
    eb_eq2 = [f for f in eb_set if len(inc_final[f]) == 2]
    eb_ge3 = [f for f in eb_set if len(inc_final[f]) >= 3]
    subsets_to_test = [eb_set, eb_eq2, eb_ge3]
    if eb <= 11:
        for r_sz in range(eb + 1):
            for sub in combinations(eb_set, r_sz):
                subsets_to_test.append(list(sub))
    else:
        rng = random.Random(42 + eb)
        for _ in range(80):
            k_sz = rng.randint(0, eb)
            subsets_to_test.append(rng.sample(eb_set, k_sz))

    for sub in subsets_to_test:
        sub_set = set(sub)
        rk_sub = current_rank(sub, active_tids)
        touching = sum(
            1 for tid in active_tids
            if any(f in sub_set for f in complex_obj.triangles[tid])
        )
        lb = len(sub) - (b - e0)
        check(touching >= rk_sub and rk_sub >= lb,
              f"Subset-rank failed: touching={touching}, rk={rk_sub}, lb={lb}")

    return {
        "p": p_steps,
        "peeled": peeled,
        "e0_set": e0_set,
        "eb_set": eb_set,
        "eb_eq2": eb_eq2,
        "eb_ge3": eb_ge3,
        "active_tids": sorted(active_tids),
        "inc_final": inc_final,
        "u_bullet": u_bullet,
        "l_bullet": l_bullet,
        "k_quot": k_quot,
        "h_quot_verts": h_quot_verts,
        "h_quot_adj": h_quot_adj,
        "quot_comps": quot_comps,
    }


def core_seeds_for_order(core_info, complex_obj, perm):
    """Build Z(pi) = E^bullet_0 |_| Z^bullet(pi) as in Lemma 1(2c)."""
    pos = {v: i for i, v in enumerate(perm)}
    z_bullet = set()
    for z in complex_obj.vertices:
        earlier_classes = [c for c in core_info["h_quot_verts"][z] if pos[c[1]] < pos[z]]
        earlier_set = set(earlier_classes)
        sub_adj = {
            c: [w for w in core_info["h_quot_adj"][z][c] if w in earlier_set]
            for c in earlier_classes
        }
        for comp in connected_components(earlier_classes, sub_adj):
            u, v = comp[0]
            f = (u, v) if complex_obj.v_idx[u] < complex_obj.v_idx[v] else (v, u)
            z_bullet.add(f)
    z_total = set(core_info["e0_set"]) | z_bullet
    check(len(z_total) == len(core_info["e0_set"]) + len(z_bullet), "Disjoint union E^bullet_0 |_| Z^bullet")
    return z_total, z_bullet


def build_test_complexes():
    """Construct diverse multi-patch bundle complexes testing duplicate spots,
    disconnected raw lifts, bridge-creating degree-1 peels (K_quot > W - 2e0),
    nonzero e^bullet_0, and mixed degree-2 / degree->=3 cores.
    """
    complexes = []

    # Complex 1: Octahedral core (6 vertices, 12 edges, 8 triangles, all core degrees = 2)
    # PLUS 4 pendant degree-1 triangle ears (one bridging two triangles at vertex 0!) + 1 degree-0 bundle
    verts1 = list(range(9))
    oct_tris = [
        (0, 2, 4), (0, 4, 3), (0, 3, 5), (0, 5, 2),
        (1, 2, 4), (1, 4, 3), (1, 3, 5), (1, 5, 2),
    ]
    ear_tris = [
        (0, 2, 6),  # degree-1 bundles (0,6),(2,6)
        (2, 6, 7),  # chained 2-step degree-1 peel!
        (1, 3, 7),
    ]
    all_tris1 = oct_tris + ear_tris
    mults1 = {}
    for x, y, z in all_tris1:
        for u, v in ((x, y), (y, z), (x, z)):
            f = (min(u, v), max(u, v))
            mults1[f] = 1
    # Duplicate spots on two core edges to create disconnected raw lifts / duplicate roots
    mults1[(0, 2)] = 2
    mults1[(1, 4)] = 3
    # Add an explicit degree-0 bundle (7, 8) (contributes to E^bullet_0!)
    mults1[(7, 8)] = 1
    complexes.append(PatchedBundleComplex(verts1, mults1, all_tris1, extra_bad=1))

    # Complex 2: Mixed V_{=2} and V_{>=3} core (Waleicki 2-wheel + hub cone on B={0..4}, A={5,6}, h0=7)
    # PLUS two K_4-cone wings at patch 8 ({8}*{0,1,2} and {8}*{3,4,7}) bridged into ONE split vertex at step 0
    # by triangles (8, 0, 9) and (8, 3, 9), so peeling (9, 0) and (8, 9) splits H^bullet_8 into 2 core components!
    cycs_q2 = [[4, 0, 1, 3, 2], [4, 1, 2, 0, 3]]
    tris2 = []
    mults2 = {}
    for s, cyc in enumerate(cycs_q2):
        a_s = 5 + s
        for i in range(5):
            u, v = cyc[i], cyc[(i + 1) % 5]
            tris2.append((a_s, u, v))
            tris2.append((7, u, v))
    tris2.extend([
        (8, 0, 1), (8, 1, 2), (8, 0, 2),
        (8, 3, 4), (8, 4, 7), (8, 3, 7),
        (8, 0, 9), (8, 3, 9),
    ])
    for x, y, z in tris2:
        for u, v in ((x, y), (y, z), (x, z)):
            f = (min(u, v), max(u, v))
            mults2[f] = 2 if 7 in f else 1
    mults2[(5, 6)] = 1  # degree-0 bundle in E^bullet_0
    complexes.append(PatchedBundleComplex(list(range(10)), mults2, tris2, extra_bad=0))

    # Complex 3: Suspension {0, 11} * A_5 over the 4-regular planar 5-antiprism A_5 (patches 1..10),
    # plus a peelable degree-1 ear (0, 1, 12) placed on duplicate spot 1 of bundle (0, 1) while all four
    # A_5-triangles on (0, 1) use spot 0:
    # - Core raw lifts at z = (0, 0) and z = (11, 0) are genuine 4-regular simple planar A_5 Case-B blocks
    #   (with an isolated duplicate spot at z = (0, 0) exercising spanning-tree duplicate-root chaining),
    # - Core raw lifts at patches 1..10 are simple planar K_{2, 4} subgraphs.
    a5_edges = []
    a5_base_rot = {}
    for i in range(5):
        u_top = 1 + i
        u_nxt = 1 + ((i + 1) % 5)
        u_prv = 1 + ((i - 1) % 5)
        v_bot = 6 + i
        v_prv = 6 + ((i - 1) % 5)
        v_nxt = 6 + ((i + 1) % 5)
        a5_edges.extend([(u_top, u_nxt), (v_bot, v_nxt), (u_top, v_bot), (u_top, v_prv)])
        a5_base_rot[(u_top, 0)] = [(v_bot, 0), (u_nxt, 0), (u_prv, 0), (v_prv, 0)]
        a5_base_rot[(v_bot, 0)] = [(v_nxt, 0), (u_nxt, 0), (u_top, 0), (v_prv, 0)]
    tris3 = []
    overrides3 = {}
    for u, v in a5_edges:
        tris3.append((0, u, v))
        tris3.append((11, u, v))
        if 1 in (u, v):
            t_canon = tuple(sorted((0, u, v)))
            overrides3[(t_canon, (0, 1))] = 0
    tris3.append((0, 1, 12))  # peelable ear (p = 1, leaves (1, 12) or (0, 12) in E^bullet_0)
    overrides3[((0, 1, 12), (0, 1))] = 1
    rot_patch0 = dict(a5_base_rot)
    rot_patch0[(1, 1)] = [(12, 0)]
    rot_patch0[(12, 0)] = [(1, 1)]
    mults3 = {}
    for x, y, z in tris3:
        for u, v in ((x, y), (y, z), (x, z)):
            mults3[(min(u, v), max(u, v))] = 1
    mults3[(0, 1)] = 2
    complexes.append(
        PatchedBundleComplex(
            list(range(13)),
            mults3,
            tris3,
            extra_bad=0,
            spot_index_overrides=overrides3,
            patch_planar_rotations={0: rot_patch0, 11: dict(a5_base_rot)},
        )
    )

    return complexes


def verify_polar_pg2_collapse(p_proj=7):
    """Verify collapse of vertex-order 2/7 barriers under Lemma 1 degree-1 peeling:
    1. On the r-sheet Waleicki double-fan complex F_r (r = 4: 6r^2 = 96 pure degree-1
       bundles, 96 triangles), a uniformly random sweep has expected seed count >= 2 r^2
       (= (2/7) g - O(r)), whereas Lemma 1 peels 100% of all 96 pure bundles and all 96
       triangles at 0 seed cost, producing a seed set of size 4r = 16 <= b.
    2. On the polar PG(2, F_7) (W = 57) coupled double-fan complex, Lemma 1 peels all
       initial degree-1 pure bundles at 0 seed cost.
    """
    # Part 1: Exact r-sheet Waleicki double-fan complex F_r (r = 4)
    r_fan = 4
    hub = 0
    p_verts = [1 + i for i in range(2 * r_fan)]
    q_verts = [1 + 2 * r_fan + i for i in range(2 * r_fan)]
    q_paths = waleicki_ham_paths_even(2 * r_fan)
    fan_tris = []
    for s in range(r_fan):
        p1, p2 = p_verts[2 * s], p_verts[2 * s + 1]
        qp = [q_verts[idx] for idx in q_paths[s]]
        fan_tris.append((hub, p1, p2))
        for i in range(len(qp) - 1):
            fan_tris.append((hub, qp[i], qp[i + 1]))
        for qv in qp:
            fan_tris.append((hub, p1, qv))
            fan_tris.append((hub, p2, qv))
    check(len(fan_tris) == 6 * r_fan * r_fan, "F_r triangle count == 6 r^2")
    fan_mults = {}
    for x, y, z in fan_tris:
        for u, v in ((x, y), (y, z), (x, z)):
            f = (min(u, v), max(u, v))
            fan_mults[f] = 1
    for qv in q_verts:
        fan_mults[(hub, qv)] = r_fan  # qv appears in all r_fan double-fan sheets at hub

    # Explicitly verify planar rotation on every sheet of F_r at hub
    for s in range(r_fan):
        p1, p2 = p_verts[2 * s], p_verts[2 * s + 1]
        qp = [q_verts[idx] for idx in q_paths[s]]
        sh_e = [(p1, p2)] + [(qp[i], qp[i + 1]) for i in range(len(qp) - 1)]
        for qv in qp:
            sh_e.extend([(p1, qv), (p2, qv)])
        verify_planar_rotation_system([p1, p2] + qp, sh_e, double_fan_rotation((p1, p2), qp, sh_e))

    # At every v in P |_| Q, H_v is a star centered at c(v, hub), so under uniform random pi,
    # whenever max(pi(u), pi(v)) < pi(hub) (prob 1/3 for each of the 6 r^2 pure bundles {u, v}),
    # {u, v} is an isolated active vertex at the later of (u, v) and MUST be seeded!
    pure_bundles = [f for f in fan_mults if hub not in f]
    check(len(pure_bundles) == 6 * r_fan * r_fan, "F_r pure bundle count == 6 r^2")
    expected_unpeeled_pure_seeds = Fraction(len(pure_bundles), 3)  # = 2 r^2 = 32
    # Peel F_r via Lemma 1: ALL 6 r^2 pure bundles and ALL 6 r^2 triangles must peel to 0!
    act_e_fan = set(fan_mults.keys())
    act_t_fan = {tuple(sorted(t)) for t in fan_tris}
    while True:
        inc_f = {f: [] for f in act_e_fan}
        for t in sorted(act_t_fan):
            x, y, z = t
            for f in ((x, y), (y, z), (x, z)):
                inc_f[f].append(t)
        d1_f = [f for f in sorted(act_e_fan) if len(inc_f[f]) == 1]
        if not d1_f:
            break
        f0 = d1_f[0]
        act_e_fan.remove(f0)
        act_t_fan.remove(inc_f[f0][0])
    check(len(act_t_fan) == 0 and len(act_e_fan) == 4 * r_fan,
          "Lemma 1 must peel 100% of pure bundles and triangles on F_r, leaving only 4r hub spokes")
    check(len(act_e_fan) < expected_unpeeled_pure_seeds,
          "Peeled F_r seed count 4r must be strictly below unpeeled vertex-sweep pure seed expectation 2 r^2")

    # Part 2: Polar PG(2, F_7) (W = 57) projective-plane double-fan complex
    pts = []
    for a in range(p_proj):
        for b_c in range(p_proj):
            for c in range(p_proj):
                if (a, b_c, c) == (0, 0, 0):
                    continue
                first = a if a != 0 else (b_c if b_c != 0 else c)
                if first == 1:
                    pts.append((a, b_c, c))
    w_pts = len(pts)
    check(w_pts == p_proj * p_proj + p_proj + 1, "PG(2, F_p) point count")

    tris = set()
    for u_i, u in enumerate(pts):
        nbrs = [v_i for v_i, v in enumerate(pts)
                if v_i != u_i and (u[0] * v[0] + u[1] * v[1] + u[2] * v[2]) % p_proj == 0]
        check(len(nbrs) >= p_proj, "Polarity line size >= p")
        p1, p2 = nbrs[0], nbrs[1]
        eq = nbrs[2:p_proj]
        for q in eq:
            tris.add(tuple(sorted((u_i, p1, q))))
            tris.add(tuple(sorted((u_i, p2, q))))
        for j in range(len(eq) - 1):
            tris.add(tuple(sorted((u_i, eq[j], eq[j + 1]))))

    edges = set()
    edge_deg = {}
    for x, y, z in tris:
        for f in ((x, y), (y, z), (x, z)):
            edges.add(f)
            edge_deg[f] = edge_deg.get(f, 0) + 1

    deg1_initial = sum(1 for d in edge_deg.values() if d == 1)
    check(deg1_initial > len(edges) // 3, "PG(2, F_7) complex must have many degree-1 bundles")

    act_e = set(edges)
    act_t = set(tris)
    peeled_cnt = 0
    while True:
        inc = {f: [] for f in act_e}
        for t in sorted(act_t):
            x, y, z = t
            for f in ((x, y), (y, z), (x, z)):
                if f in inc:
                    inc[f].append(t)
        d1 = [f for f in sorted(act_e) if len(inc[f]) == 1]
        if not d1:
            break
        f0 = d1[0]
        act_e.remove(f0)
        act_t.remove(inc[f0][0])
        peeled_cnt += 1
    check(peeled_cnt >= deg1_initial, "All initial degree-1 bundles must peel at 0 seed cost")
    for f in act_e:
        rem_d = sum(1 for t in act_t if f in ((t[0], t[1]), (t[1], t[2]), (t[0], t[2])))
        check(rem_d == 0 or rem_d >= 2, "Post-peeling PG(2, F_7) core has no degree-1 bundles")


def verify_section1_order_free_decoding_and_peeling():
    complexes = build_test_complexes()
    gamma_upper_rat = Fraction(2584, 9047)  # > gamma_inf, < 2/7

    for idx, comp in enumerate(complexes):
        core = peel_degree_one_bundles(comp)
        check(core["p"] >= 0, "Peeling step count nonnegative")
        if idx < 2:
            check(core["p"] >= 2 and len(core["e0_set"]) >= 1,
                  "Test complexes 1 and 2 must exercise p >= 2 and e^bullet_0 >= 1")

        # Test 2-bootstrap closure and unnamed port-implication round-trip decoding
        # across sampled permutations (and find best pi*)
        rng = random.Random(100 + idx)
        best_z = None
        for trial in range(40):
            perm = list(comp.vertices)
            rng.shuffle(perm)
            z_tot, _ = core_seeds_for_order(core, comp, perm)
            closed = closure_2bootstrap(comp.bundles, comp.triangles, z_tot)
            check(closed == set(comp.bundles), f"Cl_T(Z(pi)) != E(G) on complex {idx}")
            if best_z is None or len(z_tot) < len(best_z):
                best_z = z_tot

        # Run actual unnamed port-implication round-trip decoder on best_z!
        comp.unnamed_chart_and_decode(best_z)
        bound_floor = int(gamma_upper_rat * comp.g + (1 - gamma_upper_rat) * comp.b)
        check(len(best_z) <= bound_floor,
              f"Complex {idx}: |Z(pi*)|={len(best_z)} > floor={bound_floor}")

    verify_polar_pg2_collapse(7)
    return complexes


# ---------------------------------------------------------------------------
# Section 2: Lemma 2, Propositions 1-2, and Theorem 2 (Core Quotient Bounds)
# ---------------------------------------------------------------------------


def build_ear_order(vertices, adj):
    """Construct the exact ear-decomposition rooted order prec^ear_C of Proposition 1
    on a connected simple graph C of minimum degree >= 2.
    """
    vset = list(vertices)
    check(len(vset) >= 3, "Min-degree >= 2 simple connected graph needs >= 3 vertices")
    for u in vset:
        check(len(adj[u]) >= 2, f"Vertex {u} has degree < 2")

    v_eq2 = [u for u in vset if len(adj[u]) == 2]
    v_ge3 = [u for u in vset if len(adj[u]) >= 3]
    v_eq2_set = set(v_eq2)
    v_ge3_set = set(v_ge3)

    # Pure cycle case: V_{>=3}(C) == empty
    if not v_ge3:
        order = [vset[0]]
        prev = None
        cur = vset[0]
        while len(order) < len(vset):
            nxt = [w for w in sorted(adj[cur]) if w != prev][0]
            prev, cur = cur, nxt
            order.append(cur)
        return order

    # Decompose C[V_{=2}] into maximal induced paths P_1, ..., P_M
    sub_eq2 = {u: [w for w in adj[u] if w in v_eq2_set] for u in v_eq2}
    eq2_comps = connected_components(v_eq2, sub_eq2)
    paths = []
    for comp in eq2_comps:
        if len(comp) == 1:
            u = comp[0]
            b_nbrs = [w for w in adj[u] if w in v_ge3_set]
            check(len(b_nbrs) == 2, "Single V_{=2} path must have 2 neighbours in V_{>=3}")
            paths.append(([u], b_nbrs[0], b_nbrs[1]))
        else:
            ends = [u for u in comp if len(sub_eq2[u]) == 1]
            check(len(ends) == 2, "Component of C[V_{=2}] cannot be a cycle when V_{>=3} != empty")
            seq = [ends[0]]
            prev = None
            cur = ends[0]
            while cur != ends[1]:
                nxt = [w for w in sub_eq2[cur] if w != prev][0]
                prev, cur = cur, nxt
                seq.append(cur)
            check(len(seq) == len(comp), "Maximal V_{=2} path traversal length")
            s1 = [w for w in adj[ends[0]] if w in v_ge3_set][0]
            s2 = [w for w in adj[ends[1]] if w in v_ge3_set][0]
            paths.append((seq, s1, s2))

    # Connected components K_1, ..., K_q of C[V_{>=3}]
    sub_ge3 = {u: [w for w in adj[u] if w in v_ge3_set] for u in v_ge3}
    k_comps = connected_components(v_ge3, sub_ge3)
    v_to_kid = {}
    for kid, kc in enumerate(k_comps):
        for u in kc:
            v_to_kid[u] = kid

    def bfs_within_k(start_u, kid):
        vis = {start_u}
        out = [start_u]
        q = deque([start_u])
        while q:
            u = q.popleft()
            for w in sorted(sub_ge3[u]):
                if w not in vis and v_to_kid[w] == kid:
                    vis.add(w)
                    out.append(w)
                    q.append(w)
        check(len(out) == len(k_comps[kid]), "BFS must cover K_j")
        return out

    placed_kids = {0}
    order = bfs_within_k(sorted(k_comps[0])[0], 0)
    placed_set = set(order)
    used_paths = set()

    while len(placed_kids) < len(k_comps):
        found = False
        for pid, (seq, s1, s2) in enumerate(paths):
            if pid in used_paths:
                continue
            if s1 in placed_set and v_to_kid[s2] not in placed_kids:
                used_paths.add(pid)
                order.extend(seq)
                placed_set.update(seq)
                nk = v_to_kid[s2]
                placed_kids.add(nk)
                k_ord = bfs_within_k(s2, nk)
                order.extend(k_ord)
                placed_set.update(k_ord)
                found = True
                break
            if s2 in placed_set and v_to_kid[s1] not in placed_kids:
                used_paths.add(pid)
                rev_seq = list(reversed(seq))
                order.extend(rev_seq)
                placed_set.update(rev_seq)
                nk = v_to_kid[s1]
                placed_kids.add(nk)
                k_ord = bfs_within_k(s1, nk)
                order.extend(k_ord)
                placed_set.update(k_ord)
                found = True
                break
        check(found, "Connectivity of C must supply a connecting V_{=2} path")

    # Place all remaining ear paths P_a (both boundary attachments already in placed_set)
    for pid, (seq, s1, s2) in enumerate(paths):
        if pid not in used_paths:
            check(s1 in placed_set and s2 in placed_set, "Ear attachments must lie in S_core")
            order.extend(seq)
            placed_set.update(seq)

    check(len(order) == len(vset) and len(placed_set) == len(vset), "Ear order must be a bijection")
    return order


def greedy_max_adjacency_order(vertices, adj, s0):
    """Greedy maximum-adjacency growth from nonempty S_0 <= V(Q)."""
    vset = set(vertices)
    placed = set(s0)
    check(len(placed) >= 1 and placed.issubset(vset), "S_0 must be nonempty subset of V(Q)")
    rem = sorted(vset - placed)
    order_x = []
    r_vals = {}
    while rem:
        best_u = None
        best_r = -1
        for u in rem:
            r_u = sum(1 for w in adj[u] if w in placed)
            if r_u > best_r:
                best_r = r_u
                best_u = u
        check(best_r >= 1, "Connected graph Q with nonempty S_0 must have R_Q >= 1 everywhere")
        order_x.append(best_u)
        r_vals[best_u] = best_r
        placed.add(best_u)
        rem.remove(best_u)
    return order_x, r_vals


def g_greedy_cert(s, d, r):
    return (d + s + 1 - 2 * r) * (1 if r <= s else 0) - (s + 1)


def verify_ear_and_greedy_on_component(vertices, adj):
    """Verify Proposition 1 (prec^ear_C) and Proposition 2 (prec^greedy_C) on C."""
    order_ear = build_ear_order(vertices, adj)
    seen = {order_ear[0]}
    n_r_ge2 = 0
    ear_cost = Fraction(1, 2)
    for u in order_ear[1:]:
        r_u = sum(1 for w in adj[u] if w in seen)
        check(r_u >= 1, "Ear order must be connected (R >= 1)")
        if r_u >= 2:
            n_r_ge2 += 1
        ear_cost += p_cost(r_u)
        seen.add(u)

    e_cross = sum(
        1 for u in vertices if len(adj[u]) == 2
        for w in adj[u] if len(adj[w]) >= 3
    )
    check(6 * n_r_ge2 >= e_cross + 6,
          f"Proposition 1 violated: N_{{R>=2}}={n_r_ge2}, |E_cross|={e_cross}")

    # Proposition 2 greedy max-neighbor order rooted in V_{>=3}(C) when nonempty
    v_ge3 = [u for u in sorted(vertices) if len(adj[u]) >= 3]
    root = v_ge3[0] if v_ge3 else sorted(vertices)[0]
    order_x, r_vals = greedy_max_adjacency_order(vertices, adj, [root])
    for s in range(1, 7):
        tot_gs = sum(g_greedy_cert(s, len(adj[u]), r_vals[u]) for u in order_x)
        check(tot_gs <= 0, f"Proposition 2(1) violated at s={s}: sum G_s = {tot_gs}")

    greedy_cost = Fraction(1, 2) + sum(p_cost(r_vals[u]) for u in order_x)
    greedy_ub = (
        Fraction(1, 2)
        + Fraction(1, 6) * (len(vertices) - 1)
        - Fraction(1, 30) * sum(1 for u in order_x if len(adj[u]) >= 3)
    )
    check(greedy_cost <= greedy_ub, f"Proposition 2 component bound failed: {greedy_cost} > {greedy_ub}")
    return ear_cost, greedy_cost


def verify_section2_degree_stratified_quotient_bounds(complexes):
    # 1. Verify rational certificate (2) of Proposition 2(2) for d in {2, 3}, 1 <= r <= 60 + tail
    for d in (2, 3):
        for r in range(1, 61):
            rhs = (
                Fraction(1, 6)
                - Fraction(d - 2, 30)
                + Fraction(1, 60) * g_greedy_cert(1, d, r)
                + Fraction(1, 60) * g_greedy_cert(2, d, r)
            )
            check(p_cost(r) <= rhs, f"Certificate (2) failed at d={d}, r={r}: {p_cost(r)} > {rhs}")
        # Constant tail for all r >= 3: G_1 + G_2 == -5, rhs == (9 - 2d)/60 >= 1/20 == p(3) >= p(r)
        rhs_tail = Fraction(9 - 2 * d, 60)
        check(rhs_tail == Fraction(1, 6) - Fraction(d - 2, 30) - Fraction(5, 60) and rhs_tail >= p_cost(3),
              f"Tail certificate failed at d={d}")

    # 2. Verify Theorem 2 convex combination weights (24/29, 5/29)
    w_ear = Fraction(24, 29)
    w_grd = Fraction(5, 29)
    check(w_ear + w_grd == 1, "Theorem 2 weights must sum to 1")
    check(Fraction(1, 3) - w_ear * Fraction(1, 72) == Fraction(28, 87), "E^bullet_{=2} coeff")
    check(Fraction(1, 3) - w_grd * Fraction(1, 15) == Fraction(28, 87), "E^bullet_{>=3} coeff")
    check(w_ear * Fraction(1, 4) + w_grd * Fraction(11, 30) == Fraction(47, 174), "K_quot coeff")
    check(w_ear * Fraction(1, 24) == Fraction(1, 29), "(b - e^bullet_0) coeff")

    # 3. Verify Lemma 2, Proposition 1, Proposition 2, and Theorem 2 on all test complexes
    for comp in complexes:
        core = peel_degree_one_bundles(comp)
        eb_eq2_set = set(core["eb_eq2"])
        tau = {1: 0, 2: 0, 3: 0}
        for tid in core["active_tids"]:
            c2 = sum(1 for f in comp.triangles[tid] if f in eb_eq2_set)
            if c2 >= 1:
                tau[c2] += 1
        check(tau[1] + 2 * tau[2] + 3 * tau[3] == 2 * len(eb_eq2_set),
              "Incidence identity tau_1 + 2 tau_2 + 3 tau_3 == 2|E^bullet_{=2}|")

        e_cross_total = 0
        ear_sum = Fraction(0)
        grd_sum = Fraction(0)
        for z, c_verts in core["quot_comps"]:
            c_set = set(c_verts)
            c_adj = {u: [w for w in core["h_quot_adj"][z][u] if w in c_set] for u in c_verts}
            e_cross_total += sum(
                1 for u in c_verts if len(c_adj[u]) == 2
                for w in c_adj[u] if len(c_adj[w]) >= 3
            )
            ec, gc = verify_ear_and_greedy_on_component(c_verts, c_adj)
            ear_sum += ec
            grd_sum += gc

        check(e_cross_total == 2 * tau[1] + 2 * tau[2],
              f"|E_cross|={e_cross_total} != 2*tau_1 + 2*tau_2 = {2*tau[1] + 2*tau[2]}")
        check(e_cross_total >= len(eb_eq2_set) - 3 * (comp.b - len(core["e0_set"])),
              "Lemma 2 cross-degree edge lower bound failed")

        eb = len(core["eb_set"])
        kq = core["k_quot"]
        b_rem = comp.b - len(core["e0_set"])
        prop1_ub = Fraction(1, 3) * eb + Fraction(1, 4) * kq - Fraction(1, 72) * len(eb_eq2_set) + Fraction(1, 24) * b_rem
        prop2_ub = Fraction(1, 3) * eb + Fraction(11, 30) * kq - Fraction(1, 15) * len(core["eb_ge3"])
        thm2_ub = Fraction(28, 87) * eb + Fraction(47, 174) * kq + Fraction(1, 29) * b_rem
        check(ear_sum <= prop1_ub, f"Proposition 1 global bound failed: {ear_sum} > {prop1_ub}")
        check(grd_sum <= prop2_ub, f"Proposition 2 global bound failed: {grd_sum} > {prop2_ub}")
        check(min(ear_sum, grd_sum) <= thm2_ub, "Theorem 2 pure quotient bound failed")

    # 4. Deterministic + randomized stress suite of 220 connected min-degree >= 2 simple graphs
    # Pure cycles C_3 .. C_10 (exact equality N_{R>=2} == 1)
    for k_cyc in range(3, 11):
        vs = list(range(k_cyc))
        adj = {i: [(i - 1) % k_cyc, (i + 1) % k_cyc] for i in vs}
        verify_ear_and_greedy_on_component(vs, adj)

    # Equality witness for q = 1, q_tree = 1: K_2 tree in V_{>=3} (vertices 0, 1 joined by an edge)
    # plus 2 subdivided paths of length 2 from 0 to 1: 0-2-3-1 and 0-4-5-1?
    # Wait: in 0-1 + 0-2-1 + 0-3-1 (K_4 minus one edge), deg(0)=deg(1)=3, deg(2)=deg(3)=2,
    # q_tree=1 (K_2={0,1}), |E_cross|=4? No, deg_C(0)=deg_C(1)=3 and deg_{K_1}=1 gives |E_cross|=4
    # (Wait: |V(K_1)|+2 = 4!). With K_1 = {0} (1 vertex of degree 3? Need simple graph: 0 joined to
    # three V_{=2} paths connecting to another tree component K_2 = {1}: theta graph 0-2-1, 0-3-1, 0-4-1
    # has q_tree=2, |E_cross|=6, N_{R>=2}=2 == 6/6 + 1 = 2 — EXACT EQUALITY in Proposition 1!).
    theta_vs = [0, 1, 2, 3, 4]
    theta_adj = {0: [2, 3, 4], 1: [2, 3, 4], 2: [0, 1], 3: [0, 1], 4: [0, 1]}
    verify_ear_and_greedy_on_component(theta_vs, theta_adj)

    rng = random.Random(202604)
    for _ in range(210):
        n_v = rng.randint(4, 22)
        # Start from a random cycle or ear-constructed min-degree >= 2 graph
        vs = list(range(n_v))
        adj = {i: set() for i in vs}
        # Base cycle on first c_len vertices
        c_len = rng.randint(3, min(7, n_v))
        for i in range(c_len):
            u, w = i, (i + 1) % c_len
            adj[u].add(w)
            adj[w].add(u)
        placed = list(range(c_len))
        cur = c_len
        while cur < n_v:
            ear_len = rng.randint(1, min(4, n_v - cur))
            s1, s2 = rng.sample(placed, 2)
            chain = [s1] + list(range(cur, cur + ear_len)) + [s2]
            for a, b_v in zip(chain, chain[1:]):
                if b_v not in adj[a]:
                    adj[a].add(b_v)
                    adj[b_v].add(a)
            # Ensure if ear_len == 1 and s1, s2 happened to collide (impossible since sample(2)) deg >= 2
            placed.extend(range(cur, cur + ear_len))
            cur += ear_len
        # Optionally add random chords
        for _ in range(rng.randint(0, n_v)):
            u, w = rng.sample(vs, 2)
            adj[u].add(w)
            adj[w].add(u)
        adj_list = {i: sorted(adj[i]) for i in vs}
        verify_ear_and_greedy_on_component(vs, adj_list)


# ---------------------------------------------------------------------------
# Section 3: Lemma 3, Proposition 3, and Theorem 3 (Planar Contraction & ln 2)
# ---------------------------------------------------------------------------


def sym_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def sym_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def sym_mul(c, x):
    return (Fraction(c) * x[0], Fraction(c) * x[1])


def build_case_b_test_blocks():
    """Construct diverse 2-connected simple plane blocks B (with explicit planar
    rotation systems verified by Euler's formula!) together with quotient maps
    phi_z : V(B) ->> V(H_B) that are edge-bijective onto simple loopless H_B.
    """
    blocks = []

    # 1. Octahedron (6 vertices, 12 edges, 4-regular planar triangulation)
    oct_e = [
        (0, 2), (0, 3), (0, 4), (0, 5),
        (1, 2), (1, 3), (1, 4), (1, 5),
        (2, 4), (4, 3), (3, 5), (5, 2),
    ]
    oct_rot = {
        0: [2, 4, 3, 5],
        1: [2, 5, 3, 4],
        2: [0, 5, 1, 4],
        4: [0, 2, 1, 3],
        3: [0, 4, 1, 5],
        5: [0, 3, 1, 2],
    }
    verify_planar_rotation_system(range(6), oct_e, oct_rot)
    # Identity quotient + duplicate quotient identifying non-adjacent opposite poles {0, 1}?
    # Wait: in octahedron, 0 and 1 share common neighbors 2,3,4,5 so identifying {0,1} would create parallel edges!
    # Instead, delete edges (1,4) and (1,5) or subdivide/identify distance->=3 vertices in antiprism!
    blocks.append(("octahedron_id", list(range(6)), oct_e, {v: v for v in range(6)}, [0]))

    # 2. Antiprisms A_m (m = 4, 5, 6: 2m vertices, 4m edges, 4-regular planar!)
    for m_ap in (4, 5, 6):
        vs = list(range(2 * m_ap))
        es = []
        rot = {}
        for i in range(m_ap):
            u_top = i
            u_nxt = (i + 1) % m_ap
            u_prv = (i - 1) % m_ap
            v_bot = m_ap + i
            v_prv = m_ap + ((i - 1) % m_ap)
            v_nxt = m_ap + ((i + 1) % m_ap)
            es.append((u_top, u_nxt))
            es.append((v_bot, m_ap + u_nxt))
            es.append((u_top, v_bot))
            es.append((u_top, v_prv))
            # Planar embedding (CCW): top cycle inner ring, bottom cycle outer ring
            rot[u_top] = [v_bot, u_nxt, u_prv, v_prv]
            rot[v_bot] = [m_ap + u_nxt, u_nxt, u_top, m_ap + u_prv]
        verify_planar_rotation_system(vs, es, rot)
        blocks.append((f"antiprism_{m_ap}_id", vs, es, {v: v for v in vs}, [0]))
        if m_ap >= 5:
            # At m_ap >= 5, vertices 0 and m_ap + 2 have distance >= 3 (zero common neighbors and non-adjacent!),
            # so identifying phi(m_ap + 2) = 0 produces an exact duplicate-spot Case-B block with edge bijection!
            phi_dup = {v: v for v in vs}
            phi_dup[m_ap + 2] = 0
            blocks.append((f"antiprism_{m_ap}_dup_s0", vs, es, phi_dup, [0]))
            # Also identify two interior vertices at distance >= 3 outside S_0!
            phi_dup2 = {v: v for v in vs}
            phi_dup2[m_ap + 3] = 1
            blocks.append((f"antiprism_{m_ap}_dup_int", vs, es, phi_dup2, [0]))

    # 3. Double-fan blocks (with thinned non-triangular faces so 3k - 3 - m > 0 and n_1 >= 2 occurs!)
    for eq_len in (5, 7, 9):
        p1, p2 = 0, 1
        eq = list(range(2, 2 + eq_len))
        es = [(p1, p2)]
        for i in range(eq_len - 1):
            es.append((eq[i], eq[i + 1]))
        for idx_q, q in enumerate(eq):
            es.append((p1, q))
            # Omit every second spoke to p2 so 3k - 3 - m > 0 while keeping deg_B >= 2 everywhere!
            if idx_q in (0, eq_len - 1) or idx_q % 2 == 0:
                es.append((p2, q))
        rot = double_fan_rotation((p1, p2), eq, es)
        vs = [p1, p2] + eq
        verify_planar_rotation_system(vs, es, rot)
        blocks.append((f"thinned_double_fan_{eq_len}", vs, es, {v: v for v in vs}, [eq[0]]))

    # 4. Long simple cycle C_8 (deg_B == 2 everywhere: maximizes n_1 in Lemma 3(1)!)
    # On C_8 = 0-1-2-3-4-5-6-7-0 with S_0 = {0}: k = 7, m = 8, 3k - 3 - m = 10,
    # greedy places 1,7,2,6,3,5 with R=1 (6 steps!) and 4 with R=2 -> n_1 = 6, 2(n_1-1) = 10 == 3k-3-m (SHARP!).
    c8_vs = list(range(8))
    c8_es = [(i, (i + 1) % 8) for i in range(8)]
    c8_rot = {i: [(i - 1) % 8, (i + 1) % 8] for i in range(8)}
    verify_planar_rotation_system(c8_vs, c8_es, c8_rot)
    blocks.append(("cycle_C8_sharp_lemma3_1", c8_vs, c8_es, {v: v for v in c8_vs}, [0]))

    return blocks


def replay_lemma3_contraction_and_complement(name, b_verts, b_edges, phi, s0_classes):
    """Verify Lemma 3(1) (including explicit step-by-step replay of the inductive
    planar contraction B -> B / K_0 checking zero loops, zero parallel edges, and
    deficit drop >= 2 at every contraction step!) and Lemma 3(2) for 1 <= s <= 20.
    """
    b_adj = {v: set() for v in b_verts}
    h_verts = sorted(set(phi.values()))
    h_adj = {x: set() for x in h_verts}
    h_edges = set()
    for u, w in b_edges:
        b_adj[u].add(w)
        b_adj[w].add(u)
        xu, xw = phi[u], phi[w]
        check(xu != xw, f"{name}: phi created self-loop on {(u, w)}")
        he = frozenset((xu, xw))
        check(he not in h_edges, f"{name}: phi is not edge-injective on {(u, w)}")
        h_edges.add(he)
        h_adj[xu].add(xw)
        h_adj[xw].add(xu)

    s0 = set(s0_classes)
    for v in b_verts:
        if phi[v] not in s0:
            check(len(b_adj[v]) >= 2, f"{name}: Lemma 3(1) requires deg_B >= 2 outside phi^-1(S_0)")
    check(any(phi[v] in s0 for v in b_verts), f"{name}: Lemma 3(2) requires |V(B) cap phi^-1(S_0)| >= 1")

    order_x, r_vals = greedy_max_adjacency_order(h_verts, h_adj, s0)
    f_cnt = len(order_x)
    k_val = len(b_verts) - 1
    m_val = len(b_edges)
    n_counts = {}
    for x in order_x:
        r = r_vals[x]
        n_counts[r] = n_counts.get(r, 0) + 1
    n1 = n_counts.get(1, 0)

    # Check Lemma 3(1) inequality
    check(2 * (n1 - 1) <= 3 * k_val - 3 - m_val,
          f"{name}: Lemma 3(1) violated: n1={n1}, k={k_val}, m={m_val}")

    # Explicitly replay the inductive contraction chain U^(2) < ... < U^(n_1) < V(B) when n_1 >= 2!
    if n1 >= 2:
        t_steps = [idx for idx, x in enumerate(order_x) if r_vals[x] == 1]
        s_prefixes = []
        cur_s = set(s0)
        for x in order_x:
            s_prefixes.append(set(cur_s))
            cur_s.add(x)

        cur_verts = set(b_verts)
        cur_adj = {v: set(b_adj[v]) for v in b_verts}
        u_chain = [
            {v for v in b_verts if phi[v] in s_prefixes[t_idx]}
            for t_idx in t_steps[1:]
        ]
        # Witness edge e_1 inside B[U^(2)] from step t_1:
        x_t1 = order_x[t_steps[0]]
        e1_pair = None
        for u in b_verts:
            for w in b_adj[u]:
                if phi[u] == x_t1 and phi[w] in s_prefixes[t_steps[0]]:
                    e1_pair = (u, w)
                    break
            if e1_pair is not None:
                break
        check(e1_pair is not None and e1_pair[0] in u_chain[0] and e1_pair[1] in u_chain[0],
              f"{name}: Step t_1 must supply an edge e_1 in B[U^(2)]")

        # Witness edges e_2 .. e_{n_1 - 1}
        witness_edges = [e1_pair]
        for j_idx in range(1, len(t_steps) - 1):
            x_tj = order_x[t_steps[j_idx]]
            s_tj = s_prefixes[t_steps[j_idx]]
            ej = None
            for u in b_verts:
                for w in b_adj[u]:
                    if phi[w] == x_tj and phi[u] in s_tj:
                        ej = (u, w)
                        break
                if ej is not None:
                    break
            check(ej is not None, f"{name}: Witness edge e_{j_idx+1} must exist")
            witness_edges.append(ej)

        next_super_id = max(cur_verts) + 1
        while len(u_chain) >= 1:
            u2 = u_chain[0]
            # Verify (iii): every v not in U^(2) has |N_B(v) cap U^(2)| <= 1
            for v in cur_verts - u2:
                check(len(cur_adj[v] & u2) <= 1,
                      f"{name}: Contraction invariant (iii) violated at v={v}")
            # Find connected component K_0 of B[U^(2)] containing current witness_edges[0]
            a0, b0 = witness_edges[0]
            check(a0 in u2 and b0 in u2 and b0 in cur_adj[a0], f"{name}: e_1 must lie in B[U^(2)]")
            sub_u2 = {v: [w for w in cur_adj[v] if w in u2] for v in u2}
            k0_verts = None
            for comp in connected_components(u2, sub_u2):
                if a0 in comp:
                    k0_verts = set(comp)
                    break
            check(k0_verts is not None and len(k0_verts) >= 2, f"{name}: |V(K_0)| >= 2")
            k0_edges = sum(len(sub_u2[v]) for v in k0_verts) // 2
            check(k0_edges >= 1, f"{name}: |E(K_0)| >= 1")

            k_bef = len(cur_verts) - 1
            m_bef = sum(len(cur_adj[v]) for v in cur_verts) // 2

            # Contract K_0 -> super_v and verify ZERO self-loops and ZERO parallel edges!
            super_v = next_super_id
            next_super_id += 1
            super_nbrs = set()
            for v in cur_verts - k0_verts:
                common = cur_adj[v] & k0_verts
                check(len(common) <= 1, f"{name}: Parallel edge created during K_0 contraction!")
                if common:
                    super_nbrs.add(v)
                    cur_adj[v] = (cur_adj[v] - k0_verts) | {super_v}
            for kv in k0_verts:
                del cur_adj[kv]
            cur_adj[super_v] = super_nbrs
            cur_verts = (cur_verts - k0_verts) | {super_v}

            k_aft = len(cur_verts) - 1
            m_aft = sum(len(cur_adj[v]) for v in cur_verts) // 2
            check(len(cur_verts) >= 3, f"{name}: Contracted B' must have |V(B')| >= 3")
            check((3 * k_bef - 3 - m_bef) - (3 * k_aft - 3 - m_aft) >= 2,
                  f"{name}: Planar deficit must drop by >= 2 under K_0 contraction")

            # Advance chain length L -> L - 1
            if len(u_chain) == 1:
                break
            new_chain = []
            for uj in u_chain[1:]:
                check(k0_verts.issubset(uj), "K_0 <= U^(2) <= U^(j)")
                new_chain.append((uj - k0_verts) | {super_v})
            new_witnesses = []
            for (eu, ew) in witness_edges[1:]:
                nu = super_v if eu in k0_verts else eu
                nw = super_v if ew in k0_verts else ew
                new_witnesses.append((nu, nw))
            u_chain = new_chain
            witness_edges = new_witnesses

    # Check Lemma 3(2) for 1 <= s <= 20
    for s in range(1, 21):
        lhs = sum((s + 4 - r) * n_counts.get(r, 0) for r in range(1, s + 1))
        rhs = (s + 1) * f_cnt + (3 * k_val - m_val)
        check(lhs <= rhs, f"{name}: Lemma 3(2) violated at s={s}: {lhs} > {rhs}")

    return f_cnt, k_val, m_val, sum(p_cost(r_vals[x]) for x in order_x)


def peel_raw_core_planar_order(complex_obj, core_info):
    """Execute the exact Case-A / Case-B right-to-left raw-component peeling of
    Theorem 3 on H_tilde^bullet (with spanning-tree duplicate-root chaining across
    raw components of each quotient component C_{z, j}) and return E_pi[s^bullet(pi; prec^plan)].
    """
    active_tids_set = set(core_info["active_tids"])
    eb_set = set(core_info["eb_set"])

    total_expected = Fraction(0)
    for z, c_classes in core_info["quot_comps"]:
        c_class_set = set(c_classes)
        # Raw spots in C_{z, j}~
        raw_spots = []
        spot_to_class = {}
        for cls in c_classes:
            for sp in complex_obj.spots_at[z][cls]:
                raw_spots.append(sp)
                spot_to_class[sp] = cls
        raw_spot_set = set(raw_spots)
        raw_adj = {sp: set() for sp in raw_spots}
        for tid, s1, s2 in complex_obj.raw_edges_at[z]:
            if tid in active_tids_set and s1 in raw_spot_set and s2 in raw_spot_set:
                raw_adj[s1].add(s2)
                raw_adj[s2].add(s1)

        raw_comps = connected_components(raw_spots, raw_adj)
        # Chain raw components in spanning-tree order of class overlap
        placed_comp_ids = {0}
        comp_chain = [(0, sorted(raw_comps[0])[0])]
        seen_classes_chain = {spot_to_class[sp] for sp in raw_comps[0]}
        while len(placed_comp_ids) < len(raw_comps):
            progressed = False
            for cid, rcomp in enumerate(raw_comps):
                if cid in placed_comp_ids:
                    continue
                dup_spots = [sp for sp in sorted(rcomp) if spot_to_class[sp] in seen_classes_chain]
                if dup_spots:
                    placed_comp_ids.add(cid)
                    comp_chain.append((cid, dup_spots[0]))
                    seen_classes_chain.update(spot_to_class[sp] for sp in rcomp)
                    progressed = True
                    break
            check(progressed, "Class-overlap graph of raw components of connected C_{z,j} must be connected")

        # Peel each raw component right-to-left via Case A (deg <= 3 noncut) and Case B (2-connected leaf block)
        concat_raw_order = []
        s_before = set()
        for cid, root_sp in comp_chain:
            f_verts = set(raw_comps[cid])
            f_adj = {sp: set(raw_adj[sp]) & f_verts for sp in f_verts}
            suffix_chunks = []
            while len(f_verts) > 1:
                # Case A: look for noncut vertex s != root_sp of degree in {1, 2, 3}
                case_a_spot = None
                for sp in sorted(f_verts):
                    if sp == root_sp:
                        continue
                    if 1 <= len(f_adj[sp]) <= 3:
                        rem_v = f_verts - {sp}
                        rem_adj = {u: f_adj[u] - {sp} for u in rem_v}
                        if len(connected_components(rem_v, rem_adj)) == 1:
                            case_a_spot = sp
                            break
                if case_a_spot is not None:
                    suffix_chunks.append([case_a_spot])
                    for w in list(f_adj[case_a_spot]):
                        f_adj[w].remove(case_a_spot)
                    del f_adj[case_a_spot]
                    f_verts.remove(case_a_spot)
                    continue

                # Case B: find all cut vertices of F; choose (F, root_sp) if 2-connected,
                # else a 2-connected leaf block B whose interior I_B avoids root_sp.
                cut_verts = set()
                for sp in sorted(f_verts):
                    rem_v = f_verts - {sp}
                    rem_adj = {u: f_adj[u] - {sp} for u in rem_v}
                    if len(connected_components(rem_v, rem_adj)) > 1:
                        cut_verts.add(sp)

                if not cut_verts:
                    b_block = set(f_verts)
                    c_b = root_sp
                else:
                    b_block = None
                    c_b = None
                    for cv in sorted(cut_verts):
                        rem_v = f_verts - {cv}
                        rem_adj = {u: f_adj[u] - {cv} for u in rem_v}
                        for comp_part in connected_components(rem_v, rem_adj):
                            part_set = set(comp_part)
                            if root_sp not in part_set and not (part_set & cut_verts):
                                b_block = part_set | {cv}
                                c_b = cv
                                break
                        if b_block is not None:
                            break
                    check(b_block is not None, "Block-cut tree must have a leaf block avoiding root_sp")

                i_b = b_block - {c_b}
                for sp in i_b:
                    check(len(f_adj[sp]) >= 4, "Case-B interior vertices must have degree >= 4")

                s_prev = s_before | {spot_to_class[sp] for sp in (f_verts - i_b)}
                b_edges = [
                    (u, w) for u in sorted(b_block) for w in sorted(f_adj[u])
                    if w in b_block and u < w
                ]
                h_b_verts = sorted({spot_to_class[sp] for sp in b_block})
                h_b_adj = {cls: set() for cls in h_b_verts}
                for u, w in b_edges:
                    cu, cw = spot_to_class[u], spot_to_class[w]
                    check(cu != cw, "H_B must be loopless")
                    h_b_adj[cu].add(cw)
                    h_b_adj[cw].add(cu)
                s0 = set(h_b_verts) & s_prev
                check(len(s0) >= 1, "S_0 contains phi_z(c_B) so S_0 != empty")

                # Verify Lemma 3 directly on this actual Case-B block too!
                replay_lemma3_contraction_and_complement(
                    f"core_caseB_z{z}", sorted(b_block), b_edges,
                    {sp: spot_to_class[sp] for sp in b_block}, s0
                )

                order_xb, _ = greedy_max_adjacency_order(h_b_verts, h_b_adj, s0)
                chunk = [sp for sp in sorted(i_b) if spot_to_class[sp] in s0]
                for xt in order_xb:
                    chunk.extend(sp for sp in sorted(i_b) if spot_to_class[sp] == xt)
                check(len(chunk) == len(i_b), "Case-B chunk must partition I_B")
                suffix_chunks.append(chunk)
                for sp in i_b:
                    for w in list(f_adj[sp]):
                        if w in f_adj:
                            f_adj[w].discard(sp)
                    del f_adj[sp]
                f_verts -= i_b

            check(f_verts == {root_sp}, "Raw component peeling must end at {root_sp}")
            comp_order = [root_sp]
            for ch in reversed(suffix_chunks):
                comp_order.extend(ch)
            concat_raw_order.extend(comp_order)
            s_before.update(spot_to_class[sp] for sp in comp_order)

        # Induce first-occurrence quotient order on C_{z, j} and compute expected seed bound (1)
        quot_order = []
        seen_cls = set()
        for sp in concat_raw_order:
            cls = spot_to_class[sp]
            if cls not in seen_cls:
                seen_cls.add(cls)
                quot_order.append(cls)
        check(set(quot_order) == c_class_set, "First-occurrence order must cover C_{z, j}")

        placed_cls = {quot_order[0]}
        comp_exp = Fraction(1, 2)
        for cls in quot_order[1:]:
            r_c = sum(1 for nbr in core_info["h_quot_adj"][z][cls] if nbr in placed_cls)
            check(r_c >= 1, "First-occurrence planar order must be connected on C_{z, j}")
            comp_exp += p_cost(r_c)
            placed_cls.add(cls)
        total_expected += comp_exp

    return total_expected


def verify_section3_planar_contraction_and_ln2_series(complexes):
    # 1. Rigorous pure-rational interval enclosure [ln2_lo, ln2_hi] via
    #    ln(2) = ln((1 + 1/3)/(1 - 1/3)) = 2 * sum_{k=0}^infty 1 / ((2k + 1) * 3^{2k + 1})
    ln2_lo = 2 * sum(Fraction(1, (2 * k + 1) * (3 ** (2 * k + 1))) for k in range(12))
    # Tail for k >= 12: <= 2 / (25 * 3^25) * sum_{m>=0} (1/9)^m = 9 / (100 * 3^25)
    ln2_hi = ln2_lo + Fraction(9, 100 * (3 ** 25))
    check(ln2_hi - ln2_lo < Fraction(1, 10 ** 12), "Rational ln(2) enclosure width < 10^-12")
    # Also verify 3-term lower bound 842/1215 > 606/896 used in Theorem 3 line 220!
    ln2_3term = 2 * (Fraction(1, 3) + Fraction(1, 81) + Fraction(1, 1215))
    check(ln2_3term == Fraction(842, 1215), "3-term rational lower bound for ln(2)")
    check(842 * 896 == 754432 and 606 * 1215 == 736290 and ln2_3term > Fraction(606, 896),
          "Pure-Q cross-multiplication 842/1215 > 606/896")

    def sym_interval(x):
        a, b_ln = x
        if b_ln >= 0:
            return (a + b_ln * ln2_lo, a + b_ln * ln2_hi)
        return (a + b_ln * ln2_hi, a + b_ln * ln2_lo)

    def check_sym_pos(x, label):
        lo, _ = sym_interval(x)
        check(lo > 0, f"Positivity over Q failed for {label}: lo={lo}")

    # 2. Verify Delta^2 p(m) partial-fraction decomposition for 1 <= m <= 40
    for m in range(1, 41):
        closed = Fraction(6, (m + 1) * (m + 2) * (m + 3) * (m + 4))
        pf = (
            Fraction(1, m + 1)
            - Fraction(3, m + 2)
            + Fraction(3, m + 3)
            - Fraction(1, m + 4)
        )
        check(delta2_p(m) == closed and closed == pf, f"Delta^2 p({m}) identity mismatch")

    # 3. Verify S(3), S(4), S(5), S(6) and closed form nu_2 = 179/4860 - (32/729) ln 2
    def s_sym(a):
        scale = Fraction(4, 3) ** a
        harm = sum((Fraction(3, 4) ** j) / j for j in range(1, a))
        return (-scale * harm, 2 * scale)

    check(s_sym(3) == (Fraction(-64, 27) * Fraction(33, 32), Fraction(128, 27)), "S(3) closed form")
    check(s_sym(4) == (Fraction(-256, 81) * Fraction(75, 64), Fraction(512, 81)), "S(4) closed form")
    check(s_sym(5) == (Fraction(-1024, 243) * Fraction(1281, 1024), Fraction(2048, 243)), "S(5) closed form")
    check(s_sym(6) == (Fraction(-4096, 729) * Fraction(831, 640), Fraction(8192, 729)), "S(6) closed form")

    nu2 = sym_mul(
        Fraction(1, 4),
        sym_sub(
            sym_add(s_sym(3), sym_mul(3, s_sym(5))),
            sym_add(sym_mul(3, s_sym(4)), s_sym(6)),
        ),
    )
    check(nu2 == (Fraction(179, 4860), Fraction(-32, 729)), f"nu_2 mismatch: {nu2}")
    check_sym_pos(nu2, "nu_2")

    # Verify Proposition 3's 3-term pure-Q upper bound nu_2 <= 23/3360 < 1/140
    nu2_3term_ub = (
        Fraction(1, 4) * delta2_p(2)
        + Fraction(3, 16) * delta2_p(3)
        + Fraction(9, 64) * delta2_p(4)
        + Fraction(27, 64) * delta2_p(5)
    )
    check(nu2_3term_ub == Fraction(23, 3360) and nu2_3term_ub < Fraction(1, 140),
          "Proposition 3 3-term rational upper bound nu_2 <= 23/3360 < 1/140")
    _, nu2_hi = sym_interval(nu2)
    check(nu2_hi <= nu2_3term_ub, "nu_2 interval upper bound must be <= 23/3360")

    # Verify symbolic recurrence 4 nu_r - 3 nu_{r+1} == Delta^2 p(r) for 2 <= r <= 18
    # against direct positive-series enclosures!
    nu_sym = {2: nu2}
    for r in range(2, 19):
        # 3 nu_{r+1} = 4 nu_r - Delta^2 p(r)
        nu_sym[r + 1] = sym_mul(
            Fraction(1, 3),
            sym_sub(sym_mul(4, nu_sym[r]), (delta2_p(r), Fraction(0))),
        )
        lhs_rec = sym_sub(sym_mul(4, nu_sym[r]), sym_mul(3, nu_sym[r + 1]))
        check(lhs_rec == (delta2_p(r), Fraction(0)), f"Recurrence failed at r={r}")
        # Cross-check against 35-term positive geometric series enclosure
        ser_lo = sum(
            (Fraction(3) ** k) / (Fraction(4) ** (k + 1)) * delta2_p(r + k)
            for k in range(35)
        )
        ser_hi = ser_lo + (Fraction(3, 4) ** 35) * delta2_p(r + 35)
        s_lo, s_hi = sym_interval(nu_sym[r])
        check(s_lo <= ser_hi and ser_lo <= s_hi, f"Series vs closed-form mismatch at r={r}")

    # 4. Verify alpha_inf, beta_inf, mu_I1, D_e, Case-A slacks, and Theorem 3 mixing algebra!
    alpha_inf = sym_add((Fraction(1, 20), Fraction(0)), sym_mul(3, nu2))
    beta_inf = sym_sub((Fraction(7, 120), Fraction(0)), sym_mul(Fraction(3, 2), nu2))
    mu_i1 = sym_add((Fraction(1, 40), Fraction(0)), sym_mul(Fraction(3, 2), nu2))
    check(alpha_inf == (Fraction(13, 81), Fraction(-32, 243)), "alpha_inf closed form")
    check(beta_inf == (Fraction(1, 324), Fraction(16, 243)), "beta_inf closed form")
    check(mu_i1 == (Fraction(13, 162), Fraction(-16, 243)), "mu_I1 closed form")
    check_sym_pos(alpha_inf, "alpha_inf")
    check_sym_pos(beta_inf, "beta_inf")
    check_sym_pos(mu_i1, "mu_I1")

    check(sym_add(sym_mul(2, beta_inf), alpha_inf) == (Fraction(1, 6), Fraction(0)),
          "2 beta_inf + alpha_inf == 1/6 == p(1)")
    check_sym_pos(sym_sub(sym_add(beta_inf, alpha_inf), (p_cost(2), Fraction(0))),
                  "Case-A r=2 slack")
    check_sym_pos(sym_sub(alpha_inf, (p_cost(3), Fraction(0))),
                  "Case-A r=3 slack")

    d_e = sym_sub(sym_mul(3, beta_inf), sym_mul(2, alpha_inf))
    check(d_e == (Fraction(-101, 324), Fraction(112, 243)), f"D_e closed form: {d_e}")
    check_sym_pos(d_e, "D_e = 3 beta_inf - 2 alpha_inf")

    c_thm2_e = Fraction(28, 87)
    c_thm2_k = Fraction(47, 174)
    c_thm2_b = Fraction(1, 29)
    delta_den = sym_add((c_thm2_e, Fraction(0)), d_e)
    check(delta_den == (Fraction(95, 9396), Fraction(112, 243)), f"Delta closed form: {delta_den}")
    check_sym_pos(delta_den, "Delta = 28/87 + D_e")

    gamma_num = sym_mul(6 * c_thm2_e, beta_inf)
    check(gamma_num == (Fraction(14, 2349), Fraction(896, 7047)), f"gamma_num: {gamma_num}")
    # Verify exact fraction ratio (14/2349 + 896/7047 ln 2) / (95/9396 + 112/243 ln 2)
    # == (168 + 3584 ln 2) / (285 + 12992 ln 2) == 56(3 + 64 ln 2) / (285 + 12992 ln 2)
    scale_lcm = 28188  # 28188 = 3 * 9396 = 4 * 7047
    check(sym_mul(scale_lcm, gamma_num) == (Fraction(168), Fraction(3584)), "Numerator scaling 28188")
    check(sym_mul(scale_lcm, delta_den) == (Fraction(285), Fraction(12992)), "Denominator scaling 28188")
    check(56 * 3 == 168 and 56 * 64 == 3584, "Factor 56(3 + 64 ln 2)")

    # Verify Delta * (2/7 - gamma_inf) > 0
    two_sevenths_minus_gamma_times_delta = sym_sub(sym_mul(Fraction(2, 7), delta_den), gamma_num)
    check(sym_mul(7 * scale_lcm, two_sevenths_minus_gamma_times_delta) == (Fraction(-606), Fraction(896)),
          "2/7 - gamma_inf cross-multiplied numerator -606 + 896 ln 2")
    check_sym_pos(two_sevenths_minus_gamma_times_delta, "Delta * (2/7 - gamma_inf)")

    # Verify Delta * kappa_K, Delta * (gamma_inf - kappa_K) == (3/58) D_e,
    # and Delta * (1 - gamma_inf - 2 kappa_K - kappa_b) == (3/29) D_e!
    k_coeff_plan = sym_sub((Fraction(1, 3), Fraction(0)), beta_inf)
    check(k_coeff_plan == sym_sub((Fraction(1, 2), Fraction(0)), sym_add(sym_mul(3, beta_inf), alpha_inf)),
          "1/2 - 3 beta_inf - alpha_inf == 1/3 - beta_inf")
    delta_kappa_k = sym_add(sym_mul(c_thm2_e, k_coeff_plan), sym_mul(c_thm2_k, d_e))
    check_sym_pos(delta_kappa_k, "Delta * kappa_K")
    diff_gamma_k = sym_sub(gamma_num, delta_kappa_k)
    check(diff_gamma_k == sym_mul(Fraction(3, 58), d_e),
          f"Delta*(gamma_inf - kappa_K)={diff_gamma_k} != (3/58)*D_e")
    check_sym_pos(diff_gamma_k, "Delta * (gamma_inf - kappa_K)")

    delta_kappa_b = sym_add(sym_mul(3 * c_thm2_e, beta_inf), sym_mul(c_thm2_b, d_e))
    delta_e0_coeff = sym_sub(
        delta_den,
        sym_add(gamma_num, sym_add(sym_mul(2, delta_kappa_k), delta_kappa_b)),
    )
    check(delta_e0_coeff == sym_mul(Fraction(3, 29), d_e),
          f"Delta*(1 - gamma_inf - 2 kappa_K - kappa_b)={delta_e0_coeff} != (3/29)*D_e")
    check_sym_pos(delta_e0_coeff, "Delta * (1 - gamma_inf - 2 kappa_K - kappa_b)")

    # 5. Verify Lemma 3(1)-(2) and Proposition 3(2) across all constructed Case-B blocks!
    blocks = build_case_b_test_blocks()
    for b_name, b_vs, b_es, b_phi, b_s0 in blocks:
        f_c, k_c, m_c, sum_p = replay_lemma3_contraction_and_complement(b_name, b_vs, b_es, b_phi, b_s0)
        if f_c >= 1:
            rhs_sym = sym_sub(
                sym_add(sym_mul(f_c, alpha_inf), sym_mul(3 * k_c - m_c, beta_inf)),
                mu_i1,
            )
            rhs_lo, _ = sym_interval(rhs_sym)
            check(sum_p <= rhs_lo, f"{b_name}: Proposition 3(2) failed: {sum_p} > {rhs_lo}")
    # Confirm cycle_C8 achieved exact sharpness 2(n_1 - 1) == 3k - 3 - m in Lemma 3(1)
    _, c8_vs, c8_es, c8_phi, c8_s0 = blocks[-1]
    _, c8_r = greedy_max_adjacency_order(c8_vs, {i: [(i - 1) % 8, (i + 1) % 8] for i in range(8)}, c8_s0)
    c8_n1 = sum(1 for r in c8_r.values() if r == 1)
    check(c8_n1 == 6 and 2 * (c8_n1 - 1) == 3 * 7 - 3 - 8, "Lemma 3(1) sharpness witness on C_8")

    # 6. Verify end-to-end Case-A / Case-B raw-component peeling equation (3) and Theorem 3 on complexes!
    gam_lo, gam_hi = sym_interval((Fraction(168), Fraction(3584)))
    den_lo, den_hi = sym_interval((Fraction(285), Fraction(12992)))
    gamma_inf_lo = gam_lo / den_hi
    gamma_inf_hi = gam_hi / den_lo
    check(Fraction(2854827, 10000000) < gamma_inf_lo and gamma_inf_hi < Fraction(2854828, 10000000),
          "gamma_inf rational enclosure in (0.2854827, 0.2854828)")

    for idx_c, comp in enumerate(complexes):
        core = peel_degree_one_bundles(comp)
        plan_exp = peel_raw_core_planar_order(comp, core)
        eb = len(core["eb_set"])
        kq = core["k_quot"]
        e0 = len(core["e0_set"])
        b_rem = comp.b - e0
        eq3_sym = sym_add(
            sym_sub(
                sym_mul(core["u_bullet"], sym_mul(3, beta_inf)),
                sym_mul(eb, d_e),
            ),
            sym_add(
                sym_mul(kq, k_coeff_plan),
                sym_mul(b_rem, sym_mul(3, beta_inf)),
            ),
        )
        eq3_lo, _ = sym_interval(eq3_sym)
        check(plan_exp <= eq3_lo, f"Theorem 3 equation (3) violated: {plan_exp} > {eq3_lo}")

        # Direct Theorem 3 check against rigorous rational lower enclosure of gamma_inf * g + (1 - gamma_inf) * b!
        ear_sum = Fraction(0)
        grd_sum = Fraction(0)
        for z, c_verts in core["quot_comps"]:
            c_set = set(c_verts)
            c_adj = {u: [w for w in core["h_quot_adj"][z][u] if w in c_set] for u in c_verts}
            ec, gc = verify_ear_and_greedy_on_component(c_verts, c_adj)
            ear_sum += ec
            grd_sum += gc
        thm3_bound_lo = gamma_inf_lo * comp.g + (1 - gamma_inf_hi) * comp.b
        check(e0 + min(ear_sum, grd_sum, plan_exp) <= thm3_bound_lo,
              f"Complex {idx_c}: continuous expectation exceeded gamma_inf * g + (1 - gamma_inf) * b")

        rng_c = random.Random(500 + idx_c)
        best_z_cnt = None
        for _ in range(40):
            perm = list(comp.vertices)
            rng_c.shuffle(perm)
            z_tot, _ = core_seeds_for_order(core, comp, perm)
            if best_z_cnt is None or len(z_tot) < best_z_cnt:
                best_z_cnt = len(z_tot)
        check(best_z_cnt <= int(thm3_bound_lo),
              f"Complex {idx_c}: |Z(pi*)|={best_z_cnt} exceeded floor(gamma_inf * g + (1 - gamma_inf) * b)={int(thm3_bound_lo)}")

    # 7. Verify pure-rational finite-S truncation certificates (S = 4, 6, 8) directly over Q!
    expected_gammas = {
        4: Fraction(2584, 9047),
        6: Fraction(333992, 1169761),
        8: Fraction(29468408, 103218499),
    }
    for s_cut, exp_gam in expected_gammas.items():
        # Exact backward finite-S recurrence:
        # nu^(S)_S = (p(S) - p(S+1)) / 4,  nu^(S)_r = (3/4) nu^(S)_{r+1} + (1/4) Delta^2 p(r)
        nu_s = {s_cut: Fraction(1, 4) * (p_cost(s_cut) - p_cost(s_cut + 1))}
        for r in range(s_cut - 1, 1, -1):
            nu_s[r] = Fraction(3, 4) * nu_s[r + 1] + Fraction(1, 4) * delta2_p(r)
            check(nu_s[r] > 0, f"nu^({s_cut})_{r} must be > 0")

        sum_nu = sum(nu_s.values())
        p_tail = p_cost(s_cut + 1)
        alpha_s = p_tail + sum((s + 1) * nu_s[s] for s in range(2, s_cut + 1))
        mu_i1_s = Fraction(1, 2) * (
            p_cost(1) - p_tail - sum((s + 3) * nu_s[s] for s in range(2, s_cut + 1))
        )
        beta_s = mu_i1_s + sum_nu
        check(mu_i1_s > 0, f"S={s_cut}: mu_I1^(S) must be > 0")
        # Verify exact Case-B domination for ALL r >= 1 purely over Q (using sum_{r>=1} n_r = f)!
        check(
            p_tail + 2 * mu_i1_s + sum((s + 3) * nu_s[s] for s in range(2, s_cut + 1)) == p_cost(1),
            f"S={s_cut}, r=1 exact p(1) match",
        )
        for r in range(2, s_cut + 1):
            c_nr = p_tail + sum((s + 4 - r) * nu_s[s] for s in range(r, s_cut + 1))
            check(c_nr == p_cost(r), f"S={s_cut}, r={r} exact p(r) match")
        # Verify Case-A inequalities and D_e^(S) > 0
        check(2 * beta_s + alpha_s == p_cost(1), f"S={s_cut} Case-A r=1")
        check(beta_s + alpha_s > p_cost(2) and alpha_s > p_cost(3), f"S={s_cut} Case-A r=2,3")
        d_e_s = 3 * beta_s - 2 * alpha_s
        check(d_e_s > 0, f"S={s_cut}: D_e^(S) must be > 0")
        gam_s = (6 * c_thm2_e * beta_s) / (c_thm2_e + d_e_s)
        check(gam_s == exp_gam and gam_s < Fraction(2, 7),
              f"S={s_cut}: gamma_S={gam_s} != {exp_gam}")
        if s_cut == 4:
            one_minus_theta = c_thm2_e / (c_thm2_e + d_e_s)
            theta_4 = d_e_s / (c_thm2_e + d_e_s)
            check(one_minus_theta * 3 * beta_s == Fraction(1292, 9047), "S=4 A'")
            check(one_minus_theta * alpha_s == Fraction(632, 9047), "S=4 B'")
            check(one_minus_theta * beta_s == Fraction(1292, 27141), "S=4 C'")
            check(theta_4 == Fraction(87, 9047), "S=4 theta")


# ---------------------------------------------------------------------------
# Section 4: Proposition 4(1) and Proposition 4(2) (Structural Barriers)
# ---------------------------------------------------------------------------


def waleicki_ham_paths_even(m):
    """Decompose K_m (m even >= 2, vertices 0..m-1) into m // 2 edge-disjoint Hamiltonian paths."""
    check(m >= 2 and m % 2 == 0, "m must be even >= 2")
    paths = []
    for s in range(m // 2):
        seq = [s % m]
        for j in range(1, m // 2):
            seq.append((s + j) % m)
            seq.append((s - j) % m)
        seq.append((s + m // 2) % m)
        paths.append(seq)
    return paths


def waleicki_ham_cycles_odd(q):
    """Decompose K_{2q+1} (vertices 0..2q) into q edge-disjoint Hamiltonian cycles."""
    check(q >= 2, "q >= 2")
    m = 2 * q
    cycles = []
    for s in range(q):
        seq = [m, s % m]
        for j in range(1, q):
            seq.append((s + j) % m)
            seq.append((s - j) % m)
        seq.append((s + q) % m)
        cycles.append(seq)
    return cycles


def verify_proposition4_part1():
    """Construct and verify the complementary-pair recursive double-fan + triangular-stride
    two-level bipartite caterpillar family (G_k, T_k, H_tilde) for k in {3, 4}.
    """
    for k in (3, 4):
        n = 1 << k
        # 1. Build complementary-pair recursive double-fan sheets on cyclic offsets {1..n}
        pairs = [(d, n + 1 - d) for d in range(1, n // 2 + 1)]
        raw_sheets = []
        cur_pairs = pairs
        while len(cur_pairs) >= 2:
            half = len(cur_pairs) // 2
            q_pairs = cur_pairs[:half]
            p_pairs = cur_pairs[half:]
            q_set = [x for pr in q_pairs for x in pr]
            r_cur = len(q_set) // 2
            q_paths = waleicki_ham_paths_even(len(q_set))
            for s in range(r_cur):
                p1, p2 = p_pairs[s]
                qp = [q_set[idx] for idx in q_paths[s]]
                sh_edges = [(p1, p2)]
                for i in range(len(qp) - 1):
                    sh_edges.append((qp[i], qp[i + 1]))
                for qv in qp:
                    sh_edges.append((p1, qv))
                    sh_edges.append((p2, qv))
                raw_sheets.append(((p1, p2), qp, sh_edges))
            cur_pairs = p_pairs

        # Omit already-covered matching edges at lower levels and verify genus-0 planar rotation
        # on EVERY SINGLE SHEET!
        seen_off_edges = set()
        mult = {d: 0 for d in range(1, n + 1)}
        clean_sheets = []
        for poles, qp, sh_edges in raw_sheets:
            kept = []
            for u, w in sh_edges:
                e = frozenset((u, w))
                if e not in seen_off_edges:
                    seen_off_edges.add(e)
                    kept.append((u, w))
            vs = sorted({u for e in kept for u in e})
            rot = double_fan_rotation(poles, qp, kept)
            verify_planar_rotation_system(vs, kept, rot)
            for v in vs:
                mult[v] += 1
            clean_sheets.append((vs, kept))

        check(len(clean_sheets) == (1 << (k - 1)) - 1, "Number of double-fan sheets == 2^{k-1} - 1")
        check(len(seen_off_edges) == n * (n - 1) // 2, "Hub sheets must partition E(K_n)")
        spots_per_hub = sum(mult.values())
        expected_spots = ((4 ** k - 4) // 6) + (2 ** k) - 2
        check(spots_per_hub == expected_spots,
              f"Spots per hub link {spots_per_hub} != {expected_spots}")
        for d in range(1, n + 1):
            check(mult[d] == mult[n + 1 - d], f"Partner symmetry failed on offset {d}")

        # 2. Build full graph G_k and 3-cycle hypergraph T_k
        t_hub = (n + 1) * n * (n - 1) // 6
        e_hub = (n + 1) * n // 2
        d_sp = n // 2
        q_sz = (t_hub - e_hub) // (d_sp + 1)
        check(q_sz >= 2 * d_sp + 1, "Q >= 2 d_sp + 1")

        hub_v = [("H", i) for i in range(n + 1)]
        a_v = [("A", x) for x in range(q_sz)]
        b_v = [("B", y) for y in range(q_sz)]
        all_v = hub_v + a_v + b_v

        tris = set()
        for t in combinations(hub_v, 3):
            tris.add(frozenset(t))
        check(len(tris) == t_hub, "t_hub count")

        # Triangular-stride caterpillar triangles T^A_{x, s}, T^B_{y, s}, and anchor triangles
        leaf_b = set()
        leaf_a = set()
        for x in range(q_sz):
            for s in range(1, d_sp):
                b1 = ("B", (x + s * (s - 1) // 2) % q_sz)
                b2 = ("B", (x + s * (s + 1) // 2) % q_sz)
                eb = frozenset((b1, b2))
                check(b1 != b2 and eb not in leaf_b, "Collision in E^B_leaf")
                leaf_b.add(eb)
                tris.add(frozenset((("A", x), b1, b2)))

                a1 = ("A", (x - s * (s - 1) // 2) % q_sz)
                a2 = ("A", (x - s * (s + 1) // 2) % q_sz)
                ea = frozenset((a1, a2))
                check(a1 != a2 and ea not in leaf_a, "Collision in E^A_leaf")
                leaf_a.add(ea)
                tris.add(frozenset((("B", x), a1, a2)))

            # Anchor triangles {0_hub, 1_hub, a_x} and {0_hub, a_x, b_x}
            tris.add(frozenset((("H", 0), ("H", 1), ("A", x))))
            tris.add(frozenset((("H", 0), ("A", x), ("B", x))))

        edges = set()
        link_adj = {v: {} for v in all_v}
        for tri in tris:
            u, v, w = tuple(tri)
            for e in (frozenset((u, v)), frozenset((v, w)), frozenset((u, w))):
                edges.add(e)
            for center, n1, n2 in ((u, v, w), (v, u, w), (w, u, v)):
                link_adj[center].setdefault(n1, set()).add(n2)
                link_adj[center].setdefault(n2, set()).add(n1)

        e_nonhub = {e for e in edges if not all(v[0] == "H" for v in e)}
        check(len(e_nonhub) == q_sz * (3 * d_sp + 1), "|E_nonhub| == Q(3 d_sp + 1)")
        check(len(edges) == e_hub + q_sz * (3 * d_sp + 1), "|E(G_k)| formula")
        check(len(tris) == t_hub + 2 * q_sz * d_sp, "|T_k| formula")
        check(len(tris) >= len(edges), "Scalar triangle inequality |T_k| >= |E(G_k)|")

        # Verify connectedness of ALL W local links H_z and tree structure on every A and B link!
        for v in all_v:
            l_vs = list(link_adj[v].keys())
            check(len(connected_components(l_vs, link_adj[v])) == 1, f"Link H_{v} not connected")
            if v[0] in ("A", "B"):
                l_ecnt = sum(len(nbrs) for nbrs in link_adj[v].values()) // 2
                check(l_ecnt == len(l_vs) - 1, f"Caterpillar link H_{v} must be a tree")

        # Verify exact partner-multiplicity symmetry across ALL edges of G_k
        spot_mult_at = {}
        for i in range(n + 1):
            u = ("H", i)
            for j in range(n + 1):
                if i != j:
                    d = (j - i) % (n + 1)
                    spot_mult_at[(u, ("H", j))] = mult[d]
        for e in e_nonhub:
            u, v = tuple(e)
            spot_mult_at[(u, v)] = 1
            spot_mult_at[(v, u)] = 1
        for e in edges:
            u, v = tuple(e)
            check(spot_mult_at[(u, v)] == spot_mult_at[(v, u)],
                  f"Partner multiplicity mismatch on {e}")

        u_total = sum(spot_mult_at.values())
        check(u_total == (n + 1) * spots_per_hub + 2 * len(e_nonhub) and u_total % 2 == 0,
              "Total raw spot count U formula")

        # Verify order-free 2-bootstrap seed lower bound |Z| >= Q(d_sp + 1)
        t_nonhub = [tri for tri in tris if not all(v[0] == "H" for v in tri)]
        check(len(t_nonhub) == 2 * q_sz * d_sp, "|T_k \\ T_hub| == 2 Q d_sp")
        lb_nonhub = len(e_nonhub) - len(t_nonhub)
        check(lb_nonhub == q_sz * (d_sp + 1), "Lower bound Q(d_sp + 1)")

        # Construct an explicit closing seed set achieving Q(d_sp + 1) non-hub seeds (+ n hub star seeds):
        # seeding {(H, 0)-(H, i)} (n edges) closes all E_hub; seeding all Q edges {(H, 1)-a_x}
        # and all Q*d_sp spine edges {a_x - b(x, s)} closes {(H, 0)-a_x}, {(H, 0)-b_x}, E^A_leaf, E^B_leaf!
        explicit_z = {frozenset((("H", 0), ("H", i))) for i in range(1, n + 1)}
        for x in range(q_sz):
            explicit_z.add(frozenset((("H", 1), ("A", x))))
            for s in range(d_sp):
                explicit_z.add(frozenset((("A", x), ("B", (x + s * (s + 1) // 2) % q_sz))))
        tri_edges = [
            tuple(frozenset(p) for p in combinations(tuple(tri), 2))
            for tri in tris
        ]
        check(len(explicit_z & e_nonhub) == lb_nonhub, "Explicit seed set attains exact non-hub lower bound")
        check(closure_2bootstrap(edges, tri_edges, explicit_z) == edges,
              "Explicit seed set must 2-bootstrap close to all of E(G_k)")
        # Deleting ANY single non-hub seed from explicit_z must fail to close E(G_k) (since |Z cap E_nonhub| < lb)!
        sample_drop = frozenset(min(tuple(sorted(e)) for e in (explicit_z & e_nonhub)))
        check(closure_2bootstrap(edges, tri_edges, explicit_z - {sample_drop}) != edges,
              "Dropping a non-hub seed below Q(d_sp + 1) cannot close E(G_k)")


def verify_proposition4_part2():
    """Construct and verify the Waleicki Hamiltonian-wheel core family with rational H_1 zero
    (G^bullet_q, T^bullet_q) for q in {2, 3, 4} proving sharpness of Lemma 2.
    """
    for q in (2, 3, 4):
        cycs = waleicki_ham_cycles_odd(q)
        b_len = 2 * q + 1
        # Verify Hamiltonian cycle decomposition of K_{2q+1}
        seen_rim = set()
        for cyc in cycs:
            check(len(cyc) == b_len and len(set(cyc)) == b_len, "Hamiltonian cycle length")
            for i in range(b_len):
                e = frozenset((cyc[i], cyc[(i + 1) % b_len]))
                check(len(e) == 2 and e not in seen_rim, "Disjoint rim edges")
                seen_rim.add(e)
        check(len(seen_rim) == q * b_len, "Waleicki cycles cover E(K_{2q+1})")

        h0 = 3 * q + 1
        w_total = 3 * q + 2
        tris = []
        for s, cyc in enumerate(cycs):
            a_s = b_len + s
            for i in range(b_len):
                u, v = cyc[i], cyc[(i + 1) % b_len]
                tris.append(tuple(sorted((a_s, u, v))))
                tris.append(tuple(sorted((h0, u, v))))

        edge_rows = {}
        for tid, (x, y, z) in enumerate(tris):
            for e, sgn in (((x, y), 1), ((y, z), 1), ((x, z), -1)):
                edge_rows.setdefault(e, {})[tid] = Fraction(sgn)

        check(len(edge_rows) == b_len * b_len, "|E^bullet_q| == (2q + 1)^2")
        e_eq2 = [e for e, r in edge_rows.items() if len(r) == 2]
        e_ge3 = [e for e, r in edge_rows.items() if len(r) >= 3]
        check(len(e_eq2) + len(e_ge3) == len(edge_rows), "Minimum triangle-degree >= 2 everywhere")
        check(len(e_eq2) == 2 * q * b_len and len(e_ge3) == b_len,
              "|E^bullet_{=2}| == 2q(2q+1) and |E^bullet_{>=3}| == 2q+1")

        rk_all = rank_over_q(list(edge_rows.values()))
        rk_eq2 = rank_over_q([edge_rows[e] for e in e_eq2])
        check(rk_all == 4 * q * q + q and rk_all == len(edge_rows) - (w_total - 1)
              and len(tris) - rk_all == q,
              f"Expected rational Betti numbers b_1=0 and b_2={q}, rank={rk_all}")
        check(rk_eq2 == 2 * q * b_len - q, f"Subset rank on E^bullet_{{=2}} at q={q}")

        # Verify links, planar-lifted genus-0 rotation systems, partner symmetry, and |E_cross| == |E^bullet_{=2}|!
        deg_map = {frozenset(e): len(r) for e, r in edge_rows.items()}
        e_cross = 0
        link_adj = {v: {} for v in range(w_total)}
        for x, y, z in tris:
            for v, u1, u2 in ((x, y, z), (y, x, z), (z, x, y)):
                link_adj[v].setdefault(u1, set()).add(u2)
                link_adj[v].setdefault(u2, set()).add(u1)
                d1 = deg_map[frozenset((v, u1))]
                d2 = deg_map[frozenset((v, u2))]
                if (d1 == 2 and d2 >= 3) or (d2 == 2 and d1 >= 3):
                    e_cross += 1

        check(e_cross == 2 * q * b_len and e_cross == len(e_eq2),
              f"Exact cross-degree sharpness failed at q={q}: {e_cross} != {len(e_eq2)}")

        for v in range(w_total):
            l_vs = list(link_adj[v].keys())
            check(len(connected_components(l_vs, link_adj[v])) == 1, f"Link at {v} must be connected")

        # Verify planar rotation systems on H^bullet_{a_s} (cycle), H^bullet_{h_0} (q disjoint cycles),
        # and H^bullet_x for x in B (q-windmill centered at h0 + q-1 isolated spots of h0 -> partner symmetry q)!
        for s, cyc in enumerate(cycs):
            cyc_es = [(cyc[i], cyc[(i + 1) % b_len]) for i in range(b_len)]
            cyc_rot = {cyc[i]: [cyc[(i - 1) % b_len], cyc[(i + 1) % b_len]] for i in range(b_len)}
            verify_planar_rotation_system(cyc, cyc_es, cyc_rot)

        for x in range(b_len):
            # At x in B: windmill of q triangles (h0, y_{s,1}, a_s) and (h0, a_s, y_{s,2}) -> Wait:
            # at x, for each s in 0..q-1, x has two neighbours y1, y2 in C_s, and triangles
            # {h0, x, y1}, {h0, x, y2}, {a_s, x, y1}, {a_s, x, y2} give the 4-wheel / diamond:
            # h0-y1, h0-y2, a_s-y1, a_s-y2 (q diamonds sharing only center h0 -> planar!)
            wm_vs = [h0]
            wm_es = []
            wm_rot = {h0: []}
            for s, cyc in enumerate(cycs):
                a_s = b_len + s
                idx_x = cyc.index(x)
                y1 = cyc[(idx_x - 1) % b_len]
                y2 = cyc[(idx_x + 1) % b_len]
                wm_vs.extend([a_s, y1, y2])
                wm_es.extend([(h0, y1), (h0, y2), (a_s, y1), (a_s, y2)])
                wm_rot[h0].extend([y1, y2])
                wm_rot[y1] = [h0, a_s]
                wm_rot[a_s] = [y1, y2]
                wm_rot[y2] = [a_s, h0]
            # Plus q - 1 isolated duplicate spots of h0 to match multiplicity q of {h0, x} at h0!
            iso_spots = [("iso_h0", j) for j in range(q - 1)]
            for isp in iso_spots:
                wm_vs.append(isp)
                wm_rot[isp] = []
            verify_planar_rotation_system(wm_vs, wm_es, wm_rot)


def verify_section4_structural_barriers():
    verify_proposition4_part1()
    verify_proposition4_part2()


def main():
    print("Running standalone verification for homological-degree-one-peeling-and-sub-two-sevenths-seed-bound.md ...")
    complexes = verify_section1_order_free_decoding_and_peeling()
    print("  [PASS] Section 1: Order-free 2-bootstrap decoding, unnamed port-implication round-trip, & homological peeling")
    verify_section2_degree_stratified_quotient_bounds(complexes)
    print("  [PASS] Section 2: Lemma 2 cross-degree lower bound, ear order (Prop 1), greedy 2-step order (Prop 2), & Theorem 2")
    verify_section3_planar_contraction_and_ln2_series(complexes)
    print("  [PASS] Section 3: Inductive planar contraction (Lemma 3), cutoff-free ln(2) series (Prop 3), finite-S Q-certificates, & Theorem 3")
    verify_section4_structural_barriers()
    print("  [PASS] Section 4: Order-free 2/7 scalar-edge-count barrier (Prop 4(1)) & rational H_1=0 cross-degree sharpness (Prop 4(2))")
    gamma_val = 56.0 * (3.0 + 64.0 * math.log(2.0)) / (285.0 + 12992.0 * math.log(2.0))
    print(f"ALL {CHECKS_PASSED} EXACT CHECKS PASSED! (gamma_inf = 56(3 + 64 ln 2)/(285 + 12992 ln 2) = {gamma_val:.12f} < 2/7 = {2.0/7.0:.12f})")


if __name__ == "__main__":
    main()
