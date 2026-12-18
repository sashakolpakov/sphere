"""Construct the new mother action, including the two auxiliary cyclic orbits."""

from verify_cycle_restriction_returns import cycles
from verify_factorial_three_corner_registrations import compose, inverse, verify_caps
from verify_modular_corner_returns import cubic_chart
from verify_pairing_triples_in_the_modular_count import then, word_class


def check(partners, shift):
    k = len(partners)
    m = 6*k
    p, q, u = verify_caps(partners)
    h, x = compose(p, q), compose(p, inverse(u))
    n = len(h)
    e, r, t, labels = cubic_chart((tuple(range(n)),p,x),h)
    phases = {6*i+1 for i in range(k)} | {2*m+6*j+5 for j in partners}
    for i, right_site in enumerate(h):
        for c in range(3):
            left = 3*i+c
            right = 3*(n+right_site)+(c+(i in phases))%3
            t[left],t[right] = right,left
    b, j = then(r,e), then(r,t)
    positions = {d:(v,o) for v,orb in enumerate(cycles(b)) for o,d in enumerate(orb)}
    # The old characters are independent on all packets.
    owner_values = []
    inverse_partner = inverse(partners)
    for site in range(n):
        if site >= 4*m:
            owner_values.append(inverse_partner[(site-4*m)//4]+1)
        else:
            packet, local_index = divmod(site%m,6)
            owner_values.append(0 if local_index<2 else inverse_partner[packet]+1)
    for orb in cycles(then(t,e)):
        charge = [0]*(k+1)
        for d in orb:
            name = labels[d]
            i = abs(name)-1
            sign = 1 if name>0 else -1
            charge[owner_values[h[i]]] += sign
            charge[owner_values[i]] -= sign
        assert not any(charge[1:])
    old_size = len(e)
    sigma = tuple((v+shift)%k for v in partners)
    new_e, new_r, new_t = [a+[-1]*(6*k) for a in (e,r,t)]
    new_labels = labels+[0]*(6*k)
    first, last, U = [], [], []
    star0 = old_size+4*k
    star1 = star0+k
    for i, jpack in enumerate(partners):
        first_site, last_site = 6*i+1, 3*m+6*jpack+5
        a, c = 3*first_site+1, 3*last_site+2
        flags = [a, j[a], c, j[c]]
        assert positions[flags[1]][0] == positions[c][0]
        first.append(a)
        last.append(j[c])
        U.append((first_site+1,last_site+1))
        start = old_size+4*i
        for s, d in enumerate(flags):
            new_r[start+s],new_r[d] = r[d],start+s
            new_t[start+s] = start+(s^1)
            new_labels[start+s] = labels[d]
        for w,z in ((start,star0+i),(start+1,start+2),(start+3,star1+i)):
            new_e[w],new_e[z] = z,w
        s0, s1 = star0+sigma[i], star1+i
        new_t[s0],new_t[s1] = s1,s0
        new_labels[s0],new_labels[s1] = -(n+1),n+1

    for flags, base in ((first,star0),(last,star1)):
        assert len({positions[d][0] for d in flags}) == 1
        order = sorted(range(k),key=lambda i:positions[flags[i]][1],reverse=True)
        for a,c in zip(order,order[1:]+order[:1]):
            new_r[base+a] = base+c
    assert min(new_r+new_t+new_e) >= 0
    identity = tuple(range(len(new_e)))
    assert then(new_e,new_e) == then(new_t,new_t) == identity
    assert then(then(new_r,new_t),then(new_r,new_t)) == identity
    assert len(cycles(new_e))+len(cycles(new_r))+len(cycles(then(new_r,new_e))) == len(new_e)+2
    successor = then(new_t,new_e)
    assert successor[:old_size] == then(t,e)
    actual = [word_class(tuple(new_labels[v] for v in orb))
              for orb in cycles(successor) if orb[0]>=old_size]
    expected = [word_class(tuple(g for v in orb for g in (*U[v],n+1))) for orb in cycles(sigma)]
    assert sorted(actual) == sorted(2*expected)


if __name__ == "__main__":
    for partners in ([0], [1,0], [2,0,3,1], [3,2,0,4,1], [3,5,4,0,2,1]):
        for shift in range(len(partners)):
            check(partners,shift)
    print("Verified old characters, Euler equality, involutions, and all shifted return words.")
