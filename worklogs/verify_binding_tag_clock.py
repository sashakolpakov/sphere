"""Follow a binding tag through three successive native open-arm queries."""
from verify_binding_pending_marker import tri,rs,p,l,r,w,qn,z
from verify_forced_switch_port_order import actual,physical_edge,exact,replace_patch
from verify_inherited_guard_cleanup import template
from verify_second_open_strip_split import graft
from verify_forced_switch_port_order import switch_at
import regina as R
from binding_guard_charts import starface, cutstage, edge_star

def info(tri,rs,site,tagname):
    num=actual(tri)
    tagts=[i for i,row in enumerate(rs) if {'A','C',tagname,site}<=set(row)]
    tagw={num[i][rs[i].index(site)] for i in tagts}
    tagq={num[i][rs[i].index(tagname)] for i in tagts}
    tagac={physical_edge(tri,rs,i,tagname,'C').index() for i in tagts}
    tagloop={physical_edge(tri,rs,i,tagname,'A').index() for i in tagts}
    assert len(tagts)==2
    assert len(tagw)==len(tagq)==len(tagac)==len(tagloop)==1
    assert tri.edge(next(iter(tagloop))).degree()==7
    assert tri.edge(next(iter(tagac))).degree()==8
    working=[i for i,row in enumerate(rs) if site in row and 'A' in row and any(u in row for u in ('U+','V+'))]
    assert any(num[i][rs[i].index('A')] in tagq and num[i][rs[i].index(site)] in tagw for i in working)
    assert any(num[i][row.index(site)] in tagw for i,row in enumerate(rs) if {site,'H'+site}<=set(row))
    return tagq,tagw
v='vextra'
t=exact(rs,('A','U+',r,w))
tri,rs=edge_star(tri,rs,physical_edge(tri,rs,t,r,w),r,w,v)
tmp=exact(rs,('A','U+',v,w));tri,rs=edge_star(tri,rs,physical_edge(tri,rs,tmp,v,w),v,w,'prew')
rs=[['origH'+r if z=='H'+r else z for z in row] for row in rs]
t=exact(rs,('A','C',z,r)); tri,rs=starface(tri,rs,t,('A','C',r),('A','C',r),'H'+r)
rim=p[0][:-1]+[r,v,"prew"]+p[2][2:]
tri,rs,pieces=cutstage(tri,rs,rim,[p[0][2],r])
print('PRE r',pieces)
tri,rs=switch_at(tri,rs,pieces,1,marked=True,guard_at_right=True)
info(tri,rs,w,'oldevent1.Q1')
print('GOOD r',tri.size(),tri.isSphere())
n=actual(tri); num=n
def vid(x):return {nr[ro.index(x)] for nr,ro in zip(num,rs) if x in ro}
def common(x,q):return {nr[ro.index(x)] for nr,ro in zip(num,rs) if x in ro and q in nr}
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

info(tri,rs,w,'oldevent1.Q1')

def tagbanks(tri,rs,site,tn):
    for pattern in ([tn,site],[z,site],['T+',site],['A','U+',site],['A','V+',site]):
        print('BANK',pattern,{tri.tetrahedron(i).vertex(row.index(site)).index() for i,row in enumerate(rs) if set(pattern)<=set(row)})
tagbanks(tri,rs,r,'oldevent1.Q1')
t=exact(rs,('A','C',e,v));tri,rs=starface(tri,rs,t,('A','C',v),('A','C',v),'H'+v)
rim2=pieces[0][:-1]+pieces[2][1:]
tri,rs,pieces2=cutstage(tri,rs,rim2,[v,p[2][5]])
print('PRE v',pieces2)
tri,rs=switch_at(tri,rs,pieces2,1,marked=True,guard_at_right=True)
info(tri,rs,w,'oldoldevent1.Q1')
print('GOOD v',tri.size(),tri.isSphere())
def exchange(z):
    if z in ('U+','U-'):return 'V'+z[1:]
    if z in ('V+','V-'):return 'U'+z[1:]
    return z
rs=[[exchange(x) for x in row] for row in rs]
tri,rs,clean=cutstage(tri,rs,pieces2[1],[w,p[2][3]])
print('PRE w',clean)
tri,rs=switch_at(tri,rs,clean,1,marked=True,guard_at_right=True)
info(tri,rs,w,'oldoldoldevent1.Q1')
tagbanks(tri,rs,w,'oldoldoldevent1.Q1')
flag,=info(tri,rs,w,'oldoldoldevent1.Q1')[1]
seen=lambda pole:{tri.tetrahedron(i).vertex(row.index(w)).index() for i,row in enumerate(rs) if {w,pole}<=set(row)}
assert seen('T+').isdisjoint({flag}) and flag in seen('H'+w)
assert any({w,'H'+w,'D14'}<=set(row) and tri.tetrahedron(i).vertex(row.index(w)).index()==flag for i,row in enumerate(rs))
assert tri.isSphere()
print('queried binding tag',tri.size(),'live w',flag,'archive w',seen('T+'))
