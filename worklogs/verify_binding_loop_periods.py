"""Compute mod-two linking periods of the archived AQ loop."""
from verify_global_guard_rail import tri,rs,p,r,w,z,qn,physical_edge,R,actual
from collections import defaultdict
anchor=next(t for t,row in enumerate(rs) if {'A',qn}<=set(row));e=physical_edge(tri,rs,anchor,'A',qn)
assert e.isLoop()
a=e.vertex(0).index()
def mod2_link(tri,e):
    # Column echelon with witness faces, over F2.
    piv={}
    for face in tri.triangles():
        mask=0;faces=1<<face.index()
        for i in range(3):mask^=1<<face.edge(i).index()
        while mask:
            k=mask.bit_length()-1
            if k not in piv:
                piv[k]=(mask,faces);break
            m,f=piv[k];mask^=m;faces^=f
    mask=1<<e.index();F=0
    while mask:
        k=mask.bit_length()-1;m,f=piv[k];mask^=m;F^=f
    a=e.vertex(0).index();num=actual(tri);remaining={(t,h) for t,row in enumerate(num) for h,x in enumerate(row) if x!=a}
    phi={}
    while remaining:
        s=remaining.pop();phi[s]=0;todo=[s]
        while todo:
            t,i=todo.pop();tt=tri.tetrahedron(t);x=phi[t,i]
            for f in range(4):
                if f==i:continue
                g=(tt.adjacentTetrahedron(f).index(),tt.adjacentGluing(f)[i]);val=x^((F>>tt.triangle(f).index())&1)
                if g in phi:assert val==phi[g];continue
                assert g in remaining;remaining.remove(g);phi[g]=val;todo.append(g)
    co={}
    for k in tri.edges():
        if any(k.vertex(i).index()==a for i in (0,1)):continue
        vals={phi[em.simplex().index(),em.vertices()[0]]^phi[em.simplex().index(),em.vertices()[1]] for em in k.embeddings()}
        assert len(vals)==1
        co[k.index()]=vals.pop()
    return co,F
co,F=mod2_link(tri,e)
num=actual(tri); labels=defaultdict(set)
for t,row in enumerate(rs):
    for j,s in enumerate(row):labels[num[t][j]].add(s)
def name(v):return '/'.join(sorted(labels[v]))
def classify(v):
    roles=labels[v]
    if any(x.startswith('T') for x in roles): return 'T'
    if any(x.startswith(('V','U')) for x in roles):return 'hub'
    if any(x.startswith('B') for x in roles):return 'B'
    if any(x.startswith('event') for x in roles):return 'marked'
    if any(x.startswith('x') for x in roles):return 'cut'
    if any(x.startswith('H') for x in roles):return 'H'
    if roles=={'C'}:return 'C'
    return 'other'
def find(kinds, allowed_edge=lambda e:True):
    edges=[ed for ed in tri.edges() if ed.index() in co and allowed_edge(ed) and all(classify(ed.vertex(j).index()) in kinds for j in range(2))]
    adj=defaultdict(list)
    for ed in edges:
        x,y=(ed.vertex(j).index() for j in range(2));adj[x].append((y,ed.index()));adj[y].append((x,ed.index()))
    colour={};ancestry={};nonzero=[]
    for x in adj:
        if x in colour:continue
        colour[x]=0;ancestry[x]=None;todo=[x]
        while todo:
            u=todo.pop(0)
            for v,ix in adj[u]:
                cv=colour[u]^co[ix]
                if v in colour:
                    if cv!=colour[v]:nonzero.append((u,v,ix))
                    continue
                colour[v]=cv;ancestry[v]=(u,ix);todo.append(v)
    def trace(p):
        verts=[p];eds=[]
        while ancestry[p] is not None:
            p,k=ancestry[p];verts.append(p);eds.append(k)
        return verts,eds
    paths=[]
    for x,y,k in nonzero:
        left,le=trace(x);right,re=trace(y);v=next(z for z in left if z in right)
        ii=left.index(v);jj=right.index(v)
        vertices=left[:ii+1]+right[:jj][::-1]
        edgeword=le[:ii]+re[:jj][::-1]+[k]
        paths.append((len(vertices),[name(x) for x in vertices],edgeword))
    print('C',kinds,len(edges),len(nonzero),sorted(paths)[:2])
    return paths
all_roles={'T','hub','B','cut','C','H','marked','other'}
graphs=find(all_roles)
assert len(graphs)==2 and all(915 in path[-1] for path in graphs)
assert not find(all_roles,lambda candidate:candidate.index()!=915)
offchart=tri.edge(915)
assert offchart.degree()==1 and {name(offchart.vertex(i).index()) for i in (0,1)}=={'C',w}
spanning,=[f for f in tri.triangles() if (F>>f.index())&1]
bounds=[spanning.edge(i).index() for i in range(3)]
assert len(set(bounds))==2 and bounds.count(e.index())==1
print(dict(faces=F.bit_count(),eligible_edges=len(co),isolated_spoke=offchart.index()))
# The unique Cw tetrahedron is a parameter join [C,w] * [A,Q]. Its two
# end-cones at A and Q are identified pointwise on [C,w].
t=offchart.embedding(0).simplex().index()
tt=tri.tetrahedron(t);row=rs[t]
assert set(row)=={'A',qn,'C',w}
ia,iq,ic,iw=(row.index(x) for x in ('A',qn,'C',w))
perm=tt.adjacentGluing(ia)
assert tt.adjacentTetrahedron(ia).index()==t and perm[ia]==iq
assert perm[ic]==ic and perm[iw]==iw
assert tt.triangle(ic)!=tt.triangle(iw)
assert physical_edge(tri,rs,t,'A','C')==physical_edge(tri,rs,t,qn,'C')
assert physical_edge(tri,rs,t,'A',w)==physical_edge(tri,rs,t,qn,w)
assert len({physical_edge(tri,rs,t,'A','C').index(), physical_edge(tri,rs,t,'A',w).index(), e.index()})==3
