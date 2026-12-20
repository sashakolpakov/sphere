"""Compare the six involutions with the exact odd-path presentation."""

from random import Random

from verify_alternating_transport_products import many
from verify_batched_rotation_faces import UnionFind
from verify_odd_path_universal import normalize
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_schreier_fibre_forests import bank, beta, ct, model, orbits


def prism(n):
    # Indices 0,1,2,3 on each end denote L,R,P,G respectively.
    rot = from_cycles(
        [
            [8 * i + k for k in row[:: 1 - 2 * (i % 2)]]
            for i in range(n)
            for row in ([2, 0, 3, 1], [6, 5, 7, 4])
        ]
    )
    turns = from_cycles(
        [
            [8 * i + x, 8 * ((i + j) % n) + y]
            for i in range(n)
            for x, j, y in [(2, 0, 6), (0, -1, 5), (3, -1, 7), (1, 1, 4)]
        ]
    )
    assert ct(rot, turns) == 1
    assert len(cycles(mul(rot, turns))) == 2 * n + 2


def lifts(a, b, x, y):
    m = len(a)
    e = tuple(range(m))

    def op(*rules):
        return tuple(k * m + i for k, p in rules for i in p)

    s = [
        op((0, x), (1, x), (2, e), (3, e)),
        op((1, x), (0, x), (3, b), (2, b)),
        op((3, a), (2, y), (1, y), (0, a)),
        op((0, e), (1, y), (2, y), (3, e)),
        op((0, many([a, b, a])), (3, many([b, a])), (2, a), (1, many([a, b]))),
        op((2, a), (1, b), (0, a), (3, a)),
    ]
    return s


def rows(s, z):
    for i, p in enumerate(s):
        j = (i + 1) % len(s)
        for orbit in cycles(many([p, s[j]])):
            yield tuple(t for a in orbit for t in (z[i][a], z[j][p[a]]) if t)
    for a in range(len(s[0])):
        w = []
        for i, p in enumerate(s):
            if z[i][a]:
                w.append(z[i][a])
            a = p[a]
        yield tuple(w)


def check(x, y):
    m = len(x)
    a = tuple((-i) % m for i in range(m))
    b = tuple((1 - i) % m for i in range(m))
    s = lifts(a, b, x, y)
    assert all(p == inv(p) for p in s)
    assert many(s) == tuple(range(4 * m))
    u, v, w = [many(s[i : i + 2]) for i in [0, 2, 4]]
    assert ct(u, v) == 1 and [len(cycles(z)) for z in (u, v, w)] == [2 * m, 2 * m, 2]
    assert all(
        any(s[4][i] == i or s[5][i] == i for i in comp) for comp in orbits(*s[4:])
    )
    xl, _ = bank(b, x, 0)
    yl, _ = bank(a, y, m // 2)
    e = [0] * m
    z = [xl + xl + e + e] * 2 + [e + yl + yl + e] * 2 + [e * 4] * 2
    assert all(k == -z[i][p[j]] for i, p in enumerate(s) for j, k in enumerate(z[i]))
    _, old = model(a, b, x, y)
    assert {normalize(t) for t in rows(s, z)} - {()} == {normalize(t) for t in old} - {
        ()
    }
    uf = UnionFind(4 * m)
    terms = []
    n = 0
    for p in s:
        cur = [0] * (4 * m)
        for i, j in enumerate(p):
            if i < j and not uf.join(i, j):
                n += 1
                cur[i] = n
                cur[j] = -n
        terms.append(cur)
    assert beta(n, rows(s, terms)) == beta(m - 1, old)


def main():
    rng = Random(713)
    for n in (4, 6, 8, 10, 32):
        prism(n)
    for m in (1, 3, 5, 7, 11, 19, 37, 81):

        def matching(size=m):
            p = list(range(size))
            v = rng.sample(p, size)
            for i, j in zip(v[:-1:2], v[1::2], strict=True):
                p[i], p[j] = j, i
            return tuple(p)

        for _ in range(12):
            check(matching(), matching())
    print("Local rotations, six involutions, signed words and binary ranks verified.")


if __name__ == "__main__":
    main()
