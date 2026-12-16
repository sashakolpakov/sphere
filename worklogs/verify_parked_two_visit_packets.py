"""Check physical packet erasures in every old/new phase of two-visit bank schedules."""
from itertools import permutations
from random import Random

from verify_dyadic_dispatch import Array, Read
from verify_guarded_one_lap_returns import erase_copy


def check(lap, inspect=None):
    m = len(lap)
    assert m % 2 == 0 and set(lap) == set(range(m))
    n = 2*m
    owner = list(range(m)) + list(lap)
    slots = [(i, m+lap.index(i)) for i in range(m)]
    f = [f'f{t}' for t in range(n)]
    g = [f'g{t}' for t in range(n)]
    delta = [f'delta{t}' for t in range(n)]
    old, new, bank_after, firing, forward, backward, tails = ([] for _ in range(7))
    bank_state = [([f'u{i}'],[f'r{i}']) for i in range(m)]
    for t,i in enumerate(owner):
        first = t < m
        h = [f'y{t}'] if first else []
        j = [f'x{t}',f'q{t}'] if first else [f'x{t}']
        head, rest = bank_state[i]
        w, s = f'w{t}', f's{i}'
        old.append(h+[w]+j)
        new.append(rest+[w]+head)
        bank_after.append(j+h+[s])
        firing.append([w]+j+rest)
        tails.append(head[-1])
        forward.append([(f[t],j[-1]),(h[0] if first else j[-1],rest[-1]),
                        (w,s),(f[t],head[-1])])
        backward.append([(f[t],j[-1]),(w,s),
                         (h[0] if first else f[t],rest[-1]),(j[-1],head[-1])])
        if first:
            bank_state[i] = (j[:1], j[1:]+h)

    clock = ['h']
    for t in range(n):
        clock.extend([delta[t],f[t],*old[t],g[t]])
    initial = [[f'u{i}',f'r{i}',f's{i}'] for i in range(m)]
    perm = {}
    for circle in [clock]+initial:
        perm.update(zip(circle,circle[1:]+circle[:1]))
    orig = perm.copy()
    edges = {name:set() for name in perm}
    words, rows = [], {}
    moves = 0

    def switch(pair):
        nonlocal moves
        a,b = pair
        perm[a],perm[b] = perm[b],perm[a]
        edges[a].add(b)
        edges[b].add(a)
        moves += 1

    def retain(tag, word):
        assert tag not in rows
        assert all(perm[a] == b for a,b in zip(word,word[1:]+word[:1])), (tag,word)
        rows[tag] = len(words)
        words.append(list(word))

    for i,(u,r,s) in enumerate(initial):
        retain(('initial',i),[u,r,s])
        switch((r,s))
        retain(('sentinel',i),[s])
        switch((r,s))
    for t in range(n):
        switch(('h',g[t]))
        for duplicate in range(2):
            retain(('pre',t,duplicate),[delta[t],f[t],*old[t],g[t]])
    retain(('h',),['h'])
    for t in reversed(range(n)):
        switch(('h',g[t]))
    for t,(a,b,c,d) in enumerate(forward):
        switch(a)
        retain(('U',t),old[t])
        switch(b)
        switch(c)
        retain(('V',t),new[t])
        retain(('changed',t),bank_after[t])
        switch(d)
    for t in range(n):
        switch((delta[t],tails[t]))
        for duplicate in range(2):
            retain(('post',t,duplicate),[f[t],*new[t]])
    for t in reversed(range(n)):
        switch((delta[t],tails[t]))

    park_pair = [('h' if t==0 else g[t-1],f[t]) for t in range(n)]
    park_ranges = {t:sorted((owner[t-1],owner[t])) for t in range(m+1,n,2)}
    for t in range(n):
        if t not in park_ranges:
            switch(park_pair[t])
            retain(('park',t),[delta[t],f[t]])
            switch(park_pair[t])
    for i,(u,v) in enumerate(slots):
        for t,(_,end) in park_ranges.items():
            if end==i:
                switch(park_pair[t])
        for move in backward[v][:2]:
            switch(move)
        retain(('fire',v),firing[v])
        switch(backward[v][2])
        switch(backward[u][0])
        start = g[v] if (v-m)%2==0 else new[u][0]
        gap = [start]
        while perm[gap[-1]] != start:
            gap.append(perm[gap[-1]])
        retain(('Q',i),gap)
        switch(backward[v][3])
        switch(backward[u][1])
        retain(('fire',u),firing[u])
        switch(backward[u][2])
        switch(backward[u][3])
        for t,(begin,_) in park_ranges.items():
            if begin==i:
                switch(park_pair[t])
                retain(('park',t),[delta[t],f[t]])
    assert orig==perm and moves==2*(len(orig)-1)
    seen, work = {'h'}, ['h']
    while work:
        undiscovered = edges[work.pop()]-seen
        seen.update(undiscovered)
        work.extend(undiscovered)
    assert len(seen)==len(orig)
    data = Array([Read('',(),[],w) for w in words])
    data.permutations()

    def values(tag):
        return [data.names[site] for site in data.rows[rows[tag]]]

    def cut(pin, target, side):
        source, dest = rows[pin], rows[target]
        names = values(pin)
        positions = [k for k,s in enumerate(data.rows[dest]) if data.names[s]==names[0]]
        assert len(positions)==1, (pin,target,names,values(target))
        part = data.rows[dest]
        start = positions[0]
        sites = (part[start:]+part[:start])[:len(names)]
        erase_copy(data,source,dest,sites,side)

    for t in range(n):
        cut(('U',t),('pre',t,1),-1)
        guard = data.rows[rows['pre',t,1]]
        guard[:] = guard[-1:]+guard[:-1]
        cut(('pre',t,1),('pre',t,0),-1)
        assert values(('pre',t,0))==old[t]
        assert values(('pre',t,1))==[g[t],delta[t],f[t]]
        cut(('V',t),('post',t,0),1)
        cut(('post',t,0),('post',t,1),1)
        assert values(('post',t,0))==[f[t]]
        assert values(('post',t,1))==new[t]
    count = 0
    for i,pair in enumerate(slots):
        for t in pair:
            for rr,pin in ((range(i),('post',t,1)),(range(m-1,i,-1),('pre',t,0))):
                for r in rr:
                    if values(pin)[0] in values(('Q',r)):
                        cut(pin,('Q',r),1 if r<i else -1)
                        count += len(values(pin))
    data.permutations()
    guards = {'h',*f,*g,*delta}
    for i,(u,v) in enumerate(slots):
        before = words[rows['Q',i]]
        after = values(('Q',i))
        assert [x for x in before if x in guards] == [x for x in after if x in guards]
        assert [x for x in after if x not in guards] == (
            [f'y{u}',f's{i}',f'x{u}'] if (v-m)%2==0 else new[u]+old[v]+[f'q{u}'])
        assert ('h' if (v-m)%2==0 else g[m-1]) in after
    for t,(a,b) in park_ranges.items():
        for i in (a,b):
            q = values(('Q',i))
            assert q[(q.index(delta[t])+1)%len(q)]==f[t]
        assert all(f[t] not in values(('Q',i)) for i in range(a+1,b))
    site_rows = {site: i for i, row in enumerate(data.rows) for site in row}
    erased_guards = 0

    def clear_from_singleton(tag):
        source = rows[tag]
        origin, = data.rows[source]
        ring = data.orders[data.names[origin]]
        removed = len(ring)-1
        while len(ring) > 1:
            copy = ring[(ring.index(origin)+1) % len(ring)]
            erase_copy(data, source, site_rows[copy], [copy], 1)
        return removed

    for t in range(n):
        if t in park_ranges:
            continue
        erased_guards += clear_from_singleton(('post',t,0))
        erased_guards += clear_from_singleton(('park',t))
        if t != m-1:
            erased_guards += clear_from_singleton(('pre',t,1))
    data.permutations()
    keep = {'h',g[m-1]}
    for t in park_ranges:
        keep.update((delta[t],f[t],g[t]))
        for i in park_ranges[t]:
            assert f[t] in values(('Q',i))
    for i,(_,v) in enumerate(slots):
        q = values(('Q',i))
        assert all(x not in guards or x in keep for x in q)
        assert ('h' if (v-m)%2==0 else g[m-1]) in q
    if inspect is not None:
        inspect(data, rows, slots, park_ranges, f, delta, g)
    return count, erased_guards


if __name__=='__main__':
    count = guard_count = cases = 0
    for m in (2,4):
        for lap in permutations(range(m)):
            packets, unmarked = check(lap)
            count += packets
            guard_count += unmarked
            cases += 1
    rng = Random(31903)
    for m in (6,12,20):
        for _ in range(6):
            lap = list(range(m))
            rng.shuffle(lap)
            packets, unmarked = check(lap)
            count += packets
            guard_count += unmarked
            cases += 1
    print(f'{cases} native two-visit schedules, {count} foreign payload sites and {guard_count} unmarked guard sites erased')
