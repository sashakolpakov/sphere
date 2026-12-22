"""Check rotations of the three generators, the free product and incidence rank."""

from collections import Counter
from itertools import combinations, product
from random import Random

from verify_basis_pinned import SYM, accepts, components, independent, joined, returns
from verify_two_hub_rotations import c, inv, mul, o, orbs, plane


def det(words, size):
    M = [[w.count(i) for i in range(size)] for w in words]
    assert len(M) == size
    pivot = 1
    for i in range(size):
        h = next((j for j in range(i, size) if M[j][i]), None)
        if h is None:
            return 0
        M[i], M[h] = M[h], M[i]
        t = M[i][i]
        for j in range(i + 1, size):
            for k in range(i + 1, size):
                v = t * M[j][k] - M[j][i] * M[i][k]
                assert v % pivot == 0
                M[j][k] = v // pivot
        pivot = t
    return abs(pivot)


def cyclic(w):
    return min((w[i:] + w[:i] for i in range(len(w))), default=())


def check(a, W, stats, types=None):
    h = len(a)
    q = c(a)
    assert h == 3 * q - 2
    B = mul(inv(W), a, W)
    C = mul(W, a, inv(W))
    for p, r in combinations((a, B, C), 2):
        assert o(p, r) == 1 and plane(p, r) and c(mul(p, inv(r))) == q
    labels = components(orbs(a))
    pin = next(i for i in range(h) if W[i] == i)
    O = labels[pin]
    pinned = [tuple(labels[i] for i in w) for w in orbs(W)]
    assert independent(pinned)
    tri = [(labels[i], q + labels[W[i]], 2 * q + labels[W[W[i]]]) for i in range(h)]
    assert independent(tri)
    assert det(tri + [(O,), (q + O,)], 3 * q) % 3
    left = mul(inv(a), B)
    right = mul(inv(a), C)
    assert o(left, right) == 1 and plane(left, right)
    stats["square"] += 1
    if types is None:
        return
    assert all(types[W[i]] == (types[i] + 1) % 3 for i in types)
    t = {labels[i]: types[i] for i in types if labels[i] != O}
    assert all(types[i] == t[labels[i]] for i in types if labels[i] != O)
    rows = Counter()
    for w in tri:
        v = tuple((t[i % q] - i // q) % 3 for i in w if i % q != O)
        if v:
            assert len(set(v)) == 1
            rows[v[0], cyclic(tuple(i % q for i in w if i % q != O))] += 1
    target = Counter(
        (j, cyclic(tuple(i for i in w if i != O)))
        for w in pinned
        if any(i != O for i in w)
        for j in range(3)
    )
    assert rows == target
    assert det(tri + [(O,), (q + O,)], 3 * q) == det(pinned, q) ** 3
    stats["phases"] += 1
    if q > 4 and det(pinned, q) == 1:
        return
    # Integrate the A,B lists with one potential pinned. Count surviving C words.
    z = components(orbs(mul(B, inv(a))))
    choices = 0
    original = 0
    for vals in product(SYM, repeat=q - 1):
        g = (SYM[0],) + vals
        x = [mul(inv(g[z[i]]), g[z[a[i]]]) for i in range(h)]
        assert accepts(orbs(a) + orbs(B), x)
        choices += accepts(orbs(C), x)
        y = vals[:O] + (SYM[0],) + vals[O:]
        original += accepts(pinned, y)
        stats["S3 assignments"] += 1
    assert choices == original**3
    if original > 1:
        stats["nontrivial"] += 1


def main():
    stats = Counter()
    rng = Random(29)
    for n in range(1, 8):
        T = tuple(range(1, n)) + (0,)
        for _ in range(9):
            while True:
                P = tuple(rng.sample(range(n), n))
                if plane(P, T):
                    break
            a, w = joined(T, T, P)
            lab = components(orbs(a))
            for selected in combinations(orbs(w), c(a)):
                if not independent([tuple(lab[i] for i in row) for row in selected]):
                    continue
                keep = sorted(i for row in selected for i in row)
                types = {j: i // n for j, i in enumerate(keep) if i < 3 * n}
                check(returns(a, keep), returns(w, keep), stats, types)
    # One small family with nontrivial pinned group: projected edge partition
    # of a complementary triple of matchings of four names.
    a, w = joined((2, 3, 0, 1), (3, 2, 1, 0), (1, 0, 3, 2))
    check(a, w, stats, {i: i // 4 for i in range(12)})
    for n in range(4):
        h = 3 * n + 1
        w = tuple(i - i % 3 + (i + 1) % 3 for i in range(3 * n)) + (3 * n,)
        for _ in range(240):
            a = tuple(rng.sample(range(h), h))
            b = mul(inv(w), a, w)
            if c(a) != n + 1 or o(a, b) != 1 or not plane(a, b):
                continue
            labels = components(orbs(a))
            if independent([tuple(labels[i] for i in row) for row in orbs(w)]):
                check(a, w, stats)
    assert stats["S3 assignments"] and stats["square"] > stats["phases"]
    assert stats["nontrivial"]
    print(stats)


if __name__ == "__main__":
    main()
