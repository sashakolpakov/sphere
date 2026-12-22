"""Check the tree of part orbits and reconstruct from anonymous plane pairs."""

from itertools import pairwise, permutations
from math import gcd
from random import Random

from verify_cubic_involution_tree import defect
from verify_residue_complements import clock, cycles, from_cycles, inv, mul
from verify_three_letter_square_root import c, orbits


def walk(p, x):
    yield x
    y = p[x]
    while y != x:
        yield y
        y = p[y]


def names(rows):
    t = [None] * sum(map(len, rows))
    for i, row in enumerate(rows):
        for x in row:
            t[x] = i
    return t


def order(a, b, x):
    row = [x]
    seen = {x}
    for i in row:
        for y in (a[i], b[i]):
            if y not in seen:
                row.append(y)
                seen.add(y)
    return row


def encode(r, s, h, mark):
    d = len(r)
    m = c(r)
    v = mul(s, inv(h))
    y = mul(h, h, s, inv(h), inv(h))
    assert c(s) == 1 and c(v) == m
    assert c(mul(r, s)) == c(mul(r, y)) == d + 1 - m
    blocks = cycles(r)
    part = names(blocks)
    p = tuple(part[h[w[0]]] for w in blocks)
    assert all(part[h[i]] == p[part[i]] for i in range(d))
    rows = list(blocks) + [
        [i, h[i], j, h[j]] for z in cycles(v) for i, j in pairwise(z)
    ]
    assert defect(d, rows) == 0
    assert defect(m, [[part[i] for i in row] for row in cycles(v)]) == 0
    assert c(h) == c(p) and all(len(z) % 2 for z in blocks)
    assert mul(h, h, r) == mul(r, h, h)
    lam = mul(s, r)
    u = mul(inv(r), inv(h))
    assert mul(lam, u) == v
    components = orbits(lam, u)
    assert c(p) == len(components) and c(u) == 2 * c(p) - 1
    joint_seen = set()
    star_seen = set()

    def joint(x, root=False):
        nodes = order(lam, u, x)
        assert not joint_seen.intersection(nodes)
        joint_seen.update(nodes)
        reg = {v: i for i, v in enumerate(nodes)}
        a, b = [tuple(reg[g[i]] for i in nodes) for g in (lam, u)]
        assert c(a) + c(b) + c(mul(a, b)) == len(nodes) + 2
        children = [star(nodes[w[0]]) for w in cycles(b) if root or w[0] != 0]
        return a, b, children

    def star(x):
        orbit = set(walk(p, part[x]))
        assert not orbit.intersection(star_seen)
        star_seen.update(orbit)
        k = len(orbit)
        z = list(walk(r, x))
        length = len(z)
        units = []
        y = x
        for _ in range(k):
            new = list(walk(r, u[y]))
            a = new.index(u[r[y]])
            assert gcd(a, length) == 1
            assert [u[i] for i in walk(r, y)] == [
                new[(i * a) % length] for i in range(length)
            ]
            units.append(a)
            y = u[y]
        shift = z.index(y)
        t = gcd(length, shift)
        for i, q in enumerate(z):
            for _ in range(k):
                q = u[q]
            assert q == z[(i + shift) % length]
        return k, shift, units, [joint(z[i]) for i in range(1, t)]

    tree = joint(mark, True)
    assert len(joint_seen) == d and len(star_seen) == m
    return tree


def decode(tree):
    lam, u, r = [], [], []

    def joint(data, root=False):
        a, b, children = data
        base = len(u)
        lam.extend(base + i for i in a)
        u.extend(base + i for i in b)
        r.extend([-1] * len(b))
        roots = [base + w[0] for w in cycles(b) if root or w[0] != 0]
        for x, child in zip(roots, children, strict=True):
            star(x, child)
        return base

    def star(x, data):
        k, shift, units, children = data
        marks = [x] + [joint(t) for t in children]
        length = sum(len(list(walk(u, y))) for y in marks) // k
        assert gcd(length, shift) == len(marks)
        pos = [-1] * length
        for j, y in enumerate(marks):
            for a, i in enumerate(walk(u, y)):
                if a % k == 0:
                    pos[(j + (a // k) * shift) % length] = i
        assert -1 not in pos
        for unit in units:
            for i, j in zip(pos, pos[1:] + pos[:1]):
                assert r[i] == -1
                r[i] = j
            inv_unit = pow(unit, -1, length)
            pos = [u[pos[(i * inv_unit) % length]] for i in range(length)]

    joint(tree, True)
    r = tuple(r)
    return r, mul(tuple(lam), inv(r)), mul(inv(tuple(u)), inv(r))


def check(r, s, h, rng):
    d = len(r)
    g = tuple(rng.sample(range(d), d))
    renamed = tuple(mul(g, p, inv(g)) for p in (r, s, h))
    mark = rng.randrange(d)
    tree = encode(*renamed, g[mark])
    assert tree == encode(r, s, h, mark)
    decoded = decode(tree)
    original = list(walk(s, mark))
    reg = [None] * d
    for x, y in zip(walk(decoded[1], 0), original, strict=True):
        reg[x] = y
    reg = tuple(reg)
    assert tuple(mul(reg, p, inv(reg)) for p in decoded) == (r, s, h)


def two_parts(length, t, a):
    # Two large parts exchanged by H. Attach t-1 singletons at distinct
    # residues so that every U-cycle is incident with its own plane pair.
    d = 2 * length + t - 1
    z = tuple(range(length))
    r = from_cycles(
        [z[::-1], tuple(i + length for i in z[::-1])]
        + [(2 * length + i,) for i in range(t - 1)]
    )
    b = pow(a, -1, length)
    u = tuple(
        [length + (a * i) % length for i in z]
        + [(b * i + t) % length for i in z]
        + list(range(2 * length, d))
    )
    lam = list(range(d))
    lam[0], lam[length] = length, 0
    for i in range(1, t):
        j = 2 * length + i - 1
        lam[i], lam[j] = j, i
    return r, mul(tuple(lam), inv(r)), mul(inv(u), inv(r))


def main():
    rng = Random(1953)
    count = 0
    for length in (1, 3, 5, 7, 9, 15, 21, 25, 27, 35, 45, 63):
        for t in range(1, length + 1):
            if length % t:
                continue
            for a in (1, 2, 4, 8, -1):
                if gcd(1 + pow(a, -1, length) - t, length) != 1:
                    continue
                check(*two_parts(length, t, a), rng)
                count += 1
    print(
        "Verified",
        count,
        "trees with two exchanged parts and arbitrary site relabelling",
    )
    cases = 0
    for d in range(1, 6):
        s = clock(d)
        for r in permutations(range(d)):
            m = c(r)
            if c(mul(r, s)) != d + 1 - m:
                continue
            rows = cycles(r)
            part = names(rows)
            for h in permutations(range(d)):
                if any(part[h[r[i]]] != part[h[i]] for i in range(d)):
                    continue
                v = mul(s, inv(h))
                if c(v) != m or c(mul(r, h, h, s, inv(h), inv(h))) != d + 1 - m:
                    continue
                if defect(
                    d,
                    list(rows)
                    + [[i, h[i], j, h[j]] for w in cycles(v) for i, j in pairwise(w)],
                ):
                    continue
                check(r, s, h, rng)
                cases += 1
    print(
        "Checked rank and anonymous recovery on all small binary passes through five sites",
        cases,
    )


if __name__ == "__main__":
    main()
