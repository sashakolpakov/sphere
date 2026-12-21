"""Check the two quintic turns, their inverse and the commutator rank test."""

from itertools import permutations
from random import Random

from verify_higher_roots import (
    compose,
    cycles,
    inv,
    inverse,
    mul,
    orbits,
    perm,
    reduce,
    reverse,
    size,
)


def bare(p):
    return p, ((),) * len(p)


def product(*moves):
    result = moves[-1]
    for move in reversed(moves[:-1]):
        result = compose(move, result)
    return result


def commutator(a, b):
    return product(a, b, reverse(a), reverse(b))


def quintic(u, t, w, z):
    return product(
        t, reverse(u), reverse(t), u, reverse(t), reverse(z), t, w, reverse(t), z
    )


def labels(p):
    return p, tuple((i + 1,) for i in range(len(p)))


def turn_test(u, w, z, t):
    n = len(u)
    v, expected = quintic(bare(u), labels(t), bare(w), bare(z))
    turns = {}
    arcs = (
        (1, 2, w),
        (-2, -3, inv(z)),
        (3, -4, u),
        (4, 5, inv(u)),
        (-5, -1, mul(z, inv(v))),
    )
    for i, j, p in arcs:
        for a, b in enumerate(p):
            turns[i, a] = j, b
            turns[j, b] = i, a
    assert len(turns) == 10 * n
    for s in range(n):
        start = (-1, z[s])
        port, i = start
        row = []
        for k in range(1, 6):
            assert abs(port) == k
            arrow = i if port > 0 else inv(t)[i]
            row.append((arrow + 1) * (1 if port > 0 else -1))
            port, i = turns[-port, t[i] if port > 0 else arrow]
        assert (port, i) == start
        assert reduce(row) == expected[s]
    both = (
        (
            (1, 4, 5, 3, 2),
            {
                (1,): w,
                (-2, -5): mul(z, inv(v), inv(z)),
                (3, -1, -4, 2, 4): mul(inv(u), inv(w), inv(u), v, inv(z), u),
                (-3,): z,
                (5,): u,
            },
        ),
        (
            (1, 2, 3, 5, 4),
            {
                (1, 3, -5, -4, 5): mul(z, inv(v), u, w),
                (-2,): inv(z),
                (4,): inv(u),
                (2,): inv(w),
                (-3, -1): v,
            },
        ),
    )
    for rotation, circuits in both:
        next_port = dict(zip(rotation, rotation[1:] + rotation[:1], strict=True))
        next_port.update({-j: -i for i, j in next_port.items()})
        seen = set()
        for ports, result in circuits.items():
            for a in range(n):
                port, b = ports[0], a
                for p in ports:
                    assert p == port
                    assert (p, b) not in seen
                    seen.add((p, b))
                    port, b = turns[p, b]
                    port = next_port[port]
                assert (port, b) == (ports[0], result[a])
        assert len(seen) == 10 * n
    # Give O ends independent opaque names. Loop i now ends at name i.
    opaque = {}
    for (p, i), (q, j) in turns.items():
        opaque[p, i if p > 0 else inv(t)[i]] = q, j if q > 0 else inv(t)[j]

    def read(p):
        return tuple(opaque[p, i][1] for i in range(n))

    restored_u = inv(read(4))
    restored_t = mul(restored_u, inv(read(3)))
    restored_w = read(1)
    restored_z = mul(restored_t, inv(read(-2)), inv(restored_t))
    restored_v = mul(restored_t, inv(read(-5)), inv(restored_t), restored_z)
    assert (restored_u, restored_v, restored_w, restored_t, restored_z) == (
        u,
        v,
        w,
        t,
        z,
    )


def binary_rank(rows):
    pivots = {}
    for row in rows:
        v = 0
        for a in row:
            v ^= 1 << abs(a)
        while v and v.bit_length() in pivots:
            v ^= pivots[v.bit_length()]
        if v:
            pivots[v.bit_length()] = v
    return len(pivots)


def orbit_count(*moves):
    return len(orbits(*moves))


def positive_labels(u, t, w, m):
    n = len(u)
    for moves in ((u, t), (t, m)):
        f = [None] * n
        for part in orbits(*moves):
            for i in part:
                f[i] = () if 0 in part else (min(part) + 1,)
        a = [reduce(f[w[i]], inverse(f[i])) for i in range(n)]
        assert all(a[i] == a[t[i]] for i in range(n))
        assert all(not reduce(*(a[i] for i in reversed(c))) for c in cycles(w))
        g = {0: ()}
        todo = [0]
        for i in todo:
            for j, word in ((u[i], g[i]), (w[i], reduce(a[i], g[i]))):
                if j not in g:
                    g[j] = word
                    todo.append(j)
                assert g[j] == word
        assert len(g) == n
        diff = (t, tuple(reduce(inverse(g[i]), g[t[i]]) for i in range(n)))
        assert commutator(product(bare(u), diff, bare(u)), reverse(diff)) == product(
            bare(w), diff, reverse(bare(w))
        )
        if moves == (u, t):
            assert [g[i] for i in range(n)] == f
            assert diff == bare(t)
    if w == inv(w):
        ports = orbits(t, m)
        dest = {i: min(part) for part in ports for i in part}
        for part in ports:
            assert len({dest[w[i]] for i in part}) == 1
            root = min(part)
            aligned = {root: w[root]}
            todo = [root]
            for i in todo:
                for original, image in ((t, m), (m, t)):
                    j = original[i]
                    if j not in aligned:
                        aligned[j] = image[aligned[i]]
                        todo.append(j)
                    assert aligned[j] == w[j]
            assert set(aligned) == set(part)


