"""Check the intersection and normalized fibre for four named three-colour links."""

from collections import defaultdict
from itertools import permutations, product
from random import Random


def verify(n):
    perms = list(permutations(range(n)))
    index = {p: i for i, p in enumerate(perms)}
    size = len(perms)
    mult = [[index[tuple(q[i] for i in p)] for q in perms] for p in perms]
    inv = [row.index(0) for row in mult]
    conj = [[mult[mult[inv[g]][x]][g] for x in range(size)] for g in range(size)]
    centralizers = [{g for g in range(size) if conj[g][x] == x} for x in range(size)]
    orbit = [[frozenset(conj[g][x] for g in centralizers[t]) for x in range(size)]
             for t in range(size)]

    def generated(gens):
        group, pending = {0}, [0]
        while pending:
            u = pending.pop()
            for g in gens:
                v = mult[u][g]
                if v not in group:
                    group.add(v)
                    pending.append(v)
        return len(group)

    rng = Random(57237)
    pairs = product(range(size), repeat=2) if n <= 4 else [
        (rng.randrange(size), rng.randrange(size)) for _ in range(35)]
    fibres = full = 0
    for y, z in pairs:
        zy = mult[y][inv[z]]
        base_aut = centralizers[y] & centralizers[z]
        admissible = {x for x in range(size) if generated((x, y, z)) == size}
        stock = defaultdict(set)
        for x in range(size):
            # Independently canonicalize all three named pairs under the full S_n.
            keys = []
            for a, b in ((x, y), (x, z), (mult[x][inv[z]], zy)):
                keys.append(min((row[a], row[b]) for row in conj))
            stock[tuple(keys)].add(x)
        for possible in stock.values():
            a = min(possible)
            b = max(possible)
            d = mult[rng.choice(sorted(possible))][inv[z]]
            intersection = orbit[y][a] & orbit[z][b] & {mult[u][z] for u in orbit[zy][d]}
            assert intersection == possible
            good = intersection & admissible
            unbased = {min(conj[g][x] for g in base_aut) for x in good}
            assert len(unbased)*len(base_aut) == len(good)
            for t, p in ((y, a), (z, b), (zy, d)):
                other_aut = centralizers[t] & centralizers[p]
                assert len(unbased)*len(base_aut)*len(other_aut) <= len(centralizers[t])
            fibres += 1
            full += bool(good)
    print(n, fibres, full)


def check_prime_ranks():
    from verify_prime_block_symmetric_monodromy import (
        cycle_type, insert_melon, simplex_chambers, two_colour_return,
    )

    matchings = simplex_chambers()
    n, v = 5, 5
    expected = (n+1, 4*n-v+1, 3*n-v+1, 3*n-v+1, 4*n-v+1, n+1)

    def ranks():
        from verify_fixed_group_six_return_counts import orbit_count
        from itertools import combinations
        colours = set(range(4))
        missing = []
        for s in range(4):
            i, j, k = sorted(colours-{s})
            missing.append(orbit_count((two_colour_return(matchings, i, j),
                                        two_colour_return(matchings, i, k))))
        return tuple(1 + sum(cycle_type(two_colour_return(matchings, i, j)).values())
                     - sum(missing[s] for s in colours-{i,j})
                     for i, j in combinations(range(4), 2))

    assert ranks() == expected
    for colour in [0,1,1] + [3]*9:
        insert_melon(matchings, colour, 0)
        assert ranks() == expected
    print('All six incidence ranks preserved through 12 insertions:', expected)


if __name__ == '__main__':
    check_prime_ranks()
    for degree in (3, 4, 5):
        verify(degree)
