"""Verify the signed product and deletion of all sites unused by both factors."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_common_runs import keep
from verify_residue_complements import inv, mul, prefix
from verify_reversing_tight_prefix import acceptable, connected_plane
from verify_two_hub_rotations import c, cyc, o, orbs


def columns(p, a):
    blocks = orbs(p, a)
    out = []
    cycles = orbs(p)
    for b in blocks:
        ids = [i for i, v in enumerate(cycles) if v[0] in b]
        for j in ids[1:]:
            out.append([(i == j) - (i == ids[0]) for i in range(1, len(cycles))])
    return out


def det(p, a, b):
    mat = columns(p, a) + columns(p, b)
    s = c(p) - 1
    if len(mat) != s:
        return 0
    sign = 1
    for i in range(s):
        j = next((j for j in range(i, s) if mat[j][i]), None)
        if j is None:
            return 0
        if i != j:
            mat[i], mat[j] = mat[j], mat[i]
            sign = -sign
        assert abs(mat[i][i]) == 1
        sign *= mat[i][i]
        for j in range(i + 1, s):
            w = mat[j][i] * mat[i][i]
            mat[j] = [x - w * y for x, y in zip(mat[j], mat[i], strict=True)]
    return sign


def support(a):
    return [i for i, j in enumerate(a) if i != j]


def restrict(ps, s):
    return tuple(keep(p, s) for p in ps)


def verify(u, v, a, b, stats):
    k = c(u) + c(v) - 2
    sgn = det(u, a, b) * det(v, a, b)
    assert bool(sgn) == all(
        o(p, a, b) == 1 and o(p, a) + o(p, b) == c(p) + 1 for p in (u, v)
    )
    stats[sgn] += 1
    if not sgn or not k:
        return
    s = sorted(set(support(a) + support(b)))
    assert k < len(s) <= 2 * k
    stats["deletions"] += len(u) - len(s)
    p, q, r, w = restrict((u, v, a, b), s)
    assert connected_plane(p, q)
    for old, new in ((a, r), (b, w)):
        assert acceptable(p, q, new)
        if support(old):
            assert restrict((u, v, old), support(old)) == restrict(
                (p, q, new), support(new)
            )
    x, y, z = (mul(h, inv(r)) for h in (p, q, w))
    assert len(z) - c(z) == k and len(support(z)) == len(z)
    assert prefix(r, inv(z)) and mul(z, r) == w
    assert (mul(x, r), mul(y, r)) == (p, q)
    assert c(x) + c(y) + c(z) == len(s) + 2
    assert all(connected_plane(h, g) for h, g in ((x, y), (y, z), (z, x)))


def main():
    stats = Counter()
    rng = Random(334)
    for n in range(2, 5):
        ps = list(permutations(range(n)))
        for _ in range(35):
            u, v = rng.choice(ps), rng.choice(ps)
            if not connected_plane(u, v):
                continue
            opts = [w for w in ps if acceptable(u, v, w)]
            for a, b in product(opts, repeat=2):
                verify(u, v, a, b, stats)
    for n in range(3, 10):
        # The same two moving ends in successively larger common cycles.
        u = cyc(n, tuple(range(n)))
        v = cyc(n, tuple(range(1, n)))
        a = cyc(n, (0, n - 1))
        b = tuple(range(n))
        assert connected_plane(u, v) and acceptable(u, v, a) and acceptable(u, v, b)
        verify(u, v, a, b, stats)
    print(dict(stats))
    assert stats[-1] and stats[1] and stats["deletions"]


if __name__ == "__main__":
    main()
