"""Compare simultaneous boundary order tests with sphere recognition."""
from collections import Counter
from itertools import combinations, permutations, product

from verify_clock_cycle_substitution import cycles
from verify_cut_ranks_of_sphere_restrictions import native_sphere, orbit_labels
from verify_refined_return_face_access import Components
from verify_symmetry_index_of_one_variable_cycle import boundary, freeze, ordered_rows
from verify_three_partition_sphere_fibres import planar_pair


def graph_count(edges):
    nodes = Components({x for edge in edges for x in edge})
    for a, b in edges:
        nodes.join(a, b)
    return len({nodes.find(x) for x in nodes.parent})


def check(exterior, parts, stats):
    a, opened, c = exterior
    sites = tuple(x for part in parts for x in part)
    index = {x: i for i, x in enumerate(sites)}
    pair = tuple(boundary(row, opened, sites) for row in (a, c))
    b = len(set(orbit_labels(pair)))
    labels = [orbit_labels((row, opened)) for row in (a, c)]
    l = graph_count([((0, labels[0][x]), (1, labels[1][x])) for x in sites])
    old = len(set(orbit_labels(exterior)))
    targets = []
    for side in labels:
        vertices = Components({side[x] for x in sites})
        for part in parts:
            for x in part:
                vertices.join(side[x], side[part[0]])
        targets.append([vertices.find(side[part[0]]) for part in parts])
    target = graph_count([((0, left), (1, right)) for left, right in zip(*targets)])
    assert l == old + target - 1
    assert 0 <= b - old <= 3 * (len(parts) - 1)
    choices = [tuple((part[0], *tail) for tail in permutations(part[1:])) for part in parts]
    outcomes = []
    for words in product(*choices):
        completed = exterior
        for word in words:
            completed = ordered_rows(completed, word)
        rho = tuple(index[completed[1][x]] for x in sites)
        predicted = all(planar_pair(row, rho) for row in pair)
        assert predicted == native_sphere(completed)
        outcomes.append(predicted)
    assert any(outcomes)
    stats['data'] += 1
    stats['orders'] += len(outcomes)
    stats['nonspheres'] += outcomes.count(False)
    stats['boundary surplus'] += b > old


def small(n):
    data = set()
    for rows in product(permutations(range(n)), repeat=3):
        if not native_sphere(rows):
            continue
        parts = tuple(sorted(tuple(sorted(part)) for part in cycles(rows[1])))
        for count in range(2, len(parts) + 1):
            for chosen in combinations(parts, count):
                data.add((freeze(rows, tuple(x for part in chosen for x in part)), chosen))
    stats = Counter()
    for exterior, chosen in data:
        check(exterior, chosen, stats)
    print(n, dict(stats), flush=True)


def six_sheet_pairings():
    n = 6
    involutions = [row for row in permutations(range(n)) if all(row[row[i]] == i for i in range(n))]
    parts = ((0, 1, 2), (3, 4, 5))
    base = (1, 2, 0, 4, 5, 3)
    stats = Counter()
    for a, c in product(involutions, repeat=2):
        if native_sphere((a, base, c)):
            check((a, tuple(range(n)), c), parts, stats)
    print("two three-sheet parts", dict(stats), flush=True)


if __name__ == "__main__":
    for degree in (2, 3, 4):
        small(degree)
    six_sheet_pairings()
