"""Test the square-root quotient directly against the six Schreier returns."""

from random import Random

from verify_all_commuting_registers import based, invariants
from verify_fixed_noncrossing_mother import eliminate
from verify_nine_k33_returns import cyclic_word as cyclic
from verify_shift_four_plane_pairs import count, cycles, orbits, plane, rank
from verify_two_block_five_returns import relations
from verify_uniform_eight_cycle import inv, mul, perm, transitive

# Signed words in traversal order.
RETURNS = [(1,), (2,), (3,), (2, 1), (3, 1), (3, -2)]


def sample(shape, rng):
    n = 2 * sum(shape)
    sites = rng.sample(range(n), n)

    def partition(domain):
        unused = sorted(domain)
        groups = {}
        order = sorted(shape)
        rng.shuffle(order)
        for j in order:
            h = rng.randrange(len(unused))
            unused = unused[h:] + unused[:h]
            groups.setdefault(j, []).append(unused[:j])
            unused = unused[j:]
        return groups

    left = partition(sites[: n // 2])
    right = partition(sites[n // 2 :])
    a = list(range(n))
    l, w = a.copy(), a.copy()
    z = [0] * n
    for k, j in enumerate(shape, 1):
        x = left[j].pop()
        y = right[j].pop()
        h = rng.randrange(j)
        y = y[h:] + y[:h]
        for i, (r, t) in enumerate(zip(x, y)):
            l[r] = x[i - 1]
            w[t] = y[i - 1]
            a[r], a[t] = t, r
            z[r], z[t] = k, -k
    return tuple(l), tuple(w), tuple(a), z


def check(shape, rng, smith):
    l, w, a, z = sample(shape, rng)
    n = len(a)
    k = len(shape)
    successor = tuple((i + 1) % n for i in range(n))
    s = mul(a, w)
    b = mul(a, inv(l), w)
    j = mul(successor, s)
    assert mul(s, s) == mul(l, w)
    assert count(s) == k and all(z[s[i]] == -z[i] for i in range(n))
    assert mul(a, a) == mul(b, b) == perm(n)
    u, v = mul(j, a), mul(j, b)
    assert u == mul(successor, l) and v == mul(successor, w)
    assert count(u) == count(v) == n // 2 - k + 1
    assert transitive(u, v) and plane(u, v)
    assert all(z[a[i]] == z[b[i]] == -z[i] for i in range(n))

    # With u,v made trivial, all three kinds of arrows at i read z[i].
    rows = [[z[i] for i in c] for c in cycles(j)]
    moves = (j, a, b)

    def project(t):
        name = z[(abs(t) - 1) % n]
        return name if t > 0 else -name

    projected = [cyclic([project(t) for t in r]) for r in relations(moves, RETURNS)]
    assert sorted(r for r in projected if r) == sorted(
        t for r in rows if (t := cyclic(r))
    )
    if smith:
        assert invariants(3 * n, based(moves, RETURNS)) == invariants(k, rows)
    r = len(rows)
    ar = len(list(orbits(j, a)))
    br = len(list(orbits(j, b)))
    rho = rank(rows)
    assert rho <= r - ar - br + 1 <= k
    if rho == k:
        assert ar == br and r == k + 2 * ar - 1
        assert plane(j, a) and plane(j, b)
        if eliminate(rows, k):
            return ar - 1
    return None


if __name__ == "__main__":
    rng = Random(203501)
    passes = set()
    for shape in [
        (1,),
        (2, 2),
        (2, 2, 2),
        (1, 2, 3),
        (3, 3),
        (1, 2, 2, 4),
        (4, 5, 6, 5, 4),
    ]:
        for trial in range(40):
            h = check(shape, rng, trial < 6)
            if h is not None:
                passes.add(h)
    assert 0 in passes and max(passes) > 0
    print(
        "Checked square roots, signed free words, six-return Smith forms and orbit counts. Passing h:",
        sorted(passes),
    )
