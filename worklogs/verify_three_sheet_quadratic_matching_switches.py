"""Compare the three-sheet commutator walk to its sparse signed clock, with multiplicity."""

from collections import Counter
from random import Random


def canonical(word):
    return min(tuple(word[i:]+word[:i]) for i in range(len(word)))


def matching(edges, m, offset):
    image = list(range(m))
    label = [0]*m
    for i, (u, v) in enumerate(edges, offset+1):
        assert not label[u] and not label[v]
        image[u], image[v] = v, u
        label[u], label[v] = i, -i
    return image, label


def sparse(m, p, q):
    slots = []
    for kind, edges in enumerate((p, q)):
        for i, edge in enumerate(edges, 1+kind*len(p)):
            for u, signed in zip(edge, (i, -i)):
                positions = ((0,-u),(1,u-1)) if not kind else ((2,u-1),(3,-1-u))
                for role, x in positions:
                    slots.append((pow(2,-1,m)*x % m, role, signed))
    slots.sort()
    ids = {(role, s): i for i, (_, role, s) in enumerate(slots)}
    seen, result = set(), Counter()
    for i in range(len(slots)):
        if i in seen:
            continue
        row = []
        while i not in seen:
            seen.add(i)
            _, role, s = slots[i]
            row.append(s)
            i = (ids[role, -s]+1) % len(slots)
        result[canonical(row)] += 1
    return result


def direct(m, p, q):
    P, p_label = matching(p, m, 0)
    Q, q_label = matching(q, m, len(p))
    A, B = [(-i) % m for i in range(m)], [(1-i) % m for i in range(m)]
    # Literal three-block Schreier generators, and the labels of their forward steps.
    a, b, av, bv = [], [], [], []
    for h in range(3):
        for i in range(m):
            a.append(m+i if h==0 else P[i] if h==1 else 2*m+A[i])
            b.append(B[i] if h==0 else 2*m+i if h==1 else m+Q[i])
            av.append(p_label[i] if h==1 else 0)
            bv.append(q_label[i] if h==2 else 0)
    ai, bi = [0]*(3*m), [0]*(3*m)
    for i in range(3*m):
        ai[a[i]], bi[b[i]] = i, i
    seen, result = set(), Counter()
    for i in range(m):
        if i in seen:
            continue
        row = []
        while i not in seen:
            assert i < m
            seen.add(i)
            for _ in range(3):
                row.append(av[i]); i = a[i]
                row.append(bv[i]); i = b[i]
                i = ai[i]; row.append(-av[i])
                i = bi[i]; row.append(-bv[i])
        row = [s for s in row if s]
        if row:
            result[canonical(row)] += 1
        else:
            assert not p and not q
    return result


if __name__ == '__main__':
    rng = Random(701)
    tests = 0
    for m in (3, 9, 23, 101):
        for j, k in ((0,0), (1,0), (0,1), (m//4,m//3), (m//2,m//2)):
            def pick(size):
                sites = rng.sample(range(m), 2*size)
                return list(zip(sites[::2], sites[1::2]))
            p, q = pick(j), pick(k)
            assert sparse(m,p,q) == direct(m,p,q)
            tests += 1
    print(f'{tests} sparse words agree with the native commutator returns')
