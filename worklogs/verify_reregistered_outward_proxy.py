from verify_two_lane_outward_transfer import tri,rs,p,l,r,w,q
from verify_forced_switch_port_order import actual,exact,switch_at
from verify_open_pair_bridge import physical_edge
from verify_doubled_fan_pair_merger import replace_patch
from verify_inherited_guard_cleanup import template
from verify_second_open_strip_split import graft
import regina as R

def edge_star(tr, rows, edge, x, y, new_label):
    patch={em.simplex().index() for em in edge.embeddings()}
    out=R.Triangulation3();slots={}; outrows=[]
    for i,row in enumerate(rows):
        for drop in ((x,y) if i in patch else (None,)):
            slots[i,drop]=out.size();out.newTetrahedron();outrows.append([new_label if z==drop else z for z in row])
    for i,tet in enumerate(tr.tetrahedra()):
        for f in range(4):
            nei=tet.adjacentTetrahedron(f).index();perm=tet.adjacentGluing(f);g=perm[f]
            if (i,f)>(nei,g):continue
            def desc(t,f):
                if t not in patch:return [None]
                return [rows[t][f]] if rows[t][f] in (x,y) else [x,y]
            for a,b in zip(desc(i,f),desc(nei,g),strict=True):
                out.tetrahedron(slots[i,a]).join(f,out.tetrahedron(slots[nei,b]),perm)
    for i in patch:
        a,b=rows[i].index(x),rows[i].index(y)
        out.tetrahedron(slots[i,x]).join(b,out.tetrahedron(slots[i,y]),R.Perm4(a,b))
    assert out.isSphere()
    return out,outrows

v='vextra'; idx=exact(rs,('A','U+',r,w))
tri,rs=edge_star(tri,rs,physical_edge(tri,rs,idx,r,w),r,w,v)
hr='H'+r
rs=[[('orig'+hr) if s==hr else s for s in row] for row in rs]
ind=[i for i,row in enumerate(rs) if {'A','C',r}<=set(row)]
n=actual(tri);code=tri.countVertices();cells=[];lab=[]
for i in ind:
    for s in ('A','C',r):
        cells.append([code if z==s else n[i][j] for j,z in enumerate(rs[i])])
        lab.append([hr if z==s else z for z in rs[i]])
tri,_,_=replace_patch(tri,n,ind,cells);rs=[row for i,row in enumerate(rs) if i not in ind]+lab
assert tri.isSphere()
rim=p[0][:-1]+[r,v]+p[2][2:]
t=p[0][2]
a=rim.index(t);b=rim.index(r);pieces=[rim[:a+1],rim[a:b+1],rim[b:]]
num=actual(tri);ns={}
for side,ext in (('+','A'),('-','C')):
    i=exact(rs,(ext,'U'+side,*rim[:2]));ns[ext]=num[i][rs[i].index(ext)];ns['oldU'+side]=num[i][rs[i].index('U'+side)]
i=exact(rs,('B0','U+',*rim[:2]));ns['B']=num[i][rs[i].index('B0')]
for site in rim:
    k=min(rim.index(site),len(rim)-2);x,y=rim[k:k+2]
    candidates=[i for i,row in enumerate(rs) if {'A','U+',x,y}==set(row) and num[i][row.index('U+')]==ns['oldU+']]
    assert len(candidates)==1,(x,y,candidates)
    i=candidates[0];ns[site]=num[i][rs[i].index(site)]
support=set()
for side,ext in (('+','A'),('-','C')):
    for x,y in zip(rim,rim[1:]):
        for z in (ext,'B'):
            want={ns[z],ns['oldU'+side],ns[x],ns[y]}
            i,=[i for i,nr in enumerate(num) if set(nr)==want];support.add(i)
tab,lib=template(pieces);fresh=tri.countVertices()
for word in sorted({x for nr in lib for x in nr}-set(ns)):
    ns[word]=fresh;fresh+=1
tri,_,keep=graft(tri,num,support,tab,[[ns[x] for x in nr] for nr in lib])
def old(x):return 'old'+x if x.startswith(('U','V','B','T','event','o')) else x
rs=[[old(x) for x in row] for i,row in enumerate(rs) if i in keep]+lib
# preserve the two Qw and Qr arcs, then register the latter at the new fold.
tri,rs=switch_at(tri,rs,pieces,1,marked=True,guard_at_right=True)
num=actual(tri)
def vid(x):return {nr[ro.index(x)] for nr,ro in zip(num,rs) if x in ro}
def common(x,q):return {nr[ro.index(x)] for nr,ro in zip(num,rs) if x in ro and q in nr}
oq,=vid('oldevent1.Q0');nq,=vid('event1.Q0');ws,=vid(w)
assert all(any({oq,y}<=set(nr) for nr in num) for y in (ws,))
rr,=common(r,oq); zz,=vid('event1.Z1');ss,=vid('event1.L0') & {y for nr in num if nq in nr for y in nr}
print('TRUE path', [nq,ss,zz,rr,oq,ws], [any({x,y}<=set(row) for row in num) for x,y in zip([nq,ss,zz,rr,oq],[ss,zz,rr,oq,ws])])
print('size',tri.size(),tri.isSphere(),'sites',pieces,'e/v',pieces[0][-2],pieces[2][1])
e=pieces[0][-2]
# simplify the ordinary endpoint's complete uncut H page
he='H'+e
star=[i for i,ro in enumerate(rs) if he in ro]
ds={s for i in star for s in rs[i] if s.startswith('D')}
print('e star',len(star),ds)
assert len(ds)==2 and len(star)==6
tri,rs,_=replace_patch(tri,rs,star,[[d,'A','C',e] for d in sorted(ds)])
num=actual(tri)
def vl(i,x):return num[i][rs[i].index(x)]
big_up=vl(exact(rs,('A','U+',*pieces[0][:2])),'U+')
big_um=vl(exact(rs,('C','U-',*pieces[0][:2])),'U-')
dome=[i for i,ro in enumerate(rs) if {e,v}<=set(ro) and (('U+' in ro and vl(i,'U+')!=big_up) or ('U-' in ro and vl(i,'U-')!=big_um))]
assert len(dome)==4
attrs={s:num[i][j] for i in dome for j,s in enumerate(rs[i])}
pent=[['A','U+','B0'],['A','B0','U-'],['A','U-','C']]
new=[['A','C',e,v]]+[row+[end] for end in (e,v) for row in pent]
tri,_,patch=replace_patch(tri,num,dome,[[attrs[z] for z in row] for row in new])
rs=[ro for i,ro in enumerate(rs) if i not in dome]+new
oldidx=exact(rs,[sorted(ds)[0],'A','C',e]);oi=(oldidx,rs[oldidx].index(sorted(ds)[0]));pi=(patch[0],rs[patch[0]].index(v))
from verify_open_pair_bridge import switch
for a in ('A','C'):
    assert physical_edge(tri,rs,oi[0],a,e)==physical_edge(tri,rs,pi[0],a,e)
