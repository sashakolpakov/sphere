"""Signed permutations from two matchings. Verify parity, counts and characters."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_two_hub_rotations import c, inv, mul, o, orbs


def rank(rows):
    pivot = {}
    for u in rows:
        while u:
            k = u.bit_length()
            if k not in pivot:
                pivot[k] = u
                break
            u ^= pivot[k]
    return len(pivot)


def signed(p, s, initial=-1):
    k = 2 * len(p) + 1
    return [initial * k] + [x for a, b in zip(p, s) for x in (-2 * (b + 1), 2 * a + 1)]


def counts(seq):
    n = 2 * len(seq) + 1
    P = tuple(j % n for j in (*seq, 0, *(-i for i in reversed(seq))))
    return (c(tuple(P[-j] for j in range(n))), c(P[1:] + P[:1]))


def parity(pi, C, B):
    col = {}
    for i in range(len(pi)):
        if i in col:
            continue
        col[i] = 0
        todo = [i]
        for j in todo:
            for k in pi[j], C[j], B[j]:
                if k not in col:
                    col[k] = 1 - col[j]
                    todo.append(k)
                assert col[k] != col[j]
    return col


def verify(p, s, stats):
    m = len(p)
    identity = tuple(range(m))
    h = identity[1:] + identity[:1]
    hm, pm, sm = inv(h), inv(p), inv(s)
    pi, C, B = mul(s, hm, p), mul(s, p, sm), mul(hm, s, h)
    minus, plus = (signed(p, s, j) for j in (-1, 1))
    d = mul(pi, B)
    a, b = counts(minus)
    assert a == 1 + c(s) + c(mul(C, pi))
    assert b == c(p) + c(d)
    j1, j2 = hm[sm[0]], hm[sm[h[pm[0]]]]
    together = any(j1 in orb and j2 in orb for orb in orbs(d))
    assert counts(plus) == (a - 1, b + (1 if together else -1))

    k = len(minus)
    bits = [0] + [1 << i for i in range(k)]
    defect = k - rank(
        bits[j - 1] ^ bits[j] ^ bits[abs(t)] for j, t in enumerate(minus, 1)
    )
    for orb in orbs(pi, C, B):
        f = [int(i in orb) for i in identity]
        alpha = [f[s[i]] - f[hm[i]] for i in identity]
        beta = [f[i] - f[s[i]] for i in identity]
        assert bool(any(alpha + beta)) == (len(orb) < m)
        for i in identity:
            assert alpha[i] - alpha[sm[i]] + beta[i] == 0
            assert alpha[i] + beta[pm[i]] + beta[hm[i]] == 0
    assert defect >= o(pi, C, B) - 1
    stats["identities"] += 1

    if any(len(orb) % 2 for q in (p, s) for orb in orbs(q)):
        return
    Q = mul(s, h, sm)
    assert Q == mul(C, s, inv(pi))
    assert B == mul(sm, inv(Q), s, Q, s)
    rows = [
        (1 << Q[i]) ^ (1 << Q[s[i]]) ^ (1 << C[i]) ^ (1 << i) ^ (1 << C[s[i]])
        for i in identity
    ]
    assert defect == m - rank(rows)
    if o(pi, C, B) != 1 or a + b != k + 2:
        return
    stats["equality"] += 1
    assert o(pi, C) + o(pi, B) == c(pi) + 1
    assert all(len(orb) % 2 == 0 for orb in orbs(pi))
    eps = parity(pi, C, B)
    w = [eps[sm[inv(Q)[i]]] ^ eps[i] for i in identity]
    z = [w[i] ^ w[sm[i]] for i in identity]
    assert z == [1 ^ eps[i] ^ eps[sm[i]] for i in identity]
    assert w == [z[inv(Q)[i]] ^ z[inv(C)[i]] for i in identity]
    dep = 0
    for r, a0 in zip(rows, w):
        if a0:
            dep ^= r
    assert dep == 0
    if any(w):
        stats["binary obstruction"] += 1
        assert defect
    if defect:
        return
    stats["mod five"] += 1
    stats["longer cycles"] += int(any(len(a) > 2 for q in (p, s) for a in orbs(q)))
    stats["several pi cycles"] += int(c(pi) > 1)
    stats["positive equality"] += int(together)
    assert all((i - q[i]) % 2 for i in identity for q in (p, s))
    values = [0] + [x * (-1) ** i for i in identity for x in (1, 2)] + [1]
    for j, t in enumerate(minus, 1):
        assert (
            values[j - 1] + values[j] + (1 if t > 0 else -1) * values[abs(t)]
        ) % 5 == 0


def matchings(letters):
    if not letters:
        yield ()
        return
    i = letters[0]
    for j in letters[1:]:
        for rest in matchings(tuple(t for t in letters[1:] if t != j)):
            yield ((i, j), (j, i)) + rest


def main():
    stats = Counter()
    rng = Random(10351)
    for m in range(1, 20):
        for _ in range(25):
            verify(*(tuple(rng.sample(range(m), m)) for _ in range(2)), stats)
    for m in (2, 4, 6, 8):
        points = tuple(range(m))
        if m <= 6:
            matches = [
                p for p in permutations(points) if all(len(a) % 2 == 0 for a in orbs(p))
            ]
        else:
            matches = [
                tuple(map(dict(z).__getitem__, points)) for z in matchings(points)
            ]
        for p in matches:
            for s in matches:
                verify(p, s, stats)
    assert all(
        stats[key]
        for key in (
            "mod five",
            "binary obstruction",
            "several pi cycles",
            "positive equality",
            "longer cycles",
        )
    )
    print(stats)


if __name__ == "__main__":
    main()
