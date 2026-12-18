"""Verify the native rim and spokes and free complements of all 64 K4 subgraphs."""

from itertools import combinations

from verify_projected_return_components import edge_rows, face_data
from verify_two_involutive_return_phases import compose, inverse
from verify_involutive_return_graph_charts import Classes, physical


def normalize(row):
    letters = []
    for x in row:
        if letters and letters[-1] == -x:
            letters.pop()
        else:
            letters.append(x)
    while len(letters) > 1 and letters[0] == -letters[-1]:
        letters = letters[1:-1]
    if not letters:
        return ()
    return min(tuple(word[i:] + word[:i]) for word in
               (letters, [-x for x in reversed(letters)]) for i in range(len(word)))


def free_rank(rows, generators):
    while True:
        rows = sorted(set(normalize(r) for r in rows) - {()})
        if not rows:
            return generators
        pivots = [(len(row), i, j) for i, row in enumerate(rows) for j, x in enumerate(row)
                  if sum(abs(y) == abs(x) for y in row) == 1]
        if not pivots:
            raise ValueError("no single-letter Tietze elimination")
        _, i, j = min(pivots)
        row = rows.pop(i)
        x = row[j]
        replacement = tuple(-v for v in reversed(row[:j])) + tuple(-v for v in reversed(row[j+1:]))
        reverse = tuple(-v for v in reversed(replacement))
        rows = [[v for y in r for v in (replacement if y == x else reverse if y == -x else (y,))]
                for r in rows]
        generators -= 1


def check():
    a = (0, 1, 2, 6, 7, 8, 3, 4, 5)
    w = (1, 2, 0, 3, 4, 5, 6, 7, 8)
    s = (3, 4, 5, 6, 7, 8, 0, 1, 2)
    t = compose(w, inverse(s))
    assert compose(t, compose(a, compose(inverse(t), compose(a, t)))) == w
    ti = inverse(t)
    table = [[(a[i], (1, 0, 2, 3)), (a[i], (1, 0, 2, 3)),
              (t[i], (1, 2, 3, 0)), (ti[i], (3, 0, 1, 2))] for i in range(9)]
    mates, faces, names = face_data(table)
    local_edges = list(combinations(range(4), 2))
    classes = Classes(54)
    for i, tetrahedron in enumerate(table):
        for f, (j, perm) in enumerate(tetrahedron):
            for e, pair in enumerate(local_edges):
                if f not in pair:
                    image = tuple(sorted(perm[v] for v in pair))
                    classes.merge(6*i + e, 6*j + local_edges.index(image))
    rows = {}
    for turns in edge_rows(mates):
        i, a0, b0 = turns[0]
        pair = tuple(sorted(set(range(4)) - {a0, b0}))
        tag = classes.root(6*i + local_edges.index(pair))
        assert tag not in rows
        rows[tag] = [(names[x]+1) * (1 if x == faces[names[x]][0] else -1)
                     for turn in turns if (x := turn[:2]) in names]

    vertices = physical(a, t)
    chosen = [(i, (2, 3)) for i in (0, 1, 2)] + [(i, (0, 1)) for i in (5, 6, 7)]
    edges = [classes.root(6*i + local_edges.index(pair)) for i, pair in chosen]
    endpoints = [tuple(sorted(vertices[4*i + j] for j in pair)) for i, pair in chosen]
    assert len(set(edges)) == 6 and set(endpoints) == set(combinations(range(4), 2))
    assert all(physical_edge[0] != 0 for physical_edge in endpoints[:3])
    assert all(physical_edge[0] == 0 for physical_edge in endpoints[3:])
    assert len(faces) == 10 and free_rank(list(rows.values()), len(faces)) == 0
    for n in range(7):
        for removed in combinations(edges, n):
            free_rank([row for tag, row in rows.items() if tag not in removed], len(faces))
    print("Verified the nine-sheet sphere presentation, native K4 and all 64 free complements.")


if __name__ == "__main__":
    check()
