"""Exact circuit-nullity and component-degree checks for coloured forests.

This is a permutation/ribbon-surface verifier, not a native 3D meshing test.
Run the default suite with Python's standard library.  --max-tree-size 5
also checks all 315,000 doubled words on the 125 labelled five-vertex trees.
The arbitrary-multiplicity fixtures use a separate Cartesian word generator.
"""

import argparse
import itertools
import json
import random
import time


def binary_rank(rows):
    """Rank of binary rows represented by nonnegative integers."""
    pivots = {}
    for row in rows:
        while row:
            bit = row.bit_length() - 1
            if bit not in pivots:
                pivots[bit] = row
                break
            row ^= pivots[bit]
    return len(pivots)


def permutation_cycles(permutation):
    seen = set()
    answer = []
    for start in range(len(permutation)):
        if start in seen:
            continue
        cycle = []
        point = start
        while point not in seen:
            seen.add(point)
            cycle.append(point)
            point = permutation[point]
        answer.append(tuple(sorted(cycle)))
    return tuple(sorted(answer))


def forest_components(degree, edges):
    parent = list(range(degree))

    def root(vertex):
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    for left, right in edges:
        if not (0 <= left < degree and 0 <= right < degree):
            raise ValueError("edge endpoint outside the sheet set")
        a, b = root(left), root(right)
        if a == b:
            raise ValueError("the edge support must be a forest")
        parent[a] = b
    return degree - len(edges)


def check_probe(degree, edges, colours, word):
    """Check one actual permutation against its two independent ribbon codes.

    Edges form a forest on range(degree).  Equal-coloured edges must be
    disjoint.  Word letters with no edge of that colour act as the identity.
    Every letter is applied to the CURRENT image, in chronological order.
    No sheet-name quotient or geometric recovery assertion is made here.
    """
    if degree < 1 or len(colours) != len(edges):
        raise ValueError("positive degree and one colour per edge are required")
    forest_components(degree, edges)
    used_colours = [set() for _ in range(degree)]
    by_colour = {}
    for edge, ((left, right), colour) in enumerate(zip(edges, colours)):
        if colour in used_colours[left] or colour in used_colours[right]:
            raise ValueError("edge colours must be proper")
        used_colours[left].add(colour)
        used_colours[right].add(colour)
        by_colour.setdefault(colour, []).append(edge)

    permutation = list(range(degree))
    events = []
    positions = [[] for _ in edges]
    for colour in word:
        for edge in by_colour.get(colour, ()):
            left, right = edges[edge]
            permutation = [
                right if point == left else left if point == right else point
                for point in permutation
            ]
            positions[edge].append(len(events))
            events.append(edge)

    # First/k-th occurrence cycles give a basis of the doubled multigraph.
    basis = [
        (edge, times[0], later)
        for edge, times in enumerate(positions)
        for later in times[1:]
    ]
    rows = []
    for index, (edge, first, last) in enumerate(basis):
        row = 0
        for other, (second_edge, second_first, second_last) in enumerate(basis):
            if index == other:
                continue
            if edge == second_edge:
                intersects = True
            else:
                incident = bool(set(edges[edge]) & set(edges[second_edge]))
                alternates = (first < second_first < last) != (
                    first < second_last < last
                )
                intersects = incident and alternates
            if intersects:
                row |= 1 << other
        rows.append(row)
    rank = binary_rank(rows)
    assert rank % 2 == 0
    assert all(not (row >> i & 1) for i, row in enumerate(rows))
    assert all(
        (rows[i] >> j & 1) == (rows[j] >> i & 1)
        for i in range(len(rows))
        for j in range(len(rows))
    )

    support = [edge for edge, times in zip(edges, positions) if times]
    components = forest_components(degree, support)
    assert len(basis) == len(events) - degree + components
    actual_cycles = permutation_cycles(permutation)
    predicted = components + len(basis) - rank
    assert len(actual_cycles) == predicted, (edges, colours, word, rows)
    if all(len(times) in (0, 2) for times in positions):
        assert predicted == degree - rank

    # Independently trace boundary darts: cross the band, then advance on
    # its endpoint disk.  A last-to-first advance crosses that sheet's cut.
    fans = [[] for _ in range(degree)]
    dart_vertex = []
    for occurrence, edge in enumerate(events):
        for side, vertex in enumerate(edges[edge]):
            fans[vertex].append(2 * occurrence + side)
            dart_vertex.append(vertex)
    successor = {}
    wrap = set()
    boundary = []
    for vertex, fan in enumerate(fans):
        if not fan:
            boundary.append((vertex,))
            continue
        successor.update(zip(fan, fan[1:] + fan[:1]))
        wrap.add(fan[-1])
    seen = set()
    for start in successor:
        if start in seen:
            continue
        dart = start
        sheet_marks = []
        while dart not in seen:
            seen.add(dart)
            across = dart ^ 1
            if across in wrap:
                sheet_marks.append(dart_vertex[across])
            dart = successor[across]
        assert sheet_marks
        assert len(sheet_marks) == len(set(sheet_marks))
        boundary.append(tuple(sorted(sheet_marks)))
    assert tuple(sorted(boundary)) == actual_cycles
    return {
        "rank": rank,
        "basis_size": len(basis),
        "support_components": components,
        "cycle_degrees": sorted(map(len, actual_cycles)),
        "cycles": actual_cycles,
        "matrix_rows": rows,
    }


