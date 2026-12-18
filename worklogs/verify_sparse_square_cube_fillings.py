"""Verify the two square/cube fillings, their products and the regular forest."""

from itertools import product

from regina import engine as regina

from verify_interval_exchange_marked_orbits import marked_data, prefix
from verify_square_cube_interval_returns import power
from verify_two_interval_orders_in_the_wheel import interval_data
from verify_wheel_registration_counts import compose, cycles, inverse


ROOTS = ((5, 4, 2, 0, 1, 6, 3), (1, 3, 4, 2, 6, 0, 5))
DEFECT = (0, 1, 6, 3, 5, 4, 2)


def verify(choice, padding):
    n = 7*len(choice) + padding
    numerator = tuple((i+1) % 7 for i in range(7))
    local_p = compose(numerator, inverse(DEFECT))

    def blocks(rows):
        return tuple(7*j+x for j, row in enumerate(rows) for x in row) + tuple(range(n-padding, n))

    p = blocks([local_p]*len(choice))
    q = blocks([DEFECT]*len(choice))
    b = blocks([ROOTS[h] for h in choice])
    x = compose(b, p)
    a = compose(p, inverse(power(b, 3)))
    t, r = power(b, 3), power(x, 2)
    assert r == compose(q, t)
    assert b != inverse(q) and t != tuple(range(n)) and r != tuple(range(n))
    global_previous = tuple((i-1) % n for i in range(n))
    registration = tuple(slot for i in range(n) for slot in (3*global_previous[i]+2, 3*b[i]+1, 3*a[i]))
    _, cuts, _, _, clock, names = interval_data(registration, (1, 8, 3)*n, 0)
    mu, _, active = marked_data(cuts, clock, names)
    assert len(active) == 12*n and prefix(mu, tuple((i-1) % (3*n) for i in range(3*n)))
    assert mu == tuple(mark for i in range(n) for mark in (3*global_previous[i]+2, 3*p[i], 3*q[i]+1))
    group = regina.GroupPresentation(n)
    for j in range(n):
        word = regina.GroupExpression()
        for site, sign in ((j, 1), (b[j], 1), (b[b[j]], 1), (p[x[j]], -1), (p[j], -1)):
            word.addTermLast(site, sign)
        group.addRelation(word)
    group.simplify()
    assert group.countGenerators() == 0

    cb, cx = cycles(b), cycles(x)
    vertices = [("B", min(c)) for c in cb] + [("X", min(c)) for c in cx]
    forest = [{z} for z in vertices]
    regular = [c for c in cycles(t) if all(t[i] == r[i] for i in c)]
    for segment in regular:
        endpoints = {("B", min(next(c for c in cb if segment[0] in c))),
                     ("X", min(next(c for c in cx if segment[0] in c)))}
        touched = [component for component in forest if component & endpoints]
        assert len(touched) == 2
        forest = [component for component in forest if component not in touched]
        forest.append(touched[0] | touched[1])
    for component in forest:
        assert sum(("B", min(c)) in component and len(c) % 3 != 0 for c in cb) <= 1
        assert sum(("X", min(c)) in component and len(c) % 2 != 0 for c in cx) <= 1
    return mu, registration


if __name__ == "__main__":
    total = 0
    for blocks in range(1, 6):
        for padding in (0, 3):
            out = [verify(choice, padding) for choice in product(range(2), repeat=blocks)]
            assert len({mu for mu, _ in out}) == 1
            assert len({row for _, row in out}) == 2**blocks
            total += len(out)
    print(f"{total} periodic fillings agree on the prescribed returns and pass all group and forest checks.")
