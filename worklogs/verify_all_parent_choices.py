"""Parent insertions in two rows and length savings by basis changes."""

from collections import defaultdict
from itertools import pairwise
from random import Random

from verify_one_walk_free_group import inverse, mul


def shorten(w, m, limit=1000):
    for _ in range(limit):
        c = {i: defaultdict(int) for i in range(-m, m + 1)}
        for v in w:
            if not v:
                continue
            for x, y in pairwise([0] + v + [0]):
                c[x][-y] += 1
                c[-y][x] += 1
        best = 0
        for i in range(1, m + 1):
            cap = {a: b.copy() for a, b in c.items()}
            n = sum(cap[i].values())
            if n <= 1 + best:
                continue
            while n > best:
                pred = {i: None}
                q = [i]
                for j in q:
                    for k, z in cap[j].items():
                        if z and k not in pred:
                            q.append(k)
                            pred[k] = j
                    if -i in pred:
                        break
                if -i not in pred:
                    best = n
                    S = set(pred)
                    if 0 in S:
                        a = -i
                        S = set(c) - S
                    else:
                        a = i
                    break
                d = n
                j = -i
                while j != i:
                    k = pred[j]
                    d = min(d, cap[k][j])
                    j = k
                j = -i
                while j != i:
                    k = pred[j]
                    cap[k][j] -= d
                    cap[j][k] += d
                    j = k
                n -= d
        if not best:
            break
        tr = {
            x: [-a] * (-x in S) + [x] * (abs(a) != abs(x)) + [a] * (x in S) for x in c
        }
        v = [mul(*(tr[x] for x in u)) for u in w]
        assert sum(map(len, w)) - sum(map(len, v)) == best
        w = v
    return w


def action(s, d, u):
    n = len(s)
    from verify_all_commuting_registers import invariants
    from verify_neutral_letter_orders import build as mother

    final = inverse(mul(*(d[i] + u[i] for i in range(n - 1)), d[-1]))
    labels = u + [final] + d[1:]
    slots = []
    values = []
    for w in labels:
        slots.append(list(range(len(values), len(values) + len(w))))
        values.extend(w)

    def match(sigma):
        groups = []
        stack = []
        pairs = []
        for i in range(n):
            j = sigma[(i + 1) % n]
            groups.append([n + j - 1] if j else [])
            for h in [i] + groups[-1]:
                for v in slots[h]:
                    if stack and values[stack[-1]] == -values[v]:
                        pairs.append((stack.pop(), v))
                    else:
                        stack.append(v)
        assert not stack
        return groups, pairs

    a, l = match(range(n))
    b, r = match(s)
    t, p, q, c, _, x = mother(a, b, list(map(len, labels)), l, r)
    assert len(t) == 8 * (n - 1) + 2 + len(values)
    # Recover sigma with the omitted position s.index(0) and one root.
    ti = [0] * len(t)
    for i, j in enumerate(t):
        ti[j] = i
    neutral = [c[0][0]]
    for _ in range(n - 1):
        neutral.append(ti[q[neutral[-1]]])
    lookup = {
        p[ti[ti[ti[ti[neutral[i]]]]]] if b[i] else p[ti[ti[neutral[i]]]]: i + 1
        for i in range(n - 1)
    }
    got = [0] * n
    for j in range(n):
        if j != s.index(0):
            got[j] = lookup[q[ti[ti[neutral[j - 1]]]]]
    assert got == s
    active = {v: i - n + 1 for i, g in enumerate(x) if i >= n for v in g}
    unvisited = {v for g in x for v in g}
    rows = []
    while unvisited:
        i = next(iter(unvisited))
        row = []
        while i in unvisited:
            unvisited.remove(i)
            if i in active:
                row.append(active[i])
            i = q[i]
            unvisited.remove(i)
            if i in active:
                row.append(-active[i])
            i = p[i]
        rows.append(row)
    assert invariants(n - 1, rows) == (0, [])
    return len(t)


def test_words(s, d, u):
    n = len(s)
    z = n
    u = u + [[]]
    first = mul(*(d[i] + u[i] for i in range(n)))
    second = mul(*(d[s[i]] + u[i] for i in range(n)))
    assert first == second
    p = [[]]
    for i in range(n - 1):
        p.append(mul(p[-1], [-z], u[i]))
    assert mul(*(p[i] + d[i] + [z] + inverse(p[i]) for i in range(n))) == mul(
        *(p[i] + d[s[i]] + [z] + inverse(p[i]) for i in range(n))
    )
    diff = [mul(p[i], inverse(p[s[i]])) for i in range(n)]
    i = 0
    val = []
    seen = []
    for _ in s:
        assert val == p[i]
        seen.append(i)
        val = mul(inverse(diff[i]), val)
        i = s[i]
    assert sorted(seen) == list(range(n))
    return first


def build(ks):
    s = [0]
    p = [[]]
    f = [[]]
    d = [[]] + [[j] for j in range(1, len(ks) + 1)]
    u = []
    for j, k in enumerate(ks, 1):
        a = s[k]
        f.append(p[k])
        b = mul(d[j], inverse(d[a]))
        h = mul(f[j], b, inverse(f[j]))
        s[k] = j
        s.append(a)
        for i in range(k + 1, j):
            p[i] = mul(h, p[i])
        p.append(mul(f[j], b))
        u.append(mul(inverse(d[j - 1]), inverse(f[j - 1]), f[j]))
        prefix = []
        for i in range(j):
            assert prefix == p[i]
            prefix = mul(prefix, d[s[i]], u[i])
        assert prefix == p[j]
    assert test_words(s, d, u) == mul(f[-1], d[-1])
    erase = s[:]
    for j in range(len(ks), 0, -1):
        k = erase.index(j)
        assert k == ks[j - 1]
        erase[k] = erase.pop()
    return s, d[1:] + u


def main():
    r = Random(732)
    for n in (8, 16, 24, 36, 48):
        for t in range(3):
            ks = (
                [r.randrange(j) for j in range(1, n + 1)]
                if t < 2
                else [0] * (n // 2) + r.sample(range(1, n // 2 + 1), n // 2)
            )
            s, w = build(ks)
            shorter = shorten(w, n)
            test_words(s, [[]] + shorter[:n], shorter[n:])
            size = action(s, [[]] + shorter[:n], shorter[n:])
            if n == 48 and t == 1:
                print("Six-return degree", size)
                print(
                    f"At {n} insertions, {sum(map(len, w))} letters become {sum(map(len, shorter))}."
                )
    print("Verified both rows, parent recovery, cycle walk and reductions.")


if __name__ == "__main__":
    main()
