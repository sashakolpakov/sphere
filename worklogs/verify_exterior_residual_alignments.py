"""Exact permutation checks for the exterior-power bound on residual alignments.

Run python3 -B worklogs/verify_exterior_residual_alignments.py. No packages.
"""

from collections import defaultdict
from itertools import combinations
from math import prod
from random import Random

PRIMES = (2, 3, 5, 7, 11)


def compose(a, b):
    return tuple(a[j] for j in b)


def inverse(a):
    out = [None] * len(a)
    for i, j in enumerate(a):
        out[j] = i
    assert None not in out
    return tuple(out)


def orbits(w, *perms):
    unseen = set(w)
    parts = []
    while unseen:
        part = [unseen.pop()]
        for i in part:
            for a in perms:
                j = a[i]
                assert j in w
                if j in unseen:
                    unseen.remove(j)
                    part.append(j)
        parts.append(frozenset(part))
    return parts


def exterior(factors, w):
    """Trace of exterior powers via signed images of subsets at z=2."""
    answer = 0
    for k in range(len(w) + 1):
        for start in combinations(sorted(w), k):
            sign, subset = 1, start
            for factor in reversed(factors):
                image = [factor[i] for i in subset]
                for i, j in combinations(image, 2):
                    if i > j:
                        sign = -sign
                subset = tuple(sorted(image))
            if subset == start:
                answer += (-2) ** k * sign
    return answer


def compare(p, q, cp, cq, w, wedge=False):
    r = compose(inverse(p), q)
    pi = compose(cp, cq)
    a, b = inverse(r), compose(cp, compose(r, cp))
    assert compose(a, b) == inverse(pi)
    if wedge:
        for factors in ((inverse(p), q), (cp, cq), (inverse(p), q, cp, cq)):
            f = tuple(range(len(p)))
            for factor in reversed(factors):
                f = compose(factor, f)
            assert exterior(factors, w) == prod(1 - 2 ** len(x) for x in orbits(w, f))

    def moved(f):
        return frozenset(i for i in w if f[i] != i)

    def subset(f, s):
        return frozenset(f[i] for i in s)

    s, u = moved(r), moved(pi)
    small = u & s & subset(cq, s)
    assert u == {i for i in w if cp[i] != cq[i]}
    assert len(u - s) == len(subset(cp, s) - s)
    assert len(small) == len(u) - 2 * len(u - s)

    total = filtered = 0
    survives = True
    parts = orbits(w, a, b)
    for j in parts:
        twice = sum(len(j) - len(orbits(j, f)) for f in (a, b, pi)) - 2 * (len(j) - 1)
        assert twice >= 0 and twice % 2 == 0
        total += twice // 2
        if all(len(x) % ell for f in (r, pi) for x in orbits(j, f) for ell in PRIMES):
            filtered += twice // 2
        else:
            survives = False
    nr, npi = len(orbits(s, r)), len(orbits(u, pi))
    o = sum(len(j) > 1 for j in parts)
    assert 2 * total == len(small) - 2 * nr - npi + 2 * o
    if survives:
        assert total == filtered
        assert 4 * len(small) <= 8 * filtered + len(w)
    return survives, filtered, (s, u, small, subset(q, small))


def check_binary(t, rot, c):
    w = set(range(len(t)))
    identity = tuple(range(len(t)))
    assert compose(c, c) == identity and compose(c, compose(t, c)) == inverse(t)
    assert all(len(x) == 3 for x in orbits(w, t))
    assert all(c[i] not in (i, t[i], t[t[i]]) for i in w)
    labels = {i: j for j, cycle in enumerate(orbits(w, rot)) for i in cycle}
    pivots = {}
    for i in w:
        x = 0
        for j in (i, c[i], t[i], c[t[i]]):
            x ^= 1 << labels[j]
        while x and x.bit_length() in pivots:
            x ^= pivots[x.bit_length()]
        if x:
            pivots[x.bit_length()] = x
    assert len(pivots) + len(orbits(w, rot, c)) == len(set(labels.values()))


