"""Test the marked firing pointers and all exterior deletions in the two-guard schedule."""
from itertools import permutations
from random import Random

from verify_dyadic_dispatch import Array, Read
from verify_guarded_one_lap_returns import erase_copy


def check(lap):
    m = len(lap)
    n = 2*m
    owners = list(range(m))+list(lap)
    slots = [(i,m+lap.index(i)) for i in range(m)]
    parks = {t:(owners[t-1],owners[t]) for t in range(m+1,n,2)}
    assert all(a<b for a,b in parks.values())
    f = [f'f{t}' for t in range(n)]
    g = [f'g{t}' for t in range(n)]
    old, new, banks, firing = ({ } for _ in range(4))
    for i,(u,v) in enumerate(slots):
        x,y,q = f'x{u}',f'y{u}',f'q{u}'
        old[u] = [y,f'w{u}',x,q]
        old[v] = [f'w{v}',f'x{v}']
        new[u] = [f'r{i}',f'w{u}',f'u{i}']
        new[v] = [q,y,f'w{v}',x]
        banks[u] = [x,q,y,f's{i}']
        banks[v] = [f'x{v}',f's{i}']
        firing[u] = [f'w{u}',x,q,f'r{i}']
        firing[v] = [f'w{v}',f'x{v}',q,y]

    rows, words = {},[]
    def keep(key,values):
        rows[key] = len(words)
        words.append(values)
    for i in range(m):
        keep(('initial',i),[f'u{i}',f'r{i}',f's{i}'])
        keep(('s',i),[f's{i}'])
    for t in range(n):
        for dup in range(2):
            keep(('pre',t,dup),[f[t],*old[t],g[t]])
    keep(('h',),['h'])
    for t in range(n):
        keep(('U',t),old[t]); keep(('V',t),new[t]); keep(('bank',t),banks[t])
    for t in range(n):
        if t not in parks:
            for dup in range(2):
                keep(('post',t,dup),[f[t],*new[t]])
    for i,(u,v) in enumerate(slots):
        keep(('fire',v),firing[v])
        def complete(t):
            if t in parks and parks[t][0]<i<parks[t][1]:
                return [g[t]]
            return [f[t],*(old[t] if owners[t]<i else new[t]),g[t]]
        if (v-m)%2==0:
            gap = [g[v]]
            for t in range(v+1,n):gap.extend(complete(t))
            gap.append('h')
            for t in range(u):gap.extend(complete(t))
            gap.extend([f[u],f'y{u}',f's{i}',f'x{u}'])
        else:
            gap = [*new[u],g[u]]
            for t in range(u+1,v):gap.extend(complete(t))
            gap.extend([f[v],*old[v],f'q{u}'])
        keep(('Q',i),gap)
        keep(('fire',u),firing[u])
        for t,(a,_) in parks.items():
            if a==i:keep(('park',t),[f[t],*new[t]])
    data=Array([Read('',(),[],w) for w in words])
    data.permutations()
    def values(key):
        return [data.names[s] for s in data.rows[rows[key]]]
    def erase(pin,target,side):
        row=data.rows[rows[target]]
        name=values(pin)[0]
        j,=[k for k,s in enumerate(row) if data.names[s]==name]
        ids=(row[j:]+row[:j])[:len(values(pin))]
        erase_copy(data,rows[pin],rows[target],ids,side)
    for t in range(n):
        erase(('U',t),('pre',t,1),-1)
        row=data.rows[rows['pre',t,1]]
        row.reverse()   # A bigon may start at either of its two sites.
        erase(('pre',t,1),('pre',t,0),-1)
        if t not in parks:
            erase(('V',t),('post',t,0),1)
            erase(('post',t,0),('post',t,1),1)
    for i,pair in enumerate(slots):
        for t in pair:
            stop=parks[t][0] if t in parks else i
            vp=('V',t) if t in parks else ('post',t,1)
            for r in range(stop):
                if new[t][0] in values(('Q',r)):erase(vp,('Q',r),1)
            for r in range(m-1,i,-1):
                if old[t][0] in values(('Q',r)):erase(('pre',t,0),('Q',r),-1)
    location={s:r for r,row in enumerate(data.rows) for s in row}
    def clear(pin):
        origin,=data.rows[rows[pin]]
        ring=data.orders[data.names[origin]]
        while len(ring)>1:
            other=ring[(ring.index(origin)+1)%len(ring)]
            erase_copy(data,rows[pin],location[other],[other],1)
    matched=set()
    for t in range(n):
        if t not in parks:
            clear(('post',t,0))
            if t!=m-1:clear(('pre',t,1))
            continue
        a,b=parks[t]
        source=('pre',t,1)
        row=data.rows[rows[source]]
        row.reverse()  # Exterior columns read f_t followed by g_t.
        for group,side in ((range(a),1),(range(m-1,b,-1),-1)):
            for r in group:
                if f[t] in values(('Q',r)):erase(source,('Q',r),side)
        for r in range(m):
            q=values(('Q',r))
            if r in (a,b):assert f'q{b}' in q
            elif a<r<b:assert f[t] not in q and f'q{b}' not in q
            else:assert f[t] not in q and g[t] not in q and f'q{b}' not in q
        matched.add((a,b))
    data.permutations()
    assert set(matched)==set(zip(lap[::2],lap[1::2]))
    return sum(g[t] in values(('Q',r)) for t,(a,b) in parks.items() for r in range(a+1,b))


if __name__=='__main__':
    seen=residual=0
    for m in (2,4,6):
        for lap in permutations(range(m)):
            if all(a<b for a,b in zip(lap[::2],lap[1::2])):
                residual+=check(lap);seen+=1
    rng=Random(1974)
    for _ in range(12):
        p=list(range(18));rng.shuffle(p)
        lap=[x for i in range(0,len(p),2) for x in sorted(p[i:i+2])]
        residual+=check(lap);seen+=1
    print(f'{seen} native pointer inverses, {residual} interior guard occurrences')
