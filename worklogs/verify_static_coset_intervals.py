"""Run python3 -B worklogs/verify_static_coset_intervals.py."""

from itertools import pairwise, product
from random import Random

from verify_direct_paired_walks import construct as direct_walks
from verify_letter_choices import chart
from verify_positive_three_letter_return import inv, mul, orbits


def permutation(rows):
    p = [None] * sum(map(len, rows))
    for row in rows:
        for i, j in zip(row, row[1:] + row[:1], strict=True):
            assert p[i] is None
            p[i] = j
    assert None not in p
    return tuple(p)


def build(k, intervals):
    """The k path positions are numbered 1 through k in the inputs."""
    assert k and intervals and all(1 <= a <= b <= k for a, b in intervals)
    m = len(intervals)
    visits = [[] for _ in range(k)]
    positions = {}
    rows = [[z] for z in range(k)]
    for t, (a, b) in enumerate(intervals):
        word = [k + t]
        for j in range(a, b + 1):
            i = k + m + len(positions)
            positions[j, t] = i
            visits[j - 1].append(i)
            word.append(i)
        rows.append(word)
    path = [[z] + (v if z % 2 == 0 else v[::-1]) for z, v in enumerate(visits)]
    r = permutation(path + [[k + t] for t in range(m)])
    return r, permutation(rows), positions


def recover(r, p, root):
    """Read all intervals and their time order from a common path position."""
    assert p[root] == root
    path = [i for i in range(len(p)) if p[i] == i]
    row_of = {}
    for z in path:
        i = r[z]
        while i != z:
            assert i not in row_of
            row_of[i] = z
            i = r[i]
    pairs = {(row_of[i], row_of[p[i]]) for i in row_of if p[i] in row_of}
    sequence = list(set(path) - {y for x, y in pairs})
    assert len(sequence) == 1
    step = dict(pairs)
    while sequence[-1] in step:
        sequence.append(step[sequence[-1]])
    assert len(sequence) == len(path)
    number = {j: h + 1 for h, j in enumerate(sequence)}
    owner = {}
    for q in range(len(r)):
        if r[q] == q:
            i, sites = p[q], []
            while i != q:
                sites.append(i)
                i = p[i]
            block = [number[row_of[s]] for s in sites]
            assert block == list(range(block[0], block[-1] + 1))
            for site in sites:
                owner[site] = (block[0], block[-1])
    time = []
    i = r[root]
    while i != root:
        time.append(owner[i])
        i = r[i]
    return time if number[root] % 2 else time[::-1]


def check(k, intervals, rng):
    r, p, positions = build(k, intervals)
    m, d = len(intervals), len(r)
    total = sum(b - a + 1 for a, b in intervals)
    even = sum((b - a) % 2 for a, b in intervals)
    assert d == k + m + total
    assert chart(r, p) == (1, 2)
    assert len(list(orbits(r))) == len(list(orbits(p))) == k + m
    D, L = mul(r, p), mul(r, p, r, inv(p))
    fixed = {i for i in range(d) if L[i] == i}
    # Check the gap count using the two consecutive time lists only.
    predicted = set()
    for j in range(1, k):
        left = [t for t in range(m) if (j, t) in positions]
        right = [t for t in range(m) if (j + 1, t) in positions]
        common = set(pairwise(left)) & set(pairwise(right))
        assert common or set(left) & set(right)
        for t, u in common:
            predicted.add(positions[j + 1, t if j % 2 else u])
    assert fixed == predicted
    anchors = set(range(k + m))
    assert not anchors & fixed
    assert all(anchors.intersection(orbit) for orbit in orbits(D))
    starts = sum(a == 1 for a, _ in intervals)
    ends = sum(b == k for _, b in intervals)
    breaks = d - len(fixed)
    assert breaks <= 2 * k - 1 + 4 * m - starts - ends
    # Verify the symbolic elimination schedule. W at an R-fixed site is one.
    # The conjugacy relation transports this down each nontrivial P-cycle.
    killed = {i for i in range(d) if r[i] == i}
    for q in range(k, k + m):
        i = q
        while p[i] != q:
            assert i in killed
            i = p[i]
            killed.add(i)
    assert killed == set(range(k, d))
    # Each path row has one remaining difference, at its P-fixed site.
    for z in range(k):
        i = r[z]
        assert i != z
        while i != z:
            assert i in killed
            i = r[i]
        killed.add(z)
    assert len(killed) == d
    # On constant row values, the P-fixed products kill every path name.
    # Each other product now contains exactly its own private letter.
    for word in orbits(p):
        if len(word) == 1:
            assert word[0] < k
        else:
            assert [i for i in word if r[i] == i] == [word[0]]
    kinds = ["A" if len(c) % 2 else "B" for c in orbits(p)]
    count, length = direct_walks(r, p, kinds)
    assert count == breaks
    assert length == 3 * d + 2 * breaks + k + even
    if max(a for a, _ in intervals) <= min(b for _, b in intervals):
        root = (
            rng.randint(max(a for a, _ in intervals), min(b for _, b in intervals)) - 1
        )
        z = tuple(rng.sample(range(d), d))
        assert recover(mul(z, r, inv(z)), mul(z, p, inv(z)), z[root]) == intervals


def main():
    rng = Random(247731)
    for k in range(1, 7):
        pairs = [(a, b) for a in range(1, k + 1) for b in range(a, k + 1)]
        for x, y in product(pairs, repeat=2):
            check(k, [x, (1, k), y], rng)
        if k > 1:
            check(k, [(i, i + 1) for i in range(1, k)], rng)
    for k, m in [(2, 81), (5, 159), (13, 38), (27, 29)]:
        # Repetitions, many more queries than path names, and two full orders.
        c = (k + 1) // 2
        queries = [(rng.randint(1, c), rng.randint(c, k)) for _ in range(m)]
        check(k, queries + [(1, c), (c, k)], rng)
        check(
            2 * k - 1,
            list(
                zip(
                    rng.sample(range(1, k + 1), k),
                    rng.sample(range(k, 2 * k), k),
                    strict=True,
                )
            ),
            rng,
        )
    print("Static intervals, radial turns, RP breaks, costs and inverse verified.")


if __name__ == "__main__":
    main()
