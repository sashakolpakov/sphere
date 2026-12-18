"""Check both decoding orders for low-column propagation in a cubic flag matrix."""

from collections import Counter
from itertools import product
from random import Random

from verify_seven_ninths_cubic_rows import inverse


class Reduction:
    def __init__(self, matrix, p):
        self.n = len(matrix)
        self.p = p
        self.rows = list(range(self.n))
        self.columns = [list(col) for col in zip(*matrix)]
        self.mass = [sum(bool(x) for x in col) for col in self.columns]
        self.total_mass = sum(self.mass)
        self.seeds = set()
        self.front = []
        self.back = []
        self.front_length = 0
        self.front_pivot_mass = 0

    def view(self):
        a = [[col[i] for col in self.columns] for i in self.rows]
        inv = inverse(a, self.p)
        assert inv is not None
        rows = [{j for j, z in enumerate(row) if z} for row in a]
        cols = [{h for h, row in enumerate(a) if row[j]} for j in range(len(a))]
        assert all(1 <= len(row) <= 3 for row in rows)
        return rows, cols, inv

    def remove(self, i, j):
        self.columns.pop(j)
        self.mass.pop(j)
        self.rows.pop(i)

    def seed(self, i, j):
        self.seeds.add(self.rows[i])
        self.remove(i, j)

    def forward(self, i, inv):
        support = [j for j, row in enumerate(inv) if row[i]]
        pivot = max(support, key=self.mass.__getitem__)
        word = [sum(inv[j][i] * self.columns[j][h] for j in support) % self.p
                for h in range(self.n)]
        assert all(word[h] == (h == self.rows[i]) for h in self.rows)
        self.front.append((self.rows[i], word))
        self.front_length += sum(self.mass[j] for j in support)
        self.front_pivot_mass += self.mass[pivot]
        self.remove(i, pivot)
        return len(support)

    def backward(self, i, support):
        take, *other = sorted(support, key=self.mass.__getitem__)
        assert len(other) <= 1
        h = self.rows[i]
        word = self.columns[take]
        self.back.append((h, word))
        if other:
            keep = other[0]
            scale = self.columns[keep][h] * pow(word[h], -1, self.p)
            self.columns[keep] = [(x - scale * y) % self.p for x, y in zip(self.columns[keep], word)]
            self.mass[keep] += self.mass[take]
        self.remove(i, take)

    def local_block(self, j, selected, row_support):
        x = sorted(set.union(*(row_support[i] for i in selected)) - {j})
        assert len(x) in (len(selected) - 1, len(selected))
        extra = x.pop() if len(x) == len(selected) else None
        basis = [j, *x]
        block = [[self.columns[k][self.rows[i]] for k in basis] for i in selected]
        bi = inverse(block, self.p)
        assert bi is not None
        words = [[sum(v * self.columns[k][h] for k, v in zip(basis, coefs)) % self.p
                  for h in range(self.n)] for coefs in zip(*bi)]
        for h, word in enumerate(words):
            assert all(word[self.rows[i]] == (s == h) for s, i in enumerate(selected))
        self.back.extend((self.rows[i], w) for i, w in zip(selected, words))
        if extra is not None:
            col = self.columns[extra]
            self.columns[extra] = [(col[h] - sum(col[self.rows[i]] * w[h] for i, w in zip(selected, words)))
                                   % self.p for h in range(self.n)]
            self.mass[extra] += sum(self.mass[k] for k in x)
        for k in sorted(basis, reverse=True):
            self.columns.pop(k)
            self.mass.pop(k)
        for i in sorted(selected, reverse=True):
            self.rows.pop(i)

    def round(self, i, j, component, neighbours):
        forward = {self.rows[h] for h in component if h != i}
        backward = {self.rows[h] for h in neighbours if h != i} - forward
        self.seed(i, j)
        while forward:
            _, cols, inv = self.view()
            h = next(h for col in cols if len(col) == 1 for h in col if self.rows[h] in forward)
            forward.remove(self.rows[h])
            assert self.forward(h, inv) == 1
        while backward:
            row_support, _, _ = self.view()
            label = min(backward)
            backward.remove(label)
            h = self.rows.index(label)
            self.backward(h, row_support[h])

    def audit(self, support_limit):
        known = set(self.seeds)
        for i, word in [*self.front, *reversed(self.back)]:
            assert {h for h, x in enumerate(word) if x and h not in known} == {i}
            known.add(i)
        assert len(known) == self.n
        assert self.front_length <= support_limit * self.front_pivot_mass
        assert self.front_pivot_mass <= self.total_mass


def degree_two_blocks(n, cols):
    adj = [set() for _ in range(n)]
    for col in cols:
        if len(col) == 2:
            u, v = col
            adj[u].add(v)
            adj[v].add(u)
    remaining = set(range(n))
    blocks = []
    while remaining:
        root = min(remaining)
        seen = {root}
        order = [root]
        for h in order:
            fresh = sorted(adj[h] - seen)
            seen.update(fresh)
            order.extend(fresh)
        remaining -= seen
        blocks.append(order)
    return blocks


