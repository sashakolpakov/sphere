"""Test cubic selection, noncommutative comparisons and unmarked recovery."""

from collections import Counter
from functools import cache
from itertools import combinations, product
from random import Random

from verify_basis_pinned import SYM, accepts, components, independent, joined, returns
from verify_two_hub_rotations import c, inv, mul, o, orbs, plane


@cache
def matchings(n):
    if n == 0:
        return ((),)
    out = []
    for j in range(1, n, 2):
        for L in matchings(j - 1):
            for R in matchings(n - j - 1):
                out.append(
                    (j,) + tuple(1 + i for i in L) + (0,) + tuple(j + 1 + i for i in R)
                )
    return tuple(out)


def options(parts):
    for choice in product(*(matchings(2 * len(row)) for row in parts)):
        R = [None] * sum(map(len, parts))
        for row, pairs in zip(parts, choice):
            for j, i in enumerate(row):
                mate = pairs[2 * j + 1]
                assert mate % 2 == 0
                R[i] = row[mate // 2]
        yield tuple(R)


def choose(a, w, stats):
    k = c(a) - 1
    for R in options(orbs(a)):
        P = mul(a, inv(R))
        stats["selections tried"] += 1
        assert c(P) + c(R) == len(a) + c(a)
        if c(R) == len(a) - k and o(w, R) == o(w, P) == 1:
            return R
    raise AssertionError("no simultaneous selection")


def expand(a, w, R):
    n = len(a)
    z = 3 * n
    u = [None] * z + [z]
    v = [j * n + w[i] for j in range(3) for i in range(n)] + [z]
    for i in range(n):
        u[2 * n + i], u[a[i]], u[n + R[i]] = a[i], n + R[i], 2 * n + i
    j = next(i for i in range(n) if w[i] == i)
    v[j], v[n + j], v[z] = n + j, z, j
    return tuple(u), tuple(v)


def inverse(U, V, stats):
    n = (len(U) - 1) // 3
    z = next(i for i in range(len(U)) if U[i] == i)
    root = V[z]
    V = list(V)
    for i in (z, V[z], V[V[z]]):
        V[i] = i
    copy = {root: 0}
    queue = [root]
    for i in queue:
        for x, color in [(U[i], (copy[i] + 1) % 3), (V[i], copy[i])]:
            if x not in copy:
                copy[x] = color
                queue.append(x)
            assert copy[x] == color
    assert z not in copy and len(copy) == 3 * n
    words = orbs(V)
    b = components(words)

    def pair(j):
        src = [i for i in copy if copy[i] == j]
        arrows = {i: next(x for x in (U[i], U[U[i]]) if copy[x] == j + 1) for i in src}
        ans = {}
        while arrows:
            mult = Counter((b[i], b[t]) for i, t in arrows.items())
            pair = next((p for p in sorted(mult) if mult[p] >= 2), None)
            if pair is None:
                assert len(arrows) == 1
                pair = next(iter(mult))
            x, y = map(words.__getitem__, pair)
            assert len(x) == len(y)
            # Any surviving arrow between the paired words forces the shift.
            shifts = {
                (y.index(arrows[r]) - i) % len(y)
                for i, r in enumerate(x)
                if arrows[r] in y
            }
            assert len(shifts) == 1
            t = shifts.pop()
            stitch = {y[(i + t) % len(y)]: s for i, s in enumerate(x)}
            ans.update({s: i for i, s in stitch.items()})
            new = {}
            for i in sorted(set(arrows) - set(x)):
                h = arrows[i]
                while h in stitch:
                    h = arrows[stitch[h]]
                new[i] = h
            arrows = new
            stats["bypassed words"] += 1
        return ans

    left, right = pair(0), pair(1)
    assert len(left) == len(right) == n
    return {i: U[right[left[i]]] for i in left}, {i: V[i] for i in left}


def check(a, w, stats, rng):
    labels = components(orbs(a))
    roots = components(orbs(w))
    assert independent([tuple(labels[i] for i in row) for row in orbs(w)])
    assert o(a, mul(inv(w), a, w)) == 1 and plane(a, mul(inv(w), a, w))
    # All subset ranks, via the image graph of role differences.
    rows = orbs(a)
    q = len(rows)
    for mask in range(1 << q):
        p = list(range(q))

        def find(x, p=p):
            while p[x] != x:
                x = p[x]
            return x

        target = 0
        for j, row in enumerate(rows):
            if mask >> j & 1:
                target += len(row) - 1
                for i in row:
                    p[find(roots[i])] = find(roots[a[i]])
        assert 2 * (q - len({find(x) for x in p})) >= target
        stats["subset ranks"] += 1

    R = choose(a, w, stats)
    U, V = expand(a, w, R)
    n = len(a)
    P = mul(a, inv(R))
    Q = w
    G = mul(inv(P), Q, P)
    H = mul(R, Q, inv(R))
    A = mul(inv(Q), G)
    D = mul(inv(Q), H)
    assert o(A, D) == 1 and c(A) == c(D) == c(mul(inv(A), D)) == q
    assert all(o(X, Y) == 1 and plane(X, Y) for X, Y in [(Q, G), (G, H), (H, Q)])
    assert c(P) + c(mul(A, inv(P))) == n + q
    assert c(R) + c(mul(D, R)) == n + q
    assert independent([tuple(components(orbs(a))[i] for i in row) for row in orbs(Q)])
    names = components(orbs(U))
    word = lambda i: names[i + n]
    assert all(
        names[i] == word(mul(R, inv(a))[i]) and names[2 * n + i] == word(R[i])
        for i in range(n)
    )
    assert all(
        word(G[mul(R, inv(a))[i]]) == names[Q[i]]
        and word(H[R[i]]) == names[2 * n + Q[i]]
        for i in range(n)
    )
    B = mul(inv(V), U, V)
    assert c(U) == c(V) == n + 1 and len(U) == 3 * n + 1
    assert o(U, B) == 1 and c(mul(U, inv(B))) == n + 1
    assert o(U, V) == 1
    assert sorted(map(len, orbs(U))) == sorted(map(len, orbs(V))) == [1] + [3] * n
    assert independent([tuple(components(orbs(U))[i] for i in row) for row in orbs(V)])
    # Compare actual words and remove known equalities in both trees.
    s = components(orbs(U))
    p = list(range(n + 1))

    def find(x):
        while p[x] != x:
            x = p[x]
        return x

    while True:
        progress = False
        for row in orbs(w):
            if len(row) == 1:
                continue
            for j in range(2):
                pairs = [(find(s[j * n + i]), find(s[j * n + i + n])) for i in row]
                unknown = [(u, v) for u, v in pairs if u != v]
                if len(unknown) == 1:
                    a1, b1 = unknown[0]
                    p[a1] = b1
                    progress = True
        if not progress:
            break
    for i in range(n):
        assert find(s[i]) == find(s[n + i]) == find(s[2 * n + i]) == find(s[a[i]])
    assert len({find(i) for i in range(n + 1)}) == q + 1
    # A noncommutative assignment extends exactly by the eliminated letter.
    if q <= 4:
        pin = next(i for i in range(n) if w[i] == i)
        for assignment in product(SYM, repeat=q):
            y = [assignment[labels[i]] for i in range(n)]
            z = inv(mul(y[pin], y[pin]))
            assert accepts(orbs(w), y) == accepts(orbs(V), y * 3 + [z])
            stats["S3 assignments"] += 1
    f = tuple(rng.sample(range(len(U)), len(U)))
    a1, w1 = inverse(
        mul(f, U, inv(f)),
        mul(f, V, inv(f)),
        stats,
    )
    assert all(a1[f[i]] == f[a[i]] and w1[f[i]] == f[w[i]] for i in range(n))
    stats["expansions"] += 1


def main():
    stats = Counter()
    rng = Random(229)
    check((0,), (0,), stats, rng)
    check(*joined((2, 3, 0, 1), (3, 2, 1, 0), (1, 0, 3, 2)), stats, rng)
    for n in range(1, 7):
        t = tuple(range(1, n)) + (0,)
        done = set()
        for _ in range(100):
            A, B, C = (tuple(rng.sample(range(n), n)) for _ in range(3))
            if any(
                o(f, g) != 1 or not plane(f, g) for f, g in ((A, B), (B, C), (C, A))
            ):
                A, B = t, t
                if not plane(A, C):
                    continue
            a, w = joined(A, B, C)
            labels = components(orbs(a))
            for selected in combinations(orbs(w), c(a)):
                if not independent([tuple(labels[i] for i in row) for row in selected]):
                    continue
                keep = sorted(i for row in selected for i in row)
                key = returns(a, keep), returns(w, keep)
                if key not in done:
                    check(*key, stats, rng)
                    done.add(key)
                if len(done) >= 14:
                    break
            if len(done) >= 14:
                break
    print(stats)


if __name__ == "__main__":
    main()
