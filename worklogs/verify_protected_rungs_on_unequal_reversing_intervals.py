"""Verify planar rungs and normal generation on the two protected numerical clocks."""

from math import gcd
from random import Random


def compose(left, right):
    return tuple(left[i] for i in right)


def inverse(p):
    q = list(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def orbits(p):
    done = set()
    out = []
    for i in range(len(p)):
        if i in done:
            continue
        cycle = []
        while i not in done:
            done.add(i)
            cycle.append(i)
            i = p[i]
        out.append(cycle)
    return out


def defect(p):
    return len(p) - len(orbits(p))


def swap(n, i, j):
    p = list(range(n))
    p[i], p[j] = j, i
    return tuple(p)


class Components:
    def __init__(self, n):
        self.parent = list(range(n))

    def root(self, i):
        while self.parent[i] != i:
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i

    def join(self, i, j):
        i, j = self.root(i), self.root(j)
        self.parent[i] = j
        return i != j


def build(orders):
    h = len(orders) // 3
    k = 24*h + 1
    pi = list(range(k))
    for j in range(0, 3*h, 3):
        i, p, q = [8*(v+1) for v in orders[j:j+3]]
        pi[i], pi[p], pi[q] = p, q, i
    station = [3*(pi[j] if r < 2 else j) + r for j in range(k) for r in range(3)]
    lengths = [3 if s != j else 1 for j, s in enumerate(station)]
    offsets = [0]
    for size in lengths:
        offsets.append(offsets[-1] + size)
    a = tuple(offsets[s] + lengths[j]-1-t for j, s in enumerate(station)
              for t in range(lengths[j]))
    n = len(a)
    assert n == 84*h + 3 and gcd(n, 7) == 1
    b = tuple((i+7) % n for i in range(n))
    return a, b


def verify(a, b):
    n = len(a)
    identity = tuple(range(n))
    active = {i for i, j in enumerate(a) if i != j}
    f = inverse(b)
    assert active.isdisjoint(f[x] for x in active)
    t = compose(a, compose(b, inverse(a)))
    d = compose(inverse(t), b)
    v = list(identity)
    for x in active:
        v[f[x]], v[a[x]] = a[x], f[x]
    v = tuple(v)
    first = compose(t, v)
    assert all(first[x] == x for x in active)
    neutral = set(range(n)) - active
    clock = {i: b[b[i]] if b[i] in active else b[i] for i in neutral}
    assert all(first[i] == clock[i] for i in neutral)

    comp = Components(n)
    for i in range(n):
        comp.join(i, d[i])
        comp.join(i, v[i])
    c0 = len({comp.root(i) for i in range(n)})
    assert defect(v) + defect(compose(inverse(v), d)) + defect(d) == 2*(n-c0)

    # Full B at the start of the D-to-identity arc hosts the singleton excursions.
    pin = []
    clock_back = {j: i for i, j in clock.items()}
    for i in sorted(neutral):
        if comp.join(clock_back[i], i):
            assert compose(b, swap(n, f[i], i))[i] == i
            pin.append(i)
    assert len(pin) == c0-1

    prefixes = Components(n)
    for i in pin:
        prefixes.join(i, clock_back[i])
    current = identity
    switches = []
    for cycle in orbits(a):
        switches.extend((cycle[0], q) for q in cycle[:0:-1])
    for x, y in switches:
        s = swap(n, x, y)
        new = compose(current, s)
        # f_x visits w_(new x); w_z exits on K f_(current^-1 z).
        raw = list(b)
        back = inverse(current)
        for z in active:
            raw[f[z]] = new[z]
            raw[z] = clock[f[back[z]]]
        for i in neutral:
            nxt = raw[i]
            reduced_next = raw[nxt] if nxt in active else nxt
            expected = clock[f[y]] if i == f[x] else clock[f[x]] if i == f[y] else clock[i]
            assert reduced_next == expected
        assert len(orbits(raw)) == 2
        prefixes.join(f[x], f[y])
        current = new
    assert current == a
    assert len({prefixes.root(i) for i in neutral}) == 1


if __name__ == '__main__':
    rng = Random(2718)
    cases = 0
    for h in range(1, 7):
        order = list(range(3*h))
        for _ in range(6):
            rng.shuffle(order)
            verify(*build(order))
            cases += 1
    print(f'{cases} guarded inputs passed the two clocks, planar rungs, projected exits and prefix test.')
