"""Test complementary noncrossing choices, the two orders and the mixed words."""

from itertools import pairwise, permutations
from math import comb
from random import Random

from verify_residue_complements import clock, cycles, inv, length, mul, prefix, prefixes
from verify_signed_dual_pair import count, plane, rank
from verify_twin_tour import cycle_test, factor, orb


def arcs(x):
    return [(i, j) for c in cycles(x) for i, j in pairwise(c)]


def single(n, rng):
    r = clock(n)
    cases = [[] for _ in range(n)]
    for x in prefixes(r):
        b = mul(inv(x), r)
        pairs = arcs(x)
        for i, j in pairs:
            assert i < j and set(b[i:j]) == set(range(i, j))
        cases[len(pairs)].append((pairs, arcs(b)))
    for a, choices in enumerate(cases):
        endpoints = {
            (tuple(sorted(i for i, j in p)), tuple(sorted(j - 1 for i, j in p)))
            for p, q in choices
        }
        assert len(choices) == len(endpoints) == comb(n, a) * comb(n, a + 1) // n
        for prime in (2, 3, 17):

            def maps(k, prime=prime, n=n):
                while True:
                    # The image of e_i modulo a fixed origin at n-1.
                    cols = [
                        [rng.randrange(prime) for _ in range(k)] for _ in range(n - 1)
                    ] + [[0] * k]
                    if rank(cols, prime) == k:
                        return cols

            def works(cols, edges, prime=prime):
                rows = [
                    [x - y for x, y in zip(cols[i], cols[j], strict=True)]
                    for i, j in edges
                ]
                return rank(rows, prime) == len(edges)

            for _ in range(15):
                f, g = maps(a), maps(n - 1 - a)
                assert any(works(f, p) and works(g, q) for p, q in choices)


def incidence(u, w, r):
    n = len(r)
    rows = []
    for c in cycles(r):
        for i, j in pairwise(c):
            rows.append(
                [
                    int(i in block) - int(j in block)
                    for p in [u, w]
                    for block in cycles(p)[1:]
                ]
            )
    return rank(rows, 2) == n - count(r)


def check(r, u, w, rng):
    n = len(r)
    one = tuple(range(n))
    for x in prefixes(r):
        a = inv(x)
        b = mul(a, r)
        c = mul(a, u)
        k = mul(b, inv(w))
        if count(c) != 1 or count(k) != 1:
            continue
        assert all(prefix(p, q) for p in [a, b] for q in [c, k])
        assert mul(inv(a), b) == r
        assert len(orb(a, b)) == count(r)
        ps = (inv(c), a, u)
        qs = (inv(b), k, w)
        for lst in (ps, qs):
            assert mul(*lst) == one and sum(map(length, lst)) == 2 * n - 2
        assert all(plane(p, q) for p, q in zip(ps, qs, strict=True))
        for _ in range(3):
            sym = list(permutations(range(3)))
            h = [rng.choice(sym) for _ in range(n)]
            assert all(cycle_test(p, q, h) for p, q in zip(ps, qs, strict=True)) == (
                all(h[i] == h[r[i]] for i in one) and factor(u, w, h)
            )
        return
    raise AssertionError("No complementary choice")


def main():
    rng = Random(499)
    for n in range(1, 8):
        single(n, rng)
    seen = set()
    for n in range(2, 7):
        for _ in range(4200):
            r, u, w = (tuple(rng.sample(range(n), n)) for _ in range(3))
            if count(r) + count(u) + count(w) != n + 2:
                continue
            if not (plane(u, w) and plane(r, u) and plane(r, w) and incidence(u, w, r)):
                continue
            check(r, u, w, rng)
            seen.add(max(map(len, cycles(r))))
    assert {2, 3, 4} <= seen

    print(
        "Complementary prefix choices verified over three fields and mixed products over S3."
    )


if __name__ == "__main__":
    main()
