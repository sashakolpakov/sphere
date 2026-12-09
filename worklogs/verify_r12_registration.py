#!/usr/bin/env python3
"""R12 face-pairing verification. Edge germs are tetrahedron-local occurrences."""
from itertools import combinations

class DSU:
    def __init__(self, items): self.p = {x:x for x in items}
    def find(self, x):
        if self.p[x] != x: self.p[x] = self.find(self.p[x])
        return self.p[x]
    def join(self, x, y): self.p[self.find(x)] = self.find(y)

def pair(*xs): return tuple(sorted(xs))
T = {}
paths = [('A', ['d','t','m','p','c']), ('B', ['b','m','t','r','a'])]
for rail,path in paths:
    for i,(x,y) in enumerate(zip(path,path[1:])): T[rail+str(i)] = ('u','v',x,y)
T.update(U=('u','r','t','a'), P=('u','pp','t','a'), V=('v','p','m','c'), R=('v','rr','m','c'))
faces = {(k,pair(*f)) for k,vs in T.items() for f in combinations(vs,3)}
edges = DSU((k,pair(*e)) for k,vs in T.items() for e in combinations(vs,2))
verts = DSU((k,v) for k,vs in T.items() for v in vs)
used = set()
def glue(k,l,vs):
    f = pair(*vs)
    assert (k,f) in faces and (l,f) in faces
    assert (k,f) not in used and (l,f) not in used
    used.update([(k,f),(l,f)])
    for e in combinations(f,2): edges.join((k,pair(*e)),(l,pair(*e)))
    for v in f: verts.join((k,v),(l,v))
for rail,path in paths:
    for i in range(3): glue(rail+str(i),rail+str(i+1),('u','v',path[i+1]))
for k,l,f in [('A1','B1','umt'),('A1','B1','vmt'),('B2','U','urt'),
              ('B3','U','ura'),('U','P','uta'),('A2','V','vmp'),
              ('A3','V','vpc'),('V','R','vmc')]: glue(k,l,f)
boundary = faces-used
assert len(T)==12 and len(used)//2==14 and len(boundary)==20
assert len({verts.find(x) for x in verts.p})==12
assert len({edges.find(x) for x in edges.p})==33
swap = dict(zip(['u','v','m','t','b','d','c','a','p','pp','r','rr'],
                ['u','v','t','m','d','b','a','c','pp','p','rr','r']))
by_face = {f:(k,f) for k,f in boundary}
assert len(by_face)==20
fm = {(k,f):by_face[pair(*(swap[x] for x in f))] for k,f in boundary}
assert all(fm[fm[x]]==x for x in boundary)
em, incidence = {}, {}
for k,f in sorted(boundary):
    l,g = fm[k,f]
    for e in combinations(f,2):
        x = edges.find((k,pair(*e)))
        y = edges.find((l,pair(*(swap[v] for v in e))))
        assert x not in em or em[x]==y
        em[x]=y
        incidence.setdefault(x,[]).append((k,f))
assert len(em)==30 and all(len(fs)==2 for fs in incidence.values())
assert all(em[em[x]]==x for x in em)
def edge(k,a,b): return edges.find((k,pair(a,b)))
def label(x):
    k,e=x
    if e==('u','v'): return 'A' if k.startswith('A') else 'B'
    return ''.join(v.replace('pp',"p'").replace('rr',"r'") for v in e)
def face_label(x):
    k,f=x
    if 'u' in f and 'v' in f:
        return ('A' if k.startswith('A') else 'B')+'*'+next(v for v in f if v not in ('u','v'))
    return ''.join(v.replace('pp',"p'").replace('rr',"r'") for v in f)
print('Boundary face pairs, with actual tetrahedron occurrences:')
seen=set()
for x in sorted(boundary):
    if x in seen: continue
    y=fm[x]; seen.update([x,y])
    print(f'  {x[0]}:{face_label(x)} <-> {y[0]}:{face_label(y)}')
print('Boundary edge-germ pairs:')
seen=set()
for x in sorted(em,key=label):
    if x in seen: continue
    y=em[x]; seen.update([x,y])
    print(f'  {label(x)} [{x}] <-> {label(y)} [{y}]')
ports = {'P_rail':edge('A3','u','p'), 'P_support':edge('P','u','pp'),
         'R_rail':edge('B3','v','r'), 'R_support':edge('R','v','rr'),
         'P_source_exit':edge('A3','p','c'), 'P_target_exit':edge('P','pp','a'),
         'R_source_exit':edge('R','rr','c'), 'R_target_exit':edge('B3','r','a')}
for a,b in [('P_rail','P_support'),('R_rail','R_support'),
            ('P_source_exit','P_target_exit'),('R_source_exit','R_target_exit')]:
    assert ports[a]!=ports[b] and em[ports[a]]==ports[b]
    print(f'PORT {a} <-> {b}')
interior = set(edges.find(x) for x in edges.p)-set(em)
assert interior=={edge('A1','m','t'),edge('U','u','r'),edge('V','v','p')}
print('Interior edges:', sorted((label(x),sum(edges.find(y)==x for y in edges.p)) for x in interior))
# Test all four possible equality states of the two registration pairs in an exterior.
# Exterior equivalence is pulled back by em; the symbolic argument covers any exterior.
for p_equal,r_equal in [(False,False),(False,True),(True,False),(True,True)]:
    ext=DSU(em)
    if p_equal: ext.join(ports['P_rail'],ports['P_support'])
    if r_equal: ext.join(ports['R_rail'],ports['R_support'])
    for a,b,expected in [('P_rail','P_support',p_equal),('R_rail','R_support',r_equal)]:
        assert (ext.find(em[ports[a]])==ext.find(em[ports[b]]))==expected
print('PASS: 20 faces, 30 boundary edge germs, three interior edges; port swaps and equality transport.')
