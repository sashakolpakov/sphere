"""Compare the one-sheet free-rank increment with native closed tables."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product

from verify_full_wreath_native_doubling import compose, cycles, inverse, triangulation


@cache
def betti(table):
    tri = triangulation((tuple(range(len(table[0]))), *table))
    if tri.isConnected() and tri.isValid() and not tri.isIdeal():
        return tri.homology().rank()
    return None


def extend(permutation, site):
    out = list(permutation)
    if site is None:
        return (*out, len(out))
    out.append(out[site])
    out[site] = len(permutation)
    return tuple(out)


def shared_faces(table):
    faces = {}
    for i, j in combinations(range(3), 2):
        p = compose(inverse(table[i]), table[j])
        tag = [None] * len(p)
        for a, orbit in enumerate(cycles(p)):
            for x in orbit:
                tag[x] = a
        faces[i, j] = tag
    return faces


def check(degree):
    perms = list(permutations(range(degree)))
    hits = Counter()
    for old in product(perms, repeat=3):
        old_rank = betti(old)
        if old_rank is None:
            continue
        tags = shared_faces(old)
        for sites in product([None, *range(degree)], repeat=3):
            active = [i for i, slot in enumerate(sites) if slot is not None]
            if not active:
                continue
            edges = sum(tags[i, j][sites[i]] == tags[i, j][sites[j]]
                        for i, j in combinations(active, 2))
            new = tuple(extend(p, site) for p, site in zip(old, sites))
            new_rank = betti(new)
            if new_rank is None:
                continue
            rank_gain = max(0, len(active) - 1 - edges)
            assert new_rank == old_rank + rank_gain, (old, sites, old_rank, new_rank)
            hits[len(active), edges, rank_gain] += 1
    print(f"{degree} old sheets: {sum(hits.values())} closed transitions, "
          f"{sum(count for (_, _, gain), count in hits.items() if gain)} positive-rank increments; "
          f"{hits[3,2,0]} mixed three-row insertions", flush=True)


if __name__ == "__main__":
    for n in range(1, 4):
        check(n)
