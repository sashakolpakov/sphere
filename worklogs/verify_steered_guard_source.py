"""Check a physical alternative source disk and its old-loop bank custody."""
from itertools import combinations
from collections import defaultdict
import regina as R

from verify_data_side_binding_arch import data_arch_options, p, l, r, w, qn
from verify_global_guard_rail import register_r, actual, physical_edge, exact, replace_patch

oldtri, raw = data_arch_options[1]
tri = R.Triangulation3(oldtri)
rs = [row[:] for row in raw]
rear = exact(rs, ('A','C',l,r))
num = actual(tri); z = 'pending_Z'
new_rows = [[z]+rs[rear][:j]+rs[rear][j+1:] for j in range(4)]
code = {name:num[rear][j] for j,name in enumerate(rs[rear])}
code[z] = tri.countVertices()
tri,_,_ = replace_patch(tri,num,[rear],[[code[x] for x in row] for row in new_rows])
rs = [row for i,row in enumerate(rs) if i!=rear]+new_rows
global_edge = register_r(tri,rs,z)
ems = list(tri.edge(global_edge).embeddings())
work = exact(rs,('A','U+',r,w))
num = actual(tri)
dw = num[work][rs[work].index(w)]
ar = num[work][rs[work].index(r)]
A = num[work][rs[work].index('A')]
dormant, = {num[t][row.index(r)] for t,row in enumerate(rs) if {r,qn}<=set(row)}
link = [num[em.simplex().index()][em.vertices()[2]] for em in ems]
pattern = [dw,A,dormant,A,dw,ar]
begin, = [j for j in range(len(link)) if (link+link)[j:j+len(pattern)] == pattern]
end = begin+len(pattern)-1
assert end <= len(ems)

def outer_star(tri,rows,tets,faces):
    # In each supported tetrahedron cone from its own interior point; on the
    # selected old facets first cone from their physical face centre. Preserve
    # original flags even when a tetrahedron has repeated vertex/edge images.
    faceids={(t,f):tri.tetrahedron(t).triangle(f).index() for t in range(tri.size()) for f in range(4)}
    tets=set(tets)|{t for (t,f),k in faceids.items() if k in faces}
    new=R.Triangulation3(); charts=[]; printed=[];boundary={};internal={}
    for t,row in enumerate(rows):
        children=[]
        if t in tets:
            for f in range(4):
                old=[v for v in range(4) if v!=f]
                h=faceids[t,f]
                base=[old] if h not in faces else [[f'face{h}',*old[:k],*old[k+1:]] for k in range(3)]
                children.extend(([f'cell{t}',*part],f) for part in base)
        else:children=[(list(range(4)),None)]
        for chart,f in children:
            i=new.size();new.newTetrahedron();charts.append(chart)
            printed.append([row[k] if isinstance(k,int) else k for k in chart])
            for j in range(4):
                face=tuple(chart[:j]+chart[j+1:]);key=frozenset(face)
                if f is None or j==0:
                    boundary[t,(j if f is None else f),key]=(i,j);continue
                if (t,key) in internal:
                    a,b=internal.pop((t,key));ut=charts[a]
                    new.tetrahedron(a).join(b,new.tetrahedron(i),R.Perm4(*[j if k==b else chart.index(x) for k,x in enumerate(ut)]))
                else:internal[t,key]=(i,j)
    assert not internal
    for (t,f,key),(i,ff) in boundary.items():
        old=tri.tetrahedron(t);dest=old.adjacentTetrahedron(f).index();perm=old.adjacentGluing(f);g=perm[f]
        if (t,f)>(dest,g):continue
        def tr(a):return perm[a] if isinstance(a,int) else a
        target=frozenset(tr(k) for k in key)
        j,gg=boundary[dest,g,target]
        new.tetrahedron(i).join(ff,new.tetrahedron(j),R.Perm4(*[gg if u==ff else charts[j].index(tr(k)) for u,k in enumerate(charts[i])]))
    assert new.isSphere()
    return new,printed

