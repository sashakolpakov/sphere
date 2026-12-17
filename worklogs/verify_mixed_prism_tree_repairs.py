"""Compare the mixed-order Hamiltonian repair with its full native signed words."""
from collections import Counter
from random import Random

from verify_reversing_cycle_registrations import (
    compose,
    cycles,
    group_from_words,
    inverse,
    signed_words,
)
from verify_twelve_site_corner_prisms import prism_edges, registration


def check(holes,rng,inverse_caps=False):
    m = 3*holes
    n = 4*m
    tree = [(3*h,3*(h+1)+1) for h in range(holes-1)]
    up = {i for i,_ in tree}
    down = {k for _,k in tree}
    free = sorted(set(range(m))-up-down)
    rng.shuffle(free)
    pi = [-1]*m
    selected = set(free) if inverse_caps else set()
    if inverse_caps:
        inner = [j for j in free if 3<=j<m-3]
        untied = [(1,2),(m-3,m-1),*zip(inner[::2],inner[1::2])]
    else:
        untied = zip(free[::2],free[1::2])
    for i,k in [*tree,*untied]:
        pi[i],pi[k] = k,i
    tau = tuple(3*(i//3)+(i+1)%3 for i in range(m))
    back = inverse(tau)
    sigma = tuple(2*m+i for i in range(m))+tuple(pi)+tuple(m+i for i in pi)+tuple(3*m+i for i in tau)
    u = [-1]*n
    for j in range(m):
        wr = [pi[j],m+j,3*m+j,2*m+j] if j in down else [pi[j],m+j,2*m+j,3*m+j]
        for x,y in zip(wr,wr[1:]+wr[:1]):
            u[x]=y
    r = compose(inverse(sigma),u)
    b = prism_edges(r)
    q,p,labels = registration(sigma)
    old = signed_words(b,p,labels)
    assert set(map(len,cycles(r))) == {12}

    corner = list(range(6*n))
    def pair(i,j):
        assert corner[i]==i and corner[j]==j and i!=j
        corner[i],corner[j] = j,i

    for i in range(n):
        t,rt = 3*i+1,3*r[i]
        rb,bb = 3*(n+r[i])+1,3*(n+i)
        if i < m and i not in up:
            assert q[t]==rb
            pair(t,rb)
        elif i in up or i-m in down | selected or i-3*m in up:
            pair(t,rt)
            pair(rb,bb)
        else:
            pair(t,bb)
            pair(rt,rb)

    outside = list(range(n))
    def cap(bank,i,j):
        pair(3*(bank+i)+2,3*(bank+j)+2)
        if bank == 0:
            outside[i],outside[j]=j,i

    for i,k in tree:
        cap(0,k,3*m+back[i])
        cap(0,2*m+i,3*m+k)
        cap(0,m+k,2*m+k)
        cap(n,m+k,2*m+k)
    if inverse_caps:
        for j in range(holes):
            l=3*j+2
            cap(0,2*m+l,l-2)
            cap(n,2*m+l,l-2)
    # Relative rotation R or its inverse gives the same Euler count against an involution.
    assert (sum(len(list(cycles(s))) for s in (r,outside,compose(r,outside)))==n+2)

    extra = signed_words(corner,q,labels)
    group = group_from_words(n,[*old,*extra])
    ab = group.abelianisation()
    rank = (holes+2)//2 if inverse_caps else holes+2
    assert ab.rank()==rank and ab.countInvariantFactors()==1
    assert int(str(ab.invariantFactor(0)))==2*holes
    # Regina's small reduced presentation gives a direct normal-form check as well.
    if group.countRelations()==1:
        rel = group.relation(0)
        assert rel.countTerms()==1 and abs(rel.term(0).exponent)==2*holes
        assert group.countGenerators()==rank+1
    return group.countGenerators(),group.countRelations()


if __name__ == '__main__':
    rng=Random(135)
    for holes in range(2,15,2):
        counts=Counter(check(holes,rng) for _ in range(3))
        capped=Counter(check(holes,rng,True) for _ in range(3))
        print(holes,dict(counts),dict(capped))
