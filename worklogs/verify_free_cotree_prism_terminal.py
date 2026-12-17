"""Check the modified terminal and its exact remaining undirected free group."""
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


def terminal_chart(holes,rng):
    m = 3*holes
    n = 4*m
    tree = [(3*h,3*(h+1)+1) for h in range(holes-1)]
    up = {i for i,_ in tree}
    down = {k for _,k in tree}
    free = sorted(set(range(m))-up-down)
    rng.shuffle(free)
    pi = [-1]*m
    fixed = {1,2}
    selected = set(free) - fixed
    free = [j for j in free if j not in fixed]
    untied = [(1,1),(2,2),*zip(free[::2],free[1::2])]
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
    for j in fixed:
        for role in (j,m+j,2*m+j):
            u[role] = sigma[sigma[role]]
    u[3*m+1],u[3*m+2] = 3*m+2,3*m+1
    r = compose(inverse(sigma),u)
    b = prism_edges(r)
    q,p,labels = registration(sigma)
    old = signed_words(b,p,labels)
    assert sorted(map(len,cycles(r))) == sorted([3,3,1,5]+[12]*(holes-1))
    assert r[3*m+1] == 3*m+1

    corner = list(range(6*n))
    def pair(i,j):
        assert corner[i]==i and corner[j]==j and i!=j
        corner[i],corner[j] = j,i

    for i in range(n):
        t,rt = 3*i+1,3*r[i]
        rb,bb = 3*(n+r[i])+1,3*(n+i)
        if i==3*m+1:
            continue
        if (i%m in fixed and i<3*m) or (i < m and i not in up):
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
    for z in selected:
        cap(0,2*m+z,z)
        cap(n,2*m+z,z)
    cap(0,1,2)
    cap(0,m+2,m)
    square_end = 3*(n+3*m+1)
    tree_end = 3*(3*m)+2
    assert q[tree_end]==square_end
    pair(tree_end,square_end)

    return pi, selected, r, b, q, labels, old, corner


def ordinary_chart(b, corner):
    n = len(b)//6
    # The three new links join previously disjoint drawn components by bridges.
    # Check the ordinary chart itself, including the changed exterior face.
    a6 = tuple(6*(j//6)+(j+1)%6 for j in range(12*n))
    full_b = tuple(2*b[j//2] if j%2==0 else 2*corner[j//2]+1 for j in range(12*n))
    reached = {0}
    stack = [0]
    while stack:
        site = stack.pop()
        for target in (a6[site],full_b[site]):
            if target not in reached:
                reached.add(target)
                stack.append(target)
    euler = sum(len(list(cycles(s))) for s in (a6,full_b,compose(inverse(a6),full_b)))-12*n
    return len(reached)==12*n, euler


def check(holes,rng):
    _, _, r, b, q, labels, old, corner = terminal_chart(holes,rng)
    n = len(r)
    assert ordinary_chart(b,corner) == (True,2)
    extra = signed_words(corner,q,labels)
    group = group_from_words(n,[*old,*extra])
    ab = group.abelianisation()
    assert ab.rank()==holes//2 and ab.countInvariantFactors()==0
    assert group.countGenerators()==holes//2 and group.countRelations()==0
    return group.countGenerators(),group.countRelations()


if __name__=='__main__':
    rng=Random(33157)
    for holes in range(2,17,2):
        print(holes,Counter(check(holes,rng) for _ in range(3)))
