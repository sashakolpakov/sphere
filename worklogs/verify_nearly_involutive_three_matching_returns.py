"""Check the nearly involutive return directly on the three-matching graphs."""

from collections import Counter

from verify_flag_origami_realization import regina
from verify_six_sheet_three_page_returns import cycles, path
from verify_two_block_cubic_six_words import filled_group


def tetrahedron_rows(tri):
    darts = [(t.index(), f, g) for t in tri.tetrahedra()
             for f in range(4) for g in range(4) if f != g]
    index = {dart: i for i, dart in enumerate(darts)}
    p, u, c = [], [], []
    for t, f, g in darts:
        tetrahedron = tri.tetrahedron(t)
        face = [j for j in range(4) if j != f]
        direction = tetrahedron.orientation() * (-1)**f
        successor = face[(face.index(g) + direction) % 3]
        gluing = tetrahedron.adjacentGluing(f)
        p.append(index[t, f, successor])
        u.append(index[t, g, f])
        c.append(index[tetrahedron.adjacentTetrahedron(f).index(), gluing[f], gluing[g]])
    return p, u, c


def repeat_packets(rows, k):
    p, u, c = rows
    pp, uu, cc = [], [], []
    for i in range(len(p)):
        for j in range(k):
            pp.append(k*i+j+1 if j < k-1 else k*p[i])
            uu.append(k*u[i]+k-1-j)
            cc.append(k*c[i]+k-1-j)
    return cc, path(pp, cc), uu


def distribution(row):
    return Counter(len(cycle) for cycle in cycles(row))


def check(tri, k):
    c, t, u = repeat_packets(tetrahedron_rows(tri), k)
    for matching in (c,t,u):
        assert all(i != j and matching[j] == i for i,j in enumerate(matching))
    n = tri.size()
    assert distribution(path(t,c)) == Counter({3*k: 4*n})
    assert distribution(path(t,c,u)) == Counter({2: 6*(k-1)*n, 3: 4*n})
    old_degrees = Counter(edge.degree() for edge in tri.edges())
    assert distribution(path(u,c)) == {j:2*k*count for j,count in old_degrees.items()}
    group = filled_group({'c': c, 't': t, 'u': u}, ('c','t','u','tc','uc','tcu'))
    group.simplify()
    assert group.abelianisation() == tri.homology()
    if tri.isSphere():
        assert group.countGenerators() == 0


if __name__ == '__main__':
    for tri in (regina.Example3.threeSphere(), regina.Example3.lens(5,2),
                regina.Example3.threeTorus()):
        for k in (1,2,3):
            check(tri,k)
    print('Nine native matching presentations and all three cycle profiles verified.')
