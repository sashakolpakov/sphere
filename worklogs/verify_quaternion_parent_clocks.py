"""Read the Q8 square table and check consecutive clock-stride counts."""
from collections import defaultdict
from random import Random

from verify_cubic_prism_sphere_actions import four_row_group
from verify_mixed_face_port_maps import inverse
from verify_second_parity_cubic_returns import QUATERNION
from verify_six_sheet_three_page_returns import cycles, path
from verify_two_block_cubic_six_words import filled_group

RED = (1, -1, 4, -4)
BLUE = (2, -3, -2, 3)
BASE = RED+BLUE
UNITS = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))


def mul(p, q):
    return (1 if p*q > 0 else -1)*UNITS[abs(p)-1][abs(q)-1]


def ncycles(p):
    return len(list(cycles(p)))


def trace():
    square = defaultdict(set)
    for word in QUATERNION:
        for seed in BASE:
            points, i = [], seed
            for s in word:
                points.append(i)
                i = mul(i, {'a': 2, 'b': 3, 'A': -2, 'B': -3}[s])
            assert i == seed and len(set(points)) == 4
            red = tuple(sorted(RED.index(p) for p in points if p in RED))
            blue = tuple(sorted(BLUE.index(p) for p in points if p in BLUE))
            square[red].add(blue)
    m0, m1 = {(0, 3), (1, 2)}, {(0, 1), (2, 3)}
    assert square == {(0, 1): m0, (2, 3): m1, (0, 2): m0|{(1, 3)},
                      (1, 3): m0|{(1, 3)}, (0, 3): m1|{(0, 2)}, (1, 2): m1|{(0, 2)}}
    return square


def table(order, h, phase):
    n = len(order)
    full, first, second = ([0]*n for _ in range(3))
    for k, i in enumerate(order):
        full[i] = order[(k+1) % n]
        first[i] = order[(phase-k) % n]
        second[i] = order[(h+phase-k) % n]
    return tuple(range(n)), tuple(full), tuple(first), tuple(second)


def transition(row, j, k):
    return path(inverse(row[j]), row[k])


def native(rows):
    n = len(rows[0][0])
    maps = {}
    for name, u in (('a', 2), ('b', 3)):
        lift = []
        for v in BASE:
            w = mul(v, u)
            if v in RED:
                voltage = rows[RED.index(v)][BLUE.index(w)]
            else:
                voltage = inverse(rows[RED.index(w)][BLUE.index(v)])
            lift.extend(n*BASE.index(w)+i for i in voltage)
        maps[name] = tuple(lift)
    return maps


def remove_chord(row):
    s = list(row[2])
    i = next((i for i, j in enumerate(s) if i != j), None)
    if i is not None:
        j = s[i]
        s[i], s[j] = i, j
    return row[:2]+(tuple(s), row[3])


def main():
    square = trace()
    rng = Random(81231)
    checked = 0
    for n in range(2, 11):
        order = tuple(range(n))
        for h in range(n):
            qorder = list(order)
            rng.shuffle(qorder)
            c = table(order, h, rng.randrange(n))
            d = table(qorder, h+1, rng.randrange(n))
            for row in (c, d, remove_chord(c)):
                local = four_row_group(row)
                local.simplify()
                assert local.countGenerators() == 0
            rows = [(order,)*4]*2+[c, d]
            maps = native(rows)
            relcount = sum(ncycles(path(*(maps[s] if s in maps else inverse(maps[s.lower()])
                                          for s in word))) for word in QUATERNION)
            total = sum(ncycles(path(transition(rows[r], j, k),
                                     inverse(transition(rows[s], j, k))))
                        for (r, s), pairs in square.items() for j, k in pairs)
            assert total == relcount
            rank = filled_group(maps, QUATERNION).abelianisation().rank()
            assert rank >= 8*n+1-total
            from math import gcd
            g, gg = gcd(n, h), gcd(n, h+1)
            extra = sum(ncycles(path(transition(c, j, k), inverse(transition(d, j, k))))
                        for j, k in ((0, 1), (2, 3)))
            assert total == 6*n+g+gg+6+extra
            if not rank:
                assert n-ncycles(path(c[1], inverse(d[1]))) <= 2*min(g, gg)+5
            checked += 1
    print(checked, "Q8 lifts with exact cell inventories and noncrossing chord deletions.")


if __name__ == '__main__':
    main()
