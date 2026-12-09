"""One two-edge retired packet with interior coarse source and guard walls."""
from verify_open_strip_hub_split import build
from verify_doubled_fan_pair_merger import join_named
import regina as R


def check():
    lengths=[3,1,1,4];classes=[0,1,1,0]
    t,rows,boundary,paths=build(lengths,True,classes=classes)
    initial=t.size();source='v2';guards={'v0','v1','v3','v4'}
    pending={face:[occ] for face,occ in boundary.items()}
    exterior=[['P','M',a,b] for path in paths for a,b in zip(path,path[1:])]
    exterior += [['P','W','M',x] for x in ('v0','v4')]
    for row in exterior:
        i=t.size();t.newTetrahedron();rows.append(row)
        for f in range(4):pending.setdefault(tuple(sorted(row[:f]+row[f+1:])),[]).append((i,f))
    for pair in pending.values():
        assert len(pair)==2;join_named(t,rows,*pair)
    refs={z:(i,j) for i,row in enumerate(rows) for j,z in enumerate(row)}
    def vertex(z):
        i,j=refs[z];return t.tetrahedron(i).vertex(j)
    ti,si=vertex('T').index(),vertex(source).index()
    spokes=[ed for ed in t.edges() if {ed.vertex(j).index() for j in (0,1)}=={ti,si}]
    assert len(spokes)==1 and spokes[0].degree()==4
    assert all(source not in path for path,c in zip(paths,classes) if c==0)
    assert all(path[0] in guards and path[-1] in guards for path,c in zip(paths,classes) if c==0)
    a,u=vertex('P').index(),vertex('W0').index()
    au=[ed for ed in t.edges() if {ed.vertex(j).index() for j in (0,1)}=={a,u}]
    assert len(au)==1
    assert au[0].degree()==sum(size for size,c in zip(lengths,classes) if c==0)+4+2
    working=[ed for ed in t.edges() if {ed.vertex(j).index() for j in (0,1)}=={vertex('W').index(),u}]
    assert len(working)==1 and working[0].degree()==4 and t.hasCollapseEdge(working[0])
    assert t.isValid() and t.isOrientable() and t.isSphere()
    print(dict(tetrahedra=t.size(),source_spoke_degree=spokes[0].degree(),working_radial_degree=au[0].degree(),
               source_outside_surviving_intervals=True,surviving_ends_are_guards=True,clean_working_edge=True))


if __name__=='__main__':check()
