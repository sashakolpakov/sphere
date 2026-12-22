"""Odd closure, paired transport products, and both coefficient forests."""

from collections import Counter
from random import Random

from verify_bank_exchange import cycles
from verify_cube_block_tree import order, y_of
from verify_two_cube_trees import frame, normalize, seq
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def forest(u, matching, omega):
    rows = cycles(u)
    owner = {s: v for v, row in enumerate(rows) for s in row}
    roots = {}
    queue = []
    for i in omega:
        a = owner[i]
        if a in roots:
            continue
        roots[a] = i
        branch = [a]
        for v in branch:
            for j in rows[v]:
                b = owner[matching[j]]
                if b not in roots:
                    roots[b] = matching[j]
                    branch.append(b)
        queue.extend(branch)
    assert len(queue) == len(rows)
    assert (
        sum(i in omega for i in roots.values())
        == len(rows) - (len(u) - len(omega)) // 2
    )
    return roots, queue


def packet(r, tail):
    n = r + sum(tail)
    tc = [tuple(range(r))]
    zc = [(0, 1)]
    left = [True] * r
    base = r
    a = r - 1
    for length in tail:
        tc.append(tuple(range(base, base + length)))
        zc.append((a, base))
        left.extend([left[a] if i % 2 == 0 else not left[a] for i in range(length)])
        a = base + 1
        base += length
    return cyc(n, *tc), cyc(n, *zc), left


