"""Compute native band-boundary cycles and trace every slit-disk green fragment."""

from bisect import bisect_left
from itertools import combinations, permutations

from rectilinear_donor_cuff_graph import cuff_graph, green_tree, strip_variations
from verify_native_rectilinear_slit import neutral_slit


def check(p, variations, kept, slit):
    boundary, matching, upper, lower, start, _ = slit
    count = len(boundary)
    parent = list(range(count))

    def root(j):
        j %= count
        while j != parent[j]:
            parent[j] = parent[parent[j]]
            j = parent[j]
        return j

    def join(a, b):
        parent[root(a)] = root(b)

    band = {}
    for i in kept:
        top = [upper[i, abs(z)] for z in variations[i]]
        bot = [lower[i, abs(z)] for z in variations[i]]
        assert top == sorted(top) and bot == sorted(bot, reverse=True)
        for a, b in zip(top, bot, strict=True):
            band[a], band[b] = b, a
        join(top[0], bot[0] + 1)
        join(top[-1] + 1, bot[-1])
    for j in range(count):
        if j not in band:
            join(j, j + 1)
    cuffs = {root(start[t]): bisect_left(kept, x) for t, x in enumerate(p, 1)}
    assert set(cuffs.values()) == set(range(len(kept) + 1))
    assert all(
        cuffs[root(start[t])] == bisect_left(kept, x) for t, x in enumerate(p, 1)
    )
    actual = []
    for j, z in enumerate(boundary):
        if z > 0 or j in band:
            continue
        length = 0
        k = matching[j]
        while k in band:
            k = matching[band[k]]
            length += 1
        actual.append((length, cuffs[root(j)], cuffs[root(k)], -z))
    assert sorted(actual) == sorted(cuff_graph(p, kept, variations))
    tree = green_tree(p, kept, variations)
    assert len(tree) == len(kept)
    return sum(edge[0] for edge in tree)


if __name__ == "__main__":
    total = 0
    for n in range(1, 7):
        for p in permutations(range(n)):
            w = strip_variations(p)
            slit = neutral_slit(p)
            candidates = [i for i, word in enumerate(w) if word]
            for size in range(len(candidates) + 1):
                for kept in combinations(candidates, size):
                    check(p, w, kept, slit)
                    total += 1
    print(f"{total} native slit-disk surface cuts and green fragment graphs verified")
