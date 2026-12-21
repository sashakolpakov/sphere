"""Verify compatibility of the two tree conditions over a common tight cut."""

from collections import Counter
from itertools import permutations, product

from verify_pricing_tight_cuts import checks, opposite, positive
from verify_residue_complements import inv, mul, prefix
from verify_two_hub_rotations import c, o, plane


def connected_plane(p, q):
    return o(p, q) == 1 and plane(p, q)


def acceptable(u, v, w):
    return connected_plane(*opposite(u, v, w)[:2]) and positive(u, v, w)


def main():
    stats = Counter()
    for n in range(1, 5):
        allp = list(permutations(range(n)))
        for u, v in product(allp, repeat=2):
            if not connected_plane(u, v):
                continue
            choices = [w for w in allp if acceptable(u, v, w)]
            for a, b in product(choices, repeat=2):
                passes = all(
                    o(p, a, b) == 1 and o(p, a) + o(p, b) == c(p) + 1 for p in (u, v)
                )
                x, y, z = (mul(t, inv(a)) for t in (u, v, b))
                actual = (
                    prefix(a, inv(z))
                    and all(connected_plane(p, q) for p, q in [(x, y), (x, z), (y, z)])
                    and c(x) + c(y) + c(z) == n + 2
                    and positive(x, y, z)
                )
                assert actual == passes
                if passes:
                    checks(x, y, z)
                    assert c(mul(x, a)) + c(mul(y, a)) == c(x) + c(y)
                    stats[n] += 1
                    if any(a[i] != i != b[i] for i in range(n)):
                        stats["overlap"] += 1
                    if min(c(a), c(b)) < n and max(c(a), c(b)) < n:
                        stats["nontrivial"] += 1
    print(dict(stats))


if __name__ == "__main__":
    main()
