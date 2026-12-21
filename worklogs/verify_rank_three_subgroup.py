"""Test the labelled four-vertex graph and both readings of the stabilizer."""

from random import Random

from verify_all_commuting_registers import invariants
from verify_one_conjugator_words import count
from verify_register_first_return import hom
from verify_residue_complements import cycles, inv, mul
from verify_seven_site_lifts import prod
from verify_simultaneous_forest import orbits

ENDPOINTS = ((1, 0), (2, 1), (3, 2), (0, 0), (2, 1), (3, 3))
SPOKES = ((1, 6, 7), (0, 3, 9), (2, 8, 5), (4, 11, 10))
ARROWS = ((0, 2, 4), (1, 5, 3), (6, 10, 8), (7, 9, 11))


def rotation(lists):
    r = [-1] * sum(map(len, lists))
    for c in lists:
        for a, b in zip(c, c[1:] + c[:1], strict=True):
            r[a] = b
    assert sorted(r) == list(range(len(r)))
    return tuple(r)


def check_sheet():
    for j, (a, b) in enumerate(ENDPOINTS):
        assert 2 * j in SPOKES[a] and 2 * j + 1 in SPOKES[b]
    r = rotation(SPOKES)
    m = tuple(i ^ 1 for i in range(12))
    s = rotation(ARROWS)
    assert mul(m, s, m) == inv(s)
    assert count(r, s) == 1 and len(cycles(mul(inv(r), s))) == 6
    assert cycles(mul(r, m)) == ((0, 6, 1, 3, 8), (2, 9, 5, 11, 4), (7,), (10,))


def forest(vertices, edges):
    p = list(range(vertices))
    tree = []
    for j, (x, y) in enumerate(edges):
        a, b = p[x], p[y]
        if a != b:
            tree.append(j)
            p = [a if q == b else q for q in p]
    return tree, p


def triangles(t, v, q, h):
    n = len(t)
    direct = [(i, x[i]) for x in (t, v) for i in range(n)]
    lifted = []
    rows = []

    def spoke(a, i):
        return 1 + (2 + a) * n + i

    mate = [-1] * (12 * n)
    for j, (a, b) in enumerate(ENDPOINTS):
        x = (t, v)[j // 3]
        for i in range(n):
            lifted.append((a * n + i, b * n + x[i]))
            rows.append([spoke(a, i), 1 + n * (j // 3) + i, -spoke(b, x[i])])
            e, f = 12 * i + 2 * j, 12 * x[i] + 2 * j + 1
            mate[e] = f
            mate[f] = e
    _, p = forest(4 * n, lifted)
    assert len(set(p)) == q
    r = tuple(12 * i + a for i in range(n) for a in rotation(SPOKES))
    assert count(r, mate) == q
    assert len(cycles(mul(r, tuple(mate)))) == 2 * (len(cycles(v)) + len(cycles(h)))
    hubs = {a: n + i for i, a in enumerate(sorted(set(p)))}
    graph = direct + [(hubs[p[j]], j % n) for j in range(4 * n)]
    tree, _ = forest(n + q, graph)
    assert len(tree) == n + q - 1
    return rows + [[i + 1] for i in tree]


def check(t, v, seen):
    if count(t, v) != 1:
        return
    n = len(t)
    a = prod(inv(t), inv(v), t, t)
    s = prod(inv(t), inv(t), inv(t), v, t, t, t)
    h = prod(inv(v), a)
    assert prod(v, t, a) == prod(a, t, s) == prod(t, t)
    assert prod(inv(t), h, t) == prod(a, inv(s))
    components = orbits(v, a, s)
    q = len(set(components))
    c = len(cycles(v)) + len(cycles(h))
    assert c <= n + q
    if c == n + q:
        l = count(v, a)
        assert l == count(a, s)
        assert len(cycles(a)) == 2 * l - q
        seen.add("tree" if q == 1 else "forest")
    else:
        seen.add("defect")
    big = triangles(t, v, q, h)
    bridge, _ = forest(n, [(components[i], components[t[i]]) for i in range(n)])
    assert len(bridge) == q - 1
    rows = [[i + 1, t[i] + 1, -v[i] - 1] for i in range(n)] + [
        [i + 1, -h[i] - 1] for i in range(n)
    ]
    small = rows + [[i + 1] for i in bridge]
    before = invariants(n, rows)
    after = invariants(n, small)
    assert before == (after[0] + q - 1, after[1])
    assert invariants(6 * n, big) == after
    if n <= 6:
        assert hom(6 * n, big, {}) == hom(n, small, {})
        assert hom(n, rows, {}) == 6 ** (q - 1) * hom(n, small, {})
    if after == (0, []) and q > 1 and c == n + q:
        seen.add("extra")


def main():
    check_sheet()
    rng = Random(247)
    seen = set()
    for n in range(1, 12):
        for _ in range(14):
            t, v = (tuple(rng.sample(range(n), n)) for _ in range(2))
            check(t, v, seen)
    check((1, 0, 3, 4, 2), (0, 2, 3, 1, 4), seen)
    assert seen == {"extra", "tree", "forest", "defect"}
    print(
        "Verified the two-generator subgroup, rotations, orbit forest and based quotient."
    )


if __name__ == "__main__":
    main()
