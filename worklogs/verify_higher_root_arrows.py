"""Check higher-root arrow and rotation records with X hidden."""

from itertools import combinations
from random import Random

from verify_higher_roots import inactive_graph, orbits, size, slot_components
from verify_mixed_return_pairing import basis
from verify_ternary_cubic import cycles, inv, mul, perm


def quotient(x, w):
    blocks = list(cycles(w))
    label = {i: j for j, c in enumerate(blocks) for i in c}
    pi = tuple(label[x[c[0]]] for c in blocks)
    assert all(pi[label[i]] == label[x[i]] for i in x)
    return blocks, label, pi


def encode(x, y, blocks, label, pi):
    rows = list(cycles(pi)) + [tuple(label[i] for i in c) for c in cycles(y)]
    alive = set(pi)
    while True:
        left = [[i for i in row if i in alive] for row in rows]
        one = next((c[0] for c in left if len(c) == 1), None)
        if one is None:
            break
        alive.remove(one)
    adj = {i: {i} for i in alive}
    for row in left:
        if len(row) == 2:
            i, j = row
            adj[i].add(j)
            adj[j].add(i)
    seeds = {}
    while alive:
        k = alive.pop()
        i = blocks[k][0]
        seeds[i] = inv(x)[i]
        todo = [k]
        for j in todo:
            todo.extend(adj[j] & alive)
            alive -= adj[j]
    assert len(seeds) <= sum(len(row) > 2 for row in left)
    return seeds, {c[0]: len(c) for c in cycles(y)}, {c[0]: len(c) for c in cycles(pi)}


def decode(w, q, seeds, ys, ps):
    blocks, label, _ = quotient(w, w)
    prev, forward, yprev, back = {}, {}, {}, {}

    def link(i, j):
        for _ in blocks[label[i]]:
            assert prev.setdefault(i, j) == j
            assert forward.setdefault(j, i) == i
            assert yprev.setdefault(q[j], i) == i
            assert back.setdefault(label[j], label[i]) == label[i]
            i, j = w[i], w[j]

    def missing(i, marks, reverse):
        chain = [i]
        while chain[-1] in reverse:
            chain.append(reverse[chain[-1]])
        return len(chain) if any(marks.get(j) == len(chain) for j in chain) else 0

    for i, j in seeds.items():
        link(i, j)
    while len(prev) < len(w):
        before = len(prev)
        for i in w:
            if i in prev:
                continue
            k = missing(i, ys, yprev)
            if k:
                j = i
                for _ in range(k - 1):
                    j = yprev[j]
                link(i, inv(q)[j])
                continue
            k = missing(label[i], ps, back)
            if k:
                j = inv(w)[i]
                for _ in range(k - 1):
                    j = forward[j]
                link(i, j)
        assert len(prev) > before
    return tuple(forward[i] for i in range(len(w)))


def first_rotation(x, q, selected):
    whole = [
        tuple(
            t
            for i in row
            for t in (2 * i, 2 * i + 1)
            if (i if t % 2 == 0 else q[i]) in selected
        )
        for row in cycles(x)
    ]
    orders = [row for row in whole if row]
    slots = [u for row in orders for u in row]
    m = len(slots)
    rho = perm(m, *[tuple(slots.index(i) for i in row) for row in orders])
    tau = perm(
        m, *[(slots.index(2 * i), slots.index(2 * inv(q)[i] + 1)) for i in selected]
    )
    return m // 2 + 2 * len(orbits(rho, tau)) - size(rho) - size(mul(rho, tau))


def rotation_decoder(x, q, w, e, rng):
    groups = slot_components(w, {i: inv(q)[i] for i in e})
    degree = {
        i: len(row) // len(next(k for k in cycles(w) if i in k))
        for row in cycles(x)
        for i in row
    }
    for group in groups:
        assert all(x[i] in group for i in group)
        sites = group.copy()
        rng.shuffle(sites)
        f = tuple(sites.index(x[i]) for i in sites)
        rev = {sites.index(i): sites.index(inv(q)[i]) for i in e.intersection(group)}
        out = {j: i for i, j in rev.items()}
        fw = []
        for i, name in enumerate(sites):
            j = i
            for _ in range(degree[name]):
                j = f[j]
            fw.append(j)
        aligned = {0: sites[0]}
        todo = [0]
        for i in todo:
            v = aligned[i]
            for a, b in (
                (fw[i], w[v]),
                (rev.get(i), inv(q)[v] if v in e else None),
                (out.get(i), q[v] if q[v] in e else None),
            ):
                if a is None:
                    assert b is None
                else:
                    if a not in aligned:
                        todo.append(a)
                    assert aligned.setdefault(a, b) == b
        assert len(todo) == len(group)
        assert all(aligned[f[i]] == x[aligned[i]] for i in todo)


def trial(x, y, w, rng):
    q = mul(y, x)
    p = mul(w, inv(q))
    if len(orbits(p, q)) != 1 or size(p) + size(q) + size(w) != len(w) + 2:
        return set()
    blocks, label, pi = quotient(x, w)
    rows = list(cycles(y))

    def vec(row):
        v = 0
        for i in row:
            v ^= 1 << i
        return v

    fixed = [vec(c) for c in cycles(pi)]
    seen = set()
    for l in range(max(0, size(w) - size(x)), len(rows) + 1):
        for subset in combinations(rows, l):
            values = fixed + [vec(label[i] for i in c) for c in subset]
            if len(basis(values)) != len(blocks):
                continue
            e = {i for c in subset for i in c}
            rotation_decoder(x, q, w, e, rng)
            j = first_rotation(x, q, e)
            if len(e) == len(x):
                continue
            _, s = inactive_graph(p, q, set(x) - e)
            t = sum(set(c) <= e for c in cycles(q))
            a = sorted(e)
            step = []
            for i in a:
                v = x[i]
                while v not in e:
                    v = x[v]
                step.append(a.index(v))
            u = tuple(a.index(y[i]) for i in a)
            b = len(orbits(u, step))
            assert s - 1 == l - size(w) + size(x) + size(mul(u, step)) - t - b + j
            seen.add(j)
    if seen:
        record = encode(x, y, blocks, label, pi)
        assert decode(w, q, *record) == x
    return seen


def main():
    rng = Random(13765)
    x = perm(10, tuple(range(10)))
    y = perm(10, (0, 1), (2, 3), (4, 7), (5, 8), (6, 9))
    assert trial(x, y, mul(x, x, x, x, x), rng) == {2}
    seen = set()
    for n in range(1, 10):
        for _ in range(150):
            x = tuple(rng.sample(range(n), n))
            y = tuple(rng.sample(range(n), n))
            w = list(range(n))
            for c in cycles(x):
                d = rng.choice([i for i in range(1, len(c) + 1) if len(c) % i == 0])
                for i, v in enumerate(c):
                    w[v] = c[(i + d) % len(c)]
            seen.update(trial(x, y, tuple(w), rng))
    assert 0 in seen
    print("Recovery from seeds and selected arrows, and deficit identity checked.")


if __name__ == "__main__":
    main()
