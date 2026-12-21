"""Two orders on the paths of the simple F3 incidence problem."""

from collections import Counter
from itertools import pairwise
from random import Random

from verify_all_commuting_registers import invariants
from verify_common_runs import keep
from verify_register_first_return import hom
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_signed_dual_pair import count, cycle_names, plane
from verify_simple_edge_partitions import groups, packets, path


def diagrams(t, f, rng):
    ids = range(1, len(t))
    s = inv(t)
    d, e = mul(f, s), mul(s, f, t)
    assert mul(d, t, t) == mul(t, e)
    left = [[[], []] for _ in t]
    gaps = [[] for _ in t]
    for i in rng.sample(ids, len(ids)):
        if d[i]:
            left[d[i]][rng.randrange(2)].append(i)
        else:
            rng.choice(gaps[1:]).append(i)
    right = [
        [[s[s[h]] for h in line] for line in left[t[i]][::-1]] for i in range(len(t))
    ]
    gaps2 = [[s[s[h]] for h in line] for line in gaps]
    for blocks, gs, function in ((left, gaps, d), (right, gaps2, e)):
        reconstructed = [0] * len(t)
        ends = []
        for i in ids:
            ends.extend(gs[i])
            for line in blocks[i]:
                ends.extend(line)
                for h in line:
                    reconstructed[h] = i
        assert sorted(ends) == list(ids)
        assert tuple(reconstructed) == function
    return left, gaps, right, gaps2


def list_order(blocks, gaps):
    ends = []
    for i in range(1, len(blocks)):
        u, v = blocks[i]
        ends.extend(gaps[i] + u + [-i] + v)
    return ends


def nc(ends):
    stack, seen = [], set()
    for val in map(abs, ends):
        if val in seen:
            if not stack or stack.pop() != val:
                return False
        else:
            seen.add(val)
            stack.append(val)
    return not stack


def build(t, left, gaps, rng):
    s = inv(t)
    ids = range(1, len(t))
    # Include empty direct copies and permit several per gap.
    ra, rb, rc = [], [], []
    hub_a, hub_b = [], []
    direct = []
    for i in ids:
        g = gaps[i]
        if g or i == 1 or rng.randrange(2):
            cuts = sorted([0, rng.randrange(len(g) + 1), len(g)])
            direct.extend((i, g[l:r]) for l, r in pairwise(cuts))
    n, r = len(ids), len(direct)
    a = {i: r + i - 1 for i in ids}
    b = {i: r + n + i - 1 for i in ids}
    c = {i: r + 2 * n + i - 1 for i in ids}

    def sites(ends):
        return [c[s[h]] for h in ends]

    for i in ids:
        for j, (k, g) in enumerate(direct):
            if k == i:
                hub_a.append(j)
                hub_b.append(j)
                rc.append([j] + sites(g))
        hub_a.append(a[i])
        hub_b.append(b[i])
        ra.append([b[i], c[i]])
        rb.append([c[i], a[i]])
        u, v = left[i]
        rc.append([a[i]] + sites(u) + [b[s[i]]] + sites(v))
    return (
        from_cycles([hub_a] + ra),
        from_cycles([hub_b] + rb),
        inv(from_cycles(rc)),
        a,
        b,
        c,
        r,
    )


def check_list(p, q, ends, marks):
    sites = [marks[x] for x in ends]
    position = {x: i for i, x in enumerate(ends)}
    expected = tuple(position[-x] for x in ends[-1:] + ends[:-1])
    difference = mul(inv(p), q)
    assert keep(difference, sites) == expected
    assert count(difference) == count(expected)
    assert plane(p, q) == nc(ends)


