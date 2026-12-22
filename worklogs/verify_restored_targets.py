"""Check restoring targets in the permutation square, including overlapping runs."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_order_three_twisted_square import defect
from verify_residue_complements import cycles, length, prefix
from verify_two_hub_rotations import c, inv, mul, o


def complete(t, z, pins):
    a = mul(z, t)
    tp, ap = list(t), list(a)
    ids = {}
    for i in sorted(pins):
        j = t.index(i)
        b = len(tp)
        ids[i] = (b, b + 1, b + 2)
        tp.extend([b + 1, b + 2, b])
        ap.extend([b + 1, b + 2, a[j]])
        ap[j] = b
    tp = tuple(tp)
    return tp, mul(tuple(ap), inv(tp)), ids


def induced(p, n):
    out = []
    for j in p[:n]:
        while j >= n:
            j = p[j]
        out.append(j)
    return tuple(out)


def read_prefix(a, support):
    # Arrows starting on support are prescribed. Close every directed path.
    back = inv(a)
    result = list(a)
    for i in range(len(a)):
        if i not in support:
            j = i
            while back[j] in support:
                j = back[j]
            result[i] = j
    return tuple(result)


def rel(t, z, skip=()):
    return [
        (i + 1, t[i] + 1) + (() if i in skip else (-z[i] - 1,)) for i in range(len(z))
    ]


def reduce_word(w):
    out = []
    for x in w:
        if not x:
            continue
        if out and x == -out[-1]:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def check(t, z, pins, stats):
    n = len(t)
    d = mul(t, z, inv(t), inv(t))
    w = mul(z, d)
    a = mul(z, t)
    b = {z[i] for i in pins}
    j = read_prefix(a, b)
    r = len(b)
    u = sum(set(v) <= b for v in cycles(a))
    assert length(j) == r - u
    tp, zp, ids = complete(t, z, pins)
    dp = mul(tp, zp, inv(tp), inv(tp))
    wp = mul(zp, dp)
    assert induced(zp, n) == z and induced(dp, n) == d
    assert c(zp) == c(z) + 2 * r and c(dp) == c(d)
    assert o(zp, dp) == o(z, d, j) <= o(z, d)
    assert defect(inv(dp), zp) >= defect(inv(d), z)
    assert induced(wp, n) == mul(inv(j), w)
    assert c(wp) == c(mul(inv(j), w)) + u
    delta = defect(inv(dp), zp) - defect(inv(d), z) + 2 * (o(z, d) - o(zp, dp))
    assert delta == length(j) + length(mul(inv(j), w)) - length(w)
    assert (delta == 0) == prefix(j, w)
    assert all(t[k] == z.index(j[k]) for k in b)
    sub = list(range(1, n + 1))
    ext = rel(tp, zp)
    for i, (x, y, h) in ids.items():
        assert ext[y] == (y + 1, h + 1, -y - 1)
        assert ext[h] == (h + 1, x + 1, -h - 1)
        assert ext[x] == (x + 1, y + 1, -z[i] - 1)
        sub.extend([0, z[i] + 1, 0])
    mapped = [
        reduce_word(sub[abs(v) - 1] * (1 if v > 0 else -1) for v in word)
        for word in ext
    ]
    assert mapped == list(map(reduce_word, rel(t, z, pins))) + [()] * (3 * r)
    stats["checked"] += 1
    stats["equal"] += delta == 0
    stats["whole"] += u > 0
    stats["adjacent"] += any(a[i] in b and a[i] != i for i in b)
    if mul(t, t) == inv(t):
        good = all(
            not (vs := set(v) & b) or len(v) % 2 and len(vs) == 1 for v in cycles(a)
        )
        assert bool(good) == (delta == 0)
        stats["cubic"] += 1


def main():
    stats = Counter()
    for n in range(1, 5):
        for t in permutations(range(n)):
            for z in permutations(range(n)):
                for k in range(1 << n):
                    check(t, z, {i for i in range(n) if k >> i & 1}, stats)
    rng = Random(12503)
    for n in (5, 7, 10, 13, 23):
        for _ in range(130):
            t, z = [tuple(rng.sample(range(n), n)) for _ in range(2)]
            check(t, z, {i for i in range(n) if rng.randrange(2)}, stats)
    from verify_factorial_order_three_pins import build

    for m in range(1, 12):
        y, z, t, pins, *_ = build(
            tuple(range(1, 2 * m)) + (0,), tuple(reversed(range(m)))
        )
        tp, zp, _ = complete(t, z, pins)
        dp = mul(tp, zp, inv(tp), inv(tp))
        assert defect(y, z) == 0 and defect(inv(dp), zp) == 2 * m
    print(dict(stats))


if __name__ == "__main__":
    main()
