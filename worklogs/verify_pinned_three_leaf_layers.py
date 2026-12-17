"""Compare the native five-role and pinned-layer return words, including signs."""

from collections import Counter
from random import Random

from verify_four_page_registration import compose, inverse
from verify_three_leaf_full_clock import cycles_of


def product(*permutations):
    result = permutations[-1]
    for permutation in reversed(permutations[:-1]):
        result = compose(permutation, result)
    return result


def shift(n, power):
    return tuple((i + power) % n for i in range(n))


def reflect(n, phase):
    return tuple((phase - i) % n for i in range(n))


def mask_pairs(p, rng):
    out = list(range(len(p)))
    for i, j in enumerate(p):
        if i < j and rng.randrange(2):
            out[i], out[j] = j, i
    return tuple(out)


def involution(n, rng):
    sites = list(range(n))
    rng.shuffle(sites)
    p = list(range(n))
    for i, j in zip(sites[::2], sites[1::2]):
        if rng.randrange(4):
            p[i], p[j] = j, i
    return tuple(p)


def canonical(row):
    a = tuple(x for x in row if x)
    return min((a[i:] + a[:i] for i in range(len(a))), default=())


def words(p, factors):
    rows = Counter(canonical([x for i in cycle for x in factors(i)])
                   for cycle in cycles_of(p))
    rows.pop((), None)
    return rows


def chart(P, c):
    n = len(P)
    f = []
    g = []
    p = []
    labels = []
    for i in range(n):
        f.extend((5*((i-1) % n)+3, 5*((i-1) % n)+2, 5*((i+1) % n)+1,
                  5*((i+1) % n), 5*i+4))
        g.extend(5*i+(s+1) % 5 for s in range(5))
        for role, phase in enumerate((c-1, None, -1, None, c)):
            offset = int(role in (3,4))
            key = (i+offset) % n
            nextkey = (phase-key) % n if phase is not None else P[key]
            p.append(5*((nextkey-offset) % n)+role)
            labels.append(key+1 if role in (1,3) else 0)
    d = compose(g,inverse(f))
    assert product(p,d,p) == inverse(d)
    u = product(p,inverse(g),p,f)
    native = words(u,lambda i: (labels[i],-labels[f[i]]))
    j = reflect(n,0)
    extra = words(compose(P,j),lambda i: (i+1,)) + words(compose(P,reflect(n,c)),lambda i: (i+1,))
    alt = product(reflect(n,c-1),P,reflect(n,1),P)
    offset = compose(reflect(n,1),P)
    extra += words(alt,lambda i: (-(i+1),-(offset[i]+1)))
    assert extra == native


def layers(arrays):
    width = len(arrays)
    return tuple(width*arrays[t][i]+t for i in range(len(arrays[0]))
                 for t in range(width))


def test(n, width, k, rng):
    h, j = reflect(n,-1), reflect(n,0)
    K = shift(n,k)
    k0 = mask_pairs(j,rng)
    if width == 4:
        pi = involution(n,rng)
        k2 = mask_pairs(h,rng)
        P = layers((k0,pi,k2,product(h,pi,h)))
        labels = [0 if role in (0,2) else i+1 if role==1 else h[i]+1
                  for i in range(n) for role in range(4)]
        cap1 = product(pi,reflect(n,k),k0,reflect(n,k))
        cap2 = product(pi,inverse(K),k2,K)
        T1 = product(j,k0,K,k0,pi)
        T2 = compose(inverse(K),pi)
        T3 = product(k2,K,k2,h,pi)
        T4 = compose(K,pi)
        F = product(T4,T3,T2,T1)
        caps = words(cap1,lambda i: (i+1,)) + words(cap2,lambda i: (i+1,))
        mixed = words(F,lambda i: (-(i+1),-(T1[i]+1),-(T2[T1[i]]+1),
                                    -(T3[T2[T1[i]]]+1)))
    else:
        pi = mask_pairs(h,rng)
        P = layers((k0,pi))
        labels = [label for i in range(n) for label in (0,i+1)]
        caps = words(product(pi,reflect(n,k),k0,reflect(n,k)),lambda i: (i+1,))
        F = product(shift(n,-1),k0,K,k0,pi,K,pi)
        mixed = words(F,lambda i: (-(i+1),-(K[pi[i]]+1)))
    c = width*k+1
    N = n*width
    assert compose(P,reflect(N,0)) == compose(reflect(N,0),P)
    a = compose(shift(N,-1),P)
    assert caps == words(compose(P,reflect(N,c)),lambda i: (labels[i],))
    assert mixed == words(product(shift(N,c),a,a),lambda i: (-labels[i],-labels[a[i]]))
    chart(P,c)


def main():
    rng = Random(4104926)
    for n in range(1,22):
        for width in (2,4):
            for _ in range(6):
                test(n,width,rng.randrange(n),rng)
    print("252 native tables and their signed two- and four-layer reductions agree.")


if __name__ == "__main__":
    main()
