"""Check row ranks and the cost of discarding each opposite list."""

from itertools import permutations
from random import Random

from verify_double_coset_paths import count, cycles, inv, mul, perm, rank
from verify_minimal_tour import differences, partition


def parts(*generators):
    return len(set(partition(generators)))


def check(a, g):
    n = len(g)
    q = [mul(g, b) for b in a]
    blocks = [[[i + 1 for i in c] for c in cycles(p)] for p in q]
    rows = [w for group in blocks for w in group]
    v = [parts(q[i], q[i - 1]) for i in range(4)]
    full = rank(rows)
    assert full <= len(rows) - sum(v) + 1 <= n
    if full < n:
        return
    loss = []
    charge = []
    for i in range(4):
        l, r = i - 1, (i + 1) % 4
        assert count(q[i]) + count(q[l]) + count(mul(inv(a[i]), a[l])) == n + 2 * v[i]
        t = parts(q[l], q[i], q[r])
        anchor = parts(mul(inv(a[i]), a[l]), mul(inv(a[i]), a[r]))
        assert t <= anchor
        b = count(q[i]) - v[i] - v[r] + t
        assert b == n - rank(
            [w for j, group in enumerate(blocks) if i != j for w in group]
        )
        loss.append(b)
        charge.append(b + anchor - t)
    for i in range(2):
        d = n - count(mul(inv(a[i]), a[i + 2]))
        assert max(charge[i], charge[i + 2]) <= loss[i] + loss[i + 2] <= d


def tour(n, rng):
    left = list(range(n))
    rng.shuffle(left)
    h = perm(n)
    swaps = [perm(n, [left[i], left[rng.randrange(i)]]) for i in range(1, n)]
    # Use the same tree on the return, allow a different order via conjugation.
    back = []
    for t in swaps:
        back.append(mul(h, t, inv(h)))
        h = mul(h, t)
    values = [perm(n)]
    for t in swaps + back:
        values.append(mul(values[-1], t))
    assert values[-1] == values[0]
    cuts = [0] + sorted(rng.randrange(n) for _ in range(2)) + [n - 1, 2 * n - 2]
    return [values[i] for i in cuts]


if __name__ == "__main__":
    rng = Random(884)
    for n in range(1, 31):
        for _ in range(8):
            a = tour(n, rng)
            assert parts(*a) == 1
            assert sum(n - count(x) for x in differences(a)) == 2 * n - 2
            for x in a[:-1]:
                check(a[:-1], inv(x))
            if n <= 5:
                for g in permutations(range(n)):
                    check(a[:-1], g)
            else:
                check(a[:-1], tuple(rng.sample(range(n), n)))
    print("Verified list deletion and the factorial parameters for both diagonals.")