def check(t, z, left, omega, split, rng, stats):
    y = y_of(t, z)
    back = inv(mul(t, t))
    fourth = mul(t, t, t, t)
    yprime = mul(inv(fourth), y, fourth)
    assert o(y, z) == o(yprime, z) == c(mul(inv(y), z)) == 1
    assert order(t, z) == 2 and c(y) + c(z) == len(t) + 1
    assert yprime == inv(y_of(inv(t), inv(z)))
    fw = list(range(len(t)))
    bw = fw.copy()
    for i in t:
        if left[i] and i not in omega:
            a, b = t[t[t[i]]], inv(t)[i]
            fw[i], fw[a] = a, i
            bw[i], bw[b] = b, i
    u = tuple(z[i] if left[i] else z[back[i]] for i in range(len(t)))
    rows = cycles(u)
    special, up = forest(u, fw, omega)
    entry, down = forest(u, bw, omega)
    omitted = set(omega) - set(special.values())
    stats["extra products"] += len(omitted)
    f = 7
    identity = tuple(range(f))

    def draw():
        if split:
            return tuple(rng.sample(range(3), 3) + rng.sample(range(3, f), f - 3))
        return tuple(rng.sample(range(f), f))

    x = [draw() for _ in t]
    l = [draw() for _ in t]
    r = [seq(inv(x[z[i]]), inv(l[i]), x[i], x[t[i]], x[t[t[i]]]) for i in range(len(t))]
    ml = {k for k in special.values() if left[k]}
    mr = {back[k] for k in special.values() if not left[k]}
    ml.update(row[0] for row in cycles(z) if not left[row[0]])
    tz = inv(mul(t, z))
    for row in cycles(y):
        if not any(tz[i] in mr for i in row):
            mr.add(tz[row[0]])
    x, l, r = normalize(t, z, y, x, l, r, ml, mr)
    charges = {
        k: frame(l[k], x[k]) if left[k] else frame(r[back[k]], inv(x[k]))
        for k in special.values()
    }

    def actual(i):
        a = t[i] if left[i] else back[i]
        return seq(x[a], x[t[a]])

    products = {i: actual(i) for i in omitted}
    for v in reversed(up):
        d = special[v]
        row = []
        i = u[d]
        while i != d:
            row.append(i)
            i = u[i]
        a = identity
        for i in reversed(row):
            if left[d]:
                a = seq(a, r[i], inv(products[i]))
            else:
                a = seq(inv(products[i]), l[back[i]], a)
        p = seq(charges[d], a, r[d]) if left[d] else seq(l[back[d]], a, charges[d])
        products[d] = products[fw[d]] = p
    assert all(products[i] == actual(i) for i in t)

    # Product X_i X_ti requested by the odd closure or a reverse edge.
    def pair(i):
        return products[inv(t)[i] if left[i] else t[t[i]]]

    a = b = identity
    raw = {}
    for i in omega:
        raw[i] = (a, b)
        a, b = inv(b), seq(inv(a), pair(i))
    q = seq(a, inv(b))
    w = seq(x[omega[0]], inv(b))
    assert seq(w, w) == q

    # Represent a transport by the pair (F,G) in F W G.
    def inverse(data):
        f0, g0 = data
        return inv(g0), seq(inv(q), inv(f0))

    def value(data):
        return seq(data[0], w, data[1])

    odd = {}
    for pos, i in enumerate(omega):
        a0, b0 = raw[i]
        odd[i] = (seq(a0, inv(b)), seq(inv(q), b0)) if pos % 2 else (a0, seq(b, b0))
        assert value(odd[i]) == x[i]

    out = {}
    for v in down:
        root = entry[v]
        if root in omega:
            out[root] = odd[root]
        else:
            mate = bw[root]
            a0, b0 = inverse(out[mate])
            out[root] = (
                (a0, seq(b0, pair(mate))) if left[root] else (seq(pair(root), a0), b0)
            )
        d = special[v]
        while True:
            old = len(out)
            for i in rows[v]:
                if i == d:
                    continue
                if left[i]:
                    p = seq(r[i], inv(products[i]))
                    if i in out:
                        a0, b0 = out[i]
                        out[u[i]] = a0, seq(b0, inv(p))
                    if u[i] in out:
                        a0, b0 = out[u[i]]
                        out[i] = a0, seq(b0, p)
                else:
                    p = seq(inv(products[i]), l[back[i]])
                    if i in out:
                        a0, b0 = out[i]
                        out[u[i]] = seq(inv(p), a0), b0
                    if u[i] in out:
                        a0, b0 = out[u[i]]
                        out[i] = seq(p, a0), b0
            if len(out) == old:
                break
    assert all(value(out[i]) == x[i] for i in t)
    conjugates = []
    for i in omega:
        a0, b0 = odd[i]
        f0, g0 = out[i]
        conjugates.append((seq(inv(a0), f0), seq(b0, inv(g0))))
    for i, p in charges.items():
        a0, b0 = out[i]
        if left[i]:
            conjugates.append((frame(l[i], a0), frame(p, inv(b0))))
        else:
            conjugates.append((frame(p, a0), frame(r[back[i]], inv(b0))))
    assert all(frame(k, w) == p for k, p in conjugates)
    stats["nonidentity comparisons"] += sum(
        k != identity for k, _ in conjugates[: len(omega)]
    )

    def mark(p, part=()):
        return tuple(
            2 * p[i // 2] + ((i % 2) ^ int(i // 2 in part)) for i in range(2 * f)
        )

    parts = orbs(w, *(k for k, _ in conjugates))
    for part in parts:
        labels = [
            seq(mark(out[i][0]), mark(w, part), mark(out[i][1])) for i in range(len(t))
        ]
        stats["proper labels"] += int(len(part) < f)
        assert labels[omega[0]] == mark(x[omega[0]], part)
        for i in t:
            assert seq(labels[i], labels[t[i]], labels[t[t[i]]]) == seq(
                mark(l[i]), labels[z[i]], mark(r[i])
            )
    stats["trials"] += 1


def main():
    rng = Random(1350)
    stats = Counter()
    for r0 in (3, 5, 7, 11):
        for tail in ((), (2,), (6,), (2, 4, 6)):
            t, z, left = packet(r0, tail)
            for side in (left, [not x for x in left]):
                for split in (False, True):
                    check(t, z, side, tuple(range(r0)), split, rng, stats)
    assert all(
        stats[key]
        for key in ("proper labels", "extra products", "nonidentity comparisons")
    )
    print(stats)


if __name__ == "__main__":
    main()
