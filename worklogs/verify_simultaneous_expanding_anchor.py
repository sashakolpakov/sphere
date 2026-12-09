"""Check shared flag contraction, root marking and recovery from the uncoloured padding."""
from collections import deque
from itertools import combinations, permutations
from random import Random

import regina

FLAGS = tuple(permutations(range(4)))
INDEX = {p: i for i, p in enumerate(FLAGS)}


def adjacent_flags(p):
    for i in range(3):
        other = list(p)
        other[i], other[i+1] = other[i+1], other[i]
        yield tuple(other)


def reaches_all(vertices, neighbours):
    vertices = set(vertices)
    seen = {min(vertices)}
    stack = list(seen)
    while stack:
        for other in neighbours(stack.pop()):
            if other in vertices and other not in seen:
                seen.add(other)
                stack.append(other)
    return vertices == seen


def regina_table(rows):
    tri = regina.Triangulation3()
    cells = [tri.newTetrahedron() for _ in rows]
    for i, row in enumerate(rows):
        for c, j in enumerate(row):
            if i < j:
                cells[i].join(c, cells[j], regina.Perm4())
    return tri


def insert_pillow(rows, a, colour):
    b = rows[a][colour]
    x, y = len(rows), len(rows) + 1
    new_x, new_y = [y] * 4, [x] * 4
    new_x[colour], new_y[colour] = a, b
    rows[a][colour], rows[b][colour] = x, y
    rows.extend((new_x, new_y))


def mark_and_pad(rows):
    marked = [row[:] for row in rows]
    insert_pillow(marked, 0, 0)
    insert_pillow(marked, 0, 1)
    padded = [row[:] for row in marked]
    for a, row in enumerate(marked):
        for colour, length in enumerate((3, 2, 1)):
            if a < row[colour]:
                for _ in range(length):
                    insert_pillow(padded, a, colour)
    assert len(padded) == 7 * len(marked)
    return marked, padded


def scrambled_triangulation(rows, seed):
    """Forget both chamber numbers and the local frame on every tetrahedron."""
    rng = Random(seed)
    ids = list(range(len(rows)))
    rng.shuffle(ids)
    frames = [regina.Perm4(*rng.choice(FLAGS)) for _ in rows]
    tri = regina.Triangulation3()
    cells = [tri.newTetrahedron() for _ in rows]
    for a, row in enumerate(rows):
        for colour, b in enumerate(row):
            if a < b:
                cells[ids[a]].join(frames[a][colour], cells[ids[b]],
                                   frames[b] * frames[a].inverse())
    return tri


