"""Verify six-crossing scans without supplying the uninstalled cycles."""

from itertools import product
from random import Random

from verify_relative_involutions import (
    binary_rank,
    components,
    compose,
    cycles,
    inverse,
    mixed,
)
from verify_short_common_returns import coordinates

rng = Random(731)


def test(j, z, w, a, hidden):
    n = len(w)
    p = list(range(n))
    rng.shuffle(p)
    v = compose(p, inverse(w), inverse(p))
    j0 = compose(p, j, inverse(p))
    k = compose(z, j)
    assert binary_rank(k, z) == n and len(list(components(w, j))) == 1
    known = {i: p[i] for i in range(n) if i not in hidden}
    back = {t: i for i, t in known.items()}
    step = [j0, z, j0, a, j0, inverse(z)]
    vi = inverse(v)

    def install(i, t):
        while i not in known:
            assert t == p[i] and t not in back
            known[i] = t
            back[t] = i
            i, t = w[i], vi[t]
        assert known[i] == t

    def close():
        while True:
            size = len(known)
            for pos in range(6):
                for start in range(n):
                    # Start after crossing pos and trace the other five.
                    u = step[pos][start]
                    for q in range(pos + 1, pos + 6):
                        data = back if q % 2 else known
                        if u not in data:
                            break
                        u = step[q % 6][data[u]]
                    else:
                        if pos % 2:
                            install(start, u)
                        else:
                            install(u, start)
            if len(known) == size:
                return

    close()
    left = set(range(n)) - known.keys()
    labels = {i: i for i in left}

    def join(x, y):
        u, t = labels[x], labels[y]
        for i, value in labels.items():
            if value == u:
                labels[i] = t

    def row(i):
        return [u for u in (i, j[i], z[j[i]], j[z[j[i]]], j[z[i]], z[i]) if u in left]

    for i in left:
        join(i, w[i])
    for i in range(n):
        r = row(i)
        assert len(r) != 1 and sorted(r) == sorted(row(j[i]))
        if len(r) == 2:
            join(*r)
    edges = []
    extra = 0
    for i in range(n):
        if i >= j[i]:
            continue
        r = row(i)
        odd = set()
        for x in r:
            odd.symmetric_difference_update([labels[x]])
        if odd:
            edges.append((i, j[i]))
            extra += len(r) != 3 or any(
                (u in left) == (t in left)
                for u, t in (
                    (i, j[i]),
                    (z[i], j[z[i]]),
                    (z[j[i]], j[z[j[i]]]),
                    (i, z[i]),
                    (j[i], z[j[i]]),
                )
            )
    partial = list(range(n))
    for i, t in edges:
        partial[i], partial[t] = t, i
    beta = len(edges) - len(list(cycles(z))) + len(list(components(z, partial)))
    seed = set(labels.values())
    assert len(seed) <= beta + (len(hidden) == n)
    if all(len(c) in (2, 3) for c in cycles(z)):
        whole = sum(set(c) <= left for c in cycles(k))
        assert beta <= extra + whole + min(
            len(left & {h[i] for i in left}) for h in (a, j)
        )
    for i in seed:
        install(i, p[i])
    close()
    assert len(known) == n
    return len(hidden) - len(seed)


if __name__ == "__main__":
    fixtures = [
        ([9, 5, 8, 10, 4, 1, 7, 6, 2, 0, 3], [1, 2, 0, 4, 5, 3, 7, 8, 6, 10, 9]),
        (
            [8, 4, 11, 6, 1, 10, 3, 9, 0, 7, 5, 2],
            [1, 2, 0, 4, 5, 3, 7, 8, 6, 10, 11, 9],
        ),
    ]
    q, y, z, k = mixed((1, 0, 1))
    for r in (q, k):
        fixtures.append((compose(inverse(r), z), list(z)))
    counts = []
    for j, z in fixtures:
        if all(len(c) in (2, 3) for c in cycles(z)):
            _, w, a = coordinates(j, z)
        else:
            a = compose(j, z, j, inverse(z), j)
            w = compose(z, a)
        parts = list(cycles(w))
        for bits in product((0, 1), repeat=len(parts)):
            u = {i for bit, c in zip(bits, parts, strict=True) if bit for i in c}
            counts.append(test(j, z, w, a, u))
    print(
        "Recovered all masked alignments",
        len(counts),
        "in total, with",
        sum(counts),
        "inferred images.",
    )
