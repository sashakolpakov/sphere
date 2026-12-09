"""Chosen-bin source detachment with a fresh live-side proxy."""
exec(open('worklogs/probe_early_guarded_source_spoke_collapse.py').read().split('old=t.size()')[0])
from verify_stellar_router_pooling import State,v,e,pick_edge
from verify_preconverted_wall_updates import clone,flat
from verify_cloned_shadow_tree_pooling import collapse
import sys
s=object.__new__(State);s.t=t;s.vr=dict(ref);s.er={}
s.vr['A']=s.vr['P'];s.vr['U0']=s.vr['W0'];s.vr['source']=s.vr['v2']
s.er['source_core']=pick_edge(t,v(t,s.vr['T']),v(t,s.vr['source']))
passive_objects=[s.t.tetrahedron(i) for i in passive]
def carry(inds):
    global passive_objects
    children,_=s.last_replacement
    assert all(len(children[i])==1 for i in inds)
    passive_objects=[s.t.tetrahedron(children[i][0]) for i in inds]
def tracked_clone(old,new):
    inds=[tet.index() for tet in passive_objects]
    clone(s,old,new);carry(inds)
n=4
for j in range(n):
    s.er[f'leg{j}']=pick_edge(s.t,v(s.t,s.vr[f'U{j}']),v(s.t,s.vr['source']))
    tracked_clone(f'U{j}',f'U{j+1}')
for j in range(n-1):flat(s,f'leg{j}')
before=s.t.size()
s.er['proxy_work']=pick_edge(s.t,v(s.t,s.vr[f'U{n}']),v(s.t,s.vr['source']))
assert e(s.t,s.er['proxy_work']).degree()==4
inds=[tet.index() for tet in passive_objects]
s.star('proxy_work',f'U{n}','proxy');carry(inds)
maps={(i,f):(tet.adjacentTetrahedron(f),tet.adjacentGluing(f))
      for i,tet in enumerate(passive_objects) for f in range(4)}
chosen=e(s.t,s.er[f'leg{n-1}'])
print('CHOSEN',chosen.degree(),s.t.hasCollapseEdge(chosen))
assert chosen.degree()==2 and s.t.hasCollapseEdge(chosen)
collapse(s,f'leg{n-1}')
assert v(s.t,s.vr['source'])==v(s.t,s.vr[f'U{n-1}'])
assert len({v(s.t,s.vr[x]) for x in ('source','T','proxy')})==3
for (i,f),(mate,perm) in maps.items():
    assert passive_objects[i].adjacentTetrahedron(f)==mate
    assert passive_objects[i].adjacentGluing(f)==perm
rad=pick_edge(s.t,v(s.t,s.vr['A']),v(s.t,s.vr[f'U{n}']))
assert all(v(s.t,s.vr['source']) not in [em.simplex().vertex(j).index() for j in range(4)]
           for em in e(s.t,rad).embeddings())
proxy_edges=[ee for ee in s.t.edges() if {ee.vertex(j).index() for j in (0,1)}==
             {v(s.t,s.vr['T']),v(s.t,s.vr['proxy'])}]
for k,ee in enumerate(proxy_edges):
    em=ee.embedding(0);s.er[f'proxy_core{k}']=(em.simplex().index(),em.vertices()[0],em.vertices()[1])
print('DETACHED',dict(net=s.t.size()-before,proxy_degrees=[ee.degree() for ee in proxy_edges],
      proxy_collapsible=[s.t.hasCollapseEdge(ee) for ee in proxy_edges],
      passive_maps=len(maps),source_off_live=True,sphere=s.t.isSphere()))
if '--collapse-proxy' in sys.argv:
    collapse(s,'proxy_core0')
    assert v(s.t,s.vr['source'])!=v(s.t,s.vr['T'])
    print('PROXY_REMOVED',dict(net=s.t.size()-before,sphere=s.t.isSphere()))
tracked_clone(f'U{n}',f'U{n+1}')
assert v(s.t,s.vr['source'])==v(s.t,s.vr[f'U{n-1}'])
assert v(s.t,s.vr['source'])!=v(s.t,s.vr[f'U{n+1}']) and s.t.isSphere()
print('NEXT_CLONE',dict(source_still_selected_bin=True,source_off_new_live=True,sphere=True))
