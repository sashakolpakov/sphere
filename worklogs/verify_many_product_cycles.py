"""Test the power words on connected actions with multiple product cycles."""

from random import Random

from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm
from verify_relative_power_words import check, power
from verify_signed_run_compression import check as compress


def sample(h, k, s, r):
    n = len(h)
    X = power(h, s)
    Y = power(h, [1 - j for j in s])
    Z = power(k, r)
    W = power(k, [1 - j for j in r])
    B, N = mul(Z, X), mul(Y, W)
    L = mul(N, B)
    if (
        cycles(L) == 1
        or cycles(L) + cycles(N) + cycles(B) != n + 2
        or len(list(orbits(B, N))) != 1
    ):
        return (0, 0)
    g = mul(inv(X), k, X)
    assert mul(X, L, inv(X)) == mul(h, k)
    if set(s) == {3} and set(r) == {2}:
        x = mul(k, h)
        assert mul(x, N, x, inv(N), inv(x), inv(N)) == B
    balanced = check(h, k, s, r)
    compress(h, g, L, [r[X[i]] for i in range(n)], s)
    return (1, int(balanced))


def main():
    rng = Random(5131)
    trials = []
    for n in [2, 3, 4, 5, 6, 11]:
        p = perm(n, tuple(range(n)))
        for r in [1, 2, 4]:
            trials.append(sample(p, inv(p), [r + 1] * n, [r] * n))
        for _ in range(80):
            h = tuple(rng.sample(p, n))
            k = tuple(rng.sample(p, n))
            for s, r in [(3, 2), (2, 1), (4, 3)]:
                trials.append(sample(h, k, [s] * n, [r] * n))
            lengths = []
            for t in h, k:
                z = [0] * n
                for part in orbits(t):
                    a = rng.randint(1, 2 * len(part) + 1)
                    for i in part:
                        z[i] = a
                lengths.append(z)
            trials.append(sample(h, k, *lengths))
    assert sum(a for a, b in trials) > 100 and sum(b for a, b in trials) > 20
    print(
        "Several product cycles, compressed runs, extra rows and braid substitution verified."
    )


if __name__ == "__main__":
    main()
