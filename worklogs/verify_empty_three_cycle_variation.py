"""Verify the eleven-tag family and its reduced integral matrix exactly."""

from collections import Counter
from itertools import permutations


def inv(p):
    return {j: i for i, j in p.items()}


def mul(*perms):
    result = perms[-1]
    for p in reversed(perms[:-1]):
        result = {i: p[j] for i, j in result.items()}
    return result


def cycles(p):
    assert p.keys() == set(p.values())
    seen, result = set(), []
    for i in p:
        if i not in seen:
            j, row = i, []
            while j not in seen:
                seen.add(j)
                row.append(j)
                j = p[j]
            assert j == i
            result.append(row)
    return result


def components(*perms):
    seen, ans = set(), []
    for i in perms[0]:
        if i not in seen:
            orbit = [i]
            seen.add(i)
            for x in orbit:
                for p in perms:
                    if p[x] not in seen:
                        seen.add(p[x])
                        orbit.append(p[x])
            ans.append(orbit)
    return ans


def determinant(matrix):
    """Bareiss elimination with exact divisibility checks."""
    a = [row.copy() for row in matrix]
    n = len(a)
    previous, sign = 1, 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[k][k] * a[i][j] - a[k][j] * a[i][k]
                value, remainder = divmod(num, previous)
                assert remainder == 0
                a[i][j] = value
        previous = a[k][k]
    return sign * a[-1][-1]


def cycles_of_three(n):
    return {i: i - 2 if i % 3 == 2 else i + 1 for i in range(n)}


def make(tau, w, lam):
    n = len(tau)
    q = mul(tau, tau, tau)
    ell, r = mul(q, w), mul(w, q)
    sigma = mul(tau, lam)
    one = dict(enumerate(range(n)))
    assert mul(ell, ell) == mul(r, r) == one
    assert all(len(row) == 3 for row in cycles(w))
    assert mul(lam, w) == mul(w, lam)
    assert mul(lam, q) == mul(q, lam)
    assert mul(sigma, sigma, sigma) == q
    il, iw = inv(lam), inv(w)

    def pair(p, i, j):
        assert (i not in p or p[i] == j) and (j not in p or p[j] == i)
        p[i], p[j] = j, i

    def rotate(*names):
        assert z.keys().isdisjoint(names)
        z.update(zip(names, names[1:] + names[:1]))

    a, j, z = {}, {}, {}
    for i in range(n):
        pair(a, ("t", i), ("b", i))
        pair(a, ("y", i), ("e", i))
        pair(a, ("z", tau[i]), ("d", i))
        pair(a, ("h", i), ("a", i))
        pair(a, ("u", i), ("v", q[i]))
        pair(a, ("c", i), ("c", r[i]))

        pair(j, ("t", i), ("d", lam[i]))
        pair(j, ("y", i), ("u", lam[i]))
        pair(j, ("z", i), ("v", lam[i]))
        pair(j, ("h", i), ("c", il[i]))
        pair(j, ("b", i), ("e", q[i]))
        pair(j, ("a", i), ("a", ell[i]))

        rotate(("d", i), ("t", tau[i]), ("v", q[i]))
        rotate(("e", i), ("z", i))
        rotate(("y", i), ("c", i), ("b", i))
        rotate(("h", i), ("u", q[i]), ("a", iw[i]))

    assert a.keys() == j.keys() == z.keys() and len(a) == 11 * n
    big_w, k = mul(z, a), mul(z, j)
    y = mul(z, a, inv(z))
    assert mul(y, z) == big_w
    assert mul(j, z, j) == mul(a, j, z)
    assert mul(k, k) == mul(y, k, z)
    assert mul(big_w, j) == mul(k, z, inv(k))
    s = mul(tau, q, ell, inv(tau))
    rs = mul(r, s)
    seventh = mul(*([big_w] * 7))
    for i in range(n):
        assert big_w["t", i] == ("y", i)
        assert big_w["y", i] == ("z", i)
        assert big_w["z", i] == ("t", i)
        assert big_w["h", i] == ("h", w[i])
        assert seventh["b", i] == ("b", rs[i])
        assert k["t", i] == ("t", sigma[i])
    assert len(cycles(big_w)) == n + len(cycles(w)) + len(cycles(rs))
    assert len(components(a, big_w)) == len(components(r, s))
    assert len(cycles(a)) + len(cycles(z)) + len(cycles(big_w)) - 11 * n == (
        len(cycles(r)) + len(cycles(s)) + len(cycles(rs)) - n
    )

    u = {x for x in a if x[0] in "tyzh"}
    assert u.isdisjoint({a[x] for x in u} | {j[x] for x in u})
    internal = [row for row in cycles(k) if u.issuperset(row)]
    assert {i for row in internal for i in row} == {("t", i) for i in range(n)}
    assert sorted(map(len, internal)) == sorted(map(len, cycles(sigma)))

    names = dict(zip(sorted(a), range(11 * n)))
    native = [[0] * len(names) for _ in names]

    def value(x):
        return (x[0] in "tyzc") - (x[0] in "hduv")

    for v, idx in names.items():
        assert (value(v) + value(k[v]) - value(z[v])) % 3 == 0
        native[idx][idx] += 1
        native[idx][names[k[v]]] += 1
        native[idx][names[z[v]]] -= 1

    reduced = [[0] * n for _ in range(n)]
    for i in range(n):
        for source, sign in ((i, 1), (q[i], 1), (r[i], -1)):
            x = source
            for _ in range(4):
                reduced[i][x] += sign
                x = sigma[x]
        reduced[i][q[i]] -= 1
    assert all(sum(row) == 3 for row in reduced)
    assert all(sum(col) == 3 for col in zip(*reduced))
    return a, j, z, big_w, k, native, reduced