occ=ems[begin:end]
tets={em.simplex().index() for em in occ}
faceids=[em.simplex().triangle(em.vertices()[3]).index() for em in occ]
assert len(faceids)==len(set(faceids))
walk=[s for em,fi in zip(occ,faceids) for s in (f'face{fi}',f'cell{em.simplex().index()}')]+[r]
assert len(walk)==11
tri,rs=outer_star(tri,rs,tets,faceids)
# Recover individual role flags even in a cell with A=Q, using ordered positions.
from verify_forced_switch_port_order import actual
num=actual(tri)
def select(name,*sides):
    return {num[t][ro.index(name)] for t,ro in enumerate(rs) if {name,*sides}<=set(ro)}
A,=select('A','U+',r,w);C,=select('C','U-',r,w);rw,=select(r,'U+','A',w)
def uv(name):return next(iter(select(name))) if name!=r else rw
path=[uv(name) for name in walk]
assert len({*path,A,C})==len(path)+2
from collections import defaultdict
targets=[(A,C,path[0])]+[(u,v,t) for u in (A,C) for v,t in zip(path,path[1:])]
def queryfaces(tri,num,targets):
    poss=defaultdict(dict)
    for t,ro in enumerate(num):
        for f in range(4):
            nk=frozenset(ro[:f]+ro[f+1:]);face=tri.tetrahedron(t).triangle(f)
            poss[nk][face.index()]=(t,f)
    return [list(poss[frozenset(aa)].values()) for aa in targets]
opts=queryfaces(tri,num,targets)
assert all(opts)
from itertools import combinations
def edge_map(t,f):
    ro=num[t];tt=tri.tetrahedron(t);k=[j for j in range(4) if f!=j]
    return {tuple(sorted((ro[a],ro[b]))):tt.edge(R.Edge3.edgeNumber[a][b]).index() for a,b in combinations(k,2)}
def edgekey(a,b):return tuple(sorted([a,b]))
from verify_forced_switch_port_order import physical_edge,exact
stem=exact(rs,('A','U+',r,w));stc=exact(rs,('C','U-',r,w));sth=next(i for i,ro in enumerate(rs) if {'A','C','H'+p[0][2]}<=set(ro))
fixed={edgekey(A,rw):physical_edge(tri,rs,stem,'A',r).index(),edgekey(C,rw):physical_edge(tri,rs,stc,'C',r).index(),edgekey(A,C):physical_edge(tri,rs,sth,'A','C').index()}
def trace(opts,used):
    if not opts:yield [];return
    first,*others=opts
    for t,f in first:
        add=edge_map(t,f)
        if any(k in used and used[k]!=v for k,v in add.items()):continue
        for tail in trace(others,used|add):yield [(t,f)]+tail