def exercise_family(t, rot, c0, candidates):
    omega = frozenset(range(len(t)))
    match = {p: compose(inverse(p), compose(c0, p)) for p in candidates}
    for p, matching in match.items():
        assert compose(p, rot) == compose(rot, p)
        check_binary(t, rot, matching)
    h = max(compare(p, q, match[p], match[q], omega)[1] for p in match for q in match)
    sizes = set()

    def descend(family, w):
        sizes.add(len(w))
        assert len({frozenset(p[i] for i in w) for p in family}) == 1
        fixed = {i for i in omega if len({p[i] for p in family}) == 1}
        for p in family:
            assert {match[p][i] for i in w} == w
            for i in omega - w:
                if i not in fixed and match[p][i] not in fixed:
                    assert all(match[q][i] == match[p][i] for q in family)
        if len(w) <= 4 * h:
            end = {}
            for p in family:
                key = tuple(match[p][i] for i in sorted(w))
                q = end.setdefault(key, p)
                x = [a != b for a, b in zip(p, q)]
                for i in omega:
                    assert (x[i] ^ x[match[p][i]]) == (match[p][i] != match[q][i])
                assert match[p] == match[q]
            return
        # Exercise every possible pivot, including rows redundant in a basis.
        for p in family:
            buckets = defaultdict(list)
            for q in family:
                survives, value, key = compare(p, q, match[p], match[q], w)
                assert value <= h
                if survives:
                    buckets[key].append(q)
            for (_, _, small, _), group in buckets.items():
                assert 4 * len(small) <= 3 * len(w)
                descend(group, small)

    descend(candidates, omega)
    return h, sorted(sizes)


def mixed_example():
    """Abstract binary actions with changed edges on both sides of the cut."""
    rot, r, c = [], [], []
    # Three copies of two cycles sharing one internal matching edge.
    # All the other moved points are paired out to fixed points.
    for a in range(3):
        base = 58 * a
        for j in range(58):
            if j < 30:
                start, length = (0, 13) if j < 13 else (13, 17)
                nxt = start + (j - start + 1) % length
                r.append(base + nxt)
                rot.append(58 * ((a + 1) % 3) + (nxt if a == 2 else j))
            else:
                r.append(base + j)
                rot.append((base + j + 1 + 30 * (j == 57)) % 174)
            if j in (0, 13):
                partner = 13 - j
            elif j < 30:
                partner = j + (29 if j < 13 else 28)
            else:
                partner = j - (29 if j < 42 else 28)
            c.append(base + partner)
    pi = compose(c, compose(inverse(r), compose(c, r)))
    cycles = []
    for a in range(3):
        cycle = [58 * a]
        for _ in range(28):
            cycle.append(pi[cycle[-1]])
        assert pi[cycle[-1]] == cycle[0]
        cycles.append(cycle)
    t = [None] * 174
    for a in range(3):
        for j, i in enumerate(cycles[a]):
            k = cycles[(a + 1) % 3][(j + (1, 0, -1)[a]) % 29]
            t[i], t[c[k]] = k, c[i]
    return tuple(t), tuple(rot), tuple(c), [tuple(range(174)), tuple(r)]


def plane_example():
    """A plane pair with many components and different alignment automorphisms."""
    t, e, c, candidates = [], [], [], [[], [], [], []]
    for prime, varying in ((13, True), (5, False), (13, False)):
        base = len(t)

        def index(a, b, j, base=base, prime=prime):
            return base + (a % prime) * 6 + b * 3 + j % 3

        for a in range(prime):
            for b in range(2):
                for j in range(3):
                    t.append(index(a, b, j + 1))
                    voltage = (1 if j == 1 else 0) if b == 0 else -(j == 2)
                    e.append(index(a + voltage, 1 - b, -j))
                    c.append(index(-a, 1 - b, 1 - j))
                    for k, p in enumerate(candidates):
                        shift = (k // 2) if varying else 0
                        flip = (k % 2) if base == 78 and a == 0 and j == b else 0
                        p.append(index(a + shift, b ^ flip, j ^ flip))
    t, e, c = tuple(t), tuple(e), tuple(c)
    rot = compose(t, e)
    w = frozenset(range(len(t)))
    for u, v in ((t, e), (rot, c)):
        assert all(v[v[i]] == i != v[i] for i in w)
        assert sum(len(orbits(w, f)) for f in (u, v, compose(u, v))) == (
            len(w) + 2 * len(orbits(w, u, v))
        )
    return t, rot, c, [tuple(p) for p in candidates]


def main():
    rng = Random(116703)
    for n in (4, 8, 16, 30, 60, 120):
        w = frozenset(range(n))
        for trial in range(48):
            # The image of w may be different from w itself.
            p = tuple(rng.sample(range(n + 2), n + 2))
            r = tuple(rng.sample(range(n), n) + [n + 1, n])
            q = compose(p, r)
            a = rng.sample(range(n), n) + [n, n + 1]
            cp = [None] * (n + 2)
            for i, j in zip(a[::2], a[1::2]):
                cp[i], cp[j] = j, i
            cq = compose(inverse(r), compose(cp, r))
            compare(p, q, tuple(cp), cq, w, wedge=n <= 8 and trial < 8)
    print("288 restricted permutation comparisons, 48 exterior expansions")
    for example in (mixed_example, plane_example):
        h, sizes = exercise_family(*example())
        if example is mixed_example:
            assert (h, sizes) == (0, [0, 6, 174])
        else:
            assert (h, sizes) == (36, [0, 78, 186])
        print(example.__name__, "filtered genus", h, "active sizes", sizes)


if __name__ == "__main__":
    main()
