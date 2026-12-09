"""Check threshold transport, its inverse, and the smaller coordinate-cube construction."""

from itertools import product
from random import Random


def cube_edges(rank):
    return [(axis, wire) for axis in range(rank) for wire in range(1 << rank)
            if not wire & (1 << axis)]


def transport(rank, width, thresholds):
    images = []
    for source in range(1 << rank):
        for lane in range(width):
            wire = source
            for axis in range(rank):
                bit = 1 << axis
                if lane < thresholds[axis, wire & ~bit]:
                    wire ^= bit
            images.append(wire * width + lane)
    return tuple(images)


def recover(rank, width, images):
    """Read a wire's position before each stage from its two endpoints alone."""
    edges = cube_edges(rank)
    states = {edge: [None] * width for edge in edges}
    assert sorted(images) == list(range((1 << rank) * width))
    for start, end in enumerate(images):
        source, lane = divmod(start, width)
        target, end_lane = divmod(end, width)
        assert end_lane == lane
        for axis in range(rank):
            bit = 1 << axis
            processed = bit - 1
            before = (target & processed) | (source & ~processed)
            entry = states[axis, before & ~bit]
            crossed = bool((source ^ target) & bit)
            assert entry[lane] is None or entry[lane] == crossed
            entry[lane] = crossed
    result = {}
    for edge, flags in states.items():
        assert None not in flags
        cut = sum(flags)
        assert flags == [True] * cut + [False] * (width - cut)
        result[edge] = cut
    return result


def perfect_matchings(rank, allowed):
    """Enumerate matchings by assigning a neighbour to each even-parity vertex."""
    even = [v for v in range(1 << rank) if v.bit_count() % 2 == 0]

    def extend(index, used, selected):
        if index == len(even):
            yield frozenset(selected)
            return
        vertex = even[index]
        for axis in range(rank):
            bit = 1 << axis
            partner = vertex ^ bit
            edge = (axis, vertex & ~bit)
            if partner not in used and edge in allowed:
                yield from extend(index + 1, used | {partner}, selected + [edge])

    yield from extend(0, set(), [])


def factorizations(rank):
    def extend(colour, remaining, assigned):
        if not remaining:
            yield assigned
            return
        for matching in perfect_matchings(rank, remaining):
            yield from extend(colour + 1, remaining - matching,
                              assigned | dict.fromkeys(matching, colour))
    yield from extend(1, set(cube_edges(rank)), {})


def check_blocks(rank, block_size, library, rng):
    """Compare the whole network to local routing followed by the high-bit complement."""
    mask = (1 << block_size) - 1
    local = {}
    global_edges = {}
    for base in range(0, rank, block_size):
        group = mask << base
        for outside in range(1 << rank):
            if outside & group:
                continue
            choices = rng.choice(library)
            local[base, outside] = transport(block_size, block_size, choices)
            for (axis, wire), colour in choices.items():
                global_edges[base + axis, outside | (wire << base)] = base + colour
    whole = transport(rank, rank, global_edges)
    assert recover(rank, rank, whole) == global_edges
    for source in range(1 << rank):
        for lane in range(rank):
            base = (lane // block_size) * block_size
            outside = source & ~(mask << base)
            local_wire = (source >> base) & mask
            mapped = local[base, outside][local_wire * block_size + lane - base]
            restored = outside | ((mapped // block_size) << base)
            high_bits = (1 << rank) - (1 << (base + block_size))
            assert whole[source * rank + lane] == (restored ^ high_bits) * rank + lane


if __name__ == '__main__':
    rank, width = 2, 4
    edges = cube_edges(rank)
    images_seen = set()
    for values in product(range(width + 1), repeat=len(edges)):
        choice = dict(zip(edges, values))
        images = transport(rank, width, choice)
        assert recover(rank, width, images) == choice
        images_seen.add(images)
    assert len(images_seen) == (width + 1) ** len(edges)

    colourings = list(factorizations(3))
    colour_images = {transport(3, 3, colouring) for colouring in colourings}
    assert len(colour_images) == len(colourings)
    for colouring in colourings:
        assert recover(3, 3, transport(3, 3, colouring)) == colouring
    rng = Random(137)
    for _ in range(8):
        check_blocks(6, 3, colourings, rng)
    print(f"Recovered all {len(images_seen)} threshold tables and all "
          f"{len(colourings)} ordered 3-cube factorizations. "
          "Eight rank-six block constructions agree on every terminal.")
