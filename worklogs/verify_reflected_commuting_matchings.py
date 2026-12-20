"""Check the reflected commuting equations, half squares, primitive walks and inverse."""

from itertools import count, product
from math import gcd

from verify_five_directed_returns import parts, plane
from verify_independent_lattice_words import tour
from verify_matching_windows import Diagram, reflected, step
from verify_two_block_return_endomorphism import eliminate, reduce_word
from verify_uniform_eight_cycle import inv, mul, transitive


def gradient_check(q, v, k, orbit):
    """Before equating outputs, test the group on a reflected orbit."""
    a, b = mul(q, v), mul(q, k)
    d = mul(v, b)
    vertex = {i: min(i, q[i]) for i in orbit}
    components = vertex.copy()
    names, rels, labels, values = count(1), [], [], []
    for r in (v, k):
        x, val = {}, {}
        for i in orbit:
            j = r[i]
            val[i] = [-1 - vertex[i], 1 + vertex[j]]
            if j == i:
                x[i] = []
            elif i < j:
                t = next(names)
                x[i], x[j] = [t], [-t]
                h, z = components[i], components[j]
                if h != z:
                    rels.append([t])
                    components = {p: h if y == z else y for p, y in components.items()}
        labels.append(x)
        values.append(val)
    assert len(set(components.values())) == 1
    for i in orbit:
        if i > d[i]:
            continue
        for x, y in (labels, values):
            word = x[i] + y[a[i]]
            if i != d[i]:
                word += x[d[i]] + y[k[i]]
            if x is labels[0]:
                rels.append(word)
            else:
                assert not reduce_word(word)
    eliminate(rels, next(names) - 1)


class Reflected:
    def __init__(self, q, v, sigma):
        n = len(v)
        assert q == inv(q) and v == inv(v)
        assert transitive(q, sigma) and plane(q, sigma)
        a = mul(q, v)
        k = mul(inv(sigma), v, sigma)
        b = mul(q, k)
        assert mul(a, b) == mul(b, a)
        d = mul(v, b)
        assert d == mul(k, a) == inv(d)
        self.q, self.v, self.sigma, self.a, self.b, self.d = q, v, sigma, a, b, d
        self.leaves = {i + 1 for i in range(n) if v[i] == i}
        self.symbol = [i + 1 if i <= v[i] else -1 - v[i] for i in range(n)]
        self.rot, self.defs = {}, []
        self.extra = {(i, g): [] for i in range(n) for g in (1, 2)}
        self.ports = {}
        self.ids = count()
        self.rows = []
        for i in range(n):
            if i > d[i]:
                continue
            w = []
            for j in [i] if i == d[i] else [i, d[i]]:
                self.add(w, j, 1)
                self.add(w, a[j], 2)
            self.rows.append(w)
        assert len(self.ports) == 4 * n
        self.paired = []
        for o in parts(a, b):
            if q[o[0]] in o:
                gradient_check(q, v, k, o)
            elif min(o) < min(q[i] for i in o):
                self.paired.append(o[0])

    def add(self, w, i, g, levels=None):
        h = i if g == 1 else self.sigma[i]
        j = self.v[h]
        x = self.symbol[h]
        start = finish = next(self.ids)
        w.append((x, start))
        if j == h:
            assert levels is None
            finish = next(self.ids)
            w.append((-x, finish))
        if levels is None:
            self.ports[h, g, 0] = start
            self.ports[j, g, 1] = finish
        else:
            t, u = levels
            self.extra[h, g].append((-t, start))
            self.extra[j, g].append((u, finish))

    def slope(self, i, u, v):
        by_site = tour(self.a, self.b, i, u, v)
        assert by_site is not None
        used = set()
        stepmap = {1: self.a, 2: self.b, -1: inv(self.a), -2: inv(self.b)}
        h, t = i, 0
        w = []
        # For each directed step the next level differs by one fixed amount.
        increments = {}
        for j, z in enumerate((u, v), 1):
            if not z:
                continue
            s = j if z > 0 else -j
            increments[s] = (abs(u) + abs(v) - abs(z)) * (
                1 if by_site[i][0][1] == s else -1
            )
        for _ in range(abs(u) + abs(v)):
            assert (h, t) not in used
            used.add((h, t))
            s = by_site[h][t][1]
            j = h if s > 0 else self.q[h]
            self.add(w, j, abs(s), (t, t + increments[s]))
            h, t = stepmap[s][h], t + increments[s]
        assert (h, t) == (i, 0)
        self.defs.append(w)

    def check(self):
        for h, x in enumerate(self.symbol):
            if x < 0:
                continue
            row = []
            for g in (1, 2):
                row.append(self.ports[h, g, 0])
                row.extend(o for _, o in sorted(self.extra[h, g]))
                row.append(self.ports[h, g, 1])
            self.rot[x] = row
        length = Diagram.verify(self)
        assert length == 2 * len(self.q) + 2 * len(self.leaves) + sum(
            map(len, self.defs)
        )
        # Recover from the directed base words with no arrow IDs.
        sigma, following = {}, {}
        for w in self.rows:
            marks = []
            for x, _ in w:
                if abs(x) not in self.leaves or x > 0:
                    marks.append(x)
            assert len(marks) in (2, 4)
            for i in range(0, len(marks), 2):
                x = marks[i - 1]
                sigma[marks[i]] = x if x in self.leaves else -x
                following[marks[i]] = marks[i + 1]
        assert len(sigma) == len(self.q)
        for i, x in enumerate(self.symbol):
            assert sigma[x] == self.symbol[self.sigma[i]]
            assert following[self.symbol[self.v[i]]] == sigma[self.symbol[self.q[i]]]
        return length


def grid(m, r):
    n = m * r
    a = tuple(i // m * m + (i + 1) % m for i in range(n))
    b = tuple((i + m) % n for i in range(n))
    return a, b


def main():
    num = 0
    for m in (1, 2, 3, 5, 6, 7, 12):
        for r in range(1, m + 1):
            if gcd(m, r) != 1:
                continue
            for circuit in (False, True):
                q, v, sigma = reflected(m, r, circuit)
                z = Reflected(q, v, sigma)
                for i in z.paired:
                    z.slope(i, 2 * r + 1, -1)
                for i in range(len(q)):
                    assert z.b[i] == step(z.a, i, 2 * r + 1)
                z.check()
                num += 1
    for m, r, sigma in [
        (2, 2, (1, 3, 0, 2)),
        (2, 4, (1, 2, 3, 5, 6, 4, 0, 7)),
        (3, 3, (2, 3, 4, 1, 5, 6, 0, 7, 8)),
    ]:
        a, b = grid(m, r)
        n = m * r
        q = tuple(-i % m + m * (-(i // m) % r) for i in range(n))
        z = Reflected(q, mul(q, a), sigma)
        assert z.b == b and not z.paired
        z.check()
        num += 1
        # Exchanged grid pair, allowing primitive words of both signs.
        q = tuple((i + n) % (2 * n) for i in range(2 * n))
        v = mul(q, a + tuple(n + i for i in inv(a)))
        u = tuple(range(n - 2)) + (n - 1, n - 2)
        w = mul(a, u, inv(b))
        sigma = u + tuple(n + i for i in w)
        for j, k in product(range(-3, 4), repeat=2):
            if gcd(j, k) != 1:
                continue
            z = Reflected(q, v, sigma)
            assert z.paired == [0]
            z.slope(0, m * j, r * k)
            z.check()
            num += 1
    print(
        f"{num} reflected and exchanged-orbit checks passed, including noncyclic grids."
    )


if __name__ == "__main__":
    main()
