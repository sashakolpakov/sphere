"""Check cross labels by actual orbit tables and binary subspaces.

Run python3 -B worklogs/verify_cross_label_components.py.
"""

from collections import Counter
from itertools import combinations, permutations
from random import Random


def rank(vectors):
    basis = {}
    for x in vectors:
        while x:
            bit = x.bit_length() - 1
            if bit not in basis:
                basis[bit] = x
                break
            x ^= basis[bit]
    return len(basis)


class Forest:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}
        self.count = len(self.parent)

    def root(self, i):
        while self.parent[i] != i:
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i

    def join(self, u, v):
        x, y = self.root(u), self.root(v)
        if x == y:
            return False
        self.parent[x] = y
        self.count -= 1
        return True


def cycle_basis(n, edges):
    """Binary nullspace basis in the original Schreier edge numbering."""
    pivots = {}
    for j, (u, v) in edges:
        boundary, chain = (1 << u) ^ (1 << v), 1 << j
        while boundary:
            bit = boundary.bit_length() - 1
            if bit not in pivots:
                pivots[bit] = boundary, chain
                break
            b, c = pivots[bit]
            boundary ^= b
            chain ^= c
        if not boundary:
            yield chain
    assert len(pivots) < n


def named_orbits(colors):
    n = len(colors[0])
    colored_edges = []
    for color, p in zip("ABCD", colors, strict=True):
        assert len(p) == n and all(i != j and p[j] == i for i, j in enumerate(p))
        colored_edges.extend((color, i, j) for i, j in enumerate(p) if i < j)
    orbits = {}
    cycles = {}
    for size in (0, 1, 2):
        for names in combinations("ABCD", size):
            tag = "".join(names)
            forest = Forest(range(n))
            for color, i, j in colored_edges:
                if color not in tag:
                    forest.join(i, j)
            labels = [(tag, forest.root(i)) for i in range(n)]
            orbits[tag] = labels
            if size == 2:
                for k, (color, i, j) in enumerate(colored_edges):
                    if color not in tag:
                        assert labels[i] == labels[j]
                        name = labels[i]
                        cycles[name] = cycles.get(name, 0) | (1 << k)
                counts = Counter(labels)
                assert all(cycles[x].bit_count() == s for x, s in counts.items())
    assert len(set(orbits[""])) == 1
    n1 = sum(len(set(orbits[s])) for s in "ABCD")
    assert len(cycles) == n + n1
    return orbits, cycles, colored_edges


def omitted(orbits, pair, rng):
    x, y = pair
    labels = list(set(orbits[x] + orbits[y]))
    endpoints = {}
    for name, u, v in zip(orbits[pair], orbits[x], orbits[y], strict=True):
        assert endpoints.setdefault(name, (u, v)) == (u, v)
    order = list(endpoints)
    rng.shuffle(order)
    forest = Forest(labels)
    free = {name for name in order if not forest.join(*endpoints[name])}
    assert forest.count == 1
    return free


LINKS = {
    "A": ("BC", "CD", "BD"),
    "B": ("AD", "CD", "AC"),
    "C": ("AB", "AD", "BD"),
    "D": ("AB", "BC", "AC"),
}


def check(colors, rng, split):
    n = len(colors[0])
    orbits, cycles, colored = named_orbits(colors)
    a, b = (omitted(orbits, s, rng) for s in ("AC", "BD"))
    free = a | b
    cross = {x for x in cycles if x[0] not in ("AC", "BD")}
    full, kept = Forest(cross), Forest(cross)
    stars = dict.fromkeys(cross, 0)
    deleted = []
    for i, (color, u, v) in enumerate(colored):
        tags = LINKS[color]
        x, y, control = [orbits[s][u] for s in tags]
        assert [x, y, control] == [orbits[s][v] for s in tags]
        full.join(x, y)
        stars[x] |= 1 << i
        stars[y] |= 1 << i
        if control in free:
            deleted.append((i, (u, v)))
        else:
            kept.join(x, y)
    assert full.count == 1 and all(stars[x] == cycles[x] for x in cross)

    # Build J from chamber incidences without referring to the deleted graph.
    incidence = Forest(free)
    joint = []
    both_tree = 0
    for x, y in zip(orbits["AC"], orbits["BD"], strict=True):
        if x in a and y in b:
            incidence.join(x, y)
            joint.append((x, y))
        both_tree += x not in a and y not in b
    beta = len(joint) - len(free) + incidence.count
    if split is not None:
        m = (2, 3, 4)[split]
        assert len(a) == len(b) == m
        assert len(joint) == (3 * m if split == 0 else 2 * m + both_tree)
        assert kept.count >= 2
        if split == 0:
            assert incidence.count == 1 and kept.count == 4

    u = list(stars.values())
    l0 = list(cycle_basis(n, deleted))
    assert rank(u) == len(cross) - 1
    assert rank(l0) == len(l0) == len(free) + beta
    assert rank(u + l0) == rank(u + l0 + list(cycles.values()))
    h = n + 1 - rank(cycles.values())
    e = n + 1 - rank(u + l0)
    assert 0 <= e <= h
    assert kept.count == 1 + beta + e
    return h, e, kept.count, len(joint) > len(set(joint)), not free


def flags(k):
    # Adjacent swaps on all orders of five symbols, or a single
    # four-symbol packet with two explicitly paired sets of orders.
    orders = list(permutations(range(k)))
    index = {x: i for i, x in enumerate(orders)}
    transitions = ((1, 0, 2, 3), (1, 0, 2, 3), (1, 2, 3, 0), (3, 0, 1, 2))

    def move(p, j):
        if k == 4 and j == 3:
            return tuple(transitions[p[3]][x] for x in p)
        return p[:j] + (p[j + 1], p[j]) + p[j + 2 :]

    return [tuple(index[move(p, j)] for p in orders) for j in range(4)]


def main():
    rng = Random(132)
    examples = {
        "digons": [(1, 0)] * 4,
        "binary quotient": [tuple(i ^ j for i in range(8)) for j in (1, 2, 4, 7)],
        "one packet": flags(4),
        "five packets": flags(5),
    }
    raw, _, _ = named_orbits(examples["one packet"])
    assert [len(set(raw[t])) for t in "ABCD"] == [1, 2, 2, 1]
    assert [len(set(raw[t])) for t in ("AB", "AC", "AD", "BC", "BD", "CD")] == [
        4,
        6,
        4,
        6,
        6,
        4,
    ]
    for name, p in examples.items():
        data = set()
        for split, order in enumerate([(3, 0, 2, 1), (0, 1, 3, 2), (0, 1, 2, 3)]):
            for _ in range(8):
                data.add(
                    check(
                        [p[i] for i in order],
                        rng,
                        split if name == "one packet" else None,
                    )
                )
        assert {v[0] for v in data} == {int(name == "binary quotient")}
        if name == "digons":
            assert all(v[4] for v in data)
        if name == "one packet":
            assert any(v[3] for v in data)
        print(name, "defect and component counts", sorted({v[:3] for v in data}))


if __name__ == "__main__":
    main()
