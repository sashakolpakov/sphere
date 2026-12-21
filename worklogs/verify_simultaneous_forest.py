"""Verify the two face kernels and decoding after simultaneous deletions."""

from collections import Counter
from itertools import combinations, permutations, product

from verify_residue_complements import cycles, inv


def comp(a, b):
    return tuple(a[i] for i in b)


def rows(a):
    return [sum(1 << i for i in s) for s in cycles(a)]


def rank(family):
    pivots = {}
    for w in family:
        while w:
            i = w.bit_length()
            if i not in pivots:
                pivots[i] = w
                break
            w ^= pivots[i]
    return len(pivots)


def orbits(*perms):
    ids = list(range(len(perms[0])))
    for p in perms:
        for i, j in enumerate(p):
            if ids[i] != ids[j]:
                ids = [x if x != ids[j] else ids[i] for x in ids]
    return ids


def plane(a, b):
    return len(rows(a)) + len(rows(b)) + len(rows(comp(inv(a), b))) == len(a) + 2 * len(
        set(orbits(a, b))
    )


def check(a, b, c, stats):
    n = len(a)
    if len(set(orbits(a, b, c))) != 1 or not plane(a, c) or not plane(b, c):
        return
    ta, tb, tc = rows(a), rows(b), rows(c)
    ab = orbits(a, b)
    blocks = len(set(ab))
    vertices = blocks + len(set(orbits(a, c))) + len(set(orbits(b, c)))
    if rank(ta + tb + tc) != len(ta + tb + tc) - vertices + 1:
        return
    stats["passing"] += 1
    stats["transitive" if blocks == 1 else "disconnected"] += 1
    fixed = {}
    labels = ab[:]
    for i, j in enumerate(c):
        if labels[i] != labels[j]:
            labels = [x if x != labels[j] else labels[i] for x in labels]
            fixed[i] = j
    assert len(fixed) == blocks - 1
    x, y = comp(inv(a), c), comp(inv(b), c)
    edges = rows(x) + rows(y)
    assert rank(edges + tc) == n - blocks + 1
    for v in set(ab):
        word = sum((1 << i) for i in range(n) if (ab[i] == v) != (ab[c[i]] == v))
        assert all((word & z).bit_count() % 2 == 0 for z in edges + tc)
    assert rank(edges + tc + [1 << i for i in fixed]) == n
    ncuts = n - rank(edges)
    for cut in combinations(range(n), ncuts):
        if len(
            {s for s in tc if any(s >> i & 1 and i not in fixed for i in cut)}
        ) != sum(i not in fixed for i in cut):
            continue
        if rank(edges + [1 << i for i in cut]) != n:
            continue
        known = {i: inv(a)[c[i]] for i in cut}
        f = list(range(n))
        for i in known.keys() - set(known.values()):
            j = i
            while j in known:
                f[known[j]] = j
                j = known[j]
            f[i] = j
        xp = comp(f, x)
        for i in range(n):
            j = x[i]
            while j in known:
                j = x[j]
            assert xp[i] == (i if i in known else j)
        v = comp(f, comp(inv(a), b))
        assert comp(xp, inv(y)) == v
        assert n - len(rows(v)) == 2 * n - len(rows(xp)) - len(rows(y))
        assert comp(a, comp(inv(f), xp)) == c
        stats["nonempty cut"] += bool(cut)
        stats["run length at least two"] += any(j in known for j in known.values())
        return
    raise AssertionError("no forest with distinct deleted colours")


def main():
    stats = Counter()
    for n in range(1, 5):
        for a, b, c in product(permutations(range(n)), repeat=3):
            check(a, b, c, stats)
    n = 12
    identity = tuple(range(n))
    full = tuple((i + 1) % n for i in range(n))
    check(identity, identity, full, stats)
    assert (
        stats["transitive"]
        and stats["disconnected"]
        and stats["run length at least two"]
    )
    print(dict(stats))


if __name__ == "__main__":
    main()
