"""Read the two-band paths, apply both matching batches and check their words."""

from collections import defaultdict
from itertools import product

from cut_registered_corner_ribbon import cut_normal_ribbon
from verify_adaptive_ribbon_cap_voltages import verify_flat
from verify_doubled_order_pair_cancellations import doubled_order
from verify_primitive_ribbon_fillings import freely_reduce, inverse_word
from verify_reversing_cycle_registrations import compose, cycles, inverse
from verify_root_broken_secondary_rim_pivots import (
    build_root_broken_prism, pivot_free_words,
)


def reduce_word(letters):
    return freely_reduce(letters, int.__neg__)


def disk_index(rotation):
    return {x: i for i, disk in enumerate(cycles(rotation)) for x in disk}


def replace(words, substitutions):
    return tuple(reduce_word(substitutions.get(abs(x), abs(x)) * (1 if x > 0 else -1)
                             for x in word) for word in words)


def cap_batch(rotation, opposite, words, curves):
    """Keep each old dart and record (curve, turn, side, inner) on the new ports."""
    signs = [1 if x < y else -1 for x, y in enumerate(opposite)]
    cut, across, _, sources = cut_normal_ribbon(rotation, opposite, signs, curves)
    first, last = {}, {}
    for x, original in enumerate(sources):
        first.setdefault(original, x)
        last[original] = x
    faces, partners = list(cut), list(across)
    expanded = [words[x] for x in sources]
    history = list(sources)
    for number, curve in enumerate(curves):
        rings = ([], [])
        prefix = ()
        for turn, dart in enumerate(curve):
            prefix = reduce_word((*prefix, *words[dart]))
            arrival, departure = opposite[dart], curve[(turn+1) % len(curve)]
            for side, (source, target) in enumerate(((arrival, departure), (departure, arrival))):
                a, b = first[source], last[target]
                assert faces[a] == b
                outer = len(faces)
                faces[a] = outer
                faces.extend((b, 0))
                partners.extend((outer+1, outer))
                expanded.extend((inverse_word(prefix), prefix))
                rings[side].append(outer+1)
                history.extend(((number, turn, side, 0), (number, turn, side, 1)))
        for ring, direction in zip(rings, (-1, 1)):
            for i, dart in enumerate(ring):
                faces[dart] = ring[(i+direction) % len(ring)]
    return tuple(faces), tuple(partners), tuple(expanded), history


def merge_tree(rotation, opposite, words, history):
    """Contract the two cap turns between the central disk and each private pocket."""
    disk = disk_index(rotation)
    chosen = [x for x, tag in enumerate(history)
              if isinstance(tag, tuple) and tag[1] in (2, 5) and tag[3] == 1]
    adjacent = defaultdict(list)
    removed = set()
    for x in chosen:
        y = opposite[x]
        adjacent[disk[x]].append(x)
        adjacent[disk[y]].append(y)
        removed.update((x, y))
    root = max(adjacent, key=lambda i: len(adjacent[i]))
    prefixes = {root: ()}
    pending = [root]
    while pending:
        start = pending.pop()
        for x in adjacent[start]:
            target = disk[opposite[x]]
            word = reduce_word((*prefixes[start], *words[x]))
            if target not in prefixes:
                prefixes[target] = word
                pending.append(target)
            else:
                assert prefixes[target] == word
    assert len(prefixes) == len(chosen) + 1 == len(adjacent)
    retained = [x for x in range(len(rotation)) if x not in removed]
    rank = {x: i for i, x in enumerate(retained)}
    new_rotation, new_words = [], []
    for x in retained:
        y = rotation[x]
        while y in removed:
            y = rotation[opposite[y]]
        new_rotation.append(rank[y])
        new_words.append(reduce_word((*prefixes.get(disk[x], ()), *words[x],
                                      *inverse_word(prefixes.get(disk[opposite[x]], ())))))
    new_opposite = tuple(rank[opposite[x]] for x in retained)
    verify_flat(new_rotation, new_opposite, new_words)
    return tuple(new_rotation), new_opposite, tuple(new_words), [history[x] for x in retained]


