"""Braid-word switches, binary defects and the two first returns."""

from itertools import permutations
from random import Random

from verify_five_directed_returns import parts
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def read(k, t):
    u = mul(t, inv(k))
    v = mul(k, k, inv(t))
    w = mul(t, t, inv(k), inv(k), inv(k))
    e = mul(v, u, v)
    assert mul(inv(w), t) == e
    return u, v, w, e


def ret(g, S):
    out = []
    for i in S:
        j = g[i]
        while j not in S:
            j = g[j]
        out.append(S.index(j))
    return tuple(out)


def rank(rows):
    pivots = {}
    for r in rows:
        x = sum(t << i for i, t in enumerate(r))
        while x:
            b = x.bit_length()
            if b not in pivots:
                pivots[b] = x
                break
            x ^= pivots[b]
    return len(pivots)


def check(k, t, rng):
    n = len(t)
    u, v, w, e = read(k, t)
    if cycles(u) + cycles(v) + cycles(w) != n + 2:
        return
    rows = [[k[i] + 1, k[k[i]] + 1, -t[i] - 1] for i in range(n)]
    if nullity((perm(n),), rows):
        return
    S = [i for i in range(n) if e[i] == i]
    r, s, z = (ret(g, S) for g in (u, inv(v), w))
    assert cycles(r) + cycles(s) == len(S) + len(parts(r, s))
    for i in S:
        assert inv(u)[i] == k[inv(t)[i]] and v[i] == k[k[inv(t)[i]]]
    for _ in range(3):
        p = tuple(rng.sample(S, len(S)))
        sig = tuple(p[S.index(i)] if i in S else i for i in range(n))
        a, b, c, _ = read(k, mul(sig, t))
        y = ret(sig, S)
        assert c == mul(sig, w, sig)
        assert cycles(a) + cycles(b) + cycles(c) - n - 2 == cycles(mul(y, r)) + cycles(
            mul(y, s)
        ) + cycles(mul(y, y, z)) - cycles(r) - cycles(s) - cycles(z)

    # Compose an insertion, deletions, and arbitrary reversals of four-cycles.
    for _ in range(3):
        p = rng.sample(S, len(S))
        moves = list(zip(p[::2], p[1::2]))
        moves += [tuple(o) for o in parts(e) if len(o) == 2 and rng.randrange(2)]
        sigma = perm(n, *moves)
        a, b, c, _ = read(k, mul(sigma, t))
        assert len(parts(a, c)) == 1 and cycles(a) + cycles(b) <= cycles(u) + cycles(v)
        reverse = []
        for o in parts(e):
            if len(o) == 4:
                reverse.extend([(o[0], o[2]), (o[1], o[3])])
        sigma = mul(sigma, perm(n, *reverse))
        a, b, c, f = read(k, mul(sigma, t))
        assert mul(f, f) == mul(e, e) and c == mul(sigma, w, inv(sigma))
        blocks = parts(a, c)
        out = []
        for block in blocks:
            h = [int(i in block) for i in range(n)]
            x = [h[k[i]] ^ h[i] for i in range(n)]
            assert x == [h[f[i]] ^ h[i] for i in range(n)]
            defect = [x[k[i]] ^ x[k[k[i]]] ^ x[t[i]] for i in range(n)]
            assert defect == [x[sigma[t[i]]] ^ x[t[i]] for i in range(n)]
            out.append(defect)
        assert rank(out) == len(blocks) - 1


def main():
    rng = Random(47)
    for n in (2, 3, 4, 5):
        k = perm(n, tuple(range(n)))
        for t in permutations(range(n)):
            check(k, t, rng)
    for n in (6, 8, 20, 36):
        k = perm(n, tuple(range(n)))
        check(k, tuple((i + 1 + (i % 2) * 2) % n for i in range(n)), rng)
        check(k, k, rng)
    print("Switch defects, forest counts and changes of all three cycles verified.")


if __name__ == "__main__":
    main()