switch(tri,rs,oi,pi,'A',e)
num=actual(tri)
def edges_at(a,b,need):
    return {physical_edge(tri,rs,i,a,b).index() for i,ro in enumerate(rs) if {a,b,*need}<=set(ro)}
for a,hub in (('A','U+'),('C','U-')):
    print('v rails',a,edges_at(a,v,['A','C']),edges_at(a,v,[hub,w]),'AC own/same',edges_at('A','C',[v]),edges_at('A','C',['H'+w]))
print('later basic',tri.size(),tri.isSphere())
oq,=vid('oldevent1.Q0');nq,=vid('event1.Q0');ws,=vid(w);rr,=common(r,oq);zz,=vid('event1.Z1');ss,=vid('event1.L0')&{y for nr in num if nq in nr for y in nr}
print('repaired path',[any({x,y}<=set(ro) for ro in num) for x,y in zip([nq,ss,zz,rr,oq],[ss,zz,rr,oq,ws])])
sv,=vid(v);ev,=common(e,sv);wv,=vid(w)
star={i for i,nr in enumerate(num) if sv in nr}
from collections import deque
ban=set()
big_up=vl(exact(rs,('A','U+',v,w)),'U+')
big_um=vl(exact(rs,('C','U-',v,w)),'U-')
for i in star:
    row=rs[i];nr=num[i]
    if wv in nr and {v,w}<=set(row) and (('U+' in row and nr[row.index('U+')]==big_up) or ('U-' in row and nr[row.index('U-')]==big_um)):
        ban.add(tri.tetrahedron(i).triangle(nr.index(wv)).index())
    if {'A','C',v}<=set(row):
        ban.add(tri.tetrahedron(i).triangle(next(j for j,z in enumerate(row) if z not in ('A','C',v))).index())
print('banned',ban)
# Verify the meridional circle with physical link vertices, not pole names.
link_edges={}
for i in star:
    for f in range(4):
        face=tri.tetrahedron(i).triangle(f).index()
        if face in ban and num[i][f]!=sv:
            ends=[x for j,x in enumerate(num[i]) if j!=f and x!=sv]
            assert len(ends)==2
            pair=frozenset(physical_edge(tri,num,i,sv,x).index() for x in ends)
            assert len(pair)==2
            if face in link_edges:assert link_edges[face]==pair
            link_edges[face]=pair
from collections import Counter
degrees=Counter(x for pair in link_edges.values() for x in pair)
assert len(link_edges)==len(degrees)==5 and set(degrees.values())=={2}
reached={next(iter(degrees))}
while True:
    expanded=reached|{x for pair in link_edges.values() if pair&reached for x in pair}
    if expanded==reached:break
    reached=expanded
assert len(reached)==5
def component(initial):
    seen={initial};q=deque(seen)
    while q:
        i=q.popleft();tt=tri.tetrahedron(i)
        for f in range(4):
            if num[i][f]==sv or tt.triangle(f).index() in ban:continue
            j=tt.adjacentTetrahedron(f).index()
            if j in star and j not in seen: seen.add(j);q.append(j)
    return seen
cs=[];rest=set(star)
while rest:
    c=component(min(rest));rest-=c;cs.append(c)
print('germs',[(len(c),sorted({z for z,t in (('e',ev),('w',wv),('nq',nq)) if any(t in num[i] for i in c)})) for c in cs])
assert len(ban)==5 and len(cs)==2
good,=[c for c in cs if any(wv in num[i] for i in c)]
assert any(nq in num[i] for i in good) and all(ev not in num[i] for i in good)
assert all(nq not in num[i] for i in star-good)
assert all(any({x,y}<=set(nr) for nr in num) for x,y in zip([nq,ss,zz,rr,oq],[ss,zz,rr,oq,ws]))
assert edges_at('A','C',[v])==edges_at('A','C',['H'+w])
assert len(edges_at('A','C',[v]))==1
for a,hub in (('A','U+'),('C','U-')):
    assert edges_at(a,v,['A','C'])==edges_at(a,v,[hub,w])
    assert len(edges_at(a,v,['A','C']))==1
assert tri.isSphere()
