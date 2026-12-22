"""Verify the two-coefficient surgery on all first-letter deletions."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_nine_block_repair import lift
from verify_order_three_twisted_square import defect
from verify_restored_targets import induced, reduce_word, rel
from verify_signed_dual_pair import rank
from verify_two_hub_rotations import c, inv, o
from verify_two_name_targets import coeff


def first(t, z, rows):
    tp = list(t)
    zp = list(z)
    for i in sorted(rows):
        j = len(tp)
        tp[i] = j
        tp.extend([j + 1, t[i]])
        zp[i] = j + 1
        zp.extend([j, z[i]])
    return tuple(tp), tuple(zp)


def check(t, z, p, stats):
    n = len(t)
    d, _ = coeff(t, z)
    tp, zp = first(t, z, p)
    dp, _ = coeff(tp, zp)
    assert induced(tp, n) == t and induced(zp, n) == z
    assert c(dp) == c(d) + len(p) and c(zp) == c(z) + len(p)
    sub = list(range(1, n + 1))
    name = list(range(n))
    out = rel(tp, zp)
    for i in sorted(p):
        a = len(sub)
        b = a + 1
        sub.extend([-i - 1, 0])
        assert out[i] == (i + 1, a + 1, -b - 1)
        assert out[a] == (a + 1, b + 1, -a - 1)
        assert out[b] == (b + 1, t[i] + 1, -z[i] - 1)
        name[t[i]] = a
        assert dp[t[i]] == b and dp[b] == t[i] and zp[i] == b
    assert all(dp[name[j]] == name[d[j]] for j in range(n))
    keep = induced(dp, n)
    s = {t[i] for i in p}
    for i in range(n):
        j = d[i]
        if i in s:
            assert keep[i] == i
        else:
            while j in s:
                j = d[j]
            assert keep[i] == j
    mapped = [
        reduce_word((1 if j > 0 else -1) * sub[abs(j) - 1] for j in row) for row in out
    ]
    for i, r in enumerate(rel(t, z)):
        if i in p:
            assert not mapped[i] and not mapped[zp[i] - 1]
            assert mapped[zp[i]] == reduce_word(r[1:])
        else:
            assert mapped[i] == reduce_word(r)
    stats["tested"] += 1
    if o(zp, dp) == 1 and not defect(inv(dp), zp):
        stats["connected equality"] += 1
        stats["positive old deficit"] += int(defect(inv(d), z) > 0)


def blocks(pi, p):
    t, z, _ = lift(pi)
    n = len(t)
    m = len(pi)
    rows = [
        [int(i == j and i not in p) + int(t[i] == j) - int(z[i] == j) for j in range(n)]
        for i in range(n)
    ]
    if rank(rows, 2) != n:
        return
    assert (
        set(range(4 * m, 5 * m))
        <= p
        <= set(range(4 * m, 5 * m)) | set(range(7 * m, 9 * m))
    )
    tp, zp = first(t, z, p)
    dp, _ = coeff(tp, zp)
    k = induced(dp, n)
    assert o(z, k) == 1 + len(set(range(7 * m, 8 * m)) & p)
    assert all(dp[zp[4 * m + i]] == 6 * m + pi[i] for i in range(m))


def main():
    stats = Counter()
    for n in range(1, 5):
        for t in permutations(range(n)):
            for z in permutations(range(n)):
                for b in range(1 << n):
                    check(t, z, {i for i in range(n) if b >> i & 1}, stats)
    for b in range(512):
        blocks((0,), {i for i in range(9) if b >> i & 1})
    rng = Random(5998)
    for m in range(2, 6):
        for _ in range(80):
            pi = tuple(rng.sample(range(m), m))
            p = set(range(4 * m, 5 * m)) | {
                i for i in range(7 * m, 9 * m) if rng.randrange(2)
            }
            blocks(pi, p)
            blocks(pi, p ^ {rng.randrange(7 * m)})
    print(dict(stats))


if __name__ == "__main__":
    main()
