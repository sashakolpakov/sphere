"""Check the fixed return action from the actual six-site periodic Schreier table."""

from itertools import product

from verify_interval_exchange_marked_orbits import marked_data, matching_rows, prefix, presentation
from verify_permutation_cycle_splits import native_table
from verify_wheel_registration_counts import compose, cycles, inverse


LOCAL_U = (0, 1, 2, 3, 5, 4, 7, 6)
LOCAL_V = (2, 3, 5, 6, 7, 0, 1, 4)
LOCAL_B = ((1, 4, 5, 6, 7, 0, 2, 3), (7, 0, 5, 6, 2, 3, 1, 4))


def numerical_list(row, circular_order):
    return tuple(circular_order.index(row[i]) for i in circular_order)


def check(choices):
    n = 8 * len(choices)
    local_order, = cycles(compose(LOCAL_V, LOCAL_U))
    u = numerical_list(LOCAL_U, local_order)
    v = numerical_list(LOCAL_V, local_order)
    b = [8*j + i for j, choice in enumerate(choices)
         for i in numerical_list(LOCAL_B[choice], local_order)]
    u = tuple(8*(i//8) + u[i % 8] for i in range(n))
    v = tuple(8*(i//8) + v[i % 8] for i in range(n))
    p = compose(inverse(b), u)
    assert compose(p, compose(b, b)) == v
    d = tuple((i - 1) % n for i in range(n))

    types = (0, 1, 1, 1, 2, 2)
    clock, names, targets, target_lengths = [], [], [], []
    for i in range(n):
        names.extend(3*i + label for label in types)
        targets.extend(6*i + j for j in (0, 2, 5))
        target_lengths.extend((2, 3, 1))
        clock.extend((6*d[i]+5, 6*b[i]+2, 6*b[i]+3, 6*b[i]+4, 6*p[i], 6*p[i]+1))
    mu, words, active = marked_data(targets, clock, names)
    assert len(active) == 6*n
    expected = [j for i in range(n) for j in (3*d[i]+2, 3*v[i], 3*u[i]+1)]
    assert tuple(expected) == mu
    assert prefix(mu, tuple((i - 1) % (3*n) for i in range(3*n)))
    assert presentation(3*n, words).countGenerators() == 0

    if len(choices) == 1:
        a, fourth, c = matching_rows(targets, target_lengths, clock, mu)
        x = inverse(c)
        table = native_table(x, compose(a, x), compose(c, fourth))
        assert table.size() == 24*n and table.group().countGenerators() == 0
        assert table.isSphere()
    if len(set(choices)) > 1:
        for divisor in range(2, n):
            if n % divisor == 0:
                assert any(any(row[i] % divisor != row[i % divisor] % divisor
                               for i in range(n)) for row in (b, p, d)), divisor
    return mu


if __name__ == '__main__':
    for s in (1, 2, 3, 5):
        returns = {check(choices) for choices in product((0, 1), repeat=s)}
        assert len(returns) == 1
    print('46 named actions checked, including both native 192-tetrahedron spheres.')
