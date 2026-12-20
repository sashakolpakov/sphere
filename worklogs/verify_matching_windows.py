"""Check doubled paths, leaf edges, ordered compression and marked recovery."""

from itertools import count
from math import gcd

from verify_five_directed_returns import parts, plane
from verify_single_group_walks import normalize
from verify_uniform_eight_cycle import inv, inverse, mul, perm, transitive


def step(p, i, k):
    for _ in range(k):
        i = p[i]
    return i


def blocks(q, v, length):
    """One representative arc/cycle per orbit and a sign for each V-pair."""
    a = mul(q, v)
    letters, chunks = {}, []
    for component in parts(q, v):
        s = component[0]
        w = length[s]
        assert w >= 2 and all(length[j] == w for j in component)
        cycle = [s]
        while a[cycle[-1]] != s:
            cycle.append(a[cycle[-1]])
        if len(cycle) == len(component):
            # Start immediately after a fixed site or a reflected gap.
            cuts = [a[i] for i in cycle if v[i] == i or v[i] == a[i]]
            assert cuts
            i = cuts[0]
            cycle = []
            while v[i] != i:
                cycle.append(i)
                if v[i] == a[i]:
                    break
                i = a[i]
        for i in cycle:
            assert i != v[i] and i not in letters and v[i] not in letters
            letters[i], letters[v[i]] = i + 1, -i - 1
        for i in component:
            if v[i] == i:
                letters[i] = i + 1
        chunks.extend(cycle[j : j + w] for j in range(0, len(cycle), w))
    assert len(letters) == len(v)
    return letters, chunks


class Diagram:
    def __init__(self, q, v, sigma, length):
        n = len(v)
        assert v == inv(v) and q == inv(q)
        assert transitive(q, sigma) and plane(q, sigma)
        a = mul(q, v)
        k = tuple(q[step(a, i, w)] for i, w in enumerate(length))
        assert k == mul(inv(sigma), v, sigma)
        self.symbol, self.chunks = blocks(q, v, length)
        self.leaves = {i + 1 for i in range(n) if v[i] == i}
        self.serial = count()
        self.newletter = count(n + 1)
        self.rows, self.defs = [], []
        self.rot, self.pos = {}, {}
        # At window position j, the start is A^{-j}i.
        width = {}
        for i in range(n):
            width[i, -1] = 1 + int(v[i] == i)
            h = i
            for j in range(length[i]):
                width[i, j] = 1 + int(k[h] == h)
                h = v[q[h]]

        def flip(p, h, j):
            i, r, b = p
            assert width[h, j] == width[i, r]
            return h, j, width[i, r] - 1 - b

        def edge(p):
            i, r, _ = p
            return flip(p, v[i], -1 if r == -1 else length[i] - 1 - r)

        back = inv(sigma)

        def turn(p):
            i, r, _ = p
            if r == -1:
                return flip(p, back[i], 0)
            if r == 0:
                return flip(p, sigma[i], -1)
            return flip(p, q[i], length[i] - r)

        occ = {}
        for i in range(n):
            if i > k[i]:
                continue
            row = []
            p = i, 0, 0
            for j in [*range(length[i]), -1]:
                h, r, _ = p
                assert r == j
                if r < 0:
                    assert h == sigma[k[i]]
                z = edge(p)
                assert edge(z) == p and z != p and p not in occ and z not in occ
                occ[p] = next(self.serial)
                row.append((self.symbol[h], occ[p]))
                if v[h] == h:
                    occ[z] = next(self.serial)
                    row.append((-self.symbol[h], occ[z]))
                else:
                    occ[z] = occ[p]
                p = turn(z)
                assert p != z and turn(p) == z
            assert p == (i, 0, 0)
            self.rows.append(row)
        assert len(occ) == sum(width.values())
        for i in range(n):
            if self.symbol[i] < 0:
                continue
            by_pos = [
                [occ[i, j, b] for b in range(width[i, j])] for j in range(-1, length[i])
            ]
            self.rot[i + 1] = [item for group in by_pos for item in group]
            self.pos[i] = by_pos[1:]

    def verify(self):
        # Subdivide every letter once, including the edges to the leaves.
        leaf = {x: i + 1 for i, x in enumerate(sorted(self.leaves))}
        indices = {x: 2 * i for i, x in enumerate(self.rot)}
        original = 1 + len(leaf)
        edges, orders, rows, uses = [], [], [], {}
        j = 0
        for word in self.rows + self.defs:
            row = []
            for t, o in word:
                assert o not in uses
                i = indices[abs(t)]
                pair = [i, i + 1] if t > 0 else [i + 1, i]
                uses[o] = [j, j + 1] if t > 0 else [j + 1, j]
                row.extend(pair)
                j += 2
            rows.append(row)
        for i, (x, order) in enumerate(self.rot.items()):
            edges.extend([(0, original + i), (leaf.get(x, 0), original + i)])
            orders.append([uses[o][0] for o in order])
            orders.append([uses[o][1] for o in reversed(order)])
        normalize(original + len(self.rot), edges, rows, orders)
        return len(uses)

    def substitute(self, u, w):
        # u,w are groups of occurrences in order of their window positions.
        assert [len(x) for x in u] == [len(x) for x in w] and u
        left, right = (
            [item for group in u for item in group],
            [item for group in w for item in group],
        )
        x, y = [
            next(x for x, s in self.rot.items() if o in s) for o in (left[0], right[0])
        ]
        assert x != y and not {x, y} & self.leaves
        for t, cut in [(x, left), (y, right)]:
            start = self.rot[t].index(cut[0])
            assert self.rot[t][start : start + len(cut)] == cut
        z = next(self.newletter)
        fresh = [[next(self.serial) for _ in g] for g in u]
        a, b, c = (next(self.serial) for _ in range(3))
        self.defs.append([(x, a), (y, b), (-z, c)])
        for t, cut, ident in [(x, left, a), (y, right, b)]:
            start = self.rot[t].index(cut[0])
            self.rot[t][start : start + len(cut)] = [ident]
        self.rot[z] = [item for group in fresh for item in group] + [c]
        mates = {}
        for i, j, k in zip(
            left, right, [item for group in fresh for item in group], strict=True
        ):
            mates[x, i] = (y, j), (z, k)
            mates[-y, j] = (-x, i), (-z, k)
        used = 0
        for word in self.rows:
            i, out = 0, []
            while i < len(word):
                if word[i] in mates:
                    other, entry = mates[word[i]]
                    assert word[i + 1] == other
                    out.append(entry)
                    i += 2
                    used += 1
                else:
                    out.append(word[i])
                    i += 1
            word[:] = out
        assert used == len(left)
        return fresh

    def compress(self):
        for b in self.chunks:
            prefix = self.pos[b[0]]
            for j in range(1, len(b)):
                prefix = self.substitute(prefix[:-1], self.pos[b[j]][j:])
            suffix = self.pos[b[-1]][: len(b) - 1]
            for j in range(len(b) - 2, 0, -1):
                suffix = self.substitute(self.pos[b[j]][:j], suffix[1:])

    def recover(self, q, v, sigma, length):
        # Discard occurrence numbers. Use only the marked directed lists.
        definitions = {-z: (x, y) for (x, _), (y, _), (z, _) in self.defs}
        original = set(self.rot) - set(definitions)
        site = lambda x: abs(x) if abs(x) in self.leaves else x
        opposite = lambda x: site(-x)

        def expand(x):
            if abs(x) in original:
                return [x]
            left, right = definitions[abs(x)]
            word = expand(left) + expand(right)
            return word if x > 0 else inverse(word)

        nxt, output, size = {}, {}, {}
        for row in self.rows:
            word = [s for t, _ in row for s in expand(t)]
            tokens = []
            while word:
                t = word.pop()
                if abs(t) in self.leaves:
                    assert word.pop() == -t
                tokens.append(site(t))
            tokens.reverse()
            arc, y = tokens[:-1], opposite(tokens[-1])
            for seg, end in [(arc, y), ([opposite(t) for t in arc[::-1]], opposite(y))]:
                h = seg[0]
                assert len(seg) >= 2
                for table, u in [(nxt, seg[1]), (output, end), (size, len(seg))]:
                    assert table.setdefault(h, u) == u
        assert len(nxt) == len(v)
        for i, x in self.symbol.items():
            assert opposite(x) == self.symbol[v[i]]
            assert nxt[opposite(x)] == self.symbol[q[i]]
            assert output[x] == self.symbol[sigma[i]]
            assert size[x] == length[i]


