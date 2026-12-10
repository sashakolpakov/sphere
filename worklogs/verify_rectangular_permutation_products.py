#!/usr/bin/env python3
"""Exact finite checks for rectangular and mixed-radix permutation products.

Dependencies: Python standard library only.  Run this file directly.

Composition is left acting: compose(after, before)[x] = after[before[x]].
For a rectangle, first permute within rows, then within columns.  The
intermediate site is (input row, output column), so the factors are unique.
For digit passes, the intermediate is the output prefix and input suffix.
All intermediate maps must be bijections; this condition is also sufficient.

These are permutation-counting checks, not a geometric triangulation claim.
"""

from collections import Counter
from itertools import combinations, pairwise, permutations, product
from math import comb, factorial, prod


def compose(after, before):
    return tuple(after[image] for image in before)


def inverse(permutation):
    result = [None] * len(permutation)
    for source, target in enumerate(permutation):
        result[target] = source
    assert all(source is not None for source in result)
    return tuple(result)


def coordinate_grid(dimensions):
    sites = tuple(product(*(range(size) for size in dimensions)))
    return sites, {site: index for index, site in enumerate(sites)}


def axis_group(dimensions, axis):
    """All independently chosen permutations on the fibres of one axis."""
    sites, index = coordinate_grid(dimensions)
    contexts = tuple(sorted({site[:axis] + site[axis + 1 :] for site in sites}))
    context_index = {context: number for number, context in enumerate(contexts)}
    local_permutations = tuple(permutations(range(dimensions[axis])))
    for choices in product(local_permutations, repeat=len(contexts)):
        result = []
        for site in sites:
            context = site[:axis] + site[axis + 1 :]
            target = list(site)
            target[axis] = choices[context_index[context]][site[axis]]
            result.append(index[tuple(target)])
        yield tuple(result)


def compose_passes(passes):
    result = tuple(range(len(passes[0])))
    for axis_pass in passes:
        result = compose(axis_pass, result)
    return result


def hybrid_layers(permutation, dimensions):
    """Return every output-prefix/input-suffix map, including both ends."""
    sites, index = coordinate_grid(dimensions)
    return tuple(
        tuple(
            index[sites[permutation[source]][:cut] + site[cut:]]
            for source, site in enumerate(sites)
        )
        for cut in range(len(dimensions) + 1)
    )


def recover_digit_passes(permutation, dimensions):
    layers = hybrid_layers(permutation, dimensions)
    size = len(permutation)
    if any(len(set(layer)) != size for layer in layers):
        return None
    return tuple(compose(after, inverse(before)) for before, after in pairwise(layers))


def recover_rectangle(permutation, rows, columns):
    """Independent row/column formula, in row-major coordinates."""
    first = []
    for row in range(rows):
        output_columns = [
            permutation[row * columns + column] % columns for column in range(columns)
        ]
        if len(set(output_columns)) != columns:
            return None
        first.extend(row * columns + column for column in output_columns)
    first = tuple(first)
    second = compose(permutation, inverse(first))
    for source, target in enumerate(second):
        assert source % columns == target % columns
    return first, second


def check_rectangle(rows, columns):
    dimensions = (rows, columns)
    row_group = tuple(axis_group(dimensions, 1))
    column_group = tuple(axis_group(dimensions, 0))
    size = rows * columns
    identity = tuple(range(size))
    assert set(row_group) & set(column_group) == {identity}
    images = set()
    for first, second in product(row_group, column_group):
        image = compose(second, first)
        assert image not in images
        images.add(image)
        assert recover_rectangle(image, rows, columns) == (first, second)
    recognized = {
        permutation
        for permutation in permutations(range(size))
        if recover_rectangle(permutation, rows, columns) is not None
    }
    expected = factorial(columns) ** rows * factorial(rows) ** columns
    assert images == recognized
    assert len(images) == expected
    print(
        f"rectangle {rows}x{columns}: {expected}/{factorial(size)}; "
        "unique factors and exact image PASS"
    )


