"""Recover a mixed sequence of dihedral records from two separate bit strings."""

from functools import cache
from itertools import product
from random import Random

from verify_common_cycle_reorder import flip, read, star, vertices
from verify_connected_site_recorder import connected, record
from verify_five_directed_returns import parts
from verify_splice_mother import dual, order
from verify_uniform_eight_cycle import inv, mul


def encode(t, x, changes, rng):
    """Return the bits and the independent local naming for the final assertion."""
    tree, _ = order((t, x, None), rng)
    full = mul(t, tree)
    sites = [0]
    for p in sites:
        if full[p] == 0:
            break
        sites.append(full[p])
    assert len(sites) == len(t)
    names = inv(sites)
    code = []
    for p in sites:
        code.extend((int(tree[p] == p), int(names[p] > names[x[p]])))
    for p in sites:
        for active, flip_bit in reversed(changes[p]):
            code.extend((1, active, flip_bit))
        code.append(0)
    return tuple(code), names


def unpack(code, m):
    stream = iter(code)
    stacks = [[], []]
    x, tree = [None] * m, list(range(m))
    for p in range(m):
        side, closing = next(stream), next(stream)
        if closing:
            q = stacks[side].pop()
            x[p], x[q] = q, p
            if side == 0:
                tree[p], tree[q] = q, p
        else:
            stacks[side].append(p)
    assert stacks == [[], []]
    t = tuple((q + 1) % m for q in tree)
    changes = [[] for _ in range(m)]
    for row in changes:
        while next(stream):
            row.append((next(stream), next(stream)))
    assert next(stream, None) is None

    entries = [[] for _ in range(m)]

    @cache
    def birth(p):
        q = t[p]
        for active, flip_bit in changes[p]:
            entries[p].append((q, active, flip_bit))

            def step(z, flip_bit=flip_bit):
                return birth(x[z] if flip_bit else z)

            if active:
                q = step(x[step(step(step(x[q])))])
            else:
                q = step(step(step(q)))
        return q

    return t, tuple(x), tuple(birth(p) for p in range(m)), entries


def decode(initial, m, codes):
    """Only the base, final degree and two separately rooted records are known."""
    charts = [unpack(code, m) for code in codes]
    to_other = [{}, {}]
    y = [{}, {}]

    def put(d, a, b):
        assert d.setdefault(a, b) == b

    def align(j, a, b):
        put(to_other[j], a, b)
        put(to_other[1 - j], b, a)

    def match(j, a, b):
        put(y[j], a, b)
        put(y[j], b, a)

    names = []
    for t, (_, x, birth, _) in zip(vertices(initial)[:2], charts):
        lab = {0: 0}
        queue = [0]
        for p in queue:
            for q, w in [(t[p], birth[lab[p]]), (initial[1][p], x[lab[p]])]:
                if q not in lab:
                    queue.append(q)
                put(lab, q, w)
        assert len(lab) == len(t)
        names.append(lab)
    for p, q in enumerate(initial[2]):
        align(0, names[0][p], names[1][p])
        match(0, names[0][p], names[0][q])

    def extend(j, u, other_u, flip_bit):
        _, x, b, _ = charts[j]
        _, xx, bb, _ = charts[1 - j]

        def change(p):
            return x[p] if flip_bit else p

        def step(p):
            return b[change(p)]

        v, vv = x[u], xx[other_u]
        w, ww = step(step(v)), bb[xx[vv] if flip_bit else vv]
        for s, z in [(u, other_u), (v, vv), (w, ww), (x[w], xx[ww])]:
            align(j, s, z)
        match(j, change(v), change(step(v)))
        match(j, change(w), change(x[step(w)]))

    used = set()
    while len(used) < m:
        for j in range(2):
            f = to_other[j]
            for p, q in list(y[j].items()):
                if p in f and q in f:
                    match(1 - j, f[p], f[q])
        f = to_other[0]
        ready = [p for p in f if p not in used and p in y[0] and y[0][p] in f]
        assert ready
        for p in ready:
            used.add(p)
            a = charts[0][3][p]
            d = charts[1][3][f[y[0][p]]]
            for (u, active, e), (v, other_active, g) in zip(a, d, strict=True):
                assert active != other_active and e == g
                if active:
                    extend(0, u, v, e)
                else:
                    extend(1, v, u, e)
    assert len(f) == len(y[0]) == len(y[1]) == m
    a, x = charts[0][:2]
    d, xx = charts[1][:2]
    result = a, x, tuple(y[0][i] for i in range(m))
    for i in range(m):
        assert f[x[i]] == xx[f[i]]
        assert f[a[y[0][i]]] == d[f[i]]
    return result, f


def orient(h, side, e):
    if side:
        h = dual(h)
    if e:
        h = flip(h)
    return h


class Trial:
    def __init__(self, initial, rng):
        self.initial = self.h = initial
        self.rng = rng
        self.log = [[[] for _ in initial[0]] for _ in range(2)]

    def add(self, side, e, selection):
        before = vertices(self.h)
        h = orient(self.h, side, e)
        if isinstance(selection, int):
            selection = connected(h, selection, self.rng)
        self.h = orient(record(h, selection, self.rng), side, e)
        after = vertices(self.h)
        for j in range(2):
            for p, q in enumerate(before[j]):
                if after[j][p] != q:
                    assert after[j][p] == len(before[j]) + 4 * selection.index(q)
                    self.log[j][p].append((int(j == side), e))
            self.log[j].extend([] for _ in range(4 * len(selection)))

    def check(self):
        m = len(self.h[0])
        codes, names = zip(
            *[
                encode(t, self.h[1], log, self.rng)
                for t, log in zip(vertices(self.h)[:2], self.log)
            ]
        )
        r = (m - len(self.initial[0])) // 4
        assert all(len(code) == 3 * m + 3 * r for code in codes)
        action, align = decode(self.initial, m, codes)
        assert all(align[i] == j for i, j in zip(*names))
        assert action == tuple(mul(names[0], p, inv(names[0])) for p in self.h)


def main():
    rng = Random(42449)
    modes = list(product(range(2), repeat=2))
    # All consecutive mode choices, with disjoint contacts and then repeated
    # overwrites on one old source. No insertion times are in the records.
    for first, second in product(modes, repeat=2):
        h = Trial(star(5), rng)
        h.check()
        h.add(*first, [0])
        h.add(*second, [1])
        for side, e in [first, second, first]:
            h.add(side, e, [h.h[0][0]])
        h.check()

    # A disconnected base matching pair, a two-stage selection on several
    # parts, then mixed operations with arbitrary overlaps on the growing set.
    base = Trial(dual(star(4)), rng)
    base.add(1, 1, [0, 1])
    for _ in range(6):
        h = Trial(base.h, rng)
        selection = rng.sample(range(len(h.h[0])), 5)
        for side in range(2):
            t = vertices(h.h)[side]
            blocks = parts(read(t, selection), read(mul(t, h.h[1]), selection))
            rng.shuffle(blocks)
            for block in blocks:
                h.add(side, 0, [selection[i] for i in block])
        for r in [2, 4, 3, 5]:
            h.add(*rng.choice(modes), r)
        h.check()
    print(
        "Two plane records recover rooted actions for mixed and disconnected histories"
    )


if __name__ == "__main__":
    main()
