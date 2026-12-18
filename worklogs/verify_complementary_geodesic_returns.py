"""Install two complementary geodesic comparisons using ordered native corners."""

from collections import defaultdict
from itertools import combinations

from verify_geodesic_packed_transports import (
    add_returns, change_packed_pairing, check_action, cycles, detached, eliminate_short_rows, site, then,
)
from verify_pairing_triples_in_the_modular_count import word_class
from verify_phase_port_cyclic_repair import cyclic_reduce


def attach_walks(source, walks, orders):
    return attach_tagged_walks(source, [[(d, tag) for d in row] for tag, row in walks], orders)


def attach_tagged_walks(source, walks, orders):
    e, r, t, labels = source
    j = then(r, t)
    positions = {d: (v, h) for v, face in enumerate(cycles(then(r, e))) for h, d in enumerate(face)}
    new_e, new_r, new_t, new_labels = [old[:] for old in source]
    slots, turns = defaultdict(list), defaultdict(list)
    for row in walks:
        for (previous, prev_tag), (following, tag) in zip(row[-1:]+row[:-1], row):
            left, right = j[previous], following
            v, x = positions[left]
            w, y = positions[right]
            assert v == w
            turns[v].append(sorted(((x,orders[left].index(prev_tag)), (y,orders[right].index(tag)))))
        start = len(new_e)
        for d, tag in row:
            n = len(new_e)
            for h, corner in enumerate((d,j[d])):
                slots[corner].append((orders[corner].index(tag),n+h))
                new_r.append(None)
                new_labels.append(labels[corner])
            new_t.extend((n+1,n))
            new_e.extend((None,None))
        end = len(new_e)
        for n in range(start+1,end,2):
            next_slot = n+1 if n+1 < end else start
            new_e[n], new_e[next_slot] = next_slot, n
    for chords in turns.values():
        for (a,b),(c,d) in combinations(chords,2):
            assert len({a,b,c,d}) == 4 and (a<c<b) == (a<d<b)
    for d, copies in slots.items():
        ordered = [n for index,n in sorted(copies)]
        assert len({index for index,n in copies}) == len(copies)
        for a,b in zip([d]+ordered, ordered+[r[d]]):
            new_r[a] = b
    check_action((new_e,new_r,new_t,new_labels))
    return new_e, new_r, new_t, new_labels


def four_families(pi, lam):
    k = len(pi)
    inv = {j: i for i, j in enumerate(pi)}
    nu = [inv[lam[p]] for p in pi]
    original = detached(pi)
    source = change_packed_pairing(pi, nu, add_returns(original, pi))
    e, r, t, labels = source
    j = then(r, t)
    old_j = then(original[1], original[2])
    paths, orders = {}, {}

    def dart(owner, role, colour):
        return 3*site(role, owner, pi)+colour

    def reverse(path):
        return [j[d] for d in reversed(path)]

    def store_path(owner, name, path, order):
        paths[owner, name] = path
        for d in path:
            assert d not in orders and j[d] not in orders
            orders[d], orders[j[d]] = order, order[::-1]

    for i in range(k):
        s = [old_j[dart(i,17,0)], old_j[dart(i,1,2)]]
        n = [old_j[dart(i,22,2)], old_j[dart(i,1,1)], 168*k+14*i+5,
             old_j[dart(i,1,0)], old_j[dart(i,17,2)], old_j[dart(i,7,2)]]
        store_path(i, 'S', s, ('n0','n1'))
        store_path(i, 'N', n, ('p1','p0'))
        store_path(i, 'X', [dart(i,13,2)], ('p0','p1','n0','n1'))
        for colour, role, tag in ((1,16,'p1'), (2,23,'n1')):
            lane = [dart(inv[i],2,colour), dart(inv[lam[i]],role,colour)]
            store_path(i, colour, lane, (tag,))

    walks, expected = [], []
    steps = [('n0',[inv[i] for i in range(k)]), ('n1',[inv[lam[i]] for i in range(k)]),
             ('p0',[(a+1) % k for a in pi]), ('p1',[(lam[a]+1) % k for a in pi])]
    for tag, step in steps:
        positive = tag.startswith('p')
        for orbit in cycles(step):
            if positive and 0 in orbit:
                continue
            row = []
            for i in orbit:
                if positive:
                    row.extend(paths[i, 'X'])
                    if tag == 'p1':
                        row.extend(paths[pi[i], 1])
                    row.extend(reverse(paths[step[i], 'N']))
                else:
                    row.extend(reverse(paths[i, 'X']))
                    row.extend(reverse(paths[i, 'S']))
                    if tag == 'n1':
                        row.extend(paths[i, 2])
            walks.append((tag, row))
            expected.append(word_class(tuple((1 if positive else -1)*(i+1) for i in orbit)))

    new_e, new_r, new_t, new_labels = attach_walks(source, walks, orders)
    assert len(new_e) <= 230*k and then(new_t,new_e)[:len(e)] == then(t,e)
    if len(cycles(lam))+len(cycles([(z+1) % k for z in lam])) == k+1:
        images, rest = eliminate_short_rows(max(labels), [[labels[d] for d in o] for o in cycles(then(t,e))])
        assert not rest
        names = {0:0}
        for i in range(k):
            a = images[site(0,i,pi)+1]
            names[a], names[-a] = i+1, -i-1
        def evaluate(d):
            a = new_labels[d]
            return names[images[abs(a)]*(1 if a>0 else -1)]
        actual = [word_class(tuple(cyclic_reduce(evaluate(d) for d in o)))
                  for o in cycles(then(new_t,new_e)) if o[0] >= len(e)]
        assert sorted(actual) == sorted(expected*2)
    return expected


def check_guard(pi, lam):
    k = len(pi)
    g0,g1,g2 = k+1,k+2,0
    p = [g1]+[a+1 for a in pi]+[g0,g2]
    l = [g1]+[a+1 for a in lam]+[g2,g0]
    rows = four_families(p,l)
    guard = {g0+1,g1+1,g2+1}
    assert (-(g0+1),) in rows and (-(g2+1),) in rows
    assert word_class((g1+1,g2+1)) in rows
    remainder = [word_class(tuple(a-(1 if a>0 else -1) for a in w if abs(a) not in guard)) for w in rows]
    inverse_lam = {x: i for i,x in enumerate(lam)}
    steps = (pi, [inverse_lam[a] for a in pi], [(a+1)%k for a in pi], [(lam[a]+1)%k for a in pi])
    expected = [word_class(tuple(i+1 for i in o)) for step in steps for o in cycles(step)]
    assert sorted(w for w in remainder if w) == sorted(expected)


if __name__ == '__main__':
    for pi,lam in [([0],[0]), ([2,0,1],[2,1,0]), ([2,4,0,1,3],[4,0,1,2,3]),
                   ([2,4,0,1,3],[1,2,3,4,0]), ([1,0,5,4,3,2],[2,0,1,5,3,4])]:
        check_guard(pi,lam)
    print('Verified the four complementary cycle systems and the three guard deletions.')
