"""Exact zero-net-cost red fusion, explicitly exposing its bin-identity split."""
from verify_preconverted_wall_updates import initialise,partial,full,flat,e,v,EN
from verify_stellar_router_pooling import edge_faces
from verify_four_face_tree_restoration import cut_cycle

s=initialise();partial(s,1);partial(s,2);full(s,3)
rid=v(s.t,s.vr['R3']);faces=[];rays=[]
for key in ('closed3','wall'):
    hits=edge_faces(s.t,e(s.t,s.er[key]),rid)
    assert len(hits)==1
    i,f,cs=hits[0];tet=s.t.tetrahedron(i)
    rr,=[j for j in cs if tet.vertex(j).index()==rid]
    rays.append({tet.edge(EN[rr][j]).index() for j in cs if j!=rr})
    faces.append((i,f))
assert rays[0]==rays[1] and len(rays[0])==2
before=s.t.size();vertices=s.t.countVertices()
daughters=cut_cycle(s.t,s.vr['R3'],faces)
assert len(daughters)==2 and s.t.isSphere()
last=s.t.tetrahedron(s.t.size()-1)
s.er['bridge']=(last.index(),0,1)
assert e(s.t,s.er['bridge']).degree()==2
assert e(s.t,s.er['closed3'])!=e(s.t,s.er['wall'])
flat(s,'bridge')
assert e(s.t,s.er['closed3'])==e(s.t,s.er['wall'])
assert s.t.size()==before and s.t.countVertices()==vertices+1 and s.t.isSphere()
print(dict(red_axes_fused=True,net_tetrahedra=0,bin_vertex_split=True,
           new_true_vertices=s.t.countVertices()-vertices,fused_row_length=e(s.t,s.er['wall']).degree()))
