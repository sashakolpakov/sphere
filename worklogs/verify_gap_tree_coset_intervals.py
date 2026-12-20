"""Run python3 -B worklogs/verify_gap_tree_coset_intervals.py."""

from random import Random

from verify_direct_paired_walks import construct as direct_walks
from verify_letter_choices import chart
from verify_positive_three_letter_return import inv, mul, orbits
from verify_static_coset_intervals import permutation


def build(intervals):
    k = len(intervals)
    rows = [[] for _ in range(k + 1)]
    words, sites = [], {}
    for t, (a, b) in enumerate(intervals):
        assert 1 <= a <= b <= k
        word = []
        for j in range(a, b + 1):
            i = len(sites)
            sites[j, t] = i
            rows[j].append(i)
            word.append(i)
        words.append(word)
    assert all(rows[1:])
    for row in rows[2::2]:
        row.reverse()
    return permutation(rows[1:]), permutation(words), sites, rows


def cycle_from(p, i):
    out = [i]
    while p[out[-1]] != i:
        out.append(p[out[-1]])
    return out


def verify_products(p, rows, sites, intervals):
    """Compare the two W identities at a current leaf in exact cyclic order."""
    k = len(intervals)
    rows = rows + [[]]
    owner = {i: t for (j, t), i in sites.items()}
    rows_of_site = {i: j for (j, t), i in sites.items()}
    edges = [set() for _ in range(k + 1)]
    for t, (a, b) in enumerate(intervals):
        edges[a - 1].add(t)
        edges[b].add(t)
    leaves = [j for j in range(k + 1) if len(edges[j]) == 1]
    killed = set()
    while leaves:
        j = leaves.pop()
        if not edges[j]:
            continue
        (t,) = edges[j]
        left = [p[i] for i in rows[j] if owner[i] not in killed]
        right = [i for i in reversed(rows[j + 1]) if owner[i] not in killed]
        assert sum(owner[i] == t for i in left + right) == 1
        a = [i for i in left if owner[i] != t]
        b = [i for i in right if owner[i] != t]
        assert len(a) == len(b)
        if a:
            offset = b.index(a[0])
            assert a == b[offset:] + b[:offset]
        killed.add(t)
        u, v = intervals[t]
        for gap in (u - 1, v):
            edges[gap].remove(t)
            if len(edges[gap]) == 1:
                leaves.append(gap)
    assert killed == set(range(k))
    # Telescoping a query on constant row values leaves just its two gaps.
    for t, (a, b) in enumerate(intervals):
        word = []
        for i in cycle_from(p, sites[a, t]):
            j = rows_of_site[i]
            for x in (-j, j + 1):
                if word and word[-1] == -x:
                    word.pop()
                else:
                    word.append(x)
        assert word == [-a, b + 1]


def recover(r, p, start, origin, c):
    """Only the first row and the time origin at the common row are marked."""
    groups = list(orbits(r))
    row = {i: a for a, group in enumerate(groups) for i in group}
    labels = {row[start]: 1}
    current = row[start]
    while len(labels) < len(groups):
        (current,) = {row[p[i]] for i in groups[current]} - labels.keys()
        labels[current] = len(labels) + 1
    query = {}
    for group in orbits(p):
        support = sorted(labels[row[i]] for i in group)
        assert support == list(range(support[0], support[-1] + 1))
        for i in group:
            query[i] = (support[0], support[-1])
    assert labels[row[origin]] == c
    return [query[i] for i in cycle_from(r if c % 2 else inv(r), origin)]


