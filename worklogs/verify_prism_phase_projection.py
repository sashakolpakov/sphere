"""Compare signed phase words with their actual projected prism-edge walks."""

from itertools import product
from random import Random

from verify_prism_registrations_from_trivalent_maps import (
    cycles,
    make_base,
    prism,
    random_map,
    table,
)


def binary_rank(masks):
    pivots = {}
    for mask in masks:
        while mask:
            bit = mask.bit_length() - 1
            if bit not in pivots:
                pivots[bit] = mask
                break
            mask ^= pivots[bit]
    return len(pivots)


def verify(sigma, phases):
    n = len(sigma)
    a, b = make_base(prism(n))
    p, _ = table(a, b, sigma, phases)
    reverse = [sigma[(i + 1) % n] for i in range(n)]
    edge = [None] * n
    num_edges = 0
    for i, j in enumerate(reverse):
        if i < j:
            num_edges += 1
            edge[i], edge[j] = num_edges, -num_edges
    prefixes = [tuple([0] * num_edges)]
    for e in edge:
        row = list(prefixes[-1])
        row[abs(e) - 1] += 1 if e > 0 else -1
        prefixes.append(tuple(row))
    assert prefixes[0] == prefixes[-1]
    generator = [
        tuple(x - y for x, y in zip(prefixes[i], prefixes[j])) for i, j in enumerate(sigma)
    ]

    def parity_bits(vector):
        return sum((x % 2) << i for i, x in enumerate(vector))

    assert binary_rank(map(parity_bits, generator)) == n // 6 + 1
    step = tuple(b[p[site]] for site in range(6 * n))
    total_horizontal = 0
    image_rows = []
    for circuit in cycles(step):
        signed = [0] * num_edges
        projected = [0] * num_edges
        for site in circuit:
            start, crossing, end = (dart // 3 % n for dart in (site, p[site], step[site]))
            top = site < 3 * n
            name, sign = (start, 1) if top else (crossing, -1)
            for i, value in enumerate(generator[name]):
                signed[i] += sign * value
            if crossing != end:
                total_horizontal += 1
                if (crossing + 1) % n == end:
                    e = edge[crossing]
                else:
                    assert (end + 1) % n == crossing
                    e = -edge[end]
                projected[abs(e) - 1] += 1 if e > 0 else -1
        assert signed == projected
        image_rows.append(parity_bits(projected))
    assert total_horizontal == 4 * n  # both traversals of each unoriented circuit
    if not any(phases):
        assert not any(image_rows)
    return binary_rank(image_rows)


def main():
    sigma = (2, 3, 4, 5, 0, 1)
    for phases in product(range(3), repeat=len(sigma)):
        rank = verify(sigma, phases)
        if all(phase == 2 for phase in phases):
            assert rank == 2
    count = 3 ** len(sigma)
    rng = Random(195213)
    for genus in range(2, 9):
        sigma = random_map(genus, rng)
        for _ in range(3):
            verify(sigma, [rng.randrange(3) for _ in sigma])
            count += 1
    print(f"Signed words and projected horizontal walks agree on {count} phase assignments.")


if __name__ == "__main__":
    main()
