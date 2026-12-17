"""Count simultaneous coprime block systems using plane-tree degree lists."""
from collections import Counter
from math import factorial, gcd, prod

from verify_hamilton_pair_sphere_atoms import cycle_count, noncrossing_permutations
from verify_prime_power_noncrossing_sphere_sum import narayana, preserves, refinements


def partitions(n, lower=1):
    if not n:
        yield ()
        return
    prefix = []
    frames = [(n, lower)]
    while frames:
        remaining, first = frames[-1]
        if first >= remaining:
            if first == remaining:
                yield (*prefix, first)
            frames.pop()
            if prefix:
                prefix.pop()
        elif 2*first > remaining:
            # Only the single-part completion is still nondecreasing.
            frames[-1] = (remaining, remaining)
        else:
            frames[-1] = (remaining, first+1)
            prefix.append(first)
            frames.append((remaining-first, first))


def passports(n):
    parts = list(partitions(n))
    mult = {t:prod(factorial(k) for k in Counter(t).values()) for t in parts}
    for black in parts:
        for white in parts:
            u, v = len(black), len(white)
            if u+v == n+1:
                ways = n*factorial(u-1)*factorial(v-1)//(mult[black]*mult[white])
                yield black, white, ways


def common(d, e):
    assert gcd(d,e) == 1
    left, right = list(passports(d)), list(passports(e))
    rows = Counter()
    for b1, w1, f1 in left:
        for b2, w2, f2 in right:
            black = sum(gcd(i,j) for i in b1 for j in b2)
            white = sum(gcd(i,j) for i in w1 for j in w2)
            if black+white == d*e+1:
                rows[black] += f1*f2
    return rows


def two_prime_distribution(p, r):
    counts = narayana(p*r)
    counts.subtract(refinements(p,r,narayana(p)))
    counts.subtract(refinements(r,p,narayana(r)))
    counts.update(common(p,r))
    assert min(counts.values()) >= 0
    return +counts


if __name__ == "__main__":
    for d,e in ((2,3),(2,5),(3,4)):
        n = d*e
        pages = noncrossing_permutations(n)
        both = Counter(cycle_count(y) for y in pages if preserves(y,d) and preserves(y,e))
        assert common(d,e) == both
        if d == 2:
            primitive = Counter(cycle_count(y) for y in pages if not preserves(y,d) and not preserves(y,e))
            assert primitive == two_prime_distribution(d,e)
        print(d,e,sum(both.values()))
    for p,r in ((5,7),(3,13),(3,17),(7,11)):
        n = p*r
        counts = two_prime_distribution(p,r)
        print(n, sum(f for u,f in counts.items() if (n//2)%2 or (n-u)%2))
