"""Check the three local types and the q-orbit projection on explicit systems.

L is a marked support with no singleton rows. These examples need not
provide two distinct solutions in the same fibre. The local proof uses
only the no-singleton property, and rank is tested separately.
"""

from collections import Counter
from itertools import product

from verify_relative_involutions import binary_rank, compose, cycles
from verify_short_common_returns import coordinates, independent

counts = Counter()


def make_system(mode, r, f):
    """One full site in each W three-cycle, r on those sites."""
    q = compose(r, r, r)
    m = len(r)
    n = 8 * m
    k0 = list(range(m))
    assert sorted(r) == k0
    if mode < 3:
        assert compose(f, f) == q
    else:
        assert all(len(c) in (2, 3) for c in cycles(q))
    t, y, z, b, d, v, c, e = [list(range(i * m, (i + 1) * m)) for i in range(8)]
    j = [-1] * n
    a_z = [-1] * n

    def link(pair):
        u, w = pair
        assert j[u] == j[w] == -1
        j[u], j[w] = w, u

    def circuit(*names):
        for u, w in zip(names, names[1:] + names[:1]):
            assert a_z[u] == -1
            a_z[u] = w

    for i in k0:
        for pair in ((t[i], d[i]), (y[i], c[i]), (z[i], v[i]), (b[i], e[i])):
            link(pair)
        circuit(d[i], t[r[i]], v[q[i]])
        if mode == 1:
            circuit(c[f[i]], z[q[i]], e[i])
            circuit(b[i], y[i])
        else:
            circuit(z[q[i]], e[i])
            if mode == 2:
                circuit(b[i], y[i], c[f[i]])
            else:
                circuit(b[i], y[i])
                a_z[c[i]] = c[q[i]]
    return j, a_z, t, y, z


def check(mode, r, f):
    j, z, full, post, pre = make_system(mode, r, f)
    k, w, a = coordinates(j, z)
    n = len(j)
    l = set(full + post + pre)
    v = {j[i] for i in l}
    s = l | v
    q = compose(r, r, r)
    assert independent(j, z, l) == set(full)
    rows = [(i, k[i], z[i]) for i in range(n)]
    assert all(sum(u in s for u in row) != 1 for row in rows)
    assert {i for i in l if all(u in s for u in rows[i])} == set(full)
    assert all(j[i] not in l and a[i] not in l for i in l)
    for x in full:
        y, b = w[x], a[x]
        h = w[w[q[x]]]
        assert (k[x], y, h) == (r[x], post[x], pre[q[x]])
        assert w[w[y]] == x
        assert j[h] == z[k[x]] and k[h] == j[x] and z[h] == j[b]
        if mode == 1:
            p = j[a[w[q[x]]]]
            assert z[z[h]] != h and k[y] in l
            assert j[y] == a[p] and j[p] == a[w[q[x]]]
        elif mode == 2:
            p = j[z[y]]
            assert z[z[h]] == h and z[y] in v
            assert j[p] == z[y] and j[w[q[x]]] == z[p]
        else:
            assert z[z[h]] == h and k[y] == j[w[q[x]]] and k[y] in v
        if mode != 3:
            assert p == post[f[x]] and f[f[x]] == q[x]

    # Recover the graph of binary edges without using r, f or the mode.
    base = {i: x for x in full for i in (x, w[x], w[w[x]])}
    group = [{x} for x in full]
    for row in rows:
        active = [base[i if i in l else j[i]] for i in row if i in s]
        if len(active) == 2:
            u, d = active
            for h in group[u] | group[d]:
                group[h] = group[u] | group[d]
    classes = sorted(set(map(frozenset, group)), key=min)
    for block in classes:
        orbits = list(filter(lambda c: c[0] in block, cycles(q)))
        assert len(orbits) <= 2
        assert set().union(*orbits) == block
        counts["paired cube orbits"] += len(orbits) == 2

    # The q-orbit matrix detects a kernel vector on all triples.
    kernel = False
    for values in product((0, 1), repeat=len(classes)):
        val = {u: bit for bit, block in zip(values, classes) for u in block}
        h = [val[base[i]] if i in l else 0 for i in range(n)]
        x = [h[i] ^ h[j[i]] for i in range(n)]
        image = [x[i] ^ x[k[i]] ^ x[z[i]] for i in range(n)]
        scores = []
        for c in cycles(r):
            i = c[0]
            score = val[i] ^ val[r[i]] ^ val[r[r[i]]]
            assert all(image[u] == image[j[u]] == score for u in c)
            scores.append(score)
        assert not any(image[u] for u in range(n) if u not in full and j[u] not in full)
        if any(values) and not any(scores):
            kernel = True
    if all(len(c) % 3 == 0 for c in cycles(r)):
        assert kernel and binary_rank(k, z) < n
        counts["forced kernels"] += 1
    counts["type " + str(mode)] += 1


def two_marks(m):
    # Here r is a full cycle of length 6 or 12 and q=r^3.
    # All q orbits exhibit the two-mark pattern. Full rank must fail.
    from verify_independent_return_cubes import check as check_components

    ends = [i for i in range(m) if i % 6 >= 3]
    y, v, b = [
        {i: offset + a for a, i in enumerate(ends)}
        for offset in (2 * m, 5 * m // 2, 3 * m)
    ]
    j = [-1] * (7 * m // 2)
    z = j.copy()
    for i in range(m):
        d, t, h = i + m, (i + 1) % m, (i + 6) % m
        j[i], j[d] = d, i
        z[d] = t
        if i in ends:
            z[t], z[v[h]] = v[h], d
            j[y[i]], j[v[i]] = v[i], y[i]
            j[b[i]] = b[h]
            z[y[i]], z[b[i]] = b[i], y[i]
        else:
            z[t] = d
    k, w, a = coordinates(j, z)
    for i in ends:
        h = (i + 6) % m
        assert w[i] == y[i] and w[y[i]] == (i - 3) % m
        assert a[i] == b[i] and j[b[i]] == b[h]
        assert k[y[i]] == j[h] and w[(i + 3) % m] == h
    assert check_components(j, z, set(range(m)) | set(y.values())) == (1, 3, 4)
    counts["two-mark periods"] += 1


def run():
    for period in (6, 12):
        two_marks(period)
    for m in (1, 3, 5, 7, 9, 15, 21):
        r = [(i + 1) % m for i in range(m)]
        f = [(i + (m + 3) // 2) % m for i in range(m)]
        for mode in (1, 2):
            check(mode, r, f)
    for m in (6, 9):
        check(3, [(i + 1) % m for i in range(m)], None)
    # Two r-cycles with three pairs of q-orbits joined by f.
    for m in (3, 6, 12, 15):
        r = [(i + 1) % m + (i // m) * m for i in range(2 * m)]
        f = [i + m for i in range(m)] + [(i + 3) % m for i in range(m)]
        for mode in (1, 2):
            check(mode, r, f)
    assert counts["paired cube orbits"] > 0
    print(dict(counts))


if __name__ == "__main__":
    run()
