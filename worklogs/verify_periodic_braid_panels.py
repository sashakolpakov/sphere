"""Check literal layer updates, incidence excess and the native return group."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_full_wreath_native_doubling import compose, cycles, inverse
from verify_six_sheet_three_page_returns import path
from verify_two_block_cubic_six_words import filled_group


def reduce_word(letters):
    out = []
    for x in letters:
        if out and x == -out[-1]:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def inv(word):
    return tuple(-x for x in reversed(word))


def difference(action, words):
    return tuple(reduce_word(words[i] + inv(words[j])) for i, j in enumerate(action))


def check_local(length, period, folded):
    if folded:
        # The two reflections in a cycle of odd length form the alternating path.
        s = tuple((1-i) % length for i in range(length))
        a = tuple((-i) % length for i in range(length))
        words = [()] * length
        for i, j in enumerate(s):
            if i < j:
                words[i], words[j] = (i+1,), (-i-1,)
        expect = tuple(words)
    else:
        a = tuple(range(length, 2*length)) + tuple(range(length))
        s = tuple(length+(i-1) % length for i in range(length)) + tuple(
            (i+1) % length for i in range(length))
        words = tuple((i+1,) for i in range(length)) + tuple(
            (-((i+1) % length+1),) for i in range(length))
        positive = tuple(tuple((i-j) % length+1 for j in range(2**period))
                         for i in range(length))
        expect = positive + tuple(inv(positive[(i+1) % length]) for i in range(length))
    phase = s
    for _ in range(period):
        phase = compose(phase,compose(a,phase))
        words = difference(phase,words)
    assert phase == s and words == expect


def parts(*actions):
    parts_ = []
    pool = set(range(len(actions[0])))
    while pool:
        root = pool.pop()
        group, stack = {root}, [root]
        while stack:
            i = stack.pop()
            for g in actions:
                if g[i] in pool:
                    group.add(g[i])
                    pool.remove(g[i])
                    stack.append(g[i])
        parts_.append(group)
    return parts_


def check_global(s, phases, lengths, seam):
    size = len(s)
    if len(parts(s,seam,*phases)) > 1:
        return None
    ell = sum(i<j for i,j in enumerate(s))
    units = [frozenset((i,j)) for i,j in enumerate(s) if i<=j]
    seam_on_units = tuple(units.index(frozenset(seam[i] for i in unit)) for unit in units)
    excess = 1 - len(list(cycles(seam_on_units)))
    cyclic = 0
    layers = []
    for a,length in zip(phases,lengths):
        panels = parts(s,a)
        count = sum(all(s[i]!=i and a[i]!=i for i in panel) for panel in panels)
        cyclic += count
        excess += ell-count
        phase = s
        for _ in range(length):
            layers.append(phase)
            phase = compose(phase,compose(a,phase))
        assert phase == s
    assert excess>=0

    x = tuple(k*size+phase[i] for k,phase in enumerate(layers) for i in range(size))
    total = len(x)
    y = tuple(range(size,total))+seam
    xy = path(x,y)
    comparator = path(xy,x,inverse(xy))
    expected = [a for a,length in zip(phases,lengths) for _ in range(length)]
    assert comparator == tuple(k*size+a[i] for k,a in enumerate(expected) for i in range(size))
    comp_orbits = len(parts(comparator,y))
    curved = sum(len(list(cycles(z))) for z in (comparator,y,path(comparator,inverse(y))))
    plane = comp_orbits == 1 and curved == total+2
    native = filled_group({'x':x,'y':y}, ('x','y','xyxYXY'))
    rank = native.abelianisation().rank()
    if plane or all(v%2 == 0 for v in lengths):
        assert rank>=excess
    if plane:
        positive = 0
        for orbit in cycles(seam_on_units):
            u = units[orbit[0]]
            if len(u) != 2:
                continue
            i = j = min(u)
            for _ in orbit:
                j = seam[j]
            positive += i == j
        assert rank>=positive-cyclic
    return plane, excess>0, rank==0


if __name__=='__main__':
    for period in (2,3,4):
        for n in range(1,2**period):
            if (2**period-1)%n==0:
                for folded in (True,False):
                    check_local(n,period,folded)
    rng = Random(72351)
    checked = Counter()
    for size in range(2,8):
        perms = tuple(permutations(range(size)))
        invol = [s for s in perms if inverse(s)==s]
        for _ in range(45):
            s = rng.choice(invol)
            lengths = rng.choice(((2,2),(3,3),(2,3),(2,2,2)))
            phases = []
            for k in lengths:
                admissible = [a for a in invol if all((2**k-1)%len(c)==0
                              for c in cycles(compose(s,a)))]
                phases.append(rng.choice(admissible))
            seam = rng.choice([b for b in perms if compose(b,s)==compose(s,b)])
            result = check_global(s,phases,lengths,seam)
            if result is not None:
                checked[result] += 1
    print(dict(sorted(checked.items())))
