from verify_second_retired_binding_loop import tri,rs,p,l,r,w,z,qn,fresh,old,R,actual,exact,physical_edge
from verify_refined_opposite_page import fold_page
from verify_forced_switch_port_order import switch_at
s=p[1][-1]
def inventory(tri,rs,q=qn,hub='U+'):
    old_t,=[t for t,row in enumerate(rs) if {q,'A',hub,'B2'}==set(row)]
    u=tri.tetrahedron(old_t).vertex(rs[old_t].index(hub)).index()
    sdu,={num[ro.index(s)] for num,ro in zip(actual(tri),rs) if {s,q,hub}<=set(ro)}
    tt={v for num,ro in zip(actual(tri),rs) for j,v in enumerate(num) if ro[j] in ('T+','T-')}
    ans=[]
    for edge in tri.edges():
        if {edge.vertex(i).index() for i in (0,1)}!={u,sdu}:continue
        vertices={em.simplex().vertex(j).index() for em in edge.embeddings() for j in range(4)}
        ans.append((edge.index(),edge.degree(),len(vertices & tt)))
    print('MERIDIAN',u,sdu,ans,'T',tt)
    assert len(ans)==2 and all(entry[-1]==0 for entry in ans)
    t_adj={num[ro.index(s)] for num,ro in zip(actual(tri),rs) if s in ro and any(v in tt for v in num)}
    print('STATION',sdu,t_adj)
    assert sdu not in t_adj
inventory(tri,rs)
tri,rs=switch_at(tri,rs,p,3,marked=True)
for k in (2,4):
    # Retain the current V labels only on the relevant working sheets.
    for side,pole in (('V+','A'),('V-','C')):
        t=exact(rs,(side,pole,*p[k-1][-2:]));h=tri.tetrahedron(t).vertex(rs[t].index(side)).index()
        for t,row in enumerate(rs):
            if side in row and tri.tetrahedron(t).vertex(row.index(side)).index()!=h: row[row.index(side)]='park'+str(k)+'.'+side
    tri,rs,_=fold_page(tri,rs,p,k)
    inventory(tri,rs)
assert tri.size()==827 and tri.isSphere()
print('sphere',tri.size(),True)
