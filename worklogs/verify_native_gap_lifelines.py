"""Check the marked row and column rotations in one bare native gap archive."""

import regina

from b_only_header_normalization import BOnlyModel
from maintained_owner_routes import forward_write, path_to, port, root_paths
from radial_branch_transfer import peel
from spent_owner_far_merge import RayCarrier, tree_ids
from verify_external_cap_wrapper import promote


ORDER = (0, 9, 4, 14, 2, 6, 12, 16, 1, 3, 5, 7, 10, 13, 15, 17, 8, 11)


def gap_births(order):
    times = {key: stage for stage, key in enumerate(order)}
    result = []
    for stage, key in enumerate(order):
        before = order[:stage]
        low = max((value for value in before if value < key), default=-1)
        high = min((value for value in before if value > key), default=len(order))
        result.append(max(times.get(low, -1), times.get(high, -1)))
    return result


def build(order, parents):
    count = len(order)
    car = RayCarrier.initial(2 * count)
    model = BOnlyModel(count)
    faces = set()
    for stage, key in enumerate(order):
        future = order[stage + 1:]
        targets = [count + value for value in future]
        car, faces, length, chords, _ = forward_write(
            car, faces, stage, count + key, list(range(stage + 1, count)),
            targets, stage, depths=[], raw_aliases=True)
        assert not chords
        new_cells = list(car.tri.tetrahedra())[-length:]
        assert all(t.description().startswith(f'chord-stage|{stage}') for t in new_cells)
        for index, tet in enumerate(new_cells):
            tet.setDescription(f'gap-row|{stage}|{index}')

        model.write(key, depths=[])
        for header in reversed(model.last_births):
            if header.mass:
                for child in sorted(header.children, key=lambda node: node.lo):
                    ids = tree_ids(car, faces, model, stage + 1, future, count)
                    faces, _, _ = peel(
                        car, faces, stage + 1, targets, ids[header], count,
                        raw_aliases=True, child_radial=ids[child])
                    promote(header.parent, header, child)

        far_gap_rows = [i for i, y in enumerate(order)
                        if parents[i] < stage < i and key < y]
        if far_gap_rows:
            root = port(car, stage + 1)[0]
            _, tree = root_paths(car, faces, root)
            births = set()
            for i in far_gap_rows:
                endpoint = port(car, count + order[i])[0]
                t, _, a, b = path_to(tree, endpoint)[0][3]
                edge = car.tri.tetrahedron(t).edge(regina.Edge3.edgeNumber[a][b])
                births.add(edge.index())
            col, = births
            assert car.tri.edge(col).degree() == 2
            for occurrence in car.tri.edge(col).embeddings():
                occurrence.simplex().setDescription(
                    f'gap-column|{stage}|{occurrence.face()}')
    assert car.read_pairs() == {frozenset((i, count + y)) for i, y in enumerate(order)}
    assert all(component.isSphere() for component in car.tri.triangulateComponents())
    return car.tri


def check_rotations(tri, order, parents):
    columns = {}
    grid = {}
    for tet in tri.tetrahedra():
        tag = tet.description().split('|')
        if tag[0] == 'gap-column':
            edge = tet.edge(int(tag[2]))
            assert columns.setdefault(int(tag[1]), edge) == edge

    up = {}
    for j, edge in columns.items():
        entries = list(edge.embeddings())
        rows = []
        for occurrence in entries:
            tet = occurrence.simplex()
            tag = tet.description().split('|')
            if tag[0] == 'gap-row':
                i = int(tag[1])
                assert (i, j) not in grid and tet.edge(5) == edge
                grid[i, j] = tet
                rows.append(i)
            else:
                assert tag[0:2] == ['gap-column', str(j)]
                rows.append(None)
        start, = [i for i in range(len(rows)) if rows[i] is not None and rows[i-1] is None]
        linear = rows[start:] + rows[:start]
        assert linear[-2:] == [None, None]
        by_rank = sorted((i for i, y in enumerate(order)
                          if parents[i] < j < i and order[j] < y), key=order.__getitem__)
        assert linear[:-2] in (by_rank, list(reversed(by_rank)))
        for low, high in zip(by_rank, by_rank[1:]):
            source, target = grid[low, j], grid[high, j]
            face, = [f for f in (0, 1) if source.adjacentTetrahedron(f) == target]
            gluing = source.adjacentGluing(face)
            assert gluing[2] == 2 and gluing[3] == 3
            assert up.setdefault(low, face) == face
            target_up = 1 - gluing[face]
            assert up.setdefault(high, target_up) == target_up

    expected = {(i, j) for i, y in enumerate(order) for j in range(i)
                if parents[i] < j and order[j] < y}
    assert set(grid) == expected
    for i in range(len(order)):
        js = sorted(j for row, j in grid if row == i)
        for previous, following in zip(js, js[1:]):
            tet = grid[i, previous]
            assert tet.adjacentTetrahedron(2) == grid[i, following]
            assert tet.adjacentGluing(2) == regina.Perm4(0, 1, 3, 2)
    return grid, columns


def check_rectangle(grid, order, parents, block):
    first, last = block[0], block[-1]
    cuts = {-1, len(order)}
    for i, y in enumerate(order):
        if first <= parents[i] <= last or first <= i <= last:
            cuts.add(y)
    cuts = sorted(cuts)
    sizes = []
    for low, high in zip(cuts, cuts[1:]):
        rows = sorted((i for i, y in enumerate(order)
                       if parents[i] < first < last < i and low < y < high),
                      key=order.__getitem__)
        if not rows:
            continue
        cols = [j for j in block if order[j] < order[rows[0]]]
        if len(rows) < 2 or len(cols) < 2:
            continue
        wanted = {(i, j) for i in rows for j in cols}
        assert wanted <= grid.keys()
        cells = {grid[ij].index() for ij in wanted}
        assert len(cells) == len(wanted)
        # End-to-end and side-to-side face maps already checked in both
        # global orders. Confirm there are precisely the rectangle's facets
        # paired among the listed cells, including across adjacent rows.
        internal = sum(grid[ij].adjacentTetrahedron(f).index() in cells
                       for ij in wanted for f in range(4))
        assert internal == 2 * ((len(rows)-1)*len(cols) + len(rows)*(len(cols)-1))
        sizes.append((len(rows), len(cols)))
    return sizes


if __name__ == '__main__':
    parents = gap_births(ORDER)
    triangulation = build(ORDER, parents)
    grid, cols = check_rotations(triangulation, ORDER, parents)
    rectangles = check_rectangle(grid, ORDER, parents, range(8, 12))
    if not rectangles:
        rectangles = check_rectangle(grid, ORDER, parents, range(4, 8))
    assert (4, 4) in rectangles
    print(dict(writes=len(ORDER), sphere_cells=triangulation.size(), columns=len(cols),
               variable_sectors=len(grid), rectangles=rectangles))
