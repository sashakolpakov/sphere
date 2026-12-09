"""Trace the final unpaired source at a genuine open dirty-node boundary."""
from verify_inherited_paired_toggles import temporal_chart
from verify_forced_switch_port_order import actual,exact,switch_at
from verify_open_pair_bridge import physical_edge
from verify_opposite_marked_register import mark_opposite
from verify_doubled_fan_pair_merger import replace_patch


def check(parity):
    right=True
    tri,rows,arms,guards=temporal_chart((True,False,True,False,right),opposite=True,parity=parity)
    g=guards[-1]
    n=len(arms)-1
    cell=exact(rows,('T+','U+','B'+str(n-1),g));rr=rows[cell]
    tri,rows,_=replace_patch(tri,rows,[cell],[['endFlag']+rr[:j]+rr[j+1:] for j in range(4)])
    for k in (1,3):tri,rows=switch_at(tri,rows,arms,k,marked=True)
    for k in (2,4):tri,rows,_=mark_opposite(tri,rows,arms,k,shield=True)
    ns=actual(tri)
    def ids(z):return {r[raw.index(z)] for raw,r in zip(rows,ns) if z in raw}
    def one(z):v,=ids(z);return v
    def at(z,tip):
        v,={r[raw.index(z)] for r,raw in zip(ns,rows) if tip in r and z in raw}
        return v
    oldgap=9+parity
    if parity:
        caps=ids(f'oldo{oldgap}.L0')|ids(f'oldo{oldgap}.L1')
        q,=[u for u in caps if any(u in r and g in raw for r,raw in zip(ns,rows))]
    else:q=one(f'oldevent{oldgap}.Q0')
    flag=one('endFlag');u,v=at(g,q),at(g,flag)
    edges=[{physical_edge(tri,ns,i,a,b).index() for i,row in enumerate(ns) if {a,b}<=set(row)}
           for a,b in ((q,u),(flag,v))]
    assert all(len(e)==1 for e in edges) and edges[0]!=edges[1]
    end=exact(rows,('A','U+',*arms[-2][-2:]))
    assert ns[end][rows[end].index(g)]==v and v==at(g,one('T+'))
    assert len(ids(g))==2 and (u==v)==right
    assert tri.isSphere()
    return dict(birth_parity=parity,right_flank=right,source_and_archive_one_station=u==v,
                true_station_daughters=len(ids(g)),archive_daughter_is_open_endpoint=True,protected_edges=2)


if __name__=='__main__':
    for k in (0,1):
        print(check(k),flush=True)
