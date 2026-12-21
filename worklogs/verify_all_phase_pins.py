"""Check shifted phase blocks, arbitrary simultaneous pins and the quotient forest."""

from collections import Counter
from itertools import permutations, product
from random import Random


def cyc(d):
    done = set()
    for i in d:
        if i in done:
            continue
        a = []
        while i not in done:
            done.add(i)
            a.append(i)
            i = d[i]
        assert i == a[0]
        yield a


def rot(a):
    return dict(zip(a, a[1:] + a[:1], strict=True))


def count(p):
    return sum(1 for _ in cyc(p))


def inv(p):
    q = {j: i for i, j in p.items()}
    assert p.keys() == q.keys()
    return q


def mul(a, *tail):
    for b in tail:
        a = {i: a[j] for i, j in b.items()}
    return a


def first(p, keep):
    out = {}
    for c in cyc(p):
        out.update(rot([i for i in c if i in keep]))
    return out


def labels(p):
    return {i: min(c) for c in cyc(p) for i in c}


def length(p):
    return len(p) - count(p)


def rank(rows):
    basis = {}
    for x in rows:
        while x:
            k = x.bit_length()
            if k not in basis:
                basis[k] = x
                break
            x ^= basis[k]
    return len(basis)


def extended(a, marks):
    return a | {q: q for q in marks}


def swap(sites, d):
    return {q: q for q in sites} | d | {q: s for s, q in d.items()}


def induce(p, cl):
    r = {cl[i]: cl[p[i]] for i in p}
    assert all(r[cl[i]] == cl[p[i]] for i in p)
    return r


def check(p, k, b, tests, stats):
    n = len(p)
    stats["shifts"] += 1
    g = rot(list(range(n)))
    gi = inv(g)
    assert all(k[p[i]] == k[i] for i in p)
    S = {(i, k[i] - 1) for i in p}
    T = rot([(i, t) for i in reversed(range(n)) for t in range(k[i])])
    sigma = {(i, t): (i, (t + 1) % k[i]) for i, t in T}
    a0 = {(i, t): (p[i], (t + b[i]) % k[i]) for i, t in T}
    A = {u: (j if s else gi[j], s) for u, (j, s) in a0.items()}
    if count(A) != 1 or any(g[i] != j for (i, _), (j, _) in first(A, S).items()):
        return
    stats["full"] += 1
    U = mul(A, sigma, inv(A))
    V = mul(T, inv(U))
    assert length(V) + length(U) == len(U) - 1
    for i in p:
        assert V[T[i, 0]] == T[gi[i], 0]
    assert all(V[q] == q for q in T if q not in {T[i, 0] for i in p})
    # Split singleton markers before compression.
    O = {(i, 0) if k[i] > 1 else (i, -1) for i in p}
    local = {q: (j, t if k[j] > 1 else -1) for q, (j, t) in a0.items()}
    for i in p:
        if k[i] == 1:
            local[i, -1] = i, 0
    alpha = first(local, S | O)
    bar = {q: (0 if q in S else 1, q[0]) for q in S | O}
    a = {bar[q]: bar[y] for q, y in alpha.items()}
    assert all(
        first(a, {(h, i) for i in p})[h, j][1]
        == first(a, {(1 - h, i) for i in p})[1 - h, j][1]
        for j in p
        for h in (0, 1)
    )
    E = {s: (h, gi[j]) for s, (h, j) in a.items()}
    assert all(sum(h == 0 for h, i in c) == 1 for c in cyc(E))
    assert all(a[h, i][0] != h for h, i in a)
    x = {i: a[0, i][1] for i in p}
    y = {i: a[1, i][1] for i in p}
    R = mul(gi, x)
    assert inv(R) == mul(gi, y)
    assert mul(x, y) == mul(y, x)
    sq = mul(R, R)
    assert sq == mul(inv(y), x)
    assert mul(g, sq) == mul(sq, g)
    assert all(E[0, i] == (1, R[i]) and E[1, R[i]] == (0, i) for i in p)
    cl = labels(sq)
    rb = induce(R, cl)
    xb = induce(x, cl)
    gb = induce(g, cl)
    assert inv(rb) == rb and xb == mul(gb, rb)
    if len(rb) < n:
        stats["nontrivial_square"] += 1
    tau = mul(inv(sigma), T)
    paths = mul(tau, A)
    words = []
    for row in cyc(paths):
        (i,) = [s for s, t in row if (s, t) in S]
        z = 0
        for j, t in row:
            z ^= 1 << j
        words.append(z)
        lhs = 0
        for j in p:
            if z >> j & 1:
                lhs ^= (1 << cl[j]) ^ (1 << cl[p[j]])
        rhs = 0
        for j in [i, R[i]]:
            rhs ^= (1 << cl[j]) ^ (1 << cl[g[j]])
        assert lhs == rhs
    for pins in tests:
        stats["markings"] += 1
        names = {(i, t): (-1, ix) for ix, (i, t) in enumerate(sorted(pins))}
        new = set(names.values())
        T0 = extended(T, new)
        A0 = extended(A, new)
        U0 = extended(U, new)
        sig = extended(sigma, new)
        M = swap(T0, {s: A[q] for q, s in names.items()})
        N = swap(T0, {s: T[q] for q, s in names.items()})
        H = swap(T0, {s: T[A[q]] for q, s in names.items()})
        DM = mul(H, extended(V, new), M)
        assert count(DM) == count(V) - len(pins)
        T1 = mul(N, T0)
        A1 = mul(M, A0)
        U1 = mul(A1, sig, inv(A1))
        assert U1 == mul(M, U0, M)
        test = mul(T1, inv(U1))
        assert test == mul(N, DM)
        if length(U1) + length(test) != len(T1) - 1:
            continue
        stats["legal"] += 1
        assert length(N) + length(test) == length(DM)
        tpaths = mul(inv(sig), T1, A1)
        assert count(tpaths) == n + len(pins)
        assert all(tpaths[q] == q for q in pins)
        relabel = {q: names.get(q, q) for q in T}
        assert all(tpaths[relabel[q]] == relabel[paths[q]] for q in T)
        I = {i for i, t in pins}
        whole = {i for c in cyc(p) if set(c) <= I for i in c}
        assert all(b[i] == 1 and x[i] == p[i] for i in I - whole)
        if len(I) < len(pins):
            stats["multiple"] += 1
        if any(sum(s == i for s, t in pins) > 1 for i in I - whole):
            stats["multiple_partial"] += 1
        if rank(words + [1 << i for i in I]) < n:
            continue
        stats["rank"] += 1
        if len(rb) < n:
            stats["rank_nontrivial_square"] += 1
        marked = {cl[i] for i in I}
        marked |= {rb[i] for i in marked}
        for c in cyc(p):
            if c[0] not in whole:
                assert len({labels(xb)[cl[i]] for i in c}) == 1
        rm = {i: j if i in marked else i for i, j in rb.items()}
        rf = mul(rb, rm)
        assert mul(gb, rm) == mul(xb, rf)
        assert length(xb) + length(rf) == length(mul(xb, rf))
        if length(rf):
            stats["nonempty_forest"] += 1


