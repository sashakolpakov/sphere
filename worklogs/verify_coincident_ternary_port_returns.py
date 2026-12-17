"""Read both returns and the group from the literal three-occurrence slots."""

from itertools import permutations
from random import Random

from verify_removed_exceptional_cycle import constellations, orbit_sets
from verify_ternary_square_triangle_test import compose, cycle, inverse, presentation


def literal_table(left, right):
    n = len(left)
    right_inverse = inverse(right)
    c = list(range(4*n))
    label = [None]*(4*n)
    for i in range(n):
        slots = [4*left[i]+1, 4*i+2, 4*right_inverse[i]+3]
        cycle(c,slots)
        for slot in slots:
            label[slot] = i
    rows = [[(label[4*i+t], 1 if t == 2 else -1) for t in (2,3,1)] for i in range(n)]
    return tuple(c),rows


def check(left, right, group=False):
    n = len(left)
    c,rows = literal_table(left,right)
    ports = tuple(range(0,4*n,4))
    u = compose(left,compose(right,inverse(left)))
    v = compose(inverse(right),compose(left,right))
    for k,ret in ((1,u),(3,v)):
        assert constellations(c,tuple(i^k for i in range(4*n)),ports) == ret
    li = inverse(left)
    assert rows == [[(i,1),(right[i],-1),(li[i],-1)] for i in range(n)]
    t = compose(left,right)
    assert compose(t,t) == compose(u,compose(t,v))
    assert compose(inverse(u),t) == left
    assert compose(inverse(t),compose(u,t)) == right
    if group:
        assert u == v
        z = compose(t,compose(t,t))
        fibers = orbit_sets([z])
        index = {i:j for j,part in enumerate(fibers) for i in part}
        lr,qr = [tuple(index[f[part[0]]] for part in fibers) for f in (left,right)]
        r = compose(lr,qr)
        s = compose(r,lr)
        assert compose(r,compose(r,r)) == compose(s,s) == tuple(range(len(r)))
        deficiency = sum(i<s[i] for i in range(len(r))) - len(orbit_sets([r]))
        ab = presentation(n,rows).abelianisation()
        assert ab.rank() >= deficiency
        return ab


if __name__ == "__main__":
    for n in range(1,5):
        for left in permutations(range(n)):
            for right in permutations(range(n)):
                check(left,right)
    for n in range(1,14):
        clock = tuple((i+1)%n for i in range(n))
        check(clock,clock,True)
    for n in (6,18,30,42):
        rng = Random(n)
        r = list(range(n))
        for i in range(0,n,3):
            cycle(r,[i,i+1,i+2])
        ri = inverse(r)
        done = 0
        while done < 10:
            points = rng.sample(range(n),n)
            s = list(range(n))
            for i,j in zip(points[::2],points[1::2]):
                cycle(s,[i,j])
            left = compose(ri,s)
            right = compose(s,ri)
            if len(orbit_sets([left])) != 1:
                continue
            ab = check(left,right,True)
            assert ab.rank() == n//6+1
            assert ab.countInvariantFactors() == int(n>6)
            if n>6:
                assert ab.invariantFactor(0).stringValue() == str(n//6)
            done += 1
        print(f"Checked ten one-contour maps at degree {n}.")
