"""Verify the native interval switches of the negative and displaced positive paths."""

from verify_complementary_geodesic_returns import attach_tagged_walks
from verify_geodesic_packed_transports import change_packed_pairing
from verify_pairing_triples_in_the_modular_count import word_class
from verify_port_tree_factorization import (
    add_boundaries, add_returns, cyclic_reduce, cycles, detached, eliminate_short_rows, site,
    spine_paths, then,
)


def interval_table(pi, lam, intervals):
    k = len(pi)
    inv = {v: i for i, v in enumerate(pi)}
    original = detached(pi)
    base = change_packed_pairing(pi, [inv[lam[p]] for p in pi], add_returns(original, pi))
    paths = spine_paths(original, pi)
    j = then(base[1], base[2])
    faces = cycles(then(base[1], base[0]))
    at = {d: h for h, face in enumerate(faces) for d in face}
    active = {i for lo, hi in intervals for i in range(lo+1, hi+1)}
    interior = {i for lo, hi in intervals for i in range(lo+1, hi)}
    assert len(active) == sum(hi-lo for lo,hi in intervals)
    assert all(lam[i] == i for i in interior)
    rotation = {}
    for lo, hi in intervals:
        dirs = {h for i in range(lo+1, hi+1) for d in paths[i][0]+paths[i][1] for h in (d,j[d])}
        for v in {at[d] for d in dirs}:
            used = [d for d in faces[v] if d in dirs]
            rotation.update(zip(used, used[1:]+used[:1]))
    e, r, t, labels = add_boundaries(base, rotation)
    out = {d: len(base[0])+2*i for i, d in enumerate(sorted(rotation))}
    last = max(labels)
    units = {}
    for lo, hi in intervals:
        stations = ((lo, 'up', j[paths[lo+1][1][-1]]), (hi, 'down', paths[hi][0][0]))
        local = []
        for i, name, d in stations:
            a0,a1,b0,b1 = unit = tuple(range(len(e), len(e)+4))
            local.append(unit)
            units[i,name] = unit
            r.extend((a1,a0,b1,b0))
            e.extend((b0,out[d]+1,a0,out[rotation[d]]))
            e[out[d]+1],e[out[rotation[d]]] = a1,b1
            t.extend((None,)*4)
            labels.extend((None,)*4)
        for src, dest in zip(local, reversed(local)):
            last += 1
            for a,b in zip(src[:2],dest[2:]):
                t[a], t[b] = b,a
                labels[a], labels[b] = last,-last

    rev = then(r,t)
    at = {d: h for h, face in enumerate(cycles(then(r,e))) for d in face}
    exposed = {pi[i]: at[rev[x]] for i, (_,_,x) in enumerate(paths)}
    legs = {}
    for i,(stem,back,x) in enumerate(paths):
        legs[i,'S'] = [rev[j[d]] for d in stem] if i in active else stem
        legs[i,'N'] = [out[d]+1 for d in back] if i in active else back
        legs[i,'X'] = [x]
        for name, col, role in [('K',1,16), ('L',2,23)]:
            legs[i,name] = [] if i in interior else [3*site(2,inv[i],pi)+col, 3*site(role,inv[lam[i]],pi)+col]
        for name in ('up','down'):
            if (i,name) in units:
                a, = (d for d in units[i,name][:2] if at[d] == exposed[i])
                legs[i,name] = [a]
    return (e,r,t,labels), legs


def mixed_permutation(pi, lam, intervals):
    k = len(pi)
    q = [(lam[x]+1) % k for x in pi]
    inv = {x: i for i,x in enumerate(pi)}
    inv_q = {x: i for i,x in enumerate(q)}
    mixed = [inv[i] for i in range(k)] + [k+x for x in q]
    for lo,hi in intervals:
        mixed[hi], mixed[k + inv_q[lo+1]] = k+lo+1, inv[hi]
    assert sorted(mixed) == list(range(2*k))
    return mixed


