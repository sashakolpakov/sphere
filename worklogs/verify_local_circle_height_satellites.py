"""Trace the native separate-circle comparison and both based numerical height lists."""

from random import Random

from verify_alternating_guard_returns import cycles, guard, rotation, variable
from verify_phase_inflated_height_clocks import cyclic_word


def check(registration, middle):
    m = len(registration)
    locations = range(m)
    pinv = lambda i:(i-1)%m
    p = lambda i:(i+1)%m
    inverse = {j:i for i,j in enumerate(registration)}
    r = {i:inverse[pinv(registration[i])] for i in locations}
    name = lambda i,u:1+4*i+u
    phase = lambda j:divmod(j-1,4)
    a = {}
    for i in locations:
        a[name(i,1)] = name(registration[i],0)
        a[name(registration[i],0)] = name(p(r[i]),3)
        a[name(p(i),3)] = name(middle[i],2)
        a[name(middle[i],2)] = name(i,1)
    apos, = cycles(a)
    aorder = []
    for j in apos:
        if phase(j)[1] != 2:
            aorder.append(-j)
        aorder.append(j)
        if phase(j)[1] == 3:
            aorder.append(-(j-1))
    corders = [[v for u in range(4) for v in (name(i,u),-name(i,u))] for i in locations]
    clock = rotation([[('a',j) for j in aorder]] + [[('c',j) for j in row] for row in corders])
    for i in locations:
        x, y = ('y',name(i,1)),('y',name(p(i),3))
        clock[x],clock[y] = y,x
    names = tuple(range(1,4*m+1))
    phase_state = dict.fromkeys(names,'B')
    active = set()
    def physical():
        moves = {}
        for j in names:
            moves.update(variable(j,phase_state[j]))
            moves.update(guard(-j,-j in active))
        return {x:clock.get(y,y) for x,y in moves.items()}
    def raw(pat,x):
        ret = [x]
        while pat[ret[-1]] != x:
            ret.append(pat[ret[-1]])
        return ret

    def value(x):
        role,j=x
        i,u=phase(abs(j))
        height = (0,1+i,1+m+i,1+pinv(i))[u]
        return {'x':height,'d':-height,'c':height if j<0 else -height}.get(role,0)
    def evaluate(row):
        return cyclic_word([value(x) for x in row if value(x)])
    def prefix(row,predicate):
        state=[]
        entries=[]
        for x in row:
            v=value(x)
            if v:
                if state and state[-1]==-v:
                    state.pop()
                else:
                    state.append(v)
            if predicate(x):
                entries.append((x,tuple(state)))
        assert not state
        return entries

    b=physical()
    assert all(not evaluate(w) for w in cycles(b))
    oldA=raw(b,('a',name(0,1)))
    oldC=raw(b,('c',name(0,0)))
    src=prefix(oldA,lambda x:x[0]=='d' and phase(x[1])[1]==1)
    dst=prefix(oldC,lambda x:x[0]=='c' and x[1]>0 and phase(x[1])[1]==1)
    expected_order=[0]
    while r[expected_order[-1]]!=0:
        expected_order.append(r[expected_order[-1]])
    assert [state for _,state in src] == [(-i-1,) for i in expected_order]
    assert [state for _,state in dst] == [(-i-1,) for i in locations]

    phase_state=dict.fromkeys(names,'H1')
    h1=physical()
    assert set(raw(h1,('a',aorder[0])))=={('a',j) for j in aorder}
    assert all(raw(h1,('x',j))==[('x',j),('d',j)] for j in names)
    phase_state={j:'H3' if phase(j)[1]==0 else 'H2' for j in names}
    first=physical()
    for i in locations:
        sample=raw(first,('c',-name(i,0)))
        clist=[j for role,j in sample if role=='c']
        assert clist==[-name(i,0),name(i,1),-name(p(i),3),name(p(i),0)]
    assert all(not evaluate(w) for w in cycles(first))

    phase_state={j:'H3' if phase(j)[1]==0 else 'T' for j in names}
    active={-name(i,0) for i in locations}
    for i in locations:
        j=name(i,0)
        assert raw(physical(),('c',-j))==[('c',-j),('a',j),('y',j)]
    phase_state=dict.fromkeys(names,'T')
    final=physical()
    for i in locations:
        w=raw(final,('a',name(i,1)))
        assert [x for x in w if x[0]=='y']==[('y',name(p(i),3)),('y',name(middle[i],2))]
    phase_state=dict.fromkeys(names,'L1')
    l1=physical()
    for i in locations:
        assert raw(l1,('y',name(i,1)))==[('y',name(i,1)),('y',name(p(i),3))]
        for u in (0,2):
            assert raw(l1,('y',name(i,u)))==[('y',name(i,u))]

    for i in locations:
        order=[j for u in (0,1,2,3) for j in (name(i,u),-name(i,u))]
        order=order[1:]+order[:1]
        for left,right in zip(order,order[1:]):
            if right>0:
                phase_state[right]='L2'
            else:
                active.add(right)
            row=raw(physical(),('c',right))
            # Other unfinished circles are traversed in their entirety.
            localcs=[j for role,j in row if role=='c' and phase(abs(j))[0]==i]
            assert localcs==[right]
            assert not evaluate(row)
            if right==name(i,3):
                assert row==[('c',right),('x',right),('a',left)]
            if left>0:
                phase_state[left]='L3'
            else:
                active.remove(left)
        phase_state[order[-1]]='L3'
    end=physical()
    for i in locations:
        w=raw(end,('c',name(i,0)))
        assert w==[('c',j) for j in corders[i]]
        assert not evaluate(w)


if __name__=='__main__':
    rng=Random(379)
    checks=0
    for m in (2,3,5,7,12,16,24):
        for _ in range(6):
            check(rng.sample(range(m),m),rng.sample(range(m),m))
            checks+=1
    print(f'{checks} root-to-satellite tables verified')
