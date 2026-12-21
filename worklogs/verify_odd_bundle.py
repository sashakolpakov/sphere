"""Check the reversal and common-product transfer on directed rotation systems."""

from itertools import permutations
from random import Random


def times(*perms):
    first, *tail = perms
    for p in tail:
        first = tuple(first[i] for i in p)
    return first


def inv(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def cycles(p):
    seen = set()
    out = []
    for i in range(len(p)):
        if i in seen:
            continue
        row = []
        while i not in seen:
            row.append(i)
            seen.add(i)
            i = p[i]
        out.append(tuple(row))
    return out


def connected(a, b):
    have = {0}
    while True:
        add = {p[i] for p in (a, b) for i in have} - have
        if not add:
            return len(have) == len(a)
        have.update(add)


def plane(w, d):
    n = len(w)
    assert sorted(d) == sorted(w) == list(range(n))
    assert connected(w, d)
    assert sum(len(cycles(p)) for p in (w, d, times(w, d))) == n + 2


GROUP = tuple(permutations(range(5)))
ONE = GROUP[0]


def word(values):
    return times(ONE, *values)


def power(u, p):
    return word([u if p >= 0 else inv(u)] * abs(p))


def after(x, u):
    return times(inv(x), u, x)


def stage(values, bit):
    total = word(values)
    xs = [times(inv(word(values[:i])), power(total, bit)) for i in range(len(values))]
    out = [after(x, u) for x, u in zip(xs, values, strict=True)]
    assert word(out[::-1]) == total
    return out[::-1], xs


def gate_labels(incoming, bit):
    """Use the full length 2r+1 formulas including the passive transports."""
    r = len(incoming)
    n = 2 * r + 1
    u = incoming + [ONE] * (r + 1)
    d = []
    x = []
    for i in range(n):
        suffix = u[i:] + u[:i]
        if bit:
            x.append(word(suffix[: r + 1]))
            d.append(word(suffix))
        else:
            x.append(inv(word(suffix[r + 1 :])))
            d.append(inv(word(suffix)))
    predicted, labels = stage(incoming, bit)
    assert labels == x[:r]
    for i in range(n):
        j = (i + r + 1) % n
        assert times(inv(d[i]), x[i], x[j]) == u[i]
        assert after(x[i], d[i]) == d[j]
        product = word(x[(i + j * (r + 1)) % n] for j in range(n))
        assert power(d[i], r + bit) == product
    return u, d, x, predicted


def check_inverse(rng):
    for n in range(1, 17):
        start = rng.choices(GROUP, k=n)
        values = start[:]
        wires = list(range(n))
        costs = [ONE] * n
        schedule = []
        for _ in range(6):
            lo = rng.randrange(n)
            end = rng.randrange(lo + 1, n + 1)
            schedule.append((lo, end, rng.randrange(2)))
        for undo in [False, True]:
            for lo, end, bit in reversed(schedule) if undo else schedule:
                if undo:
                    for i in range(lo, end):
                        costs[wires[i]] = times(costs[wires[i]], inv(values[i]))
                out, xs = stage(values[lo:end], bit ^ undo)
                for j, i in enumerate(range(lo, end)):
                    costs[wires[i]] = times(costs[wires[i]], xs[j])
                values[lo:end] = out
                wires[lo:end] = reversed(wires[lo:end])
                assert values == [after(costs[i], start[i]) for i in wires]
        assert wires == list(range(n))
        assert costs == [ONE] * n and values == start


class Expansion:
    def __init__(self, r, bits):
        """Close two reversals through r vertices, each with a correction."""
        self.r = r
        self.bits = bits
        self.w = []
        self.t = []
        self.d = []
        self.slopes = []
        self.active = [self.add(1, (1, -1)) for _ in range(r)]
        self.correct = [self.add(1, (-1, 3)) for _ in range(r)]
        self.gate = [self.add(2 * r + 1, (-r - b, 1)) for b in bits]
        a, b = self.gate
        out = r + 1
        self.passive = set()
        for start in self.gate:
            self.d[start + r] = start + r
            self.passive.update(range(start + r, start + 2 * r + 1))
        for i in range(r):
            j = r - 1 - i
            # Original links in the common-product insertion.
            self.d[self.active[i]] = self.correct[i]
            self.d[self.correct[i]] = a + i
            self.d[a + out + i] = b + j
            self.d[b + out + j] = self.active[i]
            # The two extra parallel links. The second already bypasses
            # the consecutive passive slots at the correction and active site.
            self.d[b + j] = a + out + i
            self.d[a + i] = b + out + j
        plane(self.w, self.d)
        self.markers = []
        for cycle in cycles(times(self.d, self.t)):
            if cycle[0] not in self.passive:
                assert self.passive.isdisjoint(cycle)
                continue
            assert self.passive.issuperset(cycle)
            anchor = self.add(1, (-1, 2))
            edge = self.t[cycle[0]]
            self.d[anchor] = self.d[edge]
            self.d[edge] = anchor
            self.markers.append(anchor)
        plane(self.w, self.d)
        assert list(times(self.t, self.t)) == self.w
        self.k = times(self.d, self.t)
        self.check_recovery()
        self.check_cost()

    def add(self, n, slope):
        start = len(self.w)
        self.w.extend(start + (i + 1) % n for i in range(n))
        self.t.extend(start + (i + (n + 1) // 2) % n for i in range(n))
        self.d.extend([None] * n)
        self.slopes.append((start, n, *slope))
        return start

    def check_recovery(self):
        # Filter slots by their role, without using any edge across a
        # passive corner. Recover the closed numeric program on the old wires.
        orig_out = set(self.active + self.correct)
        orig_in = orig_out.copy()
        for start in self.gate:
            orig_in.update(range(start, start + self.r))
            orig_out.update(range(start + self.r + 1, start + 2 * self.r + 1))
        assert {self.d[i] for i in orig_out} == orig_in
        assert {self.t[i] for i in orig_in} == orig_out
        for cycle in cycles(self.k):
            if cycle[0] in orig_in:
                assert orig_in.issuperset(cycle)
                assert (
                    len(cycle) == 4 and len(set(cycle).intersection(self.active)) == 1
                )
            else:
                assert len(set(cycle).intersection(self.markers)) == 1

    def check_cost(self):
        n = self.r
        s = len(self.markers)
        assert len(self.w) == n + n + 4 * n + 2 + s
        assert s <= 2 * (n + 1)
        w = sum(abs(a) + length * abs(b) for _, length, a, b in self.slopes)
        assert w == 2 * n + 4 * n + 6 * n + 2 + sum(self.bits) + 3 * s
        assert len(self.w) - n <= 7 * n + 4
        assert w - 2 * n <= 16 * n + 10

    def check_labels(self, inputs):
        """Check every raw relation around the two closed bundles."""
        total = word(inputs)
        exponent = sum(self.bits) - 1
        assert not exponent or total == ONE
        x = [None] * len(self.t)
        d = x[:]
        u = x[:]
        for i, a in enumerate(self.active):
            u[a] = x[a] = d[a] = inputs[i]
            p = self.correct[i]
            u[p] = inputs[i]
            d[p] = power(u[p], -3)
            x[p] = inv(u[p])
        cur = inputs
        for start, bit in zip(self.gate, self.bits, strict=True):
            us, ds, xs, cur = gate_labels(cur, bit)
            end = start + 2 * self.r + 1
            x[start:end] = xs
            u[start:end] = us
            d[start:end] = ds
        assert cur == inputs
        for marker in self.markers:
            i = self.k[marker]
            factors = []
            while i != marker:
                factors.append(x[i])
                i = self.k[i]
            u[marker] = ONE
            x[marker] = inv(word(factors))
            d[marker] = power(x[marker], 2)
        for i, j in enumerate(self.t):
            assert times(inv(d[i]), x[i], x[j]) == u[i]
            assert after(x[i], d[i]) == d[j]
            assert after(x[i], u[i]) == u[self.k[i]]
        for cycle in cycles(self.k):
            for j, i in enumerate(cycle):
                assert word(x[h] for h in cycle[j:] + cycle[:j]) == u[i]
        for i, size, a, b in self.slopes:
            sequence = []
            at = i
            for _ in range(size):
                sequence.append(x[at])
                at = self.t[at]
            assert at == i
            assert times(power(d[i], a), power(word(sequence), b)) == ONE


def mixed_indices(neg):
    l = len(neg)
    top = [2 * j for j in range(l)]
    bottom = [i + 2 * l + (not g) for i, g in zip(top, neg, strict=True)]
    return top, bottom


def check_mixed_rotation(neg):
    """Close a mixed gate and its reflected list with parallel links."""
    size = 4 * len(neg) + 1
    w = []
    t = []
    d = []
    for base in (0, size):
        w.extend(base + (i + 1) % size for i in range(size))
        t.extend(base + (i + (size + 1) // 2) % size for i in range(size))
        d.extend(range(base, base + size))
    top, bottom = mixed_indices(neg)
    top2, bottom2 = mixed_indices(neg[::-1])
    for a, b in ((top, bottom2), (bottom, top2)):
        for i, j in zip(a, b[::-1], strict=True):
            d[i], d[size + j] = size + j, i
    assert w == list(times(t, t))
    plane(w, d)
    for i, (a, b) in enumerate(zip(top, bottom, strict=True)):
        assert (t[b] == a) if neg[i] else (t[a] == b)


def signed_reversal(values, neg, bit):
    """Construct the physical tripled stage with one local feedback per up wire."""
    signs = []
    idx = []
    for g in neg:
        idx.append(len(signs))
        signs.extend([True, True, False] if g else [False])
    check_mixed_rotation(signs)
    top, bottom = mixed_indices(signs)
    half = 2 * len(signs)
    u = [ONE] * (2 * half + 1)
    for i, (j, g) in enumerate(zip(idx, neg, strict=True)):
        if g:
            xw = word(values[:i]) if bit else inv(word(values[i:]))
            v = after(inv(xw), inv(values[i]))
            u[bottom[j]], u[bottom[j + 1]] = v, inv(v)
            j += 2
        u[top[j]] = values[i]

    def gate(at):
        tail = u[at:] + u[:at]
        return word(tail[: half + 1]) if bit else inv(word(tail[half + 1 :]))

    z = []
    for i, (j, g) in enumerate(zip(idx, neg, strict=True)):
        if not g:
            z.append(gate(top[j]))
            continue
        xw, xp, xd = gate(bottom[j]), gate(bottom[j + 1]), gate(top[j + 2])
        v = u[bottom[j]]
        assert xp == times(inv(v), xw)
        assert after(xw, v) == inv(values[i])
        assert after(xp, inv(v)) == values[i]
        common = inv(times(xw, xd))
        a = after(inv(common), v)
        # Physical auxiliary gate on (p,w,extra), measured upwards.
        triple = [inv(a), a, common]
        cur, x = stage(triple, 1)
        cur, y = stage(cur, 1)
        assert cur == [after(common, t) for t in triple]
        assert cur[-1] == common
        for val, s, t in zip(triple, x, y[::-1], strict=True):
            assert times(inv(val), s, t) == common
        assert times(common, xp, xd) == inv(a)
        assert after(xd, values[i]) == inv(a)
        assert times(common, xw) == inv(xd)
        z.append(inv(times(common, xw)))
    out = [after(x, v) for x, v in zip(z, values, strict=True)][::-1]
    assert (out, z) == stage(values, bit)
    return out, z


def signed_bundle(inputs, neg, bit):
    cur, x = signed_reversal(inputs, neg, bit)
    out, y = signed_reversal(cur, neg[::-1], bit)
    z = [times(inv(v), s, t) for v, s, t in zip(inputs, x, y[::-1], strict=True)]
    assert z == [power(word(inputs), 2 * bit - 1)] * len(inputs)
    assert out == [after(t, v) for t, v in zip(z, inputs, strict=True)]
    return out, z


def check_signed(rng):
    for r in range(1, 12):
        values = rng.choices(GROUP, k=r)
        for up in (False, True):
            for bit in (0, 1):
                for k in range(1, r + 1):
                    signed_reversal(values, [up] * k + [not up] * (r - k), bit)
                signs = [up] + rng.choices([True, False], k=r - 1)
                signed_bundle(values, signs, bit)
        for p in (0, 1, -1, 2, -3):
            v = rng.choice(GROUP)
            u = values[:-1]
            u.append(times(inv(word(u)), power(v, -p)))
            signs = rng.choices([True, False], k=r)
            out, x = signed_bundle(u + [v], signs + [False], 1)
            assert out[-1] == v
            assert times(x[-1], power(out[-1], p)) == v
            assert all(y == power(v, 1 - p) for y in x)
            for g in GROUP:
                end = after(times(g, v), v)
                assert (times(g, v, power(end, p)) == v) == (g == power(v, -p))
    print(
        "Tripled mixed rotations, transports, signed products and side returns passed"
    )


def main():
    rng = Random(113)
    check_inverse(rng)
    check_signed(rng)
    for r in range(1, 17):
        for a in (0, 1):
            for b in (0, 1):
                geometry = Expansion(r, (a, b))
                for _ in range(3):
                    u = rng.choices(GROUP, k=r)
                    v, x = stage(u, a)
                    w, y = stage(v, b)
                    g = power(word(u), a + b - 1)
                    for i, j in enumerate(reversed(range(r))):
                        assert times(x[i], y[j]) == times(u[i], g)
                        assert w[i] == after(g, u[i])
                    if a == b:
                        u[-1] = inv(word(u[:-1]))
                    geometry.check_labels(u)
    print("Rotations, weights, inverses, all four bit pairs and closed returns passed")


if __name__ == "__main__":
    main()
