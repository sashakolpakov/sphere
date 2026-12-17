"""Verify the protected triangular returns in an order-two/order-three cusp lift."""
from collections import Counter
from itertools import permutations

from verify_full_wreath_native_doubling import compose, cycles, inverse
from verify_prism_registrations_from_trivalent_maps import signature
from verify_reversing_cycle_registrations import (
    all_reversions,
    assemble,
    group_from_words,
    make_base,
    prism,
    signed_words,
)


def subdivide(faces, face, site):
    i,j,k = face
    faces.remove(face)
    faces.extend(((i,j,site),(j,k,site),(k,i,site)))


def carrier(original):
    initial = 1+max(max(f) for f in original)
    centers = tuple(range(initial,initial+len(original)))
    mids = {}
    faces = []
    ports = []
    for center,face in zip(centers,original):
        side = []
        for i,u in enumerate(face):
            v = face[(i+1)%3]
            key = tuple(sorted((u,v)))
            side.append(mids.setdefault(key,initial+len(original)+len(mids)))
        for i,m in enumerate(side):
            faces.append((center,m,side[(i+1)%3]))
            faces.append((face[i],m,side[i-1]))
            ports.append((center,m))
    extra = max(mids.values())+1
    for v in [*range(initial),*mids.values()]:
        if sum(v in f for f in faces) % 2:
            continue
        face = next(f for f in faces if v in f and not set(centers).intersection(f))
        index = face.index(v)
        face = face[index:]+face[:index]
        # All three new nodes have odd final degree; only v changes old parity.
        anchor,b,c = face
        subdivide(faces,next(f for f in faces if set(f)==set(face)),extra)
        for wedge,name in (((anchor,b,extra),extra+1),((c,anchor,extra),extra+2)):
            old = next(f for f in faces if set(f)==set(wedge))
            subdivide(faces,old,name)
        extra += 3
    darts = sorted((f[i],f[(i+1)%3]) for f in faces for i in range(3))
    name = {e:i for i,e in enumerate(darts)}
    s = tuple(name[v,u] for u,v in darts)
    h = [None]*len(s)
    for f in faces:
        for i,u in enumerate(f):
            h[name[u,f[(i+1)%3]]] = name[u,f[i-1]]
    h = tuple(h)
    assert all(len(c)==3 for c in cycles(compose(s,h)))
    assert all(len(c)%2 for c in cycles(h))
    x = [None]*len(s)
    for cycle in cycles(h):
        v = darts[cycle[0]][0]
        if v in centers:
            continue
        slots = [i for i,e in enumerate(cycle) if darts[e][1] in centers]
        assert not slots or len(slots)==2
        phase = sum(slots)
        for i,e in enumerate(cycle):
            x[e] = cycle[(phase-i)%len(cycle)]
    return h,s,tuple(name[e] for e in ports),x


def check(original):
    a,b = make_base(original)
    h,s,ports,base_x = carrier(original)
    n = len(h)
    edge = tuple(n+s[i] for i in range(n))+s
    back = inverse(h)
    total = passing = 0
    if len(original)==4:
        specs = (spec for spec in all_reversions(list(cycles(a))) if all(l!=r for l,r,_ in spec))
    else:
        polys = list(cycles(a))
        specs = ([(polys[i],polys[len(polys)//2+j],i%3) for i,j in enumerate(order)]
                 for order in permutations(range(len(polys)//2)))
    for spec in specs:
        old,labels,g = assemble(a,spec)
        x = base_x.copy()
        physical = [0]*n
        for i,site in enumerate(ports):
            x[site] = back[ports[old[i]]]
            physical[site] = labels[i]
        x = tuple(x)
        assert compose(x,compose(h,x)) == back
        assert all(s[x[s[site]]] == ports[b[i]] for i,site in enumerate(ports))
        double_p = compose(h,x)+tuple(n+x[i] for i in range(n))
        full = signed_words(edge,double_p,physical+physical)
        reference = signed_words(b,old,labels)
        counted = Counter(signature(w) for w in full if w)
        required = Counter(signature(w) for w in reference if w)
        assert not (required-counted)
        if group_from_words(g,reference).countGenerators()==0:
            assert group_from_words(g,full).countGenerators()==0
            passing += 1
        total += 1
    print(f"Preserved all original cycle words for {total} registrations on {len(original)} triangles, "
          f"including {passing} trivial groups; modular degree {n}.")


if __name__ == '__main__':
    check([(1,2,3),(0,3,2),(0,1,3),(0,2,1)])
    check(prism(4))
