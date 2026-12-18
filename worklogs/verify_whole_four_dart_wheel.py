"""Compare whole-square wheel returns with the original signed face-table returns."""

from collections import Counter
from itertools import combinations

from verify_projected_return_components import edge_rows, face_data, fixture_tables
from verify_wheel_registration_counts import components, compose, cycles, inverse


class Forest:
    def __init__(self, size):
        self.parent = list(range(size))

    def root(self, vertex):
        while vertex != self.parent[vertex]:
            vertex = self.parent[vertex]
        return vertex

    def join(self, u, v):
        a, b = self.root(u), self.root(v)
        if a == b:
            return False
        self.parent[a] = b
        return True


def midpoint(i, j):
    return ('mid', *sorted((i, j)))


def canonical_word(letters):
    word = tuple(letters)
    other = tuple(-x for x in reversed(word))
    return min(w[j:] + w[:j] for w in (word, other) for j in range(len(w)))


def check(name, table, *unused):
    n = len(table)
    mates, pairs, names = face_data(table)
    vertices = Forest(4 * n)
    signs = {0: 1}
    stack = [0]
    while stack:
        t = stack.pop()
        for f, (u, code) in enumerate(table[t]):
            g = tuple(map(int, code))
            inversions = sum(x > y for x, y in combinations(g, 2))
            target = signs[t] * (-1 if inversions % 2 == 0 else 1)
            if (t, f) not in names:
                if u not in signs:
                    signs[u] = target
                    stack.append(u)
                for i in range(4):
                    if i != f:
                        vertices.join(4 * t + i, 4 * u + g[i])
    sides = {}
    squares = {}
    old_edges = set()
    for t, f in names:
        triangle = [i for i in range(4) if i != f]
        if signs[t] * (-1) ** f < 0:
            triangle.reverse()
        for j, vertex in enumerate(triangle):
            a, b, c = [vertices.root(4 * t + triangle[(j + k) % 3]) for k in range(3)]
            old_edges.add(tuple(sorted((a, b))))
            corner = (('old', a), midpoint(a, b), ('face', t, f), midpoint(c, a))
            darts = []
            for h in range(4):
                key = tuple(sorted((corner[h], corner[(h + 1) % 4])))
                if key not in sides:
                    sides[key] = len(sides)
                darts.append(sides[key])
            squares[t, f, vertex] = darts
    shell_vertices = set(i for edge in old_edges for i in edge)
    assert sum(all(pair in old_edges for pair in combinations(clique, 2))
               for clique in combinations(sorted(shell_vertices), 4)) == n
    m = len(sides)
    assert len(squares) == 6 * (n + 1) and m == 12 * (n + 1)
    a, c, d = ([None] * m for _ in range(3))
    old_letter = [None] * m
    square_pairs = {}
    new_letter = [None] * m
    radial = set()
    for (t, f, i), darts in squares.items():
        u, code = table[t][f]
        g = tuple(map(int, code))
        mate = (u, g[f], g[i])
        pair = tuple(sorted(((t, f, i), mate)))
        square_pairs.setdefault(pair, len(square_pairs) + 1)
        sign = 1 if (t, f) == pairs[names[t, f]][0] else -1
        for h in (0, 2):
            x = darts[h]
            assert a[x] is None
            a[x], c[x] = darts[h + 1], darts[h - 1]
            d[x] = squares[mate][3 - h]
            old_letter[x] = sign * (names[t, f] + 1)
            new_letter[x] = sign * square_pairs[pair]
            if h == 2:
                radial.add(x)
    assert all(sorted(row) == list(range(m)) for row in (a, c, d))
    # D_8 * C_2 on the two darts of each centre edge.
    square_rotation, square_match = [None] * (2 * m), [None] * (2 * m)
    exchange = tuple(i ^ 1 for i in range(2 * m))
    cback, dback = inverse(c), inverse(d)
    for i in range(m):
        square_rotation[2*i], square_rotation[2*i+1] = 2*a[i]+1, 2*cback[i]
        square_match[2*i], square_match[2*i+1] = 2*d[i]+1, 2*dback[i]
    assert compose(square_match, compose(square_rotation, square_match)) == inverse(square_rotation)
    for block in cycles(square_rotation):
        octet = set(block) | {square_match[i] for i in block}
        assert len(block) == 4 and len(octet) == 8
    assert len(cycles(compose(square_rotation, exchange))) == len(squares) + 2
    assert len(cycles(compose(square_match, exchange))) == 2 * len(cycles(d))
    # Restriction to the even subgroup V_4 * Z on black sites.
    def black(row):
        assert all(row[i] % 2 == 0 for i in range(0, 2 * m, 2))
        return tuple(row[i] // 2 for i in range(0, 2 * m, 2))

    s = black(compose(square_rotation, square_match))
    w = black(compose(inverse(square_rotation), square_match))
    t = black(compose(square_match, exchange))
    assert compose(s, w) == compose(w, s)
    assert all(len({i, s[i], w[i], s[w[i]]}) == 4 for i in range(m))
    st, wt = compose(s, t), compose(w, t)
    assert components((list(range(m)), st, wt)) == 1
    assert len(cycles(st)) + len(cycles(wt)) == len(squares) + 2
    assert components((list(range(m)), a, c)) == 1
    assert all(len(block) == 2 for block in cycles(compose(inverse(a), c)))
    clock = a.copy()
    forest = Forest(m)
    for block in cycles(a):
        for x in block:
            forest.join(block[0], x)
    for darts in squares.values():
        x, y = darts[0], darts[2]
        if forest.join(x, y):
            clock[x], clock[y] = clock[y], clock[x]
    assert len(cycles(clock)) == 1
    for prefix in (a, c):
        assert len(cycles(prefix)) + len(cycles(compose(inverse(prefix), clock))) == m + 1
    new_words = Counter()
    radial_pairs = Forest(len(square_pairs) + 1)
    for block in cycles(d):
        if block[0] in radial:
            assert set(block) <= radial and len(block) == 2
            l, r = (new_letter[i] for i in block)
            assert l * r < 0 and old_letter[block[0]] == -old_letter[block[1]]
            radial_pairs.join(abs(l), abs(r))
        else:
            assert not (set(block) & radial)
            new_words[canonical_word(old_letter[i] for i in block)] += 1
    assert len({radial_pairs.root(i) for i in square_pairs.values()}) == len(pairs)
    original = Counter()
    for orbit in edge_rows(mates):
        word = []
        for t, f, _ in orbit:
            if (t, f) in names:
                j = names[t, f]
                word.append((j + 1) * (1 if (t, f) == pairs[j][0] else -1))
        original[canonical_word(word)] += 2
    assert new_words == original
    print(f'{name}: {n} tetrahedra, {m} sites, {len(square_pairs)} packet pairs.')


if __name__ == '__main__':
    for fixture in fixture_tables():
        check(*fixture)
