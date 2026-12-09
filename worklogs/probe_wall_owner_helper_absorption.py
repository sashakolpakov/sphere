"""Decide the proposed helper-to-guard absorption in one generic wall chart."""
from verify_preconverted_wall_updates import initialise,clone,convert,mutate,e,v,EN,triangle
from verify_local_archive_export import old_merge

s=initialise();s.er['shadow']=s.er.pop('live')
clone(s,'X','Xnew');clone(s,'Y','Ynew')
i,cs=triangle(s.t,[v(s.t,s.vr[z]) for z in ('Xnew','X','Y')])
f,=set(range(4))-set(cs)
cap=s.t.tetrahedron(i);guard=cap.vertex(f).index()
p,q=old_merge(s.t,cap,cs)
s.vr['helper']=(p.index(),3)
s.vr['targetguard']=next((tet.index(),j) for tet in s.t.tetrahedra()
                         for j in range(4) if tet.vertex(j).index()==guard)
face=p.triangle(3)
print('HELPER_FLIP',s.t.hasPachner(face))
doomed={em.simplex().index() for em in face.embeddings()}
mutate(s,doomed,lambda:s.t.pachner(face))
last=s.t.tetrahedron(s.t.size()-1);edge=last.edge(EN[0][1])
print('FRESH_HELPER_GUARD',edge.degree(),s.t.hasCollapseEdge(edge),s.t.has20(edge))
print('SHADOW_LOOP',e(s.t,s.er['shadow']).degree(),s.t.hasPachner(e(s.t,s.er['shadow'])))
print('SPHERE',s.t.isSphere())
from verify_cloned_shadow_tree_pooling import collapse
s.er['absorb']=(last.index(),0,1)
collapse(s,'absorb')
shadow=e(s.t,s.er['shadow'])
print('ABSORBED_SHADOW',shadow.degree(),s.t.hasPachner(shadow))
doomed={em.simplex().index() for em in shadow.embeddings()}
mutate(s,doomed,lambda:s.t.pachner(shadow),drop=('shadow',))
convert(s,['X','Xnew','Ynew'],'newwall')
for a,b in [('targetguard','Xnew'),('l','Xnew'),('r','Xnew'),('X','Xnew')]:
    ids={v(s.t,s.vr[z]) for z in (a,b)}
    found=[ed for ed in s.t.edges() if {ed.vertex(k).index() for k in (0,1)}==ids]
    print('EDGE',a,b,[(ed.degree(),s.t.has20(ed),s.t.hasCollapseEdge(ed)) for ed in found])
print('WALL_AXES',e(s.t,s.er['wall']).degree(),e(s.t,s.er['newwall']).degree(),e(s.t,s.er['wall'])==e(s.t,s.er['newwall']))
print('FINAL_SPHERE',s.t.isSphere())
