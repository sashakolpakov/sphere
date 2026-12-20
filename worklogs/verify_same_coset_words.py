"""Verify the positive equations by literal noncommutative substitutions."""

from random import Random

from verify_positive_three_letter_return import inv, mul, orbits
from verify_relative_power_words import path, power


def check(h, t, a, b):
    n = len(h)
    H = power(h, a)
    T = power(t, b)
    U = mul(inv(t), h)
    V = mul(H, inv(T))
    P = mul(inv(t), inv(T), H, h)
    Q = mul(inv(T), H)
    assert mul(T, P, inv(T)) == mul(U, V)
    assert mul(T, Q, inv(T)) == V
    assert mul(inv(t), Q, h) == P
    u = mul(H, h)
    z = mul(T, t)
    for i in range(n):
        assert u[i] == z[P[i]]
        j, w = path(h, i, a[i])
        k, v = path(t, Q[i], b[Q[i]])
        assert j == k == H[i]
        left = [u[x - 1] for x in w]
        right = [z[x - 1] for x in v]
        assert left == [path(h, j, r + 1)[0] for r in range(a[j])]
        assert right == [path(t, j, r + 1)[0] for r in range(b[j])]
        if set(a) == {2} and set(b) == {1}:
            Z = inv(U)
            assert mul(h, h) == mul(V, h, Z)
            assert left == [h[i0] for i0 in [j, h[j]]]
            assert right == [h[Z[j]]]


def main():
    rng = Random(98653)
    for n in (1, 2, 3, 5, 8, 11, 17):
        for _ in range(25):
            h, t = (tuple(rng.sample(range(n), n)) for _ in range(2))
            check(h, t, [2] * n, [1] * n)
            lengths = []
            for p in (h, t):
                z = [0] * n
                for c in orbits(p):
                    r = rng.randrange(3 * len(c) + 1)
                    for i in c:
                        z[i] = r
                lengths.append(z)
            check(h, t, *lengths)
    print("Checked both labelled substitutions, cycle powers and universal square.")


if __name__ == "__main__":
    main()
