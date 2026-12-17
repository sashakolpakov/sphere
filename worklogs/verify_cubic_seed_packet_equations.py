"""Check packet gauges and word eliminations for the two guard-free cubic seeds."""

from itertools import permutations, product

from verify_four_comparisons_for_paired_doublets import compose, components, cycles, inverse


def multiply(*perms):
    value = list(range(len(perms[0])))
    for perm in reversed(perms):
        value = compose(perm, value)
    return value


def arrow_table(role_action, arrows):
    width = len(arrows[0])
    return [width * role_action[r] + image for r, arrow in enumerate(arrows) for image in arrow]


def face_returns(x, y):
    t = multiply(inverse(x), y)
    z = multiply(inverse(t), y, t)
    return z, multiply(z, x)


def check_quaternion(t):
    degree = len(t[0])
    identity = list(range(degree))
    w = [multiply(t[r], inverse(t[(r + 1) % 3]), inverse(t[r - 1])) for r in range(3)]
    x = arrow_table([1, 2, 0], w)
    old_z = arrow_table([2, 0, 1], [identity] * 3)
    transport = arrow_table([1, 2, 0], t)
    y = multiply(x, transport)
    z, zx = face_returns(x, y)
    assert z == old_z and multiply(y, y, y) == list(range(3 * degree))
    full = len(cycles(x)) == 1
    planar = degree + len(cycles(zx)) == 3 * degree + 1
    assert full == (len(cycles(multiply(w[2], w[1], w[0]))) == 1)
    assert planar == (sum(degree - len(cycles(u)) for u in w) == degree - 1)
    a, b, _ = t
    if full and planar and multiply(a, a) == identity:
        p = multiply(a, inverse(b))
        k = multiply(p, inverse(w[2]))
        ell = multiply(p, w[1])
        assert multiply(p, p) == multiply(w[0], w[2])
        assert multiply(a, k, a) == ell
        assert len(cycles(p)) + len(cycles(w[1])) + len(cycles(ell)) == degree + 2
        assert len(set(components(k, ell))) <= 2
    return full and planar


def check_tetrahedral(a, big_d):
    degree = len(a)
    identity = list(range(degree))
    ai = inverse(a)
    di = inverse(big_d)
    c = multiply(a, a, big_d)
    ci = inverse(c)
    arrows = [identity, identity, a, multiply(a, ci, ai), c, ai, multiply(c, ai), ai, multiply(a, a)]
    old_y = [7, 6, 8, 1, 2, 0, 3, 5, 4]
    x = arrow_table(list(range(1, 9)) + [0], arrows)
    y = arrow_table(old_y, [identity] * 9)
    z, zx = face_returns(x, y)
    old_z, old_zx = face_returns(list(range(1, 9)) + [0], old_y)
    paths = [identity]
    for arrow in arrows:
        paths.append(multiply(arrow, paths[-1]))
    first_return = paths[-1]
    r = multiply(a, a, a, big_d, big_d, big_d)
    k = multiply(di, di, ci, ci, a, a, a, big_d, big_d)
    change = multiply(a, ci)
    p = multiply(inverse(change), r, change)
    assert multiply(change, first_return, inverse(change)) == multiply(r, k)
    for role, target in enumerate(old_z):
        lifted = [z[degree * role + i] % degree for i in range(degree)]
        gauged = multiply(inverse(paths[target]), lifted, paths[role])
        assert gauged == {0: inverse(p), 8: p}.get(role, identity)
    counts = {cycle[0]: 0 for cycle in cycles(old_zx)}
    for orbit in cycles(zx):
        counts[orbit[0] // degree] += 1
    assert counts == {0: degree, 1: degree, 2: degree, 4: len(cycles(r)),
                      5: degree, 6: degree, 8: len(cycles(k))}
    if multiply(a, a, a) == identity:
        yy = multiply(di, di, ci, big_d, big_d)
        assert r == multiply(big_d, big_d, big_d) and k == multiply(yy, yy)
        assert multiply(big_d, yy, big_d, yy, big_d, yy) == identity


if __name__ == '__main__':
    for degree in range(1, 5):
        inventory = [list(v) for v in permutations(range(degree))]
        passing = sum(check_quaternion(ts) for ts in product(inventory, repeat=3))
        for a, d in product(inventory, repeat=2):
            check_tetrahedral(a, d)
        print(f'packet degree {degree}, {passing} transitive planar quaternion lifts, '
              f'{len(inventory) ** 2} two-face word tests')
