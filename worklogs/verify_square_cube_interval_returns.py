"""Check the actual marked words and their square/cube reduction."""

from itertools import permutations, product

from regina import engine as regina

from verify_interval_exchange_marked_orbits import marked_data, presentation, prefix
from verify_two_interval_orders_in_the_wheel import interval_data
from verify_wheel_registration_counts import compose, cycles, inverse


def power(row, exponent):
    result = tuple(range(len(row)))
    for _ in range(exponent):
        result = compose(result, row)
    return result


def verify(a, b):
    n = len(a)
    e_inv = tuple((i-1) % n for i in range(n))
    p = compose(a, power(b, 3))
    q = compose(b, compose(a, compose(power(b, 4), a)))
    x = compose(b, p)
    assert power(x, 2) == compose(q, power(b, 3))
    # Source c,b,a; their target ranks in each numerical column are 2,1,0.
    order = tuple(slot for i in range(n) for slot in (3*e_inv[i]+2, 3*b[i]+1, 3*a[i]))
    _, cuts, _, _, clock, names = interval_data(order, (1, 8, 3)*n, 0)
    mu, words, active = marked_data(cuts, clock, names)
    expected = tuple(slot for i in range(n) for slot in (3*e_inv[i]+2, 3*p[i], 3*q[i]+1))
    assert mu == expected and len(active) == 12*n
    small = regina.GroupPresentation(n)
    for i in range(n):
        row = regina.GroupExpression()
        for name, sign in ((i, 1), (b[i], 1), (b[b[i]], 1), (p[x[i]], -1), (p[i], -1)):
            row.addTermLast(name, sign)
        small.addRelation(row)
    small.simplify()
    large = presentation(3*n, words)
    assert small.abelianisation() == large.abelianisation()
    if small.countGenerators() == 0 or large.countGenerators() == 0:
        assert small.countGenerators() == large.countGenerators() == 0
    nc = prefix(mu, tuple((i-1) % (3*n) for i in range(3*n)))
    count = sum(len(cycles(row)) for row in (p, q, compose(p, compose(q, e_inv))))
    assert nc == (count == 2*n+1)
    if nc and small.countGenerators() == 0 and power(b, 3) == tuple(range(n)):
        # Every (B,X) component has genus zero.
        todo = set(range(n))
        while todo:
            orbit = {min(todo)}
            while (new := orbit | {row[i] for row in (b, x) for i in orbit}) != orbit:
                orbit = new
            todo -= orbit
            assert sum(sum(c[0] in orbit for c in cycles(row)) for row in (b, x, p)) == len(orbit)+2


if __name__ == "__main__":
    total = 0
    for degree in range(1, 5):
        for a, b in product(permutations(range(degree)), repeat=2):
            verify(a, b)
            total += 1
    print(f"{total} marked interval systems agree with the square/cube presentations.")
