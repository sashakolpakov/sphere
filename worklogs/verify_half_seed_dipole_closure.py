#!/usr/bin/env python3
"""Construct and check sharp half-size bootstrap seeds.

Run this file with Python 3; only the standard library is required.
Optionally pass --pr-verifier PATH to run the exact PR #1 fixtures with
the new F2 finder and an additional half-bound assertion on every encoded
mod-two table. The optional file is pinned by SHA256 to PR commit
efcbf7d16812a0e683c68728a9d65bc6f492d2e6; it is never edited.

The all-size mathematical proof is separate. Exhaustive checks below are
finite tests of the implementation, not a proof of the theorem or a
native realizability claim for its sharp abstract hypergraphs.

Closure and PR interoperability are adapted from PR #1's
verify_dipole_cycle_closure_bound.py. The shortest-cycle construction and
the connected-support-tree refinement are implemented independently here.
All checks remain enabled under python -O.
"""

from __future__ import annotations

import argparse
from collections import deque
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from pathlib import Path
import random
import types


PINNED_PR_SHA256 = "538c70fe6ef24c9aab1bec41903785dfc6f34f50b2ecf84bfaff01bf52651ceb"


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def normalize(vertices, edges):
    vertices = frozenset(vertices)
    edges = tuple(sorted({frozenset(e) for e in edges}, key=lambda e: tuple(sorted(e))))
    for e in edges:
        if len(e) not in (2, 3) or not e <= vertices:
            raise ValueError("Each support must have size 2 or 3 and lie in vertices")
    if set().union(*edges) != set(vertices):
        raise ValueError("Isolated vertices are outside the nonzero-row hypotheses")
    return vertices, edges


def closure(seed, edges):
    known = set(seed)
    while True:
        old_size = len(known)
        for e in edges:
            missing = e - known
            if len(missing) == 1:
                known.update(missing)
        if len(known) == old_size:
            return known


def components(vertices, edges):
    incident = {v: [] for v in vertices}
    for i, e in enumerate(edges):
        for v in e:
            incident[v].append(i)
    unseen = set(vertices)
    while unseen:
        start = min(unseen)
        vv, ee = {start}, set()
        queue = deque([start])
        while queue:
            for i in incident[queue.popleft()]:
                if i in ee:
                    continue
                ee.add(i)
                for v in edges[i] - vv:
                    vv.add(v)
                    queue.append(v)
        unseen.difference_update(vv)
        yield frozenset(vv), tuple(edges[i] for i in sorted(ee))


def shortest_incidence_cycle(vertices, edges):
    """Return the shortest simple incidence cycle, with explicit third vertices.

    Delete one incidence edge at a time and run BFS between its endpoints.
    A shortest surviving path plus that deleted edge gives a cycle; minimizing
    over all incidence edges is an exact shortest-cycle algorithm.
    """
    labels = sorted(vertices)
    position = {v: i for i, v in enumerate(labels)}
    n = len(labels)
    adjacency = [[] for _ in range(n + len(edges))]
    for i, e in enumerate(edges):
        for v in sorted(e):
            a, b = position[v], n + i
            adjacency[a].append(b)
            adjacency[b].append(a)
    best = None
    for start in range(n):
        for finish in adjacency[start]:
            parent = {start: None}
            queue = deque([start])
            while queue and finish not in parent:
                u = queue.popleft()
                for v in adjacency[u]:
                    if (u == start and v == finish) or (u == finish and v == start):
                        continue
                    if v not in parent:
                        parent[v] = u
                        queue.append(v)
            if finish not in parent:
                continue
            path = []
            u = finish
            while u is not None:
                path.append(u)
                u = parent[u]
            path.reverse()
            if best is None or len(path) < len(best):
                best = path
            if len(best) == 4:  # Minimum in a simple bipartite graph.
                break
        if best is not None and len(best) == 4:
            break
    if best is None:
        return None
    check(len(best) % 2 == 0 and len(best) >= 4, "Invalid incidence-cycle length")
    check(len(best) == len(set(best)), "Cycle repeats an incidence node")
    cycle_vertices = [labels[x] for x in best[::2]]
    cycle_edges = [edges[x - n] for x in best[1::2]]
    check(len(cycle_edges) == len(set(cycle_edges)), "Cycle repeats a support")
    thirds = []
    for i, e in enumerate(cycle_edges):
        pair = {cycle_vertices[i], cycle_vertices[(i + 1) % len(cycle_vertices)]}
        check(pair <= e and len(e) == 3, "Expected a triple-only Berge cycle")
        third = e - pair
        check(len(third) == 1, "Triple has no unique third vertex")
        thirds.extend(third)
    # These guards are the substantive shortest-cycle implications. A mere
    # arbitrary cycle does not suffice, especially with repeated third vertices.
    check(not set(thirds) & set(cycle_vertices), "Shortest cycle has an interior chord")
    check(len(thirds) == len(set(thirds)), "Shortest cycle has repeated outside thirds")
    return {"vertices": cycle_vertices, "edges": [sorted(e) for e in cycle_edges],
            "thirds": thirds, "length": len(best)}


