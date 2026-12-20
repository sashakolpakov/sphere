"""Signed matching intervals with arbitrary monotone starts in the free mother."""

from bisect import bisect_left
from collections import defaultdict
from itertools import count
from random import Random

from verify_commuting_matching_expansion import tests
from verify_uniform_eight_cycle import cycles


def orbit(r):
    x = [0]
    while (v := r[(x[-1] - 1) % len(r)]) != 0:
        x.append(v)
    return x


def marker_order(r, s):
    m = len(r)
    assert len(orbit(r)) == m
    assert all(r[r[i]] == i and r[i] != i for i in range(m))
    assert all(
        i >= s[i] and s[i] <= s[(i + 1) % m] + (m if i == m - 1 else 0)
        for i in range(m)
    )
    at = defaultdict(list)
    for i, x in enumerate(s):
        a, j = divmod(x, m)
        at[j].append(i - a * m)
    return [h % m for j in orbit(r) for h in sorted(at[j], reverse=True)]


def noncrossing(r, order):
    stack = []
    for i in order:
        if stack and stack[-1] == r[i]:
            stack.pop()
        else:
            stack.append(i)
    return not stack


def neg(v):
    return (-v[0], v[1])


class Words:
    def token(self, v):
        return v, next(self.serial)

    def __init__(self, r, s):
        m = len(r)
        self.serial = count()
        self.ids = [i for i in range(m) if i < r[i]]
        self.centre = {i: self.token(h) for h, i in enumerate(self.ids, 1)}
        self.y = [0] * m
        for i, (v, _) in self.centre.items():
            self.y[i], self.y[r[i]] = v, -v
        self.r = r
        self.rot = {}
        self.defs = []
        self.extra = []
        self.runs = []
        ports = [{} for _ in r]
        for i in range(m):
            run = []
            for j in range(i - 1, s[i] - 1, -1):
                a = self.token(self.y[j % m])
                run.append(a)
                ports[j % m][i - j - 1] = a
            self.runs.append(run)
        self.ports = [[row[h] for h in range(len(row))] for row in ports]
        holes = defaultdict(list)
        for i in range(m):
            if i == s[i]:
                u = r[i - 1]
                row = []
                for j, side in [(u, 0), (i, 1)]:
                    x = self.token(self.y[j])
                    y = self.token(self.y[j])
                    row += [x, neg(y)]
                    holes[j, side] += [x, y]
                self.extra.append(row)
        for i in self.ids:
            j = r[i]
            order = (
                holes[i, 0]
                + holes[i, 1]
                + [self.centre[i]]
                + (holes[j, 0] + holes[j, 1])[::-1]
                + self.ports[i]
                + self.ports[j][::-1]
            )
            self.rot[self.y[i]] = [v[1] for v in order]

    def verify(self):
        turns = {}
        rows = [
            self.runs[i][::-1] + [self.centre[i]] + list(map(neg, self.runs[self.r[i]]))
            for i in self.ids
        ]
        rows.extend(self.defs)
        rows.extend(self.extra)
        for row in rows:
            for a, b in zip(row, row[1:] + row[:1], strict=True):
                assert neg(a) not in turns and b not in turns
                turns[neg(a)], turns[b] = b, neg(a)
        rot = {}
        for x, seq in self.rot.items():
            for a, b in zip(seq, seq[1:] + seq[:1], strict=True):
                rot[x, a] = (x, b)
                rot[-x, b] = (-x, a)
        assert turns.keys() == rot.keys()
        num = {v: i for i, v in enumerate(turns)}
        seen = set()
        queue = [next(iter(turns))]
        for i in queue:
            if i not in seen:
                seen.add(i)
                queue.extend((turns[i], rot[i]))
        assert seen == turns.keys()
        faces = cycles(tuple(num[rot[i]] for i in turns.values()))
        return len(turns) // 2, 2 * len(self.rot) - len(turns) // 2 + faces

    def substitute(self, pairs):
        # Each run here is listed backwards. A pair (x,y) stands for the product y x.
        x, y = (t[0] for t in pairs[0])
        assert abs(x) != abs(y)
        z = len(self.rot) + 1
        a, b, c = self.token(x), self.token(y), self.token(z)
        self.defs.append([b, a, neg(c)])
        fresh = {v: self.token(z) for v in pairs}
        assert len(fresh) == len(pairs)

        def cut(v, j, new):
            lookup = {pair[j][1]: token[1] for pair, token in fresh.items()}
            order = self.rot[abs(v)]
            if v < 0:
                order = order[::-1]
            left = next(h for h, t in enumerate(order) if t in lookup)
            out = [lookup[t] for t in order[left : left + len(pairs)]]
            assert len(out) == len(pairs)
            order = order[:left] + [new[1]] + order[left + len(pairs) :]
            self.rot[abs(v)] = order if v > 0 else order[::-1]
            return out

        first = cut(x, 0, a)
        assert first == cut(y, 1, b)
        self.rot[z] = first + [c[1]]
        used = 0
        for j, row in enumerate(self.runs):
            i = 0
            result = []
            while i < len(row):
                pair = tuple(row[i : i + 2])
                if pair in fresh:
                    result.append(fresh[pair])
                    used += 1
                    i += 2
                else:
                    result.append(row[i])
                    i += 1
            self.runs[j] = result
        assert used == len(pairs)
        return [fresh[v] for v in pairs]

    def compress(self, s):
        m = len(self.r)
        i = min(range(m), key=lambda i: i - s[i])
        seq = [(i - j) % m for j in range(m)]
        while seq:
            start = seq[0]
            width = max(1, start - s[start])
            block, seq = seq[:width], seq[width:]
            places = [self.ports[j - 1] for j in block]
            prefix = places[0]
            for j in range(1, len(block)):
                later = places[j][j:]
                assert later
                # Earliest endpoints have the shortest distances to the end.
                prefix = self.substitute(
                    list(zip(prefix[: len(later)], later, strict=True))
                )
            suffix = places[-1][: len(block) - 1]
            for j in range(len(block) - 2, 0, -1):
                suffix = self.substitute(
                    list(zip(places[j][:j], suffix[1:], strict=True))
                )

    def recover(self, s):
        definition = {v: [v] for v in self.y}
        for *inputs, output in self.defs:
            definition[-output[0]] = [
                letter for a in inputs for letter in definition[a[0]]
            ]
        pred = {v[2][0]: -v[0][0] for v in self.extra}
        lengths = {}
        for i in self.ids:
            y = self.centre[i][0]
            for j, x in [(i, y), (self.r[i], -y)]:
                row = [v for w in self.runs[j][::-1] for v in definition[w[0]]]
                if row:
                    assert x not in pred
                    pred[x] = row[-1]
                lengths[x] = len(row)
        assert [pred[y] for y in self.y] == self.y[-1:] + self.y[:-1]
        assert [i - lengths[y] for i, y in enumerate(self.y)] == s


