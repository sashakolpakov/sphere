"""Compare the three cycle partitions with both nonabelian presentations."""

from random import Random

from verify_batched_rotation_faces import UnionFind
from verify_cross_cycle_label_exchanges import reduced_group, s3_homs, smith
from verify_hex_doubled_packets import matching
from verify_hex_signed_paths import rank
from verify_residue_complements import clock, cycles, inv, mul


def orbits(p, q):
    u = UnionFind(len(p))
    for g in (p, q):
        for i, j in enumerate(g):
            u.join(i, j)
    return [u.root(i) for i in range(len(p))]


def summary(n, words):
    mat = [[row.count(i) - row.count(-i) for i in range(1, n + 1)] for row in words]
    diag = smith(mat or [[0] * n])
    active, rels = reduced_group(n, words)
    count = s3_homs(active, rels) if len(active) <= 4 else None
    return n - len(diag), tuple(i for i in diag if i > 1), count


def klein(w, omega, mu):
    n = len(w)
    A = orbits(w, omega)
    B = orbits(w, mu)
    u = UnionFind(2 * n)
    x = [0] * n
    size = 0
    for cycle in cycles(w):
        i = cycle[0]
        if not u.join(A[i], n + B[i]):
            size += 1
            for j in cycle:
                x[j] = size
    assert size == len(cycles(w)) + 1 - len(set(A)) - len(set(B))
    words = []
    seen = set()
    for i in range(n):
        if i in seen:
            continue
        row = []
        while i not in seen:
            seen.update((i, omega[i]))
            row.extend([x[i], -x[omega[i]]])
            i = mu[omega[i]]
        words.append(tuple(t for t in row if t))
    return summary(size, words)


def verify(mu, nu, compare):
    n = len(mu)
    r = clock(n)
    gs = (mu, nu, mul(nu, mu))
    p, q, w = [mul(r, g) for g in gs]
    omega = mul(mu, mul(nu, mu))
    assert mul(mul(p, inv(q)), w) == r == mul(w, mul(omega, mu))
    labels = orbits(mu, nu)
    o = len(set(labels))
    pins = [i + 1 for i, u in enumerate(labels) if i == u]
    words = [(i,) for i in pins]
    bits = []
    for g in gs:
        for cycle in cycles(mul(r, g)):
            bits.append(sum(1 << i for i in cycle))
            if 0 not in cycle:
                words.append(tuple(t for i in cycle for t in (-i - 1, g[i] + 1)))
    b0 = n - rank(
        [
            sum((row.count(i) + row.count(-i)) % 2 << (i - 1) for i in range(1, n + 1))
            for row in words
        ]
    )
    assert b0 == n + 1 - o - rank(bits)
    a, b, c = [len(set(orbits(x, y))) for x, y in ((p, w), (q, w), (p, q))]
    i, j, k = (len(cycles(g)) for g in (p, q, w))
    defects = (
        n // 2 + 2 * a - i - k,
        n // 2 + 2 * b - j - k,
        n - 2 * o + 2 * c - i - j,
    )
    assert all(d >= 0 and d % 2 == 0 for d in defects) and sum(defects) <= 2 * b0
    if not b0:
        assert (
            k + 1 - a - b == o + 1 - c
            and i + 1 - a - c == n // 2 + 1 - o - b
            and j + 1 - b - c == n // 2 + 1 - o - a
        )
    if compare and defects[:2] == (0, 0):
        left = summary(n, words)
        right = klein(w, omega, mu)
        assert left[:2] == right[:2]
        if None not in (left[2], right[2]):
            assert left == right
            return True
    return False


if __name__ == "__main__":
    rng = Random(3601)
    direct = sum(
        verify(matching(n, rng), matching(n, rng), n <= 14)
        for n in range(2, 41, 2)
        for _ in range(60)
    )
    assert direct > 100
    print(f"Verified 1200 rank tests with {direct} direct Smith and S3 comparisons.")
