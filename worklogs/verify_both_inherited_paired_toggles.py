"""Four prior native sources through both birth and registration polarities."""
from verify_inherited_paired_toggles import temporal_chart
from verify_forced_switch_port_order import actual,exact,switch_at
from verify_opposite_marked_register import mark_opposite
from verify_open_pair_bridge import physical_edge
from verify_doubled_fan_pair_merger import replace_patch


def check(parity=0):
    tri,rows,arms,guards=temporal_chart((True,False,True,False),opposite=True,parity=parity)
    for j,g in enumerate(guards):
        b='B'+str(j) if j%2==0 else 'B'+str(j+1)
        i=exact(rows,('T+','U+',b,g))
        row=rows[i];m='archiveMark'+str(j)
        tri,rows,_=replace_patch(tri,rows,[i],[[m]+row[:k]+row[k+1:] for k in range(4)])
    before=tri.size()
    for k in (1,3):
        tri,rows=switch_at(tri,rows,arms,k,marked=True)
    def verify():
        ns=actual(tri)
        def ids(z):return {ns[i][r.index(z)] for i,r in enumerate(rows) if z in r}
        def one(z):v,=ids(z);return v
        def at(site,pole):
            s,={ns[i][r.index(site)] for i,r in enumerate(rows) if site in r and pole in ns[i]}
            return s
        def edge(a,b):
            e,={physical_edge(tri,ns,i,a,b).index() for i,r in enumerate(ns) if {a,b}<=set(r)}
            return e
        checked=[]
        for j,g in enumerate(guards):
            num=1+2*(j//2);prefix=f'event{num}.'
            if parity:
                candidates=ids(f'oldo{2*j+2}.L0')|ids(f'oldo{2*j+2}.L1')
                oldq,=[u for u in candidates if any(u in r and g in raw for r,raw in zip(ns,rows))]
            else:
                oldq=one('oldevent'+str(2*j+1)+'.Q0')
            newq=one(prefix+'Q0');caps=ids(prefix+'L0')
            neigh={v for r in ns if newq in r for v in r}
            small,=neigh&caps;big,=caps-{small}
            z=one(prefix+'Z'+str(j%2))
            m=one('archiveMark'+str(j))
            live=at(g,z);dormant=at(g,m)
            assert live!=dormant and live==at(g,oldq) and dormant==at(g,big)
            assert dormant==at(g,one('T+'))
            checked.extend([edge(oldq,live),edge(live,z),edge(z,small),edge(m,dormant),edge(dormant,big)])
            freshguard=arms[num-1][-2]
            assert len({v for v in ids(freshguard) if any({newq,v}<=set(r) for r in ns)})==1
        assert len(set(checked))==20 and tri.isSphere()
        trunks=set()
        for k in (1,3):
            g=arms[k-1][-2]; h=arms[k+1][1]; s=arms[k][0]; q=one(f'event{k}.Q0')
            tiny=at(s,q)
            gtrue,=ids(g); htrue,=ids(h)
            def physical(t,a,b):return physical_edge(tri,ns,t,a,b).index()
            qsg=[t for t,r in enumerate(ns) if {q,tiny,gtrue}<=set(r)]
            assert qsg and len({physical(t,tiny,gtrue) for t in qsg})==1
            gs=physical(qsg[0],tiny,gtrue)
            flanges=[t for t,r in enumerate(ns) if {tiny,gtrue}<=set(r) and 'U+' in rows[t]
                     and physical(t,tiny,gtrue)==gs]
            tracks=set()
            for t in flanges:
                u=ns[t][rows[t].index('U+')]
                ghfaces=[i for i,r in enumerate(ns) if {gtrue,htrue,u}<=set(r)
                         and physical(t,gtrue,u)==physical(i,gtrue,u)]
                tracks.update((u,physical(i,gtrue,htrue)) for i in ghfaces)
            assert len(tracks)==1
            # Each unused outer endpoint has its two native H/D pages. Align
            # both A/C-to-station germs with the new working bridge bank.
            for z in (g,h):
                key='H'+z
                pages=[i for i,r in enumerate(rows) if {'A','C',key}<=set(r)
                       and any(n.startswith('D') for n in r)]
                assert len(pages)==2
                for i in pages:
                    owner=next(n for n in rows[i] if n.startswith('D'))
                    trunks.add(physical_edge(tri,rows,i,'A','C').index())
                    for pole,time in (('A','U+'),('C','U-')):
                        ext=exact(rows,(pole,time,*arms[0][:2]))
                        work=physical_edge(tri,rows,ext,pole,time)
                        bridge,=[t for t,r in enumerate(rows) if set(r)=={pole,time,g,h}
                                 and physical_edge(tri,rows,t,pole,time)==work]
                        dcell=exact(rows,(pole,z,key,owner))
                        assert physical_edge(tri,rows,dcell,pole,z)==physical_edge(tri,rows,bridge,pole,z)
        assert len(trunks)==1
    verify()
    first=tri.size()
    # Interval 2 separates the two odd runs; the outer two even runs are at ends.
    tri,rows,_=mark_opposite(tri,rows,arms,2,shield=True)
    verify()
    return dict(birth_parity=parity,before_spatial=before,after_first_and_shields=first,after_both_and_shields=tri.size(),
                inherited_receipts=4,new_relevant_pending_pairs=2,physical_edges=20,pooled_endpoints=4,exterior_link_tracks=2,sphere=tri.isSphere())


if __name__=='__main__':
    print(check(0))
    print(check(1))
