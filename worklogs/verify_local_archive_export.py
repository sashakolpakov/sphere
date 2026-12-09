"""Export one local strip archive onto the old exterior AB at a disposable coarse guard."""
from collections import defaultdict
import regina as R

from binding_guard_charts import edge_star
from verify_doubled_fan_pair_merger import join_named
from verify_open_strip_hub_split import build

EDGE = R.Edge3.edgeNumber


def close_strip(lengths):
    tri, rows, boundary, sides = build(lengths, True)
    remaining = {face:[occ] for face,occ in boundary.items()}
    exterior = [['P','M',s,t] for path in sides for s,t in zip(path,path[1:])]
    exterior += [['P','W','M',x] for x in (sides[0][0],sides[-1][-1])]
    for row in exterior:
        i=tri.size(); tri.newTetrahedron(); rows.append(row)
        for f in range(4):
            face=tuple(sorted(row[:f]+row[f+1:]))
            remaining.setdefault(face,[]).append((i,f))
    for pair in remaining.values():
        assert len(pair)==2
        join_named(tri,rows,*pair)
    assert tri.isSphere()
    return tri,rows,sides


def occurrence(tri,rows,labels):
    i=next(i for i,row in enumerate(rows) if set(labels)<=set(row))
    return i,[rows[i].index(z) for z in labels]


def front(tri,rows,labels):
    i,corners=occurrence(tri,rows,labels)
    return tri.tetrahedron(i),corners


def old_merge(tri,face_tet,corners):
    v,g,w = corners
    f, = set(range(4)) - set(corners)
    assert face_tet.vertex(g)!=face_tet.vertex(w)
    mate,perm=face_tet.adjacentTetrahedron(f),face_tet.adjacentGluing(f)
    order=[v,g,w,f]; other=[perm[j] for j in order]
    face_tet.unjoin(f)
    p,q=tri.newTetrahedron(),tri.newTetrahedron()
    p.join(3,face_tet,R.Perm4(*order)); q.join(3,mate,R.Perm4(*other))
    for i in range(3): p.join(i,q,R.Perm4())
    rail=p.edge(EDGE[0][3]).index()
    faces=[p.triangle(i) for i in (1,2)]
    where=[next(i for i in range(3) if f.edge(i).index()==rail) for f in faces]
    last=tri.size()
    assert tri.move02(faces[0],where[0],faces[1],where[1])
    core,=[e for e in (tri.tetrahedron(last).edge(i) for i in range(6)) if e.degree()==2 and
           {e.vertex(k).index() for k in (0,1)}=={p.vertex(1).index(),p.vertex(2).index()}]
    assert core!=p.edge(EDGE[1][2]) and tri.hasCollapseEdge(core)
    assert tri.collapseEdge(core)
    assert p.vertex(1)==p.vertex(2) and p.edge(EDGE[0][1])==p.edge(EDGE[0][2])
    return p,q


def check(lengths):
    tri,rows,sides=close_strip(lengths)
    initial=tri.size(); x=sides[1][0]; source=sides[1][-1]
    # Two differently classified neighbouring coarse intervals put both P,M on Tx.
    tt,(t,k)=front(tri,rows,['T',x]); rail=tt.edge(EDGE[t][k]); _labels=['P','M']
    tips=[rows[h.simplex().index()][h.vertices()[2]] for h in rail.embeddings()]
    assert tips.count('P')==tips.count('M')==1
    assert tri.zeroTwoMove(rail,tips.index('P'),tips.index('M'))
    lookup={}
    for i,row in enumerate(rows):
        for j,z in enumerate(row):lookup[tri.tetrahedron(i).vertex(j).index()]=z
    rows.extend([[lookup[tri.tetrahedron(i).vertex(j).index()] for j in range(4)] for i in (initial,initial+1)])
    pt=tri.tetrahedron(initial); a,b=[rows[initial].index(z) for z in ('P','M')]
    core=pt.edge(EDGE[a][b]); assert core.degree()==2
    tri,rows=edge_star(tri,rows,core,'P','M','private')
    # APx in one fresh bank; check its Ax is the retained exterior Ax, and AP agrees with APT.
    ext=next(i for i,row in enumerate(rows[:initial]) if {'P','M',x}<=set(row))
    ia=next(i for i,row in enumerate(rows) if {'P','private',x}<=set(row))
    ic=next(i for i,row in enumerate(rows) if {'P','private','T'}<=set(row))
    def edge(i,a,b):return tri.tetrahedron(i).edge(EDGE[rows[i].index(a)][rows[i].index(b)])
    assert edge(ia,'P',x)==edge(ext,'P',x) and edge(ia,'P','private')==edge(ic,'P','private')
    ot,oh=front(tri,rows,['T',source]); so=ot.edge(EDGE[oh[0]][oh[1]])
    assert so.vertex(0)!=so.vertex(1)
    old_merge(tri,tri.tetrahedron(ia),[rows[ia].index(z) for z in ('P','private',x)])
    assert edge(ic,'P','private')==edge(ext,'P',x)
    old_merge(tri,tri.tetrahedron(ext),[rows[ext].index(z) for z in ('P',x,'M')])
    assert edge(ic,'P','private')==edge(ext,'P','M')
    old_t=tri.tetrahedron(ic); tx=old_t.vertex(rows[ic].index('T'))
    assert tx==ot.vertex(oh[0]) and tx!=ot.vertex(oh[1])
    assert tri.size()==initial+8 and tri.isValid() and tri.isOrientable() and tri.isSphere()
    return dict(size_before=initial,size_after=tri.size(),global_rail=edge(ext,'P','M').index(),
                exported_archive=tx.index(),source_spoke=ot.edge(EDGE[oh[0]][oh[1]]).index())

if __name__=='__main__':
    print(check([4,2,8,3,5]))
