"""Check the cycle presentation against packet words and the original square rows."""

from itertools import combinations, permutations, product

from verify_dihedral_packets_with_one_open_return import (
    chi,
    cycles,
    determinant,
    inverse,
    mul,
    packet_stock,
    permutation,
    square,
)
from verify_three_moved_letters import orbit_labels

UNIT = tuple(range(3))
SYM = tuple(permutations(UNIT))


def compose(values):
    x = UNIT
    for y in values:
        x = mul(x, y)
    return x


def word(p, l, u, i):
    result = []
    for _ in range(4):
        result.extend((u[i], inverse(u[l[i]])))
        i = p[l[i]]
    return compose(result)


def basis(p, l, g):
    r = mul(p, mul(l, p))
    v = [compose((g[p[i]], inverse(g[l[p[i]]]), g[r[i]])) for i in range(len(g))]
    d = [word(p, l, g, i) for i in range(len(g))]
    for i in range(len(g)):
        b = mul(v[i], inverse(v[l[i]]))
        assert d[p[i]] == inverse(d[i])
        assert compose((inverse(b), d[i], b)) == d[p[l[i]]]
        assert word(p, l, v, i) == compose([inverse(d[i])] * 3)
    return v, d


def substitute(p, l, f, h, u):
    n = len(p)
    d = [word(p, l, u, i) for i in range(n)]
    closure = [
        compose(d[i] for i in reversed(face)) == UNIT
        for face in cycles(f)
        if h not in face
    ]
    if not all(closure):
        return False
    assert all(compose(d[i] for i in reversed(face)) == UNIT for face in cycles(f))
    a = {h: UNIT}
    todo = [h]
    for i in todo:
        value = compose((inverse(u[i]), d[i], u[i], a[i]))
        for j in (f[i], l[i]):
            if j not in a:
                todo.append(j)
                a[j] = value
            assert a[j] == value
    v = [mul(u[i], a[i]) for i in range(n)]
    assert v[h] == UNIT
    for i in range(n):
        assert mul(d[i], v[i]) == v[f[i]]
        assert v[f[i]] == mul(u[i], a[l[i]])
        assert word(p, l, v, i) == compose([inverse(d[i])] * 3)
    return True


def independent_det(p, l, f, h):
    m = len(f)
    ff = list(f) + [f[h]]
    ff[h] = m
    k, _, z = square((*p, m), (*l, m), tuple(ff))
    z = list(z)
    j = 2 * (m + 1) + m
    z[m], z[j] = z[j], z[m]
    matrix = [[0] * len(k) for _ in k]
    for i, row in enumerate(matrix):
        row[i] += 1
        row[k[i]] += 1
        row[z[i]] -= 1
    return abs(determinant(matrix))


def check(count, nonroot):
    p, l, _, _ = packet_stock(count, False)
    n = len(p)
    root = sorted(set(range(n)).difference(*nonroot))
    h = root[0]
    f = permutation(n, [root, *nonroot])
    assert all(chi(f, x) == 2 and orbit_labels(f, x)[1] == 1 for x in (p, l))
    t = len(nonroot)
    rows = [[0] * count for _ in nonroot]
    for row, c in zip(rows, nonroot):
        for i in c:
            row[i // 8] += (-1) ** i
    gram = [[sum(x * y for x, y in zip(a, b)) for b in rows] for a in rows]
    total = sum(
        determinant([[row[j] for j in sub] for row in rows]) ** 2
        for sub in combinations(range(count), t)
    )
    assert determinant(gram) == total == independent_det(p, l, f, h)
    if total:
        a = mul(p, inverse(f))
        b = mul(l, inverse(f))
        owner, orbits = orbit_labels(a, b)
        assert orbits == count - t + 1
        assert chi(a, b) == 2 * orbits
        if total == 1:
            for j in range(count):
                assert (owner[8 * j] == owner[8 * j + 1]) == any(row[j] for row in rows)
    if total == 1 and t > 0:
        active = [j for j in range(count) if any(row[j] for row in rows)]
        assert len(active) == t
        kept = [i for i in range(n) if i // 8 in active]

        def restrict(c):
            return [kept.index(i) for i in c if i in kept]

        lists = [restrict(c) for c in [root, *nonroot]]
        assert all(lists)
        ff = permutation(len(kept), lists)
        for x in p, l:
            xx = tuple(kept.index(x[i]) for i in kept)
            assert orbit_labels(ff, xx)[1] == 1 and chi(ff, xx) == 2
    solutions = 0
    for values in product(SYM, repeat=t):
        u = [UNIT] * n
        for c, value in zip(nonroot, values):
            for i in c:
                u[i] = value
        solutions += substitute(p, l, f, h, u)
    return total, solutions


def main():
    p, l, _, _ = packet_stock(1, False)
    generators = [SYM[(i * i + 2 * i + 3) % 6] for i in range(8)]
    for i, j in product(SYM, repeat=2):
        generators[:2] = i, j
        basis(p, l, generators)
    assert check(1, []) == (1, 1)
    assert check(1, [[4, 2, 0]]) == (9, 3)
    assert check(1, [[0], [2]])[0] == 0
    assert check(2, [[0, 8]])[0] == 2
    assert check(2, [[0]]) == (1, 1)
    assert check(3, [[0], [8]]) == (1, 1)
    assert check(3, [[4, 2, 0], [12, 10, 8]]) == (81, 9)
    print(
        "Verified noncommutative transports, rectangular Gram determinants and deletion."
    )


if __name__ == "__main__":
    main()
