"""Recover signed-table fibres and check the two-colour test by sphere recognition."""

from collections import defaultdict
from functools import cache
from itertools import permutations, product

from verify_forest_enrichment_of_return_orders import first_return
from verify_full_wreath_native_doubling import compose, inverse, triangulation
from verify_incidence_path_splices import cycles
from verify_splicing_crossing_sphere_orders import rim, rows


def matrix(p0, p1, p2):
    return tuple(tuple((y == j) + (z == j) - (x == j) for j in range(len(p0)))
                 for x, y, z in zip(p0, p1, p2))


def completions(signed):
    n = len(signed)
    negative = [i for i, row in enumerate(signed) if -1 in row]
    positive = [i for i in range(n) if i not in negative]
    result = set()
    for bits in product(range(2), repeat=n):
        targets = [[None] * n for _ in range(3)]
        for i in negative:
            row = signed[i]
            targets[0][i] = row.index(-1)
            pair = [j for j, v in enumerate(row) for _ in range(v)]
            targets[1][i], targets[2][i] = pair[bits[i]], pair[1-bits[i]]
        for i in positive:
            targets[1+bits[i]][i] = signed[i].index(1)
        missing = [{j for j in range(n) if j not in partial} for partial in targets]
        if missing[1] & missing[2] or missing[0] != missing[1] | missing[2]:
            continue
        if any(len(gap) != partial.count(None) for gap, partial in zip(missing, targets)):
            continue
        for first, second in product(permutations(missing[1]), permutations(missing[2])):
            full = [partial[:] for partial in targets]
            for k, images in ((1, first), (2, second)):
                gaps = [i for i in positive if targets[k][i] is None]
                for i, j in zip(gaps, images):
                    full[k][i] = full[0][i] = j
            result.add(tuple(tuple(p) for p in full))
    return result


def check_fibres(n):
    fibres = defaultdict(set)
    for triple in product(permutations(range(n)), repeat=3):
        fibres[matrix(*triple)].add(triple)
    for signed, fibre in fibres.items():
        assert completions(signed) == fibre
    return len(fibres)


@cache
def cycle_count(p):
    return len(cycles(p))


@cache
def native(a, q, r):
    b = compose(q, inverse(r))
    return triangulation(rows(a, b, r)).isSphere()


def check_candidate(a, q, r, t, u):
    b, d = compose(q, inverse(r)), compose(a, inverse(r))
    new_a = compose(inverse(t), a)
    new_q = compose(inverse(u), q)
    new_r = compose(inverse(t), compose(inverse(u), r))
    red = cycle_count(new_a) + cycle_count(compose(b, t)) - cycle_count(a) - cycle_count(b)
    blue = cycle_count(new_q) + cycle_count(compose(d, u)) - cycle_count(q) - cycle_count(d)
    if cycle_count(new_r) != 1:
        return None
    assert red + blue <= 0
    assert native(new_a, new_q, new_r) == (red + blue == 0)
    return red, blue


def check_moves(n):
    r = rim(n)
    stock = tuple(permutations(range(n)))
    supports = {p: {i for i in range(n) if p[i] != i} for p in stock}
    full = spheres = transfers = 0
    for a, q in product(stock, repeat=2):
        if not native(a, q, r):
            continue
        red = [p for p in stock if supports[p].isdisjoint(supports[q])]
        blue = [p for p in stock if supports[p].isdisjoint(supports[a])]
        for t, u in product(red, blue):
            if not supports[t].isdisjoint(supports[u]):
                continue
            result = check_candidate(a, q, r, t, u)
            if result is not None:
                cr, cb = result
                full += 1
                spheres += (cr + cb == 0)
                transfers += (cr != 0 and cr + cb == 0)
    return full, spheres, transfers


def labels(n, edges):
    components = list(range(n))

    def root(i):
        while i != components[i]:
            components[i] = components[components[i]]
            i = components[i]
        return i

    for i, j in edges:
        components[root(i)] = root(j)
    return tuple(root(i) for i in range(n))


def check_packets(n):
    r = rim(n)
    stock = tuple(permutations(range(n)))
    count = 0
    for a, q in product(stock, repeat=2):
        if not native(a, q, r):
            continue
        b, d = compose(q, inverse(r)), compose(a, inverse(r))
        choices = [([0] + ([1] if q[i] == i else []) + ([2] if a[i] == i else []))
                   for i in range(n)]
        for colours in product(*choices):
            red = tuple(i for i in range(n) if colours[i] == 1)
            blue = tuple(i for i in range(n) if colours[i] == 2)
            marks = red + blue
            if not marks:
                continue
            aa = first_return(a, red) + tuple(len(red)+j for j in first_return(q, blue))
            bb = first_return(b, red) + tuple(len(red)+j for j in first_return(d, blue))
            hh = first_return(r, marks)
            k, face = compose(inverse(aa), hh), compose(bb, aa)
            indices = tuple(range(len(marks)))
            mark_labels = labels(len(marks), list(zip(indices, k)) + list(zip(indices, face)))
            rotation_labels = labels(len(marks), list(zip(indices, aa)) + list(zip(indices, bb)))
            fixed_edges = [(i, n+r[i]) for i in range(n)]
            fixed_edges.extend((i, n+i) for i in range(n) if colours[i] == 0)
            fixed_edges.extend((i, n+a[i]) for i in range(n) if colours[i] != 2)
            fixed_edges.extend((i, n+q[i]) for i in range(n) if colours[i] != 1)
            static = labels(2*n, fixed_edges)
            packets = len(set(static))
            assert packets == len(set(mark_labels)) == 1+cycle_count(face)-len(set(rotation_labels))
            assert len({(static[i], v) for i, v in zip(marks, mark_labels)}) == packets
            count += 1
    return count


def compensation(blocks):
    n = 4*blocks
    r, q = rim(n), tuple(range(n))
    t, u = list(q), list(q)
    for i in range(0, n, 4):
        t[i], t[i+2] = i+2, i
        u[i+1], u[i+3] = i+3, i+1
    t, u = tuple(t), tuple(u)
    assert native(t, q, r)
    assert check_candidate(t, q, r, t, u) == (2*blocks, -2*blocks)


if __name__ == '__main__':
    for n in range(1, 5):
        print(f'{n} sites: {check_fibres(n)} signed matrices, (full, spheres, transfers) = {check_moves(n)}, {check_packets(n)} static decompositions')
    for blocks in range(1, 8):
        compensation(blocks)
    print('Verified simultaneous component transfers through 7 disjoint pairs of transpositions.')
