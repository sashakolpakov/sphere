"""Test signed-run substitutions, full rotations and the compressed inverse."""

from collections import defaultdict
from random import Random

from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm
from verify_single_group_walks import single
from verify_variable_signed_runs import advance


class Record:
    def __init__(self, m):
        self.rot = [[] for _ in range(m)]
        self.runs = []
        self.defs = []
        self.extra = []
        self.next = 0

    def token(self, u):
        # Tokens are unsigned here. The sign of an occurrence is in its row.
        self.next += 1
        return u, self.next

    def verify(self):
        rows = [
            [(v, 1) for v in a] + [(v, -1) for v in reversed(b)] for a, b in self.runs
        ]
        rows += self.defs + [row for _, row in self.extra]
        num = {}
        count = [0] * len(self.rot)
        for row in rows:
            for t, _ in row:
                assert t not in num
                num[t] = count[t[0]]
                count[t[0]] += 1
        words = [[s * (t[0] + 1) for t, s in row] for row in rows]
        orders = [[num[t] for t in a] for a in self.rot]
        assert [len(z) for z in orders] == count
        assert len(single(words, orders)[0]) == 2 * len(num)
        return len(num)

    def spur(self, side, x, y, holes):
        row = []
        for t, sign in [(x, -1 if side == 0 else 1), (y, 1 if side == 0 else -1)]:
            a, b = self.token(t), self.token(t)
            row.extend([(a, sign), (b, -sign)])
            holes[t, int(sign == 1), side].extend([a, b] if sign == 1 else [b, a])
        self.extra.append((side, row))

    def substitute(self, pairs, side):
        x = pairs[0][0][0]
        y = pairs[0][1][0]
        assert x != y
        z = len(self.rot)
        aa, bb, cc = map(self.token, (x, y, z))
        new = {(u, v): self.token(z) for u, v in pairs}

        # The two source rotations agree. At the turns x is read at its target.
        def subblock(j, which, defining):
            order = self.rot[j]
            by_token = {k[which]: v for k, v in new.items()}
            assert len(by_token) == len(pairs)
            start = next(k for k, v in enumerate(order) if v in by_token)
            result = [by_token[v] for v in order[start : start + len(pairs)]]
            self.rot[j] = order[:start] + [defining] + order[start + len(pairs) :]
            return result

        a = subblock(x, 0, aa)
        b = subblock(y, 1, bb)
        assert a == b
        self.rot.append(a + [cc])
        self.defs.append([(aa, 1), (bb, 1), (cc, -1)])
        used = 0
        for row in self.runs:
            run = row[side]
            out = []
            i = 0
            while i < len(run):
                key = tuple(run[i : i + 2])
                if key in new:
                    out.append(new[key])
                    used += 1
                    i += 2
                else:
                    out.append(run[i])
                    i += 1
            row[side] = out
        assert used == len(pairs)
        return [new[k] for k in pairs]

    def recover(self, f, g, B, r, s):
        # Erase occurrence IDs. Only definition marks and directed words remain.
        n = len(f)
        result = {i: [i] for i in range(n)}
        queue = [tuple(t[0] for t, _ in row) for row in reversed(self.defs)]
        while queue:
            last = len(queue)
            keep = []
            for x, y, z in queue:
                if x in result and y in result:
                    result[z] = result[x] + result[y]
                else:
                    keep.append((x, y, z))
            assert len(keep) < last
            queue = keep
        nxt, prev, starts = {}, {}, {}
        for a, b in self.runs:
            l = [i for t in a for i in result[t[0]]]
            h = [i for t in b for i in result[t[0]]]
            assert r[l[0]] == len(l) and s[h[0]] == len(h)
            starts[l[0]] = h[0]
            if len(l) > 1:
                nxt[l[0]] = l[1]
            if len(h) > 1:
                prev[h[0]] = h[1]
        for side, row in self.extra:
            x, y = row[0][0][0], row[2][0][0]
            if not side:
                nxt[x] = y
            else:
                prev[y] = x
        assert tuple(nxt[i] for i in range(n)) == g
        assert tuple(prev[i] for i in range(n)) == inv(f)
        assert tuple(f[starts[nxt[i]]] for i in range(n)) == B


