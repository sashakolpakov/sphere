"""Verify the witnessed four-factor reduction and its partial-map inverse, in path order."""

from collections import Counter
from itertools import pairwise
from random import Random

from verify_complementary_matching_forests import orbit_labels
from verify_positive_tree_branch_extension import cycles, inverse


def path(*perms):
    out = list(range(len(perms[0])))
    for p in perms:
        out = [p[i] for i in out]
    return tuple(out)


def random_tree(m, rng):
    # A vertex's cyclic list contains its incoming parent dart (the root has a bud).
    vertices = [[0]]
    edges = []
    for child in range(1, m + 1):
        near, far = 2 * child - 1, 2 * child
        parent = rng.randrange(len(vertices))
        pos = rng.randrange(len(vertices[parent]) + 1)
        vertices[parent].insert(pos, near)
        vertices.append([far])
        edges.append((near, far))
    s = [0] * (2 * m + 1)
    for row in vertices:
        for i, v in enumerate(row):
            s[v] = row[(i + 1) % len(row)]
    return tuple(s), edges


def invol(n, edges):
    p = list(range(n))
    for a, b in edges:
        p[a], p[b] = b, a
    return tuple(p)


def merged_labels(labels, pairs):
    labels = list(labels)
    for a, b in pairs:
        x, y = labels[a], labels[b]
        if x != y:
            labels = [x if z == y else z for z in labels]
    return labels


def check(s, edges, rng, passing_seed, drop, stats):
    n = len(s)
    m = len(edges)
    w = invol(n, edges)
    p = path(s, w)
    assert len(cycles(p)) == 1
    seen = {rng.choice(c) for c in cycles(s) if not drop or rng.randrange(2)}
    loose = m + 1 - len(seen)
    u = sorted(set(range(n)) - seen)
    assert len(u) == m + loose
    chosen = list(edges) if passing_seed else [e for e in edges if rng.randrange(2)]
    b = invol(n, chosen)
    comp = path(w, b)
    a = list(range(n))
    perm = u.copy()
    if not passing_seed:
        rng.shuffle(perm)
    for x, y in zip(u, perm):
        a[x] = y
    a = tuple(a)
    r = path(a, b)
    assert all(r[x] in (x, w[x]) for x in seen)
    si = inverse(s)
    d, e = path(s, comp, si), path(s, inverse(a), si)
    q = path(inverse(p), r, p, inverse(r))
    target = path(w, q)
    insertion_check(p, r, w, [i for i in range(n) if rng.randrange(4) == 0])
    product = path(a, b, d, e)
    assert sorted(map(len, cycles(target))) == sorted(map(len, cycles(product)))
    base = orbit_labels(b, d)
    assert len(set(base)) == m + 1
    assert len(set(merged_labels(base, [(si[x], x) for x in u]))) == 1

    head = [(x, a[x]) for x in u]
    tail = [(si[x], si[y]) for x, y in head]
    got = merged_labels(base, head + tail)
    orbits = orbit_labels(a, b, d, e)
    assert sorted(
        sorted(i for i in range(n) if got[i] == v) for v in set(got)
    ) == sorted(sorted(i for i in range(n) if orbits[i] == v) for v in set(orbits))
    k = sum(c[0] in u for c in cycles(a))
    o = len(set(orbits))
    assert o <= k + 1
    chi = 2 * n - sum(n - len(cycles(f)) for f in (a, b, d, e, product))
    assert 2 * o >= chi and (2 * o - chi) % 2 == 0
    if len(cycles(target)) != m + 1:
        return
    assert chi == 2 * (k + 1 - loose)
    assert k + 1 - o + (2 * o - chi) // 2 == loose
    stats["passes"] += 1
    stats["double marked"] += int(any(x in seen and y in seen for x, y in edges))
    stats["moving transport"] += int(k < m)

    # Store a single port alignment per folded tree edge and the marked U cycles.
    anchors = [(row[0], si[row[0]]) for row in cycles(a) if row[0] in u]
    recovered = [-1] * n
    ei = inverse(e)
    for x, y in anchors:
        while recovered[x] < 0:
            recovered[x] = y
            x, y = a[x], ei[y]
    assert set(u) == {x for x in range(n) if recovered[x] >= 0}
    for start in sorted(set(range(n)) - set(recovered)):
        x = start
        while recovered[x] >= 0:
            x = recovered[x]
        recovered[x] = start
    assert tuple(recovered) == si
    ws = path(b, si, d, s)
    assert (path(s, ws), ws, path(a, b)) == (p, w, r)


def insertion_check(p, r, w, targets):
    n = len(p)
    xy = {b: (n + 2 * i, n + 2 * i + 1) for i, b in enumerate(targets)}
    pp = list(p) + [-1] * (2 * len(xy))
    extra = [0] * (len(pp) - n)
    for b, (x, y) in xy.items():
        pp[inverse(p)[b]], pp[x], pp[y] = x, y, b
        extra[x - n], extra[y - n] = y, x
    rr = tuple(r) + tuple(extra)
    ww = tuple(w) + tuple(extra)
    r1 = path(inverse(p), r, p)
    q = path(r1, inverse(r))
    qq = path(inverse(pp), rr, pp, inverse(rr))
    for i in range(n):
        segment = [i]
        if i in xy:
            segment.append(xy[i][0])
        if r1[i] in xy:
            segment.append(xy[r1[i]][1])
        segment.append(q[i])
        assert all(qq[j] == k for j, k in pairwise(segment))
    ss = path(pp, ww)
    for b, (x, y) in xy.items():
        assert rr[x] == ww[x] and rr[y] == ww[y]
        assert ss[x] == x and ss[y] == w[b]


def main():
    rng = Random(1951)
    stats = Counter()
    for m in range(1, 19):
        for j in range(45):
            s, edges = random_tree(m, rng)
            check(s, edges, rng, j % 5 == 0, j % 3 == 0, stats)
    assert stats["double marked"] and stats["moving transport"]
    print(
        f"810 tree registrations; {stats['passes']} Euler equalities with exact reconstruction."
    )


if __name__ == "__main__":
    main()
