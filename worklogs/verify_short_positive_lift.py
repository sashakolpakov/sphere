"""Check the signed-spot saving on all matings of small stacked boundary graphs."""

from collections import Counter
from itertools import combinations, product
from sys import flags


def all_pairings(vertices):
    if not vertices:
        yield ()
        return
    first, *rest = vertices
    for idx, other in enumerate(rest):
        unpaired = rest[:idx] + rest[idx + 1:]
        for tail in all_pairings(unpaired):
            yield ((first, other), *tail)


def stacked_dual(expansions):
    edges = set(combinations(range(4), 2))
    fresh = 4
    for old in expansions:
        incident = {edge for edge in edges if old in edge}
        neighbours = sorted(next(x for x in edge if x != old) for edge in incident)
        assert len(neighbours) == 3
        edges -= incident
        new_triangle = range(fresh, fresh + 3)
        edges.update(combinations(new_triangle, 2))
        edges.update(tuple(sorted(pair)) for pair in zip(neighbours, new_triangle, strict=True))
        fresh += 3
    return sorted(edges)


def check_mating(edges, pairing):
    slots = {v: (i, bit) for i, pair in enumerate(pairing) for bit, v in enumerate(pair)}
    g = len(pairing)
    between = Counter()
    direct = 0
    for u, v in edges:
        i, side_u = slots[u]
        j, side_v = slots[v]
        if i == j:
            direct += 1
        else:
            between[tuple(sorted((i, j)))] += 1 if side_u == side_v else -1
    defect = direct + sum(map(abs, between.values()))
    assert 3 * defect >= g

    # Global sign reversal preserves the set of edges needing subdivision.
    minimum = len(edges)
    for tail in product((0, 1), repeat=g - 1):
        flips = (0, *tail)
        signs = {v: flips[i] ^ bit for v, (i, bit) in slots.items()}
        same = Counter(signs[u] for u, v in edges if signs[u] == signs[v])
        assert same[0] == same[1]
        minimum = min(minimum, 2 * same[0])
    assert 33 * minimum <= 49 * g
    return minimum, defect


def main():
    if flags.optimize:
        raise SystemExit("Run without -O so verification assertions are enabled.")
    for expansions in ((), (0,), (0, 4), (0, 1, 4), (0, 4, 7)):
        edges = stacked_dual(expansions)
        vertices = sorted({vertex for edge in edges for vertex in edge})
        minima, defects = zip(*(check_mating(edges, pairing) for pairing in all_pairings(vertices)),
                              strict=True)
        print(f"{len(vertices)} boundary faces, {len(minima)} matings, "
              f"largest minimum {max(minima)}, smallest defect {min(defects)}")


if __name__ == "__main__":
    main()
