"""Exhaust template registrations and check the square propagation rule."""

import argparse
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import factorial, prod

from regina import engine as regina
from verify_triangular_partition_sphere_transfer import partition, read_from_table, sphere_table
from verify_two_fixed_square_involutions import expanded_rows, square_table


def template(a, b, c):
    names = partition(c)
    d = list(range(len(c)))
    roles = [0]*len(c)
    exceptional = []
    for first in range(0, len(c), 4):
        square = [first, a[first], b[a[first]], b[first]]
        for i in range(4):
            f, g, v, w = (square[(i+j) % 4] for j in range(4))
            if names[f] == names[g]:
                d[f], d[g], d[v], d[w] = g, f, w, v
                roles[f] = roles[g] = 1 + 2*(i % 2)
                roles[v] = roles[w] = roles[f]+1
                break
        else:
            exceptional.append(tuple(square))
    return tuple(d), roles, exceptional


def reading(c, d, roles, root):
    order = [root]
    label = {root: 0}
    shape = []
    for i in order:
        for j in (c[i], d[i]):
            if j not in label:
                label[j] = len(order)
                order.append(j)
        shape.append((roles[i], label[c[i]], label[d[i]]))
    return tuple(shape), tuple(order)


def types(c, d, roles):
    todo = set(range(len(c)))
    by_type = defaultdict(list)
    while todo:
        _, orbit = reading(c, d, roles, min(todo))
        todo.difference_update(orbit)
        charts = [reading(c, d, roles, i) for i in orbit]
        canon = min(shape for shape, _ in charts)
        by_type[canon].append([order for shape, order in charts if shape == canon])
    return list(by_type.values())


def joins(classes, size):
    partial = []
    for group in classes:
        options = []
        for target in permutations(group):
            for order in product(*target):
                options.append([(x, y) for src, dest in zip(group, order)
                                for x, y in zip(src[0], dest)])
        partial.append(options)
    for sets in product(*partial):
        phi = [None]*size
        for pairs in sets:
            for x, y in pairs:
                phi[x] = y
        yield phi


def seed_certificate(classes, exceptional):
    orbits = [occ[0] for group in classes for occ in group]
    comp = {x: j for j, orbit in enumerate(orbits) for x in orbit}
    for s in range(1, len(orbits)+1):
        for seeds in combinations(range(len(orbits)), s):
            known = set(seeds)
            before = -1
            while len(known) != before:
                before = len(known)
                for square in exceptional:
                    missing = [comp[x] for x in square if comp[x] not in known]
                    if len(missing) == 1:
                        known.add(missing[0])
            if len(known) == len(orbits):
                return [orbits[i][0] for i in seeds]
    raise AssertionError('all components are always a seed set')


def propagate(c, d, a, b, seeds):
    forward, reverse = {}, {}

    def assign(i, j):
        agenda = [(i, j)]
        for x, y in agenda:
            if x in forward:
                assert forward[x] == y
                continue
            assert y not in reverse
            forward[x], reverse[y] = y, x
            agenda.extend(((c[x], c[y]), (d[x], d[y])))
    for x, y in seeds:
        assign(x, y)
    size = -1
    while size != len(forward):
        size = len(forward)
        for p, image in list(forward.items()):
            q = reverse.get(b[image])
            if q is not None and a[q] in forward:
                assign(a[p], b[forward[a[q]]])
    return forward


def check(tri, solver):
    rows, old = expanded_rows(tri)
    native, q = square_table(rows, old, solver)
    _, (a, b, c) = read_from_table(native)
    d, roles, exceptional = template(a, b, c)
    classes = types(c, d, roles)
    seeds = seed_certificate(classes, exceptional)
    assert len(propagate(c, d, a, b, [(s, s) for s in seeds])) == len(c)
    total = prod(factorial(len(group))*len(group[0])**len(group) for group in classes)
    assert total < 20000
    counts = Counter()
    native_status = {}
    for phi in joins(classes, len(c)):
        inv = {v: k for k, v in enumerate(phi)}
        other = tuple(inv[b[y]] for y in phi)
        if any(a[other[i]] != other[a[i]] or a[i] == other[i] for i in range(len(c))):
            continue
        counts['square'] += 1
        if other not in native_status:
            tri2 = sphere_table((a, other, c))
            tri2.simplify()
            native_status[other] = tri2.isSphere()
        counts['sphere'] += native_status[other]
    print(tri.isoSig(), 'q, exceptional, components, seeds, registrations, square joins, sphere joins:',
          q, len(exceptional), sum(map(len, classes)), len(seeds), total, counts['square'], counts['sphere'],
          flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('solver')
    solver = parser.parse_args().solver
    for tri in (regina.Example3.threeSphere(), regina.Example3.sphere(), regina.Example3.simplicialSphere(),
                regina.Example3.lens(5, 2), regina.Example3.lens(3, 1), regina.Example3.s2xs1()):
        check(tri, solver)