def build_returns(pi, lam, intervals):
    k = len(pi)
    table, paths = interval_table(pi,lam,intervals)
    e,r,t,labels = table
    j = then(r,t)
    inv = {v: i for i,v in enumerate(pi)}
    slots = {'S':'v01','X':'pqwv01','N':'wqp','K':'qw','L':'1','up':'u','down':'d'}
    orders = {}
    for (_, name), path in paths.items():
        for d in path:
            assert d not in orders and j[d] not in orders
            orders[d], orders[j[d]] = slots[name],slots[name][::-1]

    def leg(i, name, tag, reverse=False):
        p = paths[i,name]
        return [(d,tag) for d in ([j[d] for d in reversed(p)] if reverse else p)]

    walks, expected = [], []
    for tag, perm in [('0',[inv[i] for i in range(k)]), ('1',[inv[x] for x in lam]),
                      ('p',[(x+1)%k for x in pi]), ('q',[(lam[x]+1)%k for x in pi])]:
        for orbit in cycles(perm):
            positive = tag in 'pq'
            if positive and 0 in orbit:
                continue
            walk = []
            for i in orbit:
                if positive:
                    walk += leg(i,'X',tag)
                    if tag == 'q':
                        walk += leg(pi[i],'K',tag)
                    walk += leg(perm[i],'N',tag,True)
                else:
                    walk += leg(i,'X',tag,True) + leg(i,'S',tag,True)
                    if tag == '1':
                        walk += leg(i,'L',tag)
            walks.append(walk)
            expected.append(word_class(tuple((i+1)*(1 if positive else -1) for i in orbit)))

    high = {hi:lo for lo,hi in intervals}
    low = {lo:hi for lo,hi in intervals}
    mixed = mixed_permutation(pi,lam,intervals)
    for orbit in cycles(mixed):
        if k in orbit:
            continue
        walk = []
        for state in orbit:
            if state < k:
                i = state
                walk += leg(i,'X','v',True) + leg(i,'S','v',True)
                if i in high:
                    walk += leg(i,'down','d') + leg(high[i]+1,'N','w',True)
            else:
                i = state-k
                lo = lam[pi[i]]
                walk += leg(i,'X','w') + leg(pi[i],'K','w')
                if lo in low:
                    walk += leg(lo,'up','u')
                else:
                    walk += leg((lo+1)%k,'N','w',True)
        walks.append(walk)
        expected.append(word_class(tuple(cyclic_reduce(-(i+1) if i<k else i-k+1 for i in orbit))))

    new_e, _, new_t, new_labels = attach_tagged_walks(table,walks,orders)
    assert then(new_t,new_e)[:len(e)] == then(t,e)
    assert len(new_e) <= 300*k
    images, residual = eliminate_short_rows(max(labels), [[labels[d] for d in row] for row in cycles(then(t,e))])
    assert not residual
    names = {0:0}
    for i in range(k):
        a = images[site(0,i,pi)+1]
        names[a], names[-a] = i+1,-i-1

    def value(d):
        a = new_labels[d]
        return names[images[abs(a)] * (1 if a>0 else -1)]
    actual = [word_class(tuple(cyclic_reduce(value(d) for d in row)))
              for row in cycles(then(new_t,new_e)) if row[0] >= len(e)]
    assert sorted(actual) == sorted(expected*2)
    return expected


def check_guard(pi, lam, intervals):
    k = len(pi)
    p = [k+2] + [x+1 for x in pi] + [k+1,0]
    l = [k+2] + [x+1 for x in lam] + [0,k+1]
    rows = build_returns(p,l,[(lo+1,hi+1) for lo,hi in intervals])
    guards = {1,k+2,k+3}
    reduced = [word_class(tuple(cyclic_reduce((abs(a)-1)*(1 if a>0 else -1)
                              for a in row if abs(a) not in guards))) for row in rows]
    inv_l = {v:i for i,v in enumerate(lam)}
    expected = [word_class(tuple(i+1 for i in orbit))
                for perm in [pi,[(v+1)%k for v in pi],[inv_l[v] for v in pi],[(lam[v]+1)%k for v in pi]]
                for orbit in cycles(perm)]
    for orbit in cycles(mixed_permutation(pi,lam,intervals)):
        expected.append(word_class(tuple(cyclic_reduce(-(i+1) if i<k else i-k+1 for i in orbit))))
    assert sorted(x for x in reduced if x) == sorted(x for x in expected if x)


if __name__ == '__main__':
    for p,l,ranges in [([3,2,0,4,1],[4,1,2,3,0],[(0,2),(2,4)]),
                       ([3,2,0,4,1],[4,1,2,3,0],[(0,3),(3,4)]),
                       ([3,2,0,4,1],[1,0,2,4,3],[(0,1),(2,3)]),
                       ([2,0,1],[2,1,0],[])]:
        check_guard(p,l,ranges)
    print('Verified the four old systems and all signed mixed interval returns on the native cosets.')
