"""Compare the material four-layer words with the two alternating matching tests."""

from math import gcd
from random import Random

from verify_pinned_three_leaf_layers import (
    chart, inverse, layers, product, reflect, shift, words,
)
from verify_trivalent_registration_masks import normalized, signed_labels


def random_registration(eta, rng):
    pairs = [(i,j) for i,j in enumerate(eta) if i < j]
    rng.shuffle(pairs)
    p = list(range(len(eta)))
    while pairs:
        a,b = pairs.pop()
        if pairs and rng.randrange(3):
            c,d = pairs.pop()
            if rng.randrange(2):
                c,d = d,c
            p[a],p[b],p[c],p[d] = c,d,a,b
        elif rng.randrange(2):
            p[a],p[b] = b,a
    return tuple(p)


def check(n, rng):
    identity = tuple(range(n))
    eta = reflect(n,2)
    S = shift(n,1)
    h = rng.choice([i for i in range(n) if gcd(i,n) == 1])
    H = reflect(n,h)
    p = random_registration(eta,rng)
    m = list(identity)
    for i,j in enumerate(H):
        if i < j and rng.randrange(2):
            m[i],m[j] = j,i
    U = product(S,p)
    d = product(m,reflect(n,h+1),m)
    B = product(reflect(n,3),U,U,U,U)
    assert product(B,B) == identity
    z = signed_labels(p,eta)
    v = []
    for i in identity:
        orbit = [i]
        for _ in range(3):
            orbit.append(U[orbit[-1]])
        v.append(tuple(-z[j] for j in orbit))
    assert all(v[B[i]] == tuple(-a for a in reversed(v[i])) for i in identity)
    read = words(product(p,inverse(S),m,S), lambda i: (z[i],))
    read += words(product(d,B),lambda i: v[i])

    k = -pow(h,-1,n) % n
    material = tuple(i*k % n for i in identity)
    back = inverse(material)
    base_p = product(material,p,back)
    base_m = product(material,m,back)
    base_H = reflect(n,-1)
    P = layers((reflect(n,0),base_p,base_m,product(base_H,base_p,base_H)))
    c = 4*k+1
    chart(P,c)
    labels = tuple(x for i in identity for x in (0,z[back[i]],0,z[H[back[i]]]))
    a = product(shift(4*n,-1),P)
    raw = words(product(P,reflect(4*n,c)),lambda i: (labels[i],))
    raw += words(product(shift(4*n,c),a,a),lambda i: (-labels[i],-labels[a[i]]))
    assert normalized(raw) == normalized(read)
    return B == d


def main():
    rng = Random(513479)
    roots = sum(check(n,rng) for n in range(3,34,2) for _ in range(40))
    assert roots
    print(f"640 pairs of complete signed return inventories agree, including {roots} quartic roots.")


if __name__ == "__main__":
    main()
