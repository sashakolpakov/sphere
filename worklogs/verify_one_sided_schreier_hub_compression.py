"""Verify the one-sided hub reduction on the four original return systems."""

from itertools import permutations
from random import Random

from verify_folded_double_star_packets import count, mul, parts, restrict, table
from verify_two_step_matching_rotation import cycles, inverse, mod_two_rank


def rank_quotient(n, permutations_):
    rows = [sum(1 << x for x in orbit) for p in permutations_ for orbit in cycles(p)]
    return n - mod_two_rank(rows)


def check(n, size, u, c):
    hub = list(range(size))
    s = table(n, hub)
    clock = mul(s, inverse(u))
    assert count(clock) == 1
    p = mul(c, inverse(s))
    native = (p, mul(clock, p), mul(s, p), mul(mul(clock, inverse(s)), p))
    native_rank = rank_quotient(n, native)
    for page in (s, u):
        if count(page) + count(c) + count(mul(c, inverse(page))) != n + 2 * parts(page, c):
            assert native_rank > 0
            return False, False
    r = restrict(c, hub)
    alpha = restrict(mul(c, inverse(u)), hub)
    hub_clock = restrict(s, hub)
    difference = parts(r, alpha) - parts(c, u)
    small = (alpha, mul(inverse(r), alpha), mul(inverse(hub_clock), alpha))
    assert difference >= 0
    assert native_rank == difference + rank_quotient(size, small)
    passed = difference == 0 and count(alpha) + count(small[-1]) == size + 1
    assert passed == (native_rank == 0)
    return True, passed


def inputs():
    for n in range(1, 6):
        perms = list(permutations(range(n)))
        for size in range(1, n + 1):
            for u in perms:
                if not all(sum(x < size for x in orbit) == 1 for orbit in cycles(u)):
                    continue
                for c in perms:
                    yield n, size, u, c
    rng = Random(291498)
    for _ in range(5000):
        n = rng.randrange(6, 22)
        size = rng.randrange(1, n + 1)
        lists = [[i] for i in range(size)]
        for x in range(size, n):
            children = rng.choice(lists)
            children.insert(rng.randrange(len(children) + 1), x)
        u = list(range(n))
        for orbit in lists:
            for x, y in zip(orbit, orbit[1:] + orbit[:1]):
                u[x] = y
        c = list(range(n))
        for _ in range(rng.randrange(n + 1)):
            x, y = rng.sample(range(n), 2)
            c[x], c[y] = c[y], c[x]
        yield n, size, u, c


if __name__ == '__main__':
    total = planar = successes = 0
    for case in inputs():
        gate, success = check(*case)
        total += 1
        planar += gate
        successes += success
    print(f'{total} direct four-system checks, {planar} planar gates, {successes} exact successes.')
