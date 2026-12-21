"""Both incidence trees and the two positive lists for the five-turn system."""

from random import Random

from verify_higher_roots import (
    cycles,
    inv,
    inverse,
    mul,
    orbits,
    perm,
    reduce,
    reverse,
    size,
)
from verify_quintic_turns import (
    bare,
    binary_rank,
    labels,
    orbit_count,
    product,
    quintic,
)


def chart(u, z, w, t, first):
    v = quintic(bare(u), t, bare(w), bare(z))
    p = reverse(t)
    m0 = product(bare(inv(u)), t, bare(inv(u)), p, bare(u), p, bare(inv(z)), t)
    if first:
        r = mul(inv(u), v[0], inv(z), inv(w))
        g = mul(z, u, r)
        s = t
        right = product(bare(inv(r)), m0)
    else:
        r = mul(z, inv(v[0]), u, w)
        g = mul(inv(r), z, u)
        s = product(bare(inv(r)), t)
        right = m0
    left = product(bare(w), s, bare(inv(w)))
    assert left[0] == right[0]
    assert size(v[0]) == size(mul(g, w))
    # v contains the labels of the original LHS as an arrow V.  Verify
    # the transformed label residual at each start, not just its rank.
    for i in range(len(u)):
        j = inv(z)[t[0][inv(w)[i]]]
        assert reduce(inverse(left[1][i]), right[1][i]) == v[1][j]
    return v, r, g, s[0], right[0]


def potentials(moves, w, s, g, t, f):
    n = len(w)
    a = [reduce(f[w[i]], inverse(f[i])) for i in range(n)]
    assert all(a[i] == a[s[i]] for i in range(n))
    for p in (w, mul(g, w)):
        assert all(not reduce(*(a[i] for i in reversed(c))) for c in cycles(p))
    h = {0: ()}
    todo = [0]
    for i in todo:
        for p, diff in [(p, ()) for p in moves] + [(w, a[i])]:
            j = p[i]
            expected = reduce(diff, h[i])
            if j not in h:
                h[j] = expected
                todo.append(j)
            assert h[j] == expected
    assert len(h) == n
    return tuple(h[i] for i in range(n)), (
        t,
        tuple(reduce(inverse(h[i]), h[t[i]]) for i in range(n)),
    )


def check(u, z, w, t, first):
    n = len(u)
    v, r, g, s, m = chart(u, z, w, labels(t), first)
    left = (u, z, r)
    if orbit_count(*left, w) > 1 or sum(map(size, (*left, w, v[0]))) != 3 * n + 2:
        return False
    assert orbit_count(*left) + orbit_count(g, w) == size(g) + 1
    assert size(g) + size(w) + size(mul(g, w)) == n + 2 * orbit_count(g, w)
    assert sum(map(size, (*left, g))) == 2 * n + 2 * orbit_count(*left)
    nullity = n - binary_rank(v[1])
    bound = orbit_count(g, s, m) - orbit_count(g, s, w) - orbit_count(*left, t) + 1
    assert 0 <= bound <= nullity
    for moves in ((*left, t), (g, s, m)):
        f = [None] * n
        for part in orbits(*moves):
            for i in part:
                f[i] = () if 0 in part else (min(part) + 1,)
        h, diff = potentials(left, w, s, g, t, f)
        assert quintic(bare(u), diff, bare(w), bare(z)) == bare(v[0])
        if moves == (*left, t):
            assert tuple(f) == h
            assert diff == bare(t)
    words = []
    names = {}
    for j, c in enumerate(cycles(s)):
        for i in c:
            names[i] = j + 1
    for p in (w, mul(g, w)):
        words.extend(tuple(names[i] for i in reversed(c)) for c in cycles(p))
    positive = size(s) - binary_rank(words)
    assert 0 <= bound <= positive - orbit_count(*left, t) + 1 <= nullity
    return True


def main():
    rng = Random(8229)
    count = 0
    for n in range(1, 23):
        names = tuple(range(n))
        clock = perm(n, names)
        for _ in range(4):
            support = tuple(i for i in names if rng.randrange(2))
            prefix = perm(n, support) if support else names
            for first in (True, False):
                assert check(names, names, clock, prefix, first)
                assert check(prefix, names, mul(inv(prefix), clock), names, first)
                count += 2
        for _ in range(30):
            args = tuple(tuple(rng.sample(names, n)) for _ in range(4))
            for first in (True, False):
                count += check(*args, first)
    print(f"Verified both rearrangements and {count} connected plane systems.")


if __name__ == "__main__":
    main()
