"""Exact wreath-product enumeration on the symmetric path anchor."""

from itertools import permutations, product
from math import factorial

from verify_growing_common_power_roots import compose, cycles, inverse, native_table, relative


def chain(k):
    d = 3*k - 1
    a = list(range(d))
    c = list(range(d))
    for i in range(k):
        core = [3*i, 3*i+1]
        for row, slots in ((a, ([3*i-1] if i else []) + core),
                           (c, core + ([3*i+2] if i+1 < k else []))):
            for s, target in zip(slots, slots[1:] + slots[:1]):
                row[s] = target
    return tuple(a), tuple(c)


def centralizer(order, phase, flip):
    h = [3*j+(s+f) % 3 for j, f in zip(order, phase) for s in range(3)]
    k = len(order)
    return tuple(h + [3*k+flip, 3*k+1-flip])


def expected(order, phase, flip):
    t = sum(bool(f) for f in phase)
    return (not flip and order == tuple(reversed(range(t))) + tuple(range(t, len(order)))
            and (not t or phase[:t] == (phase[0],)*t and phase[0] != 0))


def letter(s):
    if s % 3 == 1:
        return 0
    return -(s // 3) if s % 3 == 0 else s // 3 + 1


def reduced(circuit):
    word = []
    for s in circuit:
        z = letter(s)
        if z and word and z == -word[-1]:
            word.pop()
        elif z:
            word.append(z)
    return word


def forest(k, returns):
    index = {v: j for j, z in enumerate(returns) for v in z}
    parent = list(range(len(returns)))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for i in range(k-1):
        u, v = root(index[3*i+2]), root(index[3*i+3])
        if u == v:
            return False
        parent[u] = v
    return True


def audit(k):
    a, c = chain(k)
    b = compose(a, c)
    ainv, binv = inverse(a), inverse(b)
    assert all(not reduced(z) for row in (ainv, binv) for z in cycles(row))
    a3 = compose(a, compose(a, a))
    assert [(i,j) for i,j in enumerate(a3) if i != j] == [(0, 1), (1, 0)]
    checked = passing = 0
    for order in permutations(range(k-1)):
        for phase, flip in product(product(range(3), repeat=k-1), range(2)):
            h = centralizer(order, phase, flip)
            assert compose(h, c) == compose(c, h)
            hinv = inverse(h)
            x = compose(a, compose(h, compose(ainv, hinv)))
            moving = compose(hinv, compose(x, h))
            assert compose(hinv, compose(relative(a, x), h)) == ainv
            assert compose(hinv, compose(relative(b, x), h)) == binv
            returns = cycles(moving)
            ok = forest(k, returns)
            assert ok == (len(a) - len(returns) == 2*sum(bool(f) for f in phase))
            assert ok == expected(order, phase, flip)
            if k <= 4:
                table = native_table(a, relative(x, b), x)
                assert table.isSphere() == ok
            checked += 1
            passing += int(ok)
    assert checked == 2*3**(k-1)*factorial(k-1) and passing == 2*k-1
    print(f"k={k} degree={len(a)} candidates={checked} spheres={passing}", flush=True)


if __name__ == "__main__":
    for size in range(2, 7):
        audit(size)
