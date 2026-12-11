"""Grow a single true supporting pole by triangular pillows and native 0-2 moves."""

from collections import defaultdict, deque
from itertools import pairwise
from random import Random

from verify_folded_rear_meridian_seam import triangulation
from verify_local_meridian_fan_edits import R, join


def check(n, rng, extra):
    order=list(range(n))
    facets=[]
    while len(order)>3:
        j=rng.randrange(len(order))
        facets.append((order[j-1],order[j],order[(j+1)%len(order)]))
        order.pop(j)
    facets.append(tuple(order))
    front='front'; pole='pole'
    cells=[]; tree=defaultdict(list); original={}
    for j,face in enumerate(facets):
        centre=('branch',j)
        for a,b in pairwise((*face,face[0])):
            edge=('e',min(a,b),max(a,b))
            path=[centre,*[('mid',j,edge,t) for t in range(extra)],edge]
            for x,y in pairwise(path):
                tree[x].append(y);tree[y].append(x)
                original[frozenset((x,y))]=len(cells)
                cells.extend(([front,x,y,a],[front,x,y,b]))
    # Put a real front bank edge on the end of each branch.
    banks=[]
    for a in range(n):
        b=(a+1)%n
        x=('e',min(a,b),max(a,b))
        tree[x].append(b)
        tree[b].append(x)
        banks.append((x,b))
    tri,_=triangulation(cells)
    witnesses={v:(t,i) for t,cell in enumerate(cells) for i,v in enumerate(cell)}
    def vertex(v):
        t,i=witnesses[v]
        return tri.tetrahedron(t).vertex(i).index()
    def outer():
        names={vertex(v):v for v in witnesses}
        return {frozenset(names[face.vertex(i).index()] for i in range(3)) for face in tri.triangles() if face.isBoundary()}
    before=outer()
    root=('branch',0)
    seed=tree[root][0]
    want_edges={frozenset((x,y)) for x in tree for y in tree[x]}
    def grow(v,qname):
        # Freeze one initial material triangle for each physical tree edge.
        # New pillows never delete an original tetrahedron.
        byid={vertex(x):x for x in tree}
        ports={}
        for tt in tri.tetrahedra():
            actual=[tt.vertex(i).index() for i in range(4)]
            if vertex(v) not in actual:
                continue
            vi=actual.index(vertex(v))
            for a,b in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3)):
                if actual[a] not in byid or actual[b] not in byid:
                    continue
                key=frozenset((byid[actual[a]],byid[actual[b]]))
                if key in want_edges:
                    ports[key]=(tt.index(),vi,a,b,6-vi-a-b)
        ti,vi,ai,bi,oi=ports[frozenset((root,seed))]
        t=tri.tetrahedron(ti); mate=t.adjacentTetrahedron(oi); gl=t.adjacentGluing(oi); other=gl[oi]
        # Use corner numbers for the three material corners, which are stable
        # even if a parallel edge has the same two true endpoint names.
        cap=(vi,ai,bi,'fresh')
        loc=list(range(4)); ml=[None]*4
        for old in range(4):
            ml[gl[old]]=old
        t.unjoin(oi)
        p,q=tri.newTetrahedron(),tri.newTetrahedron()
        for k in range(3):
            join((p,cap,k),(q,cap,k))
        join((p,cap,3),(t,loc,oi))
        join((q,cap,3),(mate,ml,other))
        witnesses[qname]=p.index(),3
        seen={root,seed}
        queue=deque((x,u) for x in (root,seed) for u in tree[x] if u not in seen)
        while queue:
            x,y=queue.popleft()
            assert x in seen and y not in seen
            tj,vi,ai,bi,oi=ports[frozenset((x,y))]
            t=tri.tetrahedron(tj)
            xi=ai if t.vertex(ai).index()==vertex(x) else bi
            vt=t.edge(R.Edge3.edgeNumber[vi][xi])
            right=t.triangle(oi)
            request=None; anchor=None
            for emb in vt.embeddings():
                for side_num in (2,3):
                    tr=emb.tetrahedron().triangle(emb.vertices()[side_num])
                    if tr==right:
                        request=(emb,side_num)
                    if {tr.vertex(i).index() for i in range(3)}=={vertex(v),vertex(x),vertex(qname)}:
                        anchor=(emb,side_num)
            assert anchor and request and tri.move02(*anchor,*request)
            seen.add(y)
            queue.extend((y,u) for u in tree[y] if u not in seen)
        assert tri.isValid() and tri.isOrientable() and tri.isBall()
        assert before==outer()
        vp=[e for e in tri.edges() if {e.vertex(0).index(),e.vertex(1).index()}=={vertex(v),vertex(qname)}]
        assert len(vp)==1 and vp[0].degree()==2*(len(seen)-1)
        for x in seen:
            dirs=[e for e in tri.edges() if {e.vertex(0).index(),e.vertex(1).index()}=={vertex(v),vertex(x)}]
            assert len(dirs)==len(tree[x])
            for d in dirs:
                assert any(vertex(qname) in [e.tetrahedron().vertex(e.vertices()[k]).index() for k in (2,3)] for e in d.embeddings())
    grow(front,pole)
    initial=len(cells)
    assert tri.size()==initial+2*(len(tree)-1)
    grow(pole,'next')
    assert tri.size()==initial+4*(len(tree)-1)
    for x,y in banks:
        target={vertex(front),vertex(x),vertex(y)}
        ff=next(f for f in tri.triangles() if f.isBoundary() and {f.vertex(k).index() for k in range(3)}==target)
        t=ff.embedding(0).tetrahedron()
        ids=[t.vertex(k).index() for k in range(4)]
        assert set(ids)==target | {vertex(pole)}
        rear=t.adjacentTetrahedron(ids.index(vertex(front)))
        assert {rear.vertex(k).index() for k in range(4)}=={vertex(x),vertex(y),vertex(pole),vertex('next')}
    return len(tree)-1


if __name__=='__main__':
    rng=Random(342)
    sizes=[check(n,rng,k) for n,k in ((3,0),(7,0),(9,2),(24,0),(27,1))]
    print(f'{len(sizes)} unchanged-boundary three-balls, tree lengths {sizes}')
