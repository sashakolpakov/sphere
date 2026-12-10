"""Recover graph subgroup and peripheral words for the four proper sphere bases.

Run python3 -B worklogs/verify_proper_johansson_cover_bases.py.  The signed
integer i names the ith non-tree edge of the target graph (one-based).
Face representatives are supplied both locally and based at vertex zero.
The planar side uses rotations A^-1,B; A,B give the other vertex link.
"""

import json
from collections import defaultdict
from itertools import permutations, product

import verify_alternating_johansson_pairs as diagrams


def invert_word(word):
    return tuple(-letter for letter in reversed(word))


def reduce_word(word):
    out = []
    for letter in word:
        if letter and out and out[-1] == -letter:
            out.pop()
        elif letter:
            out.append(letter)
    return tuple(out)


def cycle_indices(rows):
    return {x: i for i, row in enumerate(rows) for x in row}


def components(first, second):
    seen, rows = set(), []
    for start in range(len(first)):
        if start in seen:
            continue
        row = [start]
        seen.add(start)
        for x in row:
            for y in (first[x], second[x]):
                if y not in seen:
                    seen.add(y)
                    row.append(y)
        rows.append(row)
    return rows


def spanning_tree(edges):
    adjacency = defaultdict(list)
    for i, (u, v) in enumerate(edges, 1):
        adjacency[u].append((v, i))
        adjacency[v].append((u, -i))
    paths, tree, queue = {0: ()}, set(), [0]
    for u in queue:
        for v, letter in adjacency[u]:
            if v not in paths:
                tree.add(abs(letter))
                paths[v] = paths[u] + (letter,)
                queue.append(v)
    assert len(paths) == len(adjacency)
    return paths, tree


def graph_words(a, b, theta):
    a_rows, b_rows, triples = map(diagrams.cycles, (a, b, theta))
    av, bv, labels = map(cycle_indices, (a_rows, b_rows, triples))
    a_blocks, b_blocks = components(a, theta), components(b, theta)
    left, right = map(cycle_indices, (a_blocks, b_blocks))
    source = [(av[x], len(a_rows) + bv[x]) for x in range(len(a))]
    target = [(left[row[0]], len(a_blocks) + right[row[0]]) for row in triples]
    _, target_tree = spanning_tree(target)
    chords = [i for i in range(1, len(target) + 1) if i not in target_tree]
    generators = {edge: i for i, edge in enumerate(chords, 1)}
    paths, source_tree = spanning_tree(source)

    def image(word):
        return reduce_word(
            (1 if i > 0 else -1) * generators.get(labels[abs(i) - 1] + 1, 0)
            for i in word
        )

    def face_words(rotation):
        result = []
        for orbit in diagrams.cycles(diagrams.compose(rotation, b)):
            walk = tuple(i for x in orbit for i in (x + 1, -(b[x] + 1)))
            path = paths[source[orbit[0]][0]]
            result.append(
                {"local": image(walk), "based": image(path + walk + invert_word(path))}
            )
        return result

    words = [
        image(paths[u] + (i,) + invert_word(paths[v]))
        for i, (u, v) in enumerate(source, 1)
        if i not in source_tree
    ]
    assert len(words) == 2 * len(chords) - 1
    return {
        "rank": len(chords),
        "subgroup_generators": words,
        "planar_faces": face_words(diagrams.inverse(a)),
        "opposite_faces": face_words(a),
    }


