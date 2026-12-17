"""Build the five-sided comparison tables and recover the original named inputs."""

from itertools import permutations, product

from verify_clock_square_pairings import (FIVE_SIGMA, cycles, decode_polygon,
                                         five_block_lift, pages, polygon_table,
                                         side_matchings, square_table)
from verify_long_wreath_conjugates import put_cycle
from verify_ternary_square_triangle_test import compose, inverse


def transfer(sigma, b, m, k):
    h = len(sigma)
    total = h + 8 * k + 7
    extension = tuple(range(h, total))
    partner = list(sigma + extension)
    for i in range(k):
        put_cycle(partner, [h + 2 * i, h + 5 * k - 1 - i, h + 2 * i + 1])
    page = list(m + extension)
    marker = list(range(total))
    for perm in (page, marker):
        put_cycle(perm, list(reversed(range(total - 7, total - 2))))
        put_cycle(perm, [total - 2, total - 1])
    lifted, blue, magenta = five_block_lift(tuple(partner), b + extension, tuple(page))
    _, _, sparse = five_block_lift(tuple(partner), b + extension, tuple(marker))
    rows = side_matchings(blue, magenta) + (sparse,)
    return lifted, rows


def check(sigma, b, m, k, native):
    h = len(sigma)
    total = h + 8 * k + 7
    partner, rows = transfer(sigma, b, m, k)
    identity, blue, clock, magenta, fixed = rows
    for circuit in cycles(magenta):
        assert (all(fixed[i] == identity[i] for i in circuit)
                or all(fixed[i] == magenta[i] for i in circuit))
    # The chart is connected by its clock. Euler gives a direct rotation check.
    faces = sum(len(cycles(compose(inverse(left), right)))
                for left, right in zip(rows, rows[1:] + rows[:1]))
    assert 2 * len(clock) - 5 * len(clock) + faces == 2

    conjugate = compose(partner, compose(fixed, inverse(partner)))
    assert all(conjugate[5 * i + FIVE_SIGMA[3]] % 5 == FIVE_SIGMA[2] for i in range(total))
    restricted = tuple(conjugate[5 * i + FIVE_SIGMA[3]] // 5 for i in range(total))
    prepared = tuple(partner[5 * i] // 5 for i in range(total))
    assert restricted == compose(prepared, prepared)
    energy = min(sum(min((j - i - u) % total, (i + u - j) % total)
                     for i, j in enumerate(restricted)) for u in range(total))
    assert energy >= 4 * k * k
    if not native:
        return

    original = square_table(sigma, b, m)
    lifted = polygon_table(partner, rows)
    assert lifted.size() == 30 * total and lifted.isValid() and lifted.isOrientable()
    assert decode_polygon(lifted, 5) == (partner, rows)
    assert tuple(partner[5 * i] // 5 for i in range(h)) == sigma
    assert tuple(blue[5 * i] // 5 for i in range(h)) == b
    assert tuple(magenta[5 * i] // 5 for i in range(h)) == m
    original.simplify()
    lifted.simplify()
    assert str(original.homology()) == str(lifted.homology())
    assert original.isSphere() == lifted.isSphere()


if __name__ == "__main__":
    native = combinatorial = 0
    for h in range(1, 5):
        nc = pages(h)
        for j, case in enumerate(product(permutations(range(h)), nc, nc)):
            physical = h <= 2 or (h == 3 and j % 15 == 0)
            check(*case, k=1, native=physical)
            native += physical
            combinatorial += 1
        print(f"h={h}: checked {combinatorial} rotations cumulatively", flush=True)
    for k in (1, 2, 4):
        check((1, 2, 0), (0, 1, 2), (0, 1, 2), k, True)
        native += 1
    print(f"Checked {combinatorial} five-page rotations and {native} native readings and sphere tests")
