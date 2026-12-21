"""Direct dart checks for compressing one primitive vector per commuting orbit."""

from itertools import product
from math import gcd

from verify_independent_lattice_words import local


def e(a, b):
    a, b = abs(a), abs(b)
    assert gcd(a, b) == 1
    if not a or not b:
        return 0
    steps = -1
    while b:
        steps += a // b
        a, b = b, a % b
    return steps


def successor(w):
    return dict(zip(w, w[1:] + w[:1], strict=True))


class Local:
    def __init__(self):
        self.order, turns = local()
        self.turn = dict(enumerate(turns))
        self.next = len(turns)
        self.mate = {}
        self.check()

    def dart(self):
        i = self.next
        self.next += 1
        return i

    def pair(self, i, j):
        self.turn[i] = j
        self.turn[j] = i

    def occurrence(self):
        a = self.dart()
        b = self.dart()
        self.mate[a] = b
        self.mate[b] = a
        return a, b

    def check(self):
        slots = [a for w in self.order.values() for a in w]
        assert len(slots) == len(set(slots)) == len(self.turn)
        assert all(self.turn[self.turn[i]] == i != self.turn[i] for i in slots)
        rot = {i: j for w in self.order.values() for i, j in successor(w).items()}
        reached = {slots[0]}
        stack = list(reached)
        while stack:
            i = stack.pop()
            for j in (rot[i], self.turn[i]):
                if j not in reached:
                    reached.add(j)
                    stack.append(j)
        assert reached == set(slots)
        left = set(slots)
        faces = 0
        while left:
            i = left.pop()
            j = rot[self.turn[i]]
            while i != j:
                left.remove(j)
                j = rot[self.turn[j]]
            faces += 1
        assert len(self.order) + faces == len(slots) // 2 + 2
        for t in self.order:
            if t > 4:
                image = [self.mate[x] for x in reversed(self.order[t])]
                assert successor(image) == successor(self.order[-t])

    def loops(self, m, ell, r, off):
        # A nonroot site only receives old-to-old turns. At the root
        # the four old-to-new turns attach the four loop ends.
        p, q = off + 1, off + 2
        big, other = 5 + off, 6 + off
        assert m >= 1 and ell >= 1 and 0 <= r < m
        moves = {
            p: lambda i: (i[0], (i[1] + 1) % m),
            q: lambda i: ((i[0] + 1) % ell, (i[1] - (r if i[0] + 1 == ell else 0)) % m),
        }
        root = (0, 0)
        graphs = {root: self}
        inserts = {}
        for loop, walk in [(big, [p] * m), (other, [p] * r + [q] * ell)]:
            a, b = self.occurrence()
            self.order[loop] = [a]
            self.order[-loop] = [b]
            prev = a
            site = root
            for step in walk:
                here = graphs[site]
                x = here.dart()
                here.pair(prev, x)
                inserts.setdefault((site, step), []).insert(0, x)
                site = moves[step](site)
                if site not in graphs:
                    graphs[site] = Local()
                prev = graphs[site].dart()
                inserts.setdefault((site, -step), []).append(prev)
            assert site == root
            self.pair(prev, b)
        for (site, step), slots in inserts.items():
            j = 1 if step > 0 else 3
            graphs[site].order[step][j:j] = slots
        for g in graphs.values():
            g.check()

    def slope(self, h, k, off):
        x, y = 5 + off, 6 + off
        around = [-x, y, x, -y]
        p, q = (x if h >= 0 else -x), (y if k >= 0 else -y)
        u, v = abs(h), abs(k)
        if around[(around.index(-p) + 1) % 4] != q:
            p, q = q, p
            u, v = v, u
        assert around[(around.index(-p) + 1) % 4] == q
        n = u + v
        slots = [self.occurrence() for _ in range(n)]
        label = {p: (p,), q: (q,)}
        words = [label[p] if i < u else label[q] for i in range(n)]
        target = tuple(words[(i * v) % n][0] for i in range(n))
        self.order[p].extend(a for a, b in reversed(slots[:u]))
        self.order[-p].extend(b for a, b in slots[:u])
        self.order[q].extend(a for a, b in reversed(slots[u:]))
        self.order[-q].extend(b for a, b in slots[u:])
        for i, (a, b) in enumerate(slots):
            self.pair(b, slots[(i + v) % n][0])
        self.check()
        if not u or not v:
            assert n == 1 and e(h, k) == 0
            return
        spent = 0
        while u != v:
            assert [label[p]] * u + [label[q]] * v == words
            assert all(
                self.turn[a[1]] == slots[(i + v) % len(slots)][0]
                for i, a in enumerate(slots)
            )
            lo = max(0, u - v)
            height = min(u, v)
            first = slots[lo:u]
            second = slots[-height:]
            assert all(
                self.turn[b] == c for (a, b), (c, d) in zip(first, second, strict=True)
            )
            left, mid = self.occurrence()
            mid2, right = self.occurrence()
            z1, z2 = self.occurrence()
            z = max(8, max(self.order)) + 1
            for end, old, fresh in (
                (p, [a for a, b in first[::-1]], left),
                (-p, [b for a, b in first], mid),
                (q, [c for c, d in second[::-1]], mid2),
                (-q, [d for c, d in second], right),
            ):
                rotation = self.order[end]
                pos = rotation.index(old[0])
                assert rotation[pos : pos + height] == old
                rotation[pos : pos + height] = [fresh]
            self.order[z] = [z1] + [a for a, b in first[::-1]]
            self.order[-z] = [z2] + [d for c, d in second]
            self.pair(left, z1)
            self.pair(mid, mid2)
            self.pair(right, z2)
            for (a, b), (c, d) in zip(first, second, strict=True):
                self.mate[a], self.mate[d] = d, a
                del self.turn[b], self.turn[c], self.mate[b], self.mate[c]
            label[z] = label[p] + label[q]
            slots[lo:u] = [(a, d) for (a, b), (c, d) in zip(first, second, strict=True)]
            words[lo:u] = [label[z]] * height
            del slots[-height:], words[-height:]
            if u > v:
                u -= v
                q = z
            else:
                v -= u
                p = z
            spelled = tuple(c for i in range(u + v) for c in words[(i * v) % (u + v)])
            assert spelled == target
            self.check()
            spent += 1
        assert u == v == 1 and spent == e(h, k)


