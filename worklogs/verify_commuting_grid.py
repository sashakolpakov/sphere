"""Run with PYTHONPATH=worklogs and -B. Check all rotation slots directly."""

from itertools import permutations
from random import Random

from verify_five_directed_returns import parts
from verify_independent_lattice_words import tour
from verify_uniform_eight_cycle import cycles, inv, mul


def verify(s, w, k, slopes):
    n = len(s)
    assert mul(s, w) == mul(w, s)
    d = lambda i: 2 * i + 1
    e = lambda i: 2 * i + 2
    labels = [f(i) for f in (d, e) for i in range(n)]
    ends = {a * x: {} for x in labels for a in (1, -1)}
    turns = []
    kinv = inv(k)
    for i in range(n):
        rows = [
            ("abcde", (e(i), -e(w[i]), e(w[s[i]]), -e(s[i]), -d(i))),
            ("ABCG", (-e(i), d(i), e(i), -d(kinv[i]))),
        ]
        for name, row in rows:
            start = len(turns)
            for slot, v in zip(name, row):
                p = len(turns)
                ends[v][slot] = p
                ends[-v][slot] = p + 1
                turns.extend((p - 1, p + 2))
            turns[start] = len(turns) - 1
            turns[-1] = start
    # gaps in tour() are E-,D+,E+,D-, a cyclic shift of the square list
    ext = {a: [] for a in ends}
    if slopes:
        for o, (a, b) in zip(parts(k), slopes):
            rows = tour(kinv, tuple(range(n)), o[0], a * len(o), b)
            assert rows
            for i in o:
                ends_at = {1: e(i), 2: d(i), -1: -e(k[i]), -2: -d(i)}
                for _, (p, q) in sorted(rows[i].items()):
                    t = len(turns)
                    turns.extend([t + 1, t])
                    ext[ends_at[p]].append(t)
                    ext[ends_at[q]].insert(0, t + 1)
    r = [None] * len(turns)
    for a, slots in ends.items():
        seq = "GeB" if abs(a) % 2 else "AadcbC"
        assert set(seq) == slots.keys()
        row = [slots[j] for j in seq[:: 1 if a > 0 else -1]] + ext[a][::-1]
        assert len(ext[a]) == len(ext[-a])  # tour verifies reversed levels
        for x, y in zip(row, row[1:] + row[:1]):
            r[x] = y
    u = mul(kinv, mul(w, k))
    assert len(parts(r, turns)) == len(parts(s, u))
    got = 4 * n - len(turns) // 2 + cycles(tuple(r[i] for i in turns))
    want = cycles(s) + cycles(u) + cycles(mul(s, u)) - n
    assert got == want, (got, want, s, w, k)


def main():
    rng = Random(8)
    count = 0
    for n in range(1, 5):
        for s in permutations(range(n)):
            for w in permutations(range(n)):
                if mul(s, w) != mul(w, s):
                    continue
                for k in permutations(range(n)):
                    verify(s, w, k, None)
                    verify(s, w, k, [(1, -1)] * n)
                    count += 2
    for n, d in ((9, 3), (4, 4), (12, 6), (14, 7)):
        p = tuple(i // d * d + (i + 1) % d for i in range(n * d))
        # n disjoint d-by-d blocks
        s = tuple(i * d + (t + 1) % d for i in range(n * d) for t in range(d))
        w = tuple(p[i] * d + (t - 1) % d for i in range(n * d) for t in range(d))
        for _ in range(5):
            k = tuple(rng.sample(range(len(s)), len(s)))
            slopes = [
                rng.choice([(1, 0), (-2, 1), (1, 1), (0, 1), (3, -2), (-1, -3)])
                for _ in parts(k)
            ]
            verify(s, w, k, slopes)
            count += 1
    print(count, "rotation checks passed")


if __name__ == "__main__":
    main()
