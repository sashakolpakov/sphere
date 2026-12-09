"""Check both cap markers and earlier receipt edges after an ear and shield."""
from verify_extended_owner_ear_fold import extended_page
from verify_inherited_paired_toggles import temporal_chart
from verify_forced_switch_port_order import actual,exact,switch_at
from verify_doubled_fan_pair_merger import replace_patch
from verify_open_pair_bridge import physical_edge
from verify_buffered_ear_front import add_front

def check(inward, parity=0):
    tri,rows,arms,guards=temporal_chart((True,False,True,False),opposite=True,parity=parity)
    for j,g in enumerate(guards):
        i=exact(rows,('T+','U+','B'+str(j+(j%2)),g))
        row=rows[i]
        tri,rows,_=replace_patch(tri,rows,[i],[[f'flag{j}']+row[:k]+row[k+1:] for k in range(4)])
    for k in (1,3):
        tri,rows=switch_at(tri,rows,arms,k,marked=True)
    tri,rows,banks,ears=extended_page(tri,rows,arms,2,pillow_side=inward)
    ep={}
    for i in banks:
        if set(rows[i])&set(ears):
            e=physical_edge(tri,rows,i,'V+',next(z for z in rows[i] if z in ears))
            ep.setdefault(e.index(),[]).append(i)
    large,cells=max(ep.items(),key=lambda t:physical_edge(tri,rows,t[1][0],'A','C').degree())
    sign=banks[cells[0]];raw=[i for i in range(len(rows)) if i not in cells]
    new={old:j for j,old in enumerate(raw)}
    edges=[new[i] for i in banks if i in new and banks[i]==sign and {'A','C','V+'}<=set(rows[i])]
    assert len(edges)==2 and tri.twoZeroMove(tri.edge(large))
    rows=[rows[i] for i in raw]
    tri,rows,_=replace_patch(tri,rows,edges,[['Rmark']+[w for w in rows[i] if w!=v] for i in edges for v in ('A','C','V+')])
    nums=actual(tri);lhs,rhs=arms[1][-3:-1],arms[3][1:3];poles=('A','V+','B','V-','C')
    def arm(a,b,interval):
        i=exact(rows,(a,b,*interval));return dict(zip(rows[i],nums[i]))
    rep={**arm('A','V+',lhs),**arm('B','V+',lhs),**arm('C','V-',lhs),**arm('A','V+',rhs)}
    returned=add_front(tri,nums,[rep[z] for z in poles],(rep[lhs[1]],rep[rhs[0]]),(rep[lhs[0]],rep[rhs[1]]),-1,[[]],return_cells=True)
    for half in returned:
        for f,i in enumerate(half):
            assert i==len(rows)
            rows.append([*poles[f:f+2],lhs[1],rhs[0]])
    nums=actual(tri)
    def ids(z):return {num[rr.index(z)] for num,rr in zip(nums,rows) if z in rr}
    def one(vs):
        v,=vs;return v
    def at(z,tip):return one({num[rr.index(z)] for num,rr in zip(nums,rows) if z in rr and tip in num})
    def edge(a,b):
        return one({physical_edge(tri,nums,i,a,b).index() for i,rr in enumerate(nums) if {a,b}<=set(rr)})
    working=nums[returned[0][0]][1];archived=nums[returned[1][0]][1]
    r=one(ids('Rmark'));z=one(set.union(*(ids(v) for v in ears)))
    r_v=at('V+',r)
    assert r_v==(archived if inward else working)
    selected=[]
    for j,g in enumerate(guards):
        num=1+2*(j//2);prefix=f'event{num}.'
        if parity:
            caps=ids(f'oldo{2*j+2}.L0')|ids(f'oldo{2*j+2}.L1')
            q=one([u for u in caps if any(u in rr and g in raw for rr,raw in zip(nums,rows))])
        else:q=one(ids(f'oldevent{2*j+1}.Q0'))
        nextq=one(ids(prefix+'Q0'));caps=ids(prefix+'L0')
        small=one([u for u in caps if any({u,nextq}<=set(rr) for rr in nums)])
        large=one(caps-{small})
        port=one(ids(prefix+'Z'+str(j%2)));m=one(ids(f'flag{j}'))
        live,dormant=at(g,port),at(g,m)
        assert live!=dormant and live==at(g,q) and dormant==at(g,large)==at(g,one(ids('T+')))
        selected.extend((edge(q,live),edge(live,port),edge(port,small),edge(m,dormant),edge(dormant,large)))
    assert len(set(selected))==20
    clocks=[]
    for g in (arms[2][0],arms[2][-1]):
        h=at('H'+g,z);at_time=at(g,one(ids('T+')))
        match=any({h,at_time}<=set(rr) for rr in nums)
        assert match==inward
        clocks.append(match)
    assert tri.isSphere()
    return dict(stellar_side='pillow' if inward else 'owner',old_birth_parity=parity,R_incident_to_active_V=r_v==working,Z_H_guard_T=clocks,first_edges=20,tetrahedra=tri.size(),sphere=True)
if __name__=='__main__':
    for inward in (False,True):
        for parity in (0,1):
            print(check(inward,parity),flush=True)
