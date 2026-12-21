"""Verify the lane permutations, the extra pin and the two rank estimates."""

from itertools import pairwise, permutations, product
from random import Random

from verify_radius_two import criteria
from verify_residue_complements import clock, cycles, inv, length, mul, prefix
from verify_signed_dual_pair import count, cycle_names
from verify_simultaneous_forest import orbits, rank


def power(p, k):
    v = tuple(range(len(p)))
    for _ in range(k):
        v = mul(p, v)
    return v


def check(seq):
    n = len(seq[0])
    k = len(seq)
    g = clock(n)
    full = seq + (mul(g, seq[0]),)
    assert sum(length(mul(b, inv(a))) for a, b in pairwise(full)) == n - 1
    assert mul(*seq[::-1]) == g and not seq[0][0]
    paths = []
    for j in range(n):
        row = []
        for p in seq:
            row.append(j)
            j = p[j]
        assert j == g[row[0]]
        paths.append(row)
    # Number slots in list order. Singleton s is immediately before list 0.
    s = n * k
    t = [i + 1 if (i + 1) % k else (i // k - 1) % n * k for i in range(s)]
    t[(2 * k - 1) % s] = s
    t = tuple(t + [0])
    sigma = tuple((i // k) * k + (i + 1) % k for i in range(s)) + (s,)
    a = [seq[(i + 1) % k][i // k] * k + (i + 1) % k for i in range(s)]
    assert a[k - 1] == 0
    a[k - 1] = s
    a = tuple(a + [0])
    assert criteria(t, sigma, a) and count(a) == 1
    tau = mul(inv(sigma), t)
    paths_read = {}
    for z in cycles(mul(tau, a)):
        (start,) = [i for i in z if i == s or i % k == k - 1]
        j = z.index(start)
        paths_read[start // k] = [i // k for i in z[j:] + z[:j]]
    assert paths_read.pop(n) == [n] + paths[0][1:]
    assert paths_read[0] == [0]
    assert all(paths_read[j] == paths[j] for j in range(1, n))
    return paths_read


def binary(seq):
    words = check(seq)
    pi, P = seq[:2]
    k = len(seq)
    n = len(pi)
    d = k - 2
    V = mul(power(P, d), pi, pi)
    U = mul(P, inv(pi))
    assert prefix(U, clock(n))
    h = n + 2 - count(P) - count(pi) - count(U)
    assert h == 1 + count(V) - count(P) - count(pi)
    f = [1 << i for i in cycle_names(V)]
    z = [f[i] ^ f[j] for i, j in enumerate(inv(P))]
    v = [f[i] ^ f[j] for i, j in zip(inv(P), inv(pi), strict=True)]
    rows = []
    for i in range(n):
        bits = 0
        for j in words[i]:
            bits ^= 1 << j
        rows.append(bits)
        t = z[i]
        j = pi[i]
        for _ in range(k - 1):
            t ^= z[j]
            j = P[j]
        assert t == v[i] ^ v[pi[i]]
    if rank(rows) == n:
        J = power(P, d)
        o = len(set(orbits(J, power(pi, 2))))
        beta = n - count(J) - count(power(pi, 2)) + o
        odd = sum(len(c) % 2 for c in cycles(pi))
        assert (
            h + odd - 2 <= count(V) - o <= beta <= min(length(J), length(power(pi, 2)))
        )
        assert h <= n - 2 * count(pi) + 2 <= length(power(pi, 2)) + 2
        return True
    return False


def main():
    rng = Random(1149)
    passed = 0
    mixed = False
    for n in range(1, 8):
        g = clock(n)
        for P in permutations(range(n)):
            for k in range(3, 8):
                pi = mul(inv(power(P, k - 1)), g)
                if pi[0] or not prefix(mul(P, inv(pi)), g):
                    continue
                passed += binary((pi,) + (P,) * (k - 1))
    # Build the intermediate increments by a tree prefix chain.
    for n, k in product(range(2, 6), range(3, 7)):
        g = clock(n)
        for _ in range(300):
            cuts = sorted(rng.choices(range(n), k=k - 1))
            pi = list(range(1, n))
            rng.shuffle(pi)
            pi = (0, *pi)
            seq = (pi,) + tuple(
                mul(clock(c + 1) + tuple(range(c + 1, n)), pi) for c in cuts
            )
            if mul(*seq[::-1]) == g:
                check(seq)
                mixed |= len(set(seq[1:])) > 1
    assert mixed and passed
    print("Verified the extra pin, general sequences and both rank bounds.")


if __name__ == "__main__":
    main()
