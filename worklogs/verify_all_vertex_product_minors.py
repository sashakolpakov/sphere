"""Check all column minors against the component tree rule on actual permutations."""

from itertools import combinations

from verify_cyclic_periodic_anchor import free_reduce
from verify_original_index_mixed_direction import determinant
from verify_surplus_cycles_in_the_paired_triple_test import (
    PARALLEL,
    presentations,
    splice,
)
from verify_three_phase_planar_interpolations import (
    inverse,
    orbits,
    perm,
    product,
    tietze_trivial,
)


def double():
    w = perm(
        18,
        *[(6 * i, 6 * i + 1, 6 * i + 2) for i in range(3)],
        *[(6 * i + 3, 6 * i + 5, 6 * i + 4) for i in range(3)],
    )
    j = perm(18, *[(6 * i + k, 6 * i + 3 + k) for i in range(3) for k in range(3)])
    jp = perm(
        18,
        *[(6 * i, 6 * i + 3) for i in range(3)],
        *[(6 * i + k, (6 * i + 6) % 18 + k + 1) for i in range(3) for k in (1, 4)],
    )
    active = {6 * i + k for i in range(3) for k in (0, 1, 5)}
    return w, j, jp, active


def check(chart):
    w, j, jp, _ = chart
    rows, first, words, tree = presentations(chart)
    g = len(rows)
    tietze_trivial(g, [free_reduce(word) for word in first])
    blocks = orbits([product(j, w), product(inverse(w), jp)])
    index = {i: t for t, block in enumerate(blocks) for i in block}
    assert len(blocks) == 1 + len(tree) == 1 + len(words) - g
    edges = {r: (index[word[0]], index[jp[word[0]]]) for r, word in enumerate(words, 1)}
    passed = 0
    for cols in combinations(edges, g):
        parent = list(range(len(blocks)))
        for i, (x, y) in edges.items():
            if i not in cols:
                parent = [parent[x] if z == parent[y] else z for z in parent]
        matrix = [[row.count(x) - row.count(-x) for x in cols] for row in rows]
        det = abs(determinant(matrix))
        assert det == int(len(set(parent)) == 1)
        if det:
            passed += 1
            pinned = [
                free_reduce(
                    [
                        (1 + cols.index(abs(x))) * (1 if x > 0 else -1)
                        for x in row
                        if abs(x) in cols
                    ]
                )
                for row in rows
            ]
            tietze_trivial(g, pinned)
    return passed


if __name__ == "__main__":
    assert check(double()) == 16
    assert check(PARALLEL) > 0
    assert check(splice(PARALLEL, PARALLEL, min(PARALLEL[3]), min(PARALLEL[3]))) > 0
    print(
        "All minors agree with complementary trees, including all 16 bases in the four-vertex example."
    )
