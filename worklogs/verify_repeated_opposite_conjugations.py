"""Check the three wraps and the marked copy in opposite-conjugation lifts."""

from itertools import permutations, product
from random import Random

from verify_opposite_quartic_conjugations import chain, clock, inv, reduced


def same_cycle(a, i, j):
    cur = i
    while True:
        if cur == j:
            return True
        cur = a[cur]
        if cur == i:
            return False


def check(p, u, x):
    d, m = len(p), len(x[0])
    t, fine_t = clock(d), clock(d * m)
    h = inv(p)
    dest = chain(h, u, p)
    b = chain(t, inv(dest))
    v = chain(h, b, p)
    h_pos, k_pos = chain(t, u), chain(t, v)
    def repeat(a):
        return [d * (i // d) + a[i % d] for i in range(m * d)]

    u_big = chain(inv(fine_t), repeat(h_pos))
    v_big = chain(inv(fine_t), repeat(k_pos))
    p_big = [d * x[i % d][i // d] + p[i % d] for i in range(d * m)]
    p_inv = inv(p_big)
    b_big = chain(p_big, v_big, p_inv)
    rhs = chain(b_big, p_inv, u_big, p_big)
    equal = rhs == fine_t
    prev, last = chain(b, h), chain(t, h)
    reverse_x = [inv(a) for a in x]

    def arrow(site, sign, i):
        if sign == 1:
            return x[site][i], site + d * i + 1
        h_sheet = reverse_x[site][i]
        return h_sheet, -(site + d * h_sheet + 1)

    all_loops = True
    for i in range(d):
        alpha, beta, gamma = p[i] == 0, prev[i] == 0, i == d - 1
        for index in range(m):
            j, w0 = arrow(i, 1, index)
            j, w1 = arrow(b[i], -1, (j - alpha) % m)
            j, w2 = arrow(prev[i], -1, j)
            j, w3 = arrow(last[i], 1, (j - beta) % m)
            j = (j - gamma) % m
            fine = d * index + i
            assert d * j + i == inv(fine_t)[rhs[fine]]
            all_loops &= index == j
            if equal:
                b_slot = b_big[fine]
                expected = [
                    fine + 1, -(b_slot + 1),
                    -(p_inv[b_slot] + 1), p_inv[fine_t[fine]] + 1,
                ]
                assert reduced((w0, w1, w2, w3)) == reduced(expected)
    assert equal == all_loops
    base_exposed = same_cycle(chain(v, t), 0, p[-1])
    fibre_mark = (x[-1][-1] - (p[-1] == 0)) % m == m - 1
    assert same_cycle(chain(v_big, fine_t), 0, p_big[-1]) == (base_exposed and fibre_mark)
    if equal and fibre_mark:
        fine_root = m * d - 1
        assert p_big[fine_root] // d == (m - 1 + (p[-1] == 0)) % m
        return True
    return False


if __name__ == "__main__":
    hits = []
    for m in (2, 3):
        for p, u in product(permutations(range(2)), repeat=2):
            for x in product(permutations(range(m)), repeat=2):
                if check(p, u, x):
                    hits.append((p, u, x))
    for m in (7, 13, 19, 31):
        # Noncommuting numerical examples: cubics on one base site.
        coeff = next(a for a in range(2, m) if (a * a + a + 1) % m == 0)
        affine = [(coeff * (j + 1)) % m for j in range(m)]
        assert check([0], [0], [affine])
    assert hits
    rng = Random(2026121845)
    for _ in range(50):
        d, m = rng.randrange(2, 12), rng.randrange(2, 13)
        p = rng.sample(range(d), d)
        u = rng.sample(range(d), d)
        x = [rng.sample(range(m), m) for _ in range(d)]
        check(p, u, x)
    print("Verified the copy transports, their ordered labels, exposure and the cubic affine condition.")
