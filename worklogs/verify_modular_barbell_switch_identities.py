"""Check the two genus certificates on explicit permutations and height matrices."""

from verify_four_comparisons_for_paired_doublets import compose, components, cycles, inverse
from verify_full_symmetric_barbell_fibres import power


def fixed(p):
    return sum(i == j for i, j in enumerate(p))


def binary_betti(t, z):
    pivots = {}
    for i in range(len(t)):
        row = (1 << i) ^ (1 << t[i]) ^ (1 << z[i])
        while row:
            j = row.bit_length() - 1
            if j not in pivots:
                pivots[j] = row
                break
            row ^= pivots[j]
    return len(t) - len(pivots)


def reflection(y, shift):
    d = len(y)
    x = [(i+1) % d for i in range(d)]
    z = [(shift-i) % d for i in range(d)]
    t = compose(inverse(x), y)
    assert compose(inverse(t), compose(y, t)) == z
    a = compose(y, z)
    u = compose(x, a)
    central = power(a, 3)
    assert central == power(u, 2)
    q = len(cycles(central))
    shift_central = central[0]
    assert central == [(shift_central + i) % d for i in range(d)]
    for p in (x, y, z, t, a, u):
        assert all(p[i] % q == p[i % q] % q for i in range(d))
    beta = binary_betti(t, z)
    x, y, z, t, a, u = ([p[i] % q for i in range(q)] for p in (x, y, z, t, a, u))
    assert compose(inverse(t), compose(y, t)) == z
    assert compose(z, compose(u, a)) == t
    assert power(u, 2) == power(a, 3) == list(range(q))
    v = compose(a, compose(u, inverse(a)))
    zx = compose(z, x)
    assert compose(y, v) == compose(v, y) == zx
    small = len(set(components(y, v))) - len(set(components(y, a)))
    numerator = q + 1 - len(cycles(a)) - len(cycles(u))
    assert numerator >= 0 and numerator % 2 == 0
    g = numerator // 2
    assert 4*small == 4*g - 2 + 2*fixed(u) + fixed(zx) - fixed(z)
    quotient_beta = binary_betti(t, z)
    assert beta >= quotient_beta >= small
    return q, g, beta


def cubical_transition(t, z):
    d = len(t)
    assert power(t, 3) == list(range(d))
    p = compose(t, z)
    x = compose(p, t)
    y = compose(x, t)
    assert len(cycles(x)) == 1
    assert compose(inverse(t), compose(y, t)) == z
    assert compose(x, z) == power(p, 2)
    g_page = (d + 1 - len(cycles(z)) - len(cycles(compose(x, z)))) // 2
    genus = (d + 2 - len(cycles(p)) - len(cycles(z)) - len(cycles(t))) // 2
    odd = sum(len(cycle) % 2 for cycle in cycles(p))
    assert len(cycles(p)) - len(cycles(t)) == 2*genus + odd - 1 - 2*g_page
    beta = binary_betti(t, z)
    assert beta >= len(cycles(p)) - len(cycles(t))
    return g_page, genus, beta


def main():
    examples = [(0, [5, 2, 1, 8, 4, 0, 7, 6, 3]),
                (0, [5, 7, 6, 8, 4, 0, 2, 1, 3]),
                (1, [4, 6, 7, 5, 0, 3, 1, 2]),
                (0, [0, 5, 3, 2, 8, 1, 7, 6, 4, 9]),
                (1, [3, 2, 1, 0, 11, 10, 9, 8, 7, 6, 5, 4])]
    for shift, y in examples:
        q, genus, beta = reflection(y, shift)
        print(f'reflection d={len(y)} q={q} genus={genus} binary Betti={beta}')
    rotations = [[0, 2, 3, 1, 5, 6, 4], [1, 2, 0, 4, 5, 3]]
    for t in rotations:
        # Choose a numerical full cycle, then recover the required Z from T.
        d = len(t)
        x = [(i+1) % d for i in range(d)]
        z = compose(inverse(t), compose(x, inverse(t)))
        page, genus, beta = cubical_transition(t, z)
        print(f'cubic transition d={d} page genus={page} comparison genus={genus} binary Betti={beta}')


if __name__ == '__main__':
    main()
