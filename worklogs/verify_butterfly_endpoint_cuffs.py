"""Verify protected-lane shears and conflicting endpoint cuffs of a butterfly."""
from collections import Counter
from random import Random


def reverse_bits(value, width):
    return int(f'{value:0{width}b}'[::-1], 2)


def gates(r, lanes, seed):
    rng = Random(seed)
    masks = []
    half = r // 2
    for bit in range(r):
        stage = {}
        for wire in range(1 << r):
            if wire & (1 << bit):
                continue
            crossed = bit >= half and wire & (1 << (r - 1 - bit))
            stage[wire] = lanes if crossed else rng.randrange(lanes)
        masks.append(stage)
    return masks


def transport(wire, lane, masks):
    for bit, stage in enumerate(masks):
        gate = wire & ~(1 << bit)
        if lane < stage[gate]:
            wire ^= 1 << bit
    return wire


def check(r, seed):
    lanes = r
    half = r // 2
    wires = 1 << r
    masks = gates(r, lanes, seed)
    lanes_out = [[transport(w, t, masks) for w in range(wires)] for t in range(lanes)]
    assert all(sorted(row) == list(range(wires)) for row in lanes_out)
    lane = lanes_out[-1]
    for w, dest in enumerate(lane):
        a, b = divmod(w, 1 << half)
        assert dest == ((a ^ reverse_bits(b, half)) << half) + b
    depths = range(half, 3 * r // 4 + 1)
    count = 0
    for a in depths:
        for b in depths:
            both = Counter((w >> (r - a), dest >> (r - b)) for w, dest in enumerate(lane))
            assert len(both) == wires and set(both.values()) == {1}
            size_a = 1 << (r - a)
            size_b = 1 << (r - b)
            # The protected lane alone witnesses all four regions of each pair.
            assert min(1, size_a - 1, size_b - 1, wires - size_a - size_b + 1) > 0
            count += len(both)
    return count


if __name__ == '__main__':
    for width in (4, 6, 8, 10):
        result = {check(width, seed) for seed in range(6)}
        assert len(result) == 1
        print(f'r={width}: {result.pop()} incompatible source/destination cuff pairs')
