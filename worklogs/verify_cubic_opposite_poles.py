"""Compare polar positive returns with the original SL(2,3) fibre presentation."""

from itertools import combinations, pairwise, permutations, product
from math import comb
from random import Random

from regina import engine as regina
from verify_cubic_prism_sphere_actions import four_row_group, original_group, parent
from verify_mixed_face_port_maps import compose, inverse
from verify_six_sheet_three_page_returns import cycles


def parent_cells():
    x, y = parent()
    vertex = tuple(min(i, x[i], x[x[i]]) for i in range(24))
    edges = {frozenset((vertex[i], vertex[y[i]])) for i in range(24)}
    faces = {frozenset((vertex[i], vertex[y[x[i]]], vertex[y[i]])) for i in range(24)}
    assert len(edges) == len(faces) == 24
    for tetra in combinations(set(vertex), 4):
        if all(frozenset(e) in edges for e in combinations(tetra, 2)):
            assert sum(frozenset(f) not in faces for f in combinations(tetra, 3)) == 1
    a, b = (1, 4, 9), (21, 5, 2)
    for i in range(3):
        for pole, shift in ((0, 0), (3, -1)):
            assert frozenset((pole, a[i], b[(i+shift) % 3])) in faces
            for bank in (a, b):
                assert frozenset((pole, bank[i], bank[(i+1) % 3])) in faces
        assert frozenset((a[i], b[i-1], b[i])) in faces
        assert frozenset((a[i], a[(i+1) % 3], b[i])) in faces
    return x, y, vertex, a, b


def factorizations(lam):
    stock = list(permutations(range(len(lam))))
    result = []
    ranks = {p: len(lam)-len(list(cycles(p))) for p in stock}
    for p in stock:
        for q in stock:
            r = compose(lam, inverse(compose(q, p)))
            if ranks[p] + ranks[q] + ranks[r] == len(lam)-1:
                result.append((p, q, r))
    return result


def lift(lam, data):
    x, y, vertex, a, b = parent_cells()
    e = len(lam)
    unit = tuple(range(e))
    h = (unit, unit, lam)
    edges = {}
    direct = regina.GroupPresentation(2*e)
    for i in range(3):
        for bank in (a, b):
            edges[bank[i], bank[(i+1) % 3]] = h[i]
        edges[a[i], b[i]] = unit
        edges[a[i], b[i-1]] = inverse(h[i-1])
    third_needed = False
    for pole_number, (u, v, s) in enumerate(data):
        pole = (0, 3)[pole_number]
        aa = bb = unit
        shifts = []
        for i in range(3):
            j = (i-pole_number) % 3
            cross = edges[a[i], b[j]]
            edges[pole, a[i]] = aa
            edges[pole, b[j]] = compose(cross, compose(bb, s))
            perm = compose(inverse(s), compose(inverse(bb), aa))
            shifts.append(perm)
            for cycle in cycles(perm):
                word = regina.GroupExpression()
                for index in cycle:
                    word.addTermLast(pole_number*e + index, 1)
                direct.addRelation(word)
            aa = compose(h[i], compose(aa, inverse(u[i])))
            bb = compose(h[i], compose(bb, inverse(v[i])))
        assert aa == bb == unit
        third_needed |= all(p != unit for p in shifts)
    outward = dict(edges)
    for (tail, head), p in outward.items():
        edges[head, tail] = inverse(p)
    assert len(edges) == 48
    xx = tuple(e*x[i]+j for i in range(24) for j in range(e))
    yy = tuple(e*y[i]+edges[vertex[i], vertex[y[i]]][j] for i in range(24) for j in range(e))
    native = original_group(xx, yy)
    assert direct.abelianisation() == native.abelianisation()
    direct.simplify()
    native.simplify()
    assert (direct.countGenerators() == 0) == (native.countGenerators() == 0)
    return direct.countGenerators() == 0, third_needed


def plane_factors(f, g):
    n = len(f)
    unit = tuple(range(n))
    maps = [unit, f, g, unit]
    ds = [compose(inverse(q), p) for p, q in pairwise(maps)]
    labels = list(unit)
    us = []
    used = 0

    def transposition(i, j):
        swap = list(unit)
        swap[i], swap[j] = swap[j], swap[i]
        return tuple(swap)

    for d in ds:
        u = unit
        for cycle in cycles(d):
            for i, j in pairwise(cycle):
                if labels[i] != labels[j]:
                    old, new = labels[j], labels[i]
                    labels = [new if x == old else x for x in labels]
                    u = compose(u, transposition(i, j))
                    used += 1
        us.append(u)
    if sum(n-len(list(cycles(d))) for d in ds) != 2*used:
        return None
    vs = [compose(q, compose(u, inverse(p))) for (p, q), u in zip(pairwise(maps), us)]
    starts = [labels.index(k) for k in sorted(set(labels))]
    for i, j in pairwise(starts):
        swap = transposition(i, j)
        us[-1], vs[-1] = compose(swap, us[-1]), compose(swap, vs[-1])
    lam = compose(us[2], compose(us[1], us[0]))
    assert len(list(cycles(lam))) == 1 and compose(vs[2], compose(vs[1], vs[0])) == lam
    assert all(sum(n-len(list(cycles(q))) for q in bank) == n-1 for bank in (us, vs))
    assert compose(vs[0], inverse(us[0])) == f
    assert compose(compose(vs[1], vs[0]), inverse(compose(us[1], us[0]))) == g
    return lam, us, vs, len(starts)


def check_plane_tables(rng):
    plane = connected = 0
    for n in range(1, 6):
        stocks = tuple(permutations(range(n)))
        unit = tuple(range(n))
        for f, g in product(stocks, repeat=2):
            data = plane_factors(f, g)
            if data is None:
                continue
            plane += 1
            if data[-1] == 1:
                connected += 1
                if n <= 3 or rng.randrange(500) == 0:
                    lam, u, v, _ = data
                    s = rng.choice(stocks)
                    expected = four_row_group((unit, f, g, s))
                    expected.simplify()
                    got = lift(lam, ((u, v, s), (u, v, unit)))[0]
                    assert got == (expected.countGenerators() == 0)
    print(plane, "planar tables factored;", connected, "connected")


def main():
    rng = Random(2402)
    check_plane_tables(rng)
    for e in range(1, 7):
        lam = tuple((i+1) % e for i in range(e))
        facts = factorizations(lam)
        assert len(facts) == comb(3*e, e)//(2*e+1)
        stock = list(permutations(range(e)))
        samples = successes = all_moving = 0
        for _ in range(30):
            data = [(rng.choice(facts), rng.choice(facts), rng.choice(stock)) for _ in range(2)]
            yes, moving = lift(lam, data)
            successes += yes
            all_moving += yes and moving
            samples += 1
        guaranteed = [(rng.choice(facts), rng.choice(facts), tuple(range(e))) for _ in range(2)]
        assert lift(lam, guaranteed)[0]
        print(e, len(facts), samples, successes, all_moving)


if __name__ == '__main__':
    main()
