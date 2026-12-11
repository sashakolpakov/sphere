"""Build physical window-separated native disk pairings and their positive slit data."""
from random import Random

from verify_dynamic_portal_packets import inverse,multiply
from verify_fixed_spatial_donor_orders import windows
from verify_fixed_spatial_grid_basis import grid_coordinates
from verify_inflated_cuff_forests import independent
from verify_multiband_green_paths import ordered_slots
from verify_portal_disk_exchanges import ribbon
from verify_two_face_portal_word_certificates import complement,partition_curves


def native_window_chart(depth, spacing, epoch_orders=None, *, seed=2026, prune=True):
    reserved=windows(depth,spacing)
    if epoch_orders is None:
        rng=Random(seed)
        epoch_orders={v: tuple(rng.sample(sites,len(sites))) for v,sites in reserved.items()}
    source, p, raw, rectangles, labels=grid_coordinates(depth,spacing,epoch_orders,verify=False)
    n=len(source)
    h=4*n
    natural=tuple(range(1,h+1))
    private_order=tuple(k for r in range(n) for k in (3*r+1,3*r+3))
    outer=private_order+tuple(k for t,r in enumerate(p) for k in (3*r+2,3*n+t+1))
    orders=ordered_slots(natural,outer)
    words={b:() for b in range(2*h+1)}
    source_index={e:t for t,e in enumerate(source)}
    for t,(e,r) in enumerate(zip(source,p)):
        g,hword=rectangles[e]
        first,atom,last=3*r+1,3*r+2,3*r+3
        words[2*first-1]=(n+2*r+1,)
        words[2*first]=g
        words[2*atom-1]=raw[e]
        words[2*atom]=inverse(hword)
        words[2*last-1]=(n+2*r+2,)
        words[2*(3*n+t)]=raw[e]
        words[2*(3*n+t+1)-1]=(3*n+t+1,)
    words[0]=inverse(multiply(*(words[2*k-1] for k in outer)))
    rows={}
    letter={}
    for b,w in words.items():
        rows[b]=list(range(len(letter),len(letter)+len(w)))
        letter.update(zip(rows[b],w))
    chords=[[],[]]
    def fold(side,slots):
        stack=[]
        for z in slots:
            if stack and letter[stack[-1]]==-letter[z]:
                chords[side].append((stack.pop(),z))
            else:
                stack.append(z)
        return stack

    negative_used=set()
    for r in range(n):
        b=2*(3*r+1)
        triangle=rows[b]+rows[b+1]+rows[b+2]
        assert not fold(1,triangle)
        negative_used.update(triangle)
    assert not fold(1,[z for b in (0,*(m for k in natural for m in (2*k-1,2*k))) for z in rows[b] if z not in negative_used])
    assert not fold(0,rows[0]+[z for k in outer for z in rows[2*k-1]])

    cuts={}
    bottom=spacing.bit_length()-1
    def packet(e):
        t=source_index[e]
        b=2*(3*p[t]+1)
        return rows[b]+rows[b+2]
    def node(j,a):
        if j<bottom:
            assert j==bottom-1
            events=sorted(((i,0) for i in range(a,a+(1<<j))),key=lambda e:p[source_index[e]])
            boundary=[z for e in events for z in packet(e)]
            ranks=[p[source_index[e]] for e in events]
        else:
            rs,rr=node(j-1,a+(1<<(j-1)))
            ls,lr=node(j-1,a)
            own=[(i,k) for i in epoch_orders[j,a] for k in (1,2)]
            boundary=rs+ls+[z for e in own for z in packet(e)]
            ranks=[rr[0],rr[1],lr[0],lr[1],*(p[source_index[e]] for e in own)]
        surviving=fold(0,boundary)
        lo,hi=min(ranks),max(ranks)
        left=2*(3*lo+1)
        right=2*(3*hi+2)
        assert len(surviving)<=4
        cuts[j,a]={'slots':tuple(surviving),'rank_range':(lo,hi),
                   'cuffs':(3*lo+1,3*hi+3),'bands':(left,right)}
        return surviving,(lo,hi)

    root,_=node(depth,0)
    terminal=[]
    for q in range((1<<depth)//spacing):
        slots=[z for t,e in enumerate(source) if e[0]//spacing==q for z in rows[2*(3*n+t)]]
        partial=fold(0,slots)
        assert len(partial)<=4
        terminal.extend(partial)
    assert not fold(0,root+terminal)
    for side,order in enumerate(orders):
        mates={a:b for pair in chords[side] for a,b in (pair,pair[::-1])}
        stack=[]
        seen=set()
        for b in order:
            seq=reversed(rows[b]) if side else rows[b]
            for z in seq:
                if z in seen:
                    assert stack.pop()==z
                else:
                    stack.append(mates[z])
                    seen.add(mates[z])
        assert not stack
    circle=partition_curves(rows,chords)
    if prune:
        masks={c:0 for c in circle.values()}
        for b,row in rows.items():
            if b%2:
                for z in row:
                    masks[circle[z]]^=1<<(b//2)
        piv={}
        keep={c for c in sorted(masks) if independent(piv,masks[c])}
        assert len(keep)==h
        rows={b:[z for z in row if circle[z] in keep] for b,row in rows.items()}
        chords=[[(z,w) for z,w in family if circle[z] in keep] for family in chords]
        assert len(complement(orders,rows,chords)[2])==1
    owner,_=ribbon(orders,rows,chords)
    live={z for row in rows.values() for z in row}
    for data in cuts.values():
        a,b=data['bands']
        data['slots']=tuple(z for z in data['slots'] if z in live)
        data['regions']=(owner[0,a,0],owner[0,b,len(rows[b])])
    return {'orders':orders,'rows':rows,'chords':chords,'cuts':cuts,'labels':labels,
            'letter':letter,'source':tuple(source),'permutation':p,'outer':outer}


if __name__=='__main__':
    cases=0
    for d,s in ((4,4),(5,8),(6,8)):
        for seed in (1,2,3):
            for prune in (False,True):
                chart=native_window_chart(d,s,seed=seed,prune=prune)
                cuts=chart['cuts']
                assert all(len(c['slots'])<=4 for c in cuts.values())
                cases+=1
    print(f"{cases} physical charts verified with all nested 4-slot cuts")
