"""Check the completion theorem and split-rank constraint.

Run python3 -B worklogs/verify_closing_the_partial_permutation.py.
"""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import comb, prod

from verify_comparison_of_two_orders import (
    count,
    direct,
    inv,
    mul,
    nullity,
    orbits,
    perm,
    solves,
    tree_words,
)


def prefix(r, t):
    return count(r) + count(mul(inv(r), t)) == len(r) + count(t)


def closing(f):
    """An unspecified arrow is None. Follow incoming arrows back to the start."""
    pred = {j: i for i, j in enumerate(f) if j is not None}
    out = list(f)
    for i, j in enumerate(f):
        if j is None:
            start = i
            while start in pred:
                start = pred[start]
            out[i] = start
    return tuple(out)


def partition(*gens):
    return {frozenset(orb) for orb in orbits(*gens)}


def reduced_system(x, v):
    return tuple(
        sorted((v[i], i, x[i]) if x[i] != i else (v[i], -1, -1) for i in range(len(x)))
    )


def split_test(x, f, nu, stats):
    """Test every vertex split obtained by a mask of the sites."""
    n = len(x)
    ell = len(orbits(f, nu))
    y = mul(nu, x, nu)
    pairs = [(i, j, nu[i], nu[j]) for i, j in enumerate(x) if i < j]
    m = len(pairs)
    assert count(f) == m + 1 and count(y) == n - m
    assert nullity(n, tree_words(x, f, nu)) == ell - 1
    splits = set()
    for mask in range(1 << n):
        parts = []
        for c in orbits(f):
            for side in range(2):
                part = tuple(i for i in c if (mask >> i) & 1 == side)
                if part:
                    parts.append(part)
        p = perm(n, *parts)
        if p in splits:
            continue
        splits.add(p)
        h = len(orbits(p, x, y))
        g = len(orbits(p, nu))
        j = len(orbits(p, x, y, nu))
        rows = [
            [k + 1 for k, box in enumerate(pairs) for i in box if i in part]
            for part in parts
        ]
        rank = m - nullity(m, rows)
        assert m + 1 - ell <= rank <= len(parts) - h - g + j
        assert h + g - j <= len(parts) - m - 1 + ell
        stats["splits"] += 1


def verify(shift, x, partial, completions, stats):
    n = len(shift)
    f = mul(inv(x), shift)
    nu = closing(partial)
    assert nu in completions
    target = {j for j in partial if j is not None}
    y = mul(nu, x, inv(nu))
    sigma = mul(nu, f)
    common = reduced_system(x, nu)
    orbit_scores = {}
    binary = set()
    nonabelian = set()
    prefixes = set()
    scores = {}
    for v in completions:
        rho = mul(v, inv(nu))
        assert all(rho[i] == i for i in target)
        assert count(v) == count(nu) + count(rho) - n
        assert mul(v, x, inv(v)) == y
        assert reduced_system(x, v) == common
        p = mul(v, inv(x))
        a, b = mul(shift, p), inv(v)
        rows = direct(n, shift, p, a, b)
        score = count(a) + count(b) + count(mul(b, a))
        scores[v] = score
        assert score == count(mul(f, v)) + count(v) + count(mul(shift, inv(y)))
        if prefix(inv(rho), sigma):
            prefixes.add(v)
        d = nullity(n, rows)
        orbit_scores[v] = partition(a, b)
        if d == 0:
            binary.add(v)
            assert score == n + 2 * len(orbit_scores[v])
        if n <= 4:
            if not any(
                any(values) and solves(values, rows)
                for values in product(range(6), repeat=n)
            ):
                nonabelian.add(v)
            stats["S3 comparisons"] += 1
        stats["completions"] += 1
    assert {v for v in scores if scores[v] == max(scores.values())} == prefixes
    sizes = [len(set(c) - target) for c in orbits(sigma)]
    assert len(prefixes) == prod(comb(2 * k, k) // (k + 1) for k in sizes)
    for group in [binary, nonabelian]:
        if group:
            assert group == prefixes and nu in group
            assert all(orbit_scores[v] == orbit_scores[nu] for v in group)
    if binary:
        stats["binary full rank partial maps"] += 1
        if len(orbit_scores[nu]) > 1:
            stats["disconnected full rank partial maps"] += 1
        if all(x[j] == j for j in target) and inv(x) == x:
            assert nu == inv(nu)
            split_test(x, f, nu, stats)
    stats["partial maps"] += 1


def main():
    stats = Counter()
    for n in range(1, 6):
        shift = perm(n, list(range(n)))
        for x in permutations(range(n)):
            if not prefix(x, shift):
                continue
            groups = defaultdict(list)
            for v in permutations(range(n)):
                partial = tuple(v[i] if x[i] != i else None for i in range(n))
                groups[partial].append(v)
            for partial, vs in groups.items():
                verify(shift, x, partial, vs, stats)
    for n, cycles, sites in [
        (9, [(0, 2), (4, 6)], (1, 3, 5, 7)),
        (9, [(0, 1), (4, 5)], (2, 3, 6, 7)),
        (7, [(0, 1, 2)], (3, 4, 5)),
    ]:
        shift = perm(n, list(range(n)))
        x = perm(n, *cycles)
        assert prefix(x, shift)
        for images in permutations(sites):
            it = iter(images)
            partial = tuple(next(it) if i != x[i] else None for i in range(n))
            vs = []
            for rest in permutations(sorted(set(range(n)) - set(sites))):
                it = iter(rest)
                vs.append(tuple(a if a is not None else next(it) for a in partial))
            verify(shift, x, partial, vs, stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
