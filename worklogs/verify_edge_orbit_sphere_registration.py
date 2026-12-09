#!/usr/bin/env python3
"""Exact rank-one-gauge page joins and source recovery on one-vertex tables.

Run with Regina available; the local runtime is
PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python.
The input is a closed orientable one-vertex triangulation. No geometric
or sphere recognition result is assumed for the recovery algorithm.
"""

import argparse
from collections import Counter
from itertools import combinations, permutations, product
import json
from random import Random

try:
    from regina import engine as regina
except ImportError:
    import regina


def inverse(row):
    answer = [None] * len(row)
    for source, target in enumerate(row):
        answer[target] = source
    return tuple(answer)


def relative(left, right):
    back = inverse(left)
    return tuple(back[target] for target in right)


def cycles(row):
    unseen = set(range(len(row)))
    answer = []
    while unseen:
        start = min(unseen)
        orbit, point = [], start
        while point not in orbit:
            orbit.append(point)
            unseen.remove(point)
            point = row[point]
        assert point == start
        answer.append(tuple(orbit))
    return answer


def components(rows):
    unseen = set(range(len(rows[0])))
    answer = []
    while unseen:
        pending = [min(unseen)]
        found = set()
        while pending:
            point = pending.pop()
            if point not in found:
                found.add(point)
                pending.extend(row[point] for row in rows)
        unseen -= found
        answer.append(frozenset(found))
    return answer


def connected_planar(rows):
    returns = [relative(left, right) for left, right in combinations(rows, 2)]
    return (
        len(components(returns)) == 1
        and sum(len(cycles(row)) for row in returns) - len(rows[0]) == 2
    )


def chambers(rows):
    size = len(rows[0])
    table = [[None] * 4 for _ in range(2 * size)]
    for colour, row in enumerate(rows):
        for black, white in enumerate(row):
            table[black][colour] = size + white
            table[size + white][colour] = black
    return table


def triangulation(rows):
    table = chambers(rows)
    result = regina.Triangulation3()
    tetrahedra = [result.newTetrahedron() for _ in table]
    for tetrahedron, row in enumerate(table):
        for colour, neighbour in enumerate(row):
            if tetrahedron < neighbour:
                tetrahedra[tetrahedron].join(
                    colour, tetrahedra[neighbour], regina.Perm4()
                )
    return result


def flag_rows(source, seed):
    flags = [
        (tet, flag) for tet in range(source.size()) for flag in permutations(range(4))
    ]
    index = {flag: i for i, flag in enumerate(flags)}
    crossings = []
    for tet, flag in flags:
        neighbours = []
        for rank in range(3):
            other = list(flag)
            other[rank], other[rank + 1] = other[rank + 1], other[rank]
            neighbours.append(index[tet, tuple(other)])
        old = source.tetrahedron(tet)
        partner = old.adjacentTetrahedron(flag[3]).index()
        gluing = old.adjacentGluing(flag[3])
        neighbours.append(index[partner, tuple(gluing[v] for v in flag)])
        crossings.append(neighbours)
    shore = {0: 0}
    pending = [0]
    while pending:
        point = pending.pop()
        for neighbour in crossings[point]:
            if neighbour not in shore:
                shore[neighbour] = 1 - shore[point]
                pending.append(neighbour)
            assert shore[neighbour] != shore[point]
    black = [point for point in range(len(flags)) if shore[point] == 0]
    Random(seed).shuffle(black)
    white_names = {crossings[point][1]: i for i, point in enumerate(black)}
    # Output order: I=rank1, A=rank2, U=rank3, C=rank0.
    rows = tuple(
        tuple(white_names[crossings[point][rank]] for point in black)
        for rank in (1, 2, 3, 0)
    )
    site_flags = [flags[point] for point in black]
    paired_faces = {}
    mixed = relative(rows[2], rows[3])
    for pair in cycles(mixed):
        assert len(pair) == 2
        face_ids = {
            source.tetrahedron(site_flags[p][0]).triangle(site_flags[p][1][3]).index()
            for p in pair
        }
        assert len(face_ids) == 1
        paired_faces.setdefault(face_ids.pop(), []).append(pair)
    assert len(paired_faces) == 2 * source.size()
    assert all(len(pairs) == 3 for pairs in paired_faces.values())
    return rows, paired_faces


def dual_edges(source):
    answer = {}
    for tetrahedron in range(source.size()):
        old = source.tetrahedron(tetrahedron)
        for face in range(4):
            neighbour = old.adjacentTetrahedron(face).index()
            answer[old.triangle(face).index()] = (tetrahedron, neighbour)
    assert len(answer) == 2 * source.size()
    return answer


