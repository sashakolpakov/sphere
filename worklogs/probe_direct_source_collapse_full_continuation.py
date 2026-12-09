"""Direct source/bin contraction through later genuine full wall updates."""
exec(open('worklogs/probe_early_guarded_source_spoke_collapse.py').read().split('old=t.size()')[0])
from verify_stellar_router_pooling import State,v,e,pick_edge,EN
from verify_preconverted_wall_updates import convert,full,flat,triangle
from verify_cloned_shadow_tree_pooling import collapse
from verify_synchronized_cohort_edge_identity import keep_tail

s=object.__new__(State);s.t=t;s.vr=dict(ref);s.er={}
for new,old in [('A','P'),('X','W'),('Y','W0'),('Q','T'),('l','v0'),('r','v4'),('source','v2')]:
    s.vr[new]=s.vr[old]
s.er['source_core']=pick_edge(t,v(t,s.vr['T']),v(t,s.vr['source']))
s.er['source_A']=pick_edge(t,v(t,s.vr['A']),v(t,s.vr['source']))
convert(s,['Q','X','Y'],'wall')
i,cs=triangle(s.t,[v(s.t,s.vr[z]) for z in ('A','X','Y')])
s.er['live']=(i,cs[1],cs[2])
selected=3
for j in range(1,selected+1):
    s.er[f'leg{j}']=pick_edge(s.t,v(s.t,s.vr['Y']),v(s.t,s.vr['source']))
    full(s,j)
    keep_tail(s,f'R{j}',f'X{j}',f'tail_x{j}')
    keep_tail(s,f'R{j}',f'Y{j}',f'tail_y{j}')
for j in range(1,selected):flat(s,f'leg{j}')
chosen=e(s.t,s.er[f'leg{selected}'])
assert chosen.degree()==2 and s.t.hasCollapseEdge(chosen)
collapse(s,f'leg{selected}')
assert v(s.t,s.vr['source'])==v(s.t,s.vr[f'R{selected}'])
print('DIRECT',dict(core_degree=e(s.t,s.er['source_core']).degree(),
      live_source_is_tail=e(s.t,s.er[f'tail_y{selected}'])==e(s.t,pick_edge(s.t,v(s.t,s.vr['Y']),v(s.t,s.vr['source'])))))
for j in range(selected+1,selected+3):
    full(s,j)
    assert e(s.t,s.er[f'tail_x{j-1}'])==e(s.t,s.er[f'tail_y{j-1}'])
    keep_tail(s,f'R{j}',f'X{j}',f'tail_x{j}')
    keep_tail(s,f'R{j}',f'Y{j}',f'tail_y{j}')
    legs=[]
    src=v(s.t,s.vr['source'])
    for label in [f'R{k}' for k in range(selected+1,j+1)]+['Y','A']:
        target=v(s.t,s.vr[label])
        hits=[ee for ee in s.t.edges() if {ee.vertex(q).index() for q in (0,1)}=={src,target}]
        legs.append((label,[(ee.degree(),s.t.has20(ee),s.t.hasCollapseEdge(ee)) for ee in hits]))
    print('CONTINUED',j,dict(core_degree=e(s.t,s.er['source_core']).degree(),legs=legs,sphere=s.t.isSphere()))

if '--end-collapse' in __import__('sys').argv:
    s.er['end_source']=pick_edge(s.t,v(s.t,s.vr['Y']),v(s.t,s.vr['source']))
    assert s.t.hasCollapseEdge(e(s.t,s.er['end_source']))
    collapse(s,'end_source')
    src=v(s.t,s.vr['source'])
    print('END_SOURCE_COLLAPSED',dict(core_degree=e(s.t,s.er['source_core']).degree(),sphere=s.t.isSphere()))
    for label in ('R4','R5','A','X'):
        target=v(s.t,s.vr[label])
        hits=[ee for ee in s.t.edges() if {ee.vertex(q).index() for q in (0,1)}=={src,target}]
        print('AFTER_END',label,[(ee.degree(),s.t.has20(ee),s.t.hasCollapseEdge(ee)) for ee in hits])
