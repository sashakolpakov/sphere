"""Sew one polygon per even permutation orbit and read all surviving shift words."""

from collections import defaultdict
from itertools import product

from verify_reversing_cycle_registrations import cycles
from verify_two_matching_batches_on_paired_prisms import (
    cap_batch, disk_index, first_matching, inverse_word, reduce_word, verify_flat,
)


def verify(permutation):
    h = len(permutation)
    f, q, words, paths, history = first_matching(permutation)
    disk = disk_index(f)
    copies = defaultdict(list)
    for x, original in enumerate(history):
        copies[original].append(x)
    direct, opening = {}, {}
    for (role, block), path in paths.items():
        for x, y in product(*(copies[t] for t in path)):
            if disk[q[x]] != disk[y]:
                continue
            u, v = disk[x], disk[q[y]]
            weight = reduce_word((*words[x], *words[y]))
            key = role, block, u, v, weight
            assert key not in direct
            direct[key] = x, y
            if role == 'O':
                opening[block] = u, v
    upper = [opening[2*i][0] for i in range(h)]
    lower = [opening[2*i][1] for i in range(h)]
    orbits = list(cycles(permutation))
    orbit_id = {i: j for j, orbit in enumerate(orbits) for i in orbit}
    curves, prefixes, substitutions = [], {}, {}
    for orbit in orbits:
        if len(orbit) % 2:
            raise ValueError('An even cycle is required for the alternating traversal')
        prefix, curve = (), []
        for j, i in enumerate(orbit):
            prefixes[i] = prefix
            prefix = (*prefix, -4*i-2)
            if j % 2:
                path = direct['A', 2*i, upper[permutation[i]], lower[i], (4*i+2,)]
                curve.extend(q[x] for x in reversed(path))
            else:
                curve.extend(direct['B', 2*i, upper[i], lower[permutation[i]], (-4*i-2,)])
        assert reduce_word(v for x in curve for v in words[x]) == prefix
        z = prefix[-1]
        substitutions[z], substitutions[-z] = inverse_word(prefix[:-1]), prefix[:-1]
        curves.append(curve)

    def quotient(word):
        return reduce_word(y for x in word for y in substitutions.get(x, (x,)))

    f, q2, words, history = cap_batch(f, q, words, curves)
    words = [quotient(w) for w in words]
    verify_flat(f, q2, words)
    trace = defaultdict(list)
    for x, original in enumerate(history):
        trace[original].append(x)
    disk = disk_index(f)
    tree, roots = set(), []
    for j, curve in enumerate(curves):
        roots.append(disk[trace[j, 1, 0, 1][0]])
        for turn in range(1, len(curve), 2):
            for side in range(2):
                x, = trace[j, turn, side, 1]
                tree.add(min(x, q2[x]))
    for i in range(h):
        routes = [direct['O', 2*i, upper[i], lower[i], ()]]
        if i == orbits[orbit_id[i]][0]:
            other, = [path for (role, _, u, v, weight), path in direct.items()
                      if role == 'c' and (u, v) == (upper[i], lower[i]) and not weight]
            routes.append(other)
        for path in routes:
            for original in path:
                x, = trace[original]
                tree.add(min(x, q2[x]))
    adjacency = defaultdict(list)
    for x in tree:
        adjacency[disk[x]].append(x)
        adjacency[disk[q2[x]]].append(q2[x])
    gauges, component = {}, {}
    for j, root in enumerate(roots):
        assert root not in gauges
        gauges[root], component[root] = (), j
        pending = [root]
        while pending:
            u = pending.pop()
            for x in adjacency[u]:
                v = disk[q2[x]]
                weight = reduce_word((*gauges[u], *words[x]))
                if v not in gauges:
                    gauges[v], component[v] = weight, j
                    pending.append(v)
                else:
                    assert gauges[v] == weight and component[v] == j
    assert len(tree)+len(orbits) == len(gauges) == len(adjacency)
    for i in range(h-1):
        original = direct['O', 2*i+1, upper[i+1], lower[i], ()]
        x, y = (trace[t][0] for t in original)
        u, v = disk[x], disk[q2[y]]
        assert (component[u], component[v]) == (orbit_id[i+1], orbit_id[i])
        weight = reduce_word((*gauges[u], *words[x], *words[y], *inverse_word(gauges[v])))
        assert weight == quotient((*prefixes[i+1], *inverse_word(prefixes[i])))
    return len(orbits), len(tree)


if __name__ == '__main__':
    for p in ((3, 2, 1, 0), (1, 2, 3, 0, 7, 6, 5, 4),
              (8, 3, 7, 9, 6, 1, 4, 2, 5, 0, 11, 10)):
        print(p, verify(p), flush=True)
