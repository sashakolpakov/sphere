"""Check paired flags, arbitrary tours and the two lists on uniform blocks."""

from collections import Counter
from itertools import pairwise, permutations, product
from random import Random

from verify_residue_complements import (
    clock,
    cycles,
    inv,
    length,
    mul,
    prefix,
    prefixes,
    uniform,
)


def one(n):
    return tuple(range(n))


def partition(ps):
    n = len(ps[0])
    p = list(range(n))
    for a in ps:
        for i, j in enumerate(a):
            x, y = p[i], p[j]
            if x != y:
                p = [x if s == y else s for s in p]
    return p


def differences(tour):
    return tuple(mul(inv(a), b) for a, b in pairwise(tour))


def from_flags(left, right):
    assert left[0] == right[0] == one(len(left[0]))
    assert left[-1] == right[-1] and len(cycles(left[-1])) == 1
    assert len(left) == len(right)
    for flag in (left, right):
        assert sum(map(length, differences(flag))) == len(flag[0]) - 1
    return tuple(mul(b, inv(a)) for a, b in zip(left, right))


def check_components(left, right, tour):
    k = len(left[0])
    delta = differences(tour)
    part = partition(delta)
    assert partition(tour) == part
    for x in set(part):
        at = [i for i in range(k) if part[i] == x]
        size = sum(len(c) - 1 for p in delta for c in cycles(p) if part[c[0]] == x)
        assert size == 2 * len(at) - 2
    overlap = 0
    for a, b, diff in zip(differences(left), differences(right), delta):
        codim = len(set(partition((a, b))))
        intersection = length(a) + length(b) - (k - codim)
        assert 2 * intersection == length(a) + length(b) - length(diff)
        overlap += intersection
    assert overlap == len(set(part)) - 1


def inverse(tour, rng):
    n = len(tour[0])
    left = [one(n)]
    right = [one(n)]
    a = b = one(n)
    groups = list(range(n))
    phases = []
    edges = []
    for p in differences(tour):
        swaps = []
        for c in cycles(p):
            j = rng.randrange(len(c))
            c = c[j:] + c[:j]
            swaps.extend((c[0], t) for t in reversed(c[1:]))
        phases.append(swaps)
        edges.extend(swaps)
    rng.shuffle(edges)
    red = set()
    for i, j in edges:
        x, y = groups[i], groups[j]
        if x != y:
            groups = [x if v == y else v for v in groups]
            red.add((min(i, j), max(i, j)))
    assert len(red) == n - 1 and len(edges) == 2 * n - 2
    for phase in phases:
        for i, j in phase:
            swap = list(range(n))
            swap[i], swap[j] = j, i
            swap = tuple(swap)
            key = (min(i, j), max(i, j))
            if key in red:
                red.remove(key)
                a = mul(swap, a)
            else:
                b = mul(b, inv(a), swap, a)
        left.append(a)
        right.append(b)
    assert not red and from_flags(left, right) == tour
    return left, right


def check_inverse(rng):
    total = 0
    for k in range(1, 5):
        unit = one(k)
        for r in range(1, 5):
            for middle in product(permutations(unit), repeat=r - 1):
                t = (unit,) + middle + (unit,)
                if sum(map(length, differences(t))) != 2 * k - 2:
                    continue
                if len(set(partition(t))) != 1:
                    continue
                inverse(t, rng)
                total += 1
    return total


def pack(banks):
    d = len(banks)
    k = len(banks[0])
    return tuple(d * banks[a][i] + a for i in range(k) for a in range(d))


def blocks(flag):
    u = flag[::2]
    k = len(u[0])
    d = len(u) - 1
    step = [mul(inv(v), w) for w, v in pairwise(u[:-1])] + [u[-2]]
    p = tuple(d * step[a][i] + (a + 1) % d for i in range(k) for a in range(d))
    extra = pack([mul(inv(u[a]), flag[2 * a + 1]) for a in range(d)])
    big = tuple(
        d * u[-1][i] if a == d - 1 else d * i + a + 1
        for i in range(k)
        for a in range(d)
    )
    comp = mul(inv(p), big)
    assert prefix(p, big) and comp == pack(differences(u)) and prefix(extra, comp)
    assert all(len(c) == d for c in cycles(p))
    assert unpack(p, extra, d, u[-1]) == tuple(flag)
    return p, extra


