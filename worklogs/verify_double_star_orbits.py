"""Verify the double-star reduction against literal returns in the free mother."""

from itertools import permutations
from random import Random

from verify_five_directed_returns import parts, plane
from verify_six_step_centralizer import lift, short
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive
from verify_universal_slot_lifts import PAIR, TABLE, defect, family, substitute


def assert_pair(a, u):
    assert transitive(a, u) and plane(a, u)


def rows(a, u, v, root):
    vi = inv(v)
    names = {i: k for k, c in enumerate(parts(a), 1) for i in c}
    z = [[j for i in c for j in (names[i], -names[vi[i]])] for c in parts(mul(u, vi))]
    return z + [[names[root]]]


def normalize(a, u, v):
    n = len(a)
    fixed = next((i for i in range(n) if a[i] == i), None)
    old = rows(a, u, v, 0 if fixed is None else fixed)
    if fixed is None:
        switch = perm(n + 1, (0, n))
        a = a + (n,)
        u, v = [mul(g + (n,), switch) for g in (u, v)]
        fixed = n
        n += 1
    for i in range(n):
        if i != fixed and a[i] == i:
            h = len(a)
            a = mul(a + (h,), perm(h + 1, (i, h)))
            u, v = u + (h,), v + (h,)
    assert_pair(a, u)
    assert_pair(a, v)
    new = rows(a, u, v, fixed)
    # First occurrence numbers of cycles are preserved by the extensions.
    names = [(k + 1,) for k in range(cycles(a))]
    size = max(abs(j) for c in old for j in c)
    if len(names) > size:
        names[-1] = (1,)
    assert substitute(new, names) == substitute(old, [(i + 1,) for i in range(size)])
    return a, u, v, fixed


def filler(a, u):
    p = perm(len(a))
    for i, j in enumerate(a):
        if i < j and all(i not in c or j not in c for c in parts(p, u)):
            p = mul(p, perm(len(a), (i, j)))
    assert transitive(p, u) and cycles(p) + cycles(u) == len(a) + 1
    return p


def extend(g, indices, m):
    t = list(range(m))
    for i, j in enumerate(g):
        t[indices[i]] = indices[j]
    return tuple(t)


def check(a, u, w, root, s):
    n = len(a)
    m = 2 * n - 1
    assert a[root] == s[root] == root and mul(s, a) == mul(a, s)
    p, q = filler(a, u), filler(a, w)
    first = list(range(n))
    second = [root if i == root else n + i - (i > root) for i in range(n)]

    def join(g, h):
        return mul(extend(g, first, m), extend(h, second, m))

    x, left, right = join(a, a), join(u, q), join(p, w)
    t = perm(m, *[(i, second[s[i]]) for i in first if i != root])
    assert all(second[s[i]] == t[i] for i in first)
    assert mul(t, x) == mul(x, t)
    assert all(len(c) == (1 if root in c else 4) for c in parts(x, t))
    l, h, j = mul(right, inv(left)), inv(left), mul(x, inv(left))
    assert cycles(l) == 1
    for g in (h, j):
        assert cycles(g) + cycles(mul(l, inv(g))) == m + 1
    v = mul(inv(s), w, s)
    original = rows(a, u, v, root)
    small = nullity((perm(cycles(a)),), original)
    assert small == defect((a, u, v), TABLE)
    args = x, t, left, right
    assert small == defect(lift(*args), PAIR[6])
    pos, diff = short(*args)
    letter = {i: k for k, c in enumerate(parts(a), 1) for i in c}
    # Express each second-side letter as the partner's inverse.
    table = [(letter[i],) if i < n else (-letter[t[i]],) for i, *rest in parts(x)]
    assert substitute(pos + diff, table) == family(original)
    assert substitute(pos, table) == family([original[-1]])


def main():
    rng = Random(1342)
    count = 0
    for n in range(1, 8):
        for split in range(n // 2 + 1):
            a = perm(n, *[(2 * i, 2 * i + 1) for i in range(split)])
            pool = [
                g for g in permutations(range(n)) if transitive(a, g) and plane(a, g)
            ]
            for _ in range(12):
                u, w = rng.choices(pool, k=2)
                b, l, r, root = normalize(a, u, w)
                t = list(range(len(b)))
                pairs = [c for c in parts(b) if len(c) == 2]
                for source, target in zip(pairs, rng.sample(pairs, len(pairs))):
                    i, j = source
                    t[i], t[j] = rng.sample(target, 2)
                check(b, l, r, root, tuple(t))
                count += 1
    print(
        "Singleton changes, spanning trees, four-element orbits and signed returns",
        count,
    )


if __name__ == "__main__":
    main()
