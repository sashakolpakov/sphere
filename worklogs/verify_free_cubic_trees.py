"""Cubic extensions in Z * C3. All products act rightmost first."""

from itertools import product
from random import Random

from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_three_letter_square_root import c, orbits


def labels(p):
    return {i: j for j, row in enumerate(cycles(p)) for i in row}


def first(p, keep):
    out = {}
    for i in keep:
        j = p[i]
        while j not in keep:
            j = p[j]
        out[i] = j
    return out


def basis(rows, d):
    pivot = {}
    for key, values in rows:
        v = [values.count(i) % 3 for i in range(d)]
        for j, a in enumerate(v):
            if not a:
                continue
            if j not in pivot:
                pivot[j] = key, [a * b % 3 for b in v]
                break
            for i, b in enumerate(pivot[j][1]):
                v[i] = (v[i] - a * b) % 3
    return [entry[0] for entry in pivot.values()]


def tree(rows, chosen, d):
    parent = list(range(d))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for row, j in zip(rows, chosen, strict=True):
        a, b = root(row[j - 1]), root(row[j])
        if a == b:
            return False
        parent[a] = b
    return True


def check(k, v, x):
    d = c(k)
    assert mul(x, k) == mul(v, x) and mul(x, x, x) == tuple(range(len(k)))
    lab = labels(k)
    rows = [(row, [lab[i] for i in row]) for row in cycles(x) if len(row) == 3]
    selected = basis(rows, d)
    if len(selected) != d - 1 or d == 1:
        return False
    keep = sorted(i for row in selected for i in row)
    kr, vr = first(k, keep), first(v, keep)
    assert all(vr[x[i]] == x[kr[i]] for i in keep)
    kk, vv = [tuple(keep.index(p[i]) for i in keep) for p in (kr, vr)]
    assert c(kk) == c(vv) == d and len(orbits(kk, vv)) == 1
    if 2 * d + c(mul(k, inv(v))) == len(k) + 2:
        assert 2 * d + c(mul(kk, inv(vv))) == len(kk) + 2
    known = {i: x[i] for i in keep}
    for i in list(known):
        while k[i] not in known:
            known[k[i]] = v[known[i]]
            i = k[i]
    assert tuple(known[i] for i in range(len(k))) == x
    words = [[lab[i] for i in row] for row in selected]
    if d <= 6:
        tests = list(product(range(3), repeat=d - 1))
        trees = [t for t in tests if tree(words, t, d)]
        for e in tests:
            assert any(all(a != b for a, b in zip(t, e, strict=True)) for t in trees)
    return True


def path(n, start):
    p = list(range(n))
    for i in range(start, n - 1, 2):
        p[i], p[i + 1] = i + 1, i
    return tuple(p)


def rotate(row, i):
    pos = row.index(i)
    return row[pos:] + row[:pos]


