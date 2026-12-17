"""Literal square tracks on inverse-slice face flags and the finite power test."""

from itertools import product

from regina import engine as regina

from verify_flag_origami_realization import flag_matchings
from verify_full_wreath_native_doubling import compose, cycles


def matrix_product(x, y):
    a, b, c, d = x
    u, v, w, z = y
    return ((a*u+b*w) % 5, (a*v+b*z) % 5, (c*u+d*w) % 5, (c*v+d*z) % 5)


def power_test():
    identity = (1, 0, 0, 1)
    group = [x for x in product(range(5), repeat=4) if (x[0]*x[3]-x[1]*x[2]) % 5 == 1]
    normalizers = [(h, (h[3], -h[1] % 5, -h[2] % 5, h[0])) for h in group]
    detected = {}
    for m in (1, 2, 3, 5):
        orders = set()
        for a in group:
            powers = [identity]
            p = a
            while p != identity:
                powers.append(p)
                p = matrix_product(p, a)
            x, y = powers[m % len(powers)], powers[(m+1) % len(powers)]
            if any(matrix_product(matrix_product(h, x), back) == y for h, back in normalizers):
                orders.add(len(powers))
        detected[m] = sorted(orders)
    assert detected == {1: [1, 3], 2: [1, 5], 3: [1], 5: [1]}
    return detected


def interfaces(v, u):
    left, right, m, n = [tuple(c) for c in cycles(v)]
    types = []
    for p, q in product(range(3), repeat=2):
        x = {s: f[(h-j) % 3] for f, h in ((m,p), (n,q)) for j, s in enumerate(f)}
        through = {}
        for i, s in enumerate(left):
            j = u[s]
            while j in x and x[j] != j:
                j = u[x[j]]
            if j in right:
                through[i] = right.index(j)
        if len(through) != 2:
            continue
        dead_left, = set(range(3)) - set(through)
        dead_right, = set(range(3)) - set(through.values())
        # Mark the first residual slot after the dead one in each oriented triple.
        # The reversing bridge exchanges the two sides of this local marking.
        flip = int(through[(dead_left+1) % 3] == (dead_right+1) % 3)
        types.append((p,q,dead_left,dead_right,flip))
    assert len(types) == 6 and sum(row[4] for row in types) == 2
    return (left, right, m, n), types


def check_rail(info, faces, u):
    size = len(info)
    left, right, m, n = faces
    x = list(range(12*size))
    labels = [0] * len(x)
    for i, (p,q,_,dead_right,_) in enumerate(info):
        j = (i+1) % size
        offset = info[j][2] + dead_right
        for t in range(3):
            for f, phase in ((m,p), (n,q)):
                x[12*i + f[t]] = 12*i + f[(phase-t) % 3]
            src, dst = 12*i + right[t], 12*j + left[(offset-t) % 3]
            x[src], x[dst] = dst, src
            if j == 0:
                labels[src], labels[dst] = 1, -1
    uu = tuple(12*i + j for i in range(size) for j in u)
    exponents = [sum(labels[k] for k in c) for c in cycles(compose(uu, x))]
    from math import gcd
    order = gcd(*exponents)
    assert order == 1 + sum(row[4] for row in info) % 2
    return order


if __name__ == "__main__":
    print("Nontrivial candidates in SL(2,5) by element order:", power_test())
    v, u, _ = flag_matchings(regina.Example3.threeSphere())
    faces, rows = interfaces(v, u)
    for n in range(1, 6):
        squares = sum(check_rail(info, faces, u) == 2 for info in product(rows, repeat=n))
        assert squares == (6**n - 2**n)//2
        print(n, "tetrahedra,", squares, "C2 choices,", 6**n-squares, "trivial choices")
