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
body=getsource(program.switch_at)
anchor='    l2,l=paths[j-1][-3:-1]'
insert='''    if j==1:
        lip=exact(names,('A','U+',y,'H'+y))
        fine=physical_edge(tri,names,lip,y,'H'+y)
        print('pre-shield fine link', [names[emb.simplex().index()][emb.vertices()[2]] for emb in fine.embeddings()],flush=True)
        tri,names=edge_star(tri,names,fine,y,'H'+y,'e.new')
        paths[j+1].insert(1,'e.new')
        num=actual(tri)
'''
from binding_guard_charts import edge_star
sw['edge_star']=edge_star
body=body.replace(anchor,insert+anchor)
body=body[:body.index('    large=pages')]+ '    return tri,names'
exec(body,sw)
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

e='e.new'; hx='H'+paths[1][0]; wi=exact(rs,('U+','A',h,paths[2][3])); data=tri.tetrahedron(wi).vertex(rs[wi].index(h)).index()
n=actual(tri)
print('working data',data,'H_x',hx)
for pole,hub in (('A','U+'),('C','U-')):
    cur=exact(rs,(pole,hub,e,h))
    ray=physical_edge(tri,rs,cur,pole,e).index()
    print('e ray',pole,ray)
    for i,row in enumerate(rs):
        if {pole,hx,e}<=set(row):
            print(' candidate source',tri.tetrahedron(i).triangle(next(j for j,z in enumerate(row) if z not in {pole,hx,e})).index(),physical_edge(tri,rs,i,pole,e).index(),physical_edge(tri,rs,i,pole,hx).index(),row)
for i,row in enumerate(rs):
    if {'A','C',hx,h}==set(row):
        print('bridge',i,[(a,n[i][row.index(a)]) for a in row],physical_edge(tri,rs,i,'A',hx).index(),physical_edge(tri,rs,i,'C',hx).index(),physical_edge(tri,rs,i,'A','C').index())
# Identify the single working b/H_x occurrence with actual active e and w rays.
from verify_open_pair_bridge import mate
across=[]
for i,row in enumerate(rs):
    if set(row)=={'A','C',hx,h} and n[i][row.index(h)]==data:across.append(i)
bridge,=across
old_ac=physical_edge(tri,rs,bridge,'A','C')
faces=[]
for pole,hub in (('A','U+'),('C','U-')):
    workcell=exact(rs,(pole,hub,e,h))
    assert physical_edge(tri,rs,workcell,pole,h)==physical_edge(tri,rs,bridge,pole,h)
    working_e=physical_edge(tri,rs,workcell,pole,e)
    target=physical_edge(tri,rs,bridge,pole,hx)
    joined={tri.tetrahedron(i).triangle(next(j for j,z in enumerate(row) if z not in {pole,hx,e})).index()
            for i,row in enumerate(rs) if {pole,hx,e}<=set(row)
            and physical_edge(tri,rs,i,pole,e)==working_e and physical_edge(tri,rs,i,pole,hx)==target}
    f,=joined;faces.append(f)
faces.append(tri.tetrahedron(bridge).triangle(rs[bridge].index(h)).index())
assert len(set(faces))==3 and len({n[bridge][rs[bridge].index(z)] for z in ('A','C',hx)})==3
source_vertices={n[bridge][rs[bridge].index(z)] for z in ('A','C',hx)}
ew=exact(rs,('A','U+',e,h))
e_vertex=n[ew][rs[ew].index(e)]
hx_vertex=n[bridge][rs[bridge].index(hx)]
assert e_vertex not in source_vertices and e_vertex!=data
def source_spoke(fid, ends):
    face=tri.triangle(fid)
    edge,=(face.edge(k) for k in range(3)
           if {face.edge(k).vertex(j).index() for j in range(2)}==set(ends))
    return edge.index()
assert source_spoke(faces[0],(e_vertex,hx_vertex))==source_spoke(faces[1],(e_vertex,hx_vertex))
assert all({tri.triangle(fid).vertex(j).index() for j in range(3)}
           <= source_vertices|{e_vertex} for fid in faces)
assert tri.isSphere()
print(dict(tetrahedra=tri.size(),working_w=data,e_source_faces=faces,shared_AC=old_ac.index(),physical_first_bridge=bridge))
