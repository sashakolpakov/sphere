"""Check the two-edge-cut doubling, both coordinate systems, and word elimination."""

from itertools import product
from random import Random

from verify_free_cubic_trees import labels, path, tree
from verify_one_extra_return import orbits
from verify_residue_complements import cycles, inv, mul


def swap(n, i, j):
    p = list(range(n))
    p[i], p[j] = p[j], p[i]
    return tuple(p)


def first_return(k, omitted):
    p = list(range(len(k)))
    for row in cycles(k):
        rest = [i for i in row if i not in omitted]
        assert rest
        for i, j in zip(rest, rest[1:] + rest[:1]):
            p[i] = j
    return tuple(p)


def exchange(k, p):
    m = len(k)
    return tuple(m + i for i in k) + inv(p)


def size(p):
    return len(cycles(p))


def check_words(k, x, kk, s, omitted):
    """Confirm each step of the noncommutative cancellations by its local rule."""
    m = len(k)
    lab = labels(kk)
    assert all(lab[i] == lab[m + k[i]] for i in range(m) if i != s)
    assert kk[s] == s
    parent = list(range(2 * m))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    def merge(i, j):
        parent[root(j)] = root(i)

    for i, j in enumerate(kk):
        merge(i, j)

    def equal(i):
        return root(m + i) == root(m + k[i])

    assert all(equal(i) for i in omitted)
    pending = set(range(m)) - omitted
    while pending:
        before = len(pending)
        for row in cycles(k):
            todo = set(row) & pending
            if len(todo) == 1:
                (i,) = todo
                assert equal(i)
                pending.remove(i)
        for row in cycles(x):
            if s in row:
                continue
            todo = set(row) & pending
            if len(todo) == 1:
                (i,) = todo
                # Both triple words hold in identical cyclic order.
                assert all(root(j) == root(m + j) for j in row if j != i)
                merge(i, m + i)
                assert equal(i)
                pending.remove(i)
        assert len(pending) < before

    # The final free letter is uniquely recovered at the root triple.
    assert all(root(i) == root(m + i) for i in range(m) if i != s)
    assert root(s) != root(m + s)
    merge(s, m + s)
    assert all(equal(i) for i in range(m))
    assert len({root(i) for i in range(2 * m)}) == size(k)


def check(x, k, j, omitted, s, rng):
    m = len(k)
    n = m // 3
    assert size(x) == n and size(k) == n + 1
    v = mul(x, k, inv(x))
    y = mul(k, x, inv(k))
    f = mul(y, inv(x))
    assert size(f) == n and labels(f)[j] == labels(f)[x[j]]

    p = first_return(k, omitted)
    assert size(mul(k, inv(p))) == 2 * n
    xx = x + tuple(m + i for i in x)
    k0 = exchange(k, p)
    tau = swap(2 * m, s, m + k[s])
    kk = mul(tau, k0)
    assert size(kk) == 2 * n + 1
    assert kk[s] == s and kk[m + s] == m + k[s]
    check_words(k, x, kk, s, omitted)
    y0 = mul(k0, xx, inv(k0))
    f0 = mul(y0, inv(xx))
    assert y0[:m] == mul(inv(p), x, p)
    assert y0[m:] == tuple(m + i for i in y)
    assert orbits(x, y0[:m]) == 1
    assert size(f0[:m]) == n + 2
    assert labels(f0)[s] != labels(f0)[xx[s]]
    yy = mul(kk, xx, inv(kk))
    vv = mul(xx, kk, inv(xx))
    ff = mul(yy, inv(xx))
    assert orbits(kk, vv) == orbits(xx, yy) == 1
    assert ff == mul(kk, inv(vv)) == mul(tau, f0, xx, tau, inv(xx))
    assert size(ff) == 2 * n
    assert labels(ff)[m + j] == labels(ff)[m + x[j]]

    # The cut takes X vertices on plus and Y images of X vertices on minus.
    left = labels(xx)
    right = {kk[i]: left[i] for i in range(2 * m)}
    assert all(right[i] == right[yy[i]] for i in range(2 * m))
    cut_x = {left[i] for i in range(m)}
    cut_y = {right[kk[i]] for i in range(m, 2 * m)}
    assert cut_y.isdisjoint(cut_x) and len(cut_x | cut_y) == 2 * n
    assert sum((left[i] in cut_x) != (right[i] in cut_y) for i in range(2 * m)) == 2

    # Recover the coefficients from the two subsets and two sites.
    xp = first_return(v, {x[i] for i in omitted})
    assert vv == mul(swap(2 * m, x[s], m + v[x[s]]), exchange(v, xp))
    assert xx[:m] == x

    # Rename just the plus side in the other coordinate system.
    rename = tuple(rng.sample(range(m), m))
    p1 = mul(rename, p, inv(rename))
    z = rename + tuple(range(m, 2 * m))
    xx1, yy1, kk1, tau1 = [mul(z, q, inv(z)) for q in (xx, yy, kk, tau)]
    expected = mul(inv(p1), xx1[:m], p1) + tuple(m + i for i in y)
    assert yy1 == mul(tau1, expected, inv(tau1))
    restored = mul(tau1, kk1)
    identify = tuple(p1[restored[m + i]] for i in range(m))
    assert identify == rename
    assert tuple(restored[i] - m for i in identify) == k


def main():
    rng = Random(619)
    for n in (1, 2, 3, 4, 5, 10, 29, 100):
        x = tuple((i + n) % (3 * n) for i in range(3 * n))
        base = (
            path(n, 0)
            + tuple(n + i for i in path(n, 1))
            + tuple(2 * n + (i + 1) % n for i in range(n))
        )
        hits = 0
        for j in range(n) if n <= 5 else (0, n // 2, n - 1):
            k = mul(swap(3 * n, j, n + j), base)
            lab = labels(k)
            triples = cycles(x)
            rows = [[lab[i] for i in row] for row in triples]
            candidates = (
                product(range(3), repeat=n)
                if n <= 5
                else [tuple(0 if i == j else 1 for i in range(n))]
            )
            for choice in candidates:
                if not tree(rows, choice, n + 1):
                    continue
                omitted = {row[(d + 1) % 3] for row, d in zip(triples, choice)}
                for s in sorted(omitted) if n <= 5 else [min(omitted)]:
                    check(x, k, j, omitted, s, rng)
                    hits += 1
        assert hits
        print("checked doubled cubic actions", n, hits)


if __name__ == "__main__":
    main()
