"""Free-word elimination across three residue classes of the quartic register."""

from itertools import permutations
from random import Random

from verify_odd_path_universal import normalize
from verify_quartic_rail_equation import inv, matching, pairs
from verify_schreier_fibre_forests import ct


def mul(*ps):
    u = list(range(len(ps[0])))
    for p in reversed(ps):
        u = [p[i] for i in u]
    return u


def cube(x):
    return mul(x, x, x)


def expanded(x, a, b, d=3):
    m = len(x)
    s = list(range(1, m)) + [0]
    exp = -3 if d % 4 == 3 else 1
    y = inv(cube(x)) if exp == -3 else x
    assert mul(y, b, x, x, a, y) == s
    g = d * m
    u = [0] * g
    A = list(range(g))
    B = A.copy()
    r = pow(4, -1, d)
    shifts = {}
    for j in range(-3, d - 3):
        pos = (j * r) % d
        power3 = (j + 3) % 4 == (2 if exp == -3 else 3)
        shifts[pos] = -3 if power3 else 1
        z = inv(cube(x)) if power3 else x
        for i in range(m):
            u[d * i + pos] = d * z[i] + (pos + r) % d
            if j == -3:
                A[d * i + pos] = d * a[i] + pos
            if j == -1:
                B[d * i + pos] = d * b[i] + pos
    p = inv(u)
    R = list(range(1, g)) + [0]
    assert mul(p, R, p, inv(A), p, p) == B
    w = x if exp == -3 else inv(x)
    assert (ct(mul(R, p, p)) == 1) == (ct(mul(s, w, w)) == 1)
    assert p[0] == d * inv(y)[0] + (-r) % d
    assert exposed(B, p[0]) == exposed(b, inv(y)[0])

    def power(i, k):
        word = []
        for _ in range(abs(k)):
            if k > 0:
                word.append(i + 1)
                i = x[i]
            else:
                i = inv(x)[i]
                word.append(-i - 1)
        return i, word

    short = []
    for i in range(m):
        j, w = power(i, exp)
        j, v = power(a[j], 2)
        j, h = power(b[j], exp)
        assert j == s[i]
        short.append(normalize(tuple(w + v + (h if j else []))))

    lifts = []
    for i in range(g):
        j = p[i]
        end, word = power(j // d, shifts[j % d])
        assert end == i // d
        lifts.append([-letter for letter in reversed(word)])
    old = []
    ia = inv(A)
    for i in range(g):
        j = u[B[i]]
        row = lifts[i] + lifts[p[i]] + lifts[ia[p[p[i]]]] + (lifts[j] if j else [])
        old.append(normalize(tuple(row)))
    assert sorted(old) == sorted(short + [()] * (g - m))


def exposed(b, t):
    return inv(b)[t] <= t and not any(i < 2 * t + 1 < j for i, j in pairs(matching(b)))


if __name__ == "__main__":
    count = 0
    for m in range(1, 6):
        s = list(range(1, m)) + [0]
        for x in permutations(range(m)):
            for a in permutations(range(m)):
                b = mul(cube(x), s, cube(x), inv(a), inv(x), inv(x))
                expanded(x, a, b)
                count += 1
    print(count, "three-residue free-word and numerical identities")

    rng = Random(316715)
    for d in range(5, 32, 2):
        for _ in range(18):
            m = rng.randrange(2, 13)
            s = list(range(1, m)) + [0]
            x = rng.sample(range(m), m)
            a = rng.sample(range(m), m)
            yi = cube(x) if d % 4 == 3 else inv(x)
            b = mul(yi, s, yi, inv(a), inv(x), inv(x))
            expanded(x, a, b, d)
    print("Also checked both congruences through 31 blocks")
