"""Verify the macro permutation and the wrap flow for independent rails."""

from itertools import accumulate, permutations
from random import Random

from verify_cubic_square_root_rails import inverse, product
from verify_modular_corner_returns import cycles


def return_on_marks(successor, marks):
    label = {mark: i for i, mark in enumerate(marks)}
    table, lengths = [], []
    for mark in marks:
        v = successor[mark]
        steps = 1
        while v not in label:
            v = successor[v]
            steps += 1
        table.append(label[v])
        lengths.append(steps)
    return table, lengths


def check(p, q, length, f, g):
    k = len(p)
    border = [0, *accumulate(length)]
    total = border[-1]
    n = 3 * total
    u = product(inverse(p), q)
    root = [None] * n
    local_clock_back = [None] * n

    def dart(rail, i, t):
        return 3 * (border[i] + t % length[i]) + rail

    # Independent signed numerical values on the q-pairs distinguish local
    # expressions from their sign reversals and from different pair indices.
    w = [0 if i == q[i] else 3 ** min(i, q[i]) * (1 if i < q[i] else -1)
         for i in range(k)]
    z = [w[i] for i in inverse(u)]
    weights = [0] * n
    macro = [None] * n
    marks = []
    for j, dest in enumerate(p):
        assert q[q[j]] == j and length[j] == length[dest] == length[q[j]]
        assert (g[j] + g[q[j]] - 1) % length[j] == 0
        marks.append(dart(1, dest, f[j] - 1))
        for t in range(length[j]):
            aa, bb, dd = dart(0, j, t), dart(1, dest, t), dart(2, j, t)
            root[aa] = dart(1, dest, t + f[j])
            root[bb] = dart(0, j, t + 1 - f[j])
            root[dd] = dart(2, q[j], t + g[j])
            macro[bb] = j
            weights[aa], weights[bb], weights[dd] = z[j], -z[j], w[j]
            local_clock_back[aa] = dart(2, j, t - 1)
            local_clock_back[bb] = bb - 1
            local_clock_back[dd] = dd - 1

    cuts = [(root[v] - 3) % n for v in root]
    conjugate = [(v - 1) % n for v in root]
    head = product(conjugate, inverse(cuts))
    local = product(local_clock_back, root)
    reference = product(local, local)
    actual = product(conjugate, conjugate)
    h, increments = return_on_marks(reference, marks)
    completed, _ = return_on_marks(actual, marks)
    assert completed == [h[(i - 1) % k] for i in range(k)]
    assert sum(increments) <= total
    for j, e in enumerate(increments):
        pos = j
        for _ in range(e):
            pos = u[pos]
        assert pos == h[j]

    for v in range(1, n, 3):
        assert macro[reference[v]] == u[macro[v]]
        assert weights[v] + weights[conjugate[v]] == z[macro[actual[v]]] - z[macro[v]]
    assert n - len(cycles(cuts)) == 3 * k - 3
    assert len(cycles(conjugate)) <= 2 * k + len(cycles(head)) + len(cycles(completed))

    # Check the rank of the root-pair incidence system on all A-cycles.
    rows = []
    pairs = {i: index for index, i in enumerate(j for j in range(k) if j < q[j])}
    for c in cycles(p):
        row = 0
        for i in c:
            if q[i] != i:
                row ^= 1 << pairs[min(i, q[i])]
        rows.append(row)
    pivots = {}
    for row in rows:
        while row:
            j = row.bit_length() - 1
            if j not in pivots:
                pivots[j] = row
                break
            row ^= pivots[j]
    remaining = set(range(k))
    components = 0
    while remaining:
        components += 1
        seen = {next(iter(remaining))}
        queue = list(seen)
        for v in queue:
            for j in (p[v], q[v]):
                if j not in seen:
                    seen.add(j)
                    queue.append(j)
        remaining -= seen
    assert len(pivots) == len(cycles(product(u, q))) - components


if __name__ == '__main__':
    rng = Random(83)
    checked = 0
    for k in range(1, 6):
        perms = list(permutations(range(k)))
        for p in perms:
            for q in perms:
                if any(q[q[i]] != i for i in range(k)):
                    continue
                ell = rng.choice([1, 3, 5, 7])
                g = [(ell + 1) // 2] * k
                for i in range(k):
                    if i < q[i]:
                        g[i] = rng.randrange(ell)
                        g[q[i]] = 1 - g[i]
                check(p, q, [ell] * k, [rng.randrange(ell) for _ in p], g)
                checked += 1
    for k in (12, 30):
        for _ in range(35):
            lengths = [rng.choice([3, 4, 7]) for _ in range(k)]
            p, q = list(range(k)), list(range(k))
            f, g = [0] * k, [0] * k
            for ell in set(lengths):
                block = [j for j in range(k) if lengths[j] == ell]
                if ell % 2 == 0 and len(block) % 2:
                    break
                dest = block[:]
                rng.shuffle(dest)
                for i, j in zip(block, dest):
                    p[i] = j
                    f[i] = rng.randrange(ell)
                    g[i] = (ell + 1) // 2
                rng.shuffle(block)
                for i, j in zip(block[::2], block[1::2]):
                    q[i], q[j] = j, i
                    g[i] = rng.randrange(ell)
                    g[j] = 1 - g[i]
            else:
                check(p, q, lengths, f, g)
                checked += 1
    print(f'Checked {checked} independent three-rail registrations.')
