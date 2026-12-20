"""Five layers against two ordered factorizations and an exact rank deficit."""

from itertools import product
from random import Random

from verify_all_commuting_registers import invariants
from verify_commuting_tree_slope import ONE, S3
from verify_shift_four_plane_pairs import count, cycles, orbits
from verify_simultaneous_chain import chain
from verify_uniform_eight_cycle import inv, mul, perm


def genus(a, b):
    x = len(a) + 2 * len(list(orbits(a, b))) - count(a) - count(b) - count(mul(a, b))
    assert x >= 0 and not x % 2
    return x // 2


def labels(parts):
    return {i: k for k, part in enumerate(parts) for i in part}


def pins(left, right):
    l, r = labels(left), labels(right)
    parent = list(range(len(left) + len(right)))
    result = []
    for i in range(len(l)):
        a, b = parent[l[i]], parent[len(left) + r[i]]
        if a != b:
            result.append([i + 1])
            parent = [a if t == b else t for t in parent]
    assert len(set(parent)) == 1
    return result


def factored(z, left, right):
    l, r = labels(left), labels(right)
    a, b = {}, {}
    for start in range(len(z)):
        a.setdefault(l[start], ONE)
        changed = True
        while changed:
            changed = False
            for i, x in enumerate(z):
                u, v = l[i], r[i]
                if u in a and v not in b:
                    b[v] = mul(inv(a[u]), x)
                    changed = True
                if v in b and u not in a:
                    a[u] = mul(x, inv(b[v]))
                    changed = True
                if u in a and v in b and mul(a[u], b[v]) != x:
                    return False
    return True


def check(p, b, e, nonabelian=False):
    n = len(p)
    h = perm(n, list(range(n)))
    c = mul(p, h)
    hb, he = mul(h, b), mul(inv(h), e)
    if genus(p, hb) + genus(c, he):
        return None
    left = list(orbits(p, hb))
    right = list(orbits(c, he))
    basis = pins(left, right)
    rank_bound = count(b) + count(e) - len(list(orbits(c, b))) - len(list(orbits(p, e)))
    loss = genus(h, b) + genus(inv(h), e) + genus(c, b) + genus(p, e)
    assert n - len(basis) - rank_bound == loss
    words = []
    for pair, t in [
        ([(c[i] + 1, -1 - i) for i in range(n)], b),
        ([(-1 - p[i], i + 1) for i in range(n)], e),
    ]:
        words.append([[a for i in orbit for a in pair[i]] for orbit in cycles(t)])
    final = [a for i in range(n) for a in (-1 - p[i], i + 1)]
    g = invariants(n, basis + words[0] + words[1] + [final])
    assert g[0] >= loss
    assert g == chain(h, [inv(h), b, p, mul(e, inv(h))])

    if not loss and nonabelian:
        factors = [
            (list(cycles(mul(c, b))), list(cycles(c))),
            (list(cycles(p)), list(cycles(mul(p, e)))),
        ]
        for z in product(S3, repeat=n):

            def ok(rows, z=z):
                return all(
                    mul(*(z[t - 1] if t > 0 else inv(z[-1 - t]) for t in row)) == ONE
                    for row in rows
                )

            results = [ok(w) for w in words]
            assert results == [factored(z, *v) for v in factors]
            if results[1]:
                assert ok([final])
            if factored(z, left, right):
                assert all(results)
                if ok(basis):
                    assert all(t == ONE for t in z)
        return "factors"
    return "loss" if loss else "zero"


if __name__ == "__main__":
    rng = Random(249820)
    counts = {"loss": 0, "factors": 0, "zero": 0, None: 0}
    for n in range(2, 10):
        for i in range(36):
            p, b, e = [tuple(rng.sample(range(n), n)) for _ in range(3)]
            if i % 4 == 0:
                h = perm(n, list(range(n)))
                b = inv(h)
                e = h
            outcome = check(p, b, e, n <= 4 and i < 8)
            counts[outcome] += 1
    assert min(counts.values()) > 0
    print(
        "Checked chain presentations against the reduced words.",
        {k: v for k, v in counts.items() if k},
    )
