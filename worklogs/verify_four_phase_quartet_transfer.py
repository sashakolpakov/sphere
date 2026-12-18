"""Check the fixed quartet phase formulas on native four-matching tables."""

from itertools import permutations, product
from math import prod
from random import Random

from verify_complementary_packet_returns import exchange
from verify_complementary_positive_systems import below, positive_group
from verify_permutation_cycle_splits import native_table
from verify_planar_edge_fold_gate_criterion import classes
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def quartet(d, a, b, c):
    size = len(d)
    r, t, q = [], [], []
    for i in range(size):
        k = 4 * i
        r.extend((k + 1, k, k + 3, k + 2))
        t.extend((k + 3, k + 2, k + 1, 4 * ((i + 1) % size)))
        q.extend((4*d[i]+3, 4*b[i]+2, 4*c[i]+1, 4*a[i]))
    return tuple(r), tuple(t), tuple(q)


def positive_table(r, t, q):
    x = inverse(t)
    return native_table(x, compose(r, x), compose(t, q))


def doubled_table(clock, a, c, b):
    sites = tuple(range(len(a)))
    back = inverse(clock)
    return native_table(exchange(sites, compose(a, back)), exchange(clock, back),
                        exchange(compose(clock, b), compose(c, back)))


def length(row):
    return len(row) - len(cycles(row))


def prefix(row, target):
    return length(row) + length(compose(inverse(row), target)) == length(target)


def quartet_partition(row):
    edges = [(i // 4, j // 4) for i, j in enumerate(row)]
    return classes(edges, len(row) // 4)


def same_partition(left, right):
    return all((x == y) == (u == v) for x, u in zip(left, right)
               for y, v in zip(left, right))


def check(d, a, b, c, clock):
    size = len(clock)
    r, t, q = quartet(d, a, b, c)
    phase_swap = tuple(i + (1 if i % 4 == 2 else -1 if i % 4 == 3 else 0)
                       for i in range(4 * size))
    rebased = compose(phase_swap, compose(r, compose(q, phase_swap)))
    h = [i for i in range(4 * size) if i % 4 in (0, 3)]
    ordering = tuple((i + 1) % (2 * size) for i in range(2 * size))
    returns = []
    for row, phase in ((q, a), (rebased, c)):
        first = tuple(h.index(row[i]) for i in h)
        assert first == tuple(v for i in range(size) for v in (2*d[i]+1, 2*phase[i]))
        returns.append(below(inverse(ordering), first))
    upper = inverse(d)
    allowed = prefix(upper, clock) and prefix(a, upper) and prefix(c, upper)
    assert allowed == all(returns)
    native = positive_table(r, t, q)
    if not allowed:
        assert not native.isSphere()
        return False
    old = positive_group((b, compose(a, b), compose(c, b)))
    comparison = doubled_table(clock, a, c, b)
    assert native.homology() == old.abelianisation() == comparison.homology()
    sphere = native.isSphere()
    assert sphere == comparison.isSphere()
    if sphere:
        assert same_partition(quartet_partition(q), classes(cycles(d), size))
        if d == inverse(clock):
            assert same_partition(quartet_partition(compose(t, q)),
                                  classes(cycles(a) + cycles(c), size))
    return sphere


def verify():
    rng = Random(918302)
    partial_counts = {0: 1}
    checked = 0
    for size in range(1, 7):
        rows = list(permutations(range(size)))
        clock = tuple((i + 1) % size for i in range(size))
        prefixes = [r for r in rows if below(clock, r)]
        if size <= 3:
            total = direct = 0
            for d, a, b, c in product(rows, repeat=4):
                sphere = check(d, a, b, c, clock)
                checked += 1
                total += sphere
                direct += sphere and d == inverse(clock)
            partial_counts[size] = direct
            expected = sum(prod(partial_counts[len(block)] for block in cycles(upper))
                           for upper in prefixes)
            assert total == expected
            print(f"{size} quartets: {direct} fixed-backward-phase and {total} total spheres.")
        else:
            for i in range(160):
                upper = rng.choice(prefixes)
                lower = [r for r in prefixes if prefix(r, upper)]
                if i % 2:
                    sample = (inverse(upper), rng.choice(lower), rng.choice(rows),
                              rng.choice(lower))
                else:
                    sample = tuple(rng.choice(rows) for _ in range(4))
                check(*sample, clock)
                checked += 1
    print(f"Checked {checked} phase assignments on the native tables.")


if __name__ == "__main__":
    verify()
