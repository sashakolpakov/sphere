"""Install all ordered socket chords on two child rails of a depth-three ancestry ball."""
from collections import defaultdict
import regina as R
from verify_doubled_fan_pair_merger import join_named
from verify_open_pair_bridge import physical_edge

def build(cells):
    mesh=R.Triangulation3(); sides=defaultdict(list)
    for i,cell in enumerate(cells):
        mesh.newTetrahedron()
        for f in range(4): sides[frozenset(cell[:f]+cell[f+1:])].append((i,f))
    for choices in sides.values():
        assert len(choices)<=2
        if len(choices)==2: join_named(mesh,cells,*choices)
    assert mesh.isBall()
    return mesh

def check():
    h=3; B=2**h; rows=[]; plans=[]
    for d in range(h+1):
        for k in range(2**d):
            lo,hi=k*(B>>d),(k+1)*(B>>d)
            node=f'u{d}.{k}'; parent=f'u{d-1}.{k//2}' if d else 'bottom'
            interval=[f'z{i}' for i in range(2*lo,2*hi+1)]
            rows.extend([[parent,node,a,b] for a,b in zip(interval,interval[1:])])
            if d in (1,2):
                ports=[f'p{d}.{k}.{j}' for j in range(hi-lo)]
                shadow=f'w{d}.{k}'
                path=[interval[0],*ports,shadow,interval[-1]] if k%2 else [interval[0],shadow,*ports,interval[-1]]
                rows.extend([[parent,node,a,b] for a,b in zip(path,path[1:])])
                plans.append((parent,node,list(zip(ports,interval[1::2]))))
    mesh=build(rows); old_boundary=mesh.countBoundaryTriangles()
    def axis(i,a,b):return physical_edge(mesh,rows,i,a,b)
    def flags(e):
        return [rows[em.simplex().index()][em.vertices()[2]] for em in e.embeddings()]
    recorded=[]
    for t,c,pairs in plans:
        for j,(p,z) in enumerate(pairs):
            found={}
            retired_edges={}
            for i,row in enumerate(rows):
                if {t,c,p}<=set(row):
                    e=axis(i,t,c)
                    if z in flags(e):found[e.index()]=e
                for tip in (p,z):
                    if {t,c,tip}<=set(row):retired_edges[tip]=i
            e,=found.values(); angular=flags(e)
            assert all(a in angular and b in angular for a,b in pairs[j:])
            old_edges={(u,tip):retired_edges[tip] for u in (t,c) for tip in (p,z)}
            names={mesh.tetrahedron(i).vertex(v).index():w for i,row in enumerate(rows) for v,w in enumerate(row)}
            i=mesh.size()
            assert mesh.zeroTwoMove(e,angular.index(p),angular.index(z))
            for k in range(i,mesh.size()):
                tet=mesh.tetrahedron(k)
                rows.append([names[tet.vertex(a).index()] for a in range(4)])
            assert mesh.size()==i+2 and all(set(rows[k])=={t,c,p,z} for k in (i,i+1))
            for (u,tip),old in old_edges.items():
                assert axis(i,u,tip)==axis(old,u,tip)
            recorded.append((i,p,z))
    assert all(axis(i,p,z).degree()==2 for i,p,z in recorded)
    assert mesh.countBoundaryTriangles()==old_boundary and mesh.isBall()
    for d,k in ((0,0),(1,0),(1,1)):
        t=f'u{d}.{k}'
        link=defaultdict(list)
        for i,row in enumerate(rows):
            for f in range(4):
                if mesh.tetrahedron(i).adjacentTetrahedron(f) is not None: continue
                triangle=row[:f]+row[f+1:]
                if t in triangle:
                    a,b=[u for u in triangle if u!=t]
                    link[a].append(b);link[b].append(a)
        assert all(len(v)==2 for v in link.values())
        first=f'w{d+1}.{2*k}'; last=f'w{d+1}.{2*k+1}'
        expected=[f'p{d+1}.{child}.{j}' for child in (2*k,2*k+1) for j in range(B>>(d+1))]
        word=[first,expected[0]]
        assert word[1] in link[first]
        while word[-1]!=last:
            u,=[v for v in link[word[-1]] if v!=word[-2]]
            assert u not in word
            word.append(u)
        assert [v for v in word if v.startswith('p')]==expected
        assert f'w{d}.{k}' not in word
    return dict(paired=len(recorded),tetrahedra=mesh.size(),boundary=old_boundary)

if __name__=='__main__':print(check())
