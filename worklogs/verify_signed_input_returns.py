"""Verify signed returns, the canonical P and the imprimitive family."""

from itertools import permutations, product
from math import comb
from random import Random

from verify_commuting_orbit_trees import count
from verify_cross_label_components import rank
from verify_reflected_commuting_matchings import Reflected
from verify_residue_complements import cycles, inv, mul, prefix
from verify_three_active_roles import two
from verify_two_block_return_endomorphism import eliminate


def tables(r, d, e, p):
    n = len(r)
    u = tuple(range(n))
    x = tuple(range(n, 2 * n)) + u + tuple(range(2 * n, 3 * n))
    l = d + tuple(range(2 * n, 3 * n)) + tuple(range(n, 2 * n))
    b = (
        tuple(r[i] + n * (e[i] < 0) for i in u)
        + tuple(r[i] + n * (e[i] > 0) for i in u)
        + tuple(2 * n + j for j in p)
    )
    a = mul(b, inv(l), x)
    assert mul(x, b) == mul(b, x)
    assert mul(a, x, l) == b
    labels = [-j - 1 for j in u] + [j + 1 for j in range(2 * n)]
    for i in range(3 * n):
        j = i % n
        row = (labels[i], labels[l[x[i]]], -labels[b[i]], -labels[l[i]])
        target = (n + j + 1, e[j] * (r[j] + 1), d[j] + 1, -j - 1)
        if i < n:
            assert row == target[-1:] + target[:-1]
        elif i < 2 * n:
            assert row == tuple(-t for t in reversed(target))
        else:
            assert row == (n + j + 1, j + 1, -n - p[j] - 1, -j - 1)
    return x, b, l, a


def plane(a, l):
    return (
        count(a, l) == 1 and count(a) + count(l) + count(mul(inv(l), a)) == len(a) + 2
    )


def transfer(r, d, e, p, s):
    n = len(p)
    x, b, l, a = tables(r, d, e, p)
    assert plane(a, l)
    swap = tuple((j + 3 * n) % (6 * n) for j in range(6 * n))
    v = Reflected(swap, mul(swap, two(x, inv(x))), two(l, inv(a)))
    assert v.b == two(b, inv(b))
    for i in v.paired:
        if i < 2 * n:
            v.slope(i, 2, 0)
        elif i - 2 * n in s:
            v.slope(i, 0, 1)
        else:
            v.slope(i, 1, 0)
    assert v.check() == 12 * n + 2 * count(r) + count(p)


def canonical(a, n, s):
    free = set(range(n)) - s
    p = list(range(n))
    for i in free:
        j = a[i]
        while j not in free:
            j = a[j]
        p[j] = i
    return tuple(p)


def deficiency(r, d, s):
    return len(r) - rank(
        1 << i if i in s else (1 << i) ^ (1 << r[i]) ^ (1 << d[i])
        for i in range(len(r))
    )


def random_test():
    rng = Random(54918)
    tested = transferred = 0
    for n in range(1, 7):
        u = tuple(range(n))
        for _ in range(120):
            r, d = (tuple(rng.sample(u, n)) for _ in range(2))
            s = {i for i in u if rng.randrange(3) == 0}
            if count(r, d) > 1 or deficiency(r, d, s):
                continue
            e = tuple(rng.choice((-1, 1)) for _ in u)
            _, _, l, a = tables(r, d, e, u)

            def test_p(p, a=a, l=l, n=n):
                b = mul(a, p + tuple(range(n, 3 * n)))
                assert count(b, l) == 1
                return plane(b, l)

            p = canonical(a, n, s)
            ok = test_p(p)
            options = [test_p(v) for v in permutations(u) if all(v[i] == i for i in s)]
            assert ok == any(options)
            if ok and len(set(e)) == 2 and transferred < 30:
                transfer(r, d, e, p, s)
                transferred += 1
            tested += 1
    assert transferred > 5
    return tested


def family(m):
    n = 7 * m
    r = tuple(((2, 13, 0, 1, 5, 4, 3)[j % 7] + 7 * (j // 7)) % n for j in range(n))
    d = tuple((2, 1, 4, 3, 0, 6, 5)[j % 7] + 7 * (j // 7) for j in range(n))
    k = inv(r)
    z = mul(d, k)
    y = mul(k, k, inv(z), r)
    w = mul(z, inv(y))
    assert mul(y, k, z) == mul(k, k)
    assert count(y, z) == 1
    assert (count(z), count(y), count(w)) == (m + 1, 4 * m, 2 * m + 1)
    assert all(
        len({p[j] % 7 for j in range(i, n, 7)}) == 1
        for i in range(7)
        for p in (k, y, z)
    )
    return r, d, k, z, y, w


def ranks(m):
    r, d, k, z, y, w = family(m)
    n = len(k)
    for mask in product((0, 1), repeat=3 * m):
        s = {7 * (j // 3) + 4 + j % 3 for j, b in enumerate(mask) if b}
        a = sum(not s.intersection((7 * i + 4, 7 * i + 5)) for i in range(m))
        b = sum(j % 7 == 6 for j in s)
        assert deficiency(r, d, s) == a + b
        if not a + b:
            eliminate(
                [
                    (i + 1,) if i in s else (r[i] + 1, i + 1, -d[i] - 1)
                    for i in range(n)
                ],
                n,
            )
    h = list(range(n))
    for i in range(4, n, 7):
        h[i], h[i + 1] = i + 1, i
    p = mul(tuple(h), k)
    assert prefix(tuple(h), w)
    transfer(r, d, (-1,) * n, p, set(range(4, n, 7)))
    _, _, l, a = tables(r, d, (-1,) * n, p)
    assert count(a) == count(z) + count(tuple(h))
    assert count(l) == n + count(y)
    assert count(mul(inv(l), a)) == count(mul(y, inv(z), tuple(h)))


def partitions(c):
    if not c:
        yield ()
        return
    # Last site in the block of the first. Split into independent intervals.
    for j in range(len(c)):
        for b in partitions(c[j + 1 :]):
            if j == 0:
                yield ((c[0],),) + b
            else:
                for a in partitions(c[:j]):
                    yield (a[0] + (c[j],),) + a[1:] + b


def catalan(n):
    return comb(2 * n, n) // (n + 1)


def counts(m):
    *_, k, _z, _y, w = family(m)
    n = len(k)
    long = max(cycles(w), key=len)
    plain = decorated = total = 0
    for choice in partitions(long):
        total += 1
        h = list(range(n))
        for block in choice:
            for i, j in zip(block, block[1:] + block[:1], strict=True):
                h[i] = j
        ways = 1
        for i in range(4, n, 7):
            allowed = sum(h[k[j]] == j for j in (i, i + 1))
            ways *= (1 << allowed) - 1
        if ways:
            assert prefix(tuple(h), w)
            plain += 1
            decorated += ways
    assert total == catalan(4 * m)
    for value, b in ((plain, 1), (decorated, 3)):
        assert value == sum(
            comb(m, i) * b**i * catalan(2 * m - i) for i in range(m + 1)
        )
    return plain * 2**m, decorated * 2**m


if __name__ == "__main__":
    print("Canonical return checks", random_test())
    for m in range(1, 5):
        ranks(m)
    print(
        "Unmarked actions and actions with marked returns on named sites",
        [counts(m) for m in range(1, 4)],
    )
