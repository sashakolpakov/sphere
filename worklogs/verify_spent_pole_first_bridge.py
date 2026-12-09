"""Exact source-half association from a virtual Q corner through its private backing pole."""
from pathlib import Path
from runpy import run_path
source=run_path(str(Path(__file__).with_name('verify_dual_register_birth.py')),
                init_globals={'FAN_AT_SPENT_POLE':True})
for name in ('tri','rs','p','l','r','w','qn','guards','left_split','right_split','subdivide_face','exact'):
    globals()[name]=source[name]
t=exact(rs,('A','C',left_split,'Dguard.2'))
tri,rs=subdivide_face(tri,rs,t,rs[t].index('Dguard.2'),'H'+left_split)
from verify_split_connector_temporal_graft import graft_backing_pocket
from verify_forced_switch_port_order import switch_at, exact,actual,physical_edge
from verify_refined_opposite_page import fold_page
from verify_split_connector_temporal_graft import opposite_shield
broken=left_split,right_split
rim=p[0][:-1]+[*guards,*broken]+p[2][1:]
cuts=[p[0][2],left_split,p[2][4],p[2][6]]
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
names=actual(tri)
def val(i,z):return names[i][rs[i].index(z)]
S=left_split; H='H'+S; J='H'+p[0][2]
mc=next(i for i,row in enumerate(rs) if 'land.spent' in row)
bval=val(mc,'land.spent')
outer,=[i for i,row in enumerate(rs) if {'A','C',H,'oldB0'}<=set(row) and val(i,'oldB0')==bval]
hn=val(outer,H);rail=physical_edge(tri,rs,outer,'A','C')
edges={physical_edge(tri,rs,i,H,'oldB0').index() for i,row in enumerate(rs) if {H,'oldB0'}<=set(row) and val(i,'oldB0')==bval}
front=[i for i,row in enumerate(rs) if {'A','C',H,J}<=set(row) and val(i,H)==hn and physical_edge(tri,rs,i,'A','C')==rail]
print('SPATIAL READOUT H',hn,'rail',rail.index(),'bH edges',edges,'first bridges',front)
assert len(front)==1 and len(edges)==1

# The two cells share a physical ACH facet. The H-station sees the U bank.
outface=tri.tetrahedron(outer).triangle(rs[outer].index('oldB0'))
bridgeface=tri.tetrahedron(front[0]).triangle(rs[front[0]].index(J))
assert outface==bridgeface
end,={val(i,S) for i,row in enumerate(rs) if H in row and S in row and val(i,H)==hn}
bank={z for i,row in enumerate(rs) if S in row and val(i,S)==end for z in row}
assert {'U+','U-','event1.Z1'}<=bank and bank.isdisjoint({'T+','T-','V+','V-'})
print(dict(cells=tri.size(),spent_to_H=edges,first_live=hn,bridge=front[0],rail=rail.index()),flush=True)
