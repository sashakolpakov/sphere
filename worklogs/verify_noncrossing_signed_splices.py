"""Read signed cycle splices at an independently oriented noncrossing matching."""

from verify_complementary_geodesic_returns import attach_tagged_walks
from verify_independent_port_tree_returns import paths_for_independent_lanes
from verify_pairing_triples_in_the_modular_count import word_class
from verify_port_tree_factorization import cyclic_reduce, cycles, eliminate_short_rows, site, then


def matching_step(pi, pairs):
    k = len(pi)
    inv = {v:i for i,v in enumerate(pi)}
    q = [(p+1)%k for p in pi]
    inv_q = {v:i for i,v in enumerate(q)}
    mixed = [inv[i] for i in range(k)] + [k+x for x in q]
    for neg,pos in pairs:
        u = (pos+1)%k
        mixed[neg], mixed[k+inv_q[u]] = k+u, inv[neg]
    return mixed


def verify_rows(pi, lam, pairs):
    k = len(pi)
    inv = {p:i for i,p in enumerate(pi)}
    m = list(range(k))
    neg_at, pos_at = {}, {}
    for neg,pos in pairs:
        assert m[neg] == neg and m[pos] == pos and neg != pos
        m[neg],m[pos] = pos,neg
        neg_at[neg],pos_at[pos] = pos,neg
    table, paths = paths_for_independent_lanes(pi,lam,m)
    e,r,t,labels = table
    j = then(r,t)
    slots = {'S':'v01','N':'wp','X':'pwv01','L':'1','M':'m'}
    orders = {}
    for (_,name), path in paths.items():
        for d in path:
            orders[d], orders[j[d]] = slots[name],slots[name][::-1]

    def leg(i,name,tag,reverse=False):
        path = paths[i,name]
        return [(d,tag) for d in ([j[d] for d in reversed(path)] if reverse else path)]

    expected,walks = [],[]
    for tag,perm in [('0',[inv[i] for i in range(k)]),('1',[inv[v] for v in lam]),
                     ('p',[(p+1)%k for p in pi])]:
        for orbit in cycles(perm):
            if tag == 'p' and 0 in orbit:
                continue
            walk = []
            for i in orbit:
                if tag == 'p':
                    walk += leg(i,'X','p') + leg(perm[i],'N','p',True)
                else:
                    walk += leg(i,'X',tag,True) + leg(i,'S',tag,True)
                    if tag == '1':
                        walk += leg(i,'L','1')
            walks.append(walk)
            expected.append(word_class(tuple((i+1)*(1 if tag == 'p' else -1) for i in orbit)))
    for orbit in cycles(matching_step(pi,pairs)):
        if k in orbit:
            continue
        walk = []
        for state in orbit:
            if state < k:
                i = state
                walk += leg(i,'X','v',True) + leg(i,'S','v',True)
                if i in neg_at:
                    walk += leg(i,'M','m') + leg((neg_at[i]+1)%k,'N','w',True)
            else:
                i = state-k
                q = pi[i]
                walk += leg(i,'X','w')
                if q in pos_at:
                    walk += leg(q,'M','m')
                else:
                    walk += leg((q+1)%k,'N','w',True)
        walks.append(walk)
        expected.append(word_class(tuple(cyclic_reduce(-(i+1) if i<k else i-k+1 for i in orbit))))
    new_e, _, new_t, new_labels = attach_tagged_walks(table,walks,orders)
    assert len(new_e) <= 274*k and then(new_t,new_e)[:len(e)] == then(t,e)
    images, rest = eliminate_short_rows(max(labels), [[labels[d] for d in orbit] for orbit in cycles(then(t,e))])
    assert not rest
    names = {0:0}
    for i in range(k):
        a = images[site(0,i,pi)+1]
        names[a],names[-a] = i+1,-i-1

    def value(d):
        a = new_labels[d]
        return names[images[abs(a)]*(1 if a>0 else -1)]

    actual = [word_class(tuple(cyclic_reduce(value(d) for d in orbit)))
              for orbit in cycles(then(new_t,new_e)) if orbit[0] >= len(e)]
    assert sorted(actual) == sorted(expected*2)
    return expected


def check_guards(pi, lam, pairs):
    k = len(pi)
    p = [k+1] + [x+1 for x in pi] + [0]
    l = [k+1] + [x+1 for x in lam] + [0]
    rows = verify_rows(p,l,[(a+1,b+1) for a,b in pairs])
    reduced = [word_class(tuple(cyclic_reduce((abs(a)-1)*(1 if a>0 else -1)
                              for a in w if abs(a) not in (1,k+2)))) for w in rows]
    inv_l = {v:i for i,v in enumerate(lam)}
    expected = [word_class(tuple(i+1 for i in o))
                for perm in (pi,[inv_l[x] for x in pi],[(x+1)%k for x in pi]) for o in cycles(perm)]
    expected += [word_class(tuple(cyclic_reduce(-(i+1) if i<k else i-k+1 for i in o)))
                 for o in cycles(matching_step(pi,pairs))]
    assert sorted(w for w in reduced if w) == sorted(w for w in expected if w)


if __name__ == '__main__':
    for p,l,pairs in [([3,2,0,4,1],[1,0,2,4,3],[(0,4),(3,1)]),
                      ([3,2,0,4,1],[4,0,1,2,3],[(4,0),(1,2)]),
                      ([2,1,0],[1,0,2],[(2,1)]),([0],[0],[])]:
        check_guards(p,l,pairs)
    print('Verified the three unchanged systems and the signed cycles for nested and reversed matching edges.')
