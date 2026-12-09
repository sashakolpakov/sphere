"""Retain one common clone record at the open extreme of an unrelated arm."""
from verify_split_connector_temporal_graft import build, actual, physical_edge, exact, switch_at
tri,rows,p,arms,lr=build(even=True)
idx,=[i for i,a in enumerate(arms) if lr in list(zip(a,a[1:]))]
assert idx==2
b='B0';x,y=arms[0][0],arms[0][-1]
d=actual(tri)
charts=[i for i,row in enumerate(rows) if set(row)=={'V+',x,y,'B'}]
assert len(charts)==1
i=next(i for i in charts if 'B' in rows[i]);edge=physical_edge(tri,rows,i,'V+',x)
ps=list(edge.embeddings());tips=[rows[em.simplex().index()][em.vertices()[2]] for em in ps]
assert tips.count(b)==tips.count('B')==1
oldmaster,={d[i][ro.index('B')] for i,ro in enumerate(rows) if {'B','oldU+'}<=set(ro)}
bi,={d[i][ro.index(b)] for i,ro in enumerate(rows) if b in ro}
assert oldmaster!=bi
v= d[i][rows[i].index('V+')];xx=d[i][rows[i].index(x)]
before=tri.size()
assert tri.zeroTwoMove(edge,tips.index('B'),tips.index(b)) and tri.isSphere()
labs={bi:'clone.child',oldmaster:'clone.parent',v:'V+',xx:x}
for j in (before,before+1):
    rows.append([labs[tri.tetrahedron(j).vertex(k).index()] for k in range(4)])
def check(stage):
    n=actual(tri)
    def vals(s): return {num[ro.index(s)] for num,ro in zip(n,rows) if s in ro}
    assert (vals('land.work')==vals('clone.child')) == (stage!='arch')
    e,={physical_edge(tri,rows,t,'clone.child','clone.parent').index() for t,ro in enumerate(rows) if 'clone.child' in ro}
    assert tri.edge(e).degree()==2
    father={num[ro.index('B')] for num,ro in zip(n,rows) if {'B','oldU+'}<=set(ro)}
    assert vals('clone.parent')==father
    old,={physical_edge(tri,rows,t,'land.work','land.spent').index() for t,ro in enumerate(rows) if 'land.work' in ro}
    assert tri.edge(old).degree()==2 and old!=e
    q,=vals('oldevent1.Q0');spent,=vals('land.spent')
    connection,=[ed for ed in tri.edges() if {ed.vertex(j).index() for j in (0,1)}=={q,spent}]
    assert connection.index() not in (old,e)
    assert tri.isSphere()
    print(dict(stage=stage,cells=tri.size(),parent=vals('clone.parent'),
               child=vals('clone.child'),old_marker_foot=vals('land.work')),flush=True)
check('arch')
for k in (1,3):
    tri,rows=switch_at(tri,rows,arms,k,marked=True)
    check('first'+str(k))
from verify_refined_opposite_page import fold_page
tri,rows,_=fold_page(tri,rows,arms,2,working_source=True);check('opposite')

from verify_split_connector_temporal_graft import opposite_shield
ends,strips=opposite_shield(tri,rows,arms,2)
check('opposite shield')
vertices=actual(tri)
def one(label):
    result,={num[row.index(label)] for num,row in zip(vertices,rows) if label in row}
    return result
chain=[one(tag) for tag in ('oldevent1.Q0','land.spent','clone.child','clone.parent')]
assert len(set(chain))==4
working_even=exact(rows,('B0','U+',*arms[0][:2]))
assert vertices[working_even][rows[working_even].index('B0')]==chain[2]
# add_front emits its working strip first; the second strip carries archived fringes.
live_odd_strip,spent_odd_strip=strips
assert vertices[live_odd_strip[1]][rows[live_odd_strip[1]].index('B')]==chain[3]
assert vertices[spent_odd_strip[1]][rows[spent_odd_strip[1]].index('B')]!=chain[3]
print(dict(Q_to_backing_chain=chain,working_even=chain[2],working_odd=chain[3]),flush=True)
