"""Reconstruct missing ordinary-list rows using a maximal paired forest."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_fifth_order_orbits import det
from verify_ordinary_runs import parts
from verify_two_hub_rotations import c, cyc, inv, mul


def decode(n, known, internal):
    mate = {}
    root = list(range(n))

    def find(i):
        while root[i] != i:
            i = root[i]
        return i

    for i, j in sorted(known):
        u, v = find(i // 4), find(j // 4)
        if u != v:
            root[u] = v
            mate[i] = j
            mate[j] = i
    pending = {i for ij in internal for i in ij}
    done = set()

    def nxt(i):
        return i // 4 * 4 + (i + 1) % 4

    want = {x: y for i, j in internal for x, y in ((i, j), (j, i))}
    pairs = set()
    for start in range(4 * n):
        if start in done or start in mate:
            continue
        stack = []
        i = start
        while i not in done:
            done.add(i)
            if i in pending:
                if want[i] in done:
                    j = stack.pop()
                    pairs.add((i, j) if i % 2 == 0 else (j, i))
                else:
                    stack.append(i)
            i = nxt(i)
            while i in mate:
                i = nxt(mate[i])
        assert not stack and i == start
    assert pairs == internal


def check(t, H, A, B, missing, stats):
    n = len(t)

    def arrows(I):
        return {e for i in I for e in (A[i], B[i])}

    def components(I):
        return parts(n, [(a // 4, b // 4) for a, b in arrows(I)])

    known = set(range(n)) - set(missing)
    b = len(components(known))
    assert b <= len(missing)
    a = b
    for i in missing:
        if len(components(known | {i})) == a - 2:
            known.add(i)
            a -= 2
            stats["double"] += 1
    comp = {i: block for block in components(known) for i in block}
    internal = {
        e for e in arrows(set(range(n)) - known) if comp[e[0] // 4] == comp[e[1] // 4]
    }
    decode(n, arrows(known), internal)
    v = inv(t)
    for i, j in internal:
        source, dest = (v[i // 4], j // 4) if i % 4 == 0 else (t[i // 4], t[j // 4])
        assert H[source] == dest
        known.add(source)
    assert len(components(known)) == 1
    decode(n, arrows(known), arrows(set(range(n)) - known))
    stats["partial graphs"] += 1
    stats["residual"] += n - len(known)


def main():
    rng = Random(412)
    stats = Counter()
    for n in range(3, 7):
        t = cyc(n, tuple(range(n)))
        v = inv(t)
        for H in permutations(range(n)):
            if c(H) + c(mul(v, H)) + c(mul(t, H, v, v, H)) != n + 2:
                continue
            D = [
                [int(i == j) + int(t[i] == j) - int(H[i] == j) for j in range(n)]
                for i in range(n)
            ]
            d = det(D)
            if d % 2 == 0:
                continue
            A = [(4 * t[i], 4 * H[i] + 1) for i in range(n)]
            B = [(4 * v[i] + 2, 4 * v[H[i]] + 3) for i in range(n)]
            M = []
            for i in range(n):
                row = [0] * n
                for sign, (a, b) in ((1, A[i]), (-1, B[i])):
                    row[b // 4] += sign
                    row[a // 4] -= sign
                assert row == [D[i][t[j]] - D[i][j] for j in range(n)]
                M.append(row)
            for i in range(n):
                for j in range(n):
                    sub = [row[:j] + row[j + 1 :] for row in M[:i] + M[i + 1 :]]
                    assert abs(det(sub)) == abs(d)
                    stats["cofactors"] += 1
            for _ in range(6):
                check(t, H, A, B, rng.sample(range(n), rng.randint(1, n)), stats)
    assert min(stats.values()) > 0
    print(stats)


if __name__ == "__main__":
    main()
