"""Does retaining the old shadow loop supply the bridge lost by wall fusion?"""
from verify_preconverted_wall_updates import initialise,clone,convert,flat,e,v,EN,triangle
from verify_local_archive_export import old_merge
from verify_stellar_router_pooling import edge_faces
from verify_four_face_tree_restoration import cut_cycle

s=initialise();s.er['shadow']=s.er.pop('live')
clone(s,'X','Xnew');clone(s,'Y','Ynew')
i,cs=triangle(s.t,[v(s.t,s.vr[z]) for z in ('Xnew','X','Y')])
p,q=old_merge(s.t,s.t.tetrahedron(i),cs)
s.vr['helper']=(p.index(),3)
convert(s,['X','Xnew','Ynew'],'newwall')
rid=v(s.t,s.vr['X']);assert rid==v(s.t,s.vr['Y'])
new,=edge_faces(s.t,e(s.t,s.er['newwall']),rid)
def rays(hit):
    i,f,cs=hit;tet=s.t.tetrahedron(i)
    rr,=[j for j in cs if tet.vertex(j).index()==rid]
    return {tet.edge(EN[rr][j]).index() for j in cs if j!=rr}
old,=[hit for hit in edge_faces(s.t,e(s.t,s.er['wall']),rid) if rays(hit)==rays(new)]
before=s.t.size()
cut_cycle(s.t,s.vr['X'],[(old[0],old[1]),(new[0],new[1])])
last=s.t.tetrahedron(s.t.size()-1);s.er['newbridge']=(last.index(),0,1)
shadow=e(s.t,s.er['shadow'])
print('RETAINED_SHADOW_AFTER_BIN_SPLIT',shadow.vertex(0)==shadow.vertex(1),shadow.degree())
flat(s,'newbridge')
assert e(s.t,s.er['wall'])==e(s.t,s.er['newwall'])
assert s.t.size()==before and s.t.isSphere()
shadow=e(s.t,s.er['shadow'])
print(dict(red_axes_fused=True,old_shadow_is_still_loop=shadow.vertex(0)==shadow.vertex(1),
           identity_bridge_supplied=shadow.vertex(0)!=shadow.vertex(1),helper_retained=True))
