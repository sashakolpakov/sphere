"""Decode an unmodified sequence of proper path pillows from its marked lower link disk."""

from collections import Counter,defaultdict
from itertools import combinations,permutations

from verify_local_meridian_fan_edits import R
from verify_sparse_private_handle_schedules import schedule


def check_disk(faces):
    edges=Counter(tuple(sorted(e)) for f in faces for e in combinations(f,2))
    assert all(len(f)==3 for f in faces) and set(edges.values())=={1,2}
    verts=set().union(*faces)
    assert len(verts)-len(edges)+len(faces)==1
    boundary=defaultdict(set)
    for (a,b),n in edges.items():
        if n==1:
            boundary[a].add(b);boundary[b].add(a)
    assert all(len(adj)==2 for adj in boundary.values())
    return boundary


def lower_disk(mesh,rows,n):
    w=mesh.tetrahedron(rows['mount 0']).vertex(1)
    link=w.buildLink();inc=w.buildLinkInclusion();radial={};faces=set()
    include={(rows[f'mount {i}'],1) for i in range(n)}
    include.update((q,0) for name,q in rows.items() if name.startswith('lower-pillow '))
    for face in link.triangles():
        te=mesh.tetrahedron(inc.tetImage(face.index()));p=inc.facetPerm(face.index())
        vertices=frozenset(face.vertex(j).index() for j in range(3))
        if (te.index(),p[3]) in include:
            assert vertices not in faces
            faces.add(vertices)
        for j in range(3):
            edge=te.edge(R.Edge3.edgeNumber[p[3]][p[j]])
            radial[edge.index()]=face.vertex(j).index()
    assert len(faces)==len(include)
    boundary=check_disk(faces)
    # The original mount rim edges occur in their fixed cyclic order. A
    # queried site acquires two boundary edges through a new boundary point.
    cuts={}
    def point(i,j):
        t=mesh.tetrahedron(rows[f'mount {i}'])
        return radial[t.edge(R.Edge3.edgeNumber[1][j]).index()]
    for i in range(n):
        a,b=point((i-1)%n,3),point(i,2)
        if a!=b:
            x,=boundary[a]&boundary[b];cuts[i]=x
    assert len(set(cuts.values()))==len(cuts)
    assert len(boundary)==n+2*len(cuts)
    return faces,cuts


def rollback(faces,cuts,red_order,n):
    reading=[]
    for red in reversed(red_order):
        x=cuts[red]
        incident=[f for f in faces if x in f]
        assert len(incident)==2
        b,=set.intersection(*(set(f)-{x} for f in incident))
        star={f for f in faces if b in f}
        link=defaultdict(set)
        for f in star:
            u,v=f-{b};link[u].add(v);link[v].add(u)
        assert all(len(adj)==2 for adj in link.values())
        circle=[x,min(link[x])]
        while True:
            third,=link[circle[-1]]-{circle[-2]}
            if third==x:break
            assert third not in circle
            circle.append(third)
        assert len(circle)==len(star)==len(link) and len(circle)%2==0
        h=len(circle)//2
        partner,=[j for j,q in cuts.items() if q==circle[h]]
        reading.append(partner)
        del cuts[red],cuts[partner]
        merge=dict(zip(circle[1:h],circle[:h:-1],strict=True))
        left=faces-star
        faces={frozenset(merge.get(v,v) for v in f) for f in left}
        assert len(faces)==len(left)
        cuts={j:merge.get(q,q) for j,q in cuts.items()}
        check_disk(faces)
    assert not cuts and len(faces)==n
    centre,=set.intersection(*(set(f) for f in faces))
    assert centre not in check_disk(faces)
    return tuple(reversed(reading))


def check(n,reds,greens):
    sphere,rows,_,lengths=schedule(n,reds,greens,verify_links=False,track_lower_disk=True)
    faces,cuts=lower_disk(sphere,rows,n)
    assert len(faces)==n+2*sum(lengths)
    decoded=rollback(faces,cuts,[r+3 for r in reds],n)
    assert decoded==tuple(greens)
    return len(faces),lengths


if __name__=='__main__':
    for greens in permutations((32,38,45)):
        print(greens,*check(52,(1,10,19),greens),flush=True)