def unpack(p, extra, width, s):
    names = {}
    for c in cycles(p):
        assert len(c) == width
        first = next(x for x in c if x % width == 0)
        names.update(dict.fromkeys(c, first // width))
    out = []
    for a in range(width):
        block = tuple(names[i] for i in range(a, len(p), width))
        offset = tuple(extra[i] // width for i in range(a, len(p), width))
        out.extend((block, mul(block, offset)))
    out.append(s)
    return tuple(out)


def check_words(left, right, tour, choices):
    if len(left) % 2 == 0:
        left = (left[0],) + tuple(left)
        right = (right[0],) + tuple(right)
        tour = (tour[0],) + tuple(tour)
    d = len(left) // 2
    p, a = blocks(left)
    q, b = blocks(right)
    for g in choices:
        lam = pack([mul(inv(left[2 * r]), g, right[2 * r]) for r in range(d)])
        assert mul(p, lam) == mul(lam, q)
        assert tuple(t // d for t in lam[::d]) == g
        for time, row in enumerate(tour[:-1]):
            residue = time // 2
            perm = mul(lam, b, inv(a)) if time % 2 else lam
            assert all(z % d == residue for z in perm[residue::d])
            action = tuple(z // d for z in perm[residue::d])
            name = left[2 * residue]
            assert mul(name, action, inv(name)) == mul(g, row)
        # If g mixes components, a binary list from one component detects it.
        part = partition(tour)
        r = inv(g)
        for x in set(part):
            v = [(a == x) ^ (part[r[i]] == x) for i, a in enumerate(part)]
            for row in tour[:-1]:
                for c in cycles(mul(g, row)):
                    assert sum(v[i] for i in c) % 2 == 0


def all_flags(s, r):
    if r == 1:
        yield one(len(s)), s
        return
    for p in prefixes(s):
        for start in all_flags(p, r - 1):
            yield start + (s,)


def main():
    rng = Random(89314)
    checked = check_inverse(rng)
    cases = 0
    for k in range(1, 4):
        s = clock(k)
        for r in range(1, 6):
            flags = list(all_flags(s, r))
            if r % 2 == 0:
                d = r // 2
                expected = {
                    (p, a)
                    for p in uniform(d, k)
                    for a in prefixes(mul(inv(p), clock(d * k)))
                }
                assert expected == {blocks(f) for f in flags}
            multiplicity = Counter()
            for left, right in product(flags, repeat=2):
                t = from_flags(left, right)
                check_components(left, right, t)
                check_words(left, right, t, permutations(one(k)))
                if len(set(partition(t))) == 1:
                    multiplicity[t] += 1
                    inverse(t, rng)
                cases += 1
            assert max(multiplicity.values(), default=0) <= 4 ** (2 * k - 2)
    # Longer flags with freely placed repeated entries.
    for k in range(2, 24):
        for r in (3, 4, 5, 8, 13):

            def random_flag(k=k, r=r):
                cuts = [0] + sorted(rng.randrange(k) for _ in range(r - 1))
                cuts.append(k - 1)
                return tuple(tuple(clock(c + 1)) + tuple(range(c + 1, k)) for c in cuts)

            left = random_flag()
            right = random_flag()
            t = from_flags(left, right)
            check_components(left, right, t)
            check_words(left, right, t, [tuple(rng.sample(range(k), k))])
            if len(set(partition(t))) == 1:
                inverse(t, rng)
            cases += 1
    print(f"Checked {checked} based tours and {cases} pairs of shortest flags.")


if __name__ == "__main__":
    main()
