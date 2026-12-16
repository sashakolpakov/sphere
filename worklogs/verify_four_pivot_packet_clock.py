"""Check four-pivot cyclic orders, genuine quadrilateral words, and the static suffix macro."""

from itertools import permutations, product
from math import factorial, prod
from random import Random

from verify_clock_cycle_substitution import cycles
from verify_complementary_register_slides import align
from verify_dyadic_dispatch import Array, Read
from verify_moving_pivot_packet_return import circle_on
from verify_registered_packet_clock import erase_copy, register_state


def check(beta, inspect=None):
    g = len(beta)
    assert g % 2 == 1 and g >= 5
    tau = {i:t for t,i in enumerate(beta)}
    q = lambda j: g+(j-1) % g
    w = lambda j: 2*g+tau[j]
    pairs = [[j,q(j)] for j in range(g)]
    triples = [pair+[w(j)] for j,pair in enumerate(pairs)]
    p0 = register_state(g,circle_on(list(range(g)),g), [], beta)
    path = [p0,register_state(g,circle_on(list(range(g)),g),[0],beta)]
    daughters = []
    constraints = []
    def stage(lo,hi):
        state = register_state(g,circle_on(list(range(lo,g)),g),range(hi+1),beta)
        path.append(state)
        return state

    def daughter(lo,hi,starts,state):
        current, = [list(c) for c in cycles(state) if starts[0] in c]
        at = current.index(starts[0])
        current = current[at:]+current[:at]
        expected, residue, idle, inactive, suffix = [], [], [], [], None
        for j in starts:
            expected.append(j)
            if j == hi and hi < g-1:
                suffix = hi+1
                expected.extend(s for n in range(hi+1,g) for s in (q(n),n))
            h = lo if j == hi else j+1
            k = lo if h == hi else h+1
            expected.extend([q(h),w(h)])
            residue.extend([j,h])
            cursor = (tau[h]+1)%g
            gap = []
            while beta[cursor] != k:
                n = beta[cursor]
                if n < lo:
                    expected.extend(triples[n])
                    idle.append(n)
                else:
                    assert n > hi
                    expected.append(w(n))
                    gap.append(n)
                cursor = (cursor+1)%g
            inactive.extend(gap)
            if hi-lo == 3:
                assert h%4 in (1,3) and k%4 in (0,2)
                expected_gap = [n for n in beta if n>hi and n%4==h%4 and tau[n]>tau[h]]
                expected_gap += [n for n in beta if n>hi and n%4==k%4 and tau[n]<tau[k]]
                assert gap == expected_gap
        assert expected == current
        daughters.append((current,idle,suffix,inactive))
        constraints.append(residue)

    daughter(0,1,[0],stage(0,1))
    stage(0,2)
    for hi in range(3,g):
        lo = hi-3
        a = stage(lo,hi)
        starts = [s for s in range(lo,hi+1) if s%2==0]
        daughter(lo,hi,starts,a)
        stage(lo+1,hi)
    daughter(g-2,g-1,[g-2],stage(g-2,g-1))
    stage(g-1,g-1)
    assert len(path)-1 == 2*g-1
    assert all(sum(a!=b for a,b in zip(left,right))==2 for left,right in zip(path,path[1:]))

    # Every main quadrilateral forces the next X to equal a previous one without commuting.
    values = {0:0,1:0,2:1}
    for hi, word in enumerate(constraints[1:-1],3):
        assert set(word)==set(range(hi-3,hi+1))
        resolved = [values.get(x,'new') for x in word]
        # Enumerate which old symbol makes this signed word freely reduce to the identity.
        possible = []
        for new in [0,1]:
            stack = []
            for t,v in enumerate(resolved):
                item = (new if v=='new' else v, 1 if t%2==0 else -1)
                if stack and stack[-1] == (item[0],-item[1]):
                    stack.pop()
                else:
                    stack.append(item)
            if not stack:
                possible.append(new)
        assert possible == [hi//2 % 2]
        values[hi] = possible[0]
    assert constraints[0] == [0,1] and constraints[-1] == [g-2,g-1]
    assert values[g-2] != values[g-1]

    raw = [*cycles(p0),[q(0)],*pairs,*[[w(j)] for j in range(g)],*triples]
    first_triple, begin = 3+2*g, len(raw)
    back = list(reversed(daughters))
    raw.extend(row for row, _, _, _ in back)
    data = Array([Read('',(),[],row) for row in raw])
    data.permutations()
    for idx,(_,idle,_,_) in enumerate(back,begin):
        for j in idle:
            erase_copy(data,idx,data.rows[first_triple+j],triples[j])
    data.permutations()

    # A-side wraps are nested fixed suffixes. Collapse them from the far end.
    representative = None
    for k in reversed(range(1,g)):
        uses = [idx for idx,(_,_,suffix,_) in enumerate(back,begin)
                if suffix is not None and suffix <= k]
        if not uses:
            continue
        names = [q(k),k]+([] if representative is None else [representative])
        chosen = [(idx,align(data,idx,names)) for idx in uses]
        created = data.replace(chosen)
        representative = data.names[created[0]]
    if inspect is not None:
        inspect(data, back, begin, w)
    r,f,physical = data.permutations()
    nclock = sum(len(inactive) for _,_,_,inactive in daughters)
    assert len(f) <= nclock+25*g
    final_name = {s:i for i,c in enumerate(cycles(r)) for s in c}
    rows = [[final_name[physical[s]] for s in row] for row in data.rows[:begin]]
    by_origin = {}
    for j, origin in enumerate((0,2*g)):
        site, = [s for s in data.rows[j] if data.names[s]==origin]
        k = rows[j].index(final_name[physical[site]])
        by_origin[j] = rows[j][k:]+rows[j][:k]
    time = {x:i for i,x in enumerate(by_origin[1])}
    old_index = {x:i for i,x in enumerate(by_origin[0][::2])}
    recovered = [-1]*g
    for row in rows[first_triple:begin]:
        t, = [time[x] for x in row if x in time]
        j, = [old_index[x] for x in row if x in old_index]
        recovered[t] = j
    assert recovered == beta
    return nclock,len(f)


if __name__ == '__main__':
    for g in (5,7,9,11):
        classes = [list(range(r,g,4)) for r in range(4)]
        total = 0
        for lists in product(*[permutations(c) for c in classes]):
            beta = [j for block in lists for j in block]
            if beta[0] != 0:
                continue
            check(beta)
            total += 1
        assert total == prod(factorial(len(c)) for c in classes)//len(classes[0])
        print(g,'registered schedules',total)
    for g in (17,33,65):
        classes = [list(range(r,g,4)) for r in range(4)]
        classes[1].reverse()
        classes[3].reverse()
        Random(g).shuffle(classes[2])
        print(g,'one varying bin, inactive / all physical',check(sum(classes,[])))