def all_pins(k):
    a = [(i, t) for i, w in enumerate(k) for t in range(w - 1)]
    for m in range(1 << len(a)):
        yield [q for j, q in enumerate(a) if m >> j & 1]


def some_pins(k, rng):
    a = [(i, t) for i, w in enumerate(k) for t in range(w - 1)]
    yield []
    yield a
    yield [q for q in a if q[1] == 0]
    for _ in range(5):
        yield [q for q in a if rng.randrange(3) == 0]


def main():
    stats = Counter()
    for n, w in [(1, 4), (2, 4), (3, 3), (4, 2)]:
        for k in product(range(1, w + 1), repeat=n):
            for a in permutations(range(n)):
                p = dict(enumerate(a))
                if all(k[i] == k[p[i]] for i in p):
                    for b in product(*(range(s) for s in k)):
                        check(p, k, b, all_pins(k), stats)
    rng = Random(201)
    for n in range(3, 14):
        g = rot(list(range(n)))
        for t in range(500):
            a = list(g)
            rng.shuffle(a)
            p = dict(enumerate(a))
            k = [0] * n
            if t < 80:
                pi = {i: i for i in p}
                for i in range(1, n, 2):
                    u, v = a[i - 1], a[i]
                    pi[u], pi[v] = v, u
                p = mul(g, pi)
                for c in cyc(p):
                    for i in c:
                        k[i] = len(c) + 2
                b = [1] * n
            else:
                for c in cyc(p):
                    w = rng.randint(1, 6)
                    for i in c:
                        k[i] = w
                b = [rng.randrange(w) for w in k]
            check(p, k, b, some_pins(k, rng), stats)
    assert all(
        stats[s]
        for s in [
            "multiple_partial",
            "rank_nontrivial_square",
            "nonempty_forest",
        ]
    )
    print(stats)


if __name__ == "__main__":
    main()