def full_image(rank, words):
    """Fold a bouquet of the input words on a rose with the given rank."""
    edges, vertices = [], 1
    for word in words:
        u = 0
        for i, letter in enumerate(word, 1):
            v = 0 if i == len(word) else vertices
            if v == vertices:
                vertices += 1
            edges.extend(((u, letter, v), (v, -letter, u)))
            u = v
    parent = list(range(vertices))

    def root(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    while True:
        end, changed = {}, False
        for u, letter, v in edges:
            key = root(u), letter
            if key in end:
                x, y = root(v), root(end[key])
                if x != y:
                    parent[x] = y
                    changed = True
            else:
                end[key] = v
        if not changed:
            break
    base = root(0)
    return all(
        (base, i) in end and root(end[base, i]) == base for i in range(1, rank + 1)
    )


def cyclic_class(word):
    reduced = diagrams.cyclic_reduce(word)
    if not reduced:
        return ()
    return min(
        row[i:] + row[:i]
        for row in (reduced, invert_word(reduced))
        for i in range(len(row))
    )


def verify_rank_two(record):
    c, u, other = record["subgroup_generators"]
    assert (c, u, other) == ((-1, 2, 1), (1, 2), (1, 1, 2, -1, -1))
    w = c + u
    assert cyclic_class(w) == cyclic_class(other + u)
    assert sorted(
        cyclic_class(face["local"]) for face in record["planar_faces"]
    ) == sorted([cyclic_class(c), cyclic_class(c), cyclic_class(w), cyclic_class(w)])
    # In the free basis X,U with Y=X^-1 U, setting CU=1 gives UXU=X^2.
    # Z=UX then satisfies Z^2=X^3; the inverse substitution is U=Z X^-1.
    # Check both inclusions of the relator's normal closure by cyclic reduction.
    in_x_u = {1: (1,), 2: (-1, 2)}
    rewritten = reduce_word(
        y
        for letter in w
        for y in (in_x_u[letter] if letter > 0 else invert_word(in_x_u[-letter]))
    )
    assert cyclic_class(rewritten) == cyclic_class((2, 1, 2, -1, -1))
    in_x_z = {1: (1,), 2: (2, -1)}
    torus_word = reduce_word(
        y
        for letter in rewritten
        for y in (in_x_z[letter] if letter > 0 else invert_word(in_x_z[-letter]))
    )
    assert cyclic_class(torus_word) == cyclic_class((2, 2, -1, -1, -1))
    # For each named full-cycle U, check the exact equations on all possible X.
    for degree in range(1, 8):
        full = tuple(range(1, degree)) + (0,)
        for x in permutations(range(degree)):
            compose, back = diagrams.compose, diagrams.inverse
            y = compose(back(x), full)
            c_image = compose(back(x), compose(y, x))
            d_image = compose(compose(x, x), compose(y, back(compose(x, x))))
            trefoil = compose(full, compose(x, full)) == compose(x, x)
            assert (c_image == back(full)) == trefoil == (d_image == back(full))


def evaluate_word(word, signed_images, identity):
    result = identity
    for letter in word:
        result = diagrams.compose(result, signed_images[letter])
    return result


def verify_cyclic_restrictions(records):
    """Exhaust arbitrary free-generator actions through four sheets."""
    counts = []
    for case, record in enumerate(records, 1):
        count = 0
        for degree in range(1, 5):
            identity = tuple(range(degree))
            tables = tuple(permutations(identity))
            compose = diagrams.compose
            inverses = {table: diagrams.inverse(table) for table in tables}
            regular_groups = set()
            for table in tables:
                if len(diagrams.cycles(table)) != 1:
                    continue
                powers, value = [], identity
                for _ in range(degree):
                    powers.append(value)
                    value = compose(table, value)
                regular_groups.add(frozenset(powers))
            for images in product(tables, repeat=record["rank"]):
                signed_images = {i: table for i, table in enumerate(images, 1)}
                signed_images.update(
                    {-i: inverses[table] for i, table in enumerate(images, 1)}
                )
                restriction = {
                    evaluate_word(word, signed_images, identity)
                    for word in record["subgroup_generators"]
                }
                if not any(restriction <= group for group in regular_groups):
                    continue
                orbit, seen = [0], {0}
                for x in orbit:
                    for table in restriction:
                        if table[x] not in seen:
                            orbit.append(table[x])
                            seen.add(table[x])
                if len(orbit) != degree:
                    continue
                defects = [
                    degree
                    - len(
                        diagrams.cycles(
                            evaluate_word(face["local"], signed_images, identity)
                        )
                    )
                    for face in record["planar_faces"]
                ]
                if sum(defects) != 2 * degree - 2:
                    continue
                count += 1
                if degree > 1:
                    assert sorted(x for x in defects if x) == [degree - 1] * 2
                cyclic_full = any(set(images) <= group for group in regular_groups)
                if case == 1:
                    x, y = images
                    u = compose(x, y)
                    trefoil = compose(u, compose(x, u)) == compose(x, x)
                    assert (y == identity and cyclic_full) or trefoil
                elif case == 3:
                    a, b, t = images
                    u = inverses[b]
                    trefoil = compose(u, compose(compose(t, t), u)) == t
                    assert cyclic_full or (a == identity and trefoil)
                else:
                    assert cyclic_full
        counts.append(count)
    return counts


def main():
    records = {}
    for a, b, theta in diagrams.typed_extensions(*diagrams.census12_matchings()):
        generators, triangle_words = diagrams.triangle_words(a, b, theta)
        if not diagrams.certify_trivial(generators, triangle_words)["certified_sphere"]:
            continue
        data = graph_words(a, b, theta)
        if full_image(data["rank"], data["subgroup_generators"]):
            continue
        diagram, orderings = diagrams.plane_map_code(a, b)
        key = diagram, diagrams.untyped_sister_code(a, b, theta, orderings)
        records.setdefault(key, {"A": a, "B": b, "theta": theta, **data})
    assert sorted(row["rank"] for row in records.values()) == [2, 3, 3, 3]
    verify_rank_two(next(row for row in records.values() if row["rank"] == 2))
    print(
        json.dumps(
            {
                "status": "PASS",
                "cyclic_planar_restrictions_through_degree_four": verify_cyclic_restrictions(
                    records.values()
                ),
                "proper_sphere_bases": list(records.values()),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
