"""Construct the ribbon donor's interval product and read both boundary port orders."""

from collections import defaultdict
from itertools import permutations
from random import Random

from verify_zero_path_pivots_in_the_mirror_bouquet import mirror_bouquet


def ribbon_surface(order):
    n = len(order)
    if n < 1 or sorted(order) != list(range(n)):
        raise ValueError('Expected a nonempty permutation')
    ports = [(e, 1) for e in sorted(range(n), key=order.__getitem__)]
    ports += [(e, -1) for e in range(n)]
    at = {port:i for i,port in enumerate(ports)}
    center = 4*n
    triangles = [(center, i, (i+1)%(4*n)) for i in range(4*n)]
    bands = []
    for e in range(n):
        a, b = 2*at[e,1], 2*at[e,-1]
        mid0, mid1, hub = center+3*e+1, center+3*e+2, center+3*e+3
        # Each attachment side is oriented oppositely to the same edge of the disk.
        boundary = [a+1, a, mid0, b+1, b, mid1]
        bands.append((a, b, hub))
        triangles.extend((hub,x,y) for x,y in zip(boundary,boundary[1:]+boundary[:1]))
    return triangles,ports,bands


def interval_product(triangles):
    from regina.engine import Perm4, Triangulation3

    nv = 1+max(x for tri in triangles for x in tri)
    tetrahedra = []
    for triangle in triangles:
        a,b,c = sorted(triangle)
        tetrahedra.extend(((a,b,c,c+nv), (a,b,b+nv,c+nv), (a,a+nv,b+nv,c+nv)))
    triangulation = Triangulation3()
    tets = [triangulation.newTetrahedron() for _ in tetrahedra]
    faces = defaultdict(list)
    for t, vertices in enumerate(tetrahedra):
        for k in range(4):
            key = tuple(sorted(x for j,x in enumerate(vertices) if j != k))
            faces[key].append((t,k))
    for incident in faces.values():
        assert len(incident) in (1,2)
        if len(incident) != 2:
            continue
        (t,k),(u,l) = incident
        mapping = [l if j==k else tetrahedra[u].index(x) for j,x in enumerate(tetrahedra[t])]
        tets[t].join(k,tets[u],Perm4(*mapping))
    return triangulation


def check(order):
    triangles,ports,bands = ribbon_surface(order)
    n = len(order)
    edges = defaultdict(list)
    for triangle in triangles:
        for x,y in zip(triangle,triangle[1:]+triangle[:1]):
            edges[tuple(sorted((x,y)))].append((x,y))
    assert all(len(e)==1 or len(e)==2 and e[0]==e[1][::-1] for e in edges.values())
    for i,(name,sign) in enumerate(ports):
        a,b,_ = bands[name]
        assert 2*i==(a if sign==1 else b)
        gap = tuple(sorted(((2*i+1)%(4*n),(2*i+2)%(4*n))))
        assert len(edges[gap])==1
    # The product orientation induces forward disk order at its top, reverse at its bottom.
    originals = [(side,e,sg,role) for side in (0,1) for e,sg in ports for role in ('band','gap')]
    at = {v:i for i,v in enumerate(originals)}
    f,q,w = [],[],[]
    half = 4*n
    for x,(side,e,sign,role) in enumerate(originals):
        f.append(half*side+(x+(1 if side==0 else -1))%half)
        mate = (1-side,e,sign,role) if role=='gap' else (side,e,-sign,role)
        q.append(at[mate])
        w.append(() if role=='gap' else (sign*(e+1),))
    assert (tuple(f),tuple(q),tuple(w))==mirror_bouquet(order)
    product=interval_product(triangles)
    assert product.size()==30*n and product.isValid() and product.isOrientable()
    assert product.countBoundaryComponents()==1
    assert product.boundaryComponent(0).eulerChar()==2-2*n
    h=product.homology()
    assert h.rank()==n and h.countInvariantFactors()==0


if __name__=='__main__':
    rng=Random(732)
    for n in range(1,5):
        for p in permutations(range(n)):
            check(p)
    for n in (7,11,19):
        check(rng.sample(range(n),n))
    print('Verified both signed tables, the product triangulations and boundary genera.')