def recover_colours(tri, n0):
    frames = {0: tuple(range(4))}
    todo = [0]
    vertices = [set() for _ in range(4)]
    while todo:
        a = todo.pop()
        tet = tri.tetrahedron(a)
        frame = frames[a]
        for c, local in enumerate(frame):
            vertices[c].add(tet.vertex(local).index())
            b = tet.adjacentTetrahedron(local).index()
            gluing = tet.adjacentGluing(local)
            next_frame = tuple(gluing[v] for v in frame)
            if b in frames:
                assert frames[b] == next_frame
            else:
                frames[b] = next_frame
                todo.append(b)
    assert len(frames) == tri.size()
    assert sum(map(len, vertices)) == tri.countVertices()
    named = sorted(range(4), key=lambda c: len(vertices[c]), reverse=True)
    counts = tuple(len(vertices[c]) for c in named)
    assert (3*n0//2 < counts[0] <= 2*n0 and n0 < counts[1] <= 3*n0//2
            and n0//2 < counts[2] <= n0 and counts[3] == 1)
    rows = {a: [tri.tetrahedron(a).adjacentTetrahedron(frame[c]).index() for c in named]
            for a, frame in frames.items()}
    return rows, counts


def remove_padding(rows):
    old = {a for a, row in rows.items() if len(set(row[:3])) == 3}
    restored = {}
    covered = set()
    for a in old:
        recovered = []
        for c, length in enumerate((3, 2, 1)):
            d, e = (i for i in range(3) if i != c)
            x = rows[a][c]
            for _ in range(length):
                y = rows[x][d]
                assert x not in old and y not in old and x != y
                assert rows[x][e] == rows[x][3] == y
                assert rows[y][d] == rows[y][e] == rows[y][3] == x
                covered.update((x, y))
                x = rows[y][c]
            assert x in old
            recovered.append(x)
        assert rows[a][3] in old
        restored[a] = recovered + [rows[a][3]]
    assert covered == rows.keys() - old
    return restored


def marker_root(rows):
    digon12 = {a for a, r in rows.items() if r[1] == r[2]}
    digon02 = {a for a, r in rows.items() if r[0] == r[2]}
    assert len(digon12) == len(digon02) == 2 and digon12.isdisjoint(digon02)
    root, = (a for a in digon12 if rows[rows[a][0]][1] in digon02)
    return root


def undo_root_markers(rows, root):
    result = {a: row[:] for a, row in rows.items()}
    base = result[root][0]
    for c in (1, 0):
        x = result[base][c]
        other_colours = [i for i in range(4) if i != c]
        y = result[x][other_colours[0]]
        assert all(result[x][i] == y and result[y][i] == x for i in other_colours)
        b = result[y][c]
        assert b != base and result[b][c] == y
        result[base][c], result[b][c] = b, base
        del result[x], result[y]
    return result, base


def rooted_table(rows, root):
    """The connected, named 012 graph fixes every number from this one chamber."""
    order = [root]
    ids = {root: 0}
    todo = deque(order)
    while todo:
        for b in rows[todo.popleft()][:3]:
            if b not in ids:
                ids[b] = len(order)
                order.append(b)
                todo.append(b)
    assert len(order) == len(rows)
    return tuple(tuple(ids[b] for b in rows[a]) for a in order)


def contract_octant_tree(rows):
    # Eight tetrahedra are the cone on the octahedron. Internal faces toggle
    # a sign bit and the old exterior faces all have colour 3.
    def chamber(t, p):
        return 24*t + INDEX[p]

    flags = []
    for t in range(8):
        for p in FLAGS:
            lower = [chamber(t, other) for other in adjacent_flags(p)]
            flags.append(lower + [chamber(rows[t][p[3]], p)])

    deleted = set()
    for t in range(1, 8):
        bit = (t & -t).bit_length() - 1
        p = tuple(i for i in range(4) if i != bit) + (bit,)
        a = chamber(t, p)
        b = flags[a][3]
        assert b == chamber(t ^ (1 << bit), p)
        for c in range(3):
            x, y = flags[a][c], flags[b][c]
            assert x not in deleted and y not in deleted
            flags[x][c], flags[y][c] = y, x
        deleted.update((a, b))
    remaining = sorted(set(range(len(flags))) - deleted)
    number = {old: new for new, old in enumerate(remaining)}
    result = [[number[other] for other in flags[v]] for v in remaining]
    exterior = {number[chamber(t,p)] for t in range(8) for p in FLAGS if p[3] == 3}
    assert len(result) == 22*8+2 and len(exterior) == 6*8
    assert reaches_all(range(len(result)), lambda v: result[v][:3])
    for i, row in enumerate(result):
        assert all(result[other][c] == i for c, other in enumerate(row))
    return result, exterior


def check_completions():
    positive = [v for v in range(8) if v.bit_count() % 2 == 0]
    negative = sorted(set(range(8)) - set(positive))
    fixed_rows = None
    matchings = set()
    uncoloured_codes = set()
    vertex_counts = set()
    spheres = 0
    for seed, image in enumerate(permutations(negative)):
        matching = dict(zip(positive, image))
        matching.update(zip(image, positive))
        rows = [[v^1, v^2, v^4, matching[v]] for v in range(8)]
        new_rows, exterior = contract_octant_tree(rows)
        stable = [(tuple(row[:3]), None if i in exterior else row[3])
                  for i, row in enumerate(new_rows)]
        if fixed_rows is None:
            fixed_rows = stable
        assert stable == fixed_rows
        matchings.add(tuple(new_rows[i][3] for i in sorted(exterior)))
        before, after = regina_table(rows), regina_table(new_rows)
        assert before.isSphere() == after.isSphere()
        assert before.isClosed() == after.isClosed()
        assert before.homology() == after.homology()
        assert all(len(set(r[:3])) == 3 for r in new_rows)
        marked, padded = mark_and_pad(new_rows)
        marked_table = dict(enumerate(marked))
        x = marker_root(marked_table)
        assert x == len(new_rows)
        n0 = len(marked)
        marked_tri = regina_table(marked)
        old_counts = tuple(len({tet.vertex(c).index() for tet in marked_tri.tetrahedra()})
                           for c in range(4))
        raw_counts = tuple(len({tet.vertex(c).index() for tet in after.tetrahedra()})
                           for c in range(4))
        assert old_counts == tuple(raw + inc for raw, inc in zip(raw_counts, (1, 1, 0, 0)))
        actual = scrambled_triangulation(padded, seed)
        recovered, counts = recover_colours(actual, n0)
        expected = tuple(old + length*n0//2 for old, length in zip(old_counts, (3, 2, 1, 0)))
        assert counts == expected
        vertex_counts.add(counts)
        restored = remove_padding(recovered)
        assert len(restored) == n0
        restored_root = marker_root(restored)
        code = rooted_table(restored, restored_root)
        assert code == rooted_table(marked_table, x)
        raw, base = undo_root_markers(restored, restored_root)
        assert rooted_table(raw, base) == rooted_table(dict(enumerate(new_rows)), 0)
        assert code not in uncoloured_codes
        uncoloured_codes.add(code)
        # The inverse is already exact. Independently compare Regina's topology
        # on the actual scrambled completion with the original eight chambers.
        actual.simplify()
        assert actual.isValid() == before.isValid()
        assert actual.isOrientable() == before.isOrientable()
        assert actual.isClosed() == before.isClosed()
        assert actual.homology() == before.homology()
        assert actual.isSphere() == before.isSphere()
        spheres += before.isSphere()
    assert len(uncoloured_codes) == len(matchings) == 24 and 0 < spheres < len(matchings)
    return spheres, len(vertex_counts), n0, len(padded)


if __name__ == "__main__":
    candidates = [p for p in FLAGS if p[0] < p[1] < p[2]]
    for n in range(5):
        for removed in combinations(candidates, n):
            assert reaches_all(set(FLAGS).difference(removed), adjacent_flags)
    spheres, count_profiles, marked_size, padded_size = check_completions()
    print(f"All 16 flag deletions and 24 uncoloured completions pass; {spheres} are spheres.")
    print(f"Marking and padding: {marked_size} -> {padded_size} chambers, "
          f"{count_profiles} vertex-count profiles, 24 distinct decoded tables.")
