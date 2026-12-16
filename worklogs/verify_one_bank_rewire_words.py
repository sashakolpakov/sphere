"""Evaluate two nonabelian edge assignments on one directly rewired action."""

from verify_clock_cycle_substitution import inverse
from verify_two_matching_return_relations import batch

ID = (0, 1, 2)
A = (1, 0, 2)
B = (0, 2, 1)


def mul(p, q):
    return tuple(p[j] for j in q)


def inv(p):
    return tuple(inverse(p))


def oriented_rows(targets, weights):
    back = inverse(targets)
    return targets, weights, back, [inv(weights[i]) for i in back]


def identity_returns(action, word):
    degree = len(action[0][0])
    for root in range(degree):
        site, value = root, ID
        while True:
            for letter in word:
                row = action[abs(letter) - 1]
                next_sites, step_values = row[:2] if letter > 0 else row[2:]
                value, site = mul(value, step_values[site]), next_sites[site]
            if site == root:
                break
        if value != ID:
            return False
    return True


def check(potentials, expect_pass):
    f = [1, 2, 0, 4, 5, 3]
    b = len(f)
    n = 2 * b
    pi = [(k + 1) % n for k in range(n)]
    tau = [0] * n
    for i, j in enumerate(f):
        tau[2 * i], tau[2 * j + 1] = 2 * j + 1, (2 * i + 2) % n

    def cross(order):
        return [n + i for i in inverse(order)] + list(order)

    previous = [(i - 1) % b for i in range(b)]
    x, y, z = batch(tuple(map(cross, (pi, range(n), tau))),
                    list(range(0, n, 2)), previous, previous)
    u = list(range(n))
    u[1], u[7] = u[7], u[1]  # A nonconsecutive pair of b-sites.
    weights = [ID] * len(y)
    for i, h in enumerate(potentials):
        weights[2 * i] = inv(potentials[i - 1])
        weights[2 * n + i] = h
    for k, dest in enumerate(u):
        y[n + k] = dest
        source_h, target_h = potentials[k // 2], potentials[dest // 2]
        forward = (mul(inv(potentials[dest // 2 - 1]), target_h)
                   if dest % 2 == 0 else ID)
        weights[n + k] = mul(mul(inv(source_h), target_h), inv(forward))

    action = (oriented_rows(x, [ID] * len(x)), oriented_rows(y, weights),
              oriented_rows(z, [ID] * len(z)))
    words = [(1,), (2,), (3,), (1, -2), (1, -3), (2, -3)]
    assert all(identity_returns(action, word) for word in words) == expect_pass

    g = [mul(h, inv(potentials[inverse(f)[i]]))
         for i, h in enumerate(potentials)]
    assert mul(mul(g[0], g[2]), g[1]) == ID
    assert mul(mul(g[0], g[1]), g[2]) != ID
    assert (g[0] == g[3]) == expect_pass


if __name__ == '__main__':
    check([A, B, ID, A, B, ID], True)
    check([A, B, ID, B, B, ID], False)
    print('Inverse cycle order and the two-site block comparison verified in S3.')
