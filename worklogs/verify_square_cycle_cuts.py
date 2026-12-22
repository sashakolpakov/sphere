"""Cut and reconstruct permutation solutions of the universal twisted square."""

from collections import Counter
from functools import cache
from itertools import permutations
from random import Random

from verify_basis_pinned import returns
from verify_signed_dual_pair import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs

S3 = list(permutations(range(3)))
PROD = [[S3.index(mul(i, j)) for j in S3] for i in S3]
INV = [S3.index(inv(i)) for i in S3]


@cache
def hom(b, z):
    """Count assignments in S3 to x_i x_Di = x_Zi by forcing triples."""
    d = mul(b, z)
    rows = [(i, d[i], z[i]) for i in range(len(z))]

    def solve(val):
        changed = True
        while changed:
            changed = False
            for i, j, k in rows:
                a, u, v = val[i], val[j], val[k]
                if a >= 0 and u >= 0:
                    w = PROD[a][u]
                    if v >= 0 and v != w:
                        return 0
                    if v < 0:
                        val[k] = w
                        changed = True
                elif v >= 0 and a >= 0:
                    val[j] = PROD[INV[a]][v]
                    changed = True
                elif v >= 0 and u >= 0:
                    val[i] = PROD[v][INV[u]]
                    changed = True
        if -1 not in val:
            return 1
        h = val.index(-1)
        return sum(solve(val[:h] + [w] + val[h + 1 :]) for w in range(6))

    return solve([-1] * len(z))


def data(b, z):
    d = mul(b, z)
    y = mul(d, b, inv(d))
    return d, y, mul(inv(y), z)


def full(b, z):
    d = mul(b, z)
    return rank(
        [
            [int(j == i) + int(j == d[i]) - int(j == z[i]) for j in range(len(z))]
            for i in range(len(z))
        ],
        5,
    ) == len(z)


def equal(b, z):
    _, y, w = data(b, z)
    return c(y) + c(z) + c(w) == len(z) + 2 * o(b, z)


def support(b):
    return {i for i, j in enumerate(b) if i != j}


def parts(b, z):
    s = support(b)
    reach = {i: {i, b[i], z[i]} & s for i in s}
    for i in s:
        for j in s:
            if i in reach[j]:
                reach[j] |= reach[i]
    while s:
        i = min(s)
        group = {j for j in reach[i] if i in reach[j]}
        yield group
        s = s - group


def restrict(b, L):
    return tuple(j if i in L else i for i, j in enumerate(b))


def mask(b, z, blocks):
    inside = {i for L in blocks for i in L if z[i] in L}
    return support(b), inside, {b[z[i]] for i in inside}


def next_block(y, z, marks, known):
    """No membership or ground-truth permutation is available here."""
    s, inside, out = marks
    remaining = s - known.keys()
    near = {i: set() for i in remaining}
    pending = set()
    r = {j: j for j in out & remaining}
    for i in remaining:
        if i in inside:
            near[i].add(z[i])
            near[z[i]].add(i)
        elif z[i] in known:
            r[known[z[i]]] = i
        else:
            pending.add(i)
    for p in (y, inv(y)):
        for j, i in r.items():
            if p[j] in r:
                near[i].add(r[p[j]])
            else:
                pending.add(i)
    while remaining:
        L = {min(remaining)}
        stack = list(L)
        while stack:
            add = near[stack.pop()] - L
            stack.extend(add)
            L.update(add)
        if not L & pending:
            break
        remaining -= L
    assert remaining
    keep = sorted(L | {z[i] for i in L})
    rename = {j: j if j in out else z[i] for j, i in r.items() if i in L}
    assert len(rename) == len(L) == len(set(rename.values()))
    target = {v: rename[y[k]] for k, v in rename.items()}
    short_y = tuple(keep.index(target.get(i, i)) for i in keep)
    return L, keep, short_y, returns(z, keep)


def check(b, z, stats):
    d, y, w = data(b, z)
    if o(b, z) != 1 or not equal(b, z) or not full(b, z):
        return
    assert o(y, z) == 1 and mul(d, d) == mul(y, d, z)
    blocks = list(parts(b, z))
    if not blocks:
        return
    stats["roots"] += 1
    stats["multiple"] += len(blocks) > 1
    stats["long"] += any(len(v) > 2 for v in orbs(b))
    if len(b) <= 8:
        g = hom(b, z)
        assert hom(inv(b), inv(z)) == g
        stats["S3 tests"] += 1
        stats["nontrivial S3"] += g > 1
    marks = mask(b, z, blocks)
    known = {i: i for i in range(len(b)) if i not in marks[0]}
    alltrivial = True
    while len(known) < len(b):
        L, keep, short_y, short_z = next_block(y, z, marks, known)
        assert L in blocks
        local = returns(restrict(b, L), keep)
        assert data(local, short_z)[1] == short_y
        assert equal(local, short_z) and full(local, short_z)
        assert o(short_y, short_z) == 1 and len(list(parts(local, short_z))) == 1
        if len(b) <= 8:
            t = hom(local, short_z)
            alltrivial &= t == 1
            assert t <= g
        stats["blocks"] += 1
        stats["external"] += any(z[i] in known and z[i] != known[z[i]] for i in L)
        known.update({i: keep[local[keep.index(i)]] for i in L})
        a = restrict(b, known)
        q = mul(inv(a), b)
        assert support(q).isdisjoint({z[i] for i in support(a)})
        for v in (a, q):
            assert full(v, z) and equal(v, z)
        s = mul(inv(a), inv(z), inv(a), z, a)
        w1 = data(q, z)[2]
        assert mul(inv(a), w, a) == mul(w1, s)
        assert o(q, z, s) == 1 and c(w) == c(w1) + len(b) - c(a) - 2 * (o(q, z) - 1)
        stats["orbit split"] += o(q, z) > 1
    assert tuple(known[i] for i in range(len(b))) == b
    if len(b) <= 8:
        assert alltrivial == (g == 1)


def main():
    stats = Counter()
    z = cyc(6, (0, 1, 3, 4, 2, 5))
    a, q = cyc(6, (3, 5)), cyc(6, (1, 2))
    assert equal(a, z) and equal(q, z) and not equal(mul(a, q), z)
    assert c(data(mul(a, q), z)[2]) + c(z) + c(mul(a, q)) == 6
    rng = Random(27563)
    for n in range(3, 13):
        for _ in range(1300):
            perm = rng.sample(range(n), n)
            if rng.randrange(2):
                m = rng.randrange(1, n // 2 + 1)
                b = cyc(n, *(perm[i : i + 2] for i in range(0, 2 * m, 2)))
            else:
                m = rng.randrange(2, n + 1)
                b = list(range(n))
                for i, j in zip(perm[:m], rng.sample(perm[:m], m)):
                    b[i] = j
                b = tuple(b)
            z = tuple(rng.sample(range(n), n))
            check(b, z, stats)
    assert all(
        stats[k]
        for k in ("external", "multiple", "long", "orbit split", "nontrivial S3")
    )
    print(stats)


if __name__ == "__main__":
    main()
