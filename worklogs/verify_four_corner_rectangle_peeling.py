#!/usr/bin/env python3
"""Material rectangle returns for the four-corner K4,4 voltage family.

No free reduction is used. Each row records the physical cover edges
visited by one entire elementary-rectangle elevation. A peeling success
is a sufficient geometric sphere certificate from the rectangle note;
failure is only failure of the chosen spanning-tree certificate.
"""

from collections import Counter
from itertools import permutations
import argparse
import json
import random
from pathlib import Path


def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def compose(p, q):
    """p after q."""
    return tuple(p[q[i]] for i in range(len(p)))


class DSU:
    def __init__(self, n):
        self.p = list(range(n))

    def find(self, a):
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]
            a = self.p[a]
        return a

    def join(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        self.p[b] = a
        return True


def rectangle_model(corners, corner_priority=(0, 1, 2, 3)):
    n = len(corners[0])
    identity = tuple(range(n))
    corner_positions = [(0, 0), (0, 3), (3, 0), (3, 3)]
    voltage = {(a, b): identity for a in range(4) for b in range(4)}
    voltage.update(zip(corner_positions, corners))
    inverses = {e: inverse(p) for e, p in voltage.items()}
    edge_ids = {(a, b, s): (4 * a + b) * n + s
                for a in range(4) for b in range(4) for s in range(n)}
    endpoints = {}
    for (a, b, s), edge in edge_ids.items():
        endpoints[edge] = (b * n + s, (4 + a) * n + voltage[a, b][s])
    dsu = DSU(8 * n)
    # Fixed ordinary base tree, repeated in every sheet, followed by
    # ordinary pivots, then a requested order of the four corner types.
    ordinary = [e for e in voltage if e not in corner_positions]
    edge_order = [edge_ids[a, b, s] for a, b in ordinary for s in range(n)]
    edge_order += [edge_ids[*corner_positions[k], s]
                   for k in corner_priority for s in range(n)]
    tree = set()
    for edge in edge_order:
        if dsu.join(*endpoints[edge]):
            tree.add(edge)
    connected = len({dsu.find(v) for v in range(8 * n)}) == 1
    rows = []
    by_type = Counter()
    for a in range(4):
        for b in range(4):
            steps = [((a, b), -1), (((a + 1) % 4, b), 1),
                     (((a + 1) % 4, (b + 1) % 4), -1),
                     ((a, (b + 1) % 4), 1)]
            unseen = set(range(n))
            while unseen:
                start = min(unseen)
                sheet = start
                physical = []
                path_vertices = []
                while True:
                    assert sheet in unseen
                    unseen.remove(sheet)
                    current_vertex = (4 + a) * n + sheet
                    for (u, v), direction in steps:
                        if direction == 1:
                            source = sheet
                            edge = edge_ids[u, v, source]
                            nxt = voltage[u, v][sheet]
                            expected, target = endpoints[edge]
                        else:
                            source = inverses[u, v][sheet]
                            edge = edge_ids[u, v, source]
                            nxt = source
                            target, expected = endpoints[edge]
                        assert current_vertex == expected
                        path_vertices.append(current_vertex)
                        physical.append(edge)
                        current_vertex = target
                        sheet = nxt
                    assert current_vertex == (4 + a) * n + sheet
                    if sheet == start:
                        break
                # Every elevation of a simple base rectangle is a simple
                # cycle in its graph cover, not just an abelian word.
                assert len(set(physical)) == len(physical)
                assert len(set(path_vertices)) == len(path_vertices)
                rows.append({"type": (a, b), "start": start,
                             "edges": tuple(physical), "sheet_length": len(physical) // 4})
                by_type[a, b] += 1
    assert sum(len(row["edges"]) for row in rows) == 64 * n
    assert all(sum(edge in row["edges"] for row in rows) == 4 for edge in endpoints)
    return {"degree": n, "vertices": 8 * n, "edges": 16 * n,
            "connected": connected, "tree": tree, "rows": rows,
            "type_cycles": by_type, "endpoints": endpoints}


def gf2_rank(rows, cotree):
    columns = {edge: i for i, edge in enumerate(sorted(cotree))}
    pivots = {}
    for row in rows:
        value = 0
        for edge in row["edges"]:
            if edge in columns:
                value ^= 1 << columns[edge]
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return len(pivots)


def certificate(model):
    assert model["connected"]
    n = model["degree"]
    known = set(model["tree"])
    assert len(known) == 8 * n - 1
    pending = set(range(len(model["rows"])))
    additions = []
    while True:
        changed = False
        for i in sorted(pending):
            row = model["rows"][i]
            unknown = set(row["edges"]) - known
            if len(unknown) == 1:
                edge = unknown.pop()
                assert row["edges"].count(edge) == 1
                additions.append((i, edge))
                known.add(edge)
                pending.remove(i)
                changed = True
                break
        if not changed:
            break
    cotree = set(model["endpoints"]) - model["tree"]
    rank = gf2_rank(model["rows"], cotree)
    if len(known) == 16 * n:
        assert len(additions) == 8 * n + 1 and rank == 8 * n + 1
        # Independent backward audit of the actual cancellation order.
        later = []
        for i, edge in additions:
            assert all(edge not in model["rows"][j]["edges"] for j in later)
            later.append(i)
    return {"peels": len(known) == 16 * n,
            "cancelled_handles": len(additions), "required_handles": 8 * n + 1,
            "mod2_deficit": 8 * n + 1 - rank,
            "third_cusps": len(model["rows"]),
            "selected_itinerary_length": sum(len(model["rows"][i]["edges"]) for i, _ in additions)}


def schemes(p, q):
    identity = tuple(range(len(p)))
    ip, iq = inverse(p), inverse(q)
    return {
        "opposite": (p, identity, identity, q),
        "adjacent": (p, q, identity, identity),
        "row_pairs": (p, p, q, q),
        "column_pairs": (p, q, p, q),
        "diagonal_pairs": (p, q, q, p),
        "diagonal_inverse": (p, q, iq, ip),
        "product_one_zero": (p, q, identity, compose(q, ip)),
        "product_same_middle": (p, q, q, compose(compose(q, ip), q)),
        "product_swap": (p, q, compose(p, q), compose(q, p)),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-degree", type=int, default=6)
    parser.add_argument("--random-triples", type=int, default=100)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    output = {}
    for n in range(2, args.max_degree + 1):
        p = tuple((i + 1) % n for i in range(n))
        counts = {}
        for q in permutations(range(n)):
            for name, assignment in schemes(p, q).items():
                data = counts.setdefault(name, Counter())
                result = certificate(rectangle_model(assignment))
                data["inputs"] += 1
                data["peels"] += result["peels"]
                data["full_mod2_rank"] += result["mod2_deficit"] == 0
                data["max_mod2_deficit"] = max(data["max_mod2_deficit"], result["mod2_deficit"])
        rng = random.Random(4100 + n)
        for _ in range(args.random_triples):
            q, r = list(range(n)), list(range(n))
            rng.shuffle(q)
            rng.shuffle(r)
            q, r = tuple(q), tuple(r)
            for name, assignment in {
                "independent_product": (p, q, r, compose(compose(q, inverse(p)), r)),
                "independent_zero": (p, q, r, tuple(range(n))),
            }.items():
                data = counts.setdefault(name, Counter())
                result = certificate(rectangle_model(assignment))
                data["inputs"] += 1
                data["peels"] += result["peels"]
                data["full_mod2_rank"] += result["mod2_deficit"] == 0
                data["max_mod2_deficit"] = max(data["max_mod2_deficit"], result["mod2_deficit"])
        output[n] = {name: dict(c) for name, c in counts.items()}
    text = json.dumps(output, indent=2, sort_keys=True)
    if args.output:
        args.output.write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
