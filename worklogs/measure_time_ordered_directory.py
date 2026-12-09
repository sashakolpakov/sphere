"""Physical occurrence implementation of the time-ordered directory router.

Parents are actual triangle occurrences. Every old tetrahedron persists.
Helper daughters are found from their physical radial components.
"""
import argparse
import json
import random
import time
from collections import Counter,deque
from pathlib import Path

from measure_multipole_permutation_slits import Complex, EDGE
from verify_interleaved_two_hub_reset import ed, occurrence_split


def radial(c, roots, ref):
    t,a,b=ref
    return roots[6*t+EDGE[tuple(sorted((a,b)))]]


def pillow(c, axis_ref, first_face, second_face, native=False):
    """Insert between two actual pages of one physical edge."""
    i,a,b=axis_ref
    core=(c.cells[i][a],c.cells[i][b])
    names=[];pages=[]
    for t,f in (first_face,second_face):
        vertices={v for j,v in enumerate(c.cells[t]) if j!=f}
        assert set(core)<=vertices
        names.append(next(iter(vertices-set(core))))
        pages.append(min((t,f),c.mates[t][f]))
    assert len(set(core+tuple(names)))==4 and pages[0]!=pages[1]
    x,y=[j for j in range(4) if j not in (a,b)]
    state=(i,a,b,x,y);begin=state;sectors=[];incoming=[]
    while True:
        i,a,b,x,y=state
        sectors.append(i);incoming.append(min((i,y),c.mates[i][y]))
        j,f=c.mates[i][x]
        state=(j,c.cells[j].index(core[0]),c.cells[j].index(core[1]),
               c.cells[j].index(c.cells[i][y]),f)
        if state==begin:break
        assert len(sectors)<=len(c.cells)
    banks=[]
    for page in pages:
        j=incoming.index(page)
        pair=(page,c.mates[page[0]][page[1]])
        banks.append((next(f for f in pair if f[0]==sectors[j]),
                      next(f for f in pair if f[0]==sectors[j-1])))
    if native:
        tri=c.regina()
        # Native indices are selected by physical triangle, not true name.
        axis=ed(tri,*axis_ref)
        index={em.simplex().triangle(em.vertices()[3]).index():j
               for j,em in enumerate(axis.embeddings())}
        cuts=[index[tri.tetrahedron(t).triangle(f).index()]
              for t,f in (first_face,second_face)]
        assert tri.zeroTwoMove(axis,*cuts) and tri.isSphere()
    for pair in banks:
        for t,f in pair:c.mates[t][f]=None
    t=len(c.cells)
    c.cells.extend([core+tuple(names)]*2)
    c.mates.extend([[None]*4,[None]*4])
    c.attach((t,3),banks[0][0]);c.attach((t+1,3),banks[0][1])
    c.attach((t,2),banks[1][1]);c.attach((t+1,2),banks[1][0])
    c.attach((t,0),(t+1,0));c.attach((t,1),(t+1,1))
    c.cached=None
    if native:assert c.regina().isoSig()==tri.isoSig()
    return t


class Node:
    def __init__(self,ref,parent=None):
        self.ref=ref;self.parent=parent


