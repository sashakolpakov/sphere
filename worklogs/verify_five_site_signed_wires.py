"""Check the five-site square, both returns, recovery, and the signed words."""

from itertools import permutations, product
from random import Random

from verify_residue_complements import cycles, from_cycles, inv, mul

P = (7, 0, 2, 6)
Q = (5, 3, 1, 4)
PORTS = ((0, 7), (1, 4), (2, 6), (3, 5))


def local(m, base):
    return tuple(len(base) * j + b for j in range(m) for b in base)


def trace(p, slots):
    index = dict(zip(slots, range(len(slots)), strict=True))
    out = []
    for i in slots:
        j = p[i]
        while j not in index:
            j = p[j]
        out.append(index[j])
    return tuple(out)


def components(*moves):
    left = set(range(len(moves[0])))
    k = 0
    while left:
        todo = [left.pop()]
        k += 1
        while todo:
            i = todo.pop()
            for p in moves:
                if p[i] in left:
                    left.remove(p[i])
                    todo.append(p[i])
    return k


def signed(perm, signs):
    return tuple(
        2 * j + (a ^ sign) for j, sign in zip(perm, signs, strict=True) for a in (0, 1)
    )


def slots(f):
    return from_cycles(
        [(8 * (i // 4) + P[i % 4], 8 * (j // 4) + Q[j % 4]) for i, j in enumerate(f)]
    )


def words(f, mu, z, flip):
    # Free words in y_i and x_i, with integer subscripts starting at one.
    u = []
    val = []
    for i in range(len(f) // 4):
        x, y = 2 * i + 1, 2 * i + 2
        u.extend([(x,), (-x,), (y,), (-y,), ()])
        for word in ((y, -x), (y,), (-x,), (-x,)):
            val.extend((word, tuple(-j for j in reversed(word))))
    wire = {}
    for i in range(len(f) // 4):
        for k, (p, q) in enumerate(PORTS):
            wire[8 * i + p], wire[8 * i + q] = val[8 * i + 2 * k : 8 * i + 2 * k + 2]
    for i, j in enumerate(f):
        site = 5 * (j // 4) + j % 4
        assert wire[mu[8 * (i // 4) + P[i % 4]]] == u[site]
        rhs = u[z[site]] + tuple(-x for x in reversed(u[z[flip[site]]]))
        assert wire[8 * (i // 4) + P[i % 4]] == rhs


def recover(y, z, k, perm, f):
    flip = mul(k, inv(z))
    tiles = []
    for e in range(len(y)):
        if e == flip[e]:
            p = y[e]
            q = flip[p]
            s = y[q]
            r = flip[s]
            assert y[r] == r
            tiles.append((p, q, r, s, e))
    j = from_cycles([row for p, q, r, s, e in tiles for row in ((p,), (q, r), (s, e))])
    backward = inv(mul(j, z))
    old = {perm[5 * (i // 4) + i % 4]: i for i in range(len(f))}
    assert len(tiles) * 4 == len(f)
    assert all(
        tuple(old[x] for x in tile[:4])
        == tuple(range(4 * (old[tile[0]] // 4), 4 * (old[tile[0]] // 4) + 4))
        for tile in tiles
    )
    assert all(old[backward[v]] == f[u] for v, u in old.items())


def check(f, samples, rng):
    m = len(f) // 4
    mu = slots(f)
    pi = local(m, (1, 0, 4, 2, 3, 7, 5, 6))
    l = mul(local(m, (0, 2, 1, 3)), inv(f))
    d = mul(local(m, (1, 2, 3, 0)), inv(f))
    a = trace(l, range(3, 4 * m, 4))
    b = trace(d, range(1, 4 * m, 4))
    v = len(cycles(l)) + len(cycles(d)) - len(cycles(a)) - len(cycles(b))
    count = len(cycles(mul(pi, mu)))
    assert count == v + len(cycles(mul(inv(a), b)))
    flip = local(m, (1, 0, 3, 2, 4))
    j = local(m, (0, 2, 1, 4, 3))
    y = local(m, (4, 3, 2, 1, 0))
    assert all(len(row) == 5 for row in cycles(mul(flip, y)))
    big = {5 * (i // 4) + i % 4: 5 * (t // 4) + t % 4 for i, t in enumerate(f)}
    seen = 0
    for sig in [inv(a), *samples]:
        big.update({5 * i + 4: 5 * t + 4 for i, t in enumerate(inv(sig))})
        h = inv(tuple(big[i] for i in range(5 * m)))
        z = mul(j, h)
        k = mul(flip, z)
        assert mul(k, k) == mul(y, k, z)
        w = mul(y, z)
        assert len(cycles(z)) + len(cycles(w)) == v + len(cycles(mul(sig, a))) + len(
            cycles(mul(sig, b))
        )
        if not seen:
            assert len(cycles(z)) + len(cycles(w)) == m + count
            words(f, mu, z, flip)
            ren = tuple(rng.sample(range(5 * m), 5 * m))
            recover(*(mul(ren, p, inv(ren)) for p in (y, z, k)), ren, f)
        if components(y, z) == 1 and len(cycles(z)) + len(cycles(w)) == 2 * m + 2:
            # For the converse the slot components must be the tile components.
            ct = components(f, local(m, (1, 2, 3, 0)))
            if components(pi, mu) == ct:
                assert count == m + 2 * ct
        seen += 1
    return seen


def scope_check():
    pi = (1, 0, 4, 2, 3, 7, 5, 6)
    mu = from_cycles([(0, 2), (7, 6), (1, 3), (4, 5)])
    assert len(cycles(mul(pi, mu))) == 3 and components(pi, mu) == 1
    flip = (1, 0, 5, 6, 7, 2, 3, 4)
    assert mul(flip, pi) == mul(pi, flip)


if __name__ == "__main__":
    rng = Random(5577)
    scope_check()
    total = 0
    for m in (1, 2):
        for p in permutations(range(2 * m)):
            for bit in product(range(2), repeat=2 * m):
                total += check(signed(p, bit), permutations(range(m)), rng)
    for m in (3, 5, 11, 23):
        for _ in range(20):
            f = signed(rng.sample(range(2 * m), 2 * m), rng.choices((0, 1), k=2 * m))
            total += check(f, [tuple(rng.sample(range(m), m))], rng)
    print("Verified", total, "five-site lifts")
