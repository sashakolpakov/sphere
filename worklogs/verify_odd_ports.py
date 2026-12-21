"""Check the odd-cycle port routing and its nonabelian local equations."""

from itertools import permutations
from random import Random


def mul(a, b):
    return tuple(a[i] for i in b)


def inv(a):
    out = [0] * len(a)
    for i, j in enumerate(a):
        out[j] = i
    return tuple(out)


def cycles(a):
    seen = set()
    result = []
    for i in range(len(a)):
        if i not in seen:
            cycle = []
            while i not in seen:
                seen.add(i)
                cycle.append(i)
                i = a[i]
            result.append(cycle)
    return result


def add_cycle(p, cycle):
    for i, j in zip(cycle, cycle[1:] + cycle[:1], strict=True):
        p[i] = j


def transitive(a, b):
    seen = {0}
    while True:
        more = {p[i] for p in (a, b) for i in seen} - seen
        if not more:
            return len(seen) == len(a)
        seen.update(more)


def after(a, s):
    i = a.index(s)
    return a[i + 1 :] + a[:i]


class Diagram:
    """Slot 2*i is outgoing, 2*i+1 incoming. Names at a gate are consecutive."""

    def __init__(self, w):
        self.n = len(w)
        self.w = list(w)
        self.d = [None] * self.n

    def link(self, i, j):
        if i % 2:
            i, j = j, i
        assert i % 2 == 0 and j % 2 == 1 and self.d[i // 2] is None
        self.d[i // 2] = j // 2

    def gate(self, size):
        assert size % 2 and size >= 3
        p = len(self.w)
        self.w.extend(range(p + 1, p + size))
        self.w.append(p)
        self.d.extend([None] * size)
        return p

    def join(self, i, j):
        # Gate positions 0..5 start with the first incoming slot.
        p = self.gate(3)
        a, b = self.d[i], self.d[j]
        self.d[i], self.d[j] = p + 1, p
        self.d[p : p + 3] = [p + 2, a, b]

    def amplify(self, r):
        assert r % 2 == 1
        n = len(self.w)
        out = Diagram([None] * (r * n))
        out.n = r * self.n
        for i in range(n):
            for j in range(r):
                out.w[i * r + j] = i * r + j + 1 if j < r - 1 else self.w[i] * r
                out.link(2 * i * r + j, (2 * self.d[i] + 1) * r + (r - 1 - j))
        return out

    def read(self):
        """Trace every maximal directed route and the gates it visits."""
        w, d, n = self.w, self.d, self.n
        m = len(w)
        assert sorted(d) == sorted(w) == list(range(m))
        assert transitive(w, d)
        assert sum(len(cycles(a)) for a in (w, d, mul(w, d))) == m + 2
        t = list(range(m))
        gate = {}
        for cycle in cycles(w):
            if cycle[0] < n:
                assert max(cycle) < n
                continue
            assert len(cycle) % 2 == 1
            for i, v in enumerate(cycle):
                t[v] = cycle[(i + (len(cycle) + 1) // 2) % len(cycle)]
                gate[v] = cycle[0]
        visited = set()
        c, paths = [], []
        for i in range(n):
            j = d[i]
            path = []
            while j >= n:
                assert j not in visited
                visited.add(j)
                path.append(gate[j])
                j = d[t[j]]
            c.append(j)
            paths.append(path)
        assert len(visited) == m - n and sorted(c) == list(range(n))
        return tuple(c), paths


class Frontier:
    def __init__(self, diagram, ends, mates):
        self.diagram = diagram
        self.ends = list(ends)
        self.slots = {i: i for i in ends}
        self.mates = mates

    def reverse(self, at, size):
        if size == 1:
            return
        arr = self.ends
        assert 0 <= at and at + size <= len(arr)
        group = arr[at : at + size][::-1]
        first = self.diagram.gate(size) * 2
        shift = 1 - self.slots[group[0]] % 2
        for j, end in enumerate(group):
            self.diagram.link(self.slots[end], first + shift + j)
            self.slots[end] = first + (shift + j + size) % (2 * size)
            assert self.slots[end] % 2 == end % 2
        arr[at : at + size] = group

    def remove(self, i):
        x, y = self.ends[i : i + 2]
        assert self.mates[x] == y
        self.diagram.link(self.slots.pop(x), self.slots.pop(y))
        del self.ends[i : i + 2]

    def triangles(self):
        while self.ends:
            indices = {x: i for i, x in enumerate(self.ends)}
            length, i = min(
                ((indices[self.mates[x]] - j) % len(self.ends), j)
                for j, x in enumerate(self.ends)
            )
            self.ends = self.ends[i:] + self.ends[:i]
            assert length % 2
            for j in range(0, length - 1, 2):
                self.reverse(j, 3)
            self.remove(length - 1)

    def exchange(self, i, middle, end):
        if i == middle or middle == end:
            return
        a, b = middle - i, end - middle
        assert i % 2 == a % 2 == b % 2 == 0
        before = self.ends[i:end]
        self.reverse(i + 1, a + b - 1)
        self.reverse(i, b + 1)
        self.reverse(i + b + 1, a - 1)
        assert self.ends[i:end] == before[a:] + before[:a]

    def split(self, i, end, boundary, rank):
        if end == i + 2:
            return end if rank[self.ends[i]] < boundary else i
        middle = i + 2 * ((end - i) // 4)
        left = self.split(i, middle, boundary, rank)
        right = self.split(middle, end, boundary, rank)
        self.exchange(left, middle, right)
        return left + right - middle

    def sort(self, i, end, rank):
        if end <= i + 2:
            return
        middle = i + 2 * ((end - i) // 4)
        assert self.split(i, end, middle // 2, rank) == middle
        self.sort(i, middle, rank)
        self.sort(middle, end, rank)

    def fast(self):
        if self.ends[0] % 2:
            self.ends.append(self.ends.pop(0))
        old = self.ends[:]
        loc = {x: i // 2 for i, x in enumerate(old)}
        perm = [loc[self.mates[x]] for x in old[::2]]
        parts = cycles(perm)
        target = [old[2 * v] for part in parts for v in reversed(part)]
        self.sort(0, len(old), {x: i for i, x in enumerate(target)})
        assert self.ends[::2] == target
        for part in parts:
            for _ in range(len(part) - 1):
                self.remove(1)
            self.remove(0)


def build(w, c, fast=False):
    diagram = Diagram(w)
    mates = {}
    parts = [[s for v in cyc for s in (2 * v, 2 * v + 1)] for cyc in cycles(w)]
    for i, j in enumerate(c):
        x, y = 2 * i, 2 * j + 1
        mates[x], mates[y] = y, x
        a = next(part for part in parts if x in part)
        b = next(part for part in parts if y in part)
        if a is not b:
            parts.remove(a)
            parts.remove(b)
            parts.append(after(a, x) + after(b, y))
            diagram.link(x, y)
    for part in parts:
        frontier = Frontier(diagram, part, mates)
        if fast:
            frontier.fast()
        else:
            frontier.triangles()
        assert not frontier.ends and not frontier.slots
    for part in parts[1:]:
        diagram.join(parts[0][0] // 2, part[0] // 2)
    assert diagram.read()[0] == tuple(c)
    return diagram


def check_amplification(old, r):
    c, paths = old.read()
    new = old.amplify(r)
    extended, walks = new.read()
    for i, j in enumerate(c):
        for a in range(r):
            b = a if len(paths[i]) % 2 else r - 1 - a
            x, y = 2 * i * r + a, (2 * j + 1) * r + b
            if x % 2:
                x, y = y, x
            assert x % 2 == 0 and y % 2 == 1
            assert extended[x // 2] == y // 2
            assert len(walks[x // 2]) == len(paths[i])


def check_ports():
    rng = Random(9051)
    for size in range(1, 25):
        for _ in range(3):
            w = rng.sample(range(size), size)
            c = rng.sample(range(size), size)
            for fast in (False, True):
                old = build(w, c, fast)
                check_amplification(old, 3)
    # Disconnected port systems, including isolated one-slot components.
    check_amplification(build(range(7), range(7)), 5)
    for size in (35, 100, 187):
        w = list(range(1, size)) + [0]
        build(w, rng.sample(range(size), size), True)


def check_labels():
    rng = Random(163)
    group = list(permutations(range(5)))
    one = group[0]

    def word(items):
        v = one
        for item in items:
            v = mul(v, item)
        return v

    for k in range(1, 12):
        length = 2 * k + 1
        for _ in range(20):
            u = rng.choices(group, k=length)

            def part(start, size, u=u, length=length):
                return word(u[j % length] for j in range(start, start + size))

            x = [inv(part(i - k, k)) for i in range(length)]
            d = [inv(part(i, length)) for i in range(length)]
            out = []
            for i in range(length):
                ti = (i + k + 1) % length
                assert word((inv(d[i]), x[i], x[ti])) == u[i]
                assert word((inv(x[i]), d[i], x[i])) == d[ti]
                assert word(
                    x[(i + j * (k + 1)) % length] for j in range(length)
                ) == word([d[i]] * k)
                incoming = (i + k) % length
                out.append(word((inv(x[incoming]), u[incoming], x[incoming])))
                if k == 1:
                    assert x[i] == inv(u[ti])

            def power(p, z):
                return word(([p] if z >= 0 else [inv(p)]) * abs(z))

            for t in (-2, -1, 0, 1, 2):
                a, b = length * t - k, 1 - 2 * t
                assert 2 * a + length * b == 1
                alt = [mul(power(d[j], -t), x[j]) for j in range(length)]
                delta = [power(d[j], b) for j in range(length)]
                for i in range(length):
                    ti = (i + k + 1) % length
                    assert word((inv(delta[i]), alt[i], alt[ti])) == u[i]
                    assert word((inv(alt[i]), delta[i], alt[i])) == delta[ti]
                    big = word(alt[(i + j * (k + 1)) % length] for j in range(length))
                    assert big == power(d[i], -a)
                    assert word([power(delta[i], a), power(big, b)]) == one
                    if t == 1:
                        assert alt[i] == part(i, k + 1)
            if k == 1:
                for r in group[::12]:
                    for s in group[::13]:
                        v = mul(r, s)
                        a, b = mul(inv(r), mul(v, r)), mul(s, mul(v, inv(s)))
                        assert a == b == mul(s, r)
                        assert mul(inv(s), a) == r
            for start in (0, 1):
                got = u[: k + start]
                for i in range(start, k + 1):
                    b = word(got[i : i + k])
                    got.append(word((inv(b), out[i], b)))
                assert got == u


def crossing(paths, a, b):
    return sum(x == y for i in a for j in b for x in paths[i] for y in paths[j]) % 2


def check_transpose():
    for rows, cols in [(2, 20), (3, 20), (5, 4)]:
        m = rows * cols
        c = [(i % cols) * rows + i // cols for i in range(m)]
        one = list(range(1, m)) + [0]
        _, paths = build(one, c, fast=True).read()
        for i in range(m):
            lo, hi = sorted((2 * i, 2 * c[i] + 1))
            for j in range(i):
                crosses = (lo < 2 * j < hi) ^ (lo < 2 * c[j] + 1 < hi)
                assert crossing(paths, [i], [j]) == crosses
        if rows < 3:
            continue
        # Two directed routes per cell, using the row-to-column paths.
        w = [None] * (2 * m)
        for i in range(rows):
            add_cycle(w, list(range(i * cols, (i + 1) * cols)))
        for j in range(cols):
            add_cycle(w, list(range(m + j * rows, m + (j + 1) * rows)))
        swaps = [None] * (2 * m)
        for i, j in enumerate(c):
            swaps[i], swaps[m + j] = m + j, i
        _, paths = build(w, swaps, fast=True).read()
        even, odd = list(range(0, cols, 2)), list(range(1, cols, 2))
        a = [[i, i + cols] for i in even]
        b = [[i, i + 2 * cols] for i in odd]
        mat = [
            [crossing(paths, p, q) ^ int(even[i] < odd[j]) for j, q in enumerate(b)]
            for i, p in enumerate(a)
        ]
        for row in mat:
            for j, v in enumerate(row):
                assert v ^ mat[0][j] ^ row[0] ^ mat[0][0] == 0


if __name__ == "__main__":
    check_ports()
    check_labels()
    check_transpose()
    print("Port routing, amplification, nonabelian gates and transpose tests passed")
