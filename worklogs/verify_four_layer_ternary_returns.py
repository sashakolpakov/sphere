"""Build the four-layer ternary square table and check its actual native rows."""

from itertools import permutations
from random import Random

from verify_removed_exceptional_cycle import orbit_sets
from verify_ternary_square_triangle_test import compose, cycle, presentation


def build_four_layers(first, second):
    n = len(first)
    sigmas = [first, second, tuple((-u-1) % n for u in second),
              tuple(-u % n for u in first)]
    addresses = [(layer, bank, j) for layer in range(4)
                 for bank in range(3) for j in range(n)]
    sites = [(role, x, t) for role in "AB" for x in addresses for t in (0, 1)]
    sites += [("S", x, 0) for x in addresses]
    ix = {x: j for j, x in enumerate(sites)}
    w = list(range(len(sites)))
    p, v = w.copy(), w.copy()
    pi = {}
    for layer, sigma in enumerate(sigmas):
        for j, u in enumerate(sigma):
            cycle(pi, [(layer, 0, j), (layer, 1, j), (layer, 2, u)])
    for x in addresses:
        aa = [ix["A", x, t] for t in (0, 1)]
        bb = [ix["B", pi[x], t] for t in (0, 1)]
        for a, b in zip(aa, bb):
            cycle(p, [a,b])
        cycle(v, [aa[0], ix["B", x, 0]])
        cycle(v, [aa[1], ix["S", x, 0]])
        if x[0] % 2 == 0 and x[1] == 0:
            cycle(w, aa+bb)
        else:
            cycle(w, aa)
            cycle(w, bb)
    for bank, partners in [(1,(3,2,1,0)), (2,(1,0,3,2))]:
        for layer, partner in enumerate(partners):
            cycle(w, [ix["S",(layer,bank,j),0] for j in range(n)])
            if layer > partner:
                continue
            for j in range(n):
                x, y = (layer,bank,j), (partner,bank,j)
                cycle(p, [ix["S",x,0], ix["S",y,0]])
                cycle(v, [ix["B",pi[x],1], ix["B",pi[y],1]])
    return tuple(w), tuple(v), tuple(p), ix


def check(first, second, check_group):
    n = len(first)
    w,v,p,ix = build_four_layers(first,second)
    u = compose(w,v)
    x = compose(p,v)
    identity = tuple(range(len(w)))
    assert compose(w,p) == compose(p,w)
    assert compose(x,compose(x,x)) == compose(p,p) == compose(v,v) == identity
    components = orbit_sets([w,v])
    assert len(components) == 6
    orbit_ids = [{site: j for j,c in enumerate(orbit_sets([perm])) for site in c}
                 for perm in [w,v,u]]
    for component in components:
        assert sum(len({ids[i] for i in component}) for ids in orbit_ids) - len(component) == 2
    if check_group:
        q = compose(p,compose(u,p))
        rows = [[(i,1),(q[i],-1),(p[i],-1)] for i in range(len(w))]
        group = presentation(len(w),rows)
        group.simplify()
        assert group.countGenerators() == 4*n+4
        assert group.countRelations() == 2*n
        torsion = set()
        for row in group.relations():
            assert row.countTerms() == 1 and abs(row.term(0).exponent) == 2
            torsion.add(row.term(0).generator)
        assert len(torsion) == 2*n
        pins = [[(q[ix["A",(layer,0,j),0]],1)] for layer in range(4) for j in range(n)]
        pinned = presentation(len(w),rows+pins)
        pinned.simplify()
        assert (pinned.countGenerators(), pinned.countRelations()) == ((5,1) if n>1 else (4,0))
        ab = pinned.abelianisation()
        assert ab.rank() == 4 and ab.countInvariantFactors() == int(n>1)
        if n>1:
            assert ab.invariantFactor(0).stringValue() == str(n)


if __name__ == "__main__":
    for n in (1,2,3,4):
        for p in permutations(range(n)):
            for q in permutations(range(n)):
                check(p,q,n <= 3)
        print(f"Checked the six plane components for every pair at size {n}.")
    for n in (5,7,9,11):
        rng = Random(43)
        check(rng.sample(range(n),n),rng.sample(range(n),n),True)
        print(f"Checked the raw native free and involution factors at size {n}.")