def find_seed(vertices, edges):
    """Return seeds plus certificates for any nonisolated {2,3} support system.

    Repeated supports are deliberately deduplicated: they do not change closure.
    A triple-only incidence-tree component has exact budget ceil(v/2);
    every other component has budget floor(v/2).
    """
    vertices, edges = normalize(vertices, edges)
    seeds, certificates = set(), []
    for vv, ee in components(vertices, edges):
        pair = next((e for e in ee if len(e) == 2), None)
        cycle = None
        if pair is not None:
            initial, kind = {min(pair)}, "pair"
        else:
            cycle = shortest_incidence_cycle(vv, ee)
            if cycle is not None:
                initial, kind = set(cycle["vertices"]), "cycle"
            else:
                check(3 * len(ee) == len(vv) + len(ee) - 1,
                      "Connected acyclic incidence graph must be a tree")
                initial, kind = set(sorted(ee[0])[:2]), "triple_tree"
        local = set(initial)
        known = closure(local, ee)
        if kind != "triple_tree":
            check(2 * len(local) <= len(known), "Initial half-budget failed")
        steps = []
        while known != set(vv):
            touch = next((e for e in ee if e & known and e - known), None)
            check(touch is not None, "Connected component has no touching support")
            missing = touch - known
            check(len(missing) in (1, 2), "Touching support introduces too many vertices")
            added_seed = None
            before = len(known)
            if len(missing) == 2:
                added_seed = min(missing)
                local.add(added_seed)
                known.add(added_seed)
            known = closure(known, ee)
            check(len(known) - before >= (2 if added_seed is not None else 1),
                  "A paid extension did not reveal two new vertices")
            steps.append({"edge": sorted(touch), "seed": added_seed,
                          "new_vertices": len(known) - before})
        budget = (len(vv) + (kind == "triple_tree")) // 2
        check(len(local) <= budget, "Component seed budget exceeded")
        if kind == "triple_tree":
            check(len(local) == len(vv) - len(ee) == budget,
                  "Triple-tree lower bound must be attained exactly")
        seeds.update(local)
        certificates.append({"kind": kind, "vertices": sorted(vv),
                             "support_count": len(ee), "initial": sorted(initial),
                             "cycle": cycle, "steps": steps,
                             "seeds": sorted(local), "budget": budget})
    check(closure(seeds, edges) == set(vertices), "Returned seeds do not close")
    check(len(seeds) <= (2 * len(vertices)) // 3, "Universal rational bound failed")
    return seeds, certificates


def f2_rank(vertices, edges):
    index = {v: i for i, v in enumerate(sorted(vertices))}
    basis = {}
    for e in edges:
        x = sum(1 << index[v] for v in e)
        while x:
            pivot = x.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = x
                break
            x ^= basis[pivot]
    return len(basis)


def find_f2_hypergraph_seed(vertices, edges):
    vertices, edges = normalize(vertices, edges)
    check(f2_rank(vertices, edges) == len(vertices), "Input does not have full F2 rank")
    seed, certificates = find_seed(vertices, edges)
    check(all(c["kind"] != "triple_tree" for c in certificates),
          "A full-rank mod-two component cannot be a triple-support tree")
    check(len(seed) <= len(vertices) // 2, "Sharp half bound failed")
    return seed


def rational_rank(columns, row_count):
    basis = {}
    for column in columns:
        x = list(map(Fraction, column))
        check(len(x) == row_count, "Wrong matrix column length")
        for pivot in sorted(basis):
            if x[pivot]:
                factor = x[pivot]
                x = [a - factor * b for a, b in zip(x, basis[pivot])]
        pivot = next((i for i, a in enumerate(x) if a), None)
        if pivot is not None:
            scale = x[pivot]
            basis[pivot] = [a / scale for a in x]
    return len(basis)


def check_rational_matrix(columns, row_count, distinct_supports=False):
    check(rational_rank(columns, row_count) == row_count, "Matrix lacks full Q rank")
    supports = [frozenset(i for i, x in enumerate(col) if x)
                for col in columns if any(col)]
    if distinct_supports:
        check(len(set(supports)) == len(supports), "Columns repeat supports")
    seeds, certificates = find_seed(range(row_count), supports)
    if distinct_supports:
        check(all(c["kind"] != "triple_tree" for c in certificates),
              "Full Q rank with distinct supports cannot have a support-tree component")
        check(len(seeds) <= row_count // 2, "Distinct-support Q half bound failed")
    return seeds, certificates


def minimum_seed_size(vertices, edges):
    labels = sorted(vertices)
    for size in range(len(labels) + 1):
        for seed in combinations(labels, size):
            if closure(seed, edges) == set(vertices):
                return size
    raise AssertionError("Seeding all vertices must close")


def exhaustive_checks():
    checked = full_rank = tree_components = 0
    for mixed, maximum in ((False, 5), (True, 4)):
        for n in range(2, maximum + 1):
            vertices = set(range(n))
            stock = [frozenset(e) for size in ((2, 3) if mixed else (3,))
                     for e in combinations(range(n), size)]
            for mask in range(1 << len(stock)):
                edges = [e for i, e in enumerate(stock) if mask >> i & 1]
                if set().union(*edges) != vertices:
                    continue
                seeds, certs = find_seed(vertices, edges)
                optimum = minimum_seed_size(vertices, edges)
                check(optimum <= len(seeds) <= sum(c["budget"] for c in certs),
                      "Finite optimum or certificate comparison failed")
                a = sum(c["kind"] == "triple_tree" for c in certs)
                check(len(seeds) <= (n + a) // 2, "Refined support-tree bound failed")
                tree_components += a
                if f2_rank(vertices, edges) == n:
                    check(len(find_f2_hypergraph_seed(vertices, edges)) <= n // 2,
                          "Exhaustive full-rank half check failed")
                    full_rank += 1
                checked += 1
    check((checked, full_rank) == (1952, 1266), "Exhaustive fixture inventory changed")
    return {"systems": checked, "full_F2_rank_systems": full_rank,
            "triple_tree_components": tree_components,
            "scope": "all triples through 5 vertices; all {2,3} supports through 4"}


def structural_checks():
    # A shortest six-cycle, whose three free thirds must all be distinct.
    loose = [frozenset(e) for e in ((0, 1, 3), (1, 2, 4), (2, 0, 5))]
    cycle = shortest_incidence_cycle(set(range(6)), tuple(loose))
    check(cycle is not None and cycle["length"] == 6, "Six-cycle guard fixture failed")
    check(len(find_seed(range(6), loose)[0]) == 3, "Loose-cycle seed count failed")

    # Shared-pair shortest four-cycle and repeated outside-third shortcut.
    shared = [frozenset(e) for e in ((0, 1, 2), (0, 1, 3))]
    check(shortest_incidence_cycle(range(4), shared)["length"] == 4,
          "Shared-pair cycle fixture failed")
    shortcut = [frozenset(e) for e in ((0, 1, 3), (1, 2, 3), (2, 0, 5))]
    check(shortest_incidence_cycle({0, 1, 2, 3, 5}, shortcut)["length"] == 4,
          "Repeated third must force selection of a shorter cycle")

    # Linear full-rank triples: no shared pair, so the first cycle has length 6.
    for n in (8, 16, 32):
        linear = [frozenset((i, (i + 1) % n, (i + 3) % n)) for i in range(n)]
        check(all(len(a & b) <= 1 for a, b in combinations(linear, 2)),
              "Circulant fixture is not linear")
        check(shortest_incidence_cycle(range(n), linear)["length"] == 6,
              "Linear full-rank fixture did not exercise a six-cycle")
        check(len(find_f2_hypergraph_seed(range(n), linear)) <= n // 2,
              "Linear full-rank half bound failed")

    # Connected triple-support trees, including actual full-rank signed matrices.
    for q in range(1, 7):
        n = 2 * q + 1
        edges = [frozenset((2 * i, 2 * i + 1, 2 * i + 2)) for i in range(q)]
        seeds, certs = find_seed(range(n), edges + edges)
        check(len(seeds) == q + 1 and certs[0]["kind"] == "triple_tree",
              "Repeated-support tree exception failed")
        columns = []
        for edge in edges:
            labels = sorted(edge)
            for signs in ((1, 1, -1), (1, -1, 1), (-1, 1, 1)):
                col = [0] * n
                for v, sign in zip(labels, signs):
                    col[v] = sign
                columns.append(col)
        qseeds, _ = check_rational_matrix(columns, n)
        check(len(qseeds) == q + 1, "Full Q-rank support-tree exception not attained")

    for copies in range(1, 7):
        n = 4 * copies
        edges = [frozenset(4 * j + v for v in e) for j in range(copies)
                 for e in combinations(range(4), 3)]
        seeds = find_f2_hypergraph_seed(range(n), edges)
        check(len(seeds) == 2 * copies, "K4 triple-block sharpness failed")
        columns = [[int(i in e) for i in range(n)] for e in edges]
        check(len(check_rational_matrix(columns, n, True)[0]) == 2 * copies,
              "Distinct-support Q sharpness failed")
        if copies <= 2:
            check(minimum_seed_size(set(range(n)), edges) == 2 * copies,
                  "K4 minimum is not half")

        qn = 3 * copies
        columns = []
        for j in range(copies):
            for signs in ((1, 1, -1), (1, -1, 1), (-1, 1, 1)):
                col = [0] * qn
                col[3*j:3*j+3] = signs
                columns.append(col)
        check(len(check_rational_matrix(columns, qn)[0]) == 2 * copies,
              "Unrestricted Q two-thirds sharpness failed")

    # Mixed/disconnected components, sparse vertex names, and invalid inputs.
    mixed = [{-9, 10}, {10, 20, 30}, {30, 40, 50}, {101, 103, 107}]
    seeds, certs = find_seed(set().union(*mixed), mixed)
    check([c["kind"] for c in certs] == ["pair", "triple_tree"],
          "Mixed connected-component classification failed")
    check(len(seeds) == 5, "Mixed component fixture seed count failed")
    check(find_f2_hypergraph_seed(set(), []) == set(), "Empty system failed")
    for vertices, edges in (({0}, []), ({0, 1}, [{0}]), ({0, 1}, [{0, 2}])):
        try:
            find_seed(vertices, edges)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid support input was accepted")
    return {"loose_cycle_length": 6, "shared_pair_cycle_length": 4,
            "linear_full_rank_sizes": [8, 16, 32],
            "connected_Q_tree_sizes": [3, 5, 7, 9, 11, 13],
            "sharp_block_copies": 6}


def deterministic_stress_checks():
    rng = random.Random(20261209)
    checked = 0
    for n in (4, 8, 16, 30, 64):
        for _ in range(20):
            edges = []
            while f2_rank(range(n), edges) < n:
                edges.append(frozenset(rng.sample(range(n), rng.choice((2, 3)))))
            seeds = find_f2_hypergraph_seed(range(n), edges)
            check(len(seeds) <= n // 2 and closure(seeds, edges) == set(range(n)),
                  "Deterministic stress fixture failed")
            checked += 1
    return {"systems": checked, "maximum_vertices": 64, "random_seed": 20261209}


def check_visible_components(module, A, U, T, cycle_mask, mod2):
    """The graph from marked U-edges must locate the mates before their disclosure."""
    _, faces, face_of = module.compute_faces(A, U)
    graph = [set() for _ in faces]
    edges = [(x, y) for x, y in enumerate(U) if x < y]
    for active, (x, y) in zip(cycle_mask, edges, strict=True):
        if active:
            f, g = face_of[x], face_of[y]
            graph[f].add(g)
            graph[g].add(f)
    component = {}
    for f in range(len(faces)):
        if f in component:
            continue
        todo = [f]
        component[f] = f
        while todo:
            u = todo.pop()
            for v in graph[u]:
                if v not in component:
                    component[v] = f
                    todo.append(v)
    for x, y in enumerate(T):
        check(component[face_of[x]] == component[face_of[y]], "Mate outside visible component")
    if not mod2:
        return
    dip = {face_of[x]: min(face_of[x], face_of[y]) for x, y in enumerate(T) if x != y}
    parent = {}
    triples = []
    for packet in module.ut_components(U, T):
        if any(T[x] == x for x in packet):
            continue
        rows = [dip[face_of[x]] for x in packet if x < T[x]]
        check(len(rows) == 3, "Bad cycle triple")
        if len(set(rows)) == 3:
            triples.append(rows)
            continue
        child, = (v for v in set(rows) if rows.count(v) % 2)
        check(child not in parent, "Binary unit row used twice")
        parent[child] = next(v for v in rows if rows.count(v) >= 2)
    roots = set()
    for start in set(dip.values()):
        walk = []
        v = start
        while v in parent and v not in walk:
            walk.append(v)
            v = parent[v]
        roots.add(min(walk[walk.index(v):]) if v in walk else v)
    triple_count = {}
    for rows in triples:
        j = component[rows[0]]
        triple_count[j] = triple_count.get(j, 0) + 1
    for j in set(component.values()):
        num_seeds = sum(component[v] == j for v in roots)
        check(1 <= num_seeds <= 2 * triple_count.get(j, 0) + 1,
              "Functional components exceed the claimed seed budget")


def run_pr_fixtures(path):
    path = Path(path).resolve()
    source = path.read_bytes()
    digest = hashlib.sha256(source).hexdigest()
    check(digest == PINNED_PR_SHA256,
          f"PR verifier hash mismatch: expected {PINNED_PR_SHA256}, got {digest}")
    module = types.ModuleType("pinned_pr_dipole_verifier")
    module.__file__ = str(path)
    # Keep the imported PR's own assert statements active even under python -O.
    exec(compile(source, str(path), "exec", optimize=0), module.__dict__)
    for name in ("find_f2_hypergraph_seed", "encode_planar_dipole_table",
                 "verify_hypergraph_identities_and_sharpness",
                 "verify_roundtrip_and_nonnative_n3"):
        check(callable(getattr(module, name, None)), f"Missing PR API {name}")
    module.find_f2_hypergraph_seed = find_f2_hypergraph_seed
    old_encoder = module.encode_planar_dipole_table
    encoded = {"mod2": 0, "rational": 0}

    def stronger_encoder(A, U, T, mod2):
        result = old_encoder(A, U, T, mod2)
        check(len(A) % 12 == 0, "Invalid PR dart count")
        check_visible_components(module, A, U, T, result[0][1], mod2)
        if mod2:
            check(result[1] <= (len(A) // 12 + 1) // 2,
                  "PR unnamed encoder exceeds the new half bound")
        encoded["mod2" if mod2 else "rational"] += 1
        return result

    module.encode_planar_dipole_table = stronger_encoder
    module.verify_hypergraph_identities_and_sharpness()
    decoded, nonnative_mod2, nonnative_even = module.verify_roundtrip_and_nonnative_n3()
    check(encoded["mod2"] > 0, "PR fixtures did not exercise the half bound")
    return {"path": str(path), "sha256": digest, "decoded_tables": decoded,
            "nonnative_mod2": nonnative_mod2, "nonnative_even_Q": nonnative_even,
            "encoder_calls": encoded}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pr-verifier", type=Path,
                        help="optional exact pinned PR #1 verifier; no file is modified")
    args = parser.parse_args()
    report = {"structural": structural_checks(), "exhaustive": exhaustive_checks(),
              "stress": deterministic_stress_checks()}
    if args.pr_verifier is not None:
        report["pinned_PR_roundtrip"] = run_pr_fixtures(args.pr_verifier)
    report["status"] = "passed"
    report["scope"] = "constructive all-input guards and finite verification; not a topology census"
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
