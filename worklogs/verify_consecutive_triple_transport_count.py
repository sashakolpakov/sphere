"""Test the six-site clock merger on the 24-tetrahedron native tables."""

from itertools import permutations, product

from verify_complementary_packet_returns import component_count, exchange
from verify_complementary_positive_systems import below
from verify_permutation_cycle_splits import native_table
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def count(r):
    n = len(r)
    names = tuple(range(n))
    clock = tuple((i + 1) % n for i in names)
    reverse_clock = inverse(clock)
    a = exchange(names, compose(r, reverse_clock))
    b = exchange(clock, reverse_clock)
    named = list(permutations(names))
    total = connected = both_transitive = 0
    for t in named:
        if not below(clock, t):
            continue
        tau = compose(t, reverse_clock)
        old_connected = component_count(cycles(t) + cycles(r), n) == 1
        for p in named:
            if native_table(a, b, exchange(p, tau)).isSphere():
                total += 1
                if old_connected:
                    connected += 1
                    q = compose(reverse_clock, p)
                    both_transitive += component_count(cycles(r) + cycles(q), n) == 1
    return total, connected, both_transitive


def splice(left, right):
    t, q = left
    more_t, more_q = right
    cut = len(t)
    successors = list(t) + [cut + i for i in more_t]
    first = successors[cut - 1]
    successors = [cut if j == first else first if j == cut else j for j in successors]
    return tuple(successors), tuple(q) + tuple(cut + i for i in more_q)


def check_splices():
    seeds = (
        ((1, 2, 0), (0, 2, 1)),
        ((0, 1, 3, 2, 4, 5), (5, 0, 1, 2, 3, 4)),
        ((1, 2, 3, 4, 5, 0), (0, 1, 3, 2, 4, 5)),
    )
    records = set()
    for sequence in product(seeds, repeat=3):
        joined = sequence[0]
        for seed in sequence[1:]:
            joined = splice(joined, seed)
        t, q = joined
        n = len(q)
        r = tuple(3 * (i // 3) + (i + 1) % 3 for i in range(n))
        z = tuple((i + 1) % n for i in range(n))
        assert below(z, t) and component_count(cycles(r) + cycles(t), n) == 1
        assert component_count(cycles(r) + cycles(q), n) == len(sequence)
        x = inverse(t)
        assert native_table(x, compose(r, x), compose(t, q)).isSphere()
        assert joined not in records
        records.add(joined)
    print(f"Verified {len(records)} sequences of variable-length splices.", flush=True)


def check_consecutive_padding():
    # The old R-pairs live in the first two slots of each longer R-cycle.
    n = 4
    r = tuple(i ^ 1 for i in range(2 * n))
    eta = (1, 0, 3, 2)
    t = tuple(x for i in range(n) for x in (2 * eta[i] + 1, 2 * ((i + 1) % n)))
    checked = 0
    for u, v in product(permutations(range(n)), repeat=2):
        if component_count(cycles(u) + cycles(v), n) > 1:
            continue
        inv_v = inverse(v)
        w = tuple(x for i in range(n) for x in (2 * u[i] + 1, 2 * inv_v[i]))
        for width in (3, 5):
            def extend(row):
                return tuple(
                    width * (row[2 * block + col] // 2) + row[2 * block + col] % 2
                    if col < 2 else width * block + col
                    for block in range(n) for col in range(width)
                )

            rr = tuple(width * (i // width) + (i + 1) % width for i in range(n * width))
            tt, ww = extend(t), extend(w)
            assert below(tuple((i + 1) % (n * width) for i in range(n * width)), tt)
            assert component_count(cycles(rr) + cycles(ww), n * width) == 1
            assert component_count(cycles(rr) + cycles(tt), n * width) == 1

            def reduced(row, width):
                out = []
                for cycle in cycles(row):
                    old = [2 * (i // width) + i % width for i in cycle if i % width < 2]
                    if old:
                        j = old.index(min(old))
                        out.append(tuple(old[j:] + old[:j]))
                return sorted(out)

            for before, after in ((w, ww), (compose(r, w), compose(rr, ww)),
                                  (compose(t, w), compose(tt, ww))):
                assert reduced(before, 2) == reduced(after, width)
            checked += 1
    print(f"Verified literal return-word substitutions in {checked} degree changes.", flush=True)


if __name__ == "__main__":
    check_splices()
    check_consecutive_padding()
    for row, expected in (
        ((1, 2, 0), (25, 25, 25)),
        ((1, 2, 0, 4, 5, 3), (18928, 18303, 15628)),
        ((1, 2, 3, 4, 5, 0), (17424, 17424, 17424)),
    ):
        found = count(row)
        assert found == expected
        print(f"R = {row} has {found[0]} passing pairs, {found[1]} connected, {found[2]} with a transitive (R,q) as well.", flush=True)
