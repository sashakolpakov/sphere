"""Compare three word systems and the first return through ordered runs."""

from itertools import pairwise
from random import Random

from verify_all_commuting_registers import invariants
from verify_one_conjugator_words import count
from verify_register_first_return import hom
from verify_residue_complements import cycles, inv, length, mul


def runq(runs, x):
    n = len(x)
    end = {2 * run[-1] + 1: i for i, run in enumerate(runs)}
    after = {}
    alpha = list(range(n))
    pred = [-1] * n
    succ = [-1] * n
    for run in runs:
        L = [2 * run[0]]
        for i, j in pairwise(run):
            L.extend([2 * j, 2 * i + 1])
            pred[j] = i
            succ[i] = j
            alpha[i] = j
        alpha[run[-1]] = run[0]
        L.append(2 * run[-1] + 1)
        after.update(dict(pairwise(L)))
    xi = inv(x)
    a = lambda i: 2 * xi[i // 2] + i % 2
    p = []
    seen = set()
    for run in runs:
        z = 2 * run[0]
        while True:
            seen.add(z)
            if a(z) in end:
                p.append(end[a(z)])
                break
            z = after[a(z)]
    words = {}
    l = 0
    for z in range(2 * n):
        if z in seen:
            continue
        l += 1
        while z not in seen:
            seen.add(z)
            words[z] = l
            z = after[a(z)]
    rows = []
    for i, j in enumerate(x):
        rows.append([u for u in [pred[i] + 1, i + 1, -pred[j] - 1] if u])
        rows.append([u for u in [j + 1, succ[j] + 1, -succ[i] - 1] if u])
    prod = [
        [words.get(j, 0) for j in [2 * i, 2 * i + 1]]
        + [-words.get(j, 0) for j in [2 * x[i] + 1, 2 * x[i]]]
        for i in range(n)
    ]
    return tuple(p), l, count(alpha, x), rows, [[j for j in w if j] for w in prod]


def check(x, runs, order, gaps, seen):
    n = len(x)
    p, l, o, rows, prod = runq(runs, x)
    stats = invariants(n, rows)
    if l:
        assert stats == invariants(l, prod)
    else:
        assert stats == (0, [])
    if n <= 6:
        assert hom(n, rows, {}) == hom(l, prod, {})
    if stats[0] == 0:
        assert l <= length(x) - len(runs) + o
    t = [0] * len(order)
    for i, j in zip(order, order[1:] + order[:1], strict=True):
        t[i] = j
    q = []
    m = n
    for i in order:
        q.extend(runs[i])
        q.extend(range(m, m + gaps[i]))
        m += gaps[i]
    d = tuple(q[(q.index(i) + 1) % m] for i in range(m))
    whole = x + tuple(range(n, m))
    h = mul(whole, d, whole, inv(d), inv(d))
    assert len(cycles(h)) == l + len(cycles(mul(t, p)))
    closed = [[i + 1, d[i] + 1, -whole[i] - 1] for i in d] + [
        [i + 1, -h[i] - 1] for i in d
    ]
    assert invariants(m, closed) == stats
    if stats[0] == 0 and len(cycles(h)) == 1 + length(x):
        assert l == length(x) - len(runs) + o
        assert len(cycles(p)) == o
        if o > 1:
            seen.add("components")
        if l > 0:
            seen.add("internal")
    if len(cycles(p)) > o:
        seen.add("excess")
    if stats != (0, []):
        seen.add("nontrivial")


def main():
    rng = Random(400)
    seen = set()
    for n in range(1, 12):
        for _ in range(40):
            x = tuple(rng.sample(range(n), n))
            cuts = sorted(rng.sample(range(1, n), rng.randrange(n)))
            runs = [
                list(range(i, j)) for i, j in zip([0] + cuts, cuts + [n], strict=True)
            ]
            order = rng.sample(range(len(runs)), len(runs))
            check(x, runs, order, [rng.randint(1, 3) for r in runs], seen)
    check((1, 2, 0, 4, 5, 3), [[0, 1, 2], [3, 4, 5]], [0, 1], [1, 1], seen)
    assert seen == {"components", "internal", "excess", "nontrivial"}
    print("Verified the open, internal and closed systems and the assembly bounds.")


if __name__ == "__main__":
    main()
