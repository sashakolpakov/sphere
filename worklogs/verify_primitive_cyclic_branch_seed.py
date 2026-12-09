#!/usr/bin/env python3
"""Verify one four-edge unknot and its primitive spherical double cover.

The fixed base has twenty tetrahedra.  Integer dual-edge voltages define its
cyclic branched covers in every degree.  The double-cover cut check is exact,
using all black shore subsets up to complementation, not a randomized test.

Run with Regina available, for example:
PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python \
    worklogs/verify_primitive_cyclic_branch_seed.py --output-dir /tmp/branch-seed
"""

from __future__ import annotations

import argparse
from itertools import combinations
import json
from pathlib import Path

try:
    from regina import engine as regina
except ImportError:
    import regina


BASE_ROWS = (
    (0, 1, 2, 3, 4, 5, 6, 7, 8, 9),
    (6, 8, 4, 7, 2, 9, 0, 3, 1, 5),
    (3, 5, 0, 9, 1, 7, 4, 6, 2, 8),
    (9, 3, 8, 5, 7, 1, 6, 4, 2, 0),
)

INTEGER_VOLTAGES = (
    (0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
    (-1, 0, 0, 1, 0, -1, 0, -1, 0, 1),
    (-1, 1, 1, -1, 0, 1, -1, -1, 0, 1),
    (-1, -1, 1, 1, 1, 0, -1, -1, -1, 1),
)

# Each key names the dual palette and the black slots of its circuit.
# A circuit uses first-colour edges forward and second-colour edges backward.
BRANCH_CURVATURES = {
    ((0, 1), (0, 6)): 1,
    ((0, 3), (6,)): 1,
    ((1, 2), (1, 9)): -1,
    ((2, 3), (8,)): 1,
}

EXPECTED_ISOSIGS = {
    1: "uLvwPvALALPQPQcbehfkjnolrrqqrssttstqaaaaaaaaaaaaaaaaaaaaa",
    2: (
        "OvvLzLvvAwALPPwvAwPMQQQAwQQkfgjpropqxvqwrzDFBICDFJCJCEBKHHKBLMLNMNMNL"
        "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
    ),
}


def inverse(permutation):
    result = [0] * len(permutation)
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)


def relative(first, second):
    backward = inverse(first)
    return tuple(backward[target] for target in second)


def cycles(permutation):
    unseen = set(range(len(permutation)))
    result = []
    while unseen:
        point = min(unseen)
        circuit = []
        while point in unseen:
            unseen.remove(point)
            circuit.append(point)
            point = permutation[point]
        assert point == circuit[0]
        result.append(tuple(circuit))
    return result


def orbit_count(permutations):
    unseen = set(range(len(permutations[0])))
    count = 0
    while unseen:
        pending = [min(unseen)]
        reached = set()
        while pending:
            point = pending.pop()
            if point in reached:
                continue
            reached.add(point)
            pending.extend(permutation[point] for permutation in permutations)
        unseen.difference_update(reached)
        count += 1
    return count


def residue_certificate(rows):
    result = []
    for colours in combinations(range(4), 3):
        returns = [
            relative(rows[first], rows[second])
            for first, second in combinations(colours, 2)
        ]
        components = orbit_count(returns)
        euler_characteristic = sum(len(cycles(row)) for row in returns) - len(rows[0])
        assert components == 1
        assert euler_characteristic == 2
        result.append(
            {
                "colours": colours,
                "components": components,
                "euler_characteristic": euler_characteristic,
            }
        )
    return result


def face_curvature_certificate():
    result = []
    encountered_branch = set()
    primal_branch_edges = []
    for first, second in combinations(range(4), 2):
        for circuit in cycles(relative(BASE_ROWS[second], BASE_ROWS[first])):
            key = ((first, second), circuit)
            curvature = sum(
                INTEGER_VOLTAGES[first][point] - INTEGER_VOLTAGES[second][point]
                for point in circuit
            )
            assert curvature == BRANCH_CURVATURES.get(key, 0)
            primal_colours = tuple(
                colour for colour in range(4) if colour not in (first, second)
            )
            if key in BRANCH_CURVATURES:
                encountered_branch.add(key)
                primal_branch_edges.append(primal_colours)
            if len(circuit) == 1:
                assert key in BRANCH_CURVATURES
            result.append(
                {
                    "palette": (first, second),
                    "black_circuit": circuit,
                    "primal_vertex_colours": primal_colours,
                    "curvature": curvature,
                }
            )
    assert encountered_branch == set(BRANCH_CURVATURES)
    assert set(primal_branch_edges) == {(0, 1), (1, 2), (2, 3), (0, 3)}
    assert len(result) == 24
    return result


def cyclic_lift(degree):
    assert degree >= 1
    rows = tuple(
        tuple(
            degree * row[point] + (sheet + INTEGER_VOLTAGES[colour][point]) % degree
            for point in range(len(row))
            for sheet in range(degree)
        )
        for colour, row in enumerate(BASE_ROWS)
    )
    expected = list(range(10 * degree))
    assert all(sorted(row) == expected for row in rows)
    return rows


def native_triangulation(rows):
    size = len(rows[0])
    triangulation = regina.Triangulation3()
    tetrahedra = [triangulation.newTetrahedron() for _ in range(2 * size)]
    for colour, row in enumerate(rows):
        for black, white in enumerate(row):
            tetrahedra[black].join(colour, tetrahedra[size + white], regina.Perm4())
    return triangulation


def inverse_word(word):
    return [-letter for letter in reversed(word)]


