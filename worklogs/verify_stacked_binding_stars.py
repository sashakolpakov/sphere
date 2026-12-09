"""Three protected copy edges with the same indexed rim in the original parameter ball."""
from collections import defaultdict
import regina as R


def star_copies(n, split, copies):
    assert n >= 3 and 1 <= split < n and copies % 2 == 1
    tri=R.Triangulation3(); rows=[]
    for level in range(copies):
        for i in range(n):
            rows.append(('A','E',i,(i+1)%n)); tri.newTetrahedron()
    def join(i,f,j,g):
        t,u=tri.tetrahedron(i),tri.tetrahedron(j)
        frame=[g if k==f else rows[j].index(z) for k,z in enumerate(rows[i])]
        t.join(f,u,R.Perm4(*frame))
    boundary={}
    for level in range(copies):
        for i in range(n):
            t=level*n+i; join(t,2,level*n+(i+1)%n,3)
            # Hamiltonian H: A-0-...-(split-1)-E-split-...-(n-1)-A.
            # The A-fan triangles above the first chain lie on one side;
            # the two missing rim edges belong wholly to one disk or the other.
            for f in (0,1):
                if i==split-1: side=0
                elif i==n-1: side=1
                else: side=0 if (i < split-1)==(f==1) else 1
                if (level%2)==side and level+1<copies:
                    join(t,f,t+n,f)
                elif tri.tetrahedron(t).adjacentTetrahedron(f) is None:
                    boundary[f,i]=(t,f)
    assert tri.isValid() and tri.isOrientable() and tri.isBall()
    assert tri.countBoundaryTriangles()==2*n
    assert set(boundary)=={(f,i) for f in (0,1) for i in range(n)}
    vertex_ids=defaultdict(set); edge_roles=defaultdict(set); belt=set()
    for level in range(copies):
        tet=tri.tetrahedron(level*n); e=tet.edge(0,1)
        assert e.degree()==n
        belt.add(e.index())
        for i in range(n):
            for j,z in enumerate(rows[level*n+i]):
                vertex_ids[z].add(tri.tetrahedron(level*n+i).vertex(j).index())
    assert len(belt)==copies and all(len(v)==1 for v in vertex_ids.values())
    assert len({next(iter(v)) for v in vertex_ids.values()})==n+2
    for t,f in boundary.values():
        tcell=tri.tetrahedron(t)
        for u in range(4):
            for v in range(u+1,4):
                if f not in (u,v):
                    edge_roles[frozenset([rows[t][u],rows[t][v]])].add(tcell.edge(u,v).index())
    assert all(len(e)==1 for e in edge_roles.values())
    assert len({next(iter(e)) for e in edge_roles.values()})==3*n
    return tri.size(),tri.countBoundaryTriangles(),sorted(len(v) for v in vertex_ids.values())

if __name__=='__main__':
    for n,k,count in ((3,1,3),(8,4,3),(17,3,5)):
        cells,faces,_=star_copies(n,k,count)
        print(dict(star_degree=n,copies=count,cells=cells,external_faces=faces))