def check(q, v, sigma, length):
    d = Diagram(q, v, sigma, length)
    n = len(q)
    h = sum(length[c[0]] for c in parts(q, v))
    if set(length) == {2}:
        z = inv(sigma)
        assert mul(v, q, v) == mul(z, v, sigma)
        for j in range(n):
            i = z[j]
            assert sigma[i] == j and q[v[i]] == v[z[v[j]]]
    old = d.verify()
    d.recover(q, v, sigma, length)
    d.compress()
    new = d.verify()
    d.recover(q, v, sigma, length)
    assert new <= 6 * (n + h)
    return old, new


def reflected(m, r, circuit=False, shift=0):
    n = 2 * m if circuit else m
    a = tuple(i // m * m + (i + 1) % m for i in range(n))
    v = tuple((m - i // m * m if circuit else 0) + (shift - i) % m for i in range(n))
    q = mul(a, v)
    sigma = tuple(i // m * m + (i + r) % m for i in range(n))
    return q, v, sigma


def main():
    tests = 0
    for m in [1, 2, 3, 4, 5, 6, 7, 10, 11]:
        for circuit, shift in [(False, 0), (False, 1), (True, 0)]:
            for r in range(1, m + 1):
                if gcd(r, m) != 1:
                    continue
                q, v, sigma = reflected(m, r, circuit, shift)
                for w in {2 * r + 1, 2 * r + 1 + m, 2 * r + 1 + 3 * m, 2 * r + 1 - m}:
                    if w >= 2:
                        check(q, v, sigma, [w] * len(q))
                        tests += 1
    # Two even paths with opposite types of fixed ends. The output map
    # exchanges them, and all K fixed sites lie on the V-free path.
    check(perm(4, (2, 3)), perm(4, (0, 1)), perm(4, (0, 2), (1, 3)), [2] * 4)
    # Join fixed K sites across components with different window lengths.
    systems = [(1, 1, 8), (5, 1, 3), (8, 1, 11), (7, 4, 2)]
    q, v, sigma, width = (), (), (), []
    for m, r, w in systems:
        n = len(q)
        a, b, c = reflected(m, r)
        q += tuple(n + i for i in a)
        v += tuple(n + i for i in b)
        sigma += tuple(n + i for i in c)
        width += [w] * m
        if n:
            site = n + next(i for i in range(m) if b[c[i]] == c[i])
            sigma = mul(sigma, perm(n + m, (0, site)))
    check(q, v, sigma, width)
    q, v, sigma = reflected(51, 25)
    before, after = check(q, v, sigma, [51] * 51)
    print(
        f"{tests} reflected and circuit tests plus exchanged paths and mixed lengths. Long run: {before} to {after} edge uses."
    )


if __name__ == "__main__":
    main()
