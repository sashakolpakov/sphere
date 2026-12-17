"""Check the signed trivalent return formula and finite native group certificates."""

from collections import Counter
from math import gcd

from verify_batched_rotation_faces import cyclic_reduce
from verify_pinned_three_leaf_layers import (
    canonical, chart, cycles_of, inverse, layers, product, reflect, shift, words,
)


def commuting_involutions(reflection):
    """Enumerate involutions centralizing a reflection with one fixed point."""
    pairs = tuple((a,b) for a,b in enumerate(reflection) if a < b)
    assert 2*len(pairs)+1 == len(reflection)
    order = list(range(len(reflection)))

    def assign(remaining):
        if not remaining:
            yield tuple(order)
            return
        (a,b), *rest = remaining
        for c,d in ((a,b),(b,a)):
            order[a],order[b] = c,d
            yield from assign(rest)
        for j,(c,d) in enumerate(rest):
            for u,v in ((c,d),(d,c)):
                order[a],order[b],order[u],order[v] = u,v,a,b
                yield from assign(rest[:j]+rest[j+1:])

    yield from assign(pairs)


def signed_labels(p, eta):
    labels = []
    for i,j in enumerate(p):
        if j in (i,eta[i]):
            labels.append(0)
        else:
            first = min(i,j,eta[i],eta[j])
            sign = 1 if first in (i,eta[i]) else -1
            labels.append(sign*(first+1))
    return labels


def normalized(rows):
    result = Counter()
    for row, count in rows.items():
        reduced = canonical(cyclic_reduce(row))
        if reduced:
            result[reduced] += count
    return result


def cyclic_order(rows, generators):
    """Eliminate unit occurrences, then take the gcd on a one-generator group."""
    rows = [list(cyclic_reduce(row)) for row in rows]
    generators = set(generators)
    while len(generators) > 1:
        _,row,letter = min(
            (len(w),w,x) for w in rows for x in w
            if sum(abs(z) == abs(x) for z in w) == 1
        )
        j = row.index(letter)
        rest = row[j+1:]+row[:j]
        substitution = {letter: [-z for z in reversed(rest)], -letter: rest}
        rows = [
            list(cyclic_reduce(z for x in w for z in substitution.get(x,(x,))))
            for w in rows if w is not row
        ]
        generators.remove(abs(letter))
    if not generators:
        return 1
    (generator,) = generators
    assert all(abs(z) == generator for w in rows for z in w)
    return gcd(*(abs(sum(z//generator for z in w)) for w in rows))


def check(p, h, mask):
    n = len(p)
    S, eta, H = shift(n,1), reflect(n,2), reflect(n,h)
    U = product(S,p)
    identity = tuple(range(n))
    assert product(p,p) == product(U,U,U) == identity
    assert product(p,eta) == product(eta,p)
    marks = list(identity)
    pairs = [(i,j) for i,j in enumerate(H) if i < j]
    for bit,(i,j) in enumerate(pairs):
        if (mask >> bit) & 1:
            marks[i],marks[j] = j,i
    z = signed_labels(p,eta)
    assert all(z[i] == z[eta[i]] == -z[p[i]] for i in identity)
    C = product(marks,S,marks,H,S,eta)
    q = product(p,inverse(S),marks,S)
    result = words(q,lambda i: (z[i],))
    result += words(product(U,C), lambda i: (-z[i],-z[U[i]],z[(i-1)%n],-z[C[i]]))

    # Return to material indices and read the unsubstituted five-role table.
    k = -pow(h,-1,n) % n
    v = tuple(k*i % n for i in identity)
    vinv = inverse(v)
    p_material = product(v,p,vinv)
    m_material = product(v,marks,vinv)
    base_H = reflect(n,-1)
    P = layers((reflect(n,0),p_material,m_material,product(base_H,p_material,base_H)))
    c = 4*k+1
    chart(P,c)
    label = tuple(letter for i in identity for letter in (0,z[vinv[i]],0,z[H[vinv[i]]]))
    a = product(shift(4*n,-1),P)
    native = words(product(P,reflect(4*n,c)),lambda i: (label[i],))
    native += words(product(shift(4*n,c),a,a),lambda i: (-label[i],-label[a[i]]))
    assert normalized(native) == normalized(result)
    return cyclic_order(result, {abs(x) for x in z if x})


def main():
    n = 17
    S = shift(n,1)
    inputs = []
    for p in commuting_involutions(reflect(n,2)):
        u = product(S,p)
        if product(u,u,u) == tuple(range(n)):
            inputs.append(p)
    # In enumeration order, (h,mask) for each of the ten possible p.
    witnesses = [(2,247),(2,223),(2,255),(16,51),(10,179),
                 (1,93),(8,236),(2,251),(2,239),(8,195)]
    assert len(inputs) == len(witnesses)
    for p,(h,mask) in zip(inputs,witnesses):
        assert check(p,h,mask) == 1
    p = (12,1,11,6,8,9,3,10,4,5,7,2,0,16,18,19,13,20,14,15,17)
    assert check(p,13,256) == 3
    print("All ten 17-site partners have trivial group; the doubled 21-site partner gives C3.")


if __name__ == "__main__":
    main()
