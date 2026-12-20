"""Check sheet-tree splits using occurrence traces and S3 changes of coordinates."""

from itertools import product
from random import Random

from verify_alternating_paired_products import back, literal, read
from verify_positive_three_letter_return import inv, mul, orbits, perm, transitive
from verify_turn_sheet_permutations import based, invariants, lift


def trace(words, alpha, delta):
    q = len(alpha[0])
    step, label = [], []
    after = []
    for word in words:
        start = len(after)
        for j, x in enumerate(word, start):
            k = abs(x) - 1
            after.append(start + (j + 1 - start) % len(word))
            for i in range(q):
                a = i if x > 0 else inv(alpha[k])[i]
                b = alpha[k][i] if x > 0 else a
                label.append((q * k + a + 1) * (1 if x > 0 else -1))
                step.append(q * after[j] + delta.get(j, range(q))[b])
    assert sorted(step) == list(range(len(step)))
    cycles = list(orbits(tuple(step)))
    return after, cycles, label


def tree_ops(q, betas):
    # Keep an outgoing spanning tree, then order by directed paths for each turn.
    keep = {e: set() for e in betas}
    queue = [0]
    for i in queue:
        for e, beta in betas.items():
            if beta[i] not in queue:
                keep[e].add(i)
                queue.append(beta[i])
    assert len(queue) == q
    ops = []
    for e, beta in betas.items():
        for i in sorted(keep[e] - {beta[a] for a in keep[e]}):
            while i in keep[e]:
                ops.append((e, i, beta[i]))
                i = beta[i]
    assert len(ops) == q - 1
    return ops


def recode(q, ops):
    # Local order, recovered from child order and the position of the parent.
    incident = [[] for _ in range(q)]
    name = {}
    for e, a, b in ops:
        incident[a].append(b)
        incident[b].append(a)
        name[a, b] = name[b, a] = e
    parent = {0: None}
    queue = [0]
    index = {}
    children = {}
    for a in queue:
        children[a] = [b for b in incident[a] if b != parent[a]]
        if a:
            index[a] = incident[a].index(parent[a])
        for b in children[a]:
            assert b not in parent
            parent[b] = a
            queue.append(b)
    assert len(queue) == q
    order = {}
    for a in queue:
        order[a] = children[a].copy()
        if a:
            order[a].insert(index[a], parent[a])
    changes = {}
    for _ in ops:
        a, b = max(
            (a, seq[0]) for a, seq in order.items() if seq and order[seq[0]][0] == a
        )
        e = name[a, b]
        changes[e] = mul(perm(q, (a, b)), changes.get(e, tuple(range(q))))
        order[a].pop(0)
        order[b].pop(0)
    return changes


def normalize(alpha, x, paths):
    q = len(alpha[0])
    comp = list(range(q))
    for a, b, path in paths:
        g = read(x[y - 1] if y > 0 else back[x[-y - 1]] for y in path)
        u, v = comp[a], comp[b]
        assert u != v
        c, p = (u, g) if v == comp[0] else (v, back[g])
        chart = [p if h == c else 0 for h in comp]
        x = tuple(
            read((back[chart[i]], x[q * k + i], chart[j]))
            for k, h in enumerate(alpha)
            for i, j in enumerate(h)
        )
        comp = [u if h == v else h for h in comp]
    assert len(set(comp)) == 1
    assert literal([path for _, _, path in paths], x)
    return x


def cyclic(rows):
    return sorted(min(tuple(r[j:] + r[:j]) for j in range(len(r))) for r in rows)


def check(base, alpha, ops, rng, exhaust=False):
    words, orders = base
    q = len(alpha[0])
    n = len(alpha) * q
    assert transitive(*alpha)
    changes = {}
    after, cycles, label = trace(words, alpha, changes)
    paths = []
    joins = 0
    for e, a, b in ops:
        u, v = q * after[e] + a, q * after[e] + b
        c = next(c for c in cycles if u in c)
        if v in c:
            route = c[c.index(u) :] + c[: c.index(u)]
            paths.append((a, b, [label[d] for d in route[: route.index(v)]]))
        else:
            joins += 1
        changes[e] = mul(perm(q, (a, b)), changes.get(e, tuple(range(q))))
        old = len(cycles)
        after, cycles, label = trace(words, alpha, changes)
        assert len(cycles) == old + (1 if v in c else -1)
    assert recode(q, ops) == changes
    new = lift(words, orders, changes, alpha)
    assert cyclic(new) == cyclic([[label[d] for d in c] for c in cycles])
    result = invariants(n, new)
    assert result[0] >= joins
    if joins:
        return joins
    initial = based(alpha, words)
    assert invariants(n, initial) == result
    tree = [(a, b, [q * k + a + 1]) for k, a, b in tree_ops(q, dict(enumerate(alpha)))]
    pinned = {w[0] - 1 for _, _, w in tree}
    if exhaust:
        source = product(range(6), repeat=n - q + 1)
    else:
        source = [[rng.randrange(6) for _ in range(n - q + 1)] for _ in range(10)]
    models = set()
    for z in source:
        it = iter(z)
        plain = tuple(0 if j in pinned else next(it) for j in range(n))
        x = normalize(alpha, plain, paths)
        assert normalize(alpha, x, tree) == plain
        assert literal(initial, plain) == literal(new, x)
        if literal(new, x):
            models.add(x)
    if exhaust:
        assert len(models) > 1
        assert models == {x for x in product(range(6), repeat=n) if literal(new, x)}
    return 0


def main():
    rng = Random(38492)
    chain = ([[1], [-1, 2], [-2]], [[0, 1], [2, 3]])
    comm = ([[1], [2], [1, 2, -1, -2]], [[0, 2, 4], [1, 5, 3]])
    # The two singleton links form a cut in the chain. Neither action is full.
    a, b = perm(5, (0, 1, 2)), perm(5, (2, 3, 4))
    assert check(chain, (a, b), tree_ops(5, {0: a, 3: inv(b)}), rng) == 0
    d = perm(3, (0, 1, 2))
    assert check(chain, (d, inv(d)), tree_ops(3, {0: d}), rng, True) == 0
    # Two cuts in the same word on different turns.
    alpha = (perm(3, (0, 1)), perm(3, (1, 2)))
    assert check(chain, alpha, [(1, 0, 1), (2, 1, 2)], rng) == 0
    assert check(chain, alpha, [(1, 0, 1), (2, 0, 2)], rng) == 1
    for q in range(2, 7):
        for _ in range(5):
            while True:
                a, b = (tuple(rng.sample(range(q), q)) for _ in range(2))
                if transitive(a, b):
                    break
            assert check(comm, (a, b), tree_ops(q, {0: a, 1: b}), rng) == 0
            for base in chain, comm:
                m = sum(map(len, base[0]))
                ops = [(rng.randrange(m), rng.randrange(i), i) for i in range(1, q)]
                rng.shuffle(ops)
                check(base, (a, b), ops, rng)
    print(
        "Verified turn splits, join rank, local tree orders, signed traces and S3 coordinates."
    )


if __name__ == "__main__":
    main()