def check(intervals, rng, c=None):
    k = len(intervals)
    r, p, sites, rows = build(intervals)
    d = len(p)
    assert chart(r, p) == (1, 2)
    D = mul(r, p)
    L = mul(r, p, r, inv(p))
    assert len(list(orbits(L))) == d + 2 - 2 * k
    fixed = {i for i in range(d) if L[i] == i}
    breaks = d - len(fixed)
    assert breaks <= 4 * k - 4
    ends = {sites[b, t] for t, (a, b) in enumerate(intervals)}
    assert all(p[u] not in fixed and D[u] not in fixed for u in ends)
    assert all(ends.intersection(group) for group in orbits(D))
    predicted = set()
    previous = set()
    for j in range(1, k + 1):
        times = [t for t in range(k) if (j, t) in sites]
        pairs = set(zip(times, times[1:] + times[:1])) if len(times) > 1 else set()
        for t, u in pairs & previous:
            predicted.add(sites[j, t if j % 2 == 0 else u])
        previous = pairs
    assert predicted == fixed
    verify_products(p, rows, sites, intervals)

    rows_of_site = {i: j for (j, t), i in sites.items()}
    for i in set(range(d)) - fixed:
        j = i
        while D[j] in fixed:
            assert rows_of_site[D[j]] == rows_of_site[j] + 1
            j = D[j]
    odd = sum(len(group) % 2 for group in orbits(p))
    count, cost = direct_walks(r, p, ["A" if len(w) % 2 else "B" for w in orbits(p)])
    assert (count, cost) == (breaks, 3 * d + 2 * breaks + odd)
    if c is not None:
        z = tuple(rng.sample(range(d), d))
        read = recover(mul(z, r, inv(z)), mul(z, p, inv(z)), z[rows[1][0]], z[sites[c, 0]], c)
        assert read == intervals


def random_tree(k, c, rng):
    left, right = list(range(c)), list(range(c, k + 1))
    edges = [(0, k), (0, k - 1), (1, k)]
    used_left, used_right = left[:2], right[-2:]
    remaining = left[2:] + right[:-2]
    rng.shuffle(remaining)
    for v in remaining:
        if v < c:
            u = rng.choice([i for i in used_right if (v, i) != (c - 1, c)])
            edges.append((v, u))
            used_left.append(v)
        else:
            u = rng.choice([i for i in used_left if (i, v) != (c - 1, c)])
            edges.append((u, v))
            used_right.append(v)
    rng.shuffle(edges)
    return [(i + 1, j) for i, j in edges]


def double_star(s, rng):
    k = 4 * s
    c = 2 * s
    intervals = [(1, j) for j in range(c, k + 1)] + [(i, k) for i in range(2, c + 1)]
    rng.shuffle(intervals)
    check(intervals, rng, c)
    r, p, sites, _ = build(intervals)
    assert all(i != a and i != b for i, (a, b) in enumerate(zip(r, p)))
    D = mul(r, p)
    L = mul(r, p, r, inv(p))
    groups = [set(range(2 * j + 1, 2 * j + 3)) for j in range(s)]
    groups = [part | {v + c for v in part} for part in groups]
    assert len(set.union(*groups)) == k == sum(map(len, groups))
    position = {i: j for (j, t), i in sites.items()}
    for part in groups:
        for word in orbits(p):
            assert sum(position[i] in part for i in word) >= 2
        for start in range(len(p)):
            if L[start] == start:
                continue
            occurrences, i = 0, start
            while True:
                occurrences += 2 * (position[i] in part)
                i = D[i]
                if L[i] != i:
                    break
            assert occurrences != 1


def main():
    rng = Random(7941)
    for s in range(1, 6):
        double_star(s, rng)
    for k in (2, 3, 5, 10, 21):
        ranges = [(1, i) for i in range(1, k + 1)]
        rng.shuffle(ranges)
        check(ranges, rng, 1)
        # Cover all gaps without a common position for the queries.
        if k >= 5:
            ranges = [(1, k), (1, 2), (1, 3)] + [(j, k) for j in [2] + list(range(5, k + 1))]
            rng.shuffle(ranges)
            check(ranges, rng)
    for k in (5, 6, 9, 12, 15, 18):
        for _ in range(5):
            c = rng.randrange(3, k - 1)
            intervals = random_tree(k, c, rng)
            r, p, _, _ = build(intervals)
            assert all(i != a and i != b for i, (a, b) in enumerate(zip(r, p)))
            check(intervals, rng, c)
    print("Gap trees, cyclic W lists, direct turns, static runs and two-mark inverse verified.")


if __name__ == "__main__":
    main()