def trace_active_slots(passes):
    """Follow paired switch slots and the local chains on each address."""
    size = len(passes[0])
    partners = {}
    next_slot = {}
    for address in range(size):
        previous = (-1, address)
        for time, axis_pass in enumerate(passes):
            other = axis_pass[address]
            if other == address:
                continue
            slot = (time, address)
            partners[slot] = (time, other)
            next_slot[previous] = slot
            previous = slot

    result = []
    used = set()
    for address in range(size):
        current = (-1, address)
        while current in next_slot:
            slot = next_slot[current]
            assert slot[0] > current[0] and slot not in used
            used.add(slot)
            current = partners[slot]
        result.append(current[1])
    assert used == set(partners)
    return tuple(result)


def check_digit_passes(dimensions):
    size = prod(dimensions)
    groups = tuple(
        tuple(axis_group(dimensions, axis)) for axis in range(len(dimensions))
    )
    identity = tuple(range(size))
    for first, second in combinations(groups, 2):
        assert set(first) & set(second) == {identity}
    images = set()
    weights = Counter()
    for passes in product(*groups):
        image = compose_passes(passes)
        assert image not in images
        images.add(image)
        assert recover_digit_passes(image, dimensions) == passes
        if all(base == 2 for base in dimensions):
            assert trace_active_slots(passes) == image
            switch_count = sum(
                sum(source != target for source, target in enumerate(axis_pass)) // 2
                for axis_pass in passes
            )
            weights[switch_count] += 1
    recognized = set()
    for permutation in permutations(range(size)):
        recovered = recover_digit_passes(permutation, dimensions)
        if recovered is not None:
            assert all(
                axis_pass in group for axis_pass, group in zip(recovered, groups)
            )
            assert compose_passes(recovered) == permutation
            recognized.add(permutation)
    expected = prod(factorial(base) ** (size // base) for base in dimensions)
    assert images == recognized
    assert len(images) == expected
    # Restrict whole-pass catalogues independently: injectivity must persist.
    catalogues = tuple(group[:: axis + 2] for axis, group in enumerate(groups))
    restricted = {compose_passes(passes) for passes in product(*catalogues)}
    assert len(restricted) == prod(map(len, catalogues))
    print(
        f"digit passes {dimensions}: {expected}/{factorial(size)}; "
        f"restricted catalogue count {len(restricted)} PASS"
    )
    if all(base == 2 for base in dimensions):
        total_switches = len(dimensions) * size // 2
        assert weights == Counter(
            {
                weight: comb(total_switches, weight)
                for weight in range(total_switches + 1)
            }
        )
        # Some switches from different passes share a site; no common
        # disjoint-support condition is used in enumeration or recovery.
        first_single = next(
            axis_pass
            for axis_pass in groups[0]
            if sum(source != target for source, target in enumerate(axis_pass)) == 2
        )
        support = {
            source for source, target in enumerate(first_single) if source != target
        }
        assert any(
            len({source for source, target in enumerate(axis_pass) if source != target})
            == 2
            and support
            & {source for source, target in enumerate(axis_pass) if source != target}
            for axis_pass in groups[1]
        )
        print(
            f"binary switches: {total_switches}; endpoint weight counts "
            f"{[weights[weight] for weight in range(total_switches + 1)]} PASS"
        )
    return images


def check_fixed_tail(images, active_size, total_size):
    """A fixed unused tail preserves the exact image count without collisions."""
    padded = {image + tuple(range(active_size, total_size)) for image in images}
    assert len(padded) == len(images)
    assert all(image[:active_size] in images for image in padded)
    print(
        f"fixed-tail padding {active_size}->{total_size}: "
        f"{len(padded)} distinct products PASS"
    )


def main():
    check_rectangle(1, 4)
    check_rectangle(2, 2)
    check_rectangle(2, 3)
    check_digit_passes((3, 2))
    cube_images = check_digit_passes((2, 2, 2))
    check_fixed_tail(cube_images, 8, 11)
    print("All exact checks passed. No geometry or sphere count is asserted.")


if __name__ == "__main__":
    main()
