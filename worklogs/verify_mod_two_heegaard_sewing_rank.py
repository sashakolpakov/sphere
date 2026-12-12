"""Compute small transverse-Lagrangian and alternating-cycle ranks over F_2."""

from itertools import permutations


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            col = row.bit_length() - 1
            if col not in pivots:
                pivots[col] = row
                break
            row ^= pivots[col]
    return len(pivots)


def lagrangian_spaces(genus):
    ambient_size = 1 << (2 * genus)
    lower_coordinates = sum(1 << (2 * i) for i in range(genus))
    spaces = {frozenset([0])}
    for _ in range(genus):
        extensions = set()
        for space in spaces:
            for new in range(1, ambient_size):
                dual = ((new & lower_coordinates) << 1) | ((new >> 1) & lower_coordinates)
                if new not in space and all((dual & x).bit_count() % 2 == 0 for x in space):
                    extensions.add(space.union(x ^ new for x in space))
        spaces = extensions
    return list(spaces)


def one_alternating_component(left, right):
    # right[j] is the inverse matching, so following two edges gives the product.
    site = 0
    for length in range(1, len(left) + 1):
        site = right[left[site]]
        if site == 0:
            return length == len(left)
    raise ValueError("permutation orbit failed to close")


def support_rank(records, compatible):
    return binary_rank(
        sum(1 << j for j, right in enumerate(records) if compatible(left, right))
        for left in records
    )


if __name__ == "__main__":
    for g in range(1, 4):
        spaces = lagrangian_spaces(g)
        rank = support_rank(spaces, lambda x, y: len(x & y) == 1)
        if rank != 2**g:
            raise ValueError((g, rank))
        print(f"Genus {g}: {len(spaces)} Lagrangians, transverse-pair rank {rank}.")
    for m in range(1, 7):
        records = list(permutations(range(m)))
        rank = support_rank(records, one_alternating_component)
        if rank != 2 ** (m - 1):
            raise ValueError((m, rank))
        print(f"{m} sites: {len(records)} permutations, full-cycle rank {rank}.")
