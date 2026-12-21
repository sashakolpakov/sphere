"""Build the two paths and check the corresponding ordered equations."""

from itertools import combinations, pairwise, permutations, product
from random import Random

from verify_all_commuting_registers import invariants
from verify_register_first_return import hom
from verify_residue_complements import cycles, inv
from verify_seven_site_lifts import prod
from verify_signed_dual_pair import count
from verify_twin_tour import orb


def move(n, *sites):
    perm = list(range(n))
    for i, j in zip(sites, sites[1:] + sites[:1], strict=True):
        perm[i] = j
    return tuple(perm)


def triple(p, v):
    for row in cycles(p):
        for col in cycles(v):
            ranks = {j: i for i, j in enumerate(col)}
            common = [j for j in row if j in ranks]
            for a, b, c in combinations(common, 3):
                if (ranks[b] - ranks[a]) % len(col) > (ranks[c] - ranks[a]) % len(col):
                    return a, b, c
    return None


def two_paths(p, v):
    n = len(p)
    left, right = [p], [p]
    length = count(prod(inv(v), p))
    genus = (n + 2 - length - count(p) - count(v)) // 2

    def advance(op):
        nonlocal p, v
        p, v = prod(op, p), prod(op, v)
        left.append(p)
        right.append(p)
        assert len(orb(p, v)) == 1

    while True:
        while count(p) > 1:
            names = {i: z for z, row in enumerate(cycles(p)) for i in row}
            i, j = next((i, v[i]) for i in range(n) if names[i] != names[v[i]])
            advance(move(n, i, j))
        if not genus:
            left.append(tuple(range(n)))
            right.append(tuple(range(n)))
            return left, right
        if not triple(p, v):
            names = {i: z for z, row in enumerate(cycles(v)) for i in row}
            a, b = next(
                (a, b)
                for a, b, c, d in combinations(cycles(p)[0], 4)
                if names[a] == names[c]
                and names[b] == names[d]
                and names[a] != names[b]
            )
            advance(move(n, a, b))
        a, b, c = triple(p, v)
        left.append(prod(move(n, a, b), p))
        right.append(prod(move(n, a, c), p))
        advance(move(n, a, c, b))
        genus -= 1
        assert n + 2 - length - count(p) - count(v) == 2 * genus


def check(p, v, solve=False):
    n = len(p)
    l = prod(inv(v), p)
    left, right = two_paths(p, v)
    path = left[::-1] + right[1:]
    assert len(path) <= 12 * n
    for i, j in pairwise(path[1:-1]):
        assert count(prod(i, inv(j))) == n - 1
    if not solve:
        return
    rows = []
    for j, q in enumerate(path):
        for f in (q, prod(q, inv(l))):
            rows.extend([[n * j + i + 1 for i in z] for z in cycles(f)])
        if j:
            d = prod(q, inv(path[j - 1]))
            rows.extend(
                [
                    [a for i in z for a in (j * n + i + 1, -(j - 1) * n - d[i] - 1)]
                    for z in cycles(d)
                ]
            )
    # Set all the labels of the first full term to 1. These are gradients
    # of L-constant potentials by the minimal product equality.
    rows.extend([[n + i + 1] for i in range(n)])
    assert invariants(len(path) * n, rows) == (0, [])
    assert hom(len(path) * n, rows, {}) == 1


def main():
    rng = Random(776)
    for n in range(1, 5):
        for p, v in product(permutations(range(n)), repeat=2):
            if len(orb(p, v)) == 1:
                check(p, v, n <= 3 or rng.randrange(20) == 0)
    for n in (5, 6, 11, 31, 59):
        for t in range(20):
            p, v = (tuple(rng.sample(range(n), n)) for _ in range(2))
            if len(orb(p, v)) == 1:
                check(p, v, n <= 6 and t < 4)
    print(
        "Two paths checked through 59 sites. Integral and nonabelian checks through 6 sites."
    )


if __name__ == "__main__":
    main()