def check_register(t, f, left, gaps, right, gaps2):
    ids = range(1, len(t))
    alpha = {i: t[i] for i in ids if any(right[i])}
    p = {0: 0}
    for i, j in alpha.items():
        for source, target in zip(right[i], left[j][::-1], strict=True):
            p.update(zip(source, target, strict=True))
    for source, target in zip(gaps2, gaps, strict=True):
        p.update(zip(source, target, strict=True))
    assert tuple(p[i] for i in range(len(t))) == mul(t, t)
    recovered = {0: 0}
    for i, j in alpha.items():
        x, y = i, j
        while True:
            recovered[x] = y
            recovered[y] = p[x]
            x, y = p[x], p[y]
            if x == i:
                break
    assert all(t[i] == j for i, j in recovered.items())
    assert (len(recovered) == len(t)) == all(
        not z[0] or set(z).intersection(f) for z in cycles(t)
    )
    if 0 not in f[1:] and mul(t, t, t) == tuple(range(len(t))):
        d, e = mul(f, inv(t)), mul(inv(t), f, t)
        for i in ids:
            assert d[i] == t[e[t[i]]]
            assert [[t[h] for h in line] for line in left[t[i]][::-1]] == right[i]
        return True
    return False


def separate(a, b, c):
    # Replace each C cycle by a path. Direct copies are never internal,
    # since each direct copy comes first in its C cycle.
    u, v, w, last = path(a, b, c)
    j = packets(u, v)
    direct = {
        i for i, k in enumerate(cycle_names(a)) if k == 0 and cycle_names(b)[i] == 0
    }
    direct = {last[i] for i in direct}
    assert {j[i] for i in direct} == direct
    js = tuple(i if i in direct else h for i, h in enumerate(j))
    parts = [mul(inv(js), p) for p in (u, v, w)]
    for p in parts[:2]:
        assert all(p[i] == i for i in set(range(len(u))) - set(last))
    assert tuple(keep(p, last) for p in parts) == (a, b, c)
    assert plane(u, v) and plane(u, w) and plane(v, w)
    return len(u) - len(a)


def verify(t, f, rng, stats):
    ids = range(1, len(t))
    left, gaps, right, gaps2 = diagrams(t, f, rng)
    stats["cube"] += check_register(t, f, left, gaps, right, gaps2)
    u, v, w, a, b, c, r = build(t, left, gaps, rng)
    assert plane(u, v)
    assert count(u) + count(v) + count(w) == len(u) + 2
    assert keep(mul(inv(u), v), list(range(r)) + list(b.values())) == tuple(
        range(r + len(ids))
    )
    s = inv(t)
    for p, ends, marks in (
        (
            u,
            list_order(left, gaps),
            {-i: b[s[i]] for i in ids} | {i: c[s[i]] for i in ids},
        ),
        (
            v,
            list_order(right, gaps2),
            {-i: a[t[i]] for i in ids} | {i: c[t[i]] for i in ids},
        ),
    ):
        check_list(p, w, ends, marks)
    # Recover the function and permutation from the partition alone.
    labels = cycle_names(w)
    name = {labels[i]: 0 for i in range(r)}
    name.update({labels[a[i]]: i for i in ids})
    assert all(name[labels[b[i]]] == t[i] and name[labels[c[i]]] == f[i] for i in ids)
    stats["round trips"] += 1
    if len(t) <= 7:
        rows = [[-t[i], -i] + ([f[i]] if f[i] else []) for i in ids]
        assert groups(u, v, w) == (invariants(len(ids), rows), hom(len(ids), rows, {}))
        stats["groups"] += 1
    if plane(u, w) and plane(v, w):
        stats["noncrossing"] += 1
        stats["zero"] += int(0 in f[1:])
        stats["separated sites"] += separate(u, v, w)


def main():
    rng = Random(2605)
    stats = Counter()
    for n in range(1, 20):
        ids = list(range(1, n + 1))
        for _ in range(25):
            t = (0, *rng.sample(ids, n))
            f = (0, *(rng.randrange(n + 1) for _ in ids))
            verify(t, f, rng, stats)
            perm = rng.sample(ids, n)
            triples = [perm[i : i + 3] for i in range(0, n - n % 3, 3)]
            t = from_cycles([[0]] + triples + [[i] for i in perm[n - n % 3 :]])
            verify(t, (0, *rng.choices(ids, k=n)), rng, stats)
        verify(tuple(range(n + 1)), tuple(range(n + 1)), rng, stats)
    assert min(stats.values()) > 0
    print(dict(stats))


if __name__ == "__main__":
    main()
