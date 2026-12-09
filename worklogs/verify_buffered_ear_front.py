"""Occurrence-level eight-tetrahedron clean-front pillow at an enlarged switch."""
from verify_doubled_fan_pair_merger import join_named
from verify_open_pair_bridge import physical_edge, mate, face_sign


def add_front(tri,rows,p,ends,neighbours,q,sides,source_names=None,return_cells=False):
    facets = {}
    signs = set()
    for k,(a,b) in enumerate(zip(p,p[1:])):
        for j,(station,nbr) in enumerate(zip(ends,neighbours)):
            i, = [i for i,row in enumerate(rows) if set(row)=={a,b,station,nbr}]
            big = (i,rows[i].index(nbr))
            direction = [a,b,station] if j==0 else [b,a,station]
            signs.add(face_sign(tri,rows,big,direction))
            facets[k,j] = (big,mate(tri,big))
    assert len(signs)==1
    for big,small in facets.values():
        i,f=big
        tri.tetrahedron(i).unjoin(f)
    assert tri.isValid() and tri.isBall()
    rims = []
    for side in (0,1):
        strip=[]
        for k,(a,b) in enumerate(zip(p,p[1:])):
            i=tri.size();tri.newTetrahedron();rows.append([a,b,*ends]);strip.append(i)
            for j in (0,1):
                join_named(tri,rows,(i,3-j),facets[k,j][side])
        for k in range(len(p)-2):
            join_named(tri,rows,(strip[k],0),(strip[k+1],1))
        rims.append(strip)
    for end,facet in ((0,1),(-1,0)):
        join_named(tri,rows,(rims[0][end],facet),(rims[1][end],facet))
    assert tri.isSphere()
    if return_cells:
        return rims
    def rail(i):
        return physical_edge(tri,rows,i,p[1],p[2])
    ghosts = [(rail(i).index(),rail(i).degree()) for i,row in enumerate(rows)
              if {q,p[1],p[2]}<=set(row)]
    page_edges = [[(rail(old[bank][0]).index(),rail(old[bank][0]).degree()) for old in sides[0]]
                  for bank in (0,1)]
    return dict(page_UB_edges_by_bank=page_edges,tetrahedra=tri.size(),live_UB=(rail(rims[0][1]).index(),rail(rims[0][1]).degree()),
                small_UB=(rail(rims[1][1]).index(),rail(rims[1][1]).degree()),Q_UB_corners=sorted(set(ghosts)))


if __name__=='__main__':
    from verify_private_switch_page_ears import check
    for live in (False,True):
        result=check([3,7,4,5,11,8,5,9],front=True,guard=True,star_live=live)
        small,large=result['page_UB_edges_by_bank']
        assert small[0]==small[1] and small[0][1]==2
        assert large[0]!=large[1]
        assert large[int(live)]==result['small_UB']
        print(result)