def is_tree(edge_ids, edges, vertices):
    parent = list(range(vertices))

    def root(v):
        while parent[v] != v:
            v = parent[v]
        return v

    for edge in edge_ids:
        a, b = map(root, edges[edge])
        if a == b:
            return False
        parent[a] = b
    return (
        len(edge_ids) == vertices - 1 and len({root(v) for v in range(vertices)}) == 1
    )


def cancel_pair(rows, black, white):
    return tuple(
        tuple(
            row[black] if target == white else target
            for site, target in enumerate(row)
            if site != black
        )
        for row in rows
    )


def join_tree(old, selected_pairs):
    rows = old
    for left, right in selected_pairs:
        identity, rotation, across, current = rows
        mixed = relative(across, current)
        assert mixed[left] == right and mixed[right] == left
        destination = across[left]
        banks = components((rotation, current))
        assert next(c for c in banks if left in c) != next(
            c for c in banks if destination in c
        )
        assert next(c for c in cycles(rotation) if left in c) != next(
            c for c in cycles(rotation) if destination in c
        )
        assert [c for c, row in enumerate(rows) if row[left] == destination] == [2]
        new_current = list(current)
        new_current[left], new_current[right] = new_current[right], new_current[left]
        following = rows[:3] + (tuple(new_current),)
        assert (
            following[3][left] == across[left] and following[3][right] == across[right]
        )
        assert cancel_pair(rows, left, destination) == cancel_pair(
            following, left, destination
        )
        assert len(components((rotation, following[3]))) == len(banks) - 1
        rows = following
    return rows


def restore_C(rows):
    """Only final rows are used: delete C=U and close the exposed 3-paths."""
    _, _, across, current = rows
    missing = {site for site in range(len(current)) if current[site] == across[site]}
    restored = [
        None if site in missing else target for site, target in enumerate(current)
    ]
    predecessors = {
        target: site for site, target in enumerate(restored) if target is not None
    }
    assert len(predecessors) == len(current) - len(missing)
    starts = set(range(len(current))) - predecessors.keys()
    recovered = set()
    for start in starts:
        path = [start]
        while restored[path[-1]] is not None:
            assert restored[path[-1]] not in path
            path.append(restored[path[-1]])
        assert len(path) == 3 and path[-1] in missing
        restored[path[-1]] = start
        recovered.add(path[-1])
    assert recovered == missing and all(len(c) == 3 for c in cycles(restored))
    return rows[:3] + (tuple(restored),), missing


def decode_original(restored_rows):
    # Restore the ordinary rank order 0,1,2,3 before reading local cells.
    table = chambers(
        (restored_rows[3], restored_rows[0], restored_rows[1], restored_rows[2])
    )

    def residues(colours):
        return components(
            tuple(tuple(row[colour] for row in table) for colour in colours)
        )

    cells = sorted(residues((0, 1, 2)), key=min)
    corners = residues((1, 2))
    facets = residues((0, 1))
    cell_of = {flag: index for index, cell in enumerate(cells) for flag in cell}
    corner_of = {}
    for cell in cells:
        local_corners = sorted(
            (corner for corner in corners if corner <= cell), key=min
        )
        assert len(cell) == 24 and len(local_corners) == 4
        for index, corner in enumerate(local_corners):
            corner_of.update((flag, index) for flag in corner)
    result = regina.Triangulation3()
    tetrahedra = [result.newTetrahedron() for _ in cells]
    facet_set = set(facets)
    for facet in facets:
        partner = frozenset(table[flag][3] for flag in facet)
        assert len(facet) == 6 and partner in facet_set
        left, right = cell_of[min(facet)], cell_of[min(partner)]
        rule = {corner_of[flag]: corner_of[table[flag][3]] for flag in facet}
        assert len(rule) == len(set(rule.values())) == 3
        assert all(rule[corner_of[flag]] == corner_of[table[flag][3]] for flag in facet)
        (missing,) = set(range(4)) - rule.keys()
        (opposite,) = set(range(4)) - set(rule.values())
        rule[missing] = opposite
        if (left, missing) < (right, opposite):
            tetrahedra[left].join(
                missing, tetrahedra[right], regina.Perm4(*(rule[v] for v in range(4)))
            )
    assert result.isClosed()
    return result


