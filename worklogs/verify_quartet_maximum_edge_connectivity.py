"""Compute smallest quartet cuts independently by unit-capacity directed flow."""

from collections import deque
from itertools import permutations, product
from random import Random

from verify_complementary_positive_systems import below
from verify_four_phase_quartet_transfer import quartet
from verify_planar_edge_fold_gate_criterion import classes
from verify_tree_shore_positive_cycles import cycles


def backward(size):
    return tuple((i - 1) % size for i in range(size))


def directed_cut(rows):
    """Minimum balanced cut via flow from vertex zero to every other vertex."""
    size = len(rows[0])
    if size == 1:
        return len(rows)
    neighbors = [set() for _ in range(size)]
    capacities = [dict() for _ in range(size)]
    for row in rows:
        for i, j in enumerate(row):
            if i != j:
                neighbors[i].add(j)
                neighbors[j].add(i)
                capacities[i][j] = capacities[i].get(j, 0) + 1
    best = len(rows)
    for sink in range(1, size):
        residual = [row.copy() for row in capacities]
        value = 0
        while value < best:
            parent = {0: 0}
            queue = deque([0])
            while queue and sink not in parent:
                i = queue.popleft()
                for j in neighbors[i]:
                    if j not in parent and residual[i].get(j, 0):
                        parent[j] = i
                        queue.append(j)
            if sink not in parent:
                break
            j = sink
            while j:
                i = parent[j]
                residual[i][j] -= 1
                residual[j][i] = residual[j].get(i, 0) + 1
                j = i
            value += 1
        best = min(best, value)
    return best


def all_small_shores(rows):
    size = len(rows[0])
    cuts = set()
    for mask in range(1, (1 << size) - 1):
        if mask & 1:
            continue
        shore = frozenset(i for i in range(size) if mask & (1 << i))
        departing = sum(row[i] not in shore for row in rows for i in shore)
        if departing <= 3:
            cuts.add(shore)
    return cuts


def check(a, c, b, exhaustive):
    size = len(a)
    first_rows = (backward(size), a, b, c)
    assert directed_cut(first_rows) >= 2
    r, t, q = quartet(*first_rows)
    second_rows = (backward(4 * size), r, q, t)
    expected_shores = {frozenset((4*i+1, 4*i+2)) for i in range(size)
                       if b[i] == i == c[i]}
    assert directed_cut(second_rows) == (3 if expected_shores else 4)
    if exhaustive:
        assert all_small_shores(second_rows) == expected_shores
    r2, t2, q2 = quartet(*second_rows)
    third_rows = (backward(16 * size), r2, q2, t2)
    assert directed_cut(third_rows) == 4
    return bool(expected_shores)


def verify():
    rng = Random(8406)
    cases = exceptions = 0
    for size in range(1, 7):
        rows = list(permutations(range(size)))
        full = tuple((i + 1) % size for i in range(size))
        prefixes = [r for r in rows if below(full, r)]
        connected = [(a, c) for a, c in product(prefixes, repeat=2)
                     if len(set(classes(cycles(a) + cycles(c), size))) == 1]
        trials = product(connected, rows) if size <= 3 else (
            (rng.choice(connected), rng.choice(rows)) for _ in range(12))
        for (a, c), b in trials:
            exceptions += check(a, c, b, size <= 2)
            cases += 1
    assert 0 < exceptions < cases
    print(f"{cases} maximal-connectivity transfers, "
          f"including {exceptions} second stages with six-edge cuts.")


if __name__ == "__main__":
    verify()
