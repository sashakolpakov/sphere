"""Check independent leaf and stem orders on a literal spine."""

from itertools import permutations, product as choices
from random import Random

from verify_neutral_component_formula_at_fixed_sites import orbit_count, rank
from verify_positive_tree_branch_extension import cycles, inverse, product


def path_chart(k, red, p, q):
    # Old sites: a fixed root halfedge, then an outgoing/incoming pair per path edge.
    old = 2*k-1
    leaf = tuple(old+i for i in range(k))
    stem = tuple(old+k+i for i in range(k))
    n = old+2*k
    s = list(range(n))
    r = list(range(n))
    action = list(range(n))
    white = [[0]]+[[] for _ in range(k-1)]
    for i, selected in enumerate(red):
        a,b=2*i+1,2*i+2
        s[a],s[b]=b,a
        if selected:
            action[a],action[b]=b,a
        white[i].append(a)
        white[i+1].append(b)
    for i in range(k):
        s[leaf[i]],s[stem[i]]=stem[i],leaf[i]
        action[leaf[i]],action[stem[i]]=leaf[p[i]],stem[q[i]]
        white[i].append(stem[i])
        row=white[i]
        for a,b in zip(row,row[1:]+row[:1]):
            r[a]=b
    return tuple(action),tuple(s),tuple(r)


def check(k, red, p, q):
    action,s,r=path_chart(k,red,p,q)
    f=product(s,action)
    n=len(r)
    alpha=orbit_count(action,r)-len(cycles(p))
    eta=orbit_count(f,r)
    for a,o in ((action,alpha+len(cycles(p))),(f,eta)):
        if len(cycles(a))+len(cycles(r))+len(cycles(product(r,a))) != n+2*o:
            return None
    rows=[sum(1<<i for i in row) for a in (action,f,product(r,action),product(r,f))
          for row in cycles(a)]
    b=n-rank(rows)
    middle=orbit_count(q,p)
    nr=len(cycles(product(p,q)))
    genus_twice=k+2*middle-len(cycles(q))-nr-len(cycles(p))
    graph_rank=1+len(cycles(q))+nr-alpha-eta-middle
    assert genus_twice>=0 and graph_rank>=0 and b==genus_twice+graph_rank
    return b


if __name__=="__main__":
    rng=Random(3842)
    tested=success=0
    for k in (3,4,5):
        perms=list(permutations(range(k)))
        for red in choices((False,True),repeat=k-1):
            for p,q in (choices(perms,repeat=2) if k<=4
                        else (rng.choices(perms,k=2) for _ in range(150))):
                b=check(k,red,p,q)
                if b is not None:
                    tested+=1
                    success+=b==0
    print(f"Verified {tested} registered planar cases, including {success} zero-rank groups.")