def verify_output(source, initial, selected_pairs, recognize=True):
    result = join_tree(initial, selected_pairs)
    assert result == join_tree(initial, list(reversed(selected_pairs)))
    assert connected_planar(result[:3])
    assert connected_planar((result[0], result[1], result[3]))
    n = source.size()
    assert Counter(map(len, cycles(result[3]))) == Counter({3: 2 * n + 2, 6: n - 1})
    assert Counter(map(len, cycles(relative(result[2], result[3])))) == Counter(
        {1: 2 * n - 2, 2: 5 * n + 1}
    )
    restored, missing = restore_C(result)
    assert restored == initial and len(missing) == 2 * n - 2
    decoded = decode_original(restored)
    assert decoded.isoSig() == source.isoSig()
    if recognize:
        native = triangulation(result)
        assert native.size() == 24 * n and native.isValid() and native.isClosed()
        assert native.homology() == source.homology()
        assert native.isSphere() == source.isSphere()
    return result


def sphere_fixtures(max_tetrahedra):
    result = [
        ("one_tetrahedron_sphere", regina.Example3.threeSphere()),
        ("bings_house_sphere", regina.Example3.bingsHouse()),
    ]
    current = regina.Example3.bingsHouse()
    while current.size() < max_tetrahedra:
        for face in range(current.countTriangles()):
            candidate = regina.Triangulation3(current)
            if candidate.pachner(candidate.triangle(face)):
                assert candidate.countVertices() == 1
                current = candidate
                result.append((f"pachner_sphere_{current.size()}", current))
                break
        else:
            raise AssertionError("Fixture has no legal 2-3 continuation")
    result.extend(
        [
            ("lens_5_2_negative", regina.Example3.lens(5, 2)),
            ("sphere_bundle_negative", regina.Example3.sphereBundle()),
        ]
    )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-tetrahedra", type=int, default=6)
    parser.add_argument("--samples", type=int, default=8)
    parser.add_argument("--seed", type=int, default=20261209)
    parser.add_argument("--report")
    args = parser.parse_args()
    rng = Random(args.seed)
    summary = []
    for case_index, (name, source) in enumerate(sphere_fixtures(args.max_tetrahedra)):
        assert (
            source.isClosed() and source.isOrientable() and source.countVertices() == 1
        )
        initial, by_face = flag_rows(source, args.seed + case_index)
        n = source.size()
        assert len(initial[0]) == 12 * n
        assert all(initial[0][i] == i for i in range(12 * n))
        assert all(len(c) == 2 for c in cycles(initial[2]))
        assert all(len(c) == 3 for c in cycles(initial[1]))
        assert all(len(c) == 3 for c in cycles(initial[3]))
        assert all(initial[2][i] != initial[3][i] for i in range(12 * n))
        assert connected_planar(initial[:3])
        assert len(components((initial[1], initial[3]))) == n
        edges = dual_edges(source)
        trees = [tree for tree in combinations(edges, n - 1) if is_tree(tree, edges, n)]
        assert trees
        outputs = set()
        runs = 0
        exhaustive = n <= 3
        selected_trees = (
            trees if exhaustive else [rng.choice(trees) for _ in range(args.samples)]
        )
        for tree in selected_trees:
            choices = (
                product(range(3), repeat=n - 1)
                if exhaustive
                else [tuple(rng.randrange(3) for _ in tree)]
            )
            for choices_at_faces in choices:
                pairs = [
                    by_face[face][choice]
                    for face, choice in zip(tree, choices_at_faces)
                ]
                rng.shuffle(pairs)
                output = verify_output(source, initial, pairs)
                outputs.add(output)
                runs += 1
        if exhaustive:
            assert runs == len(outputs) == 3 ** (n - 1) * len(trees)
        entry = {
            "case": name,
            "input_isosig": source.isoSig(),
            "input_tetrahedra": n,
            "sphere": source.isSphere(),
            "dual_trees": len(trees),
            "exhaustive_named_choices": exhaustive,
            "verified_outputs": runs,
            "distinct_named_outputs": len(outputs),
        }
        summary.append(entry)
        print(json.dumps(entry), flush=True)
    report = {
        "cases": summary,
        "total_verified_outputs": sum(x["verified_outputs"] for x in summary),
    }
    if args.report:
        with open(args.report, "w") as stream:
            json.dump(report, stream, indent=2)
            stream.write("\n")
    print(
        "All exact joins, path inverses, source isosigs and Regina checks passed.",
        report["total_verified_outputs"],
        "outputs",
    )


if __name__ == "__main__":
    main()
