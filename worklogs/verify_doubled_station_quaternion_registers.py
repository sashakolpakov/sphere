"""Check the exact returns, defect bound, and homology bound for the doubled bank."""
from functools import reduce
from itertools import permutations, product
from random import Random

from verify_three_cycle_two_registers import cycles, inverse


def comp(*factors):
    def join(left, right):
        return tuple(left[j] for j in right)
    return reduce(join, factors)


def defect(p):
    return len(p) - cycles(p)


def orbit_count(perms):
    unseen = set(range(len(perms[0])))
    count = 0
    while unseen:
        stack = [unseen.pop()]
        count += 1
        while stack:
            i = stack.pop()
            for p in perms:
                if p[i] in unseen:
                    unseen.remove(p[i])
                    stack.append(p[i])
    return count


def native_nullity(transports, prime=101):
    m = len(transports[0])
    pivots = {}
    for r, t in enumerate(transports):
        for i in range(m):
            row = {r*m+i: 1, ((r+1) % 3)*m+t[i]: 1, ((r-1) % 3)*m+i: -1}
            while row:
                j = min(row)
                coeff = row[j]
                if j not in pivots:
                    scale = pow(coeff, -1, prime)
                    pivots[j] = {p: v*scale % prime for p, v in row.items()}
                    break
                for p, v in pivots[j].items():
                    value = (row.get(p, 0) - coeff*v) % prime
                    if value:
                        row[p] = value
                    else:
                        row.pop(p, None)
    return 3*m-len(pivots)


def check(p, w, check_native):
    k = len(p[0])
    m = 9*k
    z = tuple((i+1) % k for i in range(k))

    def lift(maps, reflect):
        return tuple(9*(maps[t][j] if r < 2 else j) + 3*r + (2-t if reflect else t)
                     for j in range(k) for r in range(3) for t in range(3))

    a, jperm = lift(p, True), lift(w, False)
    b = tuple((i+1) % m for i in range(m))
    third = comp(jperm, b, a)
    w0 = comp(a, inverse(b), inverse(third))
    w1 = comp(b, inverse(third), inverse(a))
    w2 = comp(third, inverse(a), inverse(b))
    assert w2 == jperm

    s1 = comp(p[1], inverse(p[2]), inverse(w[1]))
    s2 = comp(p[0], inverse(p[1]), inverse(w[2]))
    h = comp(inverse(w[0]), p[2])
    g = tuple(inverse(p[0]))
    d, other = comp(h, g), comp(g, h)
    u = comp(inverse(p[2]), inverse(w[1]), inverse(p[1]), inverse(p[0]))
    v = comp(inverse(w[0]), inverse(p[0]), inverse(p[1]), inverse(w[2]), inverse(p[2]))
    length = sum(map(defect, (*w, s1, s2)))
    assert comp(inverse(w[0]), inverse(w[1]), inverse(s1), inverse(w[2]), inverse(s2)) == d
    assert length >= defect(d)

    w0cube, w1cube = comp(w0, w0, w0), comp(w1, w1, w1)
    # The w0 rim was conjugated by W0^-1 in computing its cube on residue zero.
    expected = comp(w[0], d, inverse(z), other, inverse(z), inverse(w[0]))
    assert [w0cube[9*i] for i in range(k)] == [9*i for i in expected]
    for r, step in enumerate((v, comp(u, v), u)):
        assert [w1cube[9*i+3*r] for i in range(k)] == [9*i+3*r for i in step]
    rim_cycles = cycles(expected)
    slack = 1+2*length+sum(map(defect, (u, v, comp(u, v))))-rim_cycles
    assert slack == sum(map(defect, (w0, w1, w2)))-(m-1)
    assert slack >= 0 and rim_cycles <= 1+2*defect(d)
    if slack or cycles(comp(w2, w1, w0)) != 1:
        return 0, 0, 0
    assert u == v == tuple(range(k))
    assert rim_cycles == 1+2*defect(d)
    rational_bound = 2*(cycles(d)-orbit_count((*p, *w)))
    assert rational_bound >= 0
    if check_native:
        assert native_nullity((a, b, third)) >= rational_bound
    return 1, int(any(defect(x) for x in w)), int(rational_bound == 0)


if __name__ == '__main__':
    # k=3 exhausts all six input permutations, including noncommuting inputs.
    perms = list(permutations(range(3)))
    total = [0, 0, 0]
    for data in product(perms, repeat=6):
        result = check(data[:3], data[3:], True)
        total = [a+b for a, b in zip(total, result)]
    print('k=3, (full planar, moving J, zero homology lower bound):', tuple(total))
    rng = Random(648)
    for k in (5, 7, 11):
        identity = tuple(range(k))
        cycle = tuple([1, 2, 0, *range(3, k)])
        assert check((cycle,)*3, (identity,)*3, True) == (1, 0, 0)
        for _ in range(128):
            data = [tuple(rng.sample(range(k), k)) for _ in range(6)]
            check(data[:3], data[3:], False)
    print('Exact cube, defect and native-rank checks passed.')
