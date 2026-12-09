"""Assemble three disjoint passive windows and the marked short central switch."""
from verify_doubled_fan_pair_merger import replace_patch,join_named
from verify_open_pair_bridge import initial,switch,occurrence,pass_pillow,disk_inflate,mate,sector_component,physical_edge
from verify_private_disposable_passive_chart import chart
from verify_second_open_strip_split import graft
from verify_forced_switch_port_order import exact,actual


def central_chart():
    """Return the folded, midpoint-subdivided sphere before the outer transverse cut.

    The retained path inside the middle window has two half-edges based at the
    two copies of m0. Its exterior endpoint is u; tests can install an actual
    older receipt on u outside these windows.
    """
    tri,rows,paths=initial([12,2,5,2,5,2,13,5])
    J=[paths[2][-2],*paths[3],paths[4][1]]
    l,g,r=J[1:4]; I=paths[0][-4:-1]+sum([v[:-1] for v in paths[1:6]],[])+paths[6][:4]
    p=['A','u','b','v','C']
    old={exact(rows,('A','C',a,b)) for a,b in zip(I,I[1:])}
    new=[[a,b,c,d] for a,b in zip(p,p[1:]) for c,d in zip(I,I[1:])]
    new += [[s,*f] for s in (I[0],I[-1]) for f in [('A','u','C'),('u','b','v'),('u','v','C')]]
    tri,rows,_=replace_patch(tri,rows,old,new)
    for j in (1,5):
        Z=[paths[j-1][-2],*paths[j],paths[j+1][1]]
        cut={exact(rows,(a,b,c,d)) for a,b in zip(p,p[1:]) for c,d in zip(Z,Z[1:])}
        fill=[['A','C',c,d] for c,d in zip(Z,Z[1:])]
        fill += [[s,*f] for s in (Z[0],Z[-1]) for f in [('A','u','C'),('u','b','v'),('u','v','C')]]
        tri,rows,_=replace_patch(tri,rows,cut,fill)
    old={exact(rows,(a,b,c,d)) for a,b in zip(p,p[1:]) for c,d in zip(J,J[1:])}
    template,n,_=chart([J],True,pillow=True)
    tri,rows,_=graft(tri,rows,old,template,n)
    fi=occurrence(tri,rows,['A',l,r],'U+')
    fo=occurrence(tri,rows,['A',l,r],'L0')
    switch(tri,rows,fi,fo,'A',l)
    nat=occurrence(tri,rows,['C',l,r],'U-')
    oth=mate(tri,nat)
    remove=[nat[0],oth[0]]
    new=[]
    for i in remove:
        for a in ('C',l,r):
            new.append(['mn']+[v for v in rows[i] if v!=a])
    tri,rows,_=replace_patch(tri,rows,remove,new)
    def constpage(tag):
        ans=[]
        for side in (('C',l),(l,r),(r,'C')):
            slots=[]
            for i,rr in enumerate(rows):
                if {tag,*side}<=set(rr):
                    j=next(j for j,n in enumerate(rr) if n not in {tag,*side})
                    slots.append((i,j))
            assert len(slots)==2 and mate(tri,slots[0])==slots[1]
            slots.sort(key=lambda z:('U-' if tag=='mn' else 'L0') not in rows[z[0]])
            ans.append(slots)
        return ans
    sides=[constpage(tag) for tag in ('mn','m0')]
    for pg in sides:
        for (i,f),_ in pg:tri.tetrahedron(i).unjoin(f)
    assert tri.isBall()
    comp=sector_component(tri,rows,sides[0][0][0][0],'C',l)
    if sides[1][0][0][0] not in comp:
        for s in sides[1]: s.reverse()
    for a,b in zip(*sides):
        for k in (0,1):join_named(tri,rows,a[k],b[k],{'mn':'m0'})
    assert tri.isSphere()
    for j in (1,5):
        a,b=paths[j][0],paths[j][-1]
        ends=pass_pillow(tri,rows,a,b)
        for pole,opp,sgn in [('A','C','+'),('C','A','-')]:
            switch(tri,rows,occurrence(tri,rows,(pole,a,b),'U'+sgn),(ends[0],rows[ends[0]].index(opp)),pole,a)
    from verify_stellar_marked_page_fold import marked_fold
    from verify_dummy_chain_disk import star_edge
    axis=disk_inflate(tri,rows,['B2',l,r,'B4'])
    i=exact(rows,('A','U+',*paths[2][-2:]))
    live=tri.tetrahedron(i).vertex(rows[i].index(l)).index()
    tri,rows,info=marked_fold(tri,rows,axis,l,r,'B2','B4',live,prefix='cent.')
    tri,rows=star_edge(tri,rows,tri.edge(info['ub_edges'][1]))
    return tri,rows,paths,I,J
