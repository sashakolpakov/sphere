"""Verify shared free identities for interleaved dictionary entries."""

from itertools import pairwise, permutations
from random import Random

from verify_one_letter_conjugators import conjugate
from verify_one_walk_free_group import inverse, mul
from verify_two_block_free_identity import inserted


def check(dic, w, variant):
    m, r, k = len(dic[0]), len(dic), len(w)
    n = m * (k + r)
    h = [[[(c * m + i) + 1] for i in range(m)] for c in range(r)]
    master = []
    for c, pi in enumerate(dic):
        raw = inserted([i + 1 for i in pi], [-1] * m)
        master.append(
            [
                mul(
                    *(
                        h[c][x - 1] if x > 0 else inverse(h[c][-x - 1])
                        for x in raw[i + 1]
                    )
                )
                for i in range(m)
            ]
        )
    setup = sum(len(y) for group in master for y in group)
    registers = [[] for _ in dic]
    var = 0
    old = []
    changes = 0
    schedule = w + list(range(r))
    assignments = []
    for j, c in enumerate(w):
        v = inverse(mul(*registers[c + 1 :]))
        var += len(mul(inverse(old), v))
        old = v
        p = [m * r + j * m + 1]
        if variant == 1:
            p = mul(registers[c], p)
        if variant == 2 and j:
            p = mul(assignments[-1][0], p)
        changes += len(mul(inverse(registers[c]), p))
        registers[c] = p
        y = [[]] + [[m * r + j * m + i + 1] for i in range(1, m)]
        y[0] = mul(p, inverse(mul(*(y[i] for i in dic[c][1:]))))
        assignments.append(y)
    assignments.extend(master)
    walks = []
    updates = {}
    targets = {}
    sources = []
    for first in (True, False):
        state = {(c, i): [] for c in range(r) for i in range(m)}
        order = [(c, i) for c in range(r) for i in (dic[c] if first else range(m))]
        steps = list(range(k + r))
        if not first:
            steps.sort(key=schedule.__getitem__)

        def entry(c, i, state=state, first=first):
            a = state[c, i]
            return a if first else conjugate(h[c][i], a)

        total = []
        for j in steps:
            c = schedule[j]
            for i in dic[c] if first else range(m):
                q = order.index((c, i))
                x = inverse(mul(*(entry(*v) for v in order[q + 1 :])))
                if not first:
                    x = mul(x, h[c][i])
                walks.append(x)
                a = mul(inverse(state[c, i]), assignments[j][i])
                if first:
                    updates[j, i] = a
                    sources.append((j, i))
                else:
                    assert a == updates[j, i]
                    targets[j, i] = len(targets)
                state[c, i] = assignments[j][i]
                total = mul(total, conjugate(x, a))
                assert total == mul(*(entry(*v) for v in order))
        if first:
            src = total
        else:
            assert src == total
    mapping = [targets[v] for v in sources]
    for j, c in enumerate(w):
        segment = mapping[m * j : m * (j + 1)]
        assert tuple(x - min(segment) for x in segment) == dic[c]
    price = sum(map(len, updates.values())) + sum(
        len(mul(inverse(a), b)) for a, b in pairwise(walks)
    )
    assert walks[0] == [] and price <= setup + 12 * n + 4 * changes + var
    return setup, changes, var, price


def main():
    rng = Random(104712)
    for m in (2, 4, 6):
        pool = [(0,) + pi for pi in permutations(range(1, m))]
        dic = rng.sample(pool, min(len(pool), 5))
        w = rng.choices(range(len(dic)), k=24)
        for variant in range(3):
            check(dic, w, variant)
    print("Verified the two orders, reconstruction and interleaved product bound.")


if __name__ == "__main__":
    main()
