"""Check the relative label test against the B-cycle potential calculation."""

from random import Random

from verify_fixed_cubic_residue import orbits, rank3
from verify_imprimitive_quartic_factors import cycles
from verify_opposite_quartic_conjugations import chain
from verify_quartic_rail_equation import inv


def nullity(dim, rows):
    return dim - rank3(
        [[row.count(i) - row.count(-i) for i in range(1, dim + 1)] for row in rows]
    )


def check(u, b, s):
    n = len(u)
    iota = list(range(n))
    ui = inv(u)
    c = chain(ui, b)
    assert chain(u, u, u) == chain(c, c, c) == chain(b, b, b) == chain(s, s) == iota
    assert chain(s, u, s) == ui
    parts = [v for v, _ in orbits(n, [u, b])]
    index = {i: j for j, p in enumerate(parts) for i in p}

    # Direct labels of U, of sUs=U^-1, and of C=U^-1 B.
    full = []
    for i in iota:
        full.extend(
            [
                [i + 1, u[i] + 1, u[u[i]] + 1],
                [s[i] + 1, ui[i] + 1],
                [ui[i] + 1, ui[c[i]] + 1, ui[c[c[i]]] + 1],
            ]
        )
    direct = nullity(n, full)
    types = [tuple(sum(g[i] == i for i in p) for g in (u, b, c)) for p in parts]
    assert all(sorted(t) in ([0, 0, 0], [1, 1, 1], [0, 0, 3]) for t in types)
    if any(t not in [(1, 1, 1), (3, 0, 0)] for t in types):
        assert direct > 0
        return False

    root = len(parts)
    components = list(range(root + 1))

    def join(a, b):
        x, y = components[a], components[b]
        if x == y:
            return False
        for k, j in enumerate(components):
            if j == x:
                components[k] = y
        return True

    for i, t in enumerate(types):
        if t == (1, 1, 1):
            assert join(i, root)
    for i in iota:
        if u[i] == i and i < s[i] and not join(index[i], index[s[i]]):
            assert direct > 0
            return False

    names = {i: j + 1 for j, v in enumerate(cycles(b)) for i in v}
    grounded = [[names[min(v)]] for v in parts]
    constraints = [[names[s[i]], -names[i], names[u[i]], -names[s[u[i]]]] for i in iota]
    potentials = nullity(max(names.values()), grounded + constraints)
    assert potentials == direct
    assert sum(len(row) == 3 for row in cycles(u)) == max(names.values()) - len(parts)
    if direct == 0:
        s0 = [s[i] if u[i] != i else i for i in iota]
        for piece, _ in orbits(n, [b, s0]):
            assert all(u[j] in piece for j in piece)
    return direct == 0


def concatenate(p, q):
    return p + [i + len(p) for i in q]


def reflection(u, rng):
    sites = list(range(len(u)))
    for k in [1, 3]:
        blocks = [v for v in cycles(u) if len(v) == k]
        rng.shuffle(blocks)
        while blocks:
            a = blocks.pop()
            b = blocks.pop() if blocks and rng.randrange(2) else a
            phase = rng.randrange(k)
            for i, x in enumerate(a):
                y = b[(phase - i) % k]
                sites[x], sites[y] = y, x
    return sites


if __name__ == "__main__":
    a4 = [3, 1, 0, 2]
    b4 = [1, 2, 0, 3]
    assert check(a4, b4, [3, 1, 2, 0])
    # One U-singleton from each end of the new s-edge.
    assert check(
        concatenate(a4, [0, 1, 2]), concatenate(b4, [1, 2, 0]), [3, 4, 2, 0, 1, 5, 6]
    )
    # A path between two deleted vertices always fails.
    assert not check(concatenate(a4, a4), concatenate(b4, b4), [3, 5, 2, 0, 7, 1, 6, 4])
    triangle = [1, 2, 0]
    point = [0, 1, 2]
    good = [(a4, b4), (point, triangle), ([5, 1, 3, 4, 2, 6, 0], [1, 2, 0, 4, 5, 3, 6])]
    bad = [(triangle, point), (triangle, triangle), (triangle, inv(triangle))]
    rng = Random(20261218)
    for i in range(150):
        u, b = rng.choice(good if i % 3 else bad)
        for _ in range(i % 4):
            x, y = rng.choice(good)
            u, b = concatenate(u, x), concatenate(b, y)
        check(u, b, reflection(u, rng))
    print(
        "Verified fixed-site attachments, the forest test, and 150 label/potential comparisons."
    )
