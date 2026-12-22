"""Direct rotation, signed word, telescoping and last-pin checks."""

from math import prod
from random import Random

rng = Random(173)


def inv(w):
    return [-x for x in w[::-1]]


def mul(*words):
    t = []
    for w in words:
        for x in w:
            if t and t[-1] == -x:
                t.pop()
            else:
                t.append(x)
    return t


def cyclic(w):
    a = mul(w)
    while a and a[0] == -a[-1]:
        a = a[1:-1]
    return min((a[i:] + a[:i] for i in range(len(a))), default=[])


def cycles(p):
    seen = set()
    for i in range(len(p)):
        if i in seen:
            continue
        cyc = []
        while i not in seen:
            seen.add(i)
            cyc.append(i)
            i = p[i]
        yield cyc


def perm(n):
    return rng.sample(range(n), n)


def settings(k):
    a = [5, 11, 17, 23, 31, 41][:k]
    b = [7, 13, 19, 29, 37, 43][:k]
    p, s = prod(a), prod(b)
    h = p * (-pow(p, -1, s) % s + 2 * s)
    if h % 2 == 0:
        h += p * s
    return a, b, h


def contacts(orders):
    a, b, h = settings(len(orders))
    out = [0, 0, 1, 1]
    m = 2
    for p, s, order in zip(a, b, orders):
        val = 0
        for z, cyc in enumerate(cycles(order)):
            for i in cyc:
                out[i] += m * ((z - out[i]) * pow(m, -1, p) % p)
                out[i] += m * p * ((-2 * h * val - out[i]) * pow(m * p, -1, s) % s)
                val += 1
        m *= p * s
    assert len(set(out)) == 4 and max(out) < 2 * h
    for p, s, order in zip(a, b, orders):
        for i, w in enumerate(out):
            hits = {}
            for j, v in enumerate(out):
                if (v - w) % p == 0:
                    steps = (v - w) // p * pow(s, -1, 2 * h // p) % (2 * h // p)
                    hits[steps or (2 * h // p)] = j
            assert hits[min(hits)] == order[i]
    return out


def direct(m, k):
    a, b, h = settings(k)
    n, d = m * 2 * h, 2 * h + 2
    rot = [[perm(4) for _ in range(k)] for _ in range(m)]

    def shift(i, t):
        return i // (2 * h) * (2 * h) + (i + t) % (2 * h)

    def station(i):
        return 2 * (i // (2 * h)) + i % 2

    def g(i):
        return station(i) + 1

    ports = []
    for v, r in enumerate(rot):
        orders = [[s[i ^ 1] for i in range(4)] for s in r]
        ports.extend(2 * h * v + j for j in contacts(orders))
    idx = {i: z for z, i in enumerate(ports)}
    sig = perm(2 * m)
    s = dict(zip(sig, sig[1:] + sig[:1]))
    si = {j: i for i, j in s.items()}
    U = list(range(n))
    for u in range(2 * m):
        U[ports[2 * u]] = ports[2 * s[u]]
        U[ports[2 * u + 1]] = ports[2 * si[u] + 1]
    V = [shift(i, 2) for i in U]
    assert len(list(cycles(V))) == 2 * m
    assert len(list(cycles(V))) + len(list(cycles(U))) == n - 2 * m + 2
    for j, (p, r) in enumerate(zip(a, b)):
        t = d - p * r
        A = [shift(v, -t) for v in V]
        assert t > 2 and t % 2 == 1
        for cyc in cycles(A):
            darts = [idx[i] for i in cyc if i in idx]
            word = []
            for i in cyc:
                word.extend([g(shift(i, t)), -g(i)])
            target = []
            for i, z in zip(darts, darts[1:] + darts[:1]):
                u = i // 2
                v = s[u] if i % 2 == 0 else si[u]
                dart = 2 * v + 1 - i % 2
                assert z == 4 * (v // 2) + rot[v // 2][j][dart % 4]
                target.extend([-1 - u, 1 + v])
            assert cyclic(word) == cyclic(target)


def symbolic(h):
    n, d = 2 * h, 2 * h + 2
    # Generic E. Compare T_i with product of Fs, and transported
    # D letters (read at U^-1 i) with the opposite side of telescoping.
    E = lambda i, t: [1 + (i % n) * d + t % d] if t % d else []
    F = lambda i, t: mul(E(i + 1, t - 1), inv(E(i, t)))
    D = lambda i, t: mul(inv(F(i, t)), F(i, t + 1))
    for i in range(n):
        tr = []
        T = []
        for t in range(1, d):
            j = i + d - t
            tr = mul(tr, inv(E(j, t)), D(j, t), E(j, t))
            T = mul(T, D(i, t))
        assert mul(tr, inv(T), E(i, 1)) == E(i + d, 1)
    for i in range(n):
        # T=1 off the single t=2 site i after the walk deletions.
        z = []
        for j in range(d):
            if j < d - 2 and j % n == 0:
                z.append(-3)
            z.append(1 + (i + j) % 2)
        assert z == [-3] + [1 + i % 2, 2 - i % 2] * (h + 1)


def main():
    for k in range(1, 7):
        for _ in range(150):
            contacts([perm(4) for _ in range(k)])
    for m in range(1, 8):
        direct(m, 1)
    direct(2, 2)
    for h in range(3, 22, 2):
        symbolic(h)
    print("900 schedules, eight full dart tests, ten signed telescope tests passed.")


if __name__ == "__main__":
    main()
