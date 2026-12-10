"""Check half-packet routing and contracted one-depth sparse switches.

This is an exact combinatorial check. The relative ball operations used by
the proof are the existing prepared shuffle, transpose and cable lemmas.
Run: python3 -B worklogs/verify_sparse_switch_product_routing.py
"""

from __future__ import annotations

from itertools import product

from verify_bounded_run_shuffle_words import Config, generate


def reverse_bits(value, width):
    result = 0
    for _ in range(width):
        result = (result << 1) | (value & 1)
        value >>= 1
    assert value == 0
    return result


def reversal(items):
    width = (len(items) - 1).bit_length()
    assert len(items) == 1 << width
    return [items[reverse_bits(i, width)] for i in range(len(items))]


def metadata(depth):
    if depth == 0:
        return []
    return [depth] * (1 << (depth - 1)) + metadata(depth - 1) + metadata(depth - 1)


def contract(word):
    result = []
    for letter in word:
        if not result or letter != result[-1]:
            result.append(letter)
    if len(result) > 1 and result[0] == result[-1]:
        result.pop()
    return tuple(result)


def frontiers(depth):
    """Every rooted pruning of the complete binary tree."""
    yield None
    if depth:
        children = tuple(frontiers(depth - 1))
        yield from product(children, repeat=2)


def frontier_transport(shape, items):
    """Direct central-switch wiring, stopped at each supplied frontier."""
    if shape is None:
        return list(items), reversal(items)
    midpoint = len(items) // 2
    left, left_local = frontier_transport(shape[0], items[:midpoint])
    right, right_local = frontier_transport(shape[1], items[midpoint:])
    actual = [x for pair in zip(left, right) for x in pair]
    return actual, left_local + right_local


def main():
    source_cases = 0
    for depth, scale in ((1, 2), (2, 2), (2, 4), (3, 2), (3, 4)):
        config = Config(depth, scale, variant="complementary")
        levels = metadata(depth)
        for active_depth in range(1, depth + 1):
            indices = [i for i, level in enumerate(levels) if level == active_depth]
            outputs = {}
            for values in product(range(scale + 1), repeat=len(indices)):
                parameters = [scale // 2] * config.dimensions
                for i, value in zip(indices, values):
                    parameters[i] = value
                signs = tuple(
                    (value > scale // 2) - (value < scale // 2) for value in values
                )
                output = contract(generate(config, parameters))
                assert outputs.setdefault(signs, output) == output
                source_cases += 1

    stretch_cases = 0
    for levels in range(1, 8):
        for width in (1, 2, 3, 7):
            streams = [[(j, i) for i in range(width)] for j in range(1 << levels)]
            while len(streams) > 1:
                streams = [
                    [x for pair in zip(streams[j], streams[j + 1]) for x in pair]
                    for j in range(0, len(streams), 2)
                ]
            expected = [
                (reverse_bits(j, levels), i)
                for i in range(width)
                for j in range(1 << levels)
            ]
            assert streams == [expected]
            stretch_cases += 1

    frontier_cases = 0
    for depth in range(5):
        items = list(range(1 << (depth + 1)))
        for shape in frontiers(depth):
            actual, local_reversals = frontier_transport(shape, items)
            assert actual == reversal(local_reversals)
            # Arbitrary zero-width and ordered packets descend through the
            # exact coarse permutation without changing any internal order.
            widths = [(3 * i + 1) % 5 for i in items]

            def cable(order, widths=widths):
                return [(i, lane) for i in order for lane in range(widths[i])]

            assert cable(actual) == cable(reversal(local_reversals))
            frontier_cases += 1

    bit_cases = 0
    for width in range(1, 13):
        high_width = width // 2
        low_width = width - high_width
        low_mask = (1 << low_width) - 1
        for value in range(1 << width):
            high, low = value >> low_width, value & low_mask
            factored = (reverse_bits(low, low_width) << high_width) | reverse_bits(
                high, high_width
            )
            assert factored == reverse_bits(value, width)
            bit_cases += 1

    scaffold_cases = 0
    for bits in range(2, 10):
        size = 1 << bits
        mask = size - 1

        def rotate(value, times, bits=bits, mask=mask):
            times %= bits
            return ((value >> times) | (value << (bits - times))) & mask

        paths = {tuple((rotate(z, j), j) for j in range(bits)) for z in range(size)}
        assert len(paths) == size
        all_vertices = [vertex for path in paths for vertex in path]
        assert len(set(all_vertices)) == size * bits
        gates = 0
        for level in range(bits - 1):
            pairs = set()
            for z in range(size):
                x = rotate(z, level)
                sx = x ^ 3 if (x & 1) != ((x >> 1) & 1) else x
                target = rotate(sx, -level)
                differs = ((z >> level) & 1) != ((z >> (level + 1)) & 1)
                expected = z ^ (3 << level) if differs else z
                assert target == expected
                if target != z:
                    pairs.add(tuple(sorted((z, target))))
                scaffold_cases += 1
            assert len(pairs) == size // 4
            assert len({z for pair in pairs for z in pair}) == size // 2
            gates += len(pairs)
        assert gates == (bits - 1) * size // 4

    print(
        f"PASS {source_cases} one-depth sources, {stretch_cases} stretches, "
        f"{frontier_cases} irregular frontiers, {bit_cases} bit-factor identities, "
        f"{scaffold_cases} lifted gate-frame checks"
    )


if __name__ == "__main__":
    main()