def port_chart(mu):
    m = len(mu)
    k = 2*m+1
    data = build_root_broken_prism(k, 1, 0, doubled_order([m-1-j for j in mu]))
    rho, triples, rim = data[0], data[2], data[3]
    labels = tuple(data[8])*2
    rotation, ordinary, reversal = data[9:12]
    f, q = compose(ordinary, rotation), compose(inverse(rotation), reversal)
    positive = pivot_free_words(rho, triples)
    words = tuple(positive[x-1] if x > 0 else inverse_word(positive[-x-1]) for x in labels)

    def port(layer, bottom, role, i, slot):
        return layer*len(data[7]) + 3*(bottom*len(rim) + role*len(rho) + i) + slot

    def opening(i):
        return (port(1, 1, 2, i, 2), port(0, 0, 0, i, 0), port(1, 0, 3, 2*k+i, 0))

    pairs = [opening(2*b+1) + opening(2*b+2) for b in range(m)]
    f, q, words, history = cap_batch(f, q, words, pairs)
    words = replace(words, {2*b+3: -(2*b+2) for b in range(m)})
    f, q, words, history = merge_tree(f, q, words, history)
    copies = defaultdict(list)
    for x, old in enumerate(history):
        copies[old].append(x)
    disk = disk_index(f)
    large = sorted(cycles(f), key=len, reverse=True)[:2]
    hubs = {disk[face[0]] for face in large}
    paths = {}
    for b in range(m):
        a, s = 2*b+1, 2*b+2
        _, j, ell = triples[a]
        _, jj, ee = triples[s]
        for role, i in (('A', a), ('O', s), ('B', j), ('b', ee), ('C', ell), ('c', jj)):
            options = product(copies[port(1, 0, 2, i, 2)], copies[port(1, 0, 1, rho[i], 0)])
            path, = [(x, y) for x, y in options if disk[q[x]] == disk[y]
                     and disk[x] in hubs and disk[q[y]] in hubs]
            paths[role, b] = path
            image = reduce_word(v for x in path for v in words[x])
            assert image == {'A': (2*b+2,), 'B': (-2*b-2,), 'b': (-2*b-2,)}.get(role, ())

    upper = next(face for face in large if paths['A', 0][0] in face)
    lower = next(face for face in large if q[paths['A', 0][-1]] in face)
    order = inverse(mu)
    for face, ports, expected in (
        (upper, {p[0]: r for r, p in paths.items()},
         [(r, b) for b in range(m) for r in 'BbO'] +
         [(r, order[t]) for t in reversed(range(m)) for r in 'CAc']),
        (lower, {q[p[-1]]: r for r, p in paths.items()},
         [(r, b) for b in reversed(range(m)) for r in 'OA'] +
         [(r, order[t]) for t in range(m) for r in 'cbBC']),
    ):
        actual = [ports[x] for x in face if x in ports]
        start = actual.index(expected[0])
        assert actual[start:] + actual[:start] == expected
    return f, q, words, paths


def first_matching(pi):
    h = len(pi)
    previous = inverse(pi)
    mu = [b for i in range(h) for b in (2*pi[i]+1, 2*previous[i])]
    f, q, words, paths = port_chart(mu)
    first = [(*paths['A', 2*i], *(q[x] for x in reversed(paths['B', mu[2*i]])))
             for i in range(h)]
    f, q, words, history = cap_batch(f, q, words, first)
    words = replace(words, {2*mu[b]+2: -(2*b+2) for b in range(0, 2*h, 2)})
    verify_flat(f, q, words)
    return f, q, words, paths, history


def verify(pi):
    h = len(pi)
    assert all(pi[pi[i]] == i for i in range(h))
    f, q, words, paths, history = first_matching(pi)
    copies = defaultdict(list)
    for x, old in enumerate(history):
        copies[old].append(x)
    disk = disk_index(f)

    def path_copies(b):
        return [(x, y) for x, y in product(*(copies[t] for t in paths['B', b]))
                if disk[q[x]] == disk[y]]

    second = []
    for i in range(h):
        left, right = path_copies(2*i), path_copies(2*i+1)
        (a, b), = [(a, b) for a, b in product(left, right)
                   if disk[a[0]] == disk[b[0]] and disk[q[a[-1]]] == disk[q[b[-1]]]]
        curve = (*a, *(q[x] for x in reversed(b)))
        assert reduce_word(v for x in curve for v in words[x]) == (-4*i-2, -4*pi[i]-2)
        second.append(curve)
    cut_normal_ribbon(f, q, [1 if x < y else -1 for x, y in enumerate(q)], second)


if __name__ == '__main__':
    cases = ((0, 1), (1, 0), (2, 1, 0), (3, 2, 1, 0), (4, 2, 1, 5, 0, 3))
    for case in cases:
        verify(case)
    print('Verified both batches and every cyclic port order in', len(cases), 'physical charts.')
