"""Read the first class-zero successor from the explicit five-cycle bridge."""
from collections import defaultdict
from verify_doubled_fan_pair_merger import join_named,replace_patch
from verify_open_pair_bridge import initial,pass_pillow,occurrence,switch,disk_inflate,physical_edge


def check():
    tri,rows,paths=initial([3,7,4,5,11,8,5,9]);x,y=paths[1][0],paths[1][-1]
    p=pass_pillow(tri,rows,x,y)
    for a,other,sign in (('A','C','+'),('C','A','-')):
        switch(tri,rows,occurrence(tri,rows,[a,x,y],'U'+sign),
               (p[0],rows[p[0]].index(other)),a,x)
    ids=disk_inflate(tri,rows,['B0',x,y,'B2'])
    tri.tetrahedron(ids[0]).unjoin(3);tri.tetrahedron(ids[3]).unjoin(3)
    join_named(tri,rows,(ids[0],3),(ids[2],2),{'B0':'B2'})
    join_named(tri,rows,(ids[3],3),(ids[5],2),{'B2':'B0'})
    assert tri.isSphere()
    actual=[[tri.tetrahedron(i).vertex(j).index() for j in range(4)] for i in range(tri.size())]
    def val(i,name): return actual[i][rows[i].index(name)]
    def exact(names):
        hits=[i for i,row in enumerate(rows) if set(row)==set(names)]
        assert len(hits)==1,(names,hits)
        return hits[0]
    e,f=paths[0],paths[2]
    p0=exact(['A','C',*e[:2]]);p1=exact(['A','C',*f[:2]])
    a,c=val(p0,'A'),val(p0,'C'); assert (a,c)==(val(p1,'A'),val(p1,'C'))
    b=val(ids[0],'B0'); up,um=val(ids[0],'U+'),val(ids[0],'U-')
    rim=[]
    for arm in (e,f):
        rr=[]
        for l,r in zip(arm,arm[1:]):
            n=exact(['A','C',l,r]);assert (val(n,'A'),val(n,'C'))==(a,c)
            if not rr:rr.append(val(n,l))
            else:assert rr[-1]==val(n,l)
            rr.append(val(n,r))
        rim.extend(rr)
    replacement=[]
    for k in (1,4):
        xx,yy=val(ids[k],x),val(ids[k],y)
        replacement.extend([[u,b,xx,yy] for u in (up,um)])
    tri,actual,_=replace_patch(tri,actual,ids,replacement)
    assert tri.isSphere()
    cells=defaultdict(list)
    for i,row in enumerate(actual):cells[frozenset(row)].append(i)
    cyc=[a,up,b,um,c]
    for t,v in zip(cyc,cyc[1:]+cyc[:1]):
        edges=set()
        for l,r in zip(rim,rim[1:]):
            ii=cells[frozenset((t,v,l,r))];assert len(ii)==1,(cyc.index(t),l,r,ii)
            edges.add(physical_edge(tri,actual,ii[0],t,v).index())
        assert len(edges)==1,(cyc.index(t),edges)
    return dict(tetrahedra=tri.size(),five_cycle_rim_edges=len(rim)-1,common_rails=len(cyc))


if __name__=='__main__':print(check())
