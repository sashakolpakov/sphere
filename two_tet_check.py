"""Certify the 1- and 2-tetrahedron obstruction for every embedded edge sublink."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from face_pairing_census import dual_pairing_reps, perms, triangulation_code


def reduce(w, cyclic=False):
    stack=[]
    for x in w:
        if stack and stack[-1] == -x: stack.pop()
        else: stack.append(x)
    if cyclic:
        while len(stack)>1 and stack[0]==-stack[-1]:
            stack=stack[1:-1]
    return stack

def inv(w): return [-a for a in reversed(w)]

def dual(g):
    n=len(g)//4
    # Choose a dual spanning tree. Remaining face pairs give dual 1-cell generators.
    ids={}
    verts=[0]
    rank=0
    for t in verts:
        for f in range(4):
            u,p=g[4*t+f]
            if (t,f) in ids: continue
            if u not in verts:
                verts.append(u); k=0
            else: rank+=1; k=rank
            ids[t,f]=k;ids[u,p[f]]=-k
    seen=set(); ret=[]
    for t in range(n):
        for a,b in combinations(range(4),2):
            if (t,a,b) in seen:continue
            x,y,z=t,a,b
            f=next(i for i in range(4) if i not in [a,b])
            rel=[]
            while (x,y,z) not in seen:
                seen.add((x,y,z))
                w=ids[x,f]
                if w:rel.append(w)
                u,p=g[4*x+f]
                x=u; y,z=sorted([p[y],p[z]])
                f=6-y-z-p[f]
            ret.append(((t,a,b),reduce(rel,True)))
    return rank,ret

def simplify(gens, rels):
    rels=[reduce(w,True) for w in rels]
    while True:
        rels=[w for w in rels if w]
        for w in sorted(rels,key=len):
            singles=[(i,x) for i,x in enumerate(w) if sum(abs(y)==abs(x) for y in w)==1]
            if singles: break
        else: return gens,rels
        i,x=singles[0]
        replacement=inv(w[i+1:]+w[:i])
        if x<0:replacement=inv(replacement)
        gens=[y for y in gens if y!=abs(x)]
        rels.remove(w)
        rels=[reduce([s for t in eq for s in (replacement if t==abs(x) else inv(replacement) if t==-abs(x) else [t])],True) for eq in rels]


class Classes:
    def __init__(self):
        self.parent = {}

    def find(self, x):
        y = self.parent.setdefault(x, x)
        if y != x:
            self.parent[x] = self.find(y)
        return self.parent[x]

    def join(self, x, y):
        self.parent[self.find(x)] = self.find(y)


def topology(g):
    n = len(g)//4
    corners, ends = Classes(), Classes()
    for f, (u,p) in enumerate(g):
        t = f//4
        tri = [i for i in range(4) if i != f%4]
        for i in tri:
            corners.join((t,i), (u,p[i]))
        for i,j in combinations(tri,2):
            ends.join((t,i,j), (u,p[i],p[j]))
            ends.join((t,j,i), (u,p[j],p[i]))
    vertices = [corners.find((t,i)) for t in range(n) for i in range(4)]
    link_faces = Counter(vertices)
    link_vertices = {}
    for t in range(n):
        for i,j in combinations(range(4),2):
            ij,ji = ends.find((t,i,j)),ends.find((t,j,i))
            if ij == ji:
                return
            link_vertices.setdefault(vertices[4*t+i],set()).add(ij)
            link_vertices.setdefault(vertices[4*t+j],set()).add(ji)
    if any(2*len(link_vertices[v])-f!=4 for v,f in link_faces.items()):
        return
    return vertices


def tetrahedron_orientations(g):
    assigned={0:0}
    queue=[0]
    for t in queue:
        for u,p in g[4*t:4*t+4]:
            parity = sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2
            wanted=assigned[t]^(1-parity)
            if u not in assigned:
                assigned[u]=wanted
                queue.append(u)
            elif assigned[u]!=wanted:
                return False
    return True


def rational_rank(rows, width):
    rows=[list(map(Fraction,w)) for w in rows]
    used=0
    for j in range(width):
        k=next((k for k in range(used,len(rows)) if rows[k][j]),None)
        if k is None:
            continue
        rows[k],rows[used]=rows[used],rows[k]
        for i in range(used+1,len(rows)):
            ratio=rows[i][j]/rows[used][j]
            rows[i]=[x-ratio*y for x,y in zip(rows[i],rows[used])]
        used+=1
    return used


def check(n):
    seen=set()
    totals=Counter()
    high=Counter()
    for pairs in dual_pairing_reps(n):
        opts=[[p for p in perms if p[a%4]==b%4] for a,b in pairs]
        for choice in product(*opts):
            g=[None]*(4*n)
            for (a,b),p in zip(pairs,choice):
                g[a]=b//4,p
                g[b]=a//4,tuple(p.index(i) for i in range(4))
            vs=topology(g)
            if vs is None: continue
            code=triangulation_code(g,True)
            if code in seen:continue
            seen.add(code)
            orientable=tetrahedron_orientations(g)
            totals[orientable,'triangulations']+=1
            rank,edges=dual(g)
            for mask in range(1<<len(edges)):
                degs=Counter()
                rels=[]
                for i,((t,a,b),w) in enumerate(edges):
                    if mask>>i&1:
                        degs[vs[4*t+a]]+=1
                        degs[vs[4*t+b]]+=1
                    else:
                        rels.append(w)
                if any(deg!=2 for deg in degs.values()):continue
                totals[orientable,'links']+=1
                gens,rels=simplify(list(range(1,rank+1)),rels)
                rows=[[w.count(x)-w.count(-x) for x in gens] for w in rels]
                b1=len(gens)-rational_rank(rows,len(gens))
                if b1>=2:
                    renamed={x:i+1 for i,x in enumerate(gens)}
                    presentation=tuple(tuple(renamed[abs(x)]*(1 if x>0 else -1) for x in w) for w in rels)
                    high[orientable,b1,len(gens),presentation]+=1
    print(n,totals,high)


if __name__=='__main__':
    for n in [1,2]:check(n)
