"""Compare vertex-group and based-return dimensions with native Schreier rows."""

from collections import Counter

from verify_positive_tree_branch_extension import cycles
from verify_small_period_flag_blocks import inv, mul


def orbits(gens):
    pending = set(range(len(gens[0])))
    lengths = []
    while pending:
        todo = [pending.pop()]
        size = 0
        while todo:
            x = todo.pop()
            size += 1
            for perm in gens:
                if perm[x] in pending:
                    pending.remove(perm[x])
                    todo.append(perm[x])
        lengths.append(size)
    return Counter(lengths)


def dimensions(a, b, t, p, prime):
    n = len(a)
    pivots = {}
    def insert(start, word):
        row = {}
        site = start
        for letter in reversed(word):
            column = (site, letter)
            row[column] = (row.get(column, 0) + 1) % prime
            site = (a, b, t)[letter][site]
        assert site == start
        row = {j: value for j, value in row.items() if value}
        while row:
            j = min(row)
            if j not in pivots:
                scalar = pow(row[j], -1, prime)
                pivots[j] = {i: (scalar*x) % prime for i, x in row.items()}
                break
            scalar = row[j]
            for i, x in pivots[j].items():
                row[i] = (row.get(i, 0) - scalar*x) % prime
                if not row[i]:
                    del row[i]
    for word in ((0,)*3, (1,)*3, (0,1)*2, (2,)*2, (0,2)*2):
        for i in range(n):
            insert(i, word)
    before = 2*n+1-len(pivots)
    for cycle in cycles(p):
        insert(cycle[0], (1, 1, 2)*len(cycle))
    return before, 2*n+1-len(pivots)


def check(a, b, t):
    n = len(a)
    fixed = lambda x: sum(v == i for i, v in enumerate(x))
    p = mul(inv(b), t)
    h = mul(a, b)
    assert orbits([b, t]) == {n: 1}
    u, v = orbits([a, b]), orbits([a, t])
    graph = len(cycles(a)) - sum(u.values()) - sum(v.values()) + 1
    circle = [frozenset(c) for c in cycles(p)]
    preserved = sum(frozenset(h[i] for i in c) == c for c in circle)
    genus2 = n+2-len(cycles(b))-len(cycles(t))-len(circle)
    assert genus2 >= 0 and genus2 % 2 == 0
    assert 2*preserved == fixed(h) + fixed(t)
    before2, after2 = dimensions(a, b, t, p, 2)
    before3, after3 = dimensions(a, b, t, p, 3)
    assert before2 == graph + fixed(t) + 2*u[3] + u[6]
    assert before3 == graph + v[2]
    assert 2*after2 >= genus2 + fixed(t)+u[3]-u[1]
    assert 2*after3 >= genus2 + 2*v[2]
    if n > 1 and not (u[1] or u[3] or u[4] or fixed(t)) and u[6]:
        assert after2 >= 1
    if n > 1 and not (after2 or after3):
        assert genus2 == 0 and u == {12: n//12} and v == {6: n//6}
    return genus2//2, after2, after3


if __name__ == "__main__":
    assert check((0,), (0,), (0,)) == (0, 0, 0)
    assert check((0,1), (0,1), (1,0))[2] > 0
    six = ((2,4,3,0,5,1), (3,0,5,1,2,4), (3,5,2,0,4,1))
    assert check(*six) == (0, 1, 0)
    a = (7,9,8,0,6,4,5,3,11,10,1,2)
    b = (8,0,6,5,7,11,9,10,1,2,4,3)
    t = (8,6,7,11,9,10,1,2,0,4,5,3)
    assert check(a, b, t) == (0, 0, 0)
    t = (23,5,12,14,10,1,9,20,15,6,4,19,2,18,3,8,21,22,13,11,7,16,17,0)
    twice = lambda x: x + tuple(j+12 for j in x)
    assert check(twice(a), twice(b), t)[0] > 0
    print("Verified the binary and ternary rank formulas on the point, elliptic blocks, a free passing table and a positive-genus modular pair.")
