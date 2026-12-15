"""Print prescribed edges from singly used stations on a true two-pole register."""

from argparse import ArgumentParser
from itertools import product
from random import Random

from verify_folding_an_embedded_bigon import R, fold_bigon
from verify_printed_pair_on_private_radial_pages import true_edges
from verify_transferring_an_unsplit_vertex_on_a_loop import end_faces, rotation


def initial_register(targets, sources):
    size = 1 + targets + 3 * sources
    table = R.Triangulation3()
    cells = [[table.newTetrahedron() for _ in range(size)] for _ in range(2)]
    for j, row in enumerate(cells):
        for i, cell in enumerate(row):
            cell.join(0, cells[1-j][i], R.Perm4(0, 1))
            cell.join(2, row[(i+1) % size], R.Perm4(2, 3))
    names = {i: {cell.vertex(2).index()} for i, cell in enumerate(cells[0])}
    names['p'] = {cells[0][0].vertex(0).index()}
    names['q'] = {cells[0][0].vertex(1).index()}
    return fuse_through(table, names, 0)


def unique(names, key):
    value, = names[key]
    return value


def fuse_through(table, names, key):
    p, q, guard = [unique(names, k) for k in ('p', 'q', key)]
    first, second = true_edges(table, p, q)
    (face1, spokes1), = end_faces(first, guard)
    (face2, spokes2), = end_faces(second, guard)
    assert spokes1 == spokes2
    result = R.Triangulation3(table)
    fold_bigon(result, [face1, face2], p, q)
    descendants = {v.index(): set() for v in table.vertices()}
    for cell in table.tetrahedra():
        after = result.tetrahedron(cell.index())
        for j in range(4):
            descendants[cell.vertex(j).index()].add(after.vertex(j).index())
    updated = {key: set.union(*(descendants[v] for v in group)) for key, group in names.items()}
    return result, updated


def choose_cuts(word, names, target, left_guard):
    source = unique(names, left_guard+1)
    target = unique(names, target)
    for guard_key in (left_guard, left_guard+2):
        guard = unique(names, guard_key)
        copies = [i for i, value in enumerate(word) if value == guard]
        assert len(copies) == 2
        source_positions = [i for i, v in enumerate(word) if v == source]
        target_positions = [i for i, v in enumerate(word) if v == target]
        for i, j in product(source_positions, target_positions):
            if sum(min(i, j) < k < max(i, j) for k in copies) == 1:
                return i, j, guard_key
    raise AssertionError('No bracketing guard separated the source from the target')


def verify(targets, order):
    table, names = initial_register(targets, len(order))
    receipts = []
    start = table.size()
    for j, target in enumerate(order):
        assert 1 <= target <= targets
        left_guard = targets + 1 + 3*j
        rail, = true_edges(table, unique(names, 'p'), unique(names, 'q'))
        x, y, guard = choose_cuts(rotation(rail), names, target, left_guard)
        assert table.move02(rail, x, y)
        table, names = fuse_through(table, names, guard)
        receipts.append((left_guard+1, target))
        assert all(true_edges(table, unique(names, i), unique(names, k)) for i, k in receipts)
        assert all(true_edges(table, unique(names, i), unique(names, i+1)) for i in range(1, targets))
        assert table.size() == start + 10*len(receipts)
    assert table.isSphere()
    return table.size()


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('stations', type=int, default=8, nargs='?')
    args = parser.parse_args()
    if args.stations < 2:
        parser.error('at least two stations are required')
    order = Random(72).sample(range(1, args.stations+1), args.stations)
    print(f'{len(order)} receipts remain genuine edges in an S3 with {verify(len(order), order)} tetrahedra')
