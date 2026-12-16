"""Check the two restrictions on small connected four-partition tables."""

from itertools import permutations, product
from random import Random

from verify_full_cycle_coset_matchings import binary_basis
from verify_incidence_path_splices import cycles
from verify_residual_circuit_incidence import components, xor_row


def apply_mask(perm, mask):
    return tuple(j ^ ((mask >> (j // 2)) & 1) for j in perm)


def split_pieces(perm):
    circles = cycles(perm)
    where = {v: i for i, row in enumerate(circles) for v in row}
    parts = components(len(circles), [
        (where[j], where[j + 1]) for j in range(0, len(perm), 2)
    ])
    result = {}
    for j in range(0, len(perm), 2):
        result.setdefault(parts[where[j]], []).append(j // 2)
    return result.values()


def restrict(perm, masks, retained):
    """First-return permutation, with old pairs kept in increasing order."""
    keep = [2 * i + t for i in retained for t in (0, 1)]
    idx = {x: j for j, x in enumerate(keep)}
    projected = []
    for x in keep:
        y = perm[x]
        while y not in idx:
            y = perm[y]
        projected.append(idx[y])
    return tuple(projected), tuple(
        sum(((mask >> old) & 1) << new for new, old in enumerate(retained))
        for mask in masks
    )


def pass_once(perm, masks):
    red, blue, last = masks
    assert not red & blue & ~last
    keep = (red | blue) & last
    reduced, masks = restrict(perm, masks, [j for j in range(len(perm) // 2) if keep & (1 << j)])
    return [restrict(reduced, masks, pairs) for pairs in split_pieces(reduced)]


def full_rank(perm, masks):
    rows = [xor_row(row) for mask in (0, *masks) for row in cycles(apply_mask(perm, mask))]
    return len(binary_basis(rows)) == len(perm) // 2 + 1


def check(perm, masks):
    if len(split_pieces(perm)) != 1 or not full_rank(perm, masks):
        return None
    sizes = []
    for first, (red, blue, last) in pass_once(perm, masks):
        assert full_rank(first, (red, blue, last))
        reverse = apply_mask(first, last)
        for p, (a, b, c) in pass_once(reverse, (red ^ last, blue ^ last, last)):
            assert a & b == 0
            assert a | b == c == (1 << (len(p) // 2)) - 1
            assert full_rank(p, (a, b, c))
            sizes.append(len(p) // 2)
    assert sum(sizes) <= len(perm) // 2
    return sizes


def main():
    rng = Random(7609)
    checked = full = nonempty = 0
    local = [x for x in product(range(2), repeat=3) if x != (1, 1, 0)]
    for n in range(1, 9):
        if n <= 2:
            tables = product(permutations(range(2 * n)), product(local, repeat=n))
        else:
            tables = ((rng.sample(range(2 * n), 2 * n), rng.choices(local, k=n)) for _ in range(2000))
        for perm, types in tables:
            masks = tuple(sum(t[j] << i for i, t in enumerate(types)) for j in range(3))
            checked += 1
            sizes = check(perm, masks)
            if sizes is not None:
                full += 1
                nonempty += bool(sizes)
    print(f"{checked} tables, {full} connected full-rank, {nonempty} with nonempty rectangle cores")


if __name__ == "__main__":
    main()