pick,=trace(opts,fixed)
other=p[0][2];ot,=select(other);oh,=select('H'+other)
otherdisk=[(A,C,oh),(A,oh,ot),(C,oh,ot)]
opick,=trace(queryfaces(tri,num,otherdisk),{edgekey(A,C):fixed[edgekey(A,C)]})
print('embedded disk',len(pick))
def cusps(e):return [(em.simplex().index(),list(em.vertices())) for em in e.embeddings()]
from verify_open_pair_bridge import mate
from verify_doubled_fan_pair_merger import join_named
def slit_and_fill(tri,num,oldrows,disks,labels,outer,prefix='new.'):
    # Faces are oriented by coherent local disk orientations after slitting.
    table={};ids={}
    pairs=[]
    for slot in disks:
        ti,f=slot;pair=[slot,mate(tri,slot)];pairs.append(pair)
        vs=frozenset(num[ti][:f]+num[ti][f+1:])
        table[vs]=pair
    for t,f in disks: tri.tetrahedron(t).unjoin(f)
    assert tri.isValid()
    assert tri.isBall()
    # Orient the two old boundary banks by their cyclic sectors around A,C.
    # Determine the local bank by continuing faces across their common
    # *boundary-sphere* edges after the slit, not their true names.
    corner_face={}
    for j,pair in enumerate(pairs):
        for si,(t,f) in enumerate(pair):
            corner_face[tri.tetrahedron(t).triangle(f).index()]=(j,si)
    adj=defaultdict(list)
    for j,pair in enumerate(pairs):
        for si,(t,f) in enumerate(pair):
            for k,edge in edge_map(t,f).items():adj[edge].append((j,si,k))
    cutset={tuple(sorted((v,s))) for v in (A,C) for s in (ot,rw)}
    seen={(0,0)};queue=list(seen)
    while queue:
        u=queue.pop()
        for group in adj.values():
            if group[0][2] in cutset:continue
            if any((j,si)==u for j,si,k in group):
                for j,si,k in group:
                    if (j,si) not in seen:seen.add((j,si));queue.append((j,si))
    assert len(seen)==len(disks)
    for side in (0,1):
        center=1000000+side;trifaces=[]; outs=[]
        for j,pair in enumerate(pairs):
            bank=(0 if (j,0) in seen else 1)^side;t,f=pair[bank]
            tri_face=num[t][:f]+num[t][f+1:];trifaces.append(tri_face);outs.append(pair[bank])
        for face in outer:trifaces.append(face);outs.append(None)
        items=defaultdict(list)
        for face,slot in zip(trifaces,outs):
            row=[center]+list(face);i=tri.size();tri.newTetrahedron();num.append(row)
            oldrows.append([prefix+str(side) if x==center else labels[x] for x in row])
            if slot is not None:join_named(tri,num,(i,0),slot)
            else:ids.setdefault(frozenset(face),[]).append((i,0))
            for f in (1,2,3): items[frozenset(row[:f]+row[f+1:])].append((i,f))
        for kids in items.values():
            x,y=kids;join_named(tri,num,x,y)
    for kids in ids.values():join_named(tri,num,*kids)
    assert tri.isSphere()
    return ids

outer=[(A,ot,rw),(C,ot,rw)]
labels={A:'A',C:'C',rw:r,ot:other,oh:'H'+other}|dict(zip(path[:-1],walk[:-1]))
roots=slit_and_fill(tri,num,rs,pick+opick,labels,outer)
print('repaired pillow',tri.size(),tri.isSphere())
loopset={physical_edge(tri,rs,i,'A',qn).index() for i,row in enumerate(rs) if {'A',qn}<=set(row)}
assert len(loopset)==1 and tri.edge(next(iter(loopset))).degree()==11
num=actual(tri)
loop=tri.edge(next(iter(loopset)))
cid={em.simplex().index() for em in loop.embeddings()}
def current(i,x):return num[i][rs[i].index(x)]
for u in walk[:-1]:
    reaches={current(t,u) for t in cid if u in rs[t]}
    scores=defaultdict(set)
    for t,ro in enumerate(rs):
        if u not in ro or 'C' not in ro:continue
        for label in ('A',qn):
            if label in ro:scores[current(t,u)].add(physical_edge(tri,rs,t,'C',label).index())
    assert len(reaches)<=1
support={i for i,ro in enumerate(rs) if any(x.startswith('cell') or x.startswith('face') for x in ro) and not any(x.startswith('new.') for x in ro)}|cid
todo=list(cid);reached=set(todo)
while todo:
    t=todo.pop()
    for f in range(4):
        j=tri.tetrahedron(t).adjacentTetrahedron(f).index()
        if j in support and j not in reached:reached.add(j);todo.append(j)
directions=set()
for t in reached:
    for label in ('A',qn):
        if label in rs[t] and 'C' in rs[t]:directions.add(physical_edge(tri,rs,t,label,'C').index())
fresh_rails={physical_edge(tri,rs,t,'A','C').index() for t,row in enumerate(rs) if 'new.0' in row or 'new.1' in row if 'A' in row and 'C' in row}
assert len(fresh_rails)==2 and len(directions & fresh_rails)==1
assert tri.isSphere()
print(dict(tetrahedra=tri.size(),source_triangles=len(pick),refined_component=len(reached),
           refined_support=len(support),accessible_new_rails=len(directions & fresh_rails)))
