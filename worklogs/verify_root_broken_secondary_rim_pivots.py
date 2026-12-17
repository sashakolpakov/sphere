"""Build the root-broken planar two-bank pivot table and verify its native rows."""
from random import Random

from verify_reversing_cycle_registrations import (
    compose, cycles, group_from_words, inverse, signed_words,
)
from verify_two_rim_triangle_returns import rim_chart


def bounded_rim_data(d, h, seed, order=None):
    k = d*h
    rho = tuple(d*(i//d)+(i+1)%d for i in range(2*k)) + tuple(range(2*k,3*k))
    rng = Random(seed)
    if order is not None and sorted(order) != list(range(k)):
        raise ValueError("The partner order must be a permutation of the bank")
    while True:
        perm = list(range(k)) if order is None else order
        if order is None:
            rng.shuffle(perm)
        tau = list(range(3*k))
        triples = []
        for i, v in enumerate(perm):
            j, dummy = k+v, 2*k+i
            tau[i], tau[j], tau[dummy] = j, dummy, i
            triples.append((i,j,dummy))
        if len(list(cycles(compose(rho,tau)))) == 1:
            return rho, tuple(tau), triples
        if order is not None:
            raise ValueError("The supplied partner order has more than one main contour")


def build_root_broken_prism(d, h, seed, order=None):
    if d < 3 or not d%2 or h < 1 or not h%2:
        raise ValueError('The banks require odd d ≥ 3 and odd positive h')
    rho, tau, triples = bounded_rim_data(d, h, seed, order)
    return assemble_root_broken_prism(d, h, rho, tau, triples)


def assemble_root_broken_prism(d, h, rho, tau, triples):
    """Assemble the bank roots and pivots; allow several main contours."""
    previous = inverse(rho)
    k, m = d*h, len(rho)
    perimeter, physical, _, _, letters = rim_chart(tau, rho)
    n = len(perimeter)
    size = 6*n
    a = tuple(3*(i//3)+(i+1)%3 for i in range(size))
    sigma = (*range(2*m,3*m), *range(m), *range(m,2*m), *(3*m+t for t in tau))
    q = [-1]*size

    def top(s, t):
        return 3*s+t

    def bottom(s, t):
        return 3*(n+s)+t

    for s, j in enumerate(sigma):
        for t in range(3):
            u, v = top(s,t), bottom(j,(int(s<k)-t-1)%3)
            q[u], q[v] = v, u
    p = compose(a, q)
    old = list(physical)
    cap = list(range(size))

    def cut(x):
        y = old[x]
        old[x], old[y] = x, y

    def join(x, y):
        assert cap[x] == x and cap[y] == y
        cap[x], cap[y] = y, x

    for orbit in cycles(rho):
        if len(orbit) == 1:
            continue
        root = orbit[0]
        if root < k:
            for i in orbit:
                cut(top(m+i,2))
                cut(bottom(m+i,0))
        else:
            cut(top(m+root,2))
            cut(bottom(m+previous[root],0))
        cut(top(m+root,1))
    for i in range(2*k):
        join(bottom(i,0), top(2*m+previous[i],0))
        join(top(m+i,2), bottom(m+previous[i],2))
    for i in range(k):
        cut(top(i,1))
        join(top(i,1), bottom(i,1))
        join(bottom(2*m+i,2), bottom(rho[i],2))
        if i%d:
            join(top(m+i,1), top(m+rho[i],0))

    rotation = tuple(size+i for i in range(size)) + a
    edge = tuple(old) + tuple(size+i for i in cap)
    reversal = p + tuple(size+i for i in q)
    faces = list(cycles(compose(edge,rotation)))
    tree = [(m+1+orbit[0],) for orbit in cycles(rho)]
    words = signed_words(old,p,letters) + signed_words(cap,q,letters) + tree
    return (rho,tau,triples,perimeter,old,cap,p,q,letters,
            rotation,edge,reversal,words,faces)


def pivot_free_words(rho, triples):
    """Images of the positive native letters, numbered z, opening roots, closing roots."""
    k, m = len(triples), len(rho)
    by_close = {j:i for i,j,_ in triples}
    opening = [o for o in cycles(rho) if o[0] < k]
    closing = [o for o in cycles(rho) if k <= o[0] < 2*k]
    answer = [()]*(4*m)
    b = [()] * m
    y = [()] * k
    roots = {}
    for t, orbit in enumerate(opening):
        roots[orbit[0]] = (k+1+t,)
        for i in reversed(orbit[1:]):
            b[i] = (*b[rho[i]],i+1)
    for t, orbit in enumerate(closing):
        j = orbit[0]
        y[by_close[j]] = (k+len(opening)+1+t,)
        for j in reversed(orbit[1:]):
            b[j] = (*b[rho[j]],-(by_close[j]+1))
    for i,j,l in triples:
        answer[i] = roots.get(i,(-(i+1),))
        answer[j] = (*y[i],i+1)
        answer[3*m+i],answer[3*m+j],answer[3*m+l] = (-(i+1),),y[i],(i+1,)
        for s in (i,j):
            answer[m+s] = b[s]
            answer[2*m+s] = tuple(-v for v in reversed(b[rho[s]]))
        answer[2*m+l] = y[i]
    return tuple(answer)


def free_image(word, images):
    out = []
    for v in word:
        reading = images[abs(v)-1]
        if v < 0:
            reading = (-i for i in reversed(reading))
        for i in reading:
            if out and out[-1] == -i:
                out.pop()
            else:
                out.append(i)
    return tuple(out)


def verify(d, h, seed):
    rho,tau,triples,r,b,cap,p,q,lab,K,E,P,rows,faces = build_root_broken_prism(d,h,seed)
    n, k = len(r), len(triples)
    assert compose(P,compose(K,P)) == inverse(K)
    assert sum(len(list(cycles(v))) for v in (K,E))+len(faces) == len(K)+2*len(list(cycles(r)))
    # The old secondary components stay connected. Adding primary-pair edges
    # between components then connects the chart through its main component.
    owner = {s:i for i,c in enumerate(cycles(r)) for s in c}
    for c in cycles(compose(E,K)):
        assert len({owner[(v%(6*n))//3 % n] for v in c}) == 1
    images = pivot_free_words(rho, triples)
    assert all(not free_image(word, images) for word in rows)
    group = group_from_words(n, rows)
    assert group.countGenerators() == k+2*h and group.countRelations() == 0


if __name__ == '__main__':
    for row in ((3,1,284), (5,1,22), (5,1,284), (5,3,284), (7,1,284)):
        verify(*row)
    print('Verified five planar root-broken tables and their literal free presentations.')
