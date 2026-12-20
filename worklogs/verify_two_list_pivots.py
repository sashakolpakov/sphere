"""Path through all sites in the gap equations, including auxiliary orders."""

from random import Random

from verify_exact_gap_equations import inverse, mul, ordered


def pivot(perm, x, g, known=None):
    a, b = list(range(len(perm))), []
    w = x.copy()
    z = []
    u = []
    for k, s in enumerate(perm):
        if s not in a:
            a, b = b, a
        j = a.index(s)
        v = w.pop(s)
        z.append(v)
        if known is not None:
            assert v == known[k]
        u.append(a[:])
        for i in w:
            w[i] = mul(inverse(v if i in a else g[k]), w[i])
        a, b = a[:j][::-1], a[j + 1 :] + b[::-1]
    return z, u


def check(perm, mode):
    n = len(perm)
    # Put the two initial sites before site zero.
    sites = [-2, -1] + perm
    x = {i: [] if mode else [i + 1] for i in perm}
    g = [[n + j + 1] if mode else [] for j in range(n)]
    z, u = pivot(perm, x, g)
    if mode == 2:
        # Feed arbitrary pivots back into the reverse rule.
        z = [[i + 1, 2 * n + 3, -(2 * n + 4)] for i in range(n)]
        x = {
            s: mul(*(z[i] if s in u[i] else g[i] for i in range(j + 1)))
            for j, s in enumerate(perm)
        }
        pivot(perm, x, g, z)
    for j, s in enumerate(perm):
        assert x[s] == mul(*(z[i] if s in u[i] else g[i] for i in range(j + 1)))
    incoming = {s: x.get(s, []) for s in sites}
    slots = {-2: [(1, [])], sites[-1]: [(-(n + 1), x[sites[-1]])]}
    a = {}
    for i, (left, right, s) in enumerate(zip(sites, sites[1:], perm), 1):
        forward = (right < s < left) if right < left else (s > right or s < left)
        interior = min(left, right) < s < max(left, right)
        assert {
            j
            for j in perm[i - 1 :]
            if (min(left, right) < j < max(left, right)) == interior
        } == set(u[i - 1])
        inc = (-i, incoming[right])
        out = (i + 1, mul(incoming[right], g[i - 1]))
        slots[right] = [out, inc] if forward else [inc, out]
        v = mul(z[i - 1], inverse(g[i - 1]))
        a[i] = v if interior else inverse(v)
    a[n + 1] = [2 * n + 5]
    raw = [p for site in sorted(slots) for p in slots[site]]
    # Orient positively at the first occurrence.
    circle = []
    seen = set()
    gaps = []
    for j, (t, y) in enumerate(raw):
        i = abs(t)
        circle.append(i if i not in seen else -i)
        seen.add(i)
        if j:
            gaps.append(mul(inverse(raw[j - 1][1]), y))
    ordered(circle, a, gaps, list(a))
    variation = sum(len(mul(inverse(x.get(i - 1, [])), x[i])) for i in range(n))
    price = variation + sum(map(len, z)) + 3 * sum(map(len, g))
    assert sum(map(len, a.values())) + sum(map(len, gaps)) <= price + 1
    # A nested marker recovers the terminal site with no ambiguity.
    j = 3 + 2 * perm[-1] + 1
    mark = [n + 2, n + 3, -(n + 3), -(n + 2)]
    circle[j:j] = mark
    gaps[j - 1 : j - 1] = [[], [], [], []]
    a[n + 2] = [2 * n + 6]
    a[n + 3] = [2 * n + 7]
    ordered(circle, a, gaps, list(a))
    matches = [
        i
        for i in range(3, len(circle) - 3)
        if circle[i] == -circle[i + 3] and circle[i + 1] == -circle[i + 2]
    ]
    assert matches == [j]
    end = (j - 4) // 2
    del circle[j : j + 4]
    slot_to_site = [-2, -1, -1] + [
        i for i in range(n) for _ in range(1 if i == end else 2)
    ]
    nbr = {s: set() for s in sites}
    for t, s in zip(circle, slot_to_site):
        nbr[s].add(slot_to_site[circle.index(-t)])
    seq = [-2]
    while seq[-1] != end:
        (nxt,) = nbr[seq[-1]].difference(seq[-2:])
        seq.append(nxt)
    assert seq == sites


def main():
    rng = Random(128643)
    for n in [1, 2, 4, 7, 12, 19]:
        for _ in range(4):
            p = rng.sample(range(n), n)
            for mode in range(3):
                check(p, mode)
    print("Two lists, reverse products, path and nested marker verified.")


if __name__ == "__main__":
    main()
