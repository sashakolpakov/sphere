"""Check the component involution after killing a prescribed set of template letters."""
from collections import Counter
from itertools import combinations, permutations

from verify_square_component_registrations import template
from verify_triangular_partition_sphere_transfer import planar_connected


def components(vertices, pairs):
    neighbours = {v: [] for v in vertices}
    for x, y in pairs:
        neighbours[x].append(y)
        neighbours[y].append(x)
    numbered, bipartite = {}, []
    for x in neighbours:
        if x in numbered:
            continue
        index = len(bipartite)
        numbered[x] = index
        parity = {x: 0}
        queue = [x]
        good = True
        for v in queue:
            for w in neighbours[v]:
                if w in parity:
                    good &= parity[w] != parity[v]
                else:
                    parity[w] = 1-parity[v]
                    numbered[w] = index
                    queue.append(w)
        bipartite.append(good)
    return numbered, bipartite


def check(a, b, c, d, exceptional, comp, known):
    n = len(a)
    outside = [f for f in range(n) if comp[f] not in known]
    if not outside:
        return None
    outside_set = set(outside)
    arrows = [(f, g) for f in outside for g in (c[f], d[f])]
    doubled = [(x+shift, y+shift) for x, y in arrows for shift in (0, n)]
    equal, inverse = [], []
    residual = 0
    for square in exceptional:
        missing = [i for i, x in enumerate(square) if x in outside_set]
        if not missing:
            continue
        if len(missing) == 1:
            return None
        if len(missing) >= 3:
            residual += 1
            continue
        i, j = missing
        x, y = square[i], square[j]
        if j-i == 2:
            inverse.append((x, y))
            for p in square:
                if p not in outside_set:
                    doubled.append((a[p], n+b[p]))
        else:
            equal.append((x, y))
            if a[x] == y:
                p, q = b[x], b[y]
                assert a[p] == q
                doubled.extend(((x, y), (n+b[p], n+b[q])))
            else:
                p, q = a[x], a[y]
                assert b[p] == q
                doubled.extend(((a[p], a[q]), (n+x, n+y)))
    bank, _ = components(outside + [n+x for x in outside], doubled)
    mirror = {bank[x]: bank[x+n] for x in outside}
    mirror.update({bank[x+n]: bank[x] for x in outside})
    assert all(mirror[bank[x]] == bank[x+n] and mirror[bank[x+n]] == bank[x] for x in outside)
    swaps = sum(i != j for i, j in mirror.items())//2
    fixed = sum(i == j for i, j in mirror.items())
    collapsed, _ = components(outside, arrows + equal)
    _, types = components(set(collapsed.values()), [(collapsed[x], collapsed[y]) for x, y in inverse])
    assert (swaps, fixed) == (types.count(True), types.count(False))
    return swaps, fixed, residual


def census(q):
    n = 4*q
    a = tuple(i^1 for i in range(n))
    b = tuple(i^3 for i in range(n))
    stats = Counter()
    for c in permutations(range(n)):
        if not planar_connected(a, c) or not planar_connected(b, c):
            continue
        stats['tables'] += 1
        d, _, exceptional = template(a, b, c)
        comp, types = components(range(n), [(i, j) for i in range(n) for j in (c[i], d[i])])
        for k in range(1, len(types)):
            for known in combinations(range(len(types)), k):
                result = check(a, b, c, d, exceptional, comp, set(known))
                if result is not None:
                    swaps, fixed, residual = result
                    stats['closures'] += 1
                    stats['free'] += bool(swaps)
                    stats['order two'] += bool(fixed)
                    stats['no further rows'] += not residual
    return dict(stats)


if __name__ == '__main__':
    print(census(1), flush=True)
    print(census(2), flush=True)