class Directory:
    def __init__(self,n,native=False,policy='assigned'):
        assert n>=2
        self.c=Complex(2*n)
        self.n=n;self.native=native;self.p=self.c.U;self.policy=policy
        self.root=Node((0,0,1))
        self.active={a:Node((a,0,2),(a,3)) for a in range(2*n)}
        self.nodes=[self.root]+list(self.active.values())
        self.birth={a:0 for a in range(2*n)}|{self.c.A:1,self.c.B:0}
        self.data=[];self.promotions=0;self.depths=[]
        self.contact_fallbacks=0
        self.reference=self.c.link_table(self.c.V)
        self.refresh()

    def refresh(self):
        self.roots=self.c.components()
        self.by_edge={radial(self.c,self.roots,node.ref):node for node in self.nodes}
        assert len(self.by_edge)==len(self.nodes)

    def name(self,node):
        t,a,b=node.ref
        assert self.c.cells[t][a]==self.p
        return self.c.cells[t][b]

    def parent(self,node):
        t,f=node.parent;own=self.name(node)
        others=[j for j in range(4) if j!=f and self.c.cells[t][j] not in (self.p,own)]
        assert len(others)==1
        p=self.c.cells[t].index(self.p)
        assert radial(self.c,self.roots,(t,p,self.c.cells[t].index(own)))==radial(self.c,self.roots,node.ref)
        result=self.by_edge[radial(self.c,self.roots,(t,p,others[0]))]
        assert self.birth[self.name(result)]>self.birth[own]
        return result

    def validate(self):
        for node in self.nodes:
            if node is not self.root:self.parent(node)
        assert self.root.parent is None
        assert self.c.link_table(self.c.V)==self.reference

    def promote(self,site):
        if self.policy=='contact':
            return self.promote_contact(site)
        if self.policy=='monotone':
            graph=self.c.atlas()[2][self.p]
            start=radial(self.c,self.roots,self.active[site].ref)
            goal=radial(self.c,self.roots,self.root.ref)
            queue=deque([start]);previous={start:None}
            while queue and goal not in previous:
                h=queue.popleft()
                age=self.birth[self.name(self.by_edge[h])]
                for child,face in graph[h]:
                    if (child in self.by_edge and child not in previous
                        and self.birth[self.name(self.by_edge[child])]>age):
                        previous[child]=(h,face);queue.append(child)
            assert goal in previous
            # Install the selected actual path as the parent chain.
            current=goal
            while previous[current] is not None:
                child,face=previous[current]
                self.by_edge[child].parent=face;current=child
        chain=[self.active[site]]
        while chain[-1] is not self.root:
            chain.append(self.parent(chain[-1]))
            assert len(chain)<=len(self.nodes)
        self.depths.append(len(chain)-1);chain.reverse()
        for h,child in zip(chain[1:-1],chain[2:]):
            assert self.parent(h) is self.root and self.parent(child) is h
            t=pillow(self.c,h.ref,h.parent,child.parent,self.native)
            child.parent=(t,1)
            self.nodes.remove(h)
            self.nodes.extend((Node((t,0,1),(t,3)),Node((t+1,0,1),(t+1,3))))
            self.refresh();self.promotions+=1
            if self.native:self.validate()
        assert self.parent(self.active[site]) is self.root

    def promote_contact(self,site):
        """BFS through physical contacts, rejecting repeated true names.

        One visited path per physical direction is kept, so this is a
        heuristic, not a claim to optimize the rainbow-path problem.
        The assigned chain is a certified fallback.
        """
        graph=self.c.atlas()[2][self.p];names=self.c.names(self.p)
        start=radial(self.c,self.roots,self.active[site].ref)
        goal=radial(self.c,self.roots,self.root.ref)
        queue=deque([start]);previous={start:None};used={start:frozenset((site,))}
        while queue and goal not in previous:
            h=queue.popleft()
            for child,face in graph[h]:
                if child not in previous and names[child] not in used[h] and names[child]!=self.c.V:
                    previous[child]=(h,face);used[child]=used[h]|{names[child]};queue.append(child)
        if goal not in previous:
            self.contact_fallbacks+=1;self.policy='assigned'
            try:return self.promote(site)
            finally:self.policy='contact'
        edges=[];current=goal
        while previous[current] is not None:
            child,face=previous[current];edges.append((current,child,face));current=child
        self.depths.append(len(edges))
        if len(edges)==1:
            self.active[site].parent=edges[0][2];return
        chain=[self.root]
        for _,direction,(t,f) in edges:
            if direction in self.by_edge:node=self.by_edge[direction]
            else:
                vertices=self.c.cells[t]
                node=Node((t,vertices.index(self.p),vertices.index(names[direction])))
            chain.append(node)
        chain[1].parent=edges[0][2]
        for i,(h,child) in enumerate(zip(chain[1:-1],chain[2:]),start=1):
            if h not in self.nodes:self.nodes.append(h)
            if child not in self.nodes:self.nodes.append(child)
            self.refresh()
            assert self.parent(h) is self.root
            t=pillow(self.c,h.ref,h.parent,edges[i][2],self.native)
            child.parent=(t,1)
            one,two=Node((t,0,1),(t,3)),Node((t+1,0,1),(t+1,3))
            name=self.name(h)
            if self.active.get(name) is h:self.active[name]=one
            self.nodes.remove(h);self.nodes.extend((one,two))
            self.refresh();self.promotions+=1
            if self.native:self.validate()
        assert self.parent(self.active[site]) is self.root

    def pair(self,a,b):
        self.promote(a);self.promote(b)
        first,second=self.active[a],self.active[b];old=self.root
        t=pillow(self.c,old.ref,first.parent,second.parent,self.native)
        self.data.append((t,2,3,a,b))
        left,right=Node((t,0,1)),Node((t+1,0,1))
        self.nodes.remove(old);self.nodes.extend((left,right))
        self.nodes.remove(first);self.nodes.remove(second)
        del self.active[a],self.active[b]
        self.refresh()
        lr=radial(self.c,self.roots,left.ref);rr=radial(self.c,self.roots,right.ref)
        spent=radial(self.c,self.roots,(t,0,2))
        tree=[(lr,spent,(t,3)),(spent,rr,(t+1,3))]
        frames=self.c.frames(self.p,tree)
        if self.native:tri=self.c.regina()
        before=len(self.c.cells)
        name=self.c.slit(self.p,tree,'directory-new-root')
        if self.native:
            occurrence_split(tri,[],(0,0),face_frames=frames)
            assert tri.isoSig()==self.c.regina().isoSig() and tri.isSphere()
        self.birth[name]=len(self.data)+1
        self.refresh()
        for node in (left,right):
            edge=radial(self.c,self.roots,node.ref);found=[]
            for cell in range(before,len(self.c.cells)):
                vertices=self.c.cells[cell]
                if {self.p,self.name(node),name}<=set(vertices):
                    p=vertices.index(self.p);h=vertices.index(self.name(node))
                    if radial(self.c,self.roots,(cell,p,h))==edge:
                        f=next(j for j in range(4) if vertices[j] not in (self.p,self.name(node),name))
                        found.append((cell,f))
            assert found;node.parent=found[0]
        cell=before;vertices=self.c.cells[cell]
        self.root=Node((cell,vertices.index(self.p),vertices.index(name)))
        self.nodes.append(self.root);self.refresh();self.validate()
        assert len(self.c.cells)==8*self.n+6*len(self.data)+2*self.promotions

    def inverse(self):
        roots=self.c.components();seen=set();pairs=[]
        for t,a,b,x,y in self.data:
            edge=radial(self.c,roots,(t,a,b))
            assert edge not in seen;seen.add(edge)
            assert self.c.cells[t][a:b+1]==(x,y)
            pairs.append((self.c.cells[t][a],self.c.cells[t][b]))
        assert not self.active
        if self.native:
            tri=self.c.regina()
            assert tri.isSphere() and tri.countVertices()==self.c.next_vertex
        return pairs