def check(f, g, A, r, s):
    m = len(f)
    I = range(m)
    L = mul(f, g)
    F = tuple(advance(f, i, s[i] + 1) for i in I)
    G = tuple(advance(g, i, r[i] + 1) for i in I)
    B = mul(F, g, inv(A), inv(g), G)
    if cycles(L) > 1:
        assert L == A
        assert cycles(L) + cycles(B) + cycles(mul(L, inv(B))) == m + 2
        assert len(list(orbits(L, B))) == 1
    else:
        assert all(cycles(t) + cycles(mul(inv(t), L)) == m + 1 for t in [A, B])
    record = Record(m)
    holes = defaultdict(list)
    for i in I:
        if r[i] == 1:
            record.spur(0, i, g[i], holes)
        if s[i] == 1:
            record.spur(1, inv(f)[i], i, holes)
    pos = {}
    for i in I:
        a = [record.token(i) for _ in range(r[i])]
        b = [record.token(i) for _ in range(s[i])]
        record.rot[i] = (
            a[::-1]
            + holes[i, 0, 0]
            + holes[i, 0, 1]
            + b
            + holes[i, 1, 1]
            + holes[i, 1, 0]
        )
        pos[0, i] = a
        pos[1, i] = b
    for i in I:
        record.runs.append(
            [
                [pos[side, advance(p, t, j + 1)][j] for j in range(length)]
                for side, p, t, length in [(0, g, i, r[i]), (1, inv(f), B[i], s[B[i]])]
            ]
        )
    length = record.verify()
    assert length == sum(r) + sum(s) + 4 * len(record.extra)
    cost = 0
    for side, p, lens in [(0, g, r), (1, inv(f), s)]:
        for cycle in orbits(p):
            w = lens[cycle[0]]
            assert all(lens[i] == w for i in cycle)
            cost += w
            for h in range(0, len(cycle), w):
                block = cycle[h : h + w]
                prefix = pos[side, block[0]]
                for j, i in enumerate(block[1:], 1):
                    prefix = record.substitute(
                        list(zip(prefix[:-1], pos[side, i][j:], strict=True)), side
                    )
                suffix = pos[side, block[-1]][: len(block) - 1]
                for j in range(len(block) - 2, 0, -1):
                    suffix = record.substitute(
                        list(zip(pos[side, block[j]][:j], suffix[1:], strict=True)),
                        side,
                    )
    final = record.verify()
    assert final <= 24 * m + cost
    assert sum(len(a) + len(b) for a, b in record.runs) <= 4 * m + cost
    record.recover(f, g, B, r, s)
    return length, final


def main():
    rng = Random(301)
    for m in [1, 2, 3, 4, 7, 11, 20]:
        L = tuple((i + 1) % m for i in range(m))
        for _ in range(4):
            f = tuple(rng.sample(range(m), m))
            g = mul(inv(f), L)
            A = perm(m, tuple(rng.sample(range(m), 2))) if m > 1 else (0,)
            runs = []
            for t in (g, f):
                lens = [0] * m
                for b in orbits(t):
                    z = rng.randint(1, 3) * len(b)
                    for i in b:
                        lens[i] = max(z, 2) - 1
                runs.append(lens)
            check(f, g, A, *runs)
        # Include both kinds of singletons, including both on the same letter.
        check(tuple(range(m)), L, L, [1] * m, [1] * m)
        for a, b in [(1, 2), (2, 1), (1, 1), (4, 3), (8, 7)]:
            # Consecutive lengths with f = L^d, g = L^(1-d).
            d = 0 if a == b else -a // (b - a)
            f = tuple((i + d) % m for i in range(m))
            g = mul(inv(f), L)
            check(f, g, L if a == b else tuple(range(m)), [a] * m, [b] * m)
    m = 61
    L = tuple((i + 1) % m for i in range(m))
    f = inv(L)
    start, end = check(f, mul(inv(f), L), tuple(range(m)), [m - 1] * m, [m - 1] * m)
    assert start == 2 * m * (m - 1) and end < start
    print(
        f"Two-direction substitution and recovery verified. Long runs: {start} to {end} occurrences."
    )


if __name__ == "__main__":
    main()
