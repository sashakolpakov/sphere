"""Check the folded intersection matrix against the literal three-block walks."""

from itertools import product
from math import gcd
from random import Random
import sys

from verify_three_sheet_quadratic_matching_switches import direct


def rank(rows):
    basis = {}
    for x in rows:
        while x:
            j = x.bit_length()-1
            if j not in basis:
                basis[j] = x
                break
            x ^= basis[j]
    return len(basis)


def interlace(e, f):
    a, b = sorted(e)
    return (a < f[0] < b) != (a < f[1] < b)


def folded(u, offset, m):
    residue = (8*u-offset) % (8*m)
    return min(residue, 8*m-residue)


def check(m, p, q, full_group=False):
    k = len(p)+len(q)
    h = (m+1)//2
    slots = []
    for colour, edges in enumerate((p, q)):
        for j, edge in enumerate(edges, colour*len(p)):
            for u in edge:
                positions = ((0,-u),(1,u-1)) if colour == 0 else ((2,u-1),(3,-1-u))
                for role, x in positions:
                    slots.append((h*x % m, role, 2*j+role%2))
    chords = [[] for _ in range(2*k)]
    for pos, (_, _, j) in enumerate(sorted(slots)):
        chords[j].append(pos)
    K = [sum(1<<j for j, f in enumerate(chords) if interlace(e, f)) for e in chords]
    tk = [K[2*i]^K[2*i+1] for i in range(k)]
    mixed = [sum(((row >> (2*j) ^ row >> (2*j+1)) & 1) << j for j in range(k)) for row in tk]
    ends = [tuple(folded(u, off, m) for u in e) for edges, off in ((p,3),(q,1)) for e in edges]
    expectation = [sum(1<<j for j, f in enumerate(ends) if (i < len(p)) != (j < len(p)) and interlace(e, f))
                   for i, e in enumerate(ends)]
    assert expectation == mixed
    words = direct(m, p, q)
    rows = []
    for word in words:
        row = 0
        for x in word:
            row ^= 1 << (abs(x)-1)
        rows.append(row)
    beta = k-rank(rows)
    assert sum(words.values()) == 1+2*k-rank(K)
    assert beta == rank(K)-rank(tk)
    assert (beta == 0) == (rank(K) == rank(mixed))
    if k == m-1:
        def parameter(es):
            a = sum(es[0]) % m
            return a if all((u+v)%m == a for u,v in es) else None
        a, b = parameter(p), parameter(q)
        classified = a is not None and b == a and gcd(a,m) == gcd(a-1,m) == 1
        assert classified == (beta == 0)
        if full_group and classified:
            from regina import engine as regina
            group = regina.GroupPresentation(k, [])
            for word in words:
                w = regina.GroupExpression()
                for x in word:
                    w.addTermLast(abs(x)-1, 1 if x>0 else -1)
                group.addRelation(w)
            group.simplify()
            assert group.countGenerators() == 0


def near_perfect(sites):
    for i in range(len(sites)):
        yield from perfect(sites[:i]+sites[i+1:])


def perfect(sites):
    if not sites:
        yield []
    for i in range(1, len(sites)):
        for tail in perfect(sites[1:i]+sites[i+1:]):
            yield [(sites[0], sites[i])]+tail


if __name__ == '__main__':
    use_regina = '--regina' in sys.argv
    tests = 0
    for m in (3,5):
        for p,q in product(near_perfect(list(range(m))), repeat=2):
            check(m,p,q,use_regina)
            tests += 1
    rng = Random(1231)
    for m in (7,13,23,47):
        for j in range(1, m//2+1):
            for z in (0, j, m//2):
                def choose(n):
                    sites = rng.sample(range(m), 2*n)
                    return list(zip(sites[::2], sites[1::2]))
                check(m, choose(j), choose(z))
                tests += 1
        for a in range(m):
            p = [(u,(a-u)%m) for u in range(m) if u<(a-u)%m]
            check(m, p, p, use_regina)
            tests += 1
    print(f'{tests} matching pairs agree on ranks, interval crossings, and the saturated classification')
