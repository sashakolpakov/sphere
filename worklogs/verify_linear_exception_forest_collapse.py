"""A long selected-edge star with an actual two-cycle in its radial-pair graph."""

from collections import defaultdict
from itertools import combinations
import regina as R


def refine(tri, tetrahedra=(), triangles=(), edges=()):
    """Relative stellar charts, transporting exterior facets by barycentric supports."""
    out = R.Triangulation3()
    tetrahedra, triangles, edges = map(set, (tetrahedra, triangles, edges))
    tables, outer = [], {}
    for i, tet in enumerate(tri.tetrahedra()):
        local = [(1, 2, 4, 8)]
        def star(vertices):
            nonlocal local
            mask = sum(vertices)
            local = [
                tuple(mask if v == omit else v for v in c)
                for c in local for omit in (vertices if set(vertices) <= set(c) else [0])
            ]
        if i in tetrahedra:
            star([1, 2, 4, 8])
        for f in range(4):
            if tet.triangle(f).index() in triangles:
                star([1 << a for a in range(4) if a != f])
        for a, b in combinations(range(4), 2):
            if tet.edge(R.Edge3.edgeNumber[a][b]).index() in edges:
                star([1 << a, 1 << b])
        flanks = defaultdict(list)
        for c in local:
            j = out.size()
            out.newTetrahedron()
            tables.append((i, c))
            for f in range(4):
                flanks[tuple(sorted(c[:f]+c[f+1:]))].append((j, f, c))
        for verts, group in flanks.items():
            if len(group) == 1:
                support = verts[0] | verts[1] | verts[2]
                assert support.bit_count() == 3
                f = (15 ^ support).bit_length()-1
                outer[i, f, verts] = group[0]
            else:
                (j,f,c),(k,g,d) = group
                out.tetrahedron(j).join(f, out.tetrahedron(k),
                    R.Perm4(*(g if a == f else d.index(c[a]) for a in range(4))))
    for (i,f,verts),(j,subface,c) in outer.items():
        if out.tetrahedron(j).adjacentTetrahedron(subface) is not None:
            continue
        tet=tri.tetrahedron(i)
        pm=tet.adjacentGluing(f)
        def translate(mask):
            return sum(1 << pm[a] for a in range(4) if mask & (1 << a))
        k,g,d=outer[tet.adjacentTetrahedron(f).index(),pm[f],
                    tuple(sorted(translate(w) for w in verts))]
        out.tetrahedron(j).join(subface,out.tetrahedron(k),
            R.Perm4(*(g if a == subface else d.index(translate(c[a])) for a in range(4))))
    assert out.isValid() and out.isClosed() and out.isOrientable()
    def old_edge(target):
        ids=set()
        for j,(i,c) in enumerate(tables):
            for a,b in combinations(range(4),2):
                if c[a].bit_count()!=1 or c[b].bit_count()!=1:
                    continue
                u,v=c[a].bit_length()-1,c[b].bit_length()-1
                if tri.tetrahedron(i).edge(R.Edge3.edgeNumber[u][v]).index()==target:
                    ids.add(out.tetrahedron(j).edge(R.Edge3.edgeNumber[a][b]).index())
        result,=ids
        return result
    return out, old_edge


def run(length):
    width=7
    tri=R.Triangulation3()
    ts=[tri.newTetrahedron() for _ in range(width)]
    for j,tet in enumerate(ts):
        tet.join(0,tet,R.Perm4(0,1))
        tet.join(2,ts[(j+1)%width],R.Perm4(2,3))
    assert tri.isSphere()
    red=ts[0].edge(0)
    assert red.isLoop()
    f,g=ts[0].triangle(3),ts[3].triangle(3)
    def side(face,edge):
        i,=[i for i in range(3) if face.edge(i)==edge]
        return i
    assert tri.zeroTwoMove(f,side(f,red),g,side(g,red))
    new=tri.tetrahedron(width)
    chord,=[e for e in (new.edge(i) for i in range(6))
            if e.degree()==2 and not e.isLoop() and
            all(em.tetrahedron().index()>=width for em in e.embeddings())]
    selected=chord.index()
    assert not tri.hasCollapseEdge(chord)
    for _ in range(length):
        emb=tri.edge(selected).embedding(0)
        opp=emb.tetrahedron().edge(R.Edge3.edgeNumber[emb.vertices()[2]][emb.vertices()[3]])
        nt,edge_map=refine(tri,edges=[opp.index()])
        selected=edge_map(selected)
        tri=nt
    edge=tri.edge(selected)
    assert edge.degree()==length+2 and not tri.hasCollapseEdge(edge)
    parents={}
    def find(x):
        while parents.get(x,x)!=x:
            x=parents[x]
        return x
    reject=[]
    for face in tri.triangles():
        if not any(face.edge(i)==edge for i in range(3)):
            continue
        rails=[face.edge(i).index() for i in range(3) if face.edge(i)!=edge]
        a,b=map(find,rails)
        if a==b:
            reject.append(face.index())
        else:
            parents[a]=b
    assert len(reject)==1,reject
    marked={em.tetrahedron().index() for em in tri.triangle(reject[0]).embeddings()}
    assert len(marked)==2
    raw=tri.size()
    nt,edge_map=refine(tri,tetrahedra=marked,triangles=reject)
    clean=nt.edge(edge_map(selected))
    assert clean.degree()==edge.degree()+2
    assert nt.size()==raw+10 and nt.hasCollapseEdge(clean)
    assert nt.collapseEdge(clean)
    assert nt.size()==raw-edge.degree()+8 and nt.isSphere()
    return raw,edge.degree(),nt.size()


if __name__=='__main__':
    print("Original/fan/final with one repaired radial cycle:",run(5),run(29))
