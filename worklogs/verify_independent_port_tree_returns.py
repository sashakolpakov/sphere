"""Install two independent geodesic comparisons, using packed roles and a port tree."""

from verify_complementary_geodesic_returns import attach_walks
from verify_geodesic_packed_transports import change_packed_pairing
from verify_pairing_triples_in_the_modular_count import word_class
from verify_port_tree_factorization import (
    add_returns, cyclic_reduce, cycles, detached, eliminate_short_rows, install, site, spine_paths, then,
)


def geodesic_factors(mu):
    k = len(mu)
    factors = []
    for block in cycles(mu):
        ordered = sorted(block)
        assert all(mu[i] == ordered[h-1] for h, i in enumerate(ordered))
        factors.extend(zip(ordered, ordered[1:]))
    initial = len(factors)
    current = list(mu)
    for i in range(k):
        want = (i-1) % k
        if current[i] != want:
            h = current.index(want)
            factors.append((current[i], want))
            current[i], current[h] = current[h], current[i]
    assert len(factors) == k-1, "The blocks must be noncrossing in the numerical cycle."
    return factors, initial


def paths_for_independent_lanes(pi, lam, mu):
    k = len(pi)
    inv = {p: i for i, p in enumerate(pi)}
    original = detached(pi)
    current = change_packed_pairing(pi, [inv[lam[p]] for p in pi], add_returns(original, pi))
    base_paths = spine_paths(original, pi)
    old_j = then(current[1], current[2])
    factors, steps = geodesic_factors(mu)
    source, intervals = install(current, base_paths, factors)
    e, r, t, _ = source
    j = then(r, t)
    tree = sorted({q for stem, back, _ in base_paths for d in stem + back for q in (d,old_j[d])})
    incoming = {d: len(current[0]) + 2*h + 1 for h, d in enumerate(tree)}
    faces = cycles(then(r, e))
    at = {d: v for v, face in enumerate(faces) for d in face}
    exposed = [None]*k
    paths = {}
    for i, (stem, back, x) in enumerate(base_paths):
        paths[i, 'S'] = [j[old_j[d]] for d in stem]
        paths[i, 'N'] = [incoming[d] for d in back]
        paths[i, 'X'] = [x]
        paths[i, 'L'] = [3*site(2, inv[i], pi) + 2, 3*site(23, inv[lam[i]], pi) + 2]
        paths[i, 'M'] = []
        exposed[pi[i]] = at[j[x]]
    directed = {}
    for (u, v), active in zip(factors[:steps], intervals[:steps]):
        for i, h in ((u,v), (v,u)):
            dart, = (d for d in active[i][:2] if at[d] == exposed[i] and at[j[d]] == exposed[h])
            directed[i,h] = dart
    for block in cycles(mu):
        ascending = sorted(block)
        for lo, hi in zip(ascending, ascending[1:]):
            paths[hi, 'M'] = [directed[hi,lo]]
        paths[ascending[0], 'M'] = [directed[lo,hi] for lo,hi in zip(ascending,ascending[1:])]

    tags = {}
    for (i, name), path in paths.items():
        if path:
            assert all(at[j[d]] == at[q] for d, q in zip(path, path[1:]))
            tags[path[0]], tags[j[path[-1]]] = name, name.lower()
    for i, h in enumerate(exposed):
        sequence = ''.join(tags[d] for d in faces[h] if d in tags)
        ordinary = 'SLlx' + ('n' if i < k-1 else '') + ('mM' if mu[i] != i else '')
        assert len(sequence) == len(ordinary) and ordinary in sequence*2
    return source, paths


def four_returns(pi, lam, mu):
    k = len(pi)
    inv = {p: i for i, p in enumerate(pi)}
    source, paths = paths_for_independent_lanes(pi, lam, mu)
    e, r, t, labels = source
    j = then(r, t)
    orders = {}
    slot_orders = {'S': '201', 'X': 'p201', 'N': 'p', 'L': '1', 'M': '2'}
    for (_, name), path in paths.items():
        for d in path:
            assert d not in orders and j[d] not in orders
            orders[d], orders[j[d]] = slot_orders[name], slot_orders[name][::-1]

    def reverse(path):
        return [j[d] for d in reversed(path)]

    walks, expected = [], []
    for tag, step in [('0', [inv[i] for i in range(k)]), ('1', [inv[x] for x in lam]),
                      ('2', [inv[x] for x in mu]), ('p', [(v+1) % k for v in pi])]:
        for orbit in cycles(step):
            if tag == 'p' and 0 in orbit:
                continue
            row = []
            for i in orbit:
                if tag == 'p':
                    row.extend(paths[i,'X'] + reverse(paths[step[i],'N']))
                else:
                    row.extend(reverse(paths[i,'X']) + reverse(paths[i,'S']))
                    if tag != '0':
                        row.extend(paths[i,'L' if tag == '1' else 'M'])
            walks.append((tag, row))
            expected.append(word_class(tuple((i+1) * (1 if tag == 'p' else -1) for i in orbit)))
    new_e, _, new_t, new_labels = attach_walks(source, walks, orders)
    assert len(new_e) <= 262*k-8
    assert then(new_t, new_e)[:len(e)] == then(t, e)
    images, residual = eliminate_short_rows(max(labels), [[labels[d] for d in row] for row in cycles(then(t,e))])
    assert not residual
    names = {0: 0}
    for i in range(k):
        a = images[site(0,i,pi)+1]
        names[a], names[-a] = i+1, -i-1

    def evaluate(d):
        name = new_labels[d]
        return names[images[abs(name)] * (1 if name > 0 else -1)]

    actual = [word_class(tuple(cyclic_reduce(evaluate(d) for d in row)))
              for row in cycles(then(new_t, new_e)) if row[0] >= len(e)]
    assert sorted(actual) == sorted(expected*2)
    return expected


def check_guard(pi, lam, mu):
    k = len(pi)
    guard = k+1
    p = [guard] + [i+1 for i in pi] + [0]
    l = [guard] + [i+1 for i in lam] + [0]
    m = [0] + [i+1 for i in mu] + [guard]
    rows = four_returns(p, l, m)
    assert (-(guard+1),) in rows and (-1,) in rows
    reduced = [word_class(tuple((abs(a)-1) * (1 if a>0 else -1)
                                for a in row if abs(a) not in (1,guard+1))) for row in rows]
    inv_l = {q: i for i, q in enumerate(lam)}
    inv_m = {q: i for i, q in enumerate(mu)}
    steps = [pi, [(q+1) % k for q in pi], [inv_l[q] for q in pi], [inv_m[q] for q in pi]]
    expected = [word_class(tuple(i+1 for i in orbit)) for step in steps for orbit in cycles(step)]
    assert sorted(row for row in reduced if row) == sorted(expected)


if __name__ == '__main__':
    for p, l, m in [([0], [0], [0]), ([2,0,1], [2,1,0], [1,0,2]),
                    ([3,2,0,4,1], [1,0,2,4,3], [4,3,2,1,0]),
                    ([3,2,0,4,1], [4,0,1,2,3], [1,0,3,2,4]),
                    ([5,0,4,2,1,3], [2,0,1,5,3,4], [5,3,2,1,0,4])]:
        check_guard(p, l, m)
    print("Verified four independent cycle systems and restoration of the full clock with two guards.")
