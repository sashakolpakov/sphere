"""Check the two different sphere registrations over a fixed marked first return."""

from itertools import product

from verify_interval_exchange_marked_orbits import marked_data, native, prefix
from verify_two_interval_orders_in_the_wheel import interval_data
from verify_wheel_registration_counts import compose, inverse


V = (0, 7, 6, 3, 4, 5, 2, 1, 8)
Q = ((3, 4, 5, 2, 8, 6, 1, 0, 7), (1, 6, 5, 2, 3, 7, 8, 0, 4))
PIVOTS = (
    ((0, 3), (3, 2), (4, 8), (5, 6), (6, 1), (8, 7), (1, 4), (2, 5), (7, 0)),
    ((0, 1), (3, 2), (4, 3), (5, 7), (7, 0), (8, 4), (1, 6), (2, 5), (6, 8)),
)


def direct_sum(rows):
    return tuple(9*j+x for j, row in enumerate(rows) for x in row)


def check(options):
    blocks, n = len(options), 9*len(options)
    v = direct_sum([V] * blocks)
    q = direct_sum([Q[t] for t in options])
    local = direct_sum([tuple((i+1) % 9 for i in range(9))] * blocks)
    global_cycle = tuple((i+1) % n for i in range(n))
    d = compose(inverse(v), local)
    u = compose(d, inverse(global_cycle))
    p = compose(inverse(q), u)
    assert compose(q, compose(v, inverse(compose(q, q)))) == d
    order = tuple(label for i in range(n) for label in (2*p[i], 2*q[i]+1))
    widths = (2, 3) * n
    _, targets, _, target_lengths, clock, names = interval_data(order, widths, 1)
    mu, words, active = marked_data(targets, clock, names)
    expected = tuple(mark for i in range(n) for mark in (2*u[i]+1, 2*v[i]))
    assert mu == expected and len(active) == 5*n
    assert prefix(mu, tuple((i-1) % (2*n) for i in range(2*n)))
    for i in range(n):
        right = global_cycle[q[q[i]]]
        assert words[2*i] == [2*i, 2*p[i]+1]
        assert words[2*i+1] == [2*i+1, 2*q[i]+1, 2*right]
        assert p[right] == v[i]
    dead = set()
    for j, t in enumerate(options):
        for row, gen in PIVOTS[t]:
            i, killed = 9*j+row, 9*j+gen
            word = [x for x in (i+1, q[i]+1, -v[i]-1) if abs(x)-1 not in dead]
            if len(word) == 3:
                if word[-1] == -word[0]:
                    word = word[1:-1]
                elif word[1] == -word[2]:
                    word = word[:1]
            assert len(word) == 1 and abs(word[0])-1 == killed
            dead.add(killed)
    assert len(dead) == n
    if blocks == 1:
        assert native(targets, target_lengths, clock, mu).countGenerators() == 0
    return mu, order


def main():
    for sign in (-1, 1):
        for offset in range(9):
            z = tuple((sign*i+offset) % 9 for i in range(9))
            if compose(z, compose(V, inverse(z))) == V:
                assert compose(z, compose(Q[0], inverse(z))) not in (Q[1], inverse(Q[1]))
    for blocks in range(1, 7):
        outputs = [check(t) for t in product(range(2), repeat=blocks)]
        assert len({mu for mu, order in outputs}) == 1
        assert len({order for mu, order in outputs}) == 2**blocks
    print("Two native wheel normal-generation tests; all 126 products on one to six blocks passed.")


if __name__ == "__main__":
    main()
