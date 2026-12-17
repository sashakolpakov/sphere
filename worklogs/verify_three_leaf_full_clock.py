"""Compare literal four-page rows with the three-leaf formulas."""

from itertools import permutations
from random import Random

from verify_four_page_registration import components, compose, inverse, rank


def cycles_of(permutation):
    seen = set()
    for start in range(len(permutation)):
        if start in seen:
            continue
        row = []
        site = start
        while site not in seen:
            seen.add(site)
            row.append(site)
            site = permutation[site]
        yield row


def circle(order):
    permutation = [None] * len(order)
    for site, successor in zip(order, order[1:] + order[:1]):
        permutation[site] = successor
    return tuple(permutation)


def register(partner, local):
    return circle([4 * name + role for i in range(len(local))
                   for role, name in enumerate((i, partner[i], partner[i],
                                               partner[local[i]]))])


def mask(word):
    result = 0
    for letter in word:
        result ^= 1 << abs(letter)
    return result


def check(f, g, p):
    n = len(p)
    identity = tuple(range(n))
    clock = register(identity, f)
    t = inverse(register(p, g))
    first = list(range(4*n))
    second = first[:]
    for i in range(n):
        site = 4*i
        first[site] = 4*((i+1) % n)
        first[site+1], first[site+2] = site+2, site+1
        second[site+2], second[site+3] = site+3, site+2
    for page in (first, second):
        for order in (clock, inverse(t)):
            assert len(components(page)) + len(components(compose(inverse(page), order))) == 4*n+1

    td = compose(t, clock)
    u = compose(p, compose(inverse(g), compose(inverse(p), f)))
    w = compose(p, compose(g, inverse(f)))
    permutations_by_role = [inverse(p), identity, u, w]
    for role, expected in enumerate(permutations_by_role):
        assert tuple(td[4*i+role] for i in range(n)) == tuple(4*j+role for j in expected)
    native = sum((components(perm) for perm in
                  (t, compose(t, first), td, compose(t, second))), ())
    reduced = [mask([i+1 for i in row]) for perm in (p, w) for row in cycles_of(perm)]
    reduced.extend(mask([v for i in row for v in (i+1, -(f[i]+1))])
                   for row in cycles_of(u))
    nullity = 4*n-rank(native)
    assert nullity == n-rank(reduced)
    assert nullity >= len(components(f,g))-len(components(f,g,p))
    return nullity == 0


def main():
    rng = Random(109173)
    tested = successes = 0
    for n in range(1,8):
        choices = list(permutations(range(n)))
        forward = circle(list(range(n)))
        pages = [q for q in choices if len(components(q)) +
                 len(components(compose(inverse(q), forward))) == n+1]
        if n <= 4:
            triples = ((f,g,p) for f in pages for g in pages for p in choices)
        else:
            triples = ((rng.choice(pages),rng.choice(pages),rng.choice(choices))
                       for _ in range(200))
        for f,g,p in triples:
            successes += check(f,g,p)
            tested += 1
    print(f"{tested:,} three-leaf tables, {successes:,} with zero binary homology.")


if __name__ == "__main__":
    main()
