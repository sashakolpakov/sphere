"""Decode fresh station matchings and compare all four vertex-link calculations."""

from itertools import combinations, product
from random import Random

from verify_edge_orbit_sphere_registration import (
    components,
    cycles,
    inverse,
    triangulation,
)


def compose(left, right):
    return tuple(left[x] for x in right)


def switches(n, partners):
    swaps = [list(range(n)) for _ in range(3)]
    occupied = set()
    for a, b, colour in partners:
        assert a != b and not {a, b} & occupied
        occupied.update((a, b))
        swaps[colour][a], swaps[colour][b] = b, a
    return list(map(tuple, swaps))


def encode(clock, pairs):
    matchings = switches(len(clock), pairs)
    all_pairs = compose(compose(matchings[0], matchings[1]), matchings[2])
    rotation = compose(clock, all_pairs)
    return (tuple(range(len(clock))), *(compose(rotation, row) for row in matchings))


def decode(rows):
    identity, *colours = rows
    assert identity == tuple(range(len(identity)))
    clock, used = [], []
    for site, targets in enumerate(zip(*colours, strict=True)):
        counts = {target: targets.count(target) for target in targets}
        if len(counts) == 1:
            clock.append(targets[0])
        else:
            assert sorted(counts.values()) == [1, 2]
            old, new = sorted(counts, key=counts.get)
            clock.append(old)
            used.append((site, new, targets.index(old)))
    back = inverse(clock)
    pairs = [(x, back[y], k) for x, y, k in used if x < back[y]]
    assert encode(clock, pairs) == rows
    return tuple(clock), pairs


def invariants(clock, pairs):
    n = len(clock)
    tau = switches(n, pairs)
    q = compose(clock, compose(tau[0], compose(tau[1], tau[2])))
    v = len(cycles(q))
    parts = [len(components((q, row))) for row in tau]
    g = []
    for k, row in enumerate(tau):
        edge_count = sum(colour == k for _, _, colour in pairs)
        numerator = 2 * parts[k] - v + edge_count - len(cycles(compose(q, row)))
        assert numerator >= 0 and numerator % 2 == 0
        g.append(numerator // 2)
    pair_genera = {}
    for i, j in combinations(range(3), 2):
        comps = len(components((q, tau[i], tau[j])))
        pair_genera[i, j] = g[i] + g[j] + v - parts[i] - parts[j] + comps
    total_components = len(components((q, *tau)))
    rank = 2 * v - sum(parts) + total_components
    return pair_genera, total_components, rank


def check(clock, pairs, rng):
    rows = encode(clock, pairs)
    n = len(clock)
    relabel = list(range(n))
    rng.shuffle(relabel)
    unlabel = inverse(relabel)
    new = tuple(compose(relabel, compose(row, unlabel)) for row in rows)
    recovered_clock, recovered = decode(new)
    assert recovered_clock == compose(relabel, compose(clock, unlabel))
    assert set(recovered) == {
        (*sorted((relabel[a], relabel[b])), k) for a, b, k in pairs
    }
    genus, count, rank = invariants(clock, pairs)
    tri = triangulation(rows)
    assert tri.countComponents() == count
    totals = [0] * 4
    for vertex in tri.vertices():
        emb = vertex.embedding(0)
        colour = emb.vertices()[0]
        chi = vertex.linkEulerChar()
        assert vertex.isLinkOrientable() and (2 - chi) % 2 == 0
        totals[colour] += (2 - chi) // 2
    assert totals == [0, genus[1, 2], genus[0, 2], genus[0, 1]]
    if not any(totals) and count == 1:
        assert tri.isValid() and tri.isClosed()
        assert tri.homology().rank() == rank
        assert tri.isSphere() == (rank == 0)
        return "sphere" if rank == 0 else "positive rank"
    return "disconnected" if count > 1 else "singular"


def main():
    rng = Random(735439)
    results = {}
    # All three-colour assignments on this matching for every clock on four sites.
    from itertools import permutations

    for clock in permutations(range(4)):
        for a, b in product(range(3), repeat=2):
            kind = check(clock, [(0, 1, a), (2, 3, b)], rng)
            results[kind] = results.get(kind, 0) + 1
    for _ in range(380):
        n = rng.randrange(3, 21)
        clock = list(range(n))
        ends = list(range(n))
        rng.shuffle(clock)
        rng.shuffle(ends)
        pairs = [
            (ends[2 * i], ends[2 * i + 1], rng.randrange(3))
            for i in range(rng.randrange(n // 2 + 1))
        ]
        kind = check(clock, pairs, rng)
        results[kind] = results.get(kind, 0) + 1
    assert len(results) == 4
    print(
        f"{sum(results.values())} renamed clock tables; all four link genera and connected manifold ranks verified."
    )
    print(results)


if __name__ == "__main__":
    main()
