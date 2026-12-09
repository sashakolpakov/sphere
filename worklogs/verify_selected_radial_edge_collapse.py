"""Test both exterior radial germs after a partially buffered native collapse."""
from collections import defaultdict
from itertools import combinations
import regina as R


def star(simplex, face, point):
    return [tuple(point if x == omitted else x for x in simplex) for omitted in face]


def simplex_table(cells):
    tri = R.Triangulation3()
    tets = [tri.newTetrahedron() for _ in cells]
    flanks = defaultdict(list)
    for i, cell in enumerate(cells):
        for f in range(4):
            flanks[tuple(sorted(cell[:f] + cell[f+1:]))].append((i, f))
    for pair in flanks.values():
        assert len(pair) == 2
        (i, f), (j, g) = pair
        pm = [g if k == f else cells[j].index(x) for k, x in enumerate(cells[i])]
        tets[i].join(f, tets[j], R.Perm4(*pm))
    return tri, tets


def check(d, selected):
    spatial = [f's{i}' for i in range(4)]
    rim = [f'w{i}' for i in range(d)]
    cells = []
    kept = {}
    collapse_at = None
    for i in range(4):
        u, v = spatial[i], spatial[(i+1) % 4]
        for j, w in enumerate(rim):
            left = (u, v, w, rim[(j+1) % d])
            if i == 0:
                local = star(left, left, f'm{j}')
                for z in left[2:]:
                    if z in selected:
                        continue
                    face = set((u, v, z))
                    local = [y for c in local for y in (
                        star(c, face, 'x' + z) if face.issubset(c) else (c,))]
                if collapse_at is None:
                    for offset, c in enumerate(local):
                        if u in c and v in c:
                            collapse_at = (len(cells)+offset,c.index(u),c.index(v))
                            break
                cells.extend(local)
            else:
                for endpoint in set((u, v)).intersection(spatial[:2]):
                    kept[endpoint, w] = (len(cells), left.index(endpoint), left.index(w))
                cells.append(left)
    tri, tets = simplex_table(cells)
    assert tri.isValid() and tri.isSphere()
    def edge(address):
        i, a, b = address
        return tets[i].edge(R.Edge3.edgeNumber[a][b])
    contracting = edge(collapse_at)
    assert contracting.degree() == 2*d and tri.hasCollapseEdge(contracting)
    size = tri.size()
    assert tri.collapseEdge(contracting) and tri.size() == size - 2*d
    assert tri.isValid() and tri.isSphere()
    for w in rim:
        assert (edge(kept['s0', w]) == edge(kept['s1', w])) == (w in selected)
    return tri.size()


if __name__ == '__main__':
    total = 0
    for d in (3, 4, 6):
        for r in range(d+1):
            for chosen in combinations((f'w{i}' for i in range(d)), r):
                check(d, set(chosen))
                total += 1
    print('Sphere, native collapse, cell cost and all marked exterior rails checked:', total)