def run(n,seed=0,order='input',native=False,policy='assigned'):
    rng=random.Random(seed);permutation=list(range(n));rng.shuffle(permutation)
    pairs=[(a,n+permutation[a]) for a in range(n)]
    if order=='random':rng.shuffle(pairs)
    router=Directory(n,native,policy);start=time.monotonic();per_query=[]
    for a,b in pairs:
        old=router.promotions;router.pair(a,b)
        per_query.append(router.promotions-old)
    # No chronological order on the marked DATA edges is needed.
    assert sorted(router.inverse())==sorted(pairs)
    return dict(n=n,seed=seed,order=order,native=native,policy=policy,
                promotions=router.promotions,promotions_per_pair=router.promotions/n,
                tetrahedra=len(router.c.cells),max_initial_depth=max(router.depths),
                contact_fallbacks=router.contact_fallbacks,
                promotion_histogram=dict(sorted(Counter(per_query).items())),
                seconds=round(time.monotonic()-start,4))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n',type=int,nargs='+',default=[4,16,32,64])
    parser.add_argument('--seeds',type=int,default=1)
    parser.add_argument('--native',action='store_true')
    parser.add_argument('--order',choices=['input','random'],default='input')
    parser.add_argument('--policy',choices=['assigned','monotone','contact'],default='assigned')
    parser.add_argument('--output',type=Path)
    args=parser.parse_args();records=[]
    for n in args.n:
        for seed in range(args.seeds):
            result=run(n,seed,args.order,args.native,args.policy);records.append(result)
            print(json.dumps(result),flush=True)
            if args.output:args.output.write_text(json.dumps(records,indent=2)+'\n')
