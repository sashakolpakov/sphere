"""Verify the long positive runs, ordered compression and recovered words."""

from random import Random

from verify_five_directed_returns import parts
from verify_signed_run_compression import Record
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive
from verify_universal_three_block_actions import eliminate


def walk(p, i, h):
    for _ in range(h):
        i = p[i]
    return i


def chart(p, k, l, beta, B, positive=False):
    n = len(p)
    K = tuple(walk(p, i, k[i]) for i in range(n))
    L = tuple(walk(p, i, l[i]) for i in range(n))
    alpha = mul(inv(B), K, beta)
    A = mul(K, alpha, inv(L))
    R = mul(inv(K), B)
    assert mul(R, R) == mul(beta, inv(L), inv(A), B)
    assert transitive(A, B, beta)
    assert (
        cycles(A) + cycles(beta) + cycles(mul(B, inv(A))) + cycles(mul(B, beta))
        == 2 * n + 2
    )
    record = Record(2 * n)
    slots = []
    lanes = []
    extras = []
    for i in range(n):
        h = k[i]
        a = l[i] - h
        assert h >= 2 and abs(a - h) == 1
        r = [record.token(i) for _ in range(h)]
        s = [record.token(i) for _ in range(l[i])]
        slots.append((r, s))
        triple = [s[:a], r, s[a:]]
        lanes.append(triple)
        order = range(max(a, h)) if a > h else reversed(range(max(a, h)))
        record.rot[i] = [v[j] for j in order for v in triple if j < len(v)]
        linear = r + s
        lookup = {v: j for j, v in enumerate(linear)}
        assert all(
            (lookup[y] - lookup[x] + h) % len(linear) == 0
            for x, y in zip(record.rot[i], record.rot[i][1:] + record.rot[i][:1])
        )
        y = [record.token(n + i) for _ in range(3)]
        record.rot[n + i] = y[:]
        extras.append(y)
    for i in range(n):
        for side, h in enumerate((k[i], l[i])):
            row = []
            v = i
            for j in range(h):
                row.append(slots[v][side][j])
                v = p[v]
            row.extend(
                [extras[i][0]]
                if side == 0
                else [extras[alpha[i]][1], extras[beta[i]][2]]
            )
            record.runs.append([row, []])
    raw = [[x[0] + 1 for x in word] for word, _ in record.runs]
    if positive:
        assert eliminate(2 * n, raw) == (set(), [])
    original = record.verify()
    assert original == sum(k) + sum(l) + 3 * n
    charge = 0
    for orbit in parts(p):
        i = orbit[0]
        assert all((k[j], l[j]) == (k[i], l[i]) for j in orbit)
        charge += k[i]
        size = min(k[i], l[i] - k[i])
        for start in range(0, len(orbit), size):
            block = orbit[start : start + size]
            prefix = [v[:] for v in lanes[block[0]]]
            for level, u in enumerate(block[1:], 1):
                left = [v[:-1] for v in prefix]
                right = [v[level:] for v in lanes[u]]
                pairs = [
                    pair for a, b in zip(left, right) for pair in zip(a, b, strict=True)
                ]
                fresh = iter(record.substitute(pairs, 0))
                prefix = [[next(fresh) for _ in z] for z in left]
            suffix = [v[: len(block) - 1] for v in lanes[block[-1]]]
            for level in range(len(block) - 2, 0, -1):
                left = [v[:level] for v in lanes[block[level]]]
                pairs = [
                    pair
                    for a, b in zip(left, suffix)
                    for pair in zip(a, b[1:], strict=True)
                ]
                fresh = iter(record.substitute(pairs, 0))
                suffix = [[next(fresh) for _ in z] for z in left]
    compressed = record.verify()
    assert compressed <= 15 * n + 3 * charge
    expansions = {i: [i + 1] for i in range(2 * n)}
    for row in record.defs:
        x, y, z = [v[0] for v, _ in row]
        expansions[z] = expansions[x] + expansions[y]
    assert raw == [
        [i for v in word for i in expansions[v[0]]] for word, _ in record.runs
    ]
    return original, compressed


if __name__ == "__main__":
    rng = Random(742641)
    count = 0
    for n in range(1, 13):
        b = perm(n, tuple(range(n)))
        beta = perm(n)
        for h in [2, 3, n + 2]:
            chart(b, [h] * n, [2 * h - 1] * n, beta, b, True)
            chart(b, [h] * n, [2 * h + 1] * n, beta, inv(b))
            count += 2
        # Choose two independent prefix matchings and K=1.
        # With L^{-1}=beta^{-1} B A the desired numerical equation holds.
        a = perm(n, *[(j, j + 1) for j in range(0, n - 1, 3)])
        beta = perm(n, *[(j, j + 1) for j in range(1, n - 1, 4)])
        L = inv(mul(inv(beta), b, a))
        p = list(L)
        k = [0] * n
        l = [0] * n
        for j, orbit in enumerate(parts(L)):
            delta = (-1) ** j
            h = rng.randint(2, 3) * len(orbit)
            for i in orbit:
                k[i] = h
                l[i] = 2 * h + delta
                p[i] = L[i] if delta == 1 else inv(L)[i]
        chart(tuple(p), k, l, beta, b)
        count += 1
    n = 19
    b = perm(n, tuple(range(n)))
    before, after = chart(b, [n] * n, [2 * n - 1] * n, perm(n), b)
    print(count, "positive extension rotation checks passed")
    print("Long example:", before, "to", after)
