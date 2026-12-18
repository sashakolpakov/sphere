"""Install the third common-alphabet cycle family after the original two."""

from collections import defaultdict
from itertools import combinations

from verify_geodesic_packed_transports import (
    add_boundaries, add_returns, change_packed_pairing, check_action, cycles, detached,
    eliminate_short_rows, site, subgraph, then,
)
from verify_pairing_triples_in_the_modular_count import word_class
from verify_phase_port_cyclic_repair import cyclic_reduce


def extend(pi, lam):
    k = len(pi)
    inv = {x: i for i, x in enumerate(pi)}
    nu = [inv[lam[j]] for j in pi]
    original = detached(pi)
    source = add_returns(original, pi)
    table = change_packed_pairing(pi, nu, source)
    base = add_boundaries(table, subgraph(pi, original, table))
    e, r, t, labels = [list(row) for row in base]
    old_len = len(e)
    old_j = then(original[1], original[2])
    j = then(table[1], table[2])
    new_j = then(r, t)
    faces = cycles(then(r, e))
    pos = {d: (v, h) for v, o in enumerate(faces) for h, d in enumerate(o)}
    turns = defaultdict(list)
    used = set()

    def flag(owner, local, colour):
        return 3*site(local, owner, pi)+colour

    for orbit in cycles([inv[lam[i]] for i in range(k)]):
        row = []
        for i in orbit:
            # Reverse X_i and S_i, then traverse the second numerical neutral lane.
            row.extend((j[flag(i, 13, 2)], j[old_j[flag(i, 1, 2)]],
                        j[old_j[flag(i, 17, 0)]], flag(inv[i], 2, 2),
                        flag(inv[lam[i]], 23, 2)))
        for prev, d in zip(row[-1:]+row[:-1], row):
            vertex, x = pos[new_j[prev]]
            endpoint, y = pos[d]
            assert vertex == endpoint
            turns[vertex].append(sorted((x, y)))
        start = len(e)
        for d in row:
            n = len(e)
            for offset, corner in enumerate((d, new_j[d])):
                assert corner not in used
                used.add(corner)
                r.append(r[corner])
                r[corner] = n+offset
                labels.append(labels[corner])
            t.extend((n+1,n))
            e.extend((None,None))
        end = len(e)
        for n in range(start+1,end,2):
            nxt = n+1 if n+1 < end else start
            e[n], e[nxt] = nxt, n
    for chords in turns.values():
        for (a,b),(c,d) in combinations(chords, 2):
            assert len({a,b,c,d}) == 4 and (a<c<b) == (a<d<b)
    assert len(e) == 228*k and then(t,e)[:old_len] == then(base[2],base[0])
    check_action((e,r,t,labels))

    if len(cycles(lam))+len(cycles([(x+1) % k for x in lam])) == k+1:
        te = then(table[2], table[0])
        images, rest = eliminate_short_rows(max(table[3]), [[table[3][d] for d in o] for o in cycles(te)])
        assert not rest
        rename = {0: 0}
        for i in range(k):
            a = images[site(0, i, pi)+1]
            rename[a], rename[-a] = i+1, -i-1
        def evaluate(d):
            z = labels[d]
            return rename[images[abs(z)]*(1 if z > 0 else -1)]
        actual = [word_class(tuple(cyclic_reduce(evaluate(d) for d in o)))
                  for o in cycles(then(t,e)) if o[0] >= len(table[0])]
        inverse_lam = {x:i for i,x in enumerate(lam)}
        steps = (pi, [(x+1) % k for x in pi], [inverse_lam[x] for x in pi])
        expected = [word_class(tuple(i+1 for i in o)) for step in steps for o in cycles(step)]
        assert sorted(actual) == sorted(expected*2)


if __name__ == '__main__':
    for pi,lam in [([0],[0]), ([2,0,1],[2,1,0]), ([2,4,0,1,3],[4,0,1,2,3]),
                   ([2,4,0,1,3],[1,2,3,4,0]), ([1,0,5,4,3,2],[2,0,1,5,3,4])]:
        extend(pi, lam)
    print('Verified all three common-alphabet cycle families on the expanded coset arrays.')
