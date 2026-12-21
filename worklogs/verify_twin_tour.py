"""Independent binary and noncommuting checks for two minimal permutation products."""

from itertools import permutations
from random import Random


def inv(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def mul(*args):
    p = args[-1]
    for q in reversed(args[:-1]):
        p = tuple(q[j] for j in p)
    return p


def orb(*args):
    seen = set()
    out = []
    for i in range(len(args[0])):
        if i in seen:
            continue
        block = [i]
        seen.add(i)
        for j in block:
            for q in args:
                if q[j] not in seen:
                    block.append(q[j])
                    seen.add(q[j])
        out.append(block)
    return out


def length(p):
    return len(p) - len(orb(p))


def planar(p, q):
    return length(p) + length(q) + length(mul(p, inv(q))) == 2 * (
        len(p) - len(orb(p, q))
    )


def cycle_test(p, q, h):
    d = mul(p, inv(q))
    iq = inv(q)
    for block in orb(d):
        if mul(*(mul(h[i], inv(h[iq[i]])) for i in block)) != (0, 1, 2):
            return False
    return True


def factor(p, q, h):
    for block in orb(p, q):
        f = {block[0]: (0, 1, 2)}
        for i in block:
            for j, w in ((p[i], f[i]), (q[i], mul(h[q[i]], inv(h[i]), f[i]))):
                if f.setdefault(j, w) != w:
                    return False
    return True


def rank(rows):
    basis = {}
    for row in rows:
        while row:
            i = row.bit_length()
            if i not in basis:
                basis[i] = row
                break
            row ^= basis[i]
    return len(basis)


def tour(n, k, rng):
    order = list(range(n))
    rng.shuffle(order)
    word = []
    ident = tuple(range(n))
    for i in range(1, n):
        trans = list(ident)
        j, t = order[rng.randrange(i)], order[i]
        trans[j], trans[t] = t, j
        word.append(tuple(trans))
    word += word[::-1]
    for _ in range(rng.randrange(20 * n)):
        j = rng.randrange(len(word) - 1)
        a, b = word[j : j + 2]
        word[j : j + 2] = b, mul(b, a, b)
    pos = 0
    out = [ident] * k
    for t in word:
        if rng.randrange(3) == 0 and pos < k - 1:
            pos += 1
        if length(mul(out[pos], t)) <= length(out[pos]):
            pos += 1
            if pos == k:
                return tour(n, k, rng)
        out[pos] = mul(out[pos], t)
    assert (
        mul(*out) == ident
        and sum(map(length, out)) == 2 * n - 2
        and len(orb(*out)) == 1
    )
    return out


def check(p, q, rng):
    n = len(p[0])
    ident = tuple(range(n))
    a = c = ident
    mixed = []
    rows = []
    dist = 0
    symmetric = list(permutations(range(3)))
    for u, v in zip(p, q, strict=True):
        a = mul(a, u)
        c = mul(c, v)
        mixed.append(mul(a, inv(c)))
        d = mul(u, inv(v))
        dist += length(d)
        for block in orb(d):
            rows.append(sum(1 << j for j in block) ^ sum(1 << inv(v)[j] for j in block))
        if planar(u, v):
            h = [rng.choice(symmetric) for _ in range(n)]
            assert cycle_test(u, v, h) == factor(u, v, h)
            ap, bq = {}, {}
            for block in orb(u):
                ap.update(dict.fromkeys(block, rng.choice(symmetric)))
            for block in orb(v):
                bq.update(dict.fromkeys(block, rng.choice(symmetric)))
            h = [mul(ap[j], bq[j]) for j in range(n)]
            assert cycle_test(u, v, h) and factor(u, v, h)
    if rank(rows) != n - 1:
        return False
    assert all(planar(u, v) for u, v in zip(p, q, strict=True))
    assert dist == 2 * (n - len(orb(*mixed)))
    return True


if __name__ == "__main__":
    rng = Random(1715)
    trials = passes = 0
    for n in range(2, 17):
        for _ in range(70):
            k = rng.randrange(4, n + 6)
            p = tour(n, k, rng)
            q = tour(n, k, rng)
            assert check(p, p, rng)
            passes += check(p, q, rng)
            trials += 1
    print(
        "Two minimal tours, random checks:",
        trials,
        "binary passes (excluding diagonal controls):",
        passes,
    )
