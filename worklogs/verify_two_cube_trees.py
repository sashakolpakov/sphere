"""Forward and reverse trees, charged cycles, and Schreier reconstruction."""

from collections import Counter
from random import Random

from verify_bank_exchange import cycles
from verify_cube_block_tree import order, tree, y_of
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def seq(*ps):
    return mul(*reversed(ps))


def frame(p, g):
    return seq(inv(g), p, g)


def rooted(u, matching, pin):
    block = {j: i for i, row in enumerate(cycles(u)) for j in row}
    rows = cycles(u)
    root = block[pin]
    distinguished = {root: pin}
    queue = [root]
    for v in queue:
        for i in rows[v]:
            j = matching[i]
            if block[j] not in distinguished:
                distinguished[block[j]] = j
                queue.append(block[j])
    assert len(queue) == len(rows) == (len(u) + 1) // 2
    return distinguished, queue


def lift(t, x):
    f = len(x[0])
    return tuple(f * t[i] + p for i in range(len(t)) for p in x[i])


def structure(t, z, flip, stats):
    y = y_of(t, z)
    assert o(y, z) == c(mul(inv(y), z)) == 1
    assert c(y) + c(z) == len(t) + 1
    assert order(t, z) == 2
    owner, pin, depth, _ = tree(t, z)
    left = [depth[owner[i]] % 2 == flip for i in range(len(t))]
    assert all((i == pin or left[i] != left[t[i]]) and left[i] == left[z[i]] for i in t)
    forward = list(range(len(t)))
    reverse = forward.copy()
    for i in t:
        if left[i]:
            j = t[t[t[i]]]
            k = inv(t)[i]
            forward[i], forward[j] = j, i
            reverse[i], reverse[k] = k, i
    back = inv(mul(t, t))
    u = tuple(z[k] if left[k] else z[back[k]] for k in range(len(t)))
    assert all(left[k] or y[t[u[k]]] == t[k] for k in t)
    selected, order1 = rooted(u, forward, pin)
    start, order2 = rooted(u, reverse, pin)
    stats["different matchings"] += int(forward != reverse)
    stats["new entry slots"] += sum(selected[v] != start[v] for v in selected)
    return y, pin, left, forward, reverse, back, u, selected, order1, start, order2


def normalize(t, z, y, x, l, r, omit_l, omit_r):
    f = len(x[0])
    identity = tuple(range(f))
    # All bare arrows of Y in slot notation go from t z i to t^3 i.
    arrows = []
    for i in t:
        if i not in omit_l:
            arrows.append((i, z[i], l[i]))
        if i not in omit_r:
            arrows.append((t[z[i]], y[t[z[i]]], r[i]))
    assert len(arrows) == len(t) - 1
    gauges = {0: identity}
    while len(gauges) < len(t):
        before = len(gauges)
        for i, j, q in arrows:
            if i in gauges:
                gauges[j] = seq(gauges[i], q)
            if j in gauges:
                gauges[i] = seq(gauges[j], inv(q))
        assert before < len(gauges)

    def adjust(i, j, p):
        return seq(gauges[i], p, inv(gauges[j]))

    xs = [adjust(i, t[i], x[i]) for i in range(len(t))]
    ls = [adjust(i, z[i], l[i]) for i in range(len(t))]
    rs = [adjust(t[z[i]], y[t[z[i]]], r[i]) for i in range(len(t))]
    assert all(i in omit_l or ls[i] == identity for i in t)
    assert all(i in omit_r or rs[i] == identity for i in t)
    return xs, ls, rs


