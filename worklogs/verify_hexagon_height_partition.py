"""Check selected returns, physical deletions and exact numerical partition readout."""

from collections import Counter
from random import Random
from verify_alternating_guard_returns import cycles, guard, rotation, variable, check_rotation
from verify_phase_inflated_height_clocks import cyclic_word


def check(triples, detail=False):
    m=2*sum(map(len,triples));n=4*m; h=m//2
    I=[(i+h)%m for i in range(m)]
    phi=[None]*m
    for t in triples:
        for i,j in zip(t, t[1:]+t[:1]):
            phi[I[i]],phi[j]=j,I[i]
    name=lambda i,u:4*i+u or n
    coord=lambda j:divmod(j%n,4)
    stations=list(range(1,n+1))
    A={name(i,0):name(I[(i-1)%m],3) for i in range(m)}
    for i in range(m):
        A[name(i,1)]=name(I[i],0)
        A[name(i,2)]=name(phi[i],1)
        A[name(i,3)]=name(phi[i],2)
    ao=[n]
    while A[ao[-1]]!=n:ao.append(A[ao[-1]])
    assert len(ao)==n
    a_names=[0]+[p for j in ao for p in ((-j,j) if j<n else (j,))]
    c_names=[0]+[p for j in stations for p in ((j,-j) if j<n else (j,))]
    clock=rotation([[('a',j) for j in a_names],[('c',j) for j in c_names]])
    for i in range(m):
        q,y=('y',name(i,1)),('y',name(i,3))
        clock[q],clock[y]=y,q
    def physical(phases,active=()):
        moves={}
        for j in c_names:moves.update(variable(j,phases[j]) if j>0 else guard(j,j in active))
        return {x:clock.get(y,y) for x,y in moves.items()}
    def at(p,x):
        r=[x]
        while p[r[-1]]!=x:r.append(p[r[-1]])
        return r
    records=[]
    def save(tag,rows):
        records.extend((tag,r) for r in rows)
    b=physical(dict.fromkeys(stations,'B'))
    save('B',cycles(b))
    for j in a_names[1:]:
        pred=next(k for k,v in b.items() if v==('a',j))
        assert pred[1]!=j
        save('apin',[[('a',j)]])
    hi=physical(dict.fromkeys(stations,'H1'))
    save('last-a',[at(hi,('a',0))])
    save('xd',[at(hi,('x',j)) for j in stations])
    bb,hh,tt='H2','H3','T'
    for nstate,q in enumerate(((bb,bb,bb,bb),(hh,bb,bb,bb),(hh,hh,bb,bb),
                               (hh,tt,bb,bb),(hh,tt,hh,bb),(hh,tt,hh,hh))):
        p=physical({j:q[coord(j)[1]] for j in stations})
        save(str(nstate),cycles(p))
    states=dict.fromkeys(stations,'T')
    states[n]='H3'
    save('special',[at(physical(states,{0}),('c',0))])
    states[n]='T'
    p=physical(states,{0})
    save('ysmall',[at(p,('a',name(i,1))) for i in range(m)])
    states=dict.fromkeys(stations,'L1')
    p=physical(states,{0})
    save('ylight',[r for r in cycles(p) if r[0][0]=='y'])
    active={0}
    for l,r in zip(c_names,c_names[1:]):
        if r>0:states[r]='L2'
        else:active.add(r)
        save('light',[at(physical(states,active),('c',r))])
        if l>0:states[l]='L3'
        else:active.remove(l)
    states[n]='L3'
    save('number',[at(physical(states),('c',0))])
    check_rotation([r for _,r in records])
    # No marks on a,y,x,d. First remove all a/y through their singletons.
    r0=[]
    for tag,row in records:
        if tag=='apin' or tag=='last-a':short=[row[0]]
        elif tag=='ysmall':short=[s for s in row if s[0]=='y' and coord(s[1])[1]==3]
        elif tag=='ylight':short=[s for s in row if coord(s[1])[1]!=3]
        else:short=[s for s in row if s[0] not in ('a','y')]
        r0.append((tag,short))
    check_rotation([r for _,r in r0])
    # Verify the cyclic alignment data for every x,d ring rather than just removing letters.
    cut=next(k for k,(t,r) in enumerate(r0) if t=='xd')
    for j in stations:
        x,d=('x',j),('d',j)
        hits=[]
        for num in list(range(cut,len(r0)))+list(range(cut)):
            tag,row=r0[num]
            if x in row or d in row:
                if x in row and d in row:
                    atx=row.index(x)
                    assert d in (row[atx-1],row[(atx+1)%len(row)])
                    hits.append((tag,'pair'))
                else:
                    hits.append((tag,'x' if x in row else 'd'))
        assert hits[0]==('xd','pair')
        isolated=[k for k,(_,v) in enumerate(hits) if v!='pair']
        assert isolated and isolated==list(range(isolated[0],isolated[-1]+1))
        assert all(hits[k][0]=='light' for k in isolated)
    out=[]
    for tag,row in r0:
        if tag=='xd':short=row
        else:
            both={j for role,j in row if role=='x' and ('d',j) in row}
            short=[(s,j) for s,j in row if not(s in ('x','d') and j in both)]
        if short:out.append((tag,short))
    check_rotation([r for _,r in out])
    tall=Counter()
    for tag,row in out:tall[tag]+=len(row)
    assert sum(tall.values())==100*m-1

    # Each C arc starts at the guard of its source and next meets the positive
    # destination. At the last station, that guard is the special c_0.
    def circle(xs):
        return min((tuple(xs[k:]+xs[:k]) for k in range(len(xs))),default=())
    def sources(row):
        return [n if j==0 else -j for role,j in row if role=='c' and j<=0]
    allrows={stage:{circle(sources(row)) for tag,row in out if tag==stage}
             for stage in map(str,range(6))}
    def has(stage,*entries):
        return circle([name(i,p) for i,p in entries]) in allrows[str(stage)]
    for i in range(m):
        assert has(0,(i,2),(i,1))
        assert has(1,(i,0),(i,3))
        assert has(2,(i,3),(I[i],3))
        # For a genuine hexagon each fourth-stage orbit concatenates three
        # four-arc blocks. A four-arc prefix alone is not a defining relator.
        assert all(len(w)==12 for w in allrows['4'] if w)
        assert has(5,(i,2),(phi[i],2))
    gauges={}
    def inv(w):return tuple(-v if v%2 else v for v in reversed(w))
    for k,t in enumerate(triples):
        U=(2*k+1,);S=(2*k+2,)
        for i in t:
            for j,u,s in ((i,U,S),(I[i],inv(U),U+S+inv(U))):
                for p,v in enumerate(((),u,s,u)):gauges[name(j,p)]=v
    def red(word):
        out=[]
        for v in word:
            if out and (v==-out[-1] or v==out[-1] and v%2==0):
                out.pop()
            else:out.append(v)
        return tuple(out)
    def val(x):
        s,j=x
        if s in ('a','y') or j==0:return ()
        u=gauges[abs(j)]
        return u if s=='x' or (s=='c' and j<0) else inv(u)
    for tag,row in out:
        assert not red(v for x in row for v in val(x)),(tag,row)
        if tag=='light':
            cletter,=[(s,j) for s,j in row if s=='c']
            j=cletter[1]
            assert set(row)=={cletter,('x',j) if j>0 else ('d',-j)}
    # Quotient protecting any one designated comparison per triangle.
    for choice in range(3):
        gauges2={}
        for k,t in enumerate(triples):
            token=1<<k
            for pos,i in enumerate(t):
                selected=pos in (choice,(choice+1)%3)
                w=0 if selected else token
                for j in (i,phi[i]):
                    vals=(0,token,token^w,token)
                    for phase,hv in enumerate(vals):gauges2[name(j,phase)]=hv
        for tag,row in out:
            g=0
            for role,j in row:
                if role not in ('a','y') and j:
                    g ^= gauges2[abs(j)]
            assert g==0,(tag,row)
        assert all(gauges2[name(t[choice],2)]==gauges2[name(I[t[(choice-1)%3]],1)]==1<<k
                   for k,t in enumerate(triples))

    num,=[r for t,r in out if t=='number']
    assert [j for s,j in num]==c_names
    seen={}
    pos=()
    for x in num:
        pos=red(pos+val(x))
        j=x[1]
        if j>0 and (ip:=coord(j))[1]==2 and ip[0]<h:
            seen.setdefault(pos,[]).append(ip[0])
    assert {frozenset(t) for t in triples}=={frozenset(t) for t in seen.values()}
    if detail:print(m,sum(tall.values()),tall)
    return out

if __name__=='__main__':
 r=Random(710)
 for k in (1,2,3,4,6):
    for sample in range(3):
        nums=list(range(3*k));r.shuffle(nums)
        check([nums[j:j+3] for j in range(0,len(nums),3)],sample==0)