def step(s, stats):
    rows, cols, inv = s.view()
    n = len(rows)
    for i, support in enumerate(rows):
        if len(support) <= 2:
            s.backward(i, support)
            stats['low row'] += 1
            return
    for col in cols:
        if len(col) == 1:
            assert s.forward(next(iter(col)), inv) == 1
            stats['singleton column'] += 1
            return

    j = max(range(n), key=lambda k: len(cols[k]))
    if len(cols[j]) >= 5:
        pivots = [i for i, v in enumerate(inv[j]) if v]
        distant = [i for i in pivots if i not in cols[j]]
        if len(cols[j]) == 5 and not distant:
            s.local_block(j, pivots, rows)
            stats[f'local five-column block {len(pivots)}'] += 1
        else:
            s.round((distant or pivots)[0], j, set(), cols[j])
            stats['large degree'] += 1
        return

    blocks = degree_two_blocks(n, cols)
    block = max(blocks, key=len)[:4]
    if len(block) == 2:
        pairs = [b for b in blocks if len(b) == 2]
        for b in pairs:
            if sum(col == set(b) for col in cols) >= 2:
                assert s.forward(b[0], inv) <= 2
                stats['parallel low columns'] += 1
                return
        touching = [b for b in pairs if any(len(cols[k]) == 3 for i in b for k in rows[i])]
        block = (touching or pairs)[0]
        category = 'pair at degree three' if touching else 'isolated pairs at degree four'
    else:
        category = {1: 'regular', 3: 'low triple', 4: 'low four'}[len(block)]

    i = block[0]
    adjacent_columns = set.union(*(rows[h] for h in block))
    near_rows = set.union(*(cols[k] for k in adjacent_columns))
    threshold = 2 if len(block) == 4 else 3
    j = next((k for k, row in enumerate(inv) if row[i] and len(cols[k]) >= threshold
              and cols[k].isdisjoint(near_rows)), None)
    if j is None:
        # Every supported column of degree >= threshold is near the block.
        assert s.forward(i, inv) <= 1875
        stats['bounded forward witness'] += 1
        return
    if category == 'isolated pairs at degree four':
        assert len(cols[j]) == 4
    previous = len(s.rows)
    s.round(i, j, set(block), cols[j])
    removed = previous - len(s.rows)
    assert removed == len(block) + len(cols[j])
    if category == 'regular' or (category == 'pair at degree three' and removed == 5):
        assert any(len(c) <= 2 for c in s.view()[1])
    stats[category] += 1


def check(a, p, stats):
    if inverse(a, p) is None:
        return
    s = Reduction(a, p)
    while s.rows:
        step(s, stats)
        assert s.n - len(s.rows) >= 5 * len(s.seeds) - 1
    assert 5 * len(s.seeds) <= s.n
    s.audit(1875)
    stats['matrices'] += 1


def prescribed_low_graph(n, edges, p, rng):
    # Remaining column valences consist of one four per two, then threes.
    columns = [list(edge) for edge in edges]
    occupied = Counter(i for edge in edges for i in edge)
    slots = [i for i in range(n) for _ in range(3 - occupied[i])]
    valences = [4] * len(edges) + [3] * (n - 2 * len(edges))
    assert sum(valences) == len(slots)
    while True:
        rng.shuffle(slots)
        tail = []
        start = 0
        for degree in valences:
            col = slots[start:start + degree]
            if len(set(col)) < degree:
                break
            tail.append(col)
            start += degree
        else:
            columns.extend(tail)
            break
    a = [[0] * n for _ in range(n)]
    for j, col in enumerate(columns):
        for i in col:
            a[i][j] = rng.randrange(1, p)
    return a


def main():
    rng = Random(67209)
    stats = Counter()
    for p in (2, 3, 5):
        for flat in product(range(2), repeat=9):
            check([flat[:3], flat[3:6], flat[6:]], p, stats)
        for n in range(4, 20):
            for _ in range(55):
                a = [[0] * n for _ in range(n)]
                for i, row in enumerate(a):
                    degree = 3 if rng.randrange(3) else rng.randrange(1, 4)
                    support = {i, *rng.sample([k for k in range(n) if k != i], degree - 1)}
                    for j in support:
                        row[j] = rng.randrange(1, p)
                check(a, p, stats)
        for n in (17, 23, 31):
            for offsets in ((0, 1, 2), (0, 1, 4), (0, 3, 7)):
                a = [[int((j - i) % n in offsets) for j in range(n)] for i in range(n)]
                check(a, p, stats)
        for length in (2, 3):
            edges = [(i + h, i + h + 1) for i in range(0, 16, 4) for h in range(length)]
            for _ in range(12):
                check(prescribed_low_graph(37, edges, p, rng), p, stats)
        pairs = [(i, i + 1) for i in range(0, 28, 2)]
        for _ in range(15):
            check(prescribed_low_graph(28, pairs, p, rng), p, stats)
    for key in ('bounded forward witness', 'parallel low columns', 'singleton column', 'large degree',
                'regular', 'low triple', 'low four', 'pair at degree three', 'isolated pairs at degree four'):
        assert stats[key], key
    assert all(stats[f'local five-column block {s}'] for s in range(2, 6))
    print(dict(sorted(stats.items())))


if __name__ == '__main__':
    main()
