"""Check the fixed planar chart and the individual order-two native generators."""

from itertools import permutations

from verify_removed_exceptional_cycle import orbit_sets
from verify_ternary_square_triangle_test import compose, cycle, presentation


def torsion_wheel(sigma):
    addresses = [(bank, j) for j in range(len(sigma)) for bank in range(3)]
    sites = [(side, addr, t) for side in "AB" for addr in addresses for t in (0, 1)]
    sites += [("S", addr, 0) for addr in addresses]
    number = {s: i for i, s in enumerate(sites)}
    pi = {}
    for j, target in enumerate(sigma):
        cycle(pi, [(0,j), (1,j), (2,target)])
    w = list(range(len(sites)))
    p, v = w.copy(), w.copy()
    cycle(w, [number["S",i,0] for i in addresses])
    for i in addresses:
        cycle(v, [number["A",i,0], number["B",i,0]])
        cycle(v, [number["A",i,1], number["S",i,0]])
        for t in (0, 1):
            cycle(p, [number["A",i,t], number["B",pi[i],t]])
        first = [number["A",i,t] for t in (0, 1)]
        second = [number["B",pi[i],t] for t in (0, 1)]
        if i[0] == 0:
            cycle(w, first + second)
        else:
            cycle(w, first)
            cycle(w, second)
    return tuple(w), tuple(v), tuple(p)


def check(sigma):
    w, v, p = torsion_wheel(sigma)
    u = compose(w,v)
    q = compose(p,compose(u,p))
    x = compose(p,v)
    identity = tuple(range(len(p)))
    assert compose(p,p) == compose(v,v) == compose(x,compose(x,x)) == identity
    assert compose(w,p) == compose(p,w)
    assert len(orbit_sets([w,v])) == 1
    assert sum(len(orbit_sets([r])) for r in (w,v,u)) - len(w) == 2
    rows = [[(i,1), (q[i],-1), (p[i],-1)] for i in range(len(w))]
    group = presentation(len(w), rows)
    group.simplify()
    k = len(sigma)
    assert group.countGenerators() == 2*k
    assert group.countRelations() == k
    torsion = set()
    for row in group.relations():
        assert row.countTerms() == 1 and abs(row.term(0).exponent) == 2
        torsion.add(row.term(0).generator)
    assert len(torsion) == k
    return w,v


if __name__ == "__main__":
    for degree in range(1,6):
        base = None
        for sigma in permutations(range(degree)):
            chart = check(sigma)
            if base is None:
                base = chart
            assert base == chart
        print(f"Degree {degree} has a fixed plane chart and {degree} separate order-two factors")
