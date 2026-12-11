"""Check mixed transverse/longitudinal cuts by gluing the remaining disk sectors."""
from itertools import combinations, permutations
from random import Random


def corner_cycles(orders):
    """Each dart denotes the corner just after that band in its face."""
    successor = {}
    for side, row in enumerate(orders):
        for i, b in enumerate(row):
            successor[side, b] = (1 - side, row[(i + 1) % len(row)])
    result = []
    while successor:
        current = next(iter(successor))
        cycle = []
        while current in successor:
            cycle.append(current)
            current = successor.pop(current)
        assert current == cycle[0]
        result.append(cycle)
    return result


def sectors(orders, chosen):
    """An edge is one half of a longitudinally slit retained band."""
    endpoints = {}
    parent = {}

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for side, row in enumerate(orders):
        terminals = []
        for b in row:
            terminals.append(('band', b))
            if (side, b) in chosen:
                terminals.append(('corner', b))
        for i, (kind, b) in enumerate(terminals):
            parent[side, i] = (side, i)
            if kind == 'band':
                endpoints[side, b] = ((side, (i-1) % len(terminals)), (side, i))

    cycles = 0
    for b in orders[0]:
        before, after = endpoints[0, b]
        reverse_before, reverse_after = endpoints[1, b]
        for v, w in ((before, reverse_after), (after, reverse_before)):
            v, w = find(v), find(w)
            if v == w:
                cycles += 1
            else:
                parent[v] = w
    return cycles, len({find(v) for v in parent})


def check(orders, rng):
    boundary = corner_cycles(orders)
    assert sectors(orders, set()) == (len(boundary), len(boundary))
    corners = {rng.choice(cycle) for cycle in boundary}
    assert sectors(orders, corners) == (0, len(boundary))
    if len(boundary) > 1:
        corners.pop()
        assert sectors(orders, corners)[0] == 1


if __name__ == '__main__':
    count = 0
    rng = Random(730)
    for n in range(1, 6):
        bands = tuple(range(n))
        for other in permutations(bands):
            for k in range(1, n+1):
                for kept in combinations(bands, k):
                    check((kept, tuple(b for b in other if b in kept)), rng)
                    count += 1
    for _ in range(500):
        bands = list(range(rng.randrange(2, 45)))
        kept = bands[:rng.randrange(1, len(bands) + 1)]
        rng.shuffle(bands)
        check((kept, [v for v in bands if v in kept]), rng)
        count += 1
    print(f'{count} retained ribbon graphs checked before and after the boundary twigs')
