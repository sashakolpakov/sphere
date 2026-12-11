"""Trace the true m+1 triangles from each released owner loop to a private cuff."""

from collections import defaultdict

from verify_folded_rear_meridian_seam import fixture, refill
from verify_short_middle_meridian_pillow import short_middle
from verify_local_meridian_fan_edits import R


def annulus(mesh, fixed):
    rows={}
    for t in mesh.tetrahedra():
        if not t.description().startswith('material '): continue
        a,ti,ui,vi,other=map(int,t.description().split()[1:])
        rows[a]=t,ti,ui,vi,other
    material=([2,3,4,5],[7,8,9,0])
    loop=fixed.edge(3)  # local edge 1--2.
    owner=fixed.vertex(1)
    assert loop.vertex(0)==owner==loop.vertex(1)
    for order in material:
        triangles=[rows[a][0].triangle(rows[a][4]) for a in order]
        leaf=rows[order[0]][0].vertex(rows[order[0]][2])
        assert leaf==rows[order[-1]][0].vertex(rows[order[-1]][3])
        # This is the particular pivot triangle of the true seam, with either
        # physical bank endpoint. The other face from the same cone pair has
        # a different third vertex.
        closing=[f for f in mesh.triangles() if loop in [f.edge(i) for i in range(3)]
                 and [f.vertex(i).index() for i in range(3)].count(leaf.index())==1
                 and [f.vertex(i).index() for i in range(3)].count(owner.index())==2]
        assert len(closing)==1
        triangles.extend(closing)
        assert len({f.index() for f in triangles})==len(order)+1
        incidence=defaultdict(list)
        links=defaultdict(lambda:defaultdict(list))
        for f in triangles:
            half={}
            for j in range(3):
                edge=f.edge(j)
                incidence[edge.index()].append(f.index())
                em=f.edgeMapping(j)
                for pos in (0,1):
                    half[j,em[pos]]=(edge.index(),pos)
            for k in range(3):
                a,b=[half[j,k] for j in range(3) if j!=k]
                lk=links[f.vertex(k).index()]
                lk[a].append(b);lk[b].append(a)
        rim=[rows[a][0].edge(R.Edge3.edgeNumber[rows[a][2]][rows[a][3]]).index()
             for a in order]
        boundaries={e for e,side in incidence.items() if len(side)==1}
        assert boundaries==set(rim)|{loop.index()}
        assert set(map(len,incidence.values()))=={1,2}
        # The marked true cuff is simple; its vertices and the one loop vertex
        # all have an interval link in this embedded physical subcomplex.
        for lk in links.values():
            assert sum(len(z)==1 for z in lk.values())==2
            assert all(len(z)<=2 for z in lk.values())
            seen=set();todo=[next(iter(lk))]
            while todo:
                u=todo.pop()
                if u not in seen: seen.add(u);todo.extend(lk[u])
            assert seen==set(lk)
        assert len(links)-len(incidence)+len(triangles)==0


if __name__=='__main__':
    for h,depth in ((1,0),(2,5),(3,20),(5,50)):
        tri,e=fixture(h,archive_depth=depth,mark_terminal_rim=True)
        e=short_middle(tri,e,h+1)
        refill(tri,e,h,check_rear_copies=annulus)
    print('8 physical five-triangle peripheral annuli, including the green slit tip on each cuff')