def fibonacci_checks():
    f = [0, 1]
    for _ in range(1500):
        f.append(f[-1] + f[-2])
    for j in (4, 6, 8, 10):
        t = f[j]
        for b in (1, 2, t):
            h, k = f[b * j] // t, f[b * j + 1]
            u, v = f[b * j + 2], f[b * j + 1]
            assert (t * h + k, k) == (u, v)
            assert e(u, v) == b * j
            assert e(h, k) == b * (f[j + 1] + f[j - 1] - 1) - f[j - 1]


def determinant_check():
    # The words x y^2, x^2 y, x^3 y^3. Put x=y=(012). Pin two
    # consecutive x arrows. Eliminate y_i=(x_{i+1} x_{i+2})^-1
    # by reading x^2 y from site i+1. Then the first word kills
    # the last x arrow at each start and the rest follows.
    for t in range(-4, 5):
        x = [0, 0, t]
        y = [-x[(i + 1) % 3] - x[(i + 2) % 3] for i in range(3)]
        for i in range(3):
            assert x[i] + y[(i + 1) % 3] + y[(i + 2) % 3] == -t


def main():
    fibonacci_checks()
    determinant_check()
    for m, ell in ((1, 1), (1, 3), (3, 1), (4, 2), (5, 7)):
        for r in range(m):
            for h, k in product(range(-6, 7), repeat=2):
                if gcd(h, k) != 1:
                    continue
                graph = Local()
                graph.loops(m, ell, r, 0)
                graph.slope(h, k, 0)
                graph.loops(2, 1, 1, 2)
                graph.slope(-3, 5, 2)
    print(
        "Lattice bases, both signed slopes, all local rotations and Euclidean steps passed."
    )


if __name__ == "__main__":
    main()