def check(r, s):
    order = marker_order(r, s)
    test = noncrossing(r, order)
    w = Words(r, s)
    _, chi = w.verify()
    assert test == (chi == 2)
    w.compress(s)
    length, after = w.verify()
    assert after == chi
    assert length <= 14 * len(r) + min(i - v for i, v in enumerate(s))
    w.recover(s)
    return test


def restrict(r, rng):
    m = len(r)
    n = 2 * m + 3
    active = sorted(rng.sample(range(n), m))
    enlarged = list(range(n))
    for i, j in enumerate(r):
        enlarged[active[i]] = active[j]
    for k in (0, 1, n // 2, n - 1, n + 3, 2 * n + 1):

        def lower(start):
            quotient, remainder = divmod(start, n)
            return quotient * m + bisect_left(active, remainder)

        s = [lower(a - k) for a in active]
        first, second = tests(tuple(enlarged), k)
        assert cycles(first) == 1
        assert (cycles(second) == m // 2 + 1) == noncrossing(r, marker_order(r, s))
        for i, x in enumerate(active):
            lhs = [active.index(z % n) for z in range(x - k, x) if z % n in active]
            assert lhs == [h % m for h in range(s[i], i)]


def main():
    assert check([2, 3, 0, 1], [0, 0, 2, 3])
    assert check([2, 3, 0, 1], [-8, -8, -6, -5])
    rng = Random(774)
    for m in (4, 8, 12, 20):
        for _ in range(20):
            while True:
                indices = rng.sample(range(m), m)
                r = [0] * m
                for i, j in zip(indices[::2], indices[1::2], strict=True):
                    r[i], r[j] = j, i
                if len(orbit(r)) == m:
                    break
            restrict(r, rng)
            for a in (0, 1, m - 1, m, 2 * m + 3):
                check(r, [i - a for i in range(m)])
            for d in (0, 1, 2 * m):
                s = sorted(rng.randrange(m) for _ in r)
                offset = d + max(v - i for i, v in enumerate(s))
                check(r, [v - offset for v in s])
    print(
        "Tied markers, empty windows, multiple turns, signed compression and inverse verified."
    )


if __name__ == "__main__":
    main()
