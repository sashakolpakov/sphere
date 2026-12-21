"""Use worklogs on PYTHONPATH. All products are rightmost first."""

from collections import Counter
from random import Random

from verify_signed_dual_pair import (
    components,
    count,
    cycle_names,
    inv,
    mul,
    rank,
    signed_words,
)


def reverse(word):
    return tuple(-j for j in reversed(word))


def free(*words):
    result = []
    for w in words:
        for j in w:
            if result and result[-1] == -j:
                result.pop()
            else:
                result.append(j)
    return tuple(result)


def canonical(w):
    return min(v[j:] + v[:j] for v in (w, reverse(w)) for j in range(len(v)))


def path(n):
    assert n % 2
    b = tuple(i if i == n - 1 else i ^ 1 for i in range(n))
    r = tuple(i if i == 0 else i + 1 if i % 2 else i - 1 for i in range(n))
    assert count(mul(b, r)) == 1
    return b, r


def check(j, stats, reflection=False):
    n = len(j)
    m = n // 2
    b, r = path(n)
    ji = inv(j)
    p = mul(ji, r, ji)
    p2 = mul(j, p, ji)
    assert p2 == mul(r, ji, ji)
    a = mul(j, b, ji)
    k = a + tuple(n + i for i in b)
    d = tuple(n + i for i in mul(j, p)) + j
    swap = tuple((n + i) % (2 * n) for i in range(2 * n))
    swap2 = mul(d, swap, inv(d))
    assert swap2[:n] == tuple(n + i for i in p2)
    g = mul(swap, k, swap2)
    f = mul(g, d)
    assert g == mul(b, p2) + tuple(n + i for i in mul(j, b, inv(p), ji))
    assert count(k) == n + 1
    assert count(g) == count(mul(p, b)) + count(mul(p2, b))
    kd = mul(k, d)
    assert f == mul(swap, kd, swap)
    assert mul(d, d)[n:] == tuple(n + i for i in r)
    assert mul(kd, kd)[n:] == tuple(n + i for i in mul(b, r, b))
    assert count(d) + count(f) == n + 1
    assert len(list(components(k, d))) == 1

    # Independently eliminate the negative labels along the path.
    w = [(i // 2 + 1,) for i in range(n)]
    v = [None] * n
    v[0] = ()
    for i in range(1, n):
        if i % 2:
            v[i] = v[i - 1]
        else:
            left = i - 1
            v[i] = free(v[left], reverse(w[left]), reverse(w[j[left]]))
    u = [free(v[i], reverse(w[i])) for i in range(n)]
    labels = [u[ji[i]] for i in range(n)] + v
    assert all(labels[k[i]] == labels[i] for i in range(2 * n))
    words = []
    for i in range(n):
        x = n + i
        y = swap[x]
        term = free(reverse(labels[x]), labels[d[x]], reverse(labels[d[y]]), labels[y])
        q = ji[i]
        if q % 2:
            assert not term
        else:
            expected = w[j[q]] + w[q]
            if q:
                expected += w[j[q - 1]] + w[q - 1]
            assert canonical(term) == canonical(expected)
            words.append(expected)
    assert len(words) == m + 1
    rows = [[word.count(i + 1) for i in range(m + 1)] for word in words]
    # Compare the rank against the original rows including failed inputs.
    z = cycle_names(k)
    raw = []
    for i, t in signed_words(swap):
        row = [0] * (2 * n)
        for v0, sgn in [(i, 1), (d[i], -1), (t, -1), (d[t], 1)]:
            row[z[v0]] += sgn
        raw.append(row)
    for prime in [2, 3, 101]:
        assert rank(raw, prime) == m + rank(rows, prime)
    for part in components(g, d):
        h = [int(i in part) for i in range(2 * n)]
        u0 = [h[i] - h[swap[i]] for i in range(2 * n)]
        for i in range(2 * n):
            assert u0[inv(d)[i]] == h[i] - h[swap[k[i]]]
        coeff = [u0[i] for i in range(n)]
        assert all(
            sum(t * row[i] for t, row in zip(coeff, raw, strict=True)) == 0
            for i in range(2 * n)
        )
    if rank(raw, 101) == n:
        stats["rank_full"] += 1
        assert len(list(components(k, swap, swap2))) == len(list(components(g, d))) == 1
    if count(g) == n + 1:
        stats["cycle_test"] += 1
    if reflection:
        assert p == b and p2 == r and count(g) == n + 1
        assert rank(raw, 101) == n and rank(raw, 2) == n - 1
        stats["reflection"] += 1
    stats["checked"] += 1


if __name__ == "__main__":
    rng = Random(3256)
    stats = Counter()
    for m in (0, 1, 2, 3, 5, 8, 13, 21):
        n = 2 * m + 1
        check(tuple(reversed(range(n))), stats, True)
        perm = list(range(n))
        for _ in range(8):
            rng.shuffle(perm)
            check(tuple(perm), stats)
    print(stats)
