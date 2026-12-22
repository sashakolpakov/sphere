"""Check the free and pinned parity cuts, group elimination and ladder decoder."""

from collections import Counter, deque
from random import Random

from verify_one_extra_return import orbits
from verify_residue_complements import cycles, inv, mul


def lengths(*permutations):
    return sum(len(cycles(p)) for p in permutations)


def classes(p):
    return {i: row[0] for row in cycles(p) for i in row}


def build(n, pin):
    m = 3 * n
    x = [(i + n) % m for i in range(m)]
    k = [i ^ 1 for i in range(n)]
    k += [n + (i + 1 if i % 2 else i - 1) for i in range(n)]
    k[n], k[2 * n - 1] = n, 2 * n - 1
    k += [2 * n + (i + 1) % n for i in range(n)]
    k[1], k[n] = n, 0
    if pin:
        x.append(m)
        k[n] = m
        k.append(0)
    return tuple(x), tuple(k)


def check_words(x, k, n, pin):
    v = mul(x, k, inv(x))
    assert orbits(k, v) == 1
    assert lengths(k, v, mul(k, inv(v))) == len(k) + 2
    assert lengths(k) == n + 1
    a = classes(k)
    if pin:
        assert a[3 * n] == a[0]
    else:
        assert any(0 in row and x[0] in row for row in cycles(mul(k, inv(v))))
    assert a[0] == a[n]
    # Starting with one formal generator, each elimination only uses its powers.
    powers = {a[0]: 0 if pin else 1}
    count = 0
    for i in range(n):
        row = [a[i], a[i + n], a[i + 2 * n]]
        left = [j for j in row if j not in powers]
        assert len(left) <= 1
        if left:
            powers[left[0]] = -sum(powers.get(j, 0) for j in row)
            count += 1
        assert sum(powers[j] for j in row) == 0
    assert count == n and len(powers) == n + 1
    assert set(powers.values()) == ({0} if pin else {1, -2})


def distance(adj, start, end):
    q = deque([start])
    dist = {start: 0}
    while q:
        i = q.popleft()
        if i == end:
            return dist[i]
        for j in adj[i]:
            if j not in dist:
                dist[j] = dist[i] + 1
                q.append(j)
    raise AssertionError("disconnected graph")


def recover(adj, n, pin, choices):
    # Vertices carry independent scrambled names, with a shore bit.
    a = {i: set(neighbours) for i, neighbours in adj.items()}

    def only(test):
        (i,) = [v for v in a if test(v)]
        return i

    def drop(i, j):
        a[i].remove(j)
        a[j].remove(i)

    l1 = only(lambda i: i[0] == 0 and len(a[i]) == 3)
    rn = only(lambda i: i[0] == 1 and len(a[i]) == 3)
    drop(l1, rn)
    out = {}
    if pin:
        lo = only(lambda i: i[0] == 0 and len(a[i]) == 1)
        ro = only(lambda i: i[0] == 1 and len(a[i]) == 1)
        (r1,) = a[lo]
        out[lo] = ro
        drop(lo, r1)
        drop(ro, l1)
    else:
        r1 = sorted(a[l1])[choices[0]]
        drop(l1, r1)
    ln = sorted(a[rn])[choices[1]]
    drop(ln, rn)
    u, v = l1, r1
    for i in range(n):
        assert u[0] != v[0]
        out[(u, v)[i % 2]] = (v, u)[i % 2]
        if i + 1 < n:
            (uu,) = a[u]
            (vv,) = a[v]
            drop(u, uu)
            drop(v, vv)
            u, v = uu, vv
    assert not any(a.values())
    return out


def check(n, pin, rng):
    x, k = build(n, pin)
    check_words(x, k, n, pin)
    y = mul(k, x, inv(k))
    assert orbits(x, y) == 1
    assert lengths(x, y, mul(x, inv(y))) == len(k) + 2 * pin

    left = [(0, i) for i in rng.sample(range(n + pin), n + pin)]
    right = [(1, i) for i in rng.sample(range(n + pin), n + pin)]
    lc = {i: left[j] for j, row in enumerate(cycles(x)) for i in row}
    rc = {k[i]: right[j] for j, row in enumerate(cycles(x)) for i in row}
    assert all(rc[i] == rc[y[i]] for i in range(len(y)))
    adj = {i: Counter() for i in left + right}
    for i in range(len(k)):
        adj[lc[i]][rc[i]] += 1
        adj[rc[i]][lc[i]] += 1
    mates = dict(zip(left, right))
    cut = set(left[1:n:2]) | set(right[0:n:2])
    assert sum((mates[i] in cut) != (i in cut) for i in left) == n
    assert sum(c for i in cut for j, c in adj[i].items() if j not in cut) == 2
    assert all(adj[right[i]][left[i + 1]] == 2 for i in range(n - 1))
    ds = [distance(adj, i, mates[i]) for i in left[:n]]
    assert all(d >= 1 + 2 * min(i, n - 1 - i) for i, d in enumerate(ds))
    assert sum(ds) >= n * n // 2 and (pin or sum(ds) == n * n // 2)
    bit = lambda a, b, c: sorted(set(adj[a]) - {c}).index(b)
    choices = (
        0 if pin else bit(left[0], right[0], right[n - 1]),
        bit(right[n - 1], left[n - 1], left[0]),
    )
    assert recover(adj, n, pin, choices) == mates


def main():
    rng = Random(432)
    for n in (4, 6, 8, 10, 24, 50, 100, 258):
        for pin in (0, 1):
            check(n, pin, rng)
        print("checked free and pinned cuts", n)


if __name__ == "__main__":
    main()
