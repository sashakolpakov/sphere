"""Check dyadic retirement intervals against both orders of the emitted permutation."""

from collections import Counter, defaultdict
from itertools import accumulate, pairwise, product
from random import Random


def possible_owners(rank, height):
    return tuple(
        depth for depth in range(height) if not rank & (1 << (height - 1 - depth))
    ) + (height,)


def assemble(depths, height):
    packets = defaultdict(list)
    for rank, depth in enumerate(depths):
        packets[depth, rank >> (height - depth)].append(rank)
    order = []
    packet_sizes = []
    edges = []
    collateral = 0

    def visit(depth, prefix):
        nonlocal collateral
        roots = []
        low_start = len(edges)
        if depth < height:
            high = visit(depth + 1, 2 * prefix + 1)
            if high is not None:
                roots.append(high)
            low_start = len(edges)
            low = visit(depth + 1, 2 * prefix)
            if low is not None:
                roots.append(low)
        packet = packets[depth, prefix]
        for rank in packet:
            collateral += sum((a < rank) != (b < rank) for a, b in edges[low_start:])
        edges.extend(pairwise(packet))
        if packet:
            roots.append(packet[-1])
        edges.extend(pairwise(roots))
        order.extend(packet)
        packet_sizes.append(len(packet))
        return max(roots, default=None)

    root = visit(0, 0)
    return order, packet_sizes, edges, root, collateral


def group_depths(height):
    if not height:
        return [0]
    child = [depth + 1 for depth in group_depths(height - 1)]
    return child + child + [0]


def verify(depths, height):
    order, sizes, edges, root, collateral = assemble(depths, height)
    n = 1 << height
    assert sorted(order) == list(range(n))
    recovered = [None] * n
    offsets = pairwise(accumulate(sizes, initial=0))
    for depth, (start, stop) in zip(group_depths(height), offsets, strict=True):
        for rank in order[start:stop]:
            recovered[rank] = depth
    assert tuple(recovered) == tuple(depths)

    earlier = 0
    signatures = [0] * n
    for time, rank in enumerate(order):
        direct = earlier & ((1 << rank) - 1)
        depth = depths[rank]
        start = (rank >> (height - depth)) << (height - depth)
        interval = sum(1 << x for x in range(start, rank) if depths[x] >= depth)
        assert direct == interval, (height, order, rank, direct, interval)
        for x in range(n):
            if direct & (1 << x):
                signatures[x] |= 3 << (2 * time)
        signatures[rank] |= 2 << (2 * time)
        earlier |= 1 << rank

    components = list(range(n))

    def find(x):
        while components[x] != x:
            x = components[x]
        return x

    weight = signatures[root].bit_count()
    assert weight == 1
    for a, b in edges:
        ra, rb = find(a), find(b)
        assert ra != rb
        components[ra] = rb
        weight += (signatures[a] ^ signatures[b]).bit_count()
    assert len(edges) == n - 1
    assert weight <= 6 * n - 1 + 2 * collateral
    assert collateral <= 3 * sum(height - depth for depth in depths)
    return tuple(order)


def main():
    for h in range(4):
        choices = [possible_owners(x, h) for x in range(1 << h)]
        inventory = Counter(verify(depths, h) for depths in product(*choices))
        print(f"h={h} assignments={inventory.total()} distinct={len(inventory)}")
    rng = Random(80173)
    for h in range(4, 9):
        choices = [possible_owners(x, h) for x in range(1 << h)]
        for _ in range(10):
            verify([rng.choice(opts) for opts in choices], h)
    print("50 larger assignments passed")


if __name__ == "__main__":
    main()