def universal(n, j):
    a, b = path(n, 0), path(n, 1)
    x = tuple((i + n) % (3 * n) for i in range(3 * n))
    old = a + tuple(n + i for i in b) + tuple(2 * n + (i + 1) % n for i in range(n))
    left, right = [
        rotate(next(row for row in cycles(old) if i in row), i) for i in (j, n + j)
    ]
    other = [row for row in cycles(old) if j not in row and n + j not in row]
    k = from_cycles([left + right] + other)
    v = mul(x, k, inv(x))
    assert 2 * c(k) + c(mul(k, inv(v))) == len(k) + 2
    assert labels(mul(k, inv(v)))[j] == labels(mul(k, inv(v)))[x[j]]
    assert check(k, v, x)
    o = 3 * n
    ko = from_cycles([(o,) + left + right] + other)
    xo = x + (o,)
    vo = mul(xo, ko, inv(xo))
    assert check(ko, vo, xo)
    assert c(mul(ko, inv(vo))) == 1 + c(mul(k, inv(v)))

    # Check the full free-word conjugation on the cyclic rows.
    def reduce(word):
        r = []
        for h in word:
            if r and r[-1] == -h:
                r.pop()
            else:
                r.append(h)
        return tuple(r)

    lab = labels(k)
    g = lab[j] + 1
    for i in range(n):
        u, w, z = (lab[s] + 1 for s in (i, x[i], x[x[i]]))
        assert reduce((-g, u, w, -g, g, z, g)) == reduce((-g, u, w, z, g))
        if i == j:
            assert u == w == g
    assert all(len({i // n == 2 for i in row}) == 1 for row in cycles(k))


if __name__ == "__main__":
    for n in range(1, 13):
        for j in range(n):
            universal(n, j)
    rng = Random(3470)
    hits = 0
    for n in range(1, 7):
        for f in (0, 1, 4):
            m = 3 * n + f
            x = from_cycles(
                [tuple(range(i, i + 3)) for i in range(0, 3 * n, 3)]
                + [(i,) for i in range(3 * n, m)]
            )
            for _ in range(40):
                k = tuple(rng.sample(range(m), m))
                hits += check(k, mul(x, k, inv(x)), x)
    assert hits > 100
    print(f"78 unpinned actions and {hits} additional rank tests passed")


def orbit_word(a, b, c0, part):
    words = {i: [3 * i + j + 1 for j in range(3)] for i in part}
    backward = [inv(p) for p in (a, b, c0)]
    for k in {a[i] for i in part}:
        words[-1 - k] = [-1 - 3 * backward[j][k] - j for j in (2, 1, 0)]
    assert sorted(x for w in words.values() for x in w) == sorted(
        -x for w in words.values() for x in w
    )
    root = part[0]
    while len(words) > 1:
        w = words[root]
        idx = next(j for j, x in enumerate(w) if -x not in w)
        key = next(k for k, row in words.items() if -w[idx] in row)
        row = words.pop(key)
        s = row.index(-w[idx])
        words[root] = w[idx + 1 :] + w[:idx] + row[s + 1 :] + row[:s]
    r = []
    for x in words[root]:
        if r and r[-1] == -x:
            r.pop()
        else:
            r.append(x)
    assert not r


def erase(a, b, c0):
    n = len(a)
    comps = orbits(mul(inv(a), b), mul(inv(a), c0))
    q = {i: j for j, part in enumerate(comps) for i in part}
    for part in comps:
        orbit_word(a, b, c0, part)
    root = list(range(len(comps)))
    keep = []
    ai = inv(a)
    for i in range(n):
        u, v = root[q[i]], root[q[ai[i]]]
        if u == v:
            keep.append(i)
        else:
            root = [u if t == v else t for t in root]
    assert len(set(root)) == 1
    r = len(keep)
    assert r == c(a) + c(b) + c(c0) - 2
    x = tuple((i + n) % (3 * n) for i in range(3 * n))
    p = a + tuple(n + i for i in b) + tuple(2 * n + i for i in c0)
    j = keep[0]
    o = 3 * n
    left, right = [
        rotate(next(row for row in cycles(p) if i in row), i) for i in (j, n + j)
    ]
    other = [row for row in cycles(p) if j not in row and n + j not in row]
    sites = [i + n * t for t in range(3) for i in keep]
    for extra in (False, True):
        k = from_cycles([((o,) if extra else ()) + left + right] + other)
        xx = x + (o,) if extra else x
        v = mul(xx, k, inv(xx))
        live = sites + [o] if extra else sites

        def restrict(p, live=live):
            f = first(p, live)
            return tuple(live.index(f[i]) for i in live)

        kt, vt, xt = map(restrict, (k, v, xx))
        assert check(kt, vt, xt)
        assert c(kt) == c(vt) == r + 1
        assert 2 * (r + 1) + c(mul(kt, inv(vt))) == len(live) + 2
        known = {i: xx[i] for i in live}
        for i in live:
            while k[i] not in known:
                known[k[i]] = v[known[i]]
                i = k[i]
        assert tuple(known[i] for i in range(len(k))) == xx
    return n - r


if __name__ == "__main__":
    discarded = 0
    for n in range(2, 14):
        u = from_cycles([tuple(range(n))])
        for i in range(1, n + 1):
            p = from_cycles([tuple(range(i))] + [(j,) for j in range(i, n)])
            for a, b, c0 in ((u, u, p), (u, p, u), (p, u, u)):
                discarded += erase(a, b, c0)
        assert erase(path(n, 0), path(n, 1), u) == 0
    print(f"Verified noncommuting orbit cancellations for {discarded} erased triples")
