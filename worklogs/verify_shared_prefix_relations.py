"""Check ordered substitutions on actual columns of the fixed star schedule."""

from itertools import combinations, groupby

from verify_adaptive_cycle_certificates import compose, cycles, inverse, length, swap


def successor(word):
    return dict(zip(word, word[1:] + word[:1]))


def star_columns(order):
    """Return the common order before deletion and the selected physical words."""
    m = len(order)
    k = 2 * (m - 1)
    stages = [swap(m, 0, (h + 1) // 2) if h % 2 else list(range(m)) for h in range(k)]
    r = [((h + 1) % k) * m + i for h in range(k) for i in range(m)]
    # s depends only on the star schedule, even though the f-layers depend on T.
    stage_map = [m * h + i for h, stage in enumerate(stages) for i in stage]
    s = compose(inverse(stage_map), compose(r, stage_map))
    beta = r.copy()
    while len(cycles(beta)) > 1:
        owner = {a: index for index, block in enumerate(cycles(beta)) for a in block}
        a, b = next(
            (a, b)
            for cycle in cycles(compose(inverse(beta), s))
            for a, b in combinations(cycle, 2)
            if owner[a] != owner[b]
        )
        beta[a], beta[b] = beta[b], beta[a]
    protected = list(order)
    queries = []
    T = successor(protected)
    for j in range(1, m):
        h = 2 * j - 1
        prefix = order[1 : order.index(j) + 1]
        layer = compose([T[i] for i in range(m)], stages[h])
        assert all(layer[i] == nxt for i, nxt in successor(prefix).items())
        queries.append([m * h + i for i in prefix])
    retained = set(protected).union(*queries)
    column_order = [i for i in cycles(beta)[0] if i in retained]
    return column_order, protected, queries


class Columns:
    def __init__(self, order):
        self.beta, self.protected, self.queries = star_columns(order)
        self.variable = {site: site % len(order) for site in self.beta}
        self.definitions = []
        self.next_site = max(self.beta) + 1
        self.next_name = len(order)
        self.expansion = {i: (i,) for i in order}

    def arrays(self):
        B = len(self.beta)
        numbered = {site: i for i, site in enumerate(self.beta)}
        f = [-1] * B
        for word in [self.protected, *self.queries, *self.definitions]:
            for site, target in successor(word).items():
                assert f[numbered[site]] == -1
                f[numbered[site]] = numbered[target]
        assert sorted(f) == list(range(B))
        r = [-1] * B
        blocks = {}
        for i, site in enumerate(self.beta):
            blocks.setdefault(self.variable[site], []).append(i)
        for block in blocks.values():
            for i, j in successor(block).items():
                r[i] = j
        s = compose(inverse(f), compose(r, f))
        circle = list(range(1, B)) + [0]
        for p in (r, s):
            assert length(p) + length(compose(inverse(p), circle)) == B - 1
        return f

    def combine(self, uses):
        """Combine one common adjacent pair in the listed temporal subspan."""
        p = [row[i] for row, i in uses]
        q = [row[i + 1] for row, i in uses]
        first_predecessor = uses[0][0][uses[0][1] - 1]
        for strip in (p, q):
            name = self.variable[strip[0]]
            block = [s for s in self.beta if self.variable[s] == name]
            start = block.index(strip[0])
            assert (block + block)[start : start + len(strip)] == strip
        a, b = self.variable[p[0]], self.variable[q[0]]
        assert a != b
        v, w = self.next_name, self.next_name + 1
        self.next_name += 2
        b_star, v_star, w_a, w_v = range(self.next_site, self.next_site + 4)
        self.next_site += 4
        self.expansion[v] = self.expansion[a] + self.expansion[b]
        new_order = []
        removed = set(p[1:])
        for site in self.beta:
            if site == q[0]:
                new_order.extend((b_star, v_star))
            if site == first_predecessor:
                new_order.extend((w_a, w_v))
            if site not in removed:
                new_order.append(site)
        self.beta = new_order
        for row, i in uses:
            del row[i]
        self.variable.update(dict.fromkeys(q, v))
        self.variable.update({b_star: b, v_star: v, w_a: w, w_v: w})
        self.definitions.extend(([w_a, p[0], b_star], [w_v, v_star]))
        self.arrays()


def check(order):
    columns = Columns(order)
    columns.arrays()
    protected_order = [i for i in columns.beta if i < len(order)]
    k = len(order) - 1
    endpoints = [order.index(j) for j in range(1, k + 1)]

    def visit(a, b):
        if a == b:
            return
        center = (a + b) // 2
        visit(a, center)
        visit(center + 1, b)
        left = tuple(order[a : center + 1])
        right = tuple(order[center + 1 : b + 1])
        for is_cut, group in groupby(
            enumerate(endpoints), key=lambda pair: a <= pair[1] < b
        ):
            if is_cut:
                continue
            uses = []
            for j, rank in group:
                if rank >= b:
                    row = columns.queries[j]
                    expanded = [columns.expansion[columns.variable[s]] for s in row]
                    pos = expanded.index(left)
                    assert expanded[pos + 1] == right
                    uses.append((row, pos))
            if uses:
                columns.combine(uses)

    visit(1, k)
    f = columns.arrays()
    protected = [i for i, site in enumerate(columns.beta) if site in columns.protected]
    if len(order) >= 4:
        long_cycles = [cycle for cycle in cycles(f) if len(cycle) == len(order)]
        assert len(long_cycles) == 1 and set(long_cycles[0]) == set(protected)
    decoded = {
        protected_order[j]: protected_order[protected.index(f[p])]
        for j, p in enumerate(protected)
    }
    assert decoded == successor(list(order))
    numbered = {site: i for i, site in enumerate(columns.beta)}
    names = [columns.variable[site] for site in columns.beta]
    grammar = {}
    for triple, double in zip(columns.definitions[::2], columns.definitions[1::2]):
        first, second = numbered[triple[0]], numbered[double[0]]
        assert names[first] == names[second]
        assert f[f[f[first]]] == first and f[f[second]] == second
        grammar[names[f[second]]] = (names[f[first]], names[f[f[first]]])

    def terminals(name):
        if name not in grammar:
            return (name,)
        a, b = grammar[name]
        return terminals(a) + terminals(b)

    for j, row in enumerate(columns.queries):
        i = numbered[row[0]]
        expanded = []
        for _ in row:
            expanded.extend(terminals(names[i]))
            i = f[i]
        assert i == numbered[row[0]] and expanded == list(order[1 : endpoints[j] + 1])
    depth = (k - 1).bit_length()
    assert len(columns.beta) <= len(order) + k * (depth + 1) + 5 * k * depth
    assert all(len(row) <= depth + 1 for row in columns.queries)
    assert sum(map(len, columns.queries)) == 1 + sum(j.bit_count() for j in range(k))


if __name__ == "__main__":
    for tail in (
        (1, 2),
        (1, 2, 3, 4, 5, 6, 7, 8),
        (7, 6, 5, 4, 3, 2, 1),
        (2, 5, 3, 8, 6, 1, 4, 7),
        (9, 3, 7, 1, 10, 4, 8, 2, 6, 5),
    ):
        check((0, *tail))
    print(
        "Shared prefixes, native column rotations, protected decoding and size bound verified."
    )
