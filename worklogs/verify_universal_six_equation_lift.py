"""Check both directions between twisted squares and the fixed six-row lists."""

from itertools import permutations, product
from random import Random

from verify_cubic_involution_tree import defect
from verify_involution_tree_erasure import plane
from verify_residue_complements import clock, cycles, inv, mul, prefix
from verify_six_equation_lift import encode
from verify_three_letter_square_root import c, orbits


def common_order(a, b):
    """Select the joining factors of a shortest word for a^-1 b."""
    plane(a, b)
    z = list(a)
    for row in cycles(mul(inv(a), b)):
        i = row[0]
        for j in reversed(row[1:]):
            if any(i in part and j in part for part in cycles(z)):
                continue
            z[i], z[j] = z[j], z[i]
    assert c(z) == 1 and prefix(a, z) and prefix(b, z)
    order = cycles(z)[0]
    return inv(order)


def noncommuting(t, u, s, f, pairs, rng):
    one = (0, 1, 2)
    group = list(permutations(one))
    m = len(s)
    I = range(m)
    w = mul(t, inv(u))
    vectors = (
        product(group, repeat=m)
        if m <= 3
        else [[rng.choice(group) for _ in I] for _ in range(3)]
    )
    for d in vectors:
        cs = [inv(d[i]) for i in inv(u)]
        xs = [inv(g) for g in cs]
        ys = [inv(cs[i]) for i in inv(t)]
        ws = [cs[i] for i in inv(w)]
        checks = [mul(d[i], d[s[i]]) == d[f[i]] for i in I]
        vals = []
        for i in I:
            x, y, r, b, h = xs[i], ys[i], ws[i], inv(ys[i]), cs[i]
            a_letters = (one, one, one, one, x, x, x, y, y, y, r, r)
            b_letters = (one, one, b, h, h, one, one, one, h, b, h, one)
            vals.extend(
                mul(a0, b0) for a0, b0 in zip(a_letters, b_letters, strict=True)
            )
        assert all(checks) == all(vals[x] == vals[y] for x, y in pairs)
        for j in I:
            i = u[s[j]]
            assert (vals[12 * i + 2] == vals[12 * w[i] + 10]) == checks[j]


def check(t, u, rng):
    m = len(t)
    I = range(m)
    identity = tuple(I)
    a, b, _ = encode(identity, identity, identity, identity)
    v = mul(t, u)
    g = mul(u, inv(t))
    w = inv(g)
    s = mul(inv(t), u)
    f = mul(inv(v), g, u)
    e = mul(inv(f), t)
    assert mul(s, s) == mul(t, s, f)
    assert mul(u, f) == mul(s, s)
    assert mul(w, u) == t
    assert mul(inv(t), u, s) == mul(u, f)
    assert mul(w, u, s) == u
    rows = [(0, 4, u), (1, 9, v), (2, 10, w), (3, 11, w), (5, 8, g), (6, 7, t)]
    pairs = [(12 * i + j, 12 * r[i] + k) for j, k, r in rows for i in I]
    C = [None] * (12 * m)
    for i, j in pairs:
        C[i] = j
        C[j] = i
    assert tuple(C[12 * i] // 12 for i in I) == u
    assert tuple(C[12 * i + 6] // 12 for i in I) == t
    assert c(mul(a, C)) == 2 * m + c(mul(clock(m), f)) + c(f)
    assert c(mul(b, C)) == 2 * m + c(mul(clock(m), inv(e))) + c(e)
    assert all(len(orbits(z, C)) == 1 for z in (a, b))
    assert c(a) + c(b) - 2 == c(C) == 6 * m
    flags = (prefix(inv(f), clock(m)), prefix(e, clock(m)))
    assert flags == (c(mul(a, C)) == 3 * m + 1, c(mul(b, C)) == 3 * m + 1)
    if all(flags):
        plane(a, C)
        plane(b, C)

    la, lb = [{i: j for j, row in enumerate(cycles(p)) for i in row} for p in (a, b)]
    coords = [(la[i], lb[i]) for i in range(12 * m)]
    assert coords.count((0, 0)) == m and len(set(coords)) == 11 * m + 1
    graph = {j: set() for j in range(6 * m)}
    binary = []
    for i, j in pairs:
        assert la[i] != la[j] and lb[i] != lb[j]
        row = [x - 1 for x in (la[i], la[j]) if x] + [
            3 * m + x - 1 for x in (lb[i], lb[j]) if x
        ]
        for x in row:
            graph[x].update(row)
        binary.append(row)
    todo = set(graph)
    components = 0
    while todo:
        q = [todo.pop()]
        components += 1
        for x in q:
            extra = graph[x] & todo
            q.extend(extra)
            todo -= extra
    assert components == len(orbits(s, t))
    gap = defect(m, [[i, s[i], f[i]] for i in I])
    assert gap == defect(6 * m, binary)
    if not gap:
        assert components == len(orbits(t, f))
    noncommuting(t, u, s, f, pairs, rng)
    return s, f, all(flags), tuple(C)


def relabel(g, p):
    return mul(g, p, inv(g))


def common_prefix_transfer(y, z, d, rng):
    m = len(y)
    assert mul(d, d) == mul(y, d, z)
    assert prefix(y, clock(m)) and prefix(z, clock(m))
    plane(y, z)
    change = common_order(inv(z), mul(inv(z), y))
    t, f, s = [relabel(change, w) for w in (y, z, d)]
    u = mul(t, s)
    new_s, new_f, ok, C = check(t, u, rng)
    assert ok and new_s == s and new_f == f
    recovered = mul(inv(t), tuple(C[12 * i] // 12 for i in range(m)))
    assert relabel(inv(change), recovered) == d


def main():
    rng = Random(4816)
    inv_checks = 0
    for m in range(1, 15):
        for _ in range(10):
            t, u = [tuple(rng.sample(range(m), m)) for _ in range(2)]
            check(t, u, rng)
        # A full coefficient and an identity give a connected rigid square.
        for y, z in ((clock(m), tuple(range(m))), (tuple(range(m)), clock(m))):
            common_prefix_transfer(y, z, clock(m), rng)
    print(
        "Verified the exact test on arbitrary permutations and rigid clocks through degree 14"
    )
    for m in range(1, 5):
        domain = list(permutations(range(m)))
        for d in domain:
            for z in domain:
                y = mul(d, d, inv(z), inv(d))
                if (
                    prefix(y, clock(m))
                    and prefix(z, clock(m))
                    and len(orbits(y, z)) == 1
                ):
                    common_prefix_transfer(y, z, d, rng)
                    inv_checks += 1
    print(
        "Checked both naming changes and square recovery on",
        inv_checks,
        "small connected squares",
    )


if __name__ == "__main__":
    main()
