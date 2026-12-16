"""Check the zone decomposition on complete short rotation/switch inventories."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_full_cycle_coset_matchings import binary_basis
from verify_incidence_path_splices import cycles
from verify_residual_circuit_incidence import components, xor_row


def check(order, red, blue, third, tally):
    k = len(order) // 2
    base = cycles(order)
    n = len(base)
    loc = {x: i for i, row in enumerate(base) for x in row}
    edges = [(loc[2*i], loc[2*i+1]) for i in range(k)]

    def comps(mask):
        return components(n, [edge for i, edge in enumerate(edges) if mask >> i & 1])

    if len(set(comps((1 << k) - 1))) != 1:
        return

    def rows(mask):
        return cycles(tuple(i ^ (mask >> (i // 2) & 1) for i in order))

    def rank(masks):
        return len(binary_basis([
            xor_row(row) for mask in masks for row in rows(mask)
        ]))

    if rank((0, red, blue, third)) != k + 1:
        return

    def saturate(mask):
        for i, (v, w) in enumerate(edges):
            if third >> i & 1:
                parts = comps(mask)
                if parts[v] != parts[w]:
                    mask |= 1 << i
                    tally["saturation joins"] += 1
        return mask

    red, blue = saturate(red), saturate(blue)
    assert rank((0, red, blue, third)) == k + 1
    r, b = comps(red), comps(blue)
    pairs = list(zip(r, b))
    active = red | blue | third
    uncoloured = k - active.bit_count()
    assert len(set(comps(active))) == 1 + uncoloured
    assert len(set(pairs)) == len(set(r)) + len(set(b)) - 1 - uncoloured
    for mask in (red & third, blue & third, third & (red | blue)):
        parts = comps(mask)
        # The components of each active colour span exactly the hub pairs.
        assert len(set(parts)) == len(set(pairs)) == len(set(zip(parts, pairs)))

    private = third & ~(red | blue)
    faces = rows(third)
    which = {x: j for j, row in enumerate(faces) for x in row}
    dual = [(which[2*i], which[2*i+1]) for i in range(k) if private >> i & 1]
    assert len(set(components(len(faces), dual))) == len(faces) - len(dual)
    tally["connected full-rank inputs"] += 1
    tally["multiple zones"] += int(len(set(pairs)) > 1)
    tally["private third edges"] += len(dual)


def main():
    rng = Random(77351)
    tally = Counter()
    for k in (1, 2, 3, 4, 6, 9):
        n = 2*k + 1
        tests = permutations(range(n)) if k < 3 else (
            rng.sample(range(n), n) for _ in range(10000)
        )
        for perm in tests:
            masks = product(range(1 << k), repeat=3) if k < 3 else [
                tuple(rng.randrange(1 << k) for _ in range(3))
            ]
            for red, blue, third in masks:
                if red & blue & ~third == 0:
                    check(perm, red, blue, third, tally)
    print(dict(tally))


if __name__ == "__main__":
    main()