def labelled_trees(degree):
    if degree == 1:
        yield []
        return
    for code in itertools.product(range(degree), repeat=degree - 2):
        valences = [1] * degree
        for vertex in code:
            valences[vertex] += 1
        edges = []
        for vertex in code:
            leaf = next(i for i, valence in enumerate(valences) if valence == 1)
            edges.append((vertex, leaf))
            valences[vertex] -= 1
            valences[leaf] -= 1
        edges.append(tuple(i for i, valence in enumerate(valences) if valence == 1))
        yield edges


def doubled_words(alphabet_size):
    counts = [0] * alphabet_size
    word = []

    def visit():
        if len(word) == 2 * alphabet_size:
            yield tuple(word)
            return
        for colour in range(alphabet_size):
            if counts[colour] < 2:
                counts[colour] += 1
                word.append(colour)
                yield from visit()
                word.pop()
                counts[colour] -= 1

    yield from visit()


def degree_counterexample():
    edges = [(0, i) for i in range(1, 6)]
    colours = list(range(5))
    first = (0, 3, 2, 1, 0, 1, 4, 2, 4, 3)
    second = (2, 4, 1, 3, 0, 3, 1, 2, 0, 4)
    a = check_probe(6, edges, colours, first)
    b = check_probe(6, edges, colours, second)
    assert a["matrix_rows"] == b["matrix_rows"] == [14, 1, 17, 1, 4]
    assert a["cycle_degrees"] == [3, 3]
    assert b["cycle_degrees"] == [1, 5]
    return {"first_word": first, "second_word": second, "first": a, "second": b}


def run_suite(max_tree_size, random_cases):
    doubled = 0
    for degree in range(1, max_tree_size + 1):
        words = tuple(doubled_words(degree - 1))
        for edges in labelled_trees(degree):
            for word in words:
                check_probe(degree, edges, list(range(len(edges))), word)
                doubled += 1

    arbitrary = 0
    for degree in range(1, 5):
        for edges in labelled_trees(degree):
            colours = list(range(len(edges)))
            for length in range(7):
                for word in itertools.product(colours, repeat=length):
                    check_probe(degree, edges, colours, word)
                    arbitrary += 1

    rng = random.Random(61102)
    for _ in range(random_cases):
        degree = rng.randrange(2, 26)
        edges = [
            (vertex, rng.randrange(vertex))
            for vertex in range(1, degree)
            if rng.randrange(5)
        ]
        colours = []
        used = [set() for _ in range(degree)]
        for left, right in edges:
            eligible = [
                c
                for c in range(max(3, degree // 3))
                if c not in used[left] | used[right]
            ]
            colour = rng.choice(eligible) if eligible else max(colours, default=-1) + 1
            colours.append(colour)
            used[left].add(colour)
            used[right].add(colour)
        alphabet = sorted(set(colours))
        word = [c for c in alphabet for _ in range(rng.randrange(6))]
        rng.shuffle(word)
        check_probe(degree, edges, colours, word)

    invalid = (
        (3, [(0, 1), (1, 2), (2, 0)], [0, 1, 2], [0, 1, 2]),
        (3, [(0, 1), (1, 2)], [0, 0], [0]),
        (2, [(0, 2)], [0], [0]),
    )
    for args in invalid:
        try:
            check_probe(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid prerequisite was accepted")
    return {
        "status": "PASS",
        "exhaustive_doubled_instances": doubled,
        "exhaustive_arbitrary_multiplicity_instances": arbitrary,
        "random_proper_coloured_forest_instances": random_cases,
        "invalid_input_controls": len(invalid),
        "degree_counterexample": degree_counterexample(),
        "scope": "exact permutations and ribbon boundaries; no 3D mesh claim",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-tree-size", type=int, choices=range(1, 6), default=4)
    parser.add_argument("--random-cases", type=int, default=500)
    args = parser.parse_args()
    if args.random_cases < 0:
        parser.error("--random-cases must be nonnegative")
    start = time.monotonic()
    result = run_suite(args.max_tree_size, args.random_cases)
    result["seconds"] = round(time.monotonic() - start, 3)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
