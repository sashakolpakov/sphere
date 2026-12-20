"""Check the two four-generator actions, the incidence bound and the chain."""

from random import Random

from verify_all_commuting_registers import based, invariants
from verify_five_directed_returns import parts, plane
from verify_two_block_five_returns import relations
from verify_uniform_eight_cycle import (
    cycles,
    eliminate,
    inv,
    inverse,
    mul,
    perm,
    transitive,
)

# Traversal order. Left letters a,c,d,f; right letters R,RY,RH,RD.
LEFT = [(2, -1), (-3, 1, 4, 2, -4, -1), (-3, 1, 3, 2, -4, -1)]
RIGHT = [(6, -5), (7, -5), (8, -5)]
AMALGAM = [(i,) for i in range(1, 9)] + [
    tuple(x) + tuple(inverse(y)) for x, y in zip(LEFT, RIGHT)
]
# Native letters a,b,c,d,e,f, including the defining identity.
NATIVE = [(1,), (3,), (4,), (6,), (1, 2), (3, 2), (5, 6), (4, 5), (4, -2, 6, -3, 5, -1)]


def common(left):
    a, c, d, f = left
    w = mul(f, a)
    return mul(inv(a), c), mul(inv(w), c, w, inv(d)), mul(inv(w), c, d, a, inv(d))


def test(left, r, *, solve=False):
    n = len(r)
    a, c, d, f = left
    b = mul(r, inv(a))
    e = mul(a, inv(d), b, inv(f), c)
    assert mul(e, inv(c), f, inv(b), d) == a
    y, h, delta = common(left)
    right = (r, mul(r, y), mul(r, h), mul(r, delta))
    w = mul(f, a)
    assert right[1] == mul(b, c)
    assert right[2] == mul(d, inv(w), f, e, w, inv(d))
    assert right[3] == mul(d, inv(a), e, d, a, inv(d))
    edge = mul(inv(h), delta)
    assert w == mul(d, a, inv(d), inv(edge), d)
    if all(g == inv(g) for g in left):
        x = mul(a, d)
        z = mul(a, f)
        assert h == mul(z, inv(y), z, x)
        assert delta == mul(z, inv(y), x, x)
        assert z == mul(x, x, inv(edge), inv(x))
        assert mul(x, x, x, edge, inv(x), inv(x), inv(x)) == mul(a, inv(edge), a)
    assert transitive(*left, r)
    g = len(parts(y, h, delta)) - len(parts(*left)) - len(parts(*right)) + 1
    assert g >= 0
    native = based((a, b, c, d, e, f), NATIVE)
    paired = based(left + right, AMALGAM)
    result = invariants(6 * n, native)
    assert result == invariants(8 * n, paired) and result[0] >= g
    if solve:
        assert g == 0 and result == (0, [])
        eliminate(native, 6 * n)
        eliminate(paired, 8 * n)
    return g, result


def relative(left, start):
    """Kill precisely the based image of one edge stabilizer, then eliminate."""
    n = len(left[0])
    rows = based(left, [(j,) for j in range(1, 5)])
    paths = {start: []}
    queue = [start]
    for i in queue:
        for w in LEFT:
            v = i
            path = paths[i].copy()
            for j in w:
                g = left[abs(j) - 1]
                if j < 0:
                    v = inv(g)[v]
                arrow = (abs(j) - 1) * n + v + 1
                path.append(arrow if j > 0 else -arrow)
                if j > 0:
                    v = g[v]
            if v in paths:
                rows.append(path + inverse(paths[v]))
            else:
                paths[v] = path
                queue.append(v)
    assert len(paths) * 2 == n
    eliminate(rows, 4 * n)


def chain():
    k = perm(3, (0, 1))
    y = mul(k, perm(3, (1, 2)))
    cap = (k, mul(k, y), perm(3), perm(3))
    eliminate(based(cap, [(i,) for i in range(1, 5)]), 12)
    templates = [
        (perm(6, (1, 2), (4, 5)), perm(6, (0, 2), (3, 5)), perm(6, (0, 3), (1, 4))),
        (
            perm(6, (0, 3), (1, 5), (2, 4)),
            perm(6, (0, 5), (1, 4), (2, 3)),
            perm(6, (2, 5)),
        ),
    ]
    tiles = [(a, c, d, d) for a, c, d in templates]
    assert len(parts(tiles[0][0])) != len(parts(tiles[1][0]))
    for left in tiles:
        assert common(left) == tuple(g + tuple(3 + i for i in g) for g in (y, k, k))
        relative(left, 0)
        relative(left, 3)
        test(left, k + (3, 4, 5), solve=True)
    for order in [(0,), (1,), (1, 0), (1, 0, 1)]:
        n = 6 * len(order)
        left = tuple(
            tuple(6 * t + i for t, j in enumerate(order) for i in tiles[j][r])
            for r in range(4)
        )
        # Pair 1 with 2, 3 with 4, etc.
        partner = (
            [0]
            + [1 + ((j - 1) ^ 1) for j in range(1, 2 * len(order) - 1)]
            + [2 * len(order) - 1]
        )
        r = tuple(3 * j + i for j in partner for i in k)
        assert len(r) == n and inv(r) == r
        test(left, r, solve=True)
        # Closing into a cycle instead gives exactly one independent graph loop.
        r = tuple(
            3 * (j if 0 < t < len(partner) - 1 else len(partner) - 1 - t) + i
            for t, j in enumerate(partner)
            for i in k
        )
        assert test(left, r)[0] == 1


