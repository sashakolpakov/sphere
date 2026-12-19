"""Signed words, component pins, graph projections and padding for the double star."""

from random import Random

from verify_double_star_orbits import rows
from verify_five_directed_returns import inv, mul, parts, perm, plane, transitive
from verify_nine_k33_returns import cyclic_word
from verify_three_coupled_plane_permutations import det
from verify_universal_slot_lifts import TABLE, defect


def indices(*generators):
    return {i: k for k, block in enumerate(parts(*generators)) for i in block}


def pairs(d):
    return [(i, j) for i, j in enumerate(d) if i < j]


def pinned(g, d):
    vertices, comp = indices(g), indices(g, d)
    pins = {vertices[min(o)] for o in parts(g, d)}
    assert len(pins) == len(set(comp.values()))
    return [
        [int(vertices[i] == k) for i in range(len(g))]
        for k in sorted(set(vertices.values()) - pins)
    ]


def incidence(a, c, d):
    columns = pinned(a, d) + [[-t for t in x] for x in pinned(c, d)]
    return [[x[i] - x[j] for x in columns] for i, j in pairs(d)]


def nullity(matrix):
    rows = {}
    for x in matrix:
        y = sum((v & 1) << i for i, v in enumerate(x))
        while y:
            k = y.bit_length()
            if k not in rows:
                rows[k] = y
                break
            y ^= rows[k]
    return len(matrix) - len(rows)


def components(edges):
    # Each directed edge is given by a pair of vertex names.
    adjacent = {}
    for i, (x, y) in enumerate(edges):
        for v in (x, y):
            adjacent.setdefault(v, []).append(i)
    seen = set()
    out = []
    for root in range(len(edges)):
        if root in seen:
            continue
        visits = [root]
        seen.add(root)
        for i in visits:
            for v in edges[i]:
                for j in adjacent[v]:
                    if j not in seen:
                        visits.append(j)
                        seen.add(j)
        out.append(visits)
    return out


def cycle_basis(edges):
    # Integral cycles with coefficient +1 on their own nontree edge.
    forest = {}
    cycles = []
    for i, (x, y) in enumerate(edges):
        paths = {y: [0] * len(edges)}
        visits = [y]
        for u in visits:
            for v, j, direction in forest.get(u, []):
                if v not in paths:
                    paths[v] = paths[u][:]
                    paths[v][j] += direction
                    visits.append(v)
        if x in paths:
            paths[x][i] = 1
            cycles.append((i, paths[x]))
        else:
            forest.setdefault(x, []).append((y, i, 1))
            forest.setdefault(y, []).append((x, i, -1))
    return cycles


def projected(a, c, d, determinant):
    left, right = indices(a), indices(c)
    source, target = indices(a, d), indices(c, d)
    active = [i for i, j in enumerate(d) if i != j]
    edges = [(left[i], ~right[i]) for i in active]
    rank, value = [], 1
    for component in components(edges):
        sites = [active[i] for i in component]
        if {d[i] for i in sites} != set(sites):
            assert not determinant
            return None
        lifts = [(sites.index(i), sites.index(d[i])) for i in sites if i < d[i]]
        small = [(source[sites[i]], ~target[sites[i]]) for i, j in lifts]
        assert len(components(small)) == 1
        k = cycle_basis([edges[i] for i in component])
        l = cycle_basis(small)
        if len(k) != len(l):
            assert not determinant
            return None
        projected_rows = [[row[x] + row[y] for x, y in lifts] for _, row in k]
        value *= abs(det([[p[i] for i, _ in l] for p in projected_rows]))
        rank.append(len(l))
    assert value == abs(determinant)
    return sorted(rank)


