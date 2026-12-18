"""Compute the binary stationary-return coefficients as Laurent polynomials."""

MAIN = sorted(set(range(41)) - {0, 1, 2, 5, 6, 7, 21, 28})


def term(name, degree):
    return frozenset({(name, degree)})


def shift(poly, degree):
    return frozenset((name, d+degree) for name, d in poly)


def main_step(residue, degree):
    slot = MAIN.index(residue) + 17
    return MAIN[slot % 33], degree-3+6*(slot//33)


def increment(residue, degree):
    return {40: term('a', degree+6), 4: term('b', degree),
            20: term('c', degree), 27: term('c', degree)}.get(residue, frozenset())


def main_weights():
    weights = {}
    residue, degree = 3, 0
    total = term('H', 0)
    for _ in MAIN:
        weights[residue] = shift(total, -degree)
        total ^= increment(residue, degree)
        residue, degree = main_step(residue, degree)
    assert (residue, degree) == (3, 3)
    return weights, total ^ term('H', degree)


def back_clock(residue, degree):
    return (residue-14) % 41, degree+2+6*((residue-14)//41)


def trace(weights, residue, degree, stop):
    total = frozenset()
    while True:
        if residue in (21, 28):
            total ^= term('v', degree)
            if residue == 28:
                total ^= term('c', degree)
            residue = 49-residue
        else:
            total ^= shift(weights[residue], degree)
            residue, degree = main_step(residue, degree)
        residue, degree = back_clock(residue, degree)
        if residue in stop:
            return total, degree


if __name__ == '__main__':
    main, consistency = main_weights()
    six, shift6 = trace(main, 3, 0, {3})
    long, shift21 = trace(main, 4, 0, {4})
    assert shift6 == shift21 == 0
    assert consistency == {('H', 0), ('H', 3), ('a', 3), ('b', 0), ('c', -3), ('c', 0)}
    assert six == {('H', -3), ('H', 0), ('b', -3), ('c', -6), ('c', -4)}
    assert long == {('H', -2), ('H', -1), ('a', 0), ('b', -2), ('b', -1),
                    ('c', -5), ('v', -3)}
    for s in range(3):
        residue, degree = back_clock(5+s, 0)
        corridor, end = trace(main, residue, degree, {0, 1, 2})
        assert end == 1
        assert corridor == {('H', -1), ('b', -1), ('c', -4)}
    print('Verified the three stationary equations and the moving triple carry.')
