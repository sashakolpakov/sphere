"""Check numerical registration, guard seams and signed heavy returns with exchanged markers."""

from collections import Counter
from random import Random

from verify_alternating_guard_returns import cycles, guard, rotation, variable
from verify_phase_inflated_height_clocks import cyclic_word, restrict


def check(owner, middle, check_powers):
    m = len(owner)
    n = 4*m
    stations = range(1, n+1)

    def label(i, u):
        return 4*i+u or n

    def coord(j):
        return divmod(j % n, 4)

    def site(i, u, role):
        return role, label(i, u)

    owner_inverse = {j:i for i,j in enumerate(owner)}
    middle_inverse = {j:i for i,j in enumerate(middle)}

    c = rotation([list(stations)])
    a = {label(i,0):label(owner_inverse[(i-1)%m],3) for i in range(m)}
    for i in range(m):
        a[label(i,1)] = label(owner[i],0)
        a[label(i,2)] = label(middle_inverse[i],1)
        a[label(i,3)] = label(middle[i],2)
    pi = {label(i,u):label(i,4-u if u in (1,3) else u) for i in range(m) for u in range(4)}
    ao = [n]
    while a[ao[-1]] != n:
        ao.append(a[ao[-1]])
    assert len(ao) == n
    a_names = [0] + [v for j in ao for v in ((-j,j) if j < n else (j,))]
    c_names = [0] + [v for j in stations for v in ((j,-j) if j < n else (j,))]
    clock = rotation([[('a',j) for j in a_names], [('c',j) for j in c_names]])
    clock.update({('y',j):('y',t) for j,t in pi.items()})

    def physical(states, guards=()):
        moves = {}
        for j in c_names:
            moves.update(variable(j,states[j]) if j > 0 else guard(j,j in guards))
        return {x: clock.get(y,y) for x,y in moves.items()}

    def uniform(q):
        return {j:q[coord(j)[1]] for j in stations}

    def row_at(p, x):
        xs = [x]
        while p[xs[-1]] != x:
            xs.append(p[xs[-1]])
        return xs

    b = physical(dict.fromkeys(stations,'B'))
    h2 = physical(dict.fromkeys(stations,'H2'))
    t = physical(dict.fromkeys(stations,'T'),[0])
    l1 = physical(dict.fromkeys(stations,'L1'))
    z = {site(i,1,'a') for i in range(m)}
    y = {site(i,3,'y') for i in range(m)}
    assert restrict(b,z) == {site(i,1,'a'):site(owner_inverse[(owner[i]-1)%m],1,'a') for i in range(m)}
    assert restrict(b,y) == {site(i,3,'y'):site((i+1)%m,3,'y') for i in range(m)}
    for i in range(m):
        pair = [site(i,1,'a'),site(i,3,'y')]
        assert [g for g in row_at(t,pair[0]) if g in z|y] == pair
        assert ('a',0) not in row_at(t,pair[0])
        assert h2[site(i,3,'c')] == site(i,1,'y')
        assert row_at(l1,site(i,1,'y')) == [site(i,1,'y'),site(i,3,'y')]

    # All station-connecting excursions comprise one tree, with guards included.
    parents = {j:j for j in c_names}

    def root(j):
        while parents[j] != j:
            j = parents[j]
        return j

    def join(j,k):
        left, right = root(j), root(k)
        assert left != right
        parents[left] = right

    bi = {j:i for i,j in b.items()}
    for j in a_names:
        if j and ('a',j) not in z:
            join(j,bi['a',j][1])
    for i in range(m):
        join(label(i,3),label(i,1))
    assert all(root(j) == root(0) for j in c_names)

    states = dict.fromkeys(stations,'T')
    states[n] = 'H3'
    raw = row_at(physical(states,[0]),('c',0))
    assert [g for g in raw if g[0] == 'c'] == [('c',0)]
    assert [j for role,j in row_at(physical(dict.fromkeys(stations,'L3')),('c',0)) if role=='c'] == c_names

    # Literal light rows, including all switches of the special seam.
    states = dict.fromkeys(stations,'L1')
    active = {0}
    for left, right in zip(c_names, c_names[1:]):
        if right > 0:
            states[right] = 'L2'
        else:
            active.add(right)
        row = row_at(physical(states,active),('c',right))
        expect = [-right if right else n]
        if right > 0:
            expect.append(right)
        if left > 0:
            expect.append(-left)
        actual = [('x','d','c').index(role) for role,j in row if role in ('x','d','c')]
        assert actual.count(2) == 1
        coeff = {'x':1,'d':-1}
        sign = [(coeff.get(role,-1)*j if j else n) for role,j in row if role in ('x','d','c')]
        assert cyclic_word(sign) == cyclic_word(expect) == ()
        if left > 0:
            states[left] = 'L3'
        else:
            active.remove(left)

    def heavy(q):
        native = physical(uniform(q))
        def value(role,j):
            return ({'x':j,'d':-j,'c':-j if j else n}).get(role,0)
        words = [cyclic_word([v for role,j in row if (v:=value(role,j))]) for row in cycles(native)]
        graph, labels = {}, {}
        for j in stations:
            for rail in (0,1):
                state = q[coord(j)[1]]
                mid = rail ^ (state in ('H3','T'))
                tail = pi[j] if mid else j
                out = mid ^ (q[coord(tail)[1]] == 'T')
                dest = (c if out else a)[tail]
                graph[rail,j] = out,dest
                labels[rail,j] = (tail,-dest) if out else ()
        signed = [cyclic_word([s for arc in row for s in labels[arc]]) for row in cycles(graph)]
        assert Counter(filter(None,words)) == Counter(filter(None,signed))
        return [row for row in cycles(graph)], labels

    # Signed g-labels after x_0 is common and x_1=x_3: -u,w,-w,u.
    def reduced_rows(q):
        rows, labels = heavy(q)
        words = []
        for row in rows:
            raw = []
            for arc in row:
                if labels[arc]:
                    i,u = coord(labels[arc][0])
                    raw.append((-(1+i),1+m+i,-(1+m+i),1+i)[u])
            words.append(cyclic_word(raw))
        return set(words)

    b,h,t = 'H2','H3','T'
    for q in ((b,b,b,b),(h,b,b,b),(h,h,b,b),(h,t,b,b),(h,t,h,b),(h,t,h,h)):
        rows = reduced_rows(q)
        if not check_powers:
            continue
        mate = owner
        if q in ((b,b,b,b),(h,b,b,b)):
            assert rows == {()}
            exits, words = heavy(q)
            letters = [tuple(coord(words[v][0]) for v in route if words[v]) for route in exits]
            for i in range(m):
                assert any(word in (((i,2),(i,1)),((i,1),(i,2))) for word in letters)
                if q == (h,b,b,b):
                    assert any(word in (((i,0),(i,3)),((i,3),(i,0))) for word in letters)
        # Verify all relators against the free product on one free letter and one
        # involution per pair. This catches extra rows as well as missing ones.
        for word in rows:
            normal = []
            for v in word:
                i = (abs(v)-1)%m
                left = min(i,mate[i])
                u,s = 1+left,1+m+left
                value = [u] if abs(v)<=m else [s,u]
                if i != left:
                    value = [-x for x in reversed(value)]
                if v < 0:
                    value = [-x for x in reversed(value)]
                for x in value:
                    if normal and (normal[-1] == -x or abs(normal[-1]) == abs(x) == s):
                        normal.pop()
                    else:
                        normal.append(x)
            assert not normal
        if q == (h,h,b,b):
            for i,mi in enumerate(mate):
                assert cyclic_word([1+i,1+mi]) in rows or cyclic_word([-1-i,-1-mi]) in rows
        if q == (h,t,h,b):
            for i,mi in enumerate(mate):
                u,um,w,wm=1+i,1+mi,1+m+i,1+m+mi
                algebra = [cyclic_word([u,wm,u,-w]),cyclic_word([w,-u,-wm,-u])]
                sub = {1+mi:-u,-1-mi:u}
                assert any(cyclic_word([sub.get(v,v) for v in x]) in algebra for x in rows)
        if q == (h,t,h,h):
            for i,mi in enumerate(mate):
                assert cyclic_word([1+m+i,1+m+mi]) in rows or cyclic_word([-1-m-i,-1-m-mi]) in rows
    return n


def matchings(places):
    if not places:
        yield ()
    else:
        i, *rest = places
        for j in rest:
            for other in matchings([k for k in rest if k!=j]):
                yield ((i,j),*other)


if __name__ == '__main__':
    rng = Random(710)
    checked = 0
    for m in (2,4,6,8,12,20):
        if m <= 6:
            cases = matchings(list(range(m)))
        else:
            cases = []
            for _ in range(7):
                sites = list(range(m))
                rng.shuffle(sites)
                cases.append(list(zip(sites[::2],sites[1::2])))
        for pairs in cases:
            mate = dict(pairs)|{j:i for i,j in pairs}
            perm = [mate[i] for i in range(m)]
            check(perm,perm,True)
            checked += 1
    for m in (3,7,11,16,24):
        for _ in range(4):
            check(rng.sample(range(m),m), rng.sample(range(m),m), False)
            checked += 1
    print(f'{checked} guarded tables checked, including the excursion trees and free-product words')
