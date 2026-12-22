"""Check cotree comparisons at the original index on binary passing actions."""

from collections import Counter
from random import Random

from verify_cayley_rows import (
    action,
    alignments,
    bits,
    blocks,
    count,
    cycles,
    inverse,
    mul,
    orbit,
    prepare,
    rank,
    ratio,
    times,
)


def incidence(T, m, R):
    C = mul(inverse(T), m)
    t = mul(inverse(T), R)
    L = blocks(T, m)
    U = blocks(t, C)
    k = len(T)
    v = count(blocks(R, m))
    assert count(L) == k // 6 and count(U) == k // 6 + v - 1
    return {i: (L[i], k + U[i]) for i in range(k) if i < C[i]}


def select(T, m, R, x):
    edges = incidence(T, m, R)
    delta = {}
    for i in edges:
        vals = [x[i], x[T[i]], x[m[i]], x[m[T[i]]]]
        delta[i] = max(vals) - min(vals)
    chosen = []
    kept = []
    for i in sorted(edges, key=delta.get, reverse=True):
        u, v = edges[i]
        roots = orbit(2 * len(T), chosen)
        if roots[u] != roots[v]:
            chosen.append((u, v))
        else:
            kept.append(i)

    def forest_rank(es):
        return 2 * len(T) - count(orbit(2 * len(T), es))

    assert len(chosen) == len({a for pair in edges.values() for a in pair}) - 1
    score = 0
    for j in range(max(delta.values()).bit_length()):
        es = [edges[i] for i in edges if delta[i] >= 1 << j]
        r = len(es) - forest_rank(es)
        assert sum(delta[i] >= 1 << j for i in kept) == r
        score += r
    assert sum(delta[i].bit_length() for i in kept) == score
    return kept, score, sum(v.bit_length() for v in delta.values())


def marks(T, m, kept, x):
    out = [{} for _ in x]
    for i in kept:
        corners = i, T[i], m[T[i]], m[i]
        a, b, c, d = [x[j] for j in corners]
        lab = ratio(a, b), ratio(d, c), ratio(d, a), ratio(c, b)
        q, w, p, r = lab
        assert times(w, r) == times(p, q)
        for u, j in enumerate(corners):
            assert u not in out[j]
            out[j][u] = lab
    assert max(map(len, out)) <= 2
    return out


def compare(T, m, R, h, kept, x, z):
    S = mul(h, mul(T, inverse(h)))
    y = [x[i] for i in inverse(h)]
    for i in kept:
        j = h[i]
        corner = j, S[j], m[S[j]], m[j]
        if z[j].get(0) is None or not all(
            z[k].get(u) == z[j][0] for u, k in enumerate(corner)
        ):
            continue
        q, w, p, r = z[j][0]
        if z[i].get(0) != z[j][0] or z[inverse(h)[m[j]]].get(3) != z[j][0]:
            continue
        assert ratio(y[j], y[S[j]]) == q
        assert ratio(y[m[j]], y[m[S[j]]]) == w
        assert ratio(x[m[j]], x[j]) == p
        assert ratio(x[m[S[j]]], x[S[j]]) == r

        def g(i):
            return times(times(y[m[i]], ratio(x[m[i]], x[i])), ratio(y[i], 0))

        assert g(j) == g(S[j])


def main():
    rng = Random(17761)
    stats = Counter()
    for n in range(1, 6):
        k = 0
        for _ in range(10000):
            data = action(n, rng)
            if not data:
                continue
            T, m, R, anchors = prepare(data, rng)
            root = blocks(R)
            order = rng.sample(range(count(root)), count(root))
            labels = dict(zip(sorted(set(root)), order, strict=True))
            a = [labels[i] for i in root]
            kept, c, total = select(T, m, R, a)
            matrix = [
                bits((root[i], root[T[i]], root[m[i]], root[m[T[i]]])) for i in kept
            ]
            assert rank(matrix) == len(kept) == n + 2 - len(anchors)
            assert (
                rank(matrix + [bits((root[m[i]], root[j])) for i, j in anchors])
                == len(cycles(R)) - 1
            )
            stats["weight"] += c
            stats["before"] += total
            stats["trees"] += 1
            x = [rng.randrange(8) for _ in T]
            z = marks(T, m, kept, x)
            for h in alignments(T, m, R, anchors, rng):
                compare(T, m, R, h, kept, x, z)
                if any(h[i] != i for i in range(len(T))):
                    stats["other alignments"] += 1
            k += 1
            if k == 32:
                break
        assert k
    assert stats["other alignments"] and stats["before"] > stats["weight"]
    print(stats)


if __name__ == "__main__":
    main()
