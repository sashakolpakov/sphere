"""Read aligned neutral transports in oppositely oriented banks of numerical cosets."""

from verify_complementary_geodesic_returns import attach_tagged_walks
from verify_pairing_triples_in_the_modular_count import word_class
from verify_factorial_three_corner_registrations import inverse
from verify_geodesic_packed_transports import change_packed_pairing
from verify_independent_port_tree_returns import geodesic_factors
from verify_port_tree_factorization import (
    add_returns, check_action, cyclic_reduce, cycles, detached, eliminate_short_rows,
    install_contour_units, site, spine_paths, then,
)


def reflected_banks(pi, lam):
    k = len(pi)
    b = k//2
    inv_pi = inverse(pi)
    original = detached(pi)
    table = change_packed_pairing(pi, [inv_pi[lam[p]] for p in pi], add_returns(original, pi))
    e,r,t,labels = table

    def in_second_bank(d):
        z = abs(labels[d])-1
        if z == 28*k:
            return False
        if z >= 24*k:
            return inv_pi[(z-24*k)//4] >= b
        i, offset = divmod(z % (6*k), 6)
        return (i if offset < 2 else inv_pi[i]) >= b

    old_j = then(r,t)
    rinv = inverse(r)
    move = [r[d] if in_second_bank(d) else d for d in range(len(e))]
    new_r = [rinv[d] if in_second_bank(d) else r[d] for d in range(len(e))]
    result = e,new_r,t,labels
    check_action(result)
    j = then(new_r,t)
    assert all(j[move[d]] == move[old_j[d]] for d in range(len(e)))
    names = [([move[d] for d in stem],[move[d] for d in back],move[x])
             for stem,back,x in spine_paths(original,pi)]
    lane = {i:[move[3*site(2,inv_pi[i],pi)+2],move[3*site(23,inv_pi[lam[i]],pi)+2]]
            for i in range(k)}
    return result,names,lane


def install_opposite_banks(pi, matching, inner_geodesics=None):
    k = len(pi)
    b = k//2
    seam = b-1
    assert k == 2*b and b >= 3 and all((i<b) == (h<b) for i,h in enumerate(pi))
    lam = list(range(k))
    lam[0],lam[seam] = seam,0
    if inner_geodesics is not None:
        for begin,local in zip((1,b+1),inner_geodesics):
            for i,h in enumerate(local):
                lam[begin+i] = begin+h
    assert len(cycles(lam)) + len(cycles([(h+1)%k for h in lam])) == k+1
    base,paths,lane = reflected_banks(pi,lam)
    j0 = then(base[1],base[2])
    faces = cycles(then(base[1],base[0]))
    at = {d:h for h,face in enumerate(faces) for d in face}
    tree = {z for stem,back,_ in paths for d in stem+back for z in (d,j0[d])}
    rotation = {}
    for face in faces:
        used = [d for d in face if d in tree]
        rotation.update(zip(used,used[1:]+used[:1]))

    stations = {}
    for i,(_,_,x) in enumerate(paths):
        face = faces[at[j0[x]]]
        h = face.index(j0[x])
        stations[pi[i]] = next(face[(h-a)%len(face)] for a in range(1,len(face)+1)
                               if face[(h-a)%len(face)] in tree)
    stations[k] = rotation[stations[seam]]
    order = list(range(b)) + list(range(k-1,b-1,-1)) + [k]
    wanted = [stations[i] for i in order]
    m = len(order)
    mu = list(range(m))
    for l,h in [(0,b)]+matching:
        u,v = order.index(l),order.index(h)
        assert mu[u] == u and mu[v] == v and u!=v
        mu[u],mu[v] = v,u
    regular,_ = geodesic_factors(mu)
    seam_edge = order.index(seam),order.index(k)
    factors = [seam_edge,seam_edge]+regular
    source,units = install_contour_units(base,rotation,wanted,factors)
    e,r,t,labels = source
    check_action(source)
    j = then(r,t)
    faces = cycles(then(r,e))
    at = {d:h for h,face in enumerate(faces) for d in face}
    exposed = {pi[i]:at[j[x]] for i,(_,_,x) in enumerate(paths)}
    u0, = (d for d in units[0][seam_edge[0]][:2] if at[d] == exposed[seam])
    exposed[k] = at[j[u0]]
    pin_inner = [units[0][seam_edge[0]][1],units[1][seam_edge[1]][1]]

    def port(i,h):
        factor = next(a for a,(u,v) in enumerate(regular,2) if {order[u],order[v]} == {i,h})
        d, = (d for d in units[factor][order.index(i)][:2] if at[d] == exposed[i] and at[j[d]] == exposed[h])
        return d

    out = {d:len(base[0])+2*i for i,d in enumerate(sorted(tree))}

    def lift(path,start,end):
        states = [(start,[])]
        for d in path:
            states = [(at[j[q]],seq+[q]) for vertex,seq in states for q in (d,out[d],out[d]+1)
                      if at[q] == vertex]
        return next(seq for v,seq in states if v==end)

    bulk = {}
    for i,(stem,back,x) in enumerate(paths):
        bulk[i,'X'] = [x]
        bulk[i,'L'] = lane[i]
        bulk[i,'S'] = lift(stem,exposed[i],at[x])
        if i:
            target = k if i == b else i-1
            bulk[i,'N'] = lift(back,at[x],exposed[target])
    for i,h in matching:
        bulk[i,'M'],bulk[h,'M'] = [port(i,h)],[port(h,i)]
    bypass = lane[seam]+[port(0,b)]+bulk[b,'S']+bulk[b,'N']
    pin_outer = [u0]+[j[d] for d in reversed(bypass)]
    assert len(pin_outer) == 12
    orders,walks = {},[]
    for tag,path in [('i',pin_inner),('o',pin_outer)]:
        for d in path:
            assert d not in orders and j[d] not in orders
            orders[d] = orders[j[d]] = tag
        walks.append([(d,tag) for d in path])
    final = attach_tagged_walks(source,walks,orders)
    assert len(final[0]) == 222*k+44
    return base,source,final,bulk


def check(pi, pairs):
    base,_,final,paths = install_opposite_banks(pi,pairs)
    old_limit = max(base[3])
    def rows(table):
        return [[table[3][d] for d in o] for o in cycles(then(table[2],table[0]))]

    images,rest = eliminate_short_rows(old_limit,rows(base))
    assert not rest
    def value(a):
        return a if abs(a)>old_limit else images[abs(a)]*(1 if a>0 else -1)
    new_words = [cyclic_reduce(value(final[3][d]) for d in o)
                 for o in cycles(then(final[2],final[0])) if o[0] >= len(base[0])]
    assert all(all(abs(v)>old_limit for v in w) for w in new_words)
    new_images,rest = eliminate_short_rows(max(final[3]),new_words)
    assert not rest and not any(new_images[old_limit+1:])
    e,r,t,_ = final
    j = then(r,t)
    faces = cycles(then(r,e))
    at = {d:h for h,o in enumerate(faces) for d in o}
    exposed = {pi[i]:at[j[paths[i,'X'][0]]] for i in range(len(pi))}
    for i,h in pairs:
        for s,tgt in ((i,h),(h,i)):
            dart, = paths[s,'M']
            assert (at[dart],at[j[dart]]) == (exposed[s],exposed[tgt])
            stem = paths[s,'S']
            assert at[stem[0]] == exposed[s] and at[j[stem[-1]]] == at[paths[s,'X'][0]]
            assert all(at[j[d]] == at[q] for d,q in zip(stem,stem[1:]))


def check_shared(p, inner_geodesics):
    n = len(p)
    b = n+2
    k = 2*b
    first = [0]+[x+1 for x in p]+[b-1]
    pi = first+[b+x for x in first]
    pairs = [(i,b+i) for i in range(1,b-1)]
    base,_,table,paths = install_opposite_banks(pi,pairs,inner_geodesics)
    e,r,t,labels = table
    j = then(r,t)
    orders = {}
    def leg(i,name,tag,rev=False):
        path = paths[i,name]
        return [(d,tag) for d in ([j[d] for d in reversed(path)] if rev else path)]
    for i in list(range(1,b-1))+list(range(b+1,k-1)):
        for nm,order in [('S','m01'),('X','m01'),('L','1'),('M','m')]:
            seq = order if i<b else order[::-1]
            for d in paths[i,nm]:
                orders[d],orders[j[d]] = seq,seq[::-1]

    walks, expected = [],[]
    for i in range(1,b-1):
        h = first[i]
        walks.append(leg(i,'S','m') + leg(i,'X','m') + leg(b+h,'M','m',True)
                     + leg(b+i,'X','m',True) + leg(b+i,'S','m',True) + leg(i,'M','m',True))
        expected.append(word_class((i+1,-b-i-1)))
    inv = inverse(p)
    for begin,lam in zip((1,b+1),inner_geodesics):
        for tag,perm in [('0',inv),('1',[inv[v] for v in lam])]:
            for o in cycles(perm):
                walk = []
                for x in o:
                    i=begin+x
                    walk += leg(i,'X',tag,True)+leg(i,'S',tag,True)
                    if tag=='1':
                        walk += leg(i,'L','1')
                walks.append(walk)
                expected.append(word_class(tuple(-begin-x-1 for x in o)))
    final = attach_tagged_walks(table,walks,orders)
    limit=max(base[3])
    old_im,rest = eliminate_short_rows(limit,[[base[3][d] for d in o] for o in cycles(then(base[2],base[0]))])
    assert not rest
    rename={0:0}
    for i in range(k):
        x=old_im[site(0,i,pi)+1]
        rename[x],rename[-x]=i+1,-i-1
    def evaluate(d):
        a=final[3][d]
        return 0 if abs(a)>limit else rename[old_im[abs(a)]*(1 if a>0 else -1)]
    actual=[word_class(tuple(cyclic_reduce(evaluate(d) for d in o))) for o in cycles(then(final[2],final[0]))
            if o[0]>=len(e)]
    assert sorted(actual)==sorted(expected*2)

    # Kill the four fixed guard names on the already synchronized action.
    lam = list(range(k))
    lam[0],lam[b-1] = b-1,0
    for begin,local in zip((1,b+1),inner_geodesics):
        for i,h in enumerate(local):
            lam[begin+i] = begin+h
    reflected,old_paths,_ = reflected_banks(pi,lam)
    old_j = then(reflected[1],reflected[2])
    tree = sorted({q for stem,back,_ in old_paths for d in stem+back for q in (d,old_j[d])})
    incoming = {d:len(reflected[0])+2*i+1 for i,d in enumerate(tree)}
    units = len(reflected[0])+2*len(tree)
    seam_returns = units+8*(k+2)

    def port(factor,offset):
        return units+8*factor+offset

    guard_walks = {}
    stem,back,_ = old_paths[0]
    guard_walks[0] = [incoming[stem[0]],incoming[stem[1]],incoming[back[0]],
                      seam_returns+26,seam_returns+4,port(b+1,7),port(2,7)]
    stem,_,arrow = old_paths[b-1]
    guard_walks[b-1] = [incoming[stem[0]],incoming[stem[1]],arrow,port(1,3),port(0,7)]
    for h in (b,k-1):
        guard_walks[h] = old_paths[h][0]+[3*site(6,h,pi)]
    native_j = then(final[1],final[2])
    final_orders,final_walks = {},[]
    for i,path in guard_walks.items():
        assert cyclic_reduce(evaluate(d) for d in path) == [i+1]
        final_walks.append([(d,i) for d in path])
        for d in path:
            final_orders[d] = [i]+final_orders.get(d,[])
            mate = native_j[d]
            final_orders[mate] = final_orders.get(mate,[])+[i]
    complete = attach_tagged_walks(final,final_walks,final_orders)
    assert len(complete[0]) == len(final[0])+36


if __name__=='__main__':
    check([0,2,1,3,4,6,5,7],[(1,5),(2,6)])
    check([0,3,1,2,4,5,8,6,7,9],[(1,6),(2,7),(3,8)])
    check([0,2,3,1,4,5,7,8,6,9],[(1,6),(3,8)])
    check_shared([0],([0],[0]))
    check_shared([1,0],([1,0],[0,1]))
    check_shared([2,0,1],([1,0,2],[2,1,0]))
    check_shared([2,3,0,1],([3,0,1,2],[3,2,1,0]))
    print('Verified opposite-bank orientation, both seam pins, neutral spokes and the original free group.')
