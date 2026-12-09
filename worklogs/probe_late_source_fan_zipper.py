"""Test peeling a guarded source's entire two-sided history before collapse."""
exec(open('worklogs/probe_early_guarded_source_spoke_collapse.py').read().split('old=t.size()')[0])
from verify_stellar_router_pooling import State,v,e,pick_edge
from verify_preconverted_wall_updates import clone,flat
from verify_cloned_shadow_tree_pooling import collapse
from verify_local_archive_export import old_merge
import sys

s=object.__new__(State);s.t=t;s.vr=dict(ref);s.er={}
s.vr['A']=s.vr['P'];s.vr['U0']=s.vr['W0'];s.vr['source']=s.vr['v2']
s.er['source_core']=pick_edge(t,v(t,s.vr['T']),v(t,s.vr['source']))
n=4;own=int(sys.argv[1]) if len(sys.argv)>1 else 2
for j in range(n):
    s.er[f'leg{j}']=pick_edge(s.t,v(s.t,s.vr[f'U{j}']),v(s.t,s.vr['source']))
    clone(s,f'U{j}',f'U{j+1}')
    if j==own:
        i,cs=s.triangle([f'U{j+1}',f'U{j}','T'])
        old_merge(s.t,s.t.tetrahedron(i),cs)
        assert v(s.t,s.vr[f'U{j}'])==v(s.t,s.vr['T'])
        print('OWNER',j)
s.er[f'leg{n}']=pick_edge(s.t,v(s.t,s.vr[f'U{n}']),v(s.t,s.vr['source']))
before=s.t.size()
for j in range(n+1):
    print('PEEL',j,'core_degree',e(s.t,s.er['source_core']).degree(),
          'same_core',e(s.t,s.er[f'leg{j}'])==e(s.t,s.er['source_core']))
    flat(s,f'leg{j}')
print('FINAL_CORE',e(s.t,s.er['source_core']).degree(),s.t.hasCollapseEdge(e(s.t,s.er['source_core'])))
collapse(s,'source_core')
assert v(s.t,s.vr['T'])==v(s.t,s.vr['source']) and s.t.isSphere()
print('FINAL',dict(before=before,after=s.t.size(),removed=before-s.t.size(),sphere=True,source_is_archive=True))
