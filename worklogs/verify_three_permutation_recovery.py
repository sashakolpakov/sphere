"""Verify the arbitrary-order comparison and recover the conjugator."""

from collections import Counter
from itertools import permutations

from verify_binary_four_return_rank import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o
from verify_two_prefixes_one_cubic_pin import check, prefix


def recover(T, P, R, L):
    A = mul(inv(T), P)
    M = mul(inv(T), L)
    ans = []
    for seed in range(len(P)):
        d = {0: seed}
        sites = [0]
        for x in sites:
            for s, t in ((A, L), (M, R)):
                if s[x] not in d:
                    d[s[x]] = t[d[x]]
                    sites.append(s[x])
        assert len(d) == len(P)
        u = tuple(map(d.get, range(len(P))))
        if len(set(u)) == len(P) and mul(u, A) == mul(L, u) and mul(u, M) == mul(R, u):
            ans.append(u)
    return ans


def main():
    stats = Counter()
    for k in range(1, 7):
        I = tuple(range(k))
        T = cyc(k, I)
        rev = inv(T)
        opts = {p for p in permutations(I) if prefix(p, T)}
        for tail in permutations(I[1:]):
            u = (0,) + tail
            v = inv(u)
            w = mul(u, rev)
            cubic = mul(u, u, u) == mul(w, w, w) == I
            for P in opts:
                A = mul(rev, P)
                L = mul(u, A, v)
                M = mul(rev, L)
                R = mul(u, M, v)
                if R not in opts:
                    continue
                p, r = k - c(P), k - c(R)
                assert r >= p and (r - p) % 2 == 0
                assert (L in opts) == (r == p)
                check(u, T, P, 0, stats, cubic=cubic)
                rows = [
                    (1 << i) ^ (1 << A[i]) ^ (1 << u[i]) ^ (1 << M[u[i]]) for i in I[1:]
                ]
                if rank(rows) != k - 1:
                    continue
                assert o(A, M) == o(L, R) == 1
                if cubic:
                    assert p + r == k - 1 and k + 1 - c(u) - c(w) <= p
                    stats["cubic"] += 1
                assert u in recover(T, P, R, L)
                stats["equal" if p == r else "unequal"] += 1
    print(stats)


if __name__ == "__main__":
    main()
