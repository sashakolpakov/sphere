"""Retain the second, retired-side arch alongside the data-side AQ loop."""
from verify_global_guard_rail import tri as initial,rs as raw,p,l,r,w,z,qn,actual,physical_edge,exact,R
from verify_binding_loop_periods import mod2_link

tri=R.Triangulation3(initial);rs=[row[:] for row in raw]
s=p[1][-1]
t=next(i for i,row in enumerate(rs) if {qn,'U+',s}<=set(row))
axis=physical_edge(tri,rs,t,'U+',s)
ports=list(axis.embeddings())
tips=[rs[em.simplex().index()][em.vertices()[2]] for em in ports]
ap,qp=tips.index('A'),tips.index(qn)
retired_up=tri.tetrahedron(t).vertex(rs[t].index('U+')).index()
station=tri.tetrahedron(t).vertex(rs[t].index(s)).index()
count=tri.size();assert tri.zeroTwoMove(axis,ap,qp)
assert tri.size()==count+2 and tri.isSphere()
for i in range(count,tri.size()):
    tet=tri.tetrahedron(i)
    names=[]
    for j in range(4):
        adj=tet.adjacentTetrahedron(j).index()
        ident=tet.vertex(j).index()
        if ident==retired_up:names.append('U+')
        elif ident==station:names.append(s)
        else:
            f=tet.adjacentGluing(j)[j];old_face=rs[adj][:f]+rs[adj][f+1:]
            # The omitted tip is precisely the opposite apex.
            assert ('A' in old_face) != (qn in old_face)
            names.append(qn if 'A' in old_face else 'A')
    rs.append(names)
fresh=physical_edge(tri,rs,count,'A',qn)
assert fresh.degree()==2 and fresh.isLoop()
assert {em.simplex().index() for em in fresh.embeddings()}=={count,count+1}
old,={physical_edge(tri,rs,i,'A',qn).index() for i,row in enumerate(rs[:count]) if {'A',qn}<=set(row)}
assert old!=fresh.index() and tri.edge(old).degree()==7
cochain,chain=mod2_link(tri,fresh)
u=tri.tetrahedron(count).vertex(rs[count].index('U+')).index()
v=tri.tetrahedron(count).vertex(rs[count].index(s)).index()
daughters=[ed for ed in tri.edges() if {ed.vertex(j).index() for j in (0,1)}=={u,v}]
assert len(daughters)==2 and sum(cochain[ed.index()] for ed in daughters)%2==1
print(dict(tetrahedra=tri.size(),retained_edge=old,extra_loop=fresh.index(),
           retired_bigon=[ed.index() for ed in daughters],retired_bigon_linking=1))
