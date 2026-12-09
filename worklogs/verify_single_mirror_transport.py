"""Check the occurrence-level boundary map of one coherent backing-cone transfer."""
from collections import defaultdict
import regina


def build(cells, near=()):
    tri = regina.Triangulation3()
    tets = [tri.newTetrahedron() for _ in cells]
    groups = defaultdict(list)
    for i, names in enumerate(cells):
        for f in range(4):
            face = tuple(sorted(names[:f] + names[f+1:]))
            near_gate = i in near and 'a' in face and 'c' in face
            groups[face, near_gate].append((i, f))
    border = {}
    for (face, _), occ in groups.items():
        if len(occ) == 1:
            assert face not in border
            border[face] = occ[0]
        else:
            assert len(occ) == 2
            (i, f), (j, g) = occ
            perm = [g if k == f else cells[j].index(cells[i][k]) for k in range(4)]
            tets[i].join(f, tets[j], regina.Perm4(*perm))
    assert tri.isValid() and tri.isOrientable() and tri.isBall()
    vmap, emap = {}, {}
    for face, (i, f) in border.items():
        tet, names = tets[i], cells[i]
        for a in face:
            x = names.index(a)
            assert vmap.setdefault(a, tet.vertex(x).index()) == tet.vertex(x).index()
            for b in face:
                if a >= b:
                    continue
                y = names.index(b)
                edge = tet.edge(regina.Edge3.edgeNumber[x][y])
                assert emap.setdefault((a,b), edge.index()) == edge.index()
    assert len(set(vmap.values())) == len(vmap)
    assert len(set(emap.values())) == len(emap)
    return tri, border


def check(n, apex):
    rim = ['a', 'c'] + ['v'+str(i) for i in range(2, n)]
    r = rim[apex:]+rim[:apex]
    disk = [[r[0],r[i],r[i+1]] for i in range(1,n-1)]
    edges = list(zip(rim, rim[1:]+rim[:1]))
    strip = [['N','P','a','c'],['P','l','a','c'],['l','O','a','c']]
    old = strip + [['N']+t for t in disk]
    new = strip + [['N','O','a','c']] + [['O']+t for t in disk]
    new.extend([['O','N',x,y] for x,y in edges[1:]])
    one, a = build(old)
    two, b = build(new, range(4))
    expected = {tuple(sorted(t)) for t in disk}
    expected.update(tuple(sorted(['N',x,y])) for x,y in edges[1:])
    expected.add(tuple(sorted(['O','a','c'])))
    path = ('N','P','l','O')
    expected.update(tuple(sorted([x,u,v])) for x in ('a','c') for u,v in zip(path,path[1:]))
    assert set(a) == set(b) == expected
    gate = tuple(sorted(['O','a','c']))
    assert 'l' in old[a[gate][0]]
    assert new[b[gate][0]][1:] in disk
    private = two.tetrahedron(0).edge(regina.Edge3.edgeNumber[2][3])
    public = two.tetrahedron(b[gate][0])
    names = new[b[gate][0]]
    common = public.edge(regina.Edge3.edgeNumber[names.index('a')][names.index('c')])
    assert private.index() != common.index() and private.degree() == 4
    assert two.size()-one.size() == n
    return n,apex,one.size(),two.size(),len(a)


if __name__ == '__main__':
    for n in (3,6,13):
        for apex in range(n):
            result = check(n,apex)
        print(f'{n} fan centres checked; last (n,centre,old,new,boundary)={result}')
