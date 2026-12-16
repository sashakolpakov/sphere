"""Read the doubled native rows, mixed words and sphere predicates directly."""

from itertools import permutations

from verify_complementary_matching_forests import inverse, number, orbit_labels, product
from verify_perfect_arc_matching_transfer import native_table, pair_group


def lift(sigma, p, b, phases):
    size = len(p)
    sigma_up, p_up, b_up = [], [], []
    for phase in range(phases):
        forward = (phase + 1) % phases
        backward = (phase - 1) % phases
        for i in range(size):
            sigma_up.append(forward * size + (sigma[i] if forward == 0 else i))
            p_up.append(backward * size + (p[i] if phase == 0 else i))
            b_up.append(backward * size + (b[i] if phase == 0 else i))
    return tuple(sigma_up), tuple(p_up), tuple(b_up)


def matchings(darts):
    if not darts:
        yield ()
        return
    start = darts[0]
    for k in range(1, len(darts)):
        for rest in matchings(darts[1:k] + darts[k + 1:]):
            yield ((start, darts[k]),) + rest


def mixed_factors(start, omega, blue, site):
    i = start
    factors = []
    while True:
        if site[i] != site[blue[i]]:
            factors.append((site[i], site[blue[i]]))
        i = omega[i]
        if i == start:
            return factors


def check(sigma, p, b, phases):
    size = len(p)
    rho = product(p, sigma)
    omega = product(rho, b)
    s_up, p_up, b_up = lift(sigma, p, b, phases)
    rho_up = product(p_up, s_up)
    o_up = product(rho_up, b_up)
    for w_up in (p_up, b_up):
        assert number(s_up, w_up) == 1
        assert number(s_up) + number(w_up) + number(product(s_up, w_up)) == len(s_up) + 2
    for i in range(size):
        assert b_up[i] % size == b[i]
    old_sites, up_sites = orbit_labels(sigma), orbit_labels(s_up)
    assert up_sites == old_sites * phases
    assert number(o_up) == number(omega)
    for i in range(size):
        j = i
        for _ in range(phases):
            j = o_up[j]
        assert j == omega[i]
        assert mixed_factors(i, o_up, b_up, up_sites) == mixed_factors(i, omega, b, old_sites)
        assert all(rho_up[h * size + i] == h * size + (rho[i] if h == phases - 1 else i)
                   for h in range(phases))
    return s_up, rho_up, b_up


def exhaustive(size):
    darts = tuple(range(size))
    perms = list(permutations(darts))
    total = 0
    for sigma in perms:
        for p in perms:
            rho = product(p, sigma)
            if number(sigma, p) != 1 or number(sigma) + number(p) + number(rho) != size + 2:
                continue
            seen = set()
            for pairs in matchings(darts):
                j = list(darts)
                for a, b in pairs:
                    j[a], j[b] = b, a
                blue = product(inverse(rho), j)
                if number(sigma, blue) != 1:
                    continue
                if number(sigma) + number(blue) + number(product(sigma, blue)) != size + 2:
                    continue
                for d in (2, 3):
                    _, _, last = check(sigma, p, blue, d)
                    assert (d, last) not in seen
                    seen.add((d, last))
                total += 1
    return total


def recognize(p, rho, expected):
    size = len(p)
    sigma = product(inverse(p), rho)
    j = tuple(i ^ 1 for i in range(size))
    blue = product(inverse(rho), j)
    s_up, rho_up, b_up = check(sigma, p, blue, 2)
    before = native_table(sigma, rho, blue)
    after = native_table(s_up, rho_up, b_up)
    assert after.size() == 4 * size
    assert before.isValid() and after.isValid()
    group = pair_group(p, rho, j)
    assert after.group().abelianisation() == before.group().abelianisation() == group.abelianisation()
    before.simplify()
    after.simplify()
    assert before.isSphere() == after.isSphere() == expected


if __name__ == '__main__':
    print('Named matching inputs in degrees 2 and 4:', [exhaustive(n) for n in (2, 4)])
    recognize((2, 4, 0, 5, 1, 3), (2, 4, 5, 1, 3, 0), True)
    recognize((0, 2, 3, 1), (3, 1, 0, 2), False)
    print('Native recognition agrees on sphere and infinite-cyclic fixtures.')
