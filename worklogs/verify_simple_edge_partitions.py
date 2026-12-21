"""Round trips on simple incidence partitions with arbitrarily redundant sites."""

from collections import Counter
from itertools import combinations, pairwise
from random import Random

from verify_all_commuting_registers import invariants
from verify_common_runs import keep
from verify_register_first_return import hom
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_rooted_order_groups import verify as rooted
from verify_signed_dual_pair import count, cycle_names, plane
from verify_twin_tour import orb


def packets(a, b):
    left, right = cycle_names(a), cycle_names(b)

    def read(p, ns):
        rows = []
        for z in cycles(p):
            for key in sorted({ns[i] for i in z}):
                rows.append(tuple(i for i in z if ns[i] == key))
        return from_cycles(rows)

    j = read(a, right)
    assert j == read(b, left)
    return j


def incidence(a, b, c):
    assert all(plane(u, v) for u, v in combinations((a, b, c), 2))
    j = packets(a, b)
    names = {i: min(z) for z in orb(j, c) for i in z}
    return j, tuple(names[i] for i in range(len(a)))


def groups(a, b, c):
    n = 0
    rows = [[] for _ in a]
    for k, p in enumerate((a, b, c)):
        for z in cycles(p):
            if k < 2 and 0 in z:
                continue
            n += 1
            for i in z:
                rows[i].append(n)
    return invariants(n, rows), hom(n, rows, {})


def expand(a, lists):
    return from_cycles([sum((lists[i] for i in z), ()) for z in cycles(a)])


def prune(j, c, reps, rng):
    n = len(c)
    ids = list(range(2 * n))
    x, y = cycle_names(j), cycle_names(c)
    result = set()
    for i in reps + rng.sample(range(n), n):
        k, h = ids[x[i]], ids[n + y[i]]
        if k != h:
            result.add(i)
            ids = [k if z == h else z for z in ids]
    assert set(reps) <= result
    degree = Counter(y[i] for i in result)
    return sorted(i for i in result if i in reps or degree[y[i]] > 1)


def path(a, b, c):
    n = len(c)
    lists = [(i,) for i in range(n)]
    links = []
    k = n
    for row in cycles(c):
        if len(row) == 1:
            links.append(row)
        else:
            for i in row[1:-1]:
                lists[i] = (i, k)
                k += 1
            links.extend((lists[i][-1], j) for i, j in pairwise(row))
    t = from_cycles(links)
    last = [x[-1] for x in lists]
    u, w = expand(a, lists), expand(b, lists)
    for r, s in ((u, a), (w, b)):
        q = mul(inv(r), t)
        assert keep(q, last) == mul(inv(s), c)
        assert count(q) == count(mul(inv(s), c))
    return u, w, t, last


def partition(names, reps):
    return frozenset(
        frozenset(j for j, i in enumerate(reps) if names[i] == k) for k in set(names)
    )


def verify(a, b, c, rng, stats):
    n = len(a)
    j, ns = incidence(a, b, c)
    reps = [rng.choice(z) for z in cycles(j)]
    rng.shuffle(reps)
    v = count(a) + count(b)
    h = len(reps)
    a0, b0 = keep(a, reps), keep(b, reps)
    parts = partition(ns, reps)
    assert len(parts) == h + 2 - v
    old = groups(a, b, c)
    assert groups(a0, b0, from_cycles([tuple(z) for z in parts])) == old
    sites = prune(j, c, reps, rng)
    x, y, z = (keep(p, sites) for p in (a, b, c))
    f, d = incidence(x, y, z)
    assert partition(d, [sites.index(i) for i in reps]) == parts
    assert count(f) + count(z) - len(sites) == len(parts)
    assert count(mul(inv(f), z)) == len(parts)

    u, w, t, last = path(x, y, z)
    chosen = [last[sites.index(i)] for i in reps]
    assert (keep(u, chosen), keep(w, chosen)) == (a0, b0)
    jt, dt = incidence(u, w, t)
    assert partition(dt, chosen) == parts
    assert len(cycles(jt)) == h
    assert all(sum(t[i] == i for i in e) <= 1 for e in cycles(jt))
    assert count(t) == len(t) + 2 - v
    assert h <= len(t) <= 3 * h
    assert groups(u, w, t) == old
    stats["trials"] += 1
    stats["lost sites"] += n - len(sites)
    stats["path insertions"] += len(t) - len(sites)
    stats["coarser than cycles"] += int(count(t) > len(parts))
    if old[0] == (0, []) and 4 <= len(t) <= 6 and stats["rooted tests"] < 35:
        rooted(u, w, mul(inv(jt), t), rng)
        stats["rooted tests"] += 1


def main():
    rng = Random(35204)
    stats = Counter()
    for n in range(1, 8):
        for _ in range(24):
            while True:
                p = tuple(rng.sample(range(n), n))
                q = tuple(rng.sample(range(n), n))
                if not plane(p, q):
                    continue
                a, b = p, q
                c = tuple(rng.sample(range(n), n))
                if count(a) + count(b) + count(c) != n + 2:
                    continue
                if not plane(a, c) or not plane(b, c):
                    continue
                j = packets(a, b)
                if count(j) + count(c) - n != len(orb(j, c)):
                    continue
                break
            verify(a, b, c, rng, stats)
            k = n
            lists = []
            for i in range(n):
                w = rng.randrange(4)
                lists.append((i,) + tuple(range(k, k + w)))
                k += w
            verify(*(expand(p, lists) for p in (a, b, c)), rng, stats)
    assert min(stats.values()) > 0
    print(dict(stats))


if __name__ == "__main__":
    main()
