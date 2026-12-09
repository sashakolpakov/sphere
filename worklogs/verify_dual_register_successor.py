from verify_dual_register_birth import tri,rs,p,l,r,w,qn,guards,left_split,right_split
from verify_split_connector_temporal_graft import graft_backing_pocket
from verify_forced_switch_port_order import switch_at, exact,actual,physical_edge
from verify_refined_opposite_page import fold_page
from verify_split_connector_temporal_graft import opposite_shield
broken=left_split,right_split
rim=p[0][:-1]+[*guards,*broken]+p[2][1:]
cuts=[p[0][2],guards[0],p[2][4],p[2][6]]
tri,rs,arms=graft_backing_pocket(tri,rs,rim,cuts,broken,True)
def trace(stage):
    n=actual(tri)
    e,={physical_edge(tri,rs,k,'land.work','land.spent').index() for k,row in enumerate(rs) if 'land.work' in row}
    q='oldevent1.Q1'
    def port(k,a):return n[k][rs[k].index(a)]
    mc=next(i for i,row in enumerate(rs) if 'land.spent' in row)
    loopbb=exact(rs,('A',q,'oldU+','oldB2'));site=next(i for i,row in enumerate(rs) if {'A',q,w}<=set(row))
    assert physical_edge(tri,rs,loopbb,'A',q)==physical_edge(tri,rs,site,'A',q)
    assert port(mc,'land.spent')==port(loopbb,'oldB2')
    footprint=physical_edge(tri,rs,site,q,w)
    hs={physical_edge(tri,rs,i,'A',w).index() for i,row in enumerate(rs) if {'A','H'+w,w}<=set(row)}
    assert hs=={footprint.index()}
    current={physical_edge(tri,rs,i,'A',w).index() for i,row in enumerate(rs) if {'A','U+',w}<=set(row)}
    assert current==hs
    assert len({port(site,w),port(site,q),port(mc,'land.spent'),port(mc,'land.work')})==4
    print('FOLLOW',stage,tri.size(),[port(site,w),port(site,q),port(mc,'land.spent'),port(mc,'land.work')],hs,flush=True)
    assert tri.edge(e).degree()==2 and tri.isSphere()
trace('temporal')
for k in (1,3):
    tri,rs=switch_at(tri,rs,arms,k,marked=True)
    trace('first'+str(k))
tri,rs,_=fold_page(tri,rs,arms,2,working_source=True)
trace('opposite')
ends,strips=opposite_shield(tri,rs,arms,2)
trace('shield')
