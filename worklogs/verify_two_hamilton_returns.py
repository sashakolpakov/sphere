"""Four Schreier returns, two alternating polygons and their signed squares."""

from itertools import permutations
from random import Random

from verify_five_directed_returns import parts, plane, transitive
from verify_modular_interval_words import free, inverse
from verify_two_block_five_returns import nullity, relations
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def test(a):
    n = len(a)
    m = n // 2
    x = tuple(i ^ 1 for i in range(n))
    y = perm(n, *[(i, (i + 1) % n) for i in range(1, n, 2)])
    d = mul(a, y)
    z = mul(a, y, inv(a))
    edges = [(a[i] // 2, a[y[i]] // 2) for i in range(1, n, 2)]
    assert sorted(i for pair in edges for i in pair) == [i // 2 for i in range(n)]
    reach = {0}
    for _ in range(m):
        for p, q in edges:
            if p in reach or q in reach:
                reach.update([p, q])
    assert (len(reach) == m) == transitive(x, z)
    counts = tuple(map(cycles, (a, mul(a, x), d, mul(d, x))))
    rows = [[i + 1, -1 - p, 1 + (i + 1) % m, -1 - q] for i, (p, q) in enumerate(edges)]
    defect = nullity((perm(m),), [[1], *rows])
    pairs = ((a, d), (mul(a, x), mul(d, x)), (a, x), (d, x))
    if not defect:
        assert all(transitive(*p) for p in pairs)
        assert sum(counts) <= 2 * m + 4
    word_list = [(1,), (2, 1), (3, 1), (2, 3, 1)]
    moves = (a, x, y)
    four = relations(moves, word_list)
    assert len(four) == sum(counts)
    all_rows = relations(moves, [*word_list, (2,), (3,)])
    native = nullity(moves, all_rows)
    assert native >= 2 * m + 4 - len(four)
    if not native and all(transitive(*p) for p in pairs):
        assert sum(counts) == 2 * m + 4 and not defect
    if not all(transitive(*p) and plane(*p) for p in pairs):
        return False
    assert defect == native

    # Test the square signs by formal, independently named potentials.
    def labels(p, offset):
        return {i: offset + min(row) + 1 for row in parts(p) for i in row}

    u, v = labels(a, 0), labels(d, n)
    l = [[v[i], -u[i]] for i in range(n)]
    for i in range(1, n, 2):
        j = y[i]
        assert not free(l[i] + inverse(l[a[i]]) + l[j] + inverse(l[a[j]]))
    return not native and transitive(x, z)


def main():
    rng = Random(1770)
    for m in range(1, 4):
        # At m=2 every row contains each of the two indices twice.
        assert bool(sum(test(a) for a in permutations(range(2 * m)))) == (m != 2)
    for m in range(4, 17):
        for _ in range(15):
            test(tuple(rng.sample(range(2 * m), 2 * m)))
    print(
        "Four returns, binary dependencies, alternating polygons and ordered square signs passed"
    )


if __name__ == "__main__":
    main()
