"""Build both sides of a simultaneous split on a branched link tree."""

from collections import defaultdict
from itertools import combinations, pairwise
from random import Random

from verify_distinct_pole_seam import ball


def check(n, rng, subdivisions):
    order=list(range(n))
    faces=[]
    while len(order)>3:
        j=rng.randrange(len(order))
        faces.append((order[j-1],order[j],order[(j+1)%len(order)]))
        order.pop(j)
    faces.append(tuple(order))
    old, new = [], []
    incident=defaultdict(list)
    rear=[]
    tree_edges=0
    def tip(i):
        return ('new',i)
    for j,face in enumerate(faces):
        centre=('branch',j)
        new.append((centre,*(tip(i) for i in face)))
        for a,b in pairwise((*face,face[0])):
            edge=('edge',min(a,b),max(a,b))
            incident[edge].append(j)
            path=[centre,*[('subdivision',j,edge,t) for t in range(subdivisions)],edge]
            for x,y in pairwise(path):
                tree_edges+=1
                new.append((x,y,tip(a),tip(b)))
                for z in (a,b):
                    triangle=(z,x,y)
                    rear.append(triangle)
                    old.append(('source',*triangle))
                    new.append((tip(z),*triangle))
    assert len(new)-len(old)==tree_edges+n-2
    def front(cells):
        counts=defaultdict(int)
        for cell in cells:
            for face in combinations(cell,3):
                counts[frozenset(face)]+=1
        assert max(counts.values())<=2
        return {f for f,num in counts.items() if num==1}-{frozenset(f) for f in rear}
    rear_faces={frozenset(f) for f in rear}
    oldfront=front(old)
    newfront=front(new)
    assert oldfront.isdisjoint(rear_faces) and len(oldfront)==2*n
    expected={frozenset(tip(i) for i in face) for face in faces}
    for edge,js in incident.items():
        if len(js)==1:
            _,a,b=edge
            expected.add(frozenset((edge,tip(a),tip(b))))
            expected.update(frozenset((edge,z,tip(z))) for z in (a,b))
    assert newfront==expected
    ball(old)
    ball(new)
    return tree_edges


if __name__=='__main__':
    rng=Random(2047)
    tests=edges=0
    for n in (3,5,12,25,48):
        for extra in (0,1,3):
            edges+=check(n,rng,extra)
            tests+=1
    print(f'{tests} branching link trees with {edges} tree edges; {2*tests} native ball checks')
