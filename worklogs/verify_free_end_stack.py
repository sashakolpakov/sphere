"""Free-end insertion distances, reversed reads and stack replays."""

from collections import Counter
from dataclasses import dataclass
from math import log2
from random import Random


def successors(row):
    return dict(zip(row, row[1:] + row[:1]))


def inverse(p):
    return {v: k for k, v in p.items()}


def relative(p, q):
    prev = inverse(successors(p))
    return {i: prev[j] for i, j in successors(q).items()}


def splice(order, slot, *marks):
    i = order.index(slot) + 1
    return order[:i] + list(marks) + order[i:]


def orbit(p, i):
    row = [i]
    while p[row[-1]] != i:
        row.append(p[row[-1]])
    return row


def orbits(p):
    used = set()
    for i in p:
        if i not in used:
            row = orbit(p, i)
            used.update(row)
            yield row


def regions(row, blue):
    active = set()
    parts = {}
    for i in row:
        if (i % 4 >= 2) == blue:
            active.symmetric_difference_update([i // 2])
        parts.setdefault(frozenset(active), []).append(i)
    assert not active
    return {i: r for r in parts.values() for i in r}


def potential(p, q):
    return sum(log2(len(o)) for o in orbits(relative(p, q))) + sum(
        log2(len(r)) / len(r)
        for row in (p, q)
        for c in (0, 1)
        for r in regions(row, c).values()
    )


def distance(row, x, y):
    a = (row.index(y) - row.index(x)) % len(row)
    return a if 2 * a <= len(row) else a - len(row)


def move(row, i, d):
    return row[(row.index(i) + d) % len(row)]


def trace(old, new, r, dist):
    f, g = (old, new) if dist >= 0 else (inverse(old), inverse(new))
    for n in range(abs(dist)):
        if f[r] != g[r]:
            return n, r if dist >= 0 else f[r], f[r] if dist >= 0 else r
        r = f[r]
    return None


def reverse_cut(old, r, dist, detail):
    # The decoder has neither cutting mark yet.
    a = b = p = None
    if detail is None:
        p = move(orbit(old, r), r, dist)
    else:
        n, use_a = detail
        at = move(orbit(old, r), r, n if dist >= 0 else -n)
        if use_a:
            a = old[at] if dist >= 0 else at
        else:
            b = at if dist >= 0 else inverse(old)[at]
    return a, b, p


def trans(x, y, z):
    return y if x == z else z if x == y else x


def exhaustive_cuts():
    hist = Counter()
    for n in range(1, 10):
        row = list(range(n))
        old = successors(row)
        for a in row:
            for b in row:
                # Use an independent transposition implementation since a pair
                # of full orders cannot realize an even single relative cycle.
                e = {**old, n: n}
                new = {i: trans(e[trans(i, b, n)], a, n) for i in e}
                j = (b - a) % n
                assert sorted(len(o) for o in orbits(new)) == sorted([j + 1, n - j])
                for r in row:
                    for p in orbit(new, r):
                        d = distance(orbit(new, r), r, p)
                        for dist in (
                            {d, -d} if 2 * abs(d) == len(orbit(new, r)) else {d}
                        ):
                            cut = trace(old, new, r, dist)
                            if cut:
                                t, possible_b, possible_a = cut
                                detail = (t, possible_a == a)
                                assert possible_a == a or possible_b == b
                                hist[dist > 0, detail[1]] += 1
                            else:
                                detail = None
                            x, y, z = reverse_cut(old, r, dist, detail)
                            assert x == a or y == b or z == p
    assert len(hist) == 4


@dataclass(frozen=True)
class Step:
    key: int
    swap: bool
    blue: bool
    a: int
    b: int
    p: int
    r: int
    d: int

    def marks(self):
        x = 4 * self.key + (0 if self.blue else 2)
        u = x ^ 2
        return x, x + 1, u, u + 1

    def roots(self):
        _, y, _, v = self.marks()
        r = self.b if self.r == v else self.r
        d = self.b if self.d == v else r if self.d == y else self.d
        return self.a, self.b, self.a if self.p == v else self.p, r, d

    def slots(self):
        a, b, p, r, d = self.roots()
        return {
            (self.swap, a),
            (self.swap, p),
            (not self.swap, b),
            (not self.swap, r),
            (not self.swap, d),
        }

    def forward(self, orders):
        p, q = orders[::-1] if self.swap else orders
        x, y, u, v = self.marks()
        pp = splice(splice(p, self.a, v), self.p, x, u, y)
        qq = splice(splice(splice(q, self.b, v), self.r, x, y), self.d, u)
        return (qq, pp) if self.swap else (pp, qq)

    def code(self, orders):
        p, q = orders[::-1] if self.swap else orders
        _, y, _, v = self.marks()
        a, b, p0, _, d0 = self.roots()
        old = relative(p, q)
        new = relative(splice(p, a, v), splice(q, b, v))
        dist = (
            distance(orbit(old, a), a, b),
            distance(orbit(new, self.r), self.r, self.p),
            distance(regions(p, self.blue)[a], a, p0),
            distance(regions(q, self.blue)[b], b, d0),
        )
        flags = self.p == v, self.r == v, self.d == v, self.d == y
        cut = trace(old, new, self.r, dist[1]) if self.r != v else None
        detail = None if cut is None else (cut[0], cut[2] == a)
        return self.swap, self.blue, dist, flags, detail


def decode(orders, key, role, anchor, record):
    swap, blue, (ab, rp, ap, bd), (pv, rv, dv, dy), detail = record
    p, q = orders[::-1] if swap else orders
    v = 4 * key + (3 if blue else 1)
    y = v ^ 2
    old = relative(p, q)
    left, right = regions(p, blue), regions(q, blue)
    a = b = None
    if role == 0:
        a = anchor
    elif role == 1:
        b = anchor
    elif role == 2:
        a = move(left[anchor], anchor, -ap)
    elif role == 4:
        b = move(right[anchor], anchor, -bd)
    elif rv:
        b = anchor
    else:
        a, b, pp = reverse_cut(old, anchor, rp, detail)
        if pp is not None:
            a = move(left[pp], pp, -ap)
    if a is None:
        a = move(orbit(old, b), b, -ab)
    if b is None:
        b = move(orbit(old, a), a, ab)
    pp = v if pv else move(left[a], a, ap)
    new = relative(splice(p, a, v), splice(q, b, v))
    rr = move(orbit(new, pp), pp, -rp)
    assert (rr == v) == rv
    dd = v if dv else y if dy else move(right[b], b, bd)
    return Step(key, swap, blue, a, b, pp, rr, dd)


def choose(orders, key, rng):
    swap, blue = rng.choice([0, 1]), rng.choice([0, 1])
    p, q = orders[::-1] if swap else orders
    v = 4 * key + (3 if blue else 1)
    a = rng.choice(p)
    b = rng.choice(orbit(relative(p, q), a))
    pp = rng.choice(regions(p, blue)[a] + [v])
    new = relative(splice(p, a, v), splice(q, b, v))
    rr = rng.choice(orbit(new, pp))
    opts = regions(q, blue)[b] + [v]
    dd = rng.choice(opts + ([v ^ 2] if rr in opts else []))
    return Step(key, swap, blue, a, b, pp, rr, dd)


def replay(seed, n, rng, stats):
    final = seed
    steps = []
    deps = {}
    for key in range(1, n + 1):
        step = choose(final, key, rng)
        deps[key] = {
            j.key
            for j in steps
            if set(j.marks()) & set(step.roots()) or j.slots() & step.slots()
        }
        steps.append(step)
        final = step.forward(final)
    stack = []

    def push(parent):
        ready = [step for step in steps if deps[step.key] == set()]
        if parent is None:
            ready.sort(key=lambda j: min(i for side, i in j.slots() if not side))
        else:
            rng.shuffle(ready)
        for j in ready:
            if parent is None:
                role = 1 if j.swap else 0
            else:
                common = set(parent.marks() + parent.roots())
                role = rng.choice([i for i, a in enumerate(j.roots()) if a in common])
            stack.append((j, role, j.roots()[role]))
            deps[j.key] = None

    push(None)
    current = seed
    renamed = seed
    names = {i: i for i in seed[0]}
    actual = []
    charge = 0
    while stack:
        step, role, root = stack.pop()
        actual.append(step.key)
        record = step.code(current)
        for i, anchor in enumerate(step.roots()):
            assert decode(current, step.key, i, anchor, record) == step
        decoded = decode(renamed, len(actual), role, names[root], record)
        names.update(zip(step.marks(), decoded.marks()))
        out = step.forward(current)
        renamed = decoded.forward(renamed)
        assert tuple([names[x] for x in r] for r in out) == renamed
        cost = sum(log2(1 + abs(k)) for k in record[2])
        assert cost <= potential(*out) - potential(*current) + 8 + 1e-9
        charge += cost
        current = out
        for remaining in deps.values():
            if remaining is not None:
                remaining.discard(step.key)
        push(step)
    assert current == final and len(actual) == n
    assert charge <= potential(*final) + 8 * n
    stats["reordered"] += actual != sorted(actual)
    stats["steps"] += n


def main():
    exhaustive_cuts()
    rng = Random(851)
    stats = Counter()
    for _ in range(30):
        replay(([0, 2, 1, 3], [0, 1, 2, 3]), 32, rng, stats)
    assert stats["reordered"]
    print("Both cut directions and all five anchors checked", dict(stats))


if __name__ == "__main__":
    main()