def per_orbit(left, rng):
    n = len(left[0])
    words = [()] + LEFT
    moves = (perm(n),) + common(left)
    rows = based(left, [(j,) for j in range(1, 5)])
    r = [None] * n
    for sites in parts(*moves):
        p = rng.randrange(4)
        for i in sites:
            r[moves[p][i]] = i
        for q in range(4):
            if p == q:
                continue
            w = words[q] + tuple(inverse(words[p]))
            for path in relations(left, [w]):
                g, i = divmod(abs(path[0]) - 1, n)
                start = i if path[0] > 0 else left[g][i]
                if start in sites:
                    rows.append(path)
    assert test(left, tuple(r)) == (0, invariants(4 * n, rows))


def chart_data(a, c, d, f):
    n = len(a)
    assert mul(f, a, d) == mul(c, d, a)
    count = len(parts(a, c)) + len(parts(d, f))
    defect = (
        2 * n
        + 2 * count
        - sum(cycles(g) for g in (a, c, d, f, mul(inv(a), c), mul(inv(d), f)))
    )
    assert defect >= 0 and defect % 2 == 0
    mat = []
    for i in range(n):
        plus = [c[d[a[i]]], d[i], a[i]]
        minus = [d[a[i]], a[d[i]], i]
        mat.append(tuple(plus.count(k) - minus.count(k) for k in range(n)))
    return count, defect, mat


def six(a, c, d):
    n = len(a)
    f = mul(c, d, a, inv(d), inv(a))
    assert common((a, c, d, f))[2] == perm(n)
    w = (-1, -3, 1, 3, 2)
    six_words = [(1,), (2,), (3,), w, (2, -1), w + (-3,)]
    result = invariants(3 * n, based((a, c, d), six_words))
    assert test((a, c, d, f), perm(n)) == (0, result)
    ad, da = mul(a, d), mul(d, a)
    aa, dd = inv(a), inv(d)
    cc, ff = mul(inv(ad), inv(f), ad), mul(inv(da), inv(c), da)
    assert result == invariants(3 * n, based((aa, cc, dd), six_words))
    s, e, m = chart_data(a, c, d, f)
    t, h, mt = chart_data(aa, cc, dd, ff)
    assert mt == list(zip(*m))
    assert result[0] >= max(e + t - s, h + s - t)
    if not (plane(a, c) and plane(d, f)):
        return 0
    groups = {}
    for offset, pair in enumerate(((a, c), (d, f))):
        for b in parts(*pair):
            groups.update({(offset, i): (offset, b[0]) for i in b})
    rows = []
    for i in range(n):
        x, y = groups[0, i], groups[1, i]
        if x != y:
            groups = {k: x if z == y else z for k, z in groups.items()}
            rows.append([i + 1])
    assert len(set(groups.values())) == 1

    def g(i):
        return [a[i] + 1, -i - 1]

    for i in range(n):
        j = d[a[i]]
        rows.append([c[j] + 1, -j - 1] + g(i) + inverse(g(d[i])))
    assert result == invariants(n, rows)
    return 1


def main():
    rng = Random(251)
    checked = 0
    for n in range(1, 8):
        for _ in range(3):
            left = tuple(tuple(rng.sample(range(n), n)) for _ in range(4))
            r = perm(n, list(range(n)))
            test(left, r)
            if transitive(*left):
                per_orbit(left, rng)
            if transitive(*left[:3]):
                checked += six(*left[:3])
        checked += six(perm(n), r, perm(n))
    assert checked >= 7
    chain()
    print(
        "Amalgam, incidence rank, two relative eliminations in both directions, rooted chains, orbit choices and six-return equations checked."
    )


if __name__ == "__main__":
    main()