def verify(a, c, d):
    n = len(a)
    x, v = mul(c, a), mul(d, a)
    assert mul(x, x) == mul(d, d) == perm(n)
    assert all(transitive(x, g) and plane(x, g) for g in (a, v))
    binary = defect((x, a, v), TABLE)

    # Original z letters, with one pinned orbit. Check both pure word families.
    z = {i: k + 1 for i, k in indices(x).items()}
    y = [[-z[inv(a)[i]], z[i]] for i in range(n)]
    for g in (a, inv(c)):
        for orbit in parts(g):
            assert not cyclic_word(t for i in orbit for t in y[i])
    rewritten = [cyclic_word(t for i in o for t in y[i]) for o in parts(d)]
    assert sorted(rewritten) == sorted(cyclic_word(w) for w in rows(x, a, v, 0)[:-1])

    # Dual potential substitutions separately in each component.
    for g in (a, inv(c)):
        labels = indices(mul(g, d))
        potential = [k + 1 for k in (labels[i] for i in range(n))]
        values = [[-potential[i], potential[d[i]]] for i in range(n)]
        for h in (g, d):
            for orbit in parts(h):
                assert not cyclic_word(t for i in orbit for t in values[i])

    mat = incidence(a, c, d)
    if not plane(a, d) or not plane(c, d):
        assert binary > 0
        return None
    assert len(pinned(a, d)) + len(pinned(c, d)) == len(pairs(d))
    assert binary == nullity(mat)
    dual = incidence(mul(a, d), mul(d, c), d)
    assert binary == nullity(dual)
    assert abs(det(mat)) == abs(det(dual))
    return projected(a, c, d, det(mat))


def insert(p, i):
    n = len(p)
    extended = p + (n,)
    return extended if i is None else mul(extended, perm(n + 1, (i, n)))


def pad(a, c, d):
    def add(i, j):
        nonlocal a, c, d
        a, c, d = insert(a, i), insert(c, j), insert(d, None)

    old = a, c, d
    while True:
        long = next((o for o in parts(mul(c, a)) if len(o) > 2), None)
        if long is None:
            break
        add(long[0], a[long[1]])
    fixed = [o[0] for o in parts(mul(c, a)) if len(o) == 1]
    if not fixed:
        add(0, a[0])
    for i in fixed[1:]:
        add(None, a[i])
    assert sum(i == j for i, j in enumerate(mul(c, a))) == 1
    assert len(a) <= 2 * len(old[0]) - 1

    # Drop the appended sites and read the old rotations back.
    for g, target in zip((a, c, d), old):
        for i, j in enumerate(target):
            x = g[i]
            while x >= len(target):
                x = g[x]
            assert x == j
    return a, c, d


def star(m):
    n = 2 * m
    return (
        perm(n, tuple(range(n))),
        perm(n),
        perm(n, *((2 * i, 2 * i + 1) for i in range(m))),
    )


def parallel(m):
    n = 2 * m
    a = perm(n, tuple(range(m)) + tuple(reversed(range(m, n))))
    c = perm(n, tuple(reversed(range(m))))
    d = perm(n, *((i, m + i) for i in range(m)))
    return a, c, d


def join(one, two):
    n = len(one[0])
    a, c, d = (g + tuple(i + n for i in h) for g, h in zip(one, two))
    return insert(a, 0), insert(c, n), insert(d, None)


def main():
    rng = Random(247)
    square = (
        perm(8, (3, 4, 0), (1, 6, 2)),
        perm(8, (0, 5, 1), (2, 7, 3)),
        perm(8, *((i, i + 4) for i in range(4))),
    )
    assert verify(*pad(*square)) == [1]
    for m in range(1, 11):
        assert verify(*pad(*star(m))) == [0]
        assert verify(*pad(*parallel(m))) == [m - 1]
        joined = pad(*join(star(m), parallel(m)))
        relabel = tuple(rng.sample(range(len(joined[0])), len(joined[0])))
        assert verify(*(mul(relabel, g, inv(relabel)) for g in joined)) == [0, m - 1]

    # Exercise twisted and failing inputs with no padding assumptions.
    for n in range(2, 10):
        for _ in range(80):

            def matching(n=n):
                t = rng.sample(range(n), n)
                return perm(
                    n,
                    *(
                        (t[2 * i], t[2 * i + 1])
                        for i in range(rng.randrange(n // 2 + 1))
                    ),
                )

            x, d = matching(), matching()
            a = tuple(rng.sample(range(n), n))
            if all(transitive(x, g) and plane(x, g) for g in (a, mul(d, a))):
                verify(a, mul(x, inv(a)), d)
    print("Double-star words, pinned incidence, cycle projections and padding passed.")


if __name__ == "__main__":
    main()
