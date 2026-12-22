"""Right actions. Verify the four intermediate copies and all substitutions."""

from verify_alternating_transport_products import many
from verify_positive_to_two import cases, check, choose_intervals, face, labels, realize
from verify_residue_complements import cycles, inv, length


def chain(d, i, x):
    assert len(d) == x
    d.append(d[i])
    d[i] = x


def pad(p, t, b, s):
    n = len(p)
    assert n >= 5
    z = many((p, b))
    c = many((s, inv(b), inv(s)))
    assert length(z) == length(p) + length(b) == n - 1
    assert face(p, t) == many((b, c))
    assert length(face(p, t)) == 2 * length(b)
    assert all(len(C) <= 3 for C in cycles(b))
    one = next(i for i in range(n) if b[i] == i)
    four = next(i for i in range(n) if c[i] == i)
    two = z[one]
    three = next(i for i in (z[four], inv(z)[four]) if i != two)
    anchors = (one, two, three, four)
    P = list(p) + [i * n + z[j] for i in range(1, 5) for j in range(n)]
    T = list(range(n, 5 * n)) + list(t)
    zi = inv(z)
    for i, h in enumerate(anchors, 1):
        chain(P, i * n + zi[h], len(P))
        T.append(len(T))
    expected = (
        list(b)
        + list(range(n, 4 * n))
        + [4 * n + j for j in c]
        + list(range(5 * n, 5 * n + 4))
    )
    for i, h in enumerate(anchors, 1):
        lo, hi, f = (i - 1) * n + h, i * n + h, 5 * n + i - 1
        assert expected[lo] == lo and expected[hi] == hi
        expected[hi], expected[lo], expected[f] = lo, f, hi
    assert face(tuple(P), tuple(T)) == tuple(expected)
    horizontal = [set() for _ in range(5)]
    vertical = [set() for _ in range(5)]
    paths = {}
    for u, l, v, missing in ((b, 1, 1, {one, two}), (c, 3, 4, {three, four})):
        for pair in cycles(u):
            if len(pair) == 2:
                vertical[v].add(next(j for j in pair if j not in missing))
        j = next(z[h] for h in missing if z[h] not in missing)
        path = []
        while j not in missing:
            path.append(j)
            j = z[j]
        paths[l, v] = path
    odd = bool(len(vertical[1]) % 2)
    if odd:
        exclude = set(anchors)
        for (l, v), path in paths.items():
            exclude.update([j for j in path if j in vertical[v]][1::2])
        w = next(j for j in range(n) if j not in exclude)
        vertical[2].add(w)
        vertical[3].add(w)
    for (l, v), path in paths.items():
        points = vertical[v].copy()
        if odd:
            points.symmetric_difference_update({w})
        missing = set(range(n)) - set(path)
        j = next(z[h] for h in missing if z[h] not in missing)
        on = False
        for _ in range(n - 2):
            assert j not in missing
            on ^= j in points
            if on:
                assert z[j] not in missing
                horizontal[l].add(j)
            j = z[j]
        assert not on

    pi = list(inv(P))
    # Work from high to low so every required arrow is still present.
    for l in range(4, 0, -1):
        for j in sorted(horizontal[l]):
            u = l * n + j
            v = l * n + z[j]
            assert P[u] == v
            x = len(P)
            y = x + 1
            P.extend((y, x))
            pi.extend((y, x))
            chain(T, u, x)
            T.append(y)
        for j in sorted(vertical[l]):
            u = l * n + j
            v = u - n
            assert T[v] == u
            x = len(P)
            y = x + 1
            chain(P, pi[u], x)
            pi.extend((pi[u], y))
            pi[u] = x
            P.append(y)
            T.extend((y, x))
    assert inv(P) == tuple(pi)
    P, T = tuple(P), tuple(T)
    g = face(P, T)
    assert length(g) == 2 * (len(cycles(P)) - 1)
    assert len(cycles(P)) == len(cycles(T))

    def restrict(u, d):
        def first(j):
            j = u[j]
            while j >= d:
                j = u[j]
            return j

        return tuple(first(j) for j in range(d))

    assert restrict(g, len(expected)) == tuple(expected)
    assert restrict(P, n) == p and restrict(T, n) == t
    assert all(len(C) in (1, 3) for C in cycles(g))
    assert len(P) <= 11 * n + 4
    assert max(map(len, cycles(T))) <= 7 * max(map(len, cycles(t)))
    # Delete singleton-pinned letters and rows with a private letter.
    lab = labels(P)
    private = {lab[C[0]] for C in cycles(P) if len(C) == 1 and C[0] >= 5 * n + 4}
    pinned = {lab[C[0]] for C in cycles(T) if len(C) == 1 and C[0] >= 5 * n}
    assert not private & pinned
    assert len(private) + len(pinned) == len(cycles(P)) - len(cycles(p))
    old = labels(p)
    assert lab[:n] == old
    originals = {r[0]: [old[j] for j in r] for r in cycles(t)}
    for C in cycles(T):
        if C[0] < n:
            assert [lab[j] for j in C if lab[j] not in pinned] == originals[C[0]]
        elif len(C) != 1:
            assert len(C) == 2 and sum(lab[j] in private for j in C) == 1
    print(
        "commutator lengths",
        sorted(set(map(len, cycles(g)))),
        "degree",
        n,
        "to",
        len(P),
        "paired endpoints",
        len(vertical[1]),
        "odd",
        bool(vertical[2]),
    )


if __name__ == "__main__":
    for u, v in cases():
        pad(*check(*realize(u, v, choose_intervals(u, v), True, return_action=True)))
