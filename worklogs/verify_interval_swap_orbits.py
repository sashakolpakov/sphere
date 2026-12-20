"""Check interval swap columns, noncrossing rotations and the induced involution."""

from random import Random

from verify_exact_gap_equations import full, inverse, mul, ordered


def queries(ends, modes, d):
    p = list(range(d))
    out = []
    for (l, r), m in zip(ends, modes):
        out.append(p[l + m : r + m])
        p[l], p[r] = p[r], p[l]
    return out, p


def solve(ends, modes, d):
    rows, _ = queries(ends, modes, d)
    vals = [[i + 1] for i in range(d)]
    for row in rows:
        w = mul(*(vals[i] for i in row))
        if not w:
            continue
        for j, v in enumerate(w):
            if w.count(v) + w.count(-v) == 1:
                break
        else:
            return
        sub = inverse(w[j + 1 :] + w[:j])
        w0 = {v: sub, -v: inverse(sub)}
        vals = [mul(*(w0.get(t, [t]) for t in x)) for x in vals]
    if full([vals[i] + vals[j] for i, j in ends]):
        return vals


def sig(rows, d):
    return [sum(1 << i for i, w in enumerate(rows) if t in w) for t in range(d)]


def rotations(c):
    p = list(range(len(c)))
    for x in set(c) - {0}:
        a = [i for i, k in enumerate(c) if k == x]
        for j, i in enumerate(a):
            p[i] = a[(j + 1) % len(a)]
        for z in set(c) - {x, 0}:
            assert (
                sum(
                    z
                    in (c + c)[
                        i + 1 : (
                            a[(j + 1) % len(a)] if j + 1 < len(a) else a[0] + len(c)
                        )
                    ]
                    for j, i in enumerate(a)
                )
                <= 1
            )
    return p


def rank(rows):
    piv = {}
    for x in rows:
        while x and x.bit_length() in piv:
            x ^= piv[x.bit_length()]
        if x:
            piv[x.bit_length()] = x
    return len(piv)


def verify(ends, modes, vals):
    d = len(vals)
    rows, t = queries(ends, modes, d)
    assert all(not mul(*(vals[j] for j in row)) for row in rows)
    assert full([vals[i] + vals[j] for i, j in ends])
    c = sig(rows, d)
    p = rotations(c)
    q = rotations([c[j] for j in t])
    assert all(t[p[i]] == q[t[i]] for i in range(d))
    zeros = sorted((i, j) for i, j in ends if not c[i] or not c[j])
    assert [j for _, j in zeros] == sorted(j for _, j in zeros)
    marked = {i for i in range(d) if t[i] == i}
    for i, j in zeros:
        marked.update([i, j])
    blocks = {}
    owner = {}
    for i in range(d):
        if i in owner:
            continue
        v = [i]
        for u in v:
            owner[u] = i
            for a in (p[u], q[u]):
                if a not in v:
                    v.append(a)
        blocks[i] = v
    free = [i for i, v in blocks.items() if not marked.intersection(v)]
    eta = {i: owner[t[i]] for i in free}
    assert all(eta[j] == i for i, j in eta.items())
    h = sum(i <= j for i, j in eta.items())
    assert h <= len(set(c) - {0}) - rank(c)
    decoded = {i: t[i] for i in marked}
    for i, v in blocks.items():
        if i in free:
            decoded[i] = blocks[eta[i]][blocks[eta[i]].index(t[i])]
    queue = list(decoded)
    for i in queue:
        for a, b in ((p, q), (q, p)):
            j = a[i]
            if j not in decoded:
                decoded[j] = b[decoded[i]]
                queue.append(j)
            assert decoded[j] == b[decoded[i]]
    assert [decoded[i] for i in range(d)] == t
    # Convert back to gap readings.
    events = {}
    active = {}
    for k, ((l, r), m) in enumerate(zip(ends, modes), 1):
        events[l] = (k, m)
        events[r] = (-k, m)
        active[k] = (
            mul(inverse(vals[r]), vals[l]) if m else mul(vals[l], inverse(vals[r]))
        )
    gaps = [[]]
    circle = []
    for i, v in enumerate(vals):
        if i not in events or events[i][1]:
            gaps[-1] = mul(gaps[-1], v)
        if i in events:
            k, m = events[i]
            circle.append(k)
            gaps.append([] if m else v)
    ordered(circle, active, gaps[1:-1], list(active))
    return len(free)


def from_gaps(n, rng):
    v = list(range(n))
    rng.shuffle(v)
    circle = []
    for i in v:
        circle.insert(rng.randrange(len(circle) + 1), i + 1)
        circle.append(-(i + 1))
    prefix = []
    live = set()
    for t in circle:
        k = abs(t)
        prefix.append(sorted(i for i in live if i < k))
        live.symmetric_difference_update({k})
    words = []
    ends = [[None, None] for _ in range(n)]
    for j, t in enumerate(circle):
        if j:
            words.append(mul(inverse(prefix[j - 1]), prefix[j]))
        if t > 0:
            words.append([-t])
        ends[abs(t) - 1][int(t < 0)] = len(words)
        words.append([t] if t > 0 else [])
    verify(ends, [1] * n, words)


def main():
    rng = Random(101397)
    for n in (1, 3, 8, 19):
        for _ in range(3):
            from_gaps(n, rng)
    # All ten columns nonzero and different. Every orbit is free.
    e = [(1, 6), (3, 8), (2, 4), (5, 9), (0, 7)]
    b = [1, 0, 0, 1, 0]
    assert verify(e, b, solve(e, b, 10)) == 10
    for n in (3, 6, 9):
        d = 2 * n
        perm = rng.sample(range(d), d)
        e = [sorted(perm[j : j + 2]) for j in range(0, d, 2)]
        b = rng.choices([0, 1], k=n)
        v = solve(e, b, d)
        if v:
            verify(e, b, v)
    print(
        "Verified interval swaps, rotations and propagation, including ten free orbits."
    )


if __name__ == "__main__":
    main()
