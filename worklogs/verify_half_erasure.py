"""Compare site minors to signed and binary counts of erasures."""

from itertools import product

from verify_leaf_decode import first_return
from verify_residue_complements import clock, cycles
from verify_signed_dual_pair import (
    components,
    cycle_names,
    inv,
    mul,
    pairing_family,
    signed_words,
)
from verify_three_forests import det
from verify_universal_signed_matching import encode


def check(K, N, D, stats):
    m = len(K)
    r = m // 2
    Q = mul(D, N, inv(D))
    orbs = list(components(K, N, Q))
    stats.add(len(orbs))
    reps = [i for i, j in signed_words(N)]

    for t in [K, inv(K), tuple(range(m))]:
        for mask in range(1 << r):
            w = list(range(m))
            for j, i in enumerate(reps):
                if mask >> j & 1:
                    w[i], w[N[i]] = N[i], i
            fresh = mul(t, D, tuple(w))
            assert len(cycles(fresh)) <= r + 1
            assert mul(fresh, N, inv(fresh)) == mul(t, Q, inv(t))

    def e(i):
        return [(1 if i == j else -1 if N[i] == j else 0) for j in reps]

    W = [[x - y for x, y in zip(e(i), e(j), strict=True)] for i, j in enumerate(inv(D))]
    for root in (min, max):
        marked = {root(z) for z in orbs}
        parts = [p for p in cycles(K) if marked.isdisjoint(p)]
        assert len(parts) == r
        M = [[sum(W[i][u] for i in p) for u in range(r)] for p in parts]
        assert abs(det(M)) == 2
        for omit in range(-1, r):
            # Omit a column by transposing. Test one row deletion.
            rx = [i for i in range(r) if i != omit]
            target = det([M[i][: len(rx)] for i in rx])
            if omit >= 0 and target % 2 == 0:
                continue
            total = hits = 0
            for X in product(*(parts[i] for i in rx)):
                delta = det([W[i][: len(rx)] for i in X])
                total += delta
                I = set(range(m)) - set(X)
                if any(I.isdisjoint(v) for v in cycles(D)):
                    assert delta == 0
                    continue
                J = first_return(D, I)
                J = tuple(J.get(i, i) for i in range(m))
                C = mul(inv(J), D)
                B = mul(inv(J), Q, J)
                assert mul(C, N, inv(C)) == B
                v = cycle_names(C)
                cols = [
                    [int(v[i] == s) + int(v[N[i]] == s) for s in sorted(set(v))]
                    for i in reps
                ]
                conn = len(list(components(C, N))) == 1
                if omit < 0:
                    assert abs(delta) == abs(det(cols))
                    good = conn and abs(det(cols)) == 2
                    assert good == (delta % 4 == 2)
                else:
                    good = conn
                    assert good == bool(delta % 2)
                if good:
                    assert len(list(components(N, B))) == 1
                    hits += 1
            assert total == target and hits % 2


def main():
    stats = set()
    for r in range(1, 5):
        m = 2 * r
        a = clock(m)
        b = tuple(i if i in (0, m - 1) else i + 1 if i % 2 else i - 1 for i in range(m))
        c = tuple(i ^ 1 for i in range(m))
        for f, d, n in (
            pairing_family(r),
            encode(a, b, c),
            encode(b, a, c),
            encode(a, a, c),
        ):
            for k in (mul(f, inv(d)), mul(n, f, n, inv(d))):
                check(k, n, d, stats)
    assert 1 in stats and max(stats) > 1
    print("Verified the half-size and tree erasures, including multiple joint orbits.")


if __name__ == "__main__":
    main()
