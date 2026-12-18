"""Check the actual word change and the mixed-sextuple orbit count."""

from itertools import product
from verify_pairing_triples_in_the_modular_count import then, word_class
from verify_cycle_restriction_returns import cycles


def cubic_chart(matchings, partner):
    n = len(partner)
    e, r, t, labels = ([0]*(6*n) for _ in range(4))
    for i, c in product(range(n), range(3)):
        left = 3*i+c
        right = 3*(n+i)+c
        a = 3*(n+matchings[c][i])+c
        b = 3*(n+partner[i])+c
        e[left], e[a] = a, left
        t[left], t[b] = b, left
        labels[left], labels[b] = i+1, -(i+1)
        r[left], r[right] = 3*i+(c+1)%3, 3*(n+i)+(c-1)%3
    return e, r, t, labels


def genus(j, b):
    unseen = set(range(len(j)))
    components = 0
    while unseen:
        stack = [next(iter(unseen))]
        components += 1
        while stack:
            i = stack.pop()
            if i in unseen:
                unseen.remove(i)
                stack.extend((j[i], b[i]))
    chi = len(cycles(b))-len(j)//2+len(cycles(then(j, b)))
    return components-chi//2


def check_extension():
    e, r, t, labels = cubic_chart(((0, 1, 2), (2, 1, 0), (0, 2, 1)), (1, 0, 2))
    d = len(r)
    b, j = then(r, e), then(r, t)
    assert then(j, b) == then(t, e)
    i = 1
    mate = j[i]
    assert any(i in c and mate in c for c in cycles(b))
    assert (labels[i], labels[mate]) == (1, -1)
    old_words = [tuple(labels[i] for i in c) for c in cycles(then(t, e))]
    exponents = {1: 1, 2: -1, 3: 0, -1: -1, -2: 1, -3: 0}
    assert all(sum(exponents[v] for v in w) == 0 for w in old_words)
    assert word_class((1, 2)) in map(word_class, old_words)
    assert word_class((3,)) in map(word_class, old_words)
    new_r = r + [r[i], r[mate]]
    new_r[i], new_r[mate] = d, d+1
    new_e, new_t = e+[d+1, d], t+[d+1, d]
    new_labels = labels + [labels[i], labels[mate]]
    assert then(then(new_t, new_r), then(new_t, new_r)) == tuple(range(d+2))
    new_b, new_j = then(new_r, new_e), then(new_r, new_t)
    assert len(cycles(new_b)) == len(cycles(b))+1
    assert len(cycles(new_e))+len(cycles(new_r))+len(cycles(new_b)) == d+4
    new_words = [tuple(new_labels[i] for i in c) for c in cycles(then(new_t, new_e))]
    assert sorted(new_words) == sorted(old_words+[(1,), (-1,)])
    assert (genus(j, b), genus(new_j, new_b)) == (1, 0)


def check_sextuples(triples, parities):
    m = 6*len(triples)
    tau = [0]*m
    mixed = 0
    for triple, bits in zip(triples, parities):
        sites = [2*i+b for i,b in zip(triple,bits)]
        mixed += len(set(bits)) > 1
        for i,j in zip(sites, sites[1:]+sites[:1]):
            tau[i], tau[j^1] = j, i^1
    n = 4*m
    p, h, x = ([0]*n for _ in range(3))
    for i in range(m):
        for a,b in ((i,m+i),(2*m+i,3*m+(i^1))):
            p[a],p[b] = b,a
        for a,b in ((i,3*m+(1^tau[i])),(m+i,2*m+tau[i])):
            h[a],h[b] = b,a
        x[i],x[m+i],x[2*m+i],x[3*m+i] = m+(i-1)%m,2*m+(i^1),i,3*m+(i^1)
    e, r, t, _ = cubic_chart((range(n), p, x), h)
    assert genus(then(r,t),then(r,e)) == mixed


if __name__ == "__main__":
    check_extension()
    triples = ((0, 2, 4), (1, 3, 5))
    for parities in product(product(range(2), repeat=3), repeat=2):
        check_sextuples(triples, parities)
    print("Verified the two added singleton words and all 64 orientation choices on two interleaved sextuples.")
