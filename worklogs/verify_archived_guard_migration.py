"""Replay both sheets of a marked guard migration."""
import regina as R
from verify_doubled_alternating_chain import doubled, merge_path
from verify_doubled_fan_pair_merger import join_named, edge_inventory, labels_after_identifications

def insert_record(tri, rows, tip, pole, guard, y, z, x):
    forks = []
    for common, side in ((guard, z), (y, x)):
        bank = [(i, row.index(next((k for k in row if k not in (tip, pole, common))))) for i, row in enumerate(rows) if all((k in row for k in (tip, pole, common)))]
        assert len(bank) == 2
        bank.sort(key=lambda item: side not in rows[item[0]])
        tri.tetrahedron(bank[0][0]).unjoin(bank[0][1])
        forks.append(bank)
    m = tri.size()
    for _ in range(2):
        tri.newTetrahedron()
        rows.append([tip, pole, guard, y])
    for i in range(2):
        join_named(tri, rows, (m + i, 3), forks[0][i])
        join_named(tri, rows, (m + i, 2), forks[1][i])
    for v in (0, 1):
        join_named(tri, rows, (m, v), (m + 1, v))
    assert tri.isSphere()

def replace_guard_star(tri, rows, tip, guard, rim, disk_triangles, z, w):
    """Use separate local rim occurrences even when the true pole repeats.

    Restore each old boundary facet permutation, including a pairing
    between two boundary faces of this same star.
    """
    degree = len(rim)
    chosen = []
    old_local = {}
    for i, left in enumerate(rim):
        next_index = (i + 1) % degree
        right = rim[next_index]
        actual = [tip, guard, left, right]
        hits = [j for j, r in enumerate(rows) if set(r) == set(actual)]
        if len(hits) == 2:
            flank = z if i == 2 else w
            hits = [j for j in hits if flank in rows[tri.tetrahedron(j).adjacentTetrahedron(rows[j].index(rim[3])).index()]]
        assert len(hits) == 1, (i, hits)
        j = hits[0]
        chosen.append(j)
        old_local[j] = [[0, 1, 2 + i, 2 + next_index][actual.index(v)] for v in rows[j]]
    assert len(set(chosen)) == degree
    local = [[side, *[2 + x for x in tr]] for tr in disk_triangles for side in (0, 1)]
    result = R.Triangulation3()
    mapping = {}
    result_rows = []
    for i, row in enumerate(rows):
        if i not in old_local:
            mapping[i] = result.size()
            result.newTetrahedron()
            result_rows.append(row)
    start = result.size()
    for row in local:
        result.newTetrahedron()
        result_rows.append([[tip, guard, *rim][v] for v in row])
    faces = {}
    boundary = {}
    for j, row in enumerate(local, start):
        for f in range(4):
            key = tuple(sorted(row[:f] + row[f + 1:]))
            faces.setdefault(key, []).append((j, f))
    for key, occ in faces.items():
        if len(occ) == 2:
            (i, f), (j, g) = occ
            l1 = local[i - start]
            l2 = local[j - start]
            result.tetrahedron(i).join(f, result.tetrahedron(j), R.Perm4(*[g if k == f else l2.index(l1[k]) for k in range(4)]))
        else:
            assert len(occ) == 1
            boundary[key] = occ[0]

    def flank(i, f):
        if i not in old_local:
            return (mapping[i], f, list(range(4)))
        row = old_local[i]
        key = tuple(sorted(row[:f] + row[f + 1:]))
        if key not in boundary:
            return None
        j, g = boundary[key]
        newrow = local[j - start]
        return (j, g, [g if k == f else newrow.index(row[k]) for k in range(4)])
    for i in range(tri.size()):
        for f in range(4):
            source = flank(i, f)
            if source is None:
                continue
            j, g, old_to_new = source
            if result.tetrahedron(j).adjacentTetrahedron(g) is not None:
                continue
            perm = tri.tetrahedron(i).adjacentGluing(f)
            other_tet, other_face, other_to_new = flank(tri.tetrahedron(i).adjacentTetrahedron(f).index(), perm[f])
            p = [None] * 4
            for k in range(4):
                p[old_to_new[k]] = other_to_new[perm[k]]
            result.tetrahedron(j).join(g, result.tetrahedron(other_tet), R.Perm4(*p))
    assert result.isSphere()
    return (result, result_rows)

def flatten_degree_two(tri, rows, common, pole):
    edges = edge_inventory(tri, rows, common, pole)
    assert len(edges) == 1 and list(edges.values()) == [2], edges
    e = tri.edge(next(iter(edges)))
    remove = {v.simplex().index() for v in e.embeddings()}
    assert tri.move20(e)
    return [row for i, row in enumerate(rows) if i not in remove]

def check(widths):
    tri, rows, vertices, paths = doubled(widths)
    common = vertices['A']
    up = vertices['U+']
    um = vertices['U-']
    pole = vertices['p0']
    tri, rows, g = merge_path(tri, rows, common, [pole, vertices['p2']], [up, um], [paths[0], paths[2]])
    z, x = paths[0][-2:]
    y, w = paths[2][:2]
    guard = max((max(r) for r in rows)) - 1
    rear = guard + 1
    old_size = tri.size()
    insert_record(tri, rows, up, pole, guard, rear, z, x)
    tri, rows = replace_guard_star(tri, rows, um, guard, [common, z, pole, w], [(0, 1, 3), (1, 2, 3)], z, w)
    tri, rows = replace_guard_star(tri, rows, up, guard, [common, z, pole, rear, pole, w], [(0, 1, 5), (1, 2, 5), (2, 4, 5), (2, 3, 4)], z, w)
    rows = flatten_degree_two(tri, rows, guard, common)
    rows = flatten_degree_two(tri, rows, guard, z)
    assert tri.isSphere()
    _, actual_vertices = labels_after_identifications(tri, rows)
    assert len(set(actual_vertices.values())) == len(actual_vertices)
    from collections import Counter
    assert Counter((tuple(sorted(row)) for row in rows if guard in row)) == Counter([tuple(sorted([guard, pole, pole, w])), tuple(sorted([guard, pole, pole, rear]))])
    for i, j in ((guard, w), (guard, rear)):
        assert list(edge_inventory(tri, rows, i, j).values()) == [1]
    assert len(edge_inventory(tri, rows, z, w)) == 1
    for p in (common, pole):
        flanks = [(i, row.index(tip)) for i, row in enumerate(rows) for tip in (up, um) if set(row) == {p, tip, z, w}]
        assert len(flanks) == 2
        assert tri.tetrahedron(flanks[0][0]).adjacentTetrahedron(flanks[0][1]).index() == flanks[1][0]
        i, f = flanks[0]
        j, g = flanks[1]
        pairing = tri.tetrahedron(i).adjacentGluing(f)
        assert pairing[f] == g
        assert all(rows[i][k] == rows[j][pairing[k]] for k in range(4) if k != f)
    assert tri.size() == old_size
    return (old_size, sorted(edge_inventory(tri, rows, pole, up).values()), sorted(edge_inventory(tri, rows, pole, um).values()))
if __name__ == '__main__':
    for widths in ([3, 5, 4, 7, 6, 3, 5, 4], [8, 3, 26, 3, 7, 3, 9, 4]):
        print(check(widths))
