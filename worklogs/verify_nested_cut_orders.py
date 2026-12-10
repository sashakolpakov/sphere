"""Finite checks for orders retained by nested material sphere cuts.

Uses the existing literal packet-table constructor.  Independently reads the
cut-equator graph, checks cut independence, anonymizes its cap vertices, and
counts reduced records and their exact source-witness fibres.

This checks slot and incidence tables, not native tetrahedra or recognition.
Run: python3 -B worklogs/verify_nested_cut_orders.py --max-stations 7
"""

import argparse
from collections import Counter, defaultdict
from itertools import combinations, permutations
from math import comb, factorial
from random import Random

from verify_sparse_return_packets import A, B, packet_case


def inverse(p):
    return {y: x for x, y in p.items()}


def cycles(p):
    seen, result = set(), []
    for start in p:
        if start in seen:
            continue
        cycle, x = [], start
        while x not in seen:
            seen.add(x)
            cycle.append(x)
            x = p[x]
        assert x == start
        result.append(cycle)
    return result


class DSU:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def join(self, x, y):
        self.parent[self.find(x)] = self.find(y)

    def connected(self):
        return len({self.find(x) for x in self.parent}) == 1


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            bit = row.bit_length() - 1
            if bit in pivots:
                row ^= pivots[bit]
            else:
                pivots[bit] = row
                break
    return len(pivots)


def intersection_rows(table, m):
    circle, sigma = table["circle"], table["sigma"]
    pos = {slot: i for i, slot in enumerate(circle)}
    si = inverse(sigma)
    rows = []
    for i in range(m):
        inside = set()
        for role in (0, 1):
            a, b = pos[role, i, A], pos[role, i, B]
            inside.update((a + j) % len(circle)
                          for j in range(1, (b - a) % len(circle)))
        mask = 0
        for j in range(m):
            target = (1, j, 0)
            source = si[target]
            mask |= int((pos[source] in inside) !=
                        (pos[target] in inside)) << j
        rows.append(mask)
    return rows


def cap(side, station):
    return 2 * station + (side == "V")


def interval_graph(table, m):
    """Read consecutive actual intersection slots before naming any beads."""
    intersections = [slot for slot in table["circle"] if slot[2] in (A, B)]
    edges = []
    for start, end in zip(intersections, intersections[1:] + intersections[:1]):
        role, i, key = start
        erole, j, ekey = end
        tail = cap("V" if key == A else "U", i)
        head = cap("U" if ekey == A else "V", j)
        if role == 0 and key == B and erole == 1 and ekey == A:
            kind = "direct"
        elif role == 0 and key == A and erole == 0 and ekey == A:
            kind = "ascending"
        elif role == 1 and key == B and erole == 0 and ekey == B:
            kind = "descending"
        elif role == 1 and key == B and erole == 0 and ekey == A:
            kind = "wrap"
        elif role == 1 and key == A and erole == 1 and ekey == B:
            kind = "tiny"
        else:
            assert role == erole == 0 and key == A and ekey == B
            kind = "end"
        edges.append((kind, tail, head))
    assert len(edges) == 4 * m
    return edges


def expected_graph(lam):
    m, rho = len(lam), inverse(lam)
    edges = [("direct", cap("U", i), cap("U", rho[i])) for i in range(m)]
    edges += [("ascending", cap("V", i), cap("U", i + 1))
              for i in range(m - 1)]
    edges += [("descending", cap("U", rho[i]), cap("V", i - 1))
              for i in range(1, m)]
    edges += [("wrap", cap("U", rho[0]), cap("U", 0))]
    edges += [("tiny", cap("V", i), cap("V", i)) for i in range(m)]
    edges += [("end", cap("V", m - 1), cap("V", m - 1))]
    return edges


def canonical_record(lam, successor, first, last):
    """Exact rooted isomorphism code for two named partial permutations."""
    previous = inverse(successor)
    functions = (lam, inverse(lam), successor, previous)
    order, labels = [first], {first: 0}
    for v in order:
        for operation in functions:
            w = operation.get(v)
            if w is not None and w not in labels:
                labels[w] = len(order)
                order.append(w)
    assert set(order) == set(lam)
    return (labels[last],
            tuple(tuple(-1 if operation.get(v) is None
                        else labels[operation[v]] for operation in functions)
                  for v in order))


