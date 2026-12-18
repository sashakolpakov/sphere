"""Check switch rank loss and the triangle-surface count at an involutive endpoint."""

from itertools import combinations
from random import Random

from verify_folded_comparison_returns import Components
from verify_positive_tree_branch_extension import cycles
from verify_universal_involutive_comparison import first_betti_mod_two


def orbits(rows):
    n = len(rows[0])
    union = Components(n)
    for row in rows:
        for i, j in enumerate(row):
            union.join(i, j)
    return [union.root(i) for i in range(n)]


def betti(rows):
    connected_parts = len(set(orbits(rows)))
    four = [list(range(len(rows[0]))), *rows]
    return first_betti_mod_two(four) + connected_parts - 1


def check(rows):
    n = len(rows[0])
    distance = sum((len(part)-1)//2 for row in rows for part in cycles(row))
    start = previous = betti(rows)
    exchanges = 0
    for row in rows:
        for part in cycles(row):
            for j in range(1, len(part)-1, 2):
                i, k = part[j], part[-1]
                row[i], row[k] = row[k], row[i]
                after = betti(rows)
                assert abs(after - previous) <= 4
                previous = after
                exchanges += 1
    assert all(row[k] == i for row in rows for i, k in enumerate(row))
    assert distance == exchanges and previous <= start + 4*distance
    comp = orbits(rows)
    fixed_components = {comp[i] for row in rows for i, k in enumerate(row) if i == k}
    vertices = sum(len(set(orbits(pair))) for pair in combinations(rows, 2))
    edges = sum(len(cycles(row)) for row in rows)
    all_components = set(comp)
    chi = vertices - edges + n
    assert previous == len(all_components) + len(all_components-fixed_components) - chi


def main():
    rng = Random(934)
    for n in (1, 4, 9, 18, 31):
        for _ in range(40):
            check([rng.sample(range(n), n) for _ in range(3)])
    print("Verified switch losses and surface ranks on 200 three-permutation inputs.")


if __name__ == "__main__":
    main()
