"""Native ordered Ferrers charts from repeated writes on one old bank.

Uses the maintained occurrence model and the independently implemented
Regina tree slit. Assertions fail with a nonzero exit status.

Example from the repository root:
  PYTHONPATH=/tmp/tetra-regina-runtime:worklogs \
    /opt/homebrew/bin/python3.14 worklogs/verify_ordered_ferrers_link_charts.py

The default cases are small. --large also repeats the three larger
positive-width fixtures from the initial check; native isomorphism and
sphere recognition can take a few minutes there. This checks incidence
and physical edge-link orders, not a numerical census of all graphs.
"""

import argparse
import json
import random
from pathlib import Path

from measure_multipole_permutation_slits import Complex, EDGE
from verify_interleaved_two_hub_reset import occurrence_split
from verify_star_edge_link_words import edge_words


def old_bank_path(c, width):
    """The original A-bank faces over source edges 0--1--...--width."""
    roots = c.components()
    path = []
    for j in range(width):
        vertices = c.cells[j]  # Original (U,A,j,j+1) tetrahedron.
        u, a, b = (vertices.index(v) for v in (c.U, j, j + 1))
        one = roots[6*j + EDGE[tuple(sorted((u, a)))]]
        two = roots[6*j + EDGE[tuple(sorted((u, b)))]]
        path.append((one, two, (j, vertices.index(c.A))))
    assert path and all(path[i][1] == path[i+1][0]
                        for i in range(len(path)-1))
    return path


def unique_edge(words, one, two):
    matches = [(root, word) for root, word in words.items()
               if word['ends'] == {one, two}]
    assert len(matches) == 1, (one, two, len(matches))
    return matches[0]


def oriented_old_sector(word, a, v):
    """Start at old A and orient towards the untouched consecutive V."""
    seq = list(word['labels'])
    assert seq.count(a) == seq.count(v) == 1
    at = seq.index(a)
    if seq[(at + 1) % len(seq)] != v:
        seq.reverse()
        at = seq.index(a)
    assert seq[(at + 1) % len(seq)] == v
    return seq[at:] + seq[:at]


def check_case(q, widths):
    assert q >= 1 and all(isinstance(r, int) and 0 <= r <= q
                          for r in widths)
    # Sentinel 0, columns 1..q, and an unused closing site q+1.
    c = Complex(q + 2)
    initial_a, initial_v = c.link_table(c.A), c.link_table(c.V)
    rows, saved_row_links = [], {}
    for width in widths:
        physical_width = max(1, width)
        path = old_bank_path(c, physical_width)
        frames = c.frames(c.U, path)
        native = c.regina()
        occurrence_split(native, [], (0, c.cells[0].index(c.U)),
                         face_frames=frames)
        receipt = c.slit(c.U, path, 'ordered-ferrers-row')
        current = c.regina()
        assert current.isoSig() == native.isoSig()
        assert c.link_table(c.A) == initial_a
        assert c.link_table(c.V) == initial_v
        for old, table in saved_row_links.items():
            assert c.link_table(old) == table
        saved_row_links[receipt] = c.link_table(receipt)
        rows.append((receipt, width))

    _, words = edge_words(c)
    all_rows = {w for w, _ in rows}
    nonempty_rows = {w for w, r in rows if r > 0}
    atlas = c.atlas()[2]

    for receipt, width in rows:
        physical_width = max(1, width)
        incident = [word for word in words.values()
                    if receipt in word['ends']]
        assert len(incident) == physical_width + 2
        assert {next(iter(word['ends'] - {receipt}))
                for word in incident} == set(range(physical_width+1)) | {c.U}
        # The actual row-foot path has the requested increasing order.
        row_directions = [unique_edge(words, receipt, j)[0]
                          for j in range(physical_width+1)]
        for one, two in zip(row_directions, row_directions[1:]):
            assert sum(other == two for other, _ in atlas[receipt][one]) == 1
        for j in range(1, q+1):
            multiplicity = sum(word['ends'] == {receipt, j}
                               for word in words.values())
            assert multiplicity == int(j <= physical_width)
            # For an EMPTY row its extra mesh edge is not a graph port.
            designated = multiplicity if width else 0
            assert designated == int(j <= width)

    # Edge 0--1 is a physical chronological clock, including empty rows.
    _, clock = unique_edge(words, 0, 1)
    clock_word = oriented_old_sector(clock, c.A, c.V)
    assert [x for x in clock_word if x in all_rows] == [w for w, _ in rows]

    for j in range(1, q+1):
        column_direction, word = unique_edge(words, j-1, j)
        sequence = oriented_old_sector(word, c.A, c.V)
        got = [x for x in sequence if x in nonempty_rows]
        expected = [w for w, r in rows if r >= j]
        assert got == expected
        # These are actual spokes in lk(j), not equal true-name guesses.
        for receipt in expected:
            row_direction, _ = unique_edge(words, receipt, j)
            assert sum(other == row_direction
                       for other, _ in atlas[j][column_direction]) == 1

    incidence_count = sum(widths)
    empty_count = sum(r == 0 for r in widths)
    exact_tetrahedra = 4*(q+2) + 2*(incidence_count+empty_count)
    assert len(c.cells) == exact_tetrahedra
    final = c.regina()
    assert final.isValid() and final.isClosed() and final.isOrientable()
    assert final.countVertices() == q+6+len(widths)
    assert final.isSphere()
    return dict(columns=q, row_widths=list(widths), rows=len(widths),
                incidences=incidence_count, empty_rows=empty_count,
                tetrahedra=exact_tetrahedra, sphere=True,
                native_slit_comparisons=len(widths),
                column_order_checks=q, immutable_old_and_row_links=True,
                isosig=final.isoSig())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--large', action='store_true')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    fixtures = [
        (1, []),
        (1, [0, 1, 0, 1, 1]),
        (6, [1, 6, 2, 0, 5, 1, 4, 6, 3, 0, 2, 5]),
        (8, [8, 1, 7, 2, 6, 3, 5, 4, 0, 4, 5, 3, 6, 2]),
    ]
    if args.large:
        for q, count, seed in [(6, 16, 11), (12, 30, 12), (24, 50, 13)]:
            rng = random.Random(seed)
            fixtures.append((q, [rng.randrange(1, q+1) for _ in range(count)]))
    results = []
    for q, widths in fixtures:
        result = check_case(q, widths)
        results.append(result)
        print(f"PASS q={q} rows={len(widths)} E={sum(widths)} "
              f"empty={result['empty_rows']} tets={result['tetrahedra']}",
              flush=True)
    if args.output:
        args.output.write_text(json.dumps(dict(cases=results), indent=2) + '\n')
    print(f"PASS {len(results)} cases; physical orders and native spheres checked.")


if __name__ == '__main__':
    main()
