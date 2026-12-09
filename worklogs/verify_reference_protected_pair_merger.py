"""Keep the two old fringe edges as actual degree-two marked parallels."""
from collections import defaultdict
import regina as R
from verify_doubled_fan_pair_merger import initial,join_named,replace_patch,labels_after_identifications


def outside_ear(tri,rows,i,up,b,z,x):
    tet=tri.tetrahedron(i)
    ends=[]
    for corner in (z,x):
        f=rows[i].index(corner)
        out=tet.adjacentTetrahedron(f).index()
        g=tet.adjacentGluing(f)[f]
        ends.append((f,out,g))
        tet.unjoin(f)
    s=tri.size()
    for _ in range(2):
        tri.newTetrahedron()
        rows.append([up,b,z,x])
    for f,out,g in ends:
        missing=rows[i][f]
        ff=rows[s].index(missing)
        join_named(tri,rows,(i,f),(s,ff))
        join_named(tri,rows,(s+1,ff),(out,g))
    for corner in (up,b):
        ff=rows[s].index(corner)
        join_named(tri,rows,(s,ff),(s+1,ff))
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()


def check(widths):
    tri,rows,e,f=initial(*widths)
    original=tri.size()
    a,be,bf,up,um='A','Be','Bf','Up','Um'
    z,x=e[-2:]
    y,w=f[:2]
    faces=[[be,z,x],[a,z,x],[a,x,y],[a,y,w],[bf,y,w]]
    wanted={frozenset([u,*t]) for u in (up,um) for t in faces}
    removed=[i for i,row in enumerate(rows) if frozenset(row) in wanted]
    assert len(removed)==10
    for pole,l,r in ((be,z,x),(bf,y,w)):
        ear=[i for i in removed if set(rows[i])=={up,pole,l,r}]
        assert len(ear)==1
        outside_ear(tri,rows,ear[0],up,pole,l,r)
    assert tri.size()==original+4
    cycle=[be,z,a,w,bf,y,x]
    star=[[up,um,l,r] for l,r in zip(cycle,cycle[1:]+cycle[:1])]
    tri,rows,ids=replace_patch(tri,rows,removed,star)
    tri.tetrahedron(ids[0]).unjoin(3)
    tri.tetrahedron(ids[4]).unjoin(3)
    join_named(tri,rows,(ids[0],3),(ids[3],2),{be:bf})
    join_named(tri,rows,(ids[4],3),(ids[6],2),{bf:be})
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    rows,names=labels_after_identifications(tri,rows)
    assert names[be]==names[bf] and len(set(names.values()))==len(names)-1
    b,a,up,um,z,x,y,w=[names[p] for p in (be,a,up,um,z,x,y,w)]
    c=max(names.values())+1
    caps=[]
    for guard,loop in ((c,[b,z,a,w]),(c+1,[b,y,x])):
        caps.extend([[u,guard,l,r] for l,r in zip(loop,loop[1:]+loop[:1]) for u in (up,um)])
    tri,rows,_=replace_patch(tri,rows,ids,caps)
    assert tri.isSphere() and tri.size()==original+8
    index=defaultdict(list)
    for i,row in enumerate(rows):
        index[frozenset(row)].append(i)
    def edge(i,p,q):
        row=rows[i]
        return tri.tetrahedron(i).edge(R.Edge3.edgeNumber[row.index(p)][row.index(q)])
    for l,r in ((z,x),(y,w)):
        occ=index[frozenset((up,b,l,r))]
        assert len(occ)==2
        first=edge(occ[0],l,r)
        assert first.index()==edge(occ[1],l,r).index() and first.degree()==2
    path=[names[p] for p in e[:-1]]+[c]+[names[p] for p in f[1:]]
    radial={}
    for u in (up,um):
        for pole in (a,b):
            word=[]
            for l,r in zip(path,path[1:]):
                occ=index[frozenset((u,pole,l,r))]
                assert len(occ)==1
                word.append(edge(occ[0],u,pole).index())
            radial[(u,pole)]=word
    for pair in ((um,b),(up,a),(um,a)):
        assert len(set(radial[pair]))==1
    positive=radial[(up,b)]
    cuts=[path[i] for i in range(1,len(positive)) if positive[i]!=positive[i-1]]
    assert cuts==[z,w] and len(set(positive))==3
    short_rail=positive[path.index(c)-1]
    around=set()
    for i,row in enumerate(rows):
        if up in row and b in row and edge(i,up,b).index()==short_rail:
            assert edge(i,up,b).degree()==6
            around.add(frozenset(v for v in row if v not in (up,b)))
    hexagon=[z,c,w,y,c+1,x]
    assert around=={frozenset((l,r)) for l,r in zip(hexagon,hexagon[1:]+hexagon[:1])}
    return dict(widths=widths,old=original,new=tri.size(),marked_degrees=(2,2),positive_breaks=len(cuts),short_rail_degree=len(around))


if __name__=='__main__':
    print(check((7,14)))
