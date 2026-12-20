"""Check interleaved gauges and the two orbit trees, without a sphere oracle."""

from argparse import ArgumentParser
from itertools import permutations
from random import Random

from verify_one_walk_free_group import inverse, mul
from verify_two_block_free_identity import inserted


def transfer(r, d, q):
    n = len(r)
    assert all(d[r[i]] == inverse(d[i]) and q[r[i]] == inverse(q[i]) for i in range(n))
    assert not mul(*(d[i] + q[i] for i in range(n)))
    budget = sum(len(d[i]) + len(q[i]) for i in range(n) if i < r[i])
    w = [None] * n
    fresh = n // 2
    for i, j in enumerate(r):
        if i < j:
            fresh += 1
            w[i] = [fresh]
            w[j] = mul(inverse(d[i]), w[i], inverse(q[i]))
            # After killing the new letters, recover the old normal generators.
            assert inverse(mul([x for x in w[j] if abs(x) <= n // 2])) == mul(
                q[i], d[i]
            )

    u = [[]]
    for i in range(n):
        u.append(mul(u[-1], q[i - 1], d[i]))
    assert not u[-1]
    gauges = [mul(inverse(q[-1]), a) for a in u[1:]]
    assert mul(*w) == mul(*(a + w[j] + inverse(a) for j, a in zip(r, gauges)))
    size = sum(map(len, w)) + sum(
        len(mul(inverse(a), b)) for a, b in zip([[]] + gauges, gauges)
    )
    assert size <= n + 4 * budget

    prev = inverse(gauges[-1])
    for i, j in enumerate(r):
        step = mul(inverse(gauges[i - 1]), gauges[i])
        prev = mul(inverse(w[j]), inverse(step), prev, w[i])
        assert prev == q[i] and mul(w[i], inverse(prev), inverse(w[j])) == d[i]


def words(rng):
    count = 0
    for m in range(1, 6):
        for pi in permutations(range(1, m + 1)):
            a = inserted(pi, rng.choices([1, -1], k=m))
            order = list(pi) + list(range(m, 0, -1))
            r = tuple(
                (order.index(i, m) if j < m else order.index(i))
                for j, i in enumerate(order)
            )
            d = [[-i] for i in pi] + [[i] for i in range(m, 0, -1)]
            q = [mul([i], a[i]) for i in pi] + [
                inverse(mul([i], a[i])) for i in range(m, 0, -1)
            ]
            transfer(r, d, q)
            count += 1

    # Interleave the two occurrences by free adjacent switches UV -> V V^-1 U V.
    for m in range(2, 13):
        d = [[] for _ in range(2 * m)]
        q = [[x] for j in range(1, m + 1) for x in (j, -j)]
        order = list(range(2 * m))
        for _ in range(3 * m):
            k = rng.randrange(2 * m - 1)
            i, j = order[k : k + 2]
            v = mul(d[j], q[j])
            d[i] = mul(inverse(v), d[i])
            q[i] = mul(q[i], v)
            d[i ^ 1], q[i ^ 1] = inverse(d[i]), inverse(q[i])
            order[k : k + 2] = j, i
        transfer(
            [order.index(i ^ 1) for i in order],
            [d[i] for i in order],
            [q[i] for i in order],
        )
        count += 1
    return count


def prod(*args):
    ans = list(range(len(args[0])))
    for p in reversed(args):
        ans = [p[i] for i in ans]
    return tuple(ans)


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def parts(*args):
    unseen = set(range(len(args[0])))
    while unseen:
        block = [unseen.pop()]
        for i in block:
            for p in args:
                if p[i] in unseen:
                    block.append(p[i])
                    unseen.remove(p[i])
        yield block


def o(*args):
    return len(list(parts(*args)))


def kernel(rows, n, prime):
    rows = [[x % prime for x in row] for row in rows]
    piv = []
    for j in range(n):
        k = next((i for i in range(len(piv), len(rows)) if rows[i][j]), None)
        if k is None:
            continue
        i = len(piv)
        rows[k], rows[i] = rows[i], rows[k]
        pivot = rows[i] = [(x * pow(rows[i][j], -1, prime)) % prime for x in rows[i]]
        for t, row in enumerate(rows):
            if t != i and row[j]:
                rows[t] = [(x - row[j] * y) % prime for x, y in zip(row, pivot)]
        piv.append(j)
    basis = []
    for f in range(n):
        if f not in piv:
            a = [0] * n
            a[f] = 1
            for j, row in zip(piv, rows):
                a[j] = -row[f] % prime
            basis.append(a)
    return basis


def ranks(r, c):
    n = len(r)
    # Slots 2j, 2j+1 carry Q at the previous site and d at this site.
    rows = [[x for j in block for x in (2 * j, 2 * j + 1)] for block in parts(c)]
    v = [x for j in range(n) for x in (2 * j + 1, 2 * c[j])]
    mates = [x for j in range(n) for x in (2 * ((r[j - 1] + 1) % n), 2 * r[j] + 1)]
    k, f = o(v, mates), o(prod(v, mates))
    edges = [i for i, j in enumerate(r) if i < j]

    def label(j, t):
        return 2 * edges.index(min(j, r[j])) + t, 1 if j < r[j] else -1

    slots = [a for j in range(n) for a in (label((j - 1) % n, 0), label(j, 1))]
    mat = []
    for row in rows:
        a = [0] * n
        for i in row:
            j, s = slots[i]
            a[j] += s
        mat.append(a)
    kills = mat + [[int(i // 2 == j) for i in range(n)] for j in range(n // 2)]
    dead = len(kernel(kills, n, 2))

    # Check the radical by evaluating the ordered double sum modulo 3.
    space = [[s * x[i] for i, s in slots] for x in kernel(mat, n, 3)]
    assert len(space) == n - len(rows) + k
    form = [[0] * len(space) for _ in space]
    for row in rows:
        for j, t in enumerate(row):
            for u in row[:j]:
                for a, x in enumerate(space):
                    for b, y in enumerate(space):
                        form[a][b] += x[u] * y[t] - x[t] * y[u]
    assert len(kernel(form, len(space), 3)) == f - k
    return k, f, dead


def test(r, c):
    n = len(r)
    m = n // 2
    a = tuple((i - 1) % n for i in c)
    h = prod(inv(a), r, a, r)
    k, f, dead = ranks(r, c)
    g, p = o(a, r), o(h, r)
    assert k == o(c, h, r) and f == o(prod(c, h))
    assert dead >= g and o(h) == 2 * p
    if f < o(c) or dead > m - o(c) + k:
        return None
    u, v = o(a, h), o(c, h)
    assert u == 2 * g and p == g + k - 1 and u + v == 2 * p + 1
    assert f == o(c) and v == 2 * k - 1
    for x in (a, c):
        assert o(x) + o(h) + o(prod(x, h)) == n + 2 * o(x, h)
    assert all(not set(b).intersection(r[i] for i in b) for b in parts(a, h))

    if c not in matchings_cache[n]:
        return "partition"
    # Reconstruct each partial reversal on the exceptional cycles.
    ch, hi = prod(c, h), inv(h)
    bad = {i for i in range(n) if ch[i] != hi[c[i]]}
    assert bad == {i for i in range(n) if ch[ch[i]] != i}
    assert len(bad) <= 3 * sum(i == ch[i] for i in range(n))
    recovered = {h[i]: ch[i] for i in bad}
    for block in parts(h):
        if bad.isdisjoint(block):
            assert bad.isdisjoint(c[i] for i in block)
            recovered[block[0]] = c[block[0]]
    for root in list(recovered):
        while root not in bad and h[root] not in recovered:
            recovered[h[root]] = hi[recovered[root]]
            root = h[root]
    assert tuple(recovered[i] for i in range(n)) == c

    parity = {(i - j) % 2 for i, j in enumerate(r)}
    assert parity != {0}
    if parity != {1}:
        return "mixed"
    p = tuple(c[i] // 2 for i in range(0, n, 2))
    t = tuple(r[i] // 2 for i in range(0, n, 2))
    s = tuple((i + 1) % m for i in range(m))
    x, z = prod(t, inv(p)), prod(p, s, t)
    assert prod(x, z) == prod(z, x)
    ab, hb = (tuple(x[i] // 2 for i in range(1, n, 2)) for x in (a, h))
    assert hb == prod(z, inv(x))
    assert o(ab, hb) == g and o(x, z) == k and o(hb) == g + k - 1
    assert t == prod(ab, z) and p == prod(inv(x), t) and s == prod(inv(p), inv(ab))
    return "opposite"


def matchings(sites):
    if not sites:
        yield {}
        return
    i = sites[0]
    for j in sites[1:]:
        for rest in matchings([x for x in sites[1:] if x != j]):
            yield {i: j, j: i, **rest}


matchings_cache = {
    n: {tuple(d[i] for i in range(n)) for d in matchings(list(range(n)))}
    for n in (2, 4, 6, 8)
}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--full",
        action="store_true",
        help="include all noncrossing cuts on eight sites",
    )
    full = parser.parse_args().full
    checked = words(Random(3921))
    counts = {}
    for n, rs in matchings_cache.items():
        for c in permutations(range(n)) if full or n < 8 else rs:
            if o(c) + o(tuple((i - 1) % n for i in c)) != n + 1:
                continue
            for r in rs:
                key = test(r, c)
                counts[key] = counts.get(key, 0) + 1
    assert all(counts.get(x) for x in ("partition", "mixed", "opposite"))
    print(
        f"{checked} free identities and {sum(counts.values())} incidence tests passed."
    )


if __name__ == "__main__":
    main()