def automorphisms(*perms):
    """A transitive action has at most one automorphism per root image."""
    root = next(iter(perms[0]))
    for dest in perms[0]:
        image, queue = {root: dest}, [root]
        for x in queue:
            for p in perms:
                if p[x] not in image:
                    image[p[x]] = p[image[x]]
                    queue.append(p[x])
        assert len(image) == len(perms[0])
        if len(set(image.values())) == len(image) and all(
            mul(p, image) == mul(image, p) for p in perms
        ):
            yield image


def example(values, changed, signed, centralizer):
    n = len(values)
    w, tau, lam = cycles_of_three(n), dict(enumerate(values)), dict(enumerate(changed))
    one = dict(enumerate(range(n)))
    first, second = make(tau, w, one), make(tau, w, lam)
    a, j, z, big_w, k, _, _ = first
    assert (a, z, big_w) == (second[0], second[2], second[3])
    jp = second[1]
    u = {x for x in a if x[0] in "tyzh"}
    assert {x for x in u if j[x] != jp[x]} == u
    assert {x: j[x] for x in a if x not in u and j[x] not in u} == {
        x: jp[x] for x in a if x not in u and jp[x] not in u
    }
    assert len(components(a, big_w)) == 1
    assert len(cycles(a)) + len(cycles(z)) + len(cycles(big_w)) == len(a) + 2
    for _, mate, _, _, perm, native, reduced in (first, second):
        assert len(components(mate, big_w)) == 1
        assert determinant(native) == signed
        assert abs(determinant(reduced)) == abs(signed)
        full = {x for x in u if perm[x] in u and perm[perm[x]] in u}
        assert full == {("t", i) for i in range(n)}
        for i in range(n):
            assert mate[z["y", i]][0] == "h"
    autos = list(automorphisms(a, z))
    assert len(autos) == centralizer
    conjugacies = sum(mul(p, j) == mul(jp, p) for p in autos)
    assert conjugacies == (1 if n == 6 else 0)
    print(
        f"{len(a)} names, det {signed}, centralizer {len(autos)}, "
        f"conjugacies {conjugacies}, W {sorted(map(len, cycles(big_w)))}, "
        f"K {sorted(map(len, cycles(k)))}"
    )


def small_checks():
    """Include shortened internal cycles and fixed points."""
    count = Counter()
    for n in (3, 6):
        w = cycles_of_three(n)
        for values in permutations(range(n)):
            tau = dict(enumerate(values))
            q = mul(tau, tau, tau)
            ell = mul(q, w)
            one = dict(enumerate(range(n)))
            if mul(ell, ell) != one:
                continue
            for lam in (one, w, inv(w)):
                if mul(lam, q) != mul(q, lam):
                    continue
                sig = mul(tau, lam)
                if mul(sig, sig, sig) != q:
                    continue
                *_, native, reduced = make(tau, w, lam)
                det = determinant(reduced)
                assert not det % 9
                assert abs(determinant(native)) == abs(det)
                count[abs(det)] += 1
    assert count[27] and count[9]
    print("Additional determinant checks by absolute value", dict(count))


if __name__ == "__main__":
    example(
        [1, 2, 3, 6, 0, 8, 14, 12, 13, 11, 7, 10, 4, 9, 5],
        [1, 2, 0, 6, 7, 8, 14, 12, 13, 11, 9, 10, 4, 5, 3],
        9,
        1,
    )
    example([3, 2, 0, 5, 1, 4], [1, 2, 0, 5, 3, 4], -9, 2)
    small_checks()