def cyclic_reduce(word):
    reduced = []
    for letter in word:
        if reduced and reduced[-1] == -letter:
            reduced.pop()
        else:
            reduced.append(letter)
    while len(reduced) >= 2 and reduced[0] == -reduced[-1]:
        reduced = reduced[1:-1]
    return reduced


def elementary_tietze_certificate(rows):
    """Eliminate generators by relations in which they occur exactly once.

    The unchanged three-colour anchor is a connected sphere.  Its contraction
    gives the positive presentation with one generator per moving-colour edge
    and one relator per circuit of a^{-1}D for each anchor colour a.
    """
    relations = [
        [point + 1 for point in circuit]
        for anchor_row in rows[:3]
        for circuit in cycles(relative(anchor_row, rows[3]))
    ]
    original_relations = [word[:] for word in relations]
    remaining_generators = set(range(1, len(rows[0]) + 1))
    trace = []
    while relations:
        choices = [
            (len(word), relation_index, abs(letter), position)
            for relation_index, word in enumerate(relations)
            for position, letter in enumerate(word)
            if sum(abs(other) == abs(letter) for other in word) == 1
        ]
        assert choices, (remaining_generators, relations)
        _, relation_index, generator, position = min(choices)
        relation = relations.pop(relation_index)
        rest = relation[position + 1 :] + relation[:position]
        replacement = inverse_word(rest) if relation[position] > 0 else rest
        assert all(abs(letter) != generator for letter in replacement)
        trace.append(
            {
                "generator": generator,
                "relation": relation,
                "replacement": replacement,
            }
        )
        remaining_generators.remove(generator)
        updated = []
        for word in relations:
            substituted = []
            for letter in word:
                if letter == generator:
                    substituted.extend(replacement)
                elif letter == -generator:
                    substituted.extend(inverse_word(replacement))
                else:
                    substituted.append(letter)
            reduced = cyclic_reduce(substituted)
            if reduced:
                updated.append(reduced)
        relations = updated
    assert not remaining_generators
    return {"initial_relations": original_relations, "eliminations": trace}


def exact_primitive_cut_certificate(rows):
    """Check the exact minimized shore formula, using Gray-code updates."""
    size = len(rows[0])
    assert all(len({row[point] for row in rows}) == 4 for point in range(size))
    # Complementation permits fixing the last black chamber outside the shore.
    white_multiplicities = [0] * size
    previous_mask = 0
    black_count = 0
    minimized_boundary = 0
    minimum = 4 * size
    witness = None
    checked = 0
    for index in range(1, 1 << (size - 1)):
        mask = index ^ (index >> 1)
        changed = mask ^ previous_mask
        point = changed.bit_length() - 1
        increment = 1 if mask & changed else -1
        black_count += increment
        for row in rows:
            white = row[point]
            old = white_multiplicities[white]
            new = old + increment
            minimized_boundary += min(new, 4 - new) - min(old, 4 - old)
            white_multiplicities[white] = new
        previous_mask = mask
        if not 2 <= black_count <= size - 2:
            continue
        checked += 1
        if minimized_boundary < minimum:
            minimum = minimized_boundary
            witness = [point for point in range(size) if mask >> point & 1]
        assert minimized_boundary >= 6, (mask, minimized_boundary)
    assert checked == (1 << (size - 1)) - size - 1
    return {
        "checked_black_shores_up_to_complement": checked,
        "minimum_minimized_boundary": minimum,
        "minimum_witness_black_shore": witness,
        "simple": True,
        "no_nontrivial_two_or_four_edge_cut": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("/tmp/branch-seed"))
    parser.add_argument("--degrees", type=int, nargs="+", default=[1, 2])
    arguments = parser.parse_args()
    degrees = sorted(set(arguments.degrees) | {1, 2})
    assert min(degrees) >= 1
    arguments.output_dir.mkdir(parents=True, exist_ok=True)
    report_path = arguments.output_dir / "primitive-cyclic-branch-seed.json"
    report = {
        "base_rows": BASE_ROWS,
        "integer_voltages": INTEGER_VOLTAGES,
        "face_curvatures": face_curvature_certificate(),
        "covers": [],
    }
    for degree in degrees:
        rows = cyclic_lift(degree)
        residues = residue_certificate(rows)
        tietze_certificate = elementary_tietze_certificate(rows)
        triangulation = native_triangulation(rows)
        assert triangulation.isValid()
        assert triangulation.isClosed()
        assert triangulation.isOrientable()
        assert triangulation.countVertices() == 4
        presentation = triangulation.fundamentalGroup()
        presentation.simplify()
        assert presentation.countGenerators() == 0
        assert presentation.countRelations() == 0
        assert triangulation.isSphere()
        isosig = triangulation.isoSig()
        if degree in EXPECTED_ISOSIGS:
            assert isosig == EXPECTED_ISOSIGS[degree]
        cover_report = {
            "degree": degree,
            "tetrahedra": triangulation.size(),
            "rows": rows,
            "residues": residues,
            "elementary_tietze_certificate": tietze_certificate,
            "simplified_group_generators": 0,
            "sphere": True,
            "isosig": isosig,
        }
        if degree == 2:
            cover_report["cut_certificate"] = exact_primitive_cut_certificate(rows)
        report["covers"].append(cover_report)
        print(
            f"degree {degree}: {triangulation.size()} tetrahedra; "
            "contracted S3; simplified group has zero generators",
            flush=True,
        )
    report_path.write_text(json.dumps(report, indent=2) + "\n")
    print(f"Exact certificate written to {report_path}", flush=True)


if __name__ == "__main__":
    main()
