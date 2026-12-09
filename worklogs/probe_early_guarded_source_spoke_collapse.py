"""Test the degree-four packet source spoke before any pooling history."""
from verify_open_strip_hub_split import build
from verify_doubled_fan_pair_merger import join_named
import regina as R

t,rows,boundary,paths=build([3,1,1,4],True,classes=[0,1,1,0])
pending={face:[occ] for face,occ in boundary.items()}
passive=[]
exterior=[['P','M',a,b] for path in paths for a,b in zip(path,path[1:])]
exterior += [['P','W','M',x] for x in ('v0','v4')]
for row in exterior:
    i=t.size();t.newTetrahedron();rows.append(row)
    if row[:2]==['P','M']: passive.append(i)
    for f in range(4):pending.setdefault(tuple(sorted(row[:f]+row[f+1:])),[]).append((i,f))
for pair in pending.values():
    assert len(pair)==2;join_named(t,rows,*pair)
ref={z:(i,j) for i,row in enumerate(rows) for j,z in enumerate(row)}
def vertex(z):
    i,j=ref[z];return t.tetrahedron(i).vertex(j)
tid,sid=vertex('T').index(),vertex('v2').index()
spoke,=[e for e in t.edges() if {e.vertex(j).index() for j in (0,1)}=={tid,sid}]
doomed={em.simplex().index() for em in spoke.embeddings()}
assert not doomed.intersection(passive)
print('SPOKE',spoke.degree(),t.hasCollapseEdge(spoke))
print('STAR',[rows[i] for i in sorted(doomed)])
passive_objects=[t.tetrahedron(i) for i in passive]
passive_maps={(i,f):(tet.adjacentTetrahedron(f),tet.adjacentGluing(f))
              for i,tet in enumerate(passive_objects) for f in range(4)
              if tet.adjacentTetrahedron(f).index() not in doomed}
old=t.size()
if '--factor' in __import__('sys').argv:
    keep={z:next((t.tetrahedron(i),j) for i,row in enumerate(rows)
                for j,x in enumerate(row) if x==z and i not in doomed)
          for z in ('T','v2','W0')}
    def vi(z):
        tet,j=keep[z];return tet.vertex(j).index()
    def ee(a,b):
        return next(e for e in t.edges()
                    if {e.vertex(j).index() for j in (0,1)}=={vi(a),vi(b)})
    us=ee('W0','v2')
    assert us.degree()==2 and t.has20(us)
    assert t.move20(us)
    spoke=ee('T','v2')
    assert spoke.degree()==2 and t.hasCollapseEdge(spoke)
    print('FACTOR',dict(first_move='2-to-0 at U-s',remaining_spoke_degree=2))
if t.hasCollapseEdge(spoke):
    assert t.collapseEdge(spoke)
    assert t.size()==old-4 and t.isValid() and t.isSphere()
    for (i,f),(mate,perm) in passive_maps.items():
        assert passive_objects[i].adjacentTetrahedron(f)==mate
        assert passive_objects[i].adjacentGluing(f)==perm
    print('COLLAPSED',dict(size=t.size(),sphere=True,passive_cells_preserved=True,
                           passive_untouched_face_maps=len(passive_maps)))
