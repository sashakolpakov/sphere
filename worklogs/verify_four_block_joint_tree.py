"""Reconstruct the two joint orbit systems without global site labels."""

from itertools import pairwise
from random import Random

from verify_cubic_involution_tree import defect
from verify_residue_complements import clock, cycles, inv, mul
from verify_three_letter_square_root import c, orbits


def walk(p, x):
    yield x
    y = p[x]
    while y != x:
        yield y
        y = p[y]


def order(x, *moves):
    row = [x]
    seen = {x}
    for i in row:
        for g in moves:
            if g[i] not in seen:
                row.append(g[i])
                seen.add(g[i])
    return row


def encode(a, b, u, mark):
    seen = [set(), set()]

    def visit(side, x, root):
        local = (a, b)[side]
        sites = order(x, local, u)
        assert not seen[side].intersection(sites)
        seen[side].update(sites)
        reg = {q: i for i, q in enumerate(sites)}
        m, n = [tuple(reg[g[i]] for i in sites) for g in (local, u)]
        assert c(m) + c(n) + c(mul(m, n)) == len(sites) + 2
        children = []
        for row in cycles(n):
            if not root and row[0] == 0:
                continue
            # Any offset is legal. This choice is invariant under renaming.
            offset = sum(row) % len(row)
            children.append((offset, visit(1 - side, sites[row[offset]], False)))
        return m, n, children

    tree = visit(0, mark, True)
    assert seen[0] == seen[1] == set(range(len(u)))
    return tree


def decode(tree):
    a, b, u = [], [], []

    def visit(side, data, old):
        m, n, children = data
        local = (a, b)[side]
        reg = {}
        if old is not None:
            reg.update(zip(walk(n, 0), walk(u, old), strict=True))
        for i in range(len(m)):
            if i not in reg:
                reg[i] = len(u)
                for g in (a, b, u):
                    g.append(-1)
        for i in range(len(m)):
            assert local[reg[i]] == -1 and u[reg[i]] in (-1, reg[n[i]])
            local[reg[i]] = reg[m[i]]
            u[reg[i]] = reg[n[i]]
        rows = [row for row in cycles(n) if old is None or row[0] != 0]
        for row, (offset, child) in zip(rows, children, strict=True):
            visit(1 - side, child, reg[row[offset]])

    visit(0, tree, None)
    return tuple(a), tuple(b), tuple(u)


def check(r, s, h, rng):
    d = len(r)
    if len(orbits(r, s)) != 1:
        return False
    a = mul(s, r)
    y = mul(h, h, s, inv(h), inv(h))
    b = mul(y, r)
    u = mul(inv(r), inv(h))
    v = mul(s, inv(h))
    z = mul(h, h, v, inv(h), inv(h))
    assert mul(a, u) == v and mul(b, u) == z
    if c(a) != d + 1 - c(v) or c(b) != c(a):
        return False
    test_rows = list(cycles(r)) + list(cycles(s))
    test_rows.extend([i, h[i], j, h[j]] for row in cycles(v) for i, j in pairwise(row))
    if defect(d, test_rows):
        return False
    assert len(orbits(a, b, u)) == 1
    assert 2 * len(orbits(a, u)) == 2 * len(orbits(b, u)) == 1 + c(u)
    assert c(a) + c(u) + c(v) == d + 2 * len(orbits(a, u))
    assert c(b) + c(u) + c(z) == d + 2 * len(orbits(b, u))
    mark = rng.randrange(d)
    tree = encode(a, b, u, mark)
    g = tuple(rng.sample(range(d), d))
    renamed = tuple(mul(g, q, inv(g)) for q in (a, b, u))
    assert tree == encode(*renamed, g[mark])
    decoded = decode(tree)
    old = order(mark, a, b, u)
    reg = [None] * d
    for i, j in zip(order(0, *decoded), old, strict=True):
        reg[i] = j
    reg = tuple(reg)
    assert tuple(mul(reg, q, inv(reg)) for q in decoded) == (a, b, u)
    return True


def main():
    rng = Random(8239)
    for d in range(1, 82, 2):
        r = clock(d)
        s = tuple(-i % d for i in range(d))
        h = inv(r)
        assert check(r, s, h, rng)
    print("Checked orbit paths with up to 81 edges")
    r = (2, 0, 3, 1, 4)
    s = (1, 4, 3, 2, 0)
    h = (4, 1, 3, 0, 2)
    assert check(r, s, h, rng)
    assert c(mul(h, s, inv(h), r)) == 1 and c(mul(s, r)) == 3
    print("Checked the midpoint example")
    hits = 0
    for d in range(2, 11):
        for _ in range(500):
            r, s, h = (tuple(rng.sample(range(d), d)) for _ in range(3))
            hits += check(r, s, h, rng)
    assert hits > 0
    print("Recovered all anonymous triples from random binary passes", hits)


if __name__ == "__main__":
    main()
