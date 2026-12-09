"""Expose both retired base witnesses as actual stations on the C5 rim."""
from verify_doubled_fan_pair_merger import replace_patch
from verify_open_pair_bridge import physical_edge
from verify_refined_opposite_page import class_zero, fold_page


def promote(tri, cells, p, q, tip, path):
    ring = [*path, tip]
    expected = {frozenset((p,q,a,b)) for a,b in zip(ring,ring[1:]+ring[:1])}
    support = [i for i,row in enumerate(cells) if frozenset(row) in expected]
    assert len(support) == 6
    edge = physical_edge(tri,cells,support[0],p,q)
    assert {occ.tetrahedron().index() for occ in edge.embeddings()} == set(support)
    new = [[s,tip,a,b] for s in (p,q) for a,b in zip(path,path[1:])]
    tri,cells,_ = replace_patch(tri,cells,support,new)
    assert tri.isSphere()
    return tri,cells


def check(widths):
    tri,names,paths = class_zero(widths,reduce=True)
    for n in range(2,len(paths),2):
        tri,names,_ = fold_page(tri,names,paths,n,reduce=True)
    start = tri.size()
    old = [[tri.tetrahedron(i).vertex(j).index() for j in range(4)]
           for i in range(tri.size())]
    def true(i,name):
        return old[i][names[i].index(name)]
    def arm(path,ending,tag):
        u,v = (path[-2:] if ending else path[:2])
        station = v if ending else u
        found = {}
        for pole,time in [('A',tag+'+'),('C',tag+'-')]:
            i, = [i for i,row in enumerate(names) if set(row)=={pole,time,u,v}]
            found.update((z,true(i,z)) for z in (pole,time,station))
        i, = [i for i,row in enumerate(names) if {u,v,'A'}<=set(row)
              and any(z.startswith('D') for z in row)]
        owner = true(i,next(z for z in names[i] if z.startswith('D')))
        return found[station], [found[z] for z in ('A',tag+'+','C',tag+'-')], owner
    charts = []
    for left,right,tag in ((0,2,'U'),(1,3,'V')):
        x,end,d = arm(paths[left],True,tag)
        y,other,e = arm(paths[right],False,tag)
        assert end==other
        a,up,c,um = end
        b, = {z for row in old if {up,x,y}<=set(row) for z in row if z not in {a,up,x,y}}
        h, = {z for i,row in enumerate(old) if {a,x,y}<=set(row)
              and any(n.startswith('H') for n in names[i]) for z in row if z not in {a,x,y}}
        k, = {z for i,row in enumerate(old) if {h,a,y}<=set(row)
              and sum(n.startswith('H') for n in names[i])==2
              for z in row if z not in {h,a,y}}
        charts.append((x,y,d,e,h,k,[a,up,b,um,c]))
    cells = old
    for x,y,d,e,h,k,path in charts:
        tri,cells = promote(tri,cells,x,y,h,path)
        tri,cells = promote(tri,cells,h,y,k,path)
        a,up,b,um,c = path
        def one(*sites):
            hits = [i for i,row in enumerate(cells) if set(row)==set(sites)]
            assert len(hits)==1,(sites,hits)
            return hits[0]
        for l,r in ((x,h),(h,k),(k,y)):
            for u,v in zip(path,path[1:]):
                one(u,v,l,r)
        cap = one(h,k,a,c)
        assert physical_edge(tri,cells,cap,h,k).degree()==5
        for marker,owner,neighbours in [(h,d,(x,k)),(k,e,(h,y))]:
            source = one(marker,owner,a,c)
            for pole,time in ((a,up),(c,um)):
                radial = physical_edge(tri,cells,source,marker,pole).index()
                for z in neighbours:
                    i = one(marker,pole,time,z)
                    assert physical_edge(tri,cells,i,marker,pole).index()==radial
            assert tri.tetrahedron(source).adjacentTetrahedron(cells[source].index(owner)).index()==cap
    return dict(initial=start,final=tri.size(),guarded_parities=len(charts))


if __name__=='__main__':
    print(check([3,7,4,5,11,8,5,9]))
