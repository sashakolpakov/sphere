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


def noncrossing_sides(sides):
    if not sides:
        yield ()
        return
    left = sides[0]
    for j in range(1,len(sides),2):
        for inside in noncrossing_sides(sides[1:j]):
            for outside in noncrossing_sides(sides[j+1:]):
                yield ((left,sides[j]), *inside, *outside)


def klein_spheres(m):
    q = 4*m+1
    n = 2*q
    j, h, k = reflect(n,0), reflect(n,-1), shift(n,q)
    exceptional = {i for i in range(n) if k[h[i]] == i}
    center = {i % n for i in range(-(q//2),q//2+1)}
    active = set(range(n))-center
    kappa = tuple(j[i] if i in center else i for i in range(n))
    cap = product(k,kappa,k)
    assert cap == tuple(j[i] if i in active else i for i in range(n))
    origin, = active & exceptional
    path = [origin]
    while cap[path[-1]] != path[-1]:
        a = cap[path[-1]]
        assert h[a] in active
        path.extend((a,h[a]))
    assert set(path) == active and len(path) == q
    pairs = list(zip(path[1::2],path[2::2]))
    count = 0
    for matching in noncrossing_sides(list(range(2*m))):
        pi = list(range(n))
        z = [0]*n
        for label,(left,right) in enumerate(matching,1):
            for a,b in zip(pairs[left],reversed(pairs[right])):
                for src,dst in ((a,b),(k[a],k[h[b]])):
                    pi[src],pi[dst] = dst,src
                    z[src],z[dst] = label,-label
        assert compose(pi,h) == compose(h,pi)
        f = product(shift(n,-1),kappa,k,kappa,pi,k,pi)
        assert {i for i in range(n) if f[i]!=i} == exceptional
        assert all(z[k[i]] == z[i] and z[pi[i]] == -z[i] for i in range(n))
        rows = []
        for cycle in cycles_of(compose(pi,cap)):
            word = [z[i] for i in cycle if z[i]]
            rows.append(word)

        def reduce_row(row):
            reduced = []
            for letter in row:
                if reduced and reduced[-1] == -letter:
                    reduced.pop()
                else:
                    reduced.append(letter)
            while len(reduced)>1 and reduced[0] == -reduced[-1]:
                reduced = reduced[1:-1]
            return reduced

        killed = set()
        while len(killed)<m:
            remaining = [reduce_row([x for x in row if abs(x) not in killed])
                         for row in rows]
            new = {abs(row[0]) for row in remaining if len(row)==1}
            assert new-killed
            killed.update(new)
        count += 1
    return count


def main():
    rng = Random(4104926)
    for n in range(1,22):
        for width in (2,4):
            for _ in range(6):
                test(n,width,rng.randrange(n),rng)
    catalans = [klein_spheres(m) for m in range(1,7)]
    assert catalans == [1,2,5,14,42,132]
    print("252 native signed layer reductions agree; all 196 Catalan "
          "registrations through six pairs eliminated every generator.")


if __name__ == "__main__":
    main()
