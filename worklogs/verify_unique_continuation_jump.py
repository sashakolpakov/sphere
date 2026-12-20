"""Verify the commutator substitution and the incidence criterion for a jump."""

from functools import cache
from itertools import permutations
from random import Random

from verify_double_coset_paths import (
    assignments,
    clock,
    cycles,
    g,
    inv,
    jump,
    mixed,
    mul,
    perm,
)


def reduce_word(w):
    ans = []
    for a in w:
        if ans and ans[-1] == -a:
            ans.pop()
        else:
            ans.append(a)
    return ans


def inverse(w):
    return [-i for i in w[::-1]]


def rho(w):
    return dict(zip(inverse(w)[::-1], w[1:] + w[:1]))


def test(w):
    m = len(w)
    r = rho(w)
    p = w[0]
    seen = set()
    while p not in seen:
        seen.add(p)
        p = r[p]
    if len(seen) != m:
        return 0
    a = w[0]
    j = w.index(-a)
    k = next(i for i in range(1, j) if w.index(-w[i]) > j)
    b = w[k]
    l = w.index(-b)
    u = w[1:k]
    v = w[k + 1 : j]
    x = w[j + 1 : l]
    y = w[l + 1 :]
    p = [a] + inverse(v) + inverse(x)
    q = x + v + u + [b] + inverse(x)
    rest = x + v + u + y
    assert reduce_word(p + q + inverse(p) + inverse(q) + rest) == w
    if rest:
        rr = rho(rest)
        for t in rest:
            s = r[t]
            while s not in rr:
                s = r[s]
            assert rr[t] == s
        assert test(rest)
    return 1


def onto(a, b):
    t, left, right, _ = jump(a, b)

    def labels(z):
        return [next(j for j, row in enumerate(cycles(z)) if i in row) for i in a]

    l, r = labels(a), labels(mul(clock(len(a)), a))
    c = labels(t)
    edges = list(a)
    while True:
        pair = next(
            (
                (i, j)
                for i in edges
                for j in edges
                if i < j and c[i] == c[j] and (l[i] == l[j] or r[i] == r[j])
            ),
            None,
        )
        if pair is None:
            break
        i, j = pair
        edges.remove(j)
        for u in [l, r]:
            src, dst = u[j], u[i]
            for k in a:
                if u[k] == src:
                    u[k] = dst
    return (
        len(edges) == len(set(c))
        and len(set(l)) == len(left)
        and len(set(r)) == len(right)
    )


@cache
def shortest(a, b):
    if a == b:
        return True
    t = mul(inv(b), a)
    for row in cycles(t):
        for i in row:
            for j in row:
                if i < j:
                    u = mul(a, perm(len(a), (i, j)))
                    if g(u) == g(a) and shortest(u, b):
                        return True
    return False


def check():
    rng = Random(17818)
    total = 0
    for genus in range(1, 13):
        w = [j for i in range(1, 2 * genus + 1) for j in (i, -i)]
        for _ in range(500):
            rng.shuffle(w)
            total += test(w)
    assert total > 600
    for n in [3, 4, 5]:
        for a in permutations(range(n)):
            for b in permutations(range(n)):
                if g(a) != g(b):
                    continue
                t, _, _, loss = jump(a, b)
                if loss:
                    continue
                good = onto(a, b)
                assert good == shortest(a, b)
                if good and n < 5:
                    for x in assignments(a):
                        assert sum(mixed(t, x, y) for y in assignments(b)) == 1
    print(
        "Checked commutator substitutions, free-group folds, shortest paths and S3 uniqueness."
    )


if __name__ == "__main__":
    check()