def check_commutator(u, t, w):
    n = len(u)
    assert u == inv(u)
    assert orbit_count(u, w) == 1
    assert size(u) + size(w) == n + 1
    u0, t0, w0 = bare(u), labels(t), bare(w)
    m0 = commutator(product(u0, t0, u0), reverse(t0))
    lhs = product(w0, t0, reverse(w0))
    assert lhs[0] == m0[0]
    eq = quintic(u0, t0, w0, u0)
    assert eq[0] == mul(u, w, u)
    assert product(u0, eq, u0) == product(m0, w0, reverse(t0))
    assert mul(inv(u), eq[0], inv(u), inv(w)) == tuple(range(n))
    m = m0[0]
    positive_labels(u, t, w, m)
    defect = orbit_count(t, m) - orbit_count(t, w) - orbit_count(u, t) + 1
    assert 0 <= defect <= n - binary_rank(eq[1])
    for part in orbits(t, m):
        # Integrate a basis vector f over the integers, starting at 0.
        a = [int(w[i] in part) - int(i in part) for i in range(n)]
        assert all(a[i] == a[t[i]] for i in range(n))
        g = {0: 0}
        todo = [0]
        for i in todo:
            for j, d in ((u[i], 0), (w[i], a[i])):
                if j not in g:
                    g[j] = g[i] + d
                    todo.append(j)
                assert g[j] - g[i] == d
        diff = [g[t[i]] - g[i] for i in range(n)]
        assert all(
            sum((1 if x > 0 else -1) * diff[abs(x) - 1] for x in row) == 0
            for row in eq[1]
        )
    return defect


def example(blocks, rng):
    u = perm(5, (0, 1), (2, 3))
    t = perm(5, (0, 2, 4))
    r = perm(5, (0, 1))
    group = [g for g in permutations(range(5)) if size(g) % 2]
    subgroup = [g for g in group if g[3] == 3]
    reps = [next(g for g in group if g[i] == 3) for i in range(5)]

    def linear(a):
        return tuple(
            60 * i + group.index(mul(a, x)) for i in range(blocks) for x in group
        )

    def site(i, h):
        return 60 * (i // 5) + group.index(mul(h, reps[i % 5]))

    m = commutator(bare(mul(u, t, u)), bare(inv(t)))[0]
    assert m == perm(5, (1, 2, 4)) == mul(r, t, r)
    U, T = linear(u), linear(t)
    assert orbit_count(U, T) == blocks
    assert orbit_count(T, linear(m)) == 5 * blocks
    for _ in range(500):
        names = list(range(5 * blocks))
        rng.shuffle(names)
        pairs = [(names[0], names[0], tuple(range(5)))]
        pairs += [
            (a, b, rng.choice(subgroup))
            for a, b in zip(names[1::2], names[2::2], strict=True)
        ]
        w = [None] * (60 * blocks)
        for i, j, h in pairs:
            for g in subgroup:
                x = site(i, g)
                y = site(j, mul(r, g, r, h))
                assert w[x] in (None, y) and w[y] in (None, x)
                w[x], w[y] = y, x
        W = tuple(w)
        assert inv(W) == W
        assert mul(W, T, W) == linear(m)
        assert size(W) == 30 * blocks + 1
        if orbit_count(U, W) == 1:
            assert check_commutator(U, T, W) == (3 * blocks + 1) // 2
            return
    raise AssertionError("No connected regular example")


def main():
    rng = Random(31530)
    count = 0
    for n in range(1, 20):
        for _ in range(12):
            turn_test(*(tuple(rng.sample(range(n), n)) for _ in range(4)))
            count += 1
        u = perm(n, *[(i, i + 1) for i in range(0, n - 1, 2)])
        w = perm(n, *[(i, i + 1) for i in range(1, n - 1, 2)])
        assert check_commutator(u, tuple(range(n)), w) == 0
    for blocks in (1, 3, 5):
        example(blocks, rng)
    print(
        f"Verified {count} turn systems, 19 identities and 3 connected regular actions."
    )


if __name__ == "__main__":
    main()
