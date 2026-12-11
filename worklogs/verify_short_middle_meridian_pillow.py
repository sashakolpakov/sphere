"""Archive a long middle link on a parallel edge and fold the short front seam."""

from verify_folded_rear_meridian_seam import fixture, refill
from verify_local_meridian_fan_edits import join


def short_middle(tri,edge,h,*,genus=1):
    em=list(edge.embeddings()); m=len(em)
    ordered=[[e.vertices()[k] for k in range(4)] for e in em]
    if m>1 and em[0].tetrahedron().adjacentTetrahedron(ordered[0][2])!=em[1].tetrahedron():
        for p in ordered:
            p[2],p[3]=p[3],p[2]
    assert all(em[j].tetrahedron().adjacentTetrahedron(ordered[j][2])==em[j+1].tetrahedron() for j in range(m-1))
    pos=(h-1,m-h+1)
    assert 0<=pos[0]<pos[1]<=m
    def side(j,before,tip):
        t=j-1 if before else j
        if t<0 or t>=m:
            return None
        perm=ordered[t]
        labels=[None]*4
        labels[perm[0]],labels[perm[1]]='c','d'
        on,off=(3,2) if before else (2,3)
        labels[perm[on]]=tip
        labels[perm[off]]='other'
        return em[t].tetrahedron(),labels,perm[off]
    banks={}
    for j,lab in zip(pos,('L','R'),strict=True):
        before,after=side(j,True,lab),side(j,False,lab)
        if before and after:
            assert before[0].adjacentTetrahedron(before[2])==after[0]
            before[0].unjoin(before[2])
        banks[lab]=(before,after)
    pillow={}
    for bank in ('top','archive'):
        for lab in ('L','R'):
            pillow[bank,lab]=tri.newTetrahedron(),['c','d','S',lab]
    for bank in ('top','archive'):
        a,la=pillow[bank,'L']; b,lb=pillow[bank,'R']
        join((a,la,3),(b,lb,3))
    for lab in ('L','R'):
        a,la=pillow['top',lab]; b,lb=pillow['archive',lab]
        for side_face in (0,1):
            join((a,la,side_face),(b,lb,side_face))
        before,after=banks[lab]
        top,archive=(before,after) if lab=='L' else (after,before)
        if top:
            join((a,la,2),top)
        join((b,lb,2),archive)
    top_edge=pillow['top','L'][0].edge(0)
    archive_edge=pillow['archive','L'][0].edge(0)
    assert top_edge.index()!=archive_edge.index()
    assert top_edge.isBoundary() and not archive_edge.isBoundary()
    assert top_edge.degree()==2*h
    assert archive_edge.degree()==m-2*h+4
    assert tri.isValid() and tri.isOrientable() and tri.recogniseHandlebody()==genus
    return top_edge


if __name__=='__main__':
    for h,depth in ((1,0),(2,5),(3,20),(5,50)):
        base,_=fixture(h,False,depth)
        tri,edge=fixture(h,archive_depth=depth)
        old_middle=edge.degree()-2*h+1
        assert old_middle==5+2*depth
        old=tri.size()
        e=short_middle(tri,edge,h)
        assert tri.size()==old+4
        middle,final=refill(tri,e,h,require_folded=False)
        assert middle==1
        assert final-old==4-2*h
        assert final-base.size()==4
        print(f'height {h}, original middle {old_middle}: {base.size()} -> {old} -> {tri.size()} -> {final}')
        # Move the same pillow one angular slot farther back on both sides,
        # leaving the two occurrences of the common owner visible to the fold.
        tri,edge=fixture(h,archive_depth=depth)
        e=short_middle(tri,edge,h+1)
        middle,final=refill(tri,e,h,check_rear_copies=True)
        assert middle==3 and final-base.size()==6
        print(f'  Retained terminal-owner copies are distinct and adjacent in the surviving pole link; net +6.')
