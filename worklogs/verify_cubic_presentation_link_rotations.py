"""Find all-planar orientable literal rotations for a degree-at-most-three presentation."""

from collections import defaultdict
from itertools import combinations
from random import Random


def literal_graph(rows):
    """Darts 2*i and 2*i+1 are the positive and negative germs of occurrence i."""
    at = defaultdict(list)
    neighbour = []
    for row in rows:
        first = len(neighbour) // 2
        for i, letter in enumerate(row, first):
            if not isinstance(letter, int) or letter == 0:
                raise ValueError("use nonzero signed integer generators")
            at[abs(letter)].append(i)
            neighbour.extend((-1, -1))
        for j, letter in enumerate(row):
            following = (j + 1) % len(row)
            a = 2 * (first + j) + (letter > 0)
            b = 2 * (first + following) + (row[following] < 0)
            neighbour[a], neighbour[b] = b, a
    if any(len(occ) > 3 for occ in at.values()):
        raise ValueError("a generator occurs more than three times")
    return dict(at), neighbour


def vertex_rotations(occurrences, reversed_generators):
    vertices = []
    for label, occ in occurrences.items():
        positive = occ[::-1] if label in reversed_generators else occ
        vertices.extend(([2 * i for i in positive], [2 * i + 1 for i in reversed(positive)]))
    return vertices


def forest_data(vertices, neighbour):
    owner = {d: v for v, vertex in enumerate(vertices) for d in vertex}
    parent_dart = {}
    depth = {}
    forest = set()
    components = 0
    for root in range(len(vertices)):
        if root in depth:
            continue
        components += 1
        depth[root] = 0
        queue = [root]
        for a in queue:
            for d in vertices[a]:
                b = owner[neighbour[d]]
                if b not in depth:
                    parent_dart[b] = neighbour[d]
                    depth[b] = depth[a] + 1
                    forest.update((d, neighbour[d]))
                    queue.append(b)
    return owner, parent_dart, depth, forest, components


def rotations_are_planar(occurrences, neighbour, flipped):
    vertices = vertex_rotations(occurrences, flipped)
    _, _, _, _, components = forest_data(vertices, neighbour)
    rotation = {d: vertex[(i + 1) % len(vertex)]
                for vertex in vertices for i, d in enumerate(vertex)}
    unseen = set(range(len(neighbour)))
    faces = 0
    while unseen:
        faces += 1
        d = next(iter(unseen))
        while d in unseen:
            unseen.remove(d)
            d = rotation[neighbour[d]]
    return len(vertices) - len(neighbour) // 2 + faces == 2 * components


def rotation_equations(occurrences, neighbour):
    variables = [g for g, o in occurrences.items() if len(o) == 3]
    variable_bit = {g: 1 << (i + 1) for i, g in enumerate(variables)}
    vertices = vertex_rotations(occurrences, set())
    owner, parent, depth, forest, _ = forest_data(vertices, neighbour)
    rotation = {d: vertex[(i + 1) % len(vertex)]
                for vertex in vertices for i, d in enumerate(vertex)}
    cotree = [d for d, e in enumerate(neighbour) if d < e and d not in forest]
    basis = {a: i for i, d in enumerate(cotree) for a in (d, neighbour[d])}
    uses = defaultdict(set)
    for i, d in enumerate(cotree):
        uses[d].add(i)
        uses[neighbour[d]].add(i)
        a, b = owner[d], owner[neighbour[d]]
        while a != b:
            if depth[a] < depth[b]:
                a, b = b, a
            t = parent[a]
            uses[t].add(i)
            uses[neighbour[t]].add(i)
            a = owner[neighbour[t]]

    equations = defaultdict(int)
    unseen = set(basis)
    while unseen:
        d = next(iter(unseen))
        opened = {}
        position = 0
        while d in unseen:
            unseen.remove(d)
            chord = basis[d]
            if chord in opened:
                start = opened.pop(chord)
                for other, left in opened.items():
                    if left > start:
                        equations[tuple(sorted((chord, other)))] = 1
            else:
                opened[chord] = position
            position += 1
            d = rotation[d]
            while d in forest:
                d = rotation[neighbour[d]]

    for g in variables:
        for polarity in (0, 1):
            a, b = (uses[2 * j + polarity] for j in occurrences[g][:2])
            classes = (a - b, b - a, a & b)
            for first, second in combinations(classes, 2):
                for i in first:
                    for j in second:
                        equations[tuple(sorted((i, j)))] ^= variable_bit[g]
    return variables, equations.values()


def planar_presentation_rotations(rows):
    """Return the set of generators to reverse, or None when there is no realization."""
    occurrences, neighbour = literal_graph(rows)
    variables, equations = rotation_equations(occurrences, neighbour)
    pivots = {}
    for row in equations:
        while row > 1:
            pivot = row.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = row
                break
            row ^= pivots[pivot]
        if row == 1:
            return None
    solution = 1
    for pivot, row in sorted(pivots.items()):
        if (row & solution).bit_count() % 2:
            solution |= 1 << pivot
    flipped = {g for i, g in enumerate(variables, 1) if solution & (1 << i)}
    assert rotations_are_planar(occurrences, neighbour, flipped)
    return flipped


def check():
    rng = Random(61217)
    successes = failures = 0
    for generators in range(1, 7):
        for _ in range(60):
            letters = [rng.choice((-g, g)) for g in range(1, generators + 1)
                       for _ in range(rng.randint(1, 3))]
            rng.shuffle(letters)
            rows = [[]]
            for letter in letters:
                if rows[-1] and rng.randrange(4) == 0:
                    rows.append([])
                rows[-1].append(letter)
            at, mate = literal_graph(rows)
            cubic = [g for g, occ in at.items() if len(occ) == 3]
            brute = any(rotations_are_planar(at, mate, set(choice))
                        for size in range(len(cubic) + 1) for choice in combinations(cubic, size))
            got = planar_presentation_rotations(rows)
            assert (got is not None) == brute, rows
            successes += brute
            failures += not brute
    print(f"Checked {successes} positive and {failures} negative presentations by exhaustion.")


if __name__ == "__main__":
    check()
