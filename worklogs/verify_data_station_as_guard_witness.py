from verify_forced_switch_port_order import *
from verify_refined_passive_bridge import refined_pillow
import verify_forced_switch_port_order as program
from verify_refined_opposite_page import fold_page
from verify_split_connector_temporal_graft import opposite_shield
from inspect import getsource
from itertools import pairwise
tri,rs,paths=initial((6,7,8,9,10,11))
tri,rs=install_pages(tri,rs,paths)
# The special lookup t is the right source y of the first omitted odd arm.
# Its data w is the immediately following site in the even retained data arm.
t=paths[1][-1];w=paths[2][1]
cycle=[v for path in paths for v in path[:-1]]
d='D'+str(cycle.index(t))
def unstar_site(hg):
    global tri,rs
    h='H'+hg
    support=[i for i,row in enumerate(rs) if h in row]
    dnames={xx for i in support for xx in rs[i] if xx.startswith('D')}
    assert len(dnames)==2 and len(support)==6
    tri,rs,_=replace_patch(tri,rs,support,[[dd,'A','C',hg] for dd in sorted(dnames)])
unstar_site(t);unstar_site(w)
# Label the true data station w by its temporary role H_t throughout the
# current table, including both live fine sheets.
h='H'+t
rs=[[h if xx==w else xx for xx in row] for row in rs]
paths=[[h if xx==w else xx for xx in row] for row in paths]
print('setup',t,w,d,tri.size(),flush=True)
# The stellar D of ACtw still cones its four boundary facets. On three of
# those faces the inside bank has tip D, while the outside tips vary.
src=getsource(refined_pillow)
old='old[(end,rows[i][f],frozenset([h,l,r]))]=(i,f)'
new="""label=rows[i][f]
                if end==special_end: label='local.inside' if label==special_owner else 'local.outside'
                old[(end,label,frozenset([h,l,r]))]=(i,f)"""
src=src.replace(old,new)
ns=dict(refined_pillow.__globals__);ns.update(special_end=t,special_owner=d);exec(src,ns)
special=ns['refined_pillow']
sw=dict(program.switch_at.__globals__);sw['refined_pillow']=special
exec(getsource(program.switch_at),sw)
run=sw['switch_at']
for j in (1,3):
    tri,rs=run(tri,rs,paths,j,marked=True)
    print('positive',j,tri.size(),flush=True)
tri,rs,_=fold_page(tri,rs,paths,2,working_source=True)
print('opp',tri.size(),flush=True)
end,s=opposite_shield(tri,rs,paths,2)
print('closed',tri.size(),tri.isSphere(),flush=True)
def tips(needle):
    return {tri.tetrahedron(i).vertex(row.index(h)).index() for i,row in enumerate(rs) if {h,*needle}<=set(row)}
print('working',tips({'A','U+',paths[2][2]}),'first',tips({'A','C','H'+paths[1][0]}),'gap',tips({'A','C','V+'}),flush=True)
wi=exact(rs,('U+','A',h,paths[2][2]));wc=exact(rs,('U-','C',h,paths[2][2]))
wa=physical_edge(tri,rs,wi,'A',h); cr=physical_edge(tri,rs,wc,'C',h)
vv=tri.tetrahedron(wi).vertex(rs[wi].index(h))
print('real rays',vv.index(),wa.index(),cr.index(),flush=True)
seen=set()
for i,row in enumerate(rs):
    if not {'A','C',h}<=set(row) or tri.tetrahedron(i).vertex(row.index(h))!=vv:continue
    other,=set(row)-{'A','C',h}
    face=tri.tetrahedron(i).triangle(row.index(other));fid=face.index()
    j=tri.tetrahedron(i).adjacentTetrahedron(row.index(other)).index()
    if fid in seen:continue
    seen.add(fid)
    print('ACw face',fid,other,rs[j],physical_edge(tri,rs,i,'A',h).index(),physical_edge(tri,rs,i,'C',h).index(),physical_edge(tri,rs,i,'A','C').index(),flush=True)
assert len(tips({'A','C','H'+paths[1][0]}))==2
assert vv.index() in tips({'A','C','H'+paths[1][0]})
assert len(seen)==1
bridge,=[i for i,row in enumerate(rs) if set(row)=={'A','C',h,'H'+paths[1][0]} and tri.tetrahedron(i).vertex(row.index(h))==vv]
outside=tri.tetrahedron(bridge).adjacentTetrahedron(rs[bridge].index('H'+paths[1][0])).index()
assert set(rs[outside])=={'D14','A','C',h}
assert physical_edge(tri,rs,bridge,'A',h)==wa and physical_edge(tri,rs,bridge,'C',h)==cr
rail=physical_edge(tri,rs,bridge,'A','C')
from binding_guard_charts import subdivide_face
tri,rs=subdivide_face(tri,rs,outside,rs[outside].index('D14'),'restored.Hw')
pages=[i for i,row in enumerate(rs) if 'restored.Hw' in row]
assert len(pages)==6
assert {rs[i][j] for i in pages for j in range(4)}=={'A','C',h,'restored.Hw','D14','H'+paths[1][0]}
for pole,hub in (('A','U+'),('C','U-')):
    active=physical_edge(tri,rs,exact(rs,(pole,hub,h,paths[2][2])),pole,h)
    assert {physical_edge(tri,rs,i,pole,h).index() for i in pages if {pole,h}<=set(rs[i])}=={active.index()}
assert tri.isSphere()
print('restored H_w',tri.size(),len(pages),flush=True)
