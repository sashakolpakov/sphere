"""Native circular-interval link charts on the permanent old A bank.

Run with Regina on the Python import path:
    python3 -B worklogs/verify_circular_interval_link_charts.py

Each row is (first, length). Empty and full rows have canonical physical
paths. The tests compare every write with the independent Regina slit,
check both actual foot orders, and recognize every final sphere.
"""

import argparse
from itertools import product
import random

from measure_multipole_permutation_slits import Complex, EDGE
from verify_interleaved_two_hub_reset import occurrence_split
from verify_ordered_ferrers_link_charts import unique_edge, oriented_old_sector
from verify_star_edge_link_words import edge_words


def interval_path(q, first, length):
    assert q >= 1 and 1 <= first <= q and 0 <= length <= q
    if length == 0:
        return [q + 1, 0], []
    if length == q:
        return list(range(q + 1)), list(range(1, q + 1))
    designated = [1 + (first - 1 + j) % q for j in range(length)]
    path = [first - 1]
    while path[-1] != designated[-1]:
        path.append((path[-1] + 1) % (q + 2))
    assert len(path) == len(set(path))
    assert [j for j in path[1:] if 1 <= j <= q] == designated
    assert len(path) - 1 == length + 2 * (designated[-1] < first)
    return path, designated


def old_bank_path(c, vertices):
    roots = c.components()
    path = []
    for one, two in zip(vertices, vertices[1:]):
        assert two == (one + 1) % c.sites
        cell = c.cells[one]
        u, a, b = (cell.index(v) for v in (c.U, one, two))
        x = roots[6 * one + EDGE[tuple(sorted((u, a)))]]
        y = roots[6 * one + EDGE[tuple(sorted((u, b)))]]
        path.append((x, y, (one, cell.index(c.A))))
    assert path and all(path[i][1] == path[i + 1][0]
                        for i in range(len(path) - 1))
    return path


def check_case(q, specs, native=True):
    c = Complex(q + 2)
    old_a, old_v = c.link_table(c.A), c.link_table(c.V)
    rows, old_rows = [], {}
    for first, length in specs:
        vertices, designated = interval_path(q, first, length)
        path = old_bank_path(c, vertices)
        if native:
            reference = c.regina()
            occurrence_split(reference, [], (0, c.cells[0].index(c.U)),
                             face_frames=c.frames(c.U, path))
        receipt = c.slit(c.U, path, 'circular-interval-row')
        if native:
            assert c.regina().isoSig() == reference.isoSig()
        assert c.link_table(c.A) == old_a
        assert c.link_table(c.V) == old_v
        for w, table in old_rows.items():
            assert c.link_table(w) == table
        old_rows[receipt] = c.link_table(receipt)
        rows.append((receipt, vertices, designated))

    _, words = edge_words(c)
    atlas = c.atlas()[2]
    row_names = {w for w, _, _ in rows}
    for receipt, vertices, designated in rows:
        incident = [word for word in words.values()
                    if receipt in word['ends']]
        assert len(incident) == len(vertices) + 1
        assert {next(iter(word['ends'] - {receipt}))
                for word in incident} == set(vertices) | {c.U}
        directions = [unique_edge(words, receipt, j)[0] for j in vertices]
        for one, two in zip(directions, directions[1:]):
            assert sum(other == two for other, _ in atlas[receipt][one]) == 1
        assert [j for j in vertices[1:] if j in designated] == designated
        extra = (set(vertices) & set(range(1, q + 1))) - set(designated)
        assert len(extra) <= 1
        for j in designated:
            _, edge = unique_edge(words, receipt, j)
            assert len(edge['cells']) <= 4

    for j in range(1, q + 1):
        column_direction, word = unique_edge(words, j - 1, j)
        sequence = oriented_old_sector(word, c.A, c.V)
        expected = [w for w, _, designated in rows if j in designated]
        assert [x for x in sequence if x in row_names] == expected
        for receipt in expected:
            direction, _ = unique_edge(words, receipt, j)
            assert sum(other == direction
                       for other, _ in atlas[j][column_direction]) == 1

    e = sum(length for _, length in specs)
    z = sum(length == 0 for _, length in specs)
    wrap = sum(0 < length < q and first + length - 1 > q
               for first, length in specs)
    exact = 4 * (q + 2) + 2 * (e + 2 * wrap + z)
    assert len(c.cells) == exact
    result = c.regina()
    assert result.isValid() and result.isClosed() and result.isOrientable()
    assert result.countVertices() == q + 6 + len(specs)
    assert result.isSphere()
    return exact, len(specs), e, wrap, z


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--large', action='store_true')
    args = parser.parse_args()
    cases = [(1, []), (1, [(1, 0), (1, 1), (1, 0), (1, 1)])]
    for q in range(2, 7):
        options = [(1, 0), (1, q)] + [
            (a, length) for a in range(1, q + 1) for length in range(1, q)]
        cases.extend((q, [option]) for option in options)
        shuffled = options[:]
        random.Random(20261210 + q).shuffle(shuffled)
        cases.append((q, shuffled + [(q, 2), (1, q), (1, 0)]))
    # All two-row histories at q=2 include both singleton endpoints,
    # full/empty rows, repeated uses and both writing orders.
    cases.extend((2, list(pair)) for pair in product(
        [(1, 0), (1, 2), (1, 1), (2, 1)], repeat=2))
    if args.large:
        for q in (8, 12):
            rng = random.Random(q)
            cases.append((q, [(rng.randrange(1, q + 1),
                               rng.randrange(q + 1)) for _ in range(30)]))
    comparisons = 0
    largest = 0
    for q, specs in cases:
        n, count, e, wrap, z = check_case(q, specs)
        comparisons += count
        largest = max(largest, n)
        if count > 2:
            print(f'PASS q={q} rows={count} E={e} wrap={wrap} empty={z} N={n}',
                  flush=True)
    print(f'PASS {len(cases)} cases, {comparisons} native slit comparisons, '
          f'{len(cases)} recognized spheres, largest N={largest}.')


if __name__ == '__main__':
    main()
