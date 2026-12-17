"""Verify the geodesics and orbit obstruction in opposite full clocks."""
from functools import cache
from itertools import permutations

from verify_clock_cycle_substitution import cycles, inverse, six_word_nullity


@cache
def length(p):
    return len(p) - len(cycles(p))


@cache
def inv(p):
    return tuple(inverse(p))


@cache
def compose(p, q):
    return tuple(p[i] for i in q)


def orbits(*rows):
    left = set(range(len(rows[0])))
    count = 0
    while left:
        start = left.pop()
        queue = [start]
        while queue:
            i = queue.pop()
            for p in rows:
                j = p[i]
                if j in left:
                    left.remove(j)
                    queue.append(j)
        count += 1
    return count


def planar(a, b):
    n = len(a)
    return (length(a) + length(b) + length(compose(inv(a), b))
            == 2 * (n - orbits(a, b)))


def geodesic(x, y):
    return length(x) + length(compose(inv(x), y)) == length(y)


def rows(p, q, u, v, m):
    n = len(m)
    across = tuple(range(n, 2 * n)) + m
    a = u + tuple(n + i for i in q)
    c = p + tuple(n + i for i in v)
    return across, a, c


def count(n):
    sy = list(permutations(range(n)))
    q = tuple((i + 1) % n for i in range(n))
    ok = 0
    for p in sy:
        if length(p) != n - 1:
            continue
        for u in sy:
            if not geodesic(u, p):
                continue
            for v in sy:
                if not geodesic(v, q):
                    continue
                for m in sy:
                    across, a, c = rows(p, q, u, v, m)
                    if not planar(across, a) or not planar(across, c):
                        continue
                    back = inv(across)
                    if not planar(compose(back, a), compose(back, c)):
                        continue
                    assert geodesic(u, inv(q)) and geodesic(v, inv(p))
                    assert geodesic(m, q) and geodesic(m, p)
                    assert six_word_nullity((across, a, c)) >= orbits(m, u, v) - 1
                    ok += 1
    return ok


if __name__ == '__main__':
    for n in range(1, 5):
        print(n, count(n))