def decode_material_graph(edges, paired_seams, terminal_pair):
    """The pairs are supplied only for the residual marked sphere components."""
    rho = {u: v for kind, u, v in edges if kind == "direct"}
    assert set(rho) == set(rho.values())
    ascending = {u: v for kind, u, v in edges if kind == "ascending"}
    wraps = [v for kind, _, v in edges if kind == "wrap"]
    assert len(wraps) == 1
    first = wraps[0]
    outer = set(rho)
    last, = outer.intersection(terminal_pair)
    successor = {}
    for pair in paired_seams:
        old, = outer.intersection(pair)
        inner, = set(pair) - outer
        assert old not in successor
        successor[old] = ascending[inner]
    return canonical_record(inverse(rho), successor, first, last)


def check(max_stations):
    rng = Random(731904)
    comparisons = packet_tables = accepted_witnesses = 0
    degrees = []
    for m in range(1, max_stations + 1):
        fibres = defaultdict(Counter)
        old_circle = tuple([(0, i, A) for i in range(m)] +
                           [(0, i, j) for i in reversed(range(m)) for j in (B, 0)])
        for values in permutations(range(m)):
            lam = dict(enumerate(values))
            table = {}
            _, noncrossing = packet_case(values, [], old_circle, table)
            assert noncrossing
            rows = intersection_rows(table, m)
            assert rows == [sum(int((j > i) != (lam[j] > i)) << j
                                for j in range(m)) for i in range(m)]
            graph = interval_graph(table, m)
            assert Counter(graph) == Counter(expected_graph(lam))
            packet_tables += 1
            cs = cycles(lam)
            c, r = len(cs), m - len(cs)
            owner = {x: i for i, cycle in enumerate(cs) for x in cycle}
            assert binary_rank(rows) == r and rows[-1] == 0
            anonymous = list(range(2 * m))
            rng.shuffle(anonymous)
            renamed_graph = [(kind, anonymous[u], anonymous[v])
                             for kind, u, v in graph]
            terminal = (anonymous[cap("U", m - 1)], anonymous[cap("V", m - 1)])
            for seams in combinations(range(m - 1), c - 1):
                quotient = DSU(range(c))
                for i in seams:
                    quotient.join(owner[i], owner[i + 1])
                tree = quotient.connected()
                cuts = [rows[i] for i in range(m - 1) if i not in seams]
                assert (binary_rank(cuts) == r) == tree
                incidence = DSU(range(2 * m))
                for _, u, v in graph:
                    incidence.join(u, v)
                for i in (*seams, m - 1):
                    incidence.join(cap("U", i), cap("V", i))
                assert incidence.connected() == tree
                comparisons += 1
                if not tree:
                    continue
                successor = {i: i + 1 for i in seams}
                expected = canonical_record(lam, successor, 0, m - 1)
                pairs = [(anonymous[cap("U", i)], anonymous[cap("V", i)])
                         for i in seams]
                assert decode_material_graph(renamed_graph, pairs, terminal) == expected
                fibres[r][expected] += 1
                accepted_witnesses += 1
        summary = []
        for r, counts in sorted(fibres.items()):
            expected_fibre = factorial(r - 1) if r else 1
            assert set(counts.values()) == {expected_fibre}
            expected_count = comb(m - 1, r - 1) * comb(m + r, 2 * r + 1) if r else 1
            assert len(counts) == expected_count
            summary.append(dict(cuts=r, records=len(counts),
                                source_witnesses=sum(counts.values()),
                                fibre=expected_fibre))
        degrees.append(dict(stations=m, by_cut_rank=summary))
    return dict(packet_tables=packet_tables, independence_comparisons=comparisons,
                accepted_source_witnesses=accepted_witnesses,
                degrees=degrees, result="PASS")


if __name__ == "__main__":
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-stations", type=int, default=7, choices=range(1, 9))
    args = parser.parse_args()
    print(json.dumps(check(args.max_stations), indent=2))
