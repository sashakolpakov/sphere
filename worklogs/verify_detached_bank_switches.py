"""Check complete detached-bank schedules and their retained cycles."""
from itertools import permutations
from random import Random


def partitions(n, word=(), k=0):
    if len(word) == n:
        yield word
    else:
        for i in range(k+1):
            yield from partitions(n, word+(i,), max(i+1, k))


def check(word, order, reset=False, extra=False, pair_test=False, parking=False, staged=False):
    order = tuple(order)
    n = len(word)
    times = {i: [t for t, b in enumerate(word) if i == b] for i in order}
    f = [f"f{t}" for t in range(n)]
    g = [f"g{t}" for t in range(n)]
    delta = [f"p{t}" for t in range(n)]
    def guards(t):
        return [delta[t], f[t]] if extra else [f[t]]
    data = {b: ([f"u{b}"], [f"r{b}"]) for b in order}
    old, new, banks, firing, forward, back, tail = ([] for _ in range(7))
    for t, b in enumerate(word):
        term = t == times[b][-1]
        H = [] if term else [f"y{t}"]
        J = [f"x{t}"] if term else [f"x{t}", f"q{t}"]
        D, R = data[b]
        s,z,w,j,d,r = f"s{b}", f[t], f"w{t}", J[-1], D[-1], R[-1]
        old.append(H+[w]+J)
        new.append(R+[w]+D)
        banks.append(J+H+[s])
        firing.append([w]+J+R)
        tail.append(d)
        forward.append([(z,j),(j if term else H[-1],r),(w,s),(z,d)])
        back.append([(z,j),(w,s),(z if term else H[-1],r),(j,d)])
        if not term:
            data[b] = (J[:1], J[1:]+H)
    clock = ["h"]
    for t in range(n):
        clock.extend([*guards(t),*old[t],g[t]])
    initials = [[f"u{b}",f"r{b}",f"s{b}"] for b in order]
    perm = {}
    for cycle in [clock]+initials:
        perm.update(zip(cycle,cycle[1:]+cycle[:1]))
    orig = perm.copy()
    edges = {a:set() for a in perm}
    count = 0
    def sw(pair):
        nonlocal count
        a,b = pair
        assert a != b
        perm[a],perm[b] = perm[b],perm[a]
        edges[a].add(b)
        edges[b].add(a)
        count += 1
    def row(names):
        assert all(perm[a]==b for a,b in zip(names,names[1:]+names[:1])), names
    for names in initials:
        row(names)
        sw(names[1:])
        row(names[-1:])
        sw(names[1:])
    for t in range(n):
        sw((delta[t] if extra else "h",g[t]))
        row([f[t],*old[t],g[t]])
    row(["h"] + (delta if extra else []))
    for t in reversed(range(n)):
        sw((delta[t] if extra else "h",g[t]))
    row(clock)
    for t,mv in enumerate(forward):
        sw(mv[0])
        row(old[t])
        sw(mv[1])
        sw(mv[2])
        row(new[t])
        row(banks[t])
        sw(mv[3])
    post = [("h" if t == 0 or not reset else g[t-1],tail[t]) for t in range(n)]
    for t, move in enumerate(post):
        sw(move)
        row(([] if t==0 or reset else [g[t-1]])+guards(t)+new[t])
    for move in reversed(post):
        sw(move)
    done = set()
    pinned = set()
    ranked_rows = []
    parked = set()
    paused = set()
    if parking:
        assert extra and pair_test
        assert all(word[v] < word[v+1] for v in range(n//2,n,2))
    def at_slot(t, restored):
        if t in paused:
            return [f"s{word[t]}", tail[t]]
        return old[t] if restored else new[t]
    def live_guards(t):
        return [delta[t]] if t in parked else guards(t)
    def pin(t):
        if extra and t not in pinned:
            sw((delta[t], f[t]))
            row([f[t]])
            sw((delta[t], f[t]))
            pinned.add(t)
    for bank in order:
        hist = times[bank][::-1]
        if parking and hist[0] in parked:
            parked.remove(hist[0])
            sw((delta[hist[0]], f[hist[0]]))
        if hist[0] not in paused:
            sw(back[hist[0]][0])
        for index,v in enumerate(hist):
            if v in paused:
                paused.remove(v)
            else:
                sw(back[v][1])
            row(firing[v])
            sw(back[v][2])
            if index+1 < len(hist):
                u = hist[index+1]
                sw(back[u][0])
                gap = new[u]+[g[u]]
                for t in range(u+1,v):
                    gap.extend([*live_guards(t),*at_slot(t, word[t] in done),g[t]])
                row(gap+guards(v)+old[v]+[f"q{u}"])
                outer = [f[u], f"y{u}", f"s{bank}", f"x{u}", g[v]]
                for t in range(v+1, n):
                    restored = word[t] in done or word[t] == bank
                    outer.extend([*live_guards(t), *at_slot(t, restored), g[t]])
                outer.append("h")
                for t in range(u):
                    outer.extend([*live_guards(t), *at_slot(t, word[t] in done), g[t]])
                if extra:
                    outer.append(delta[u])
                row(outer)
                if pair_test:
                    half = n//2
                    is_left = (v-half)%2 == 0
                    address = v+1 if is_left else v
                    marked = f"w{address}" if staged else f[address]
                    literal = outer if is_left else gap+guards(v)+old[v]+[f"q{u}"]
                    sentinel = "h" if is_left else g[half-1]
                    assert marked in literal and sentinel in literal
                    ranked_rows.append((is_left,marked))
                pin(u)
                if not parking or v%2 == 0:
                    pin(v)
            sw(back[v][3])
        for t in hist:
            if not parking or t < n//2 or t%2 == 0:
                pin(t)
        if parking and hist[0]%2 == 0:
            target = hist[0]+1
            sw((delta[target], f[target]))
            row([f[target]])
            parked.add(target)
            pinned.add(target)
        if staged and hist[0]%2 == 0:
            target = hist[0]+1
            sw(back[target][0])
            sw(back[target][1])
            row(firing[target])
            paused.add(target)
        done.add(bank)
    if pair_test:
        # Strip all name/time labels except the two anchor orders, their
        # interleaving bits and equality of guards in the marked daughters.
        orders = [[guard for side,guard in ranked_rows if side == bit] for bit in (False,True)]
        iters = [iter(seq) for seq in orders]
        read = [next(iters[side]) for side,_ in ranked_rows]
        targets = {guard:t for t,((left,_),guard) in enumerate(zip(ranked_rows,read)) if not left}
        recovered = {frozenset([t,targets[guard]]) for t,((left,_),guard) in enumerate(zip(ranked_rows,read)) if left}
        expected = {frozenset([word[t],word[t+1]]) for t in range(n//2,n,2)}
        assert recovered == expected
    assert not parked and not paused
    assert orig == perm
    assert count == 2*(len(perm)-1) == 2*((6+int(extra))*n+len(order))
    stack, seen = ["h"], {"h"}
    while stack:
        new_nodes = edges[stack.pop()]-seen
        seen.update(new_nodes)
        stack.extend(new_nodes)
    assert len(seen) == len(perm)


if __name__ == "__main__":
    count = 0
    for n in range(1,7):
        for word in partitions(n):
            banks = tuple(sorted(set(word)))
            for order in (permutations(banks) if n<=5 else (banks,banks[::-1])):
                for reset,extra in ((False,False),(True,False),(True,True)):
                    check(word,order,reset,extra)
                    count += 1
    random = Random(1943)
    for _ in range(120):
        word = tuple(random.randrange(9) for _ in range(48))
        banks = sorted(set(word))
        random.shuffle(banks)
        for reset,extra in ((False,False),(True,False),(True,True)):
            check(word,banks,reset,extra)
            count += 1
    pairs = 0
    for k in (2,4,6):
        for end in permutations(range(k)):
            check(tuple(range(k))+end,range(k),True,True,True)
            pairs += 1
            if all(end[t]<end[t+1] for t in range(0,k,2)):
                check(tuple(range(k))+end,range(k),True,True,True,True)
                check(tuple(range(k))+end,range(k),True,True,True,False,True)
    print(f"Verified {count} closed switch schedules and {pairs} paired terminal orders.")
