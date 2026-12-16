"""Check double-square return words, orbit sizes, and fixed-map registrations."""
from itertools import permutations, product
from random import Random

from regina import engine as regina
from verify_full_wreath_native_doubling import compose, inverse, triangulation
from verify_incidence_path_splices import cycles
from verify_sector_interval_splices import components
from verify_splicing_crossing_sphere_orders import rim, rows


def count(p):
    return len(cycles(p))


def table_for(alpha, beta, sigma):
    m = len(alpha)
    result = []
    for i in range(m):
        result.append((m+i,alpha[i],m+beta[i],i))
        j = sigma[i]
        result.append((alpha[i],m+j,i,m+beta[j]))
    return tuple(map(tuple,zip(*result)))


def native_chart(table):
    p0,p1,p2,p3 = table
    return tuple(compose(x,inverse(y)) for x,y in
                 ((p1,p0),(p2,p3),(p2,p0),(p1,p3),(p3,p0)))


def reduced_group(alpha, beta, sigma):
    labels = {i:j for j,cycle in enumerate(cycles(sigma)) for i in cycle}
    group = regina.GroupPresentation(len(set(labels.values())))
    for perm in (alpha, inverse(beta)):
        for cycle in cycles(perm):
            word = regina.GroupExpression()
            for i in cycle:
                word.addTermLast(labels[i], 1)
            group.addRelation(word)
    group.simplify()
    return group


def check(alpha, beta, sigma, expected=None):
    if components(alpha,beta,sigma)[1] != 1:
        return None
    a,b,q,d,r = native_chart(table_for(alpha,beta,sigma))
    m = len(alpha)
    assert count(a) == count(b) == count(sigma)
    val = 2*count(sigma)+count(compose(beta,alpha))+count(compose(inverse(sigma),
          compose(inverse(beta),compose(sigma,inverse(alpha)))))
    assert val == count(a)+count(b)+count(compose(b,a))
    assert d == inverse(q)
    assert count(q) == count(alpha)+count(beta)
    if beta == inverse(alpha):
        tau = compose(alpha,compose(sigma,inverse(alpha)))
        assert components(a,b)[1] == components(sigma,tau)[1]
    o = components(a,b)[1]
    if val != 2*m+2*o:
        tested = False
    else:
        group = reduced_group(alpha,beta,sigma)
        if group.countRelations() == 0:
            tested = group.countGenerators() == o-1
        else:
            assert not group.abelianisation().isFree(o-1)
            tested = False
    assert triangulation(rows(a,b,r)).isSphere() == tested
    assert expected is None or expected == tested
    return tested


def tricolour(r,p,pi):
    n = len(r)
    args = (tuple(range(n)), r, p)
    sigma = tuple(3*i + (c+1)%3 for i in range(n) for c in range(3))
    alpha = tuple(3*inverse(args[c])[pi[i]]+c for i in range(n) for c in range(3))
    return alpha,sigma


if __name__ == '__main__':
    rng = Random(141)
    for n in range(1,7):
        pool = tuple(permutations(range(n)))
        tests = product(pool,repeat=3) if n <= 3 else (
            tuple(rng.choice(pool) for _ in range(3)) for _ in range(300))
        valid = [verdict for triple in tests if (verdict := check(*triple)) is not None]
        print(n, len(valid),sum(valid))
    for n in range(1,8):
        r = rim(n)
        stock = [p for p in permutations(range(n)) if count(p)+count(compose(inverse(r),p)) == n+1]
        tests = product(stock,repeat=2) if n <= 4 else (
            (rng.choice(stock),rng.choice(stock)) for _ in range(75))
        amount = 0
        for p,pi in tests:
            alpha,sigma = tricolour(r,p,pi)
            check(alpha,inverse(alpha),sigma,True)
            amount += 1
        print('plane',n,amount)
