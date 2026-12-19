"""Ordinary free bases of N_2 and N_3 made of based first returns.

Collapse a spanning tree. Each selected based return then has one occurrence
of a fresh letter, in either direction, and otherwise uses earlier letters.
Replacing the fresh letter by this word is an invertible free basis change.
We never need to conjugate by unknown non-tree letters or to cancel words.
"""

from verify_modular_regular_48 import BLUE, RED, SLOTS, regular
from verify_nine_quaternion_comparisons import SQUARES


def pivots(rows, tree):
    """Return (scan sizes, list of (row name, new edge)) in discovery order."""
    known = set(tree)
    sizes, choices = [], []
    while True:
        n = len(known)
        for name, row in rows.items():
            # Count occurrences with multiplicity before any reduction.
            missing = [e for e in row if e not in known]
            if len(missing) == 1:
                choices.append((name, missing[0]))
                known.add(missing[0])
        if n == len(known):
            return sizes, choices
        sizes.append(len(known) - n)


def two():
    # The eight b-edges at index zero form a forest on the 16 z-vertices.
    # Contract these as well, giving one vertex per quaternion coordinate.
    b, z, labels = regular()
    Z = tuple(z[i] for i in z)
    graph = set()
    for i, (s, k, p) in enumerate(SLOTS):
        q = SLOTS[b[i]][2]
        assert (p == q) == (k == 0)
        if k and s == 1:
            r, u = (p, q) if p in RED else (q, p)
            graph.add(RED[r] + BLUE[u])
    assert len(graph) == 16
    rows = {}
    for i, (s, k, p) in enumerate(SLOTS):
        if s != 1:
            continue
        # Rotated w = Z b z b z b changes sign, so exactly one + per return.
        j = i
        row = []
        for a in (Z, b, z, b, z, b) * 2:
            h = a[j]
            p, q = SLOTS[j][2], SLOTS[h][2]
            if p != q:
                r, u = (p, q) if p in RED else (q, p)
                row.append(RED[r] + BLUE[u])
            j = h
        assert i == j and labels[i] not in rows
        rows[labels[i]] = row
    assert len(rows) == 24
    tree = {e for e in graph if e[0] == "A" or e[1] == "0"}
    names = ["AB01", "AC01", "AC02", "AC03", "AD01", "AD03", "AD12", "BC03", "AB23"]
    sizes, choices = pivots({name: rows[name] for name in names}, tree)
    assert sizes == [9]
    assert [e for _, e in choices] == [
        "B1",
        "C1",
        "C2",
        "C3",
        "D1",
        "D3",
        "D2",
        "B3",
        "B2",
    ]
    assert tree | {e for _, e in choices} == graph
    return choices


def residual_two(choices):
    # Use rectangle orientation (i,u), -(j,u), (j,v), -(i,v).
    # Outside the tree, these are the original edges in the new basis.
    table = {
        "B1": [1],
        "B2": [-8, 4, -9],
        "B3": [-8, 4],
        "C1": [2],
        "C2": [3],
        "C3": [4],
        "D1": [5],
        "D2": [5, 7],
        "D3": [6],
    }

    def inverse(w):
        return [-x for x in reversed(w)]

    def reduce(w):
        out = []
        for x in w:
            if out and out[-1] == -x:
                out.pop()
            else:
                out.append(x)
        return out

    def cell(i, u):
        return table.get(i + u, [])

    basis = {name: k for k, (name, _) in enumerate(choices, 1)}
    residual = {}
    for (i, j), pairs in SQUARES.items():
        for u, v in pairs:
            name = i + j + u + v
            row = reduce(
                cell(i, u) + inverse(cell(j, u)) + cell(j, v) + inverse(cell(i, v))
            )
            if name in basis:
                # No cyclic reduction on the chosen based returns.
                assert row == [basis[name]]
                continue
            while len(row) > 1 and row[0] == -row[-1]:
                row = row[1:-1]
            assert 2 <= len(row) <= 6 and len(row) == len(set(map(abs, row)))
            residual[name] = row
    assert len(residual) == 15
    return residual


def three():
    # Right multiplication in the 1440-element matrix quotient from
    # first-return-divisors-in-the-modular-mother.md, modulo diagonal signs.
    def canonical(x, y):
        return min(
            tuple(s * a % 3 for a in x) + tuple(s * a % 5 for a in y) for s in (-1, 1)
        )

    def times(x, y):
        def ordinary(a, b):
            p, q, r, s = a
            t, u, v, w = b
            return p * t + q * v, p * u + q * w, r * t + s * v, r * u + s * w

        return canonical(ordinary(x[:4], y[:4]), ordinary(x[4:], y[4:]))

    I, S, ST = (1, 0, 0, 1), (0, -1, 1, 0), (0, -1, 1, 1)
    one = canonical(I, I)
    z, b = canonical(ST, ST), canonical(S, tuple(-x for x in S))
    Z = times(z, z)
    assert times(Z, z) == times(b, b) == one
    gens = (b, times(times(z, b), Z), times(times(Z, b), z))
    vertices = [one]
    labels = {one: 0}
    adj, tree = [], set()
    for i, p in enumerate(vertices):
        row = []
        for t in gens:
            x = times(p, t)
            if x not in labels:
                tree.add((i, len(vertices)))
                labels[x] = len(vertices)
                vertices.append(x)
            row.append(labels[x])
        adj.append(row)
    assert len(vertices) == 480
    assert len({times(p, a) for p in vertices for a in (one, z, Z)}) == 1440
    graph = {(i, j) for i, row in enumerate(adj) for j in row if i < j}
    assert len(graph) == 720 and len(tree) == 479
    rows = {}
    for i, p in enumerate(vertices):
        # A dart has form p z^k. Each w advances k by one. The sites with
        # k=0 therefore select exactly one start per first return.
        j, k = i, 0
        row, steps = [], []
        for a in (z, z, Z) * 3:
            steps.append(k)
            h = adj[j][k]
            row.append((min(j, h), max(j, h)))
            p = times(times(p, b), a)
            j, k = h, (k + (1 if a == z else -1)) % 3
            assert p == times(vertices[j], (one, z, Z)[k])
        assert (j, k) == (i, 0) and steps == [0, 1, 2, 1, 2, 0, 2, 0, 1]
        rows[i] = row
    sizes, choices = pivots(rows, tree)
    assert sizes == [232, 9]
    assert tree | {e for _, e in choices} == graph
    return choices


if __name__ == "__main__":
    basis = two()
    assert len(basis) == 9 and len(three()) == 241
    residual_two(basis)
    print(
        "Bases from 9 of 24 and 241 of 480 returns, 15 repetition-free residual words"
    )