def trial(t, z, flip, mode, rng, stats):
    y, pin, left, forward, reverse, back, u, selected, order1, start, order2 = (
        structure(t, z, flip, stats)
    )
    f = 7 if mode != "planted" else 3
    identity = tuple(range(f))

    def draw():
        if mode == "split":
            return tuple(rng.sample(range(3), 3) + rng.sample(range(3, f), f - 3))
        return tuple(rng.sample(range(f), f))

    x = [draw() for _ in t]
    if mode == "planted":
        w = cyc(f, tuple(range(f)))
        x = [w if side else inv(w) for side in left]
    l, r = [identity] * len(t), [identity] * len(t)
    for i in t:
        triple = seq(x[i], x[t[i]], x[t[t[i]]])
        if mode in {"planted", "bare"}:
            if not left[i]:
                l[i] = seq(triple, inv(x[z[i]]))
            else:
                r[i] = seq(inv(x[z[i]]), triple)
        else:
            l[i] = draw()
            r[i] = seq(inv(x[z[i]]), inv(l[i]), triple)
    omit_l = {i for i in selected.values() if left[i]}
    omit_r = {back[k] for k in selected.values() if not left[k]}
    omit_l.update(row[0] for row in cycles(z) if not left[row[0]])
    index = inv(mul(t, z))
    for row in cycles(y):
        if not any(index[i] in omit_r for i in row):
            omit_r.add(index[row[0]])
    x, l, r = normalize(t, z, y, x, l, r, omit_l, omit_r)
    if mode == "planted":
        h = lift(t, x)
        zz = lift(z, l)
        yy = y_of(h, zz)
        assert o(yy, zz) == 1 and c(yy) + c(zz) + c(mul(inv(yy), zz)) == len(h) + 2
        if len(h) <= 55:
            assert order(h, zz) == 2
            stats["upstairs"] += 1

    # One encoded permutation for each distinguished slot.
    sent = {}
    for i in selected.values():
        sent[i] = frame(l[i], x[i]) if left[i] else frame(r[back[i]], inv(x[i]))
    if mode in {"planted", "bare"}:
        assert set(sent.values()) == {identity}
    values = {}
    rows = cycles(u)
    # Forward tree computation.
    for v in reversed(order1):
        d = selected[v]
        k = u[d]
        slots = []
        while k != d:
            slots.append(k)
            k = u[k]
        a = identity
        for k in reversed(slots):
            if left[d]:
                a = seq(a, r[k], inv(values[k]))
            else:
                a = seq(inv(values[k]), l[back[k]], a)
        values[d] = seq(sent[d], a, r[d]) if left[d] else seq(l[back[d]], a, sent[d])
        values[forward[d]] = values[d]
    assert len(values) == len(t)
    for i in t:
        j = i if left[i] else back[i]
        assert values[i] == (
            seq(x[t[i]], x[t[t[i]]]) if left[i] else seq(x[j], x[t[j]])
        )

    # The reverse tree need not enter the cycle at its distinguished slot.
    const = {pin: identity}
    for v in order2:
        d = selected[v]
        a = start[v]
        if a != pin:
            b = reverse[a]
            if left[a]:
                const[a] = seq(inv(const[b]), values[mul(t, t)[b]])
            else:
                const[a] = seq(values[mul(t, t)[a]], inv(const[b]))
        while True:
            count = len(const)
            for i in rows[v]:
                if i == d:
                    continue
                if left[i]:
                    end = seq(r[i], inv(values[i]))
                    if i in const:
                        const[u[i]] = seq(const[i], inv(end))
                    if u[i] in const:
                        const[i] = seq(const[u[i]], end)
                else:
                    begin = seq(inv(values[i]), l[back[i]])
                    if i in const:
                        const[u[i]] = seq(inv(begin), const[i])
                    if u[i] in const:
                        const[i] = seq(begin, const[u[i]])
            if len(const) == count:
                break
    assert len(const) == len(t)
    w = x[pin] if left[pin] else inv(x[pin])
    square = values[pin] if left[pin] else inv(values[pin])
    assert square == seq(w, w)
    for i in t:
        assert x[i] == (seq(w, const[i]) if left[i] else seq(const[i], inv(w)))
    gens = [(square, square)]
    a_list = []
    for d, p in sent.items():
        q = l[d] if left[d] else r[back[d]]
        a_list.append(q)
        qw = frame(p, inv(const[d])) if left[d] else frame(p, const[d])
        assert qw == frame(q, w)
        gens.extend([(q, qw), (qw, frame(q, square))])
    components = orbs(w, *a_list)
    if len(components) == 1:
        queue = [0]
        out = {0: w[0]}
        for u0 in queue:
            for s, s1 in gens:
                if s[u0] not in out:
                    out[s[u0]] = s1[out[u0]]
                    queue.append(s[u0])
        assert out == dict(enumerate(w))
        stats["Schreier"] += 1

    # Binary labels by permutations on two copies.
    def marked(p, part=()):
        return tuple(
            2 * p[i // 2] + ((i % 2) ^ int(i // 2 in part)) for i in range(2 * f)
        )

    for part in components:
        omega = marked(w, part)
        xs = [
            seq(omega, marked(const[i]))
            if left[i]
            else seq(marked(const[i]), inv(omega))
            for i in range(len(t))
        ]
        assert xs[pin] == marked(x[pin], part)
        for i in t:
            assert seq(marked(l[i]), xs[z[i]], marked(r[i])) == seq(
                xs[i], xs[t[i]], xs[t[t[i]]]
            )
        stats["proper labels"] += int(len(part) < f)
    stats["trials"] += 1


def packet(sizes, linear):
    n = 2 * sum(sizes) + 1
    tc = []
    zc = [0]
    pairs = []
    a = 1
    connector = 0
    for l in sizes:
        tc.append(tuple(range(a, a + 2 * l)))
        zc.append(a)
        pairs.append((connector, a))
        connector = a + 1
        a += 2 * l
    return cyc(n, *tc), cyc(n, *pairs) if linear else cyc(n, tuple(zc))


def main():
    rng = Random(182)
    stats = Counter()
    for sizes in ((), (1,), (2,), (3,), (8,), (1, 2, 3), (4, 3, 4), (1, 2, 3, 4, 5, 6)):
        for linear in (True, False):
            t, z = packet(sizes, linear)
            for flip in (0, 1):
                for mode in ("planted", "bare", "mixed", "split"):
                    trial(t, z, flip, mode, rng, stats)
    assert all(
        stats[k]
        for k in (
            "different matchings",
            "new entry slots",
            "Schreier",
            "proper labels",
            "upstairs",
        )
    )
    print(stats)


if __name__ == "__main__":
    main()
