"""Cut identities and dyadic records in both cubic readings."""

from collections import Counter
from itertools import product
from math import sqrt
from random import Random

from verify_relative_involutions import (
    binary_rank,
    components,
    compose,
    cycles,
    inverse,
    mixed,
)

stats = Counter()
rng = Random(990)


def split(part, y, z):
    ordered = sorted(part)
    mid = len(part) // 2

    def cost(p):
        return sum((i in p) != (j in p) for w in (y, z) for i, j in enumerate(w))

    options = []
    for _ in range(12):
        a = set(ordered[:mid])
        b = part - a
        options.append((max(cost(a), cost(b)), a, b))
        rng.shuffle(ordered)
    return min(options, key=lambda x: x[0])[1:]


def matrix(k, z):
    return [(1 << i) ^ (1 << k[i]) ^ (1 << z[i]) for i in range(len(k))]


def apply(rows, x):
    return sum(1 << i for i, r in enumerate(rows) if (r & x).bit_count() % 2)


def check_cut(part, y, z, k, rows):

    def grad(p):
        return sum(1 << i for i, t in enumerate(p) if (i in part) != (t in part))

    x = grad(k)
    gy, gz = grad(y), grad(z)
    rhs = gz ^ sum(1 << i for i, t in enumerate(compose(k, z)) if gy >> t & 1)
    assert apply(rows, x) == rhs
    b = gy.bit_count() + gz.bit_count()
    assert rhs.bit_count() <= b
    assert x.bit_count() <= 2 * len(part)
    stats["cuts"] += 1
    return x, b


def check_subspace(parts, cuts, s, total, n, bound, rows):
    heavy = [j for j, x in enumerate(cuts) if x.bit_count() * 3 * n >= total * s]
    assert sum(cuts[j].bit_count() for j in heavy) >= total
    # Fixed-seed markings exercise the private-coordinate argument.
    for _ in range(1024):
        marked = {j for j in range(len(parts)) if rng.randrange(2)}
        good = []
        for j in heavy:
            if j not in marked:
                continue
            covered = 0
            for r in marked - {j}:
                covered |= cuts[r]
            t = cuts[j].bit_count()
            if 4 * (cuts[j] & ~covered).bit_count() >= t:
                good.append(cuts[j])
        if sum(x.bit_count() for x in good) * 6 >= total:
            break
    else:
        raise AssertionError("did not find a marking")
    assert len(good) * 16 * s >= total
    assert all(v.bit_count() <= 2 * s for v in good)
    for i, x in enumerate(good):
        covered = 0
        for j, v in enumerate(good):
            if i != j:
                covered |= v
        assert (x & ~covered).bit_count() * 4 >= x.bit_count()
    for mask in range(1, min(128, 1 << len(good))):
        x = 0
        for i, v in enumerate(good):
            if mask >> i & 1:
                x ^= v
        assert x.bit_count() * 12 * n >= total * s
        assert (
            apply(rows, x).bit_count() * total * sqrt(s)
            <= 12 * bound * n * x.bit_count() + 1e-9
        )
        stats["subspace sums"] += 1


def verify(y, z, k):
    n = len(k)
    assert len(list(components(y, z))) == 1
    assert sum(len(list(cycles(p))) for p in (y, z, compose(inverse(y), z))) == n + 2
    assert compose(k, k) == compose(y, k, z)
    assert binary_rank(k, z) == n
    rows = matrix(k, z)
    hierarchy = {}

    def cut_tree(u):
        if len(u) > 1:
            a, b = split(u, y, z)
            hierarchy[frozenset(u)] = a, b
            cut_tree(a)
            cut_tree(b)

    root = set(range(n))
    cut_tree(root)

    def parts(u, s):
        if len(u) <= s:
            yield u
            return
        for v in hierarchy[frozenset(u)]:
            yield from parts(v, s)

    levels = []
    price = n
    for j in range((n - 1).bit_length() + 1):
        s = 1 << j
        cells = list(parts(root, s))
        assert all(s < 3 * len(u) <= 3 * s for u in cells)
        level = {i: tuple(sorted(u)) for u in cells for i in u}
        levels.append(level)
        total = sum(level[i] != level[t] for i, t in enumerate(k))
        price += 2 * total
        checks = [check_cut(u, y, z, k, rows) for u in cells]
        cuts = [v for v, _ in checks]
        assert sum(v.bit_count() for v in cuts) == 2 * total
        # Each of these changed entries appears on at most two cuts.
        edits = [(1 << i) ^ (1 << z[i]) if i % 3 == 0 else 0 for i in range(n)]
        assert sum(apply(edits, v).bit_count() for v in cuts) <= 2 * sum(
            r.bit_count() for r in edits
        )
        bound = max(b / sqrt(len(u)) for u, (_, b) in zip(cells, checks))
        if total:
            check_subspace(cells, cuts, s, total, n, bound, rows)
    stream = ""
    for i, t in enumerate(k):
        j = next(j for j, lvl in enumerate(levels) if t in lvl[i])
        stream += "1" * j + "0"
        if j:
            stream += format(levels[j][i].index(t), f"0{j}b")
    assert len(stream) == price
    decoded = []
    for i in range(n):
        j = stream.index("0")
        p = int(stream[j + 1 : 2 * j + 1] or "0", 2)
        decoded.append(levels[j][i][p])
        stream = stream[2 * j + 1 :]
    assert not stream and decoded == list(k)
    stats["records"] += 1
    return rows


def both(y, z, k):
    a = verify(y, z, k)
    kp, zp = inverse(k), inverse(z)
    yp = compose(kp, kp, z, k)
    b = verify(yp, zp, kp)
    for i, j in product(range(len(k)), repeat=2):
        assert (a[i] >> j) & 1 == (b[j] >> i) & 1


def main():
    for m in (1, 2, 5, 10):
        for bits in ((0,) * m, (1,) * m, tuple(i % 2 for i in range(m))):
            _, y, z, k = mixed(bits)
            both(y, z, k)
    for n in (1, 2, 3, 9, 17):
        p = list(range(1, n)) + [0]
        both(list(range(n)), p, p)
    assert stats["subspace sums"] > 0
    print("Both cubic readings checked.", dict(stats))


if __name__ == "__main__":
    main()
