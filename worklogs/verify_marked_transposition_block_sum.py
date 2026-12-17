"""Compare a divisor recursion with direct monodromy on planar permutations."""

from functools import lru_cache
from itertools import permutations
from math import comb, factorial


def planar(k, n):
    m = (n-1)//2
    top = (k-1)*n-1
    numerator = k*(k-1)*comb(2*k-1, 2)**m*comb(top, m)
    divisor = (top-m+1)*(top-m+2)
    count, remainder = divmod(numerator, divisor)
    assert remainder == 0
    return count


@lru_cache(None)
def symmetric(k, n):
    count = ((n-1)//2)*planar(k, n)
    for a in range(3, n, 2):
        if n % a == 0:
            lifted = k*a-3*((a-1)//2)
            count -= planar(k, a)*symmetric(lifted, n//a)
    return count


def cycles(p):
    seen = set()
    count = 0
    for i in range(len(p)):
        if i in seen:
            continue
        count += 1
        while i not in seen:
            seen.add(i)
            i = p[i]
    return count


def orbit(seed, generators, apply):
    reached = {seed}
    todo = [seed]
    while todo:
        v = todo.pop()
        for g in generators:
            nxt = apply(g, v)
            if nxt not in reached:
                reached.add(nxt)
                todo.append(nxt)
    return reached


def direct(n):
    u = (0,) + tuple(j for i in range(1, n, 2) for j in (i+1, i))
    total = full = 0
    for x in permutations(range(n)):
        if cycles(x) + cycles(tuple(u[i] for i in x)) != (n+3)//2:
            continue
        if len(orbit(0, (u, x), lambda g, i: g[i])) != n:
            continue
        total += 1
        # Adding the marked transposition leaves the components of this edge orbit invariant.
        pairs = orbit((1, 2), (u, x), lambda g, ij: tuple(sorted((g[ij[0]], g[ij[1]]))))
        adjacency = [[] for _ in x]
        for i, j in pairs:
            adjacency[i].append(j)
            adjacency[j].append(i)
        reached = {0}
        todo = [0]
        while todo:
            for j in adjacency[todo.pop()]:
                if j not in reached:
                    reached.add(j)
                    todo.append(j)
        full += len(reached) == n
    m = (n-1)//2
    centralizer = 2**m*factorial(m-1)
    assert total % centralizer == full % centralizer == 0
    return total//centralizer, full//centralizer


if __name__ == '__main__':
    for n in (3, 5, 7, 9):
        observed = direct(n)
        assert observed == (((n-1)//2)*planar(2, n), symmetric(2, n))
        print('direct', n, *observed)
    for n in (15, 21, 25, 27, 45):
        total = ((n-1)//2)*planar(2, n)
        print('divisor recursion', n, total, symmetric(2, n), total-symmetric(2, n))
