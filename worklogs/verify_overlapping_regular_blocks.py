"""Check the constants and graph substitutions in the regular-tower obstruction."""

from collections import Counter, deque
from fractions import Fraction
from itertools import combinations


def check_parameters():
    t, d, delta = 32, 2048, Fraction(1, 32)
    bad_sum = delta / (1 - 8 * delta)
    assert bad_sum == Fraction(1, 24)
    assert Fraction(2, d) + bad_sum / t < delta / 8
    assert 2 * d * t + 2 == 131074


class Graph:
    """An arc is a signed one-based edge index."""

    def __init__(self, order=0):
        self.order = order
        self.edges = []
        self.cycles = []

    def add_vertex(self):
        self.order += 1
        return self.order - 1

    def link(self, u, v):
        assert 0 <= u < self.order and 0 <= v < self.order
        self.edges.append((u, v))
        return len(self.edges)

    def arc(self, i):
        assert i
        e = self.edges[abs(i) - 1]
        return e if i > 0 else e[::-1]

    def degrees(self):
        return Counter(x for edge in self.edges for x in edge)

    def adj(self):
        result = [[] for _ in range(self.order)]
        for i, (u, v) in enumerate(self.edges, 1):
            result[u].append(i)
            result[v].append(-i)
        return result

    def check_simple(self):
        assert all(u != v for u, v in self.edges)
        assert len(set(map(frozenset, self.edges))) == len(self.edges)

    def check_basis(self, degree, length=None, occurrences=None):
        """Check simple cyclic walks and independence on binary chains."""
        assert max(self.degrees().values()) <= degree
        assert len(self.cycles) == len(self.edges) - self.order + 1
        frequency = Counter()
        basis = {}
        for word in self.cycles:
            assert length is None or len(word) <= length
            assert len({self.arc(i)[0] for i in word}) == len(word)
            for j, i in enumerate(word):
                assert self.arc(word[j - 1])[1] == self.arc(i)[0]
            frequency.update(map(abs, word))
            row = set(map(abs, word))
            while row:
                lead = max(row)
                if lead not in basis:
                    basis[lead] = row
                    break
                row ^= basis[lead]
            assert row
        if occurrences is not None:
            assert max(frequency.values()) <= occurrences
        adj = self.adj()
        seen, queue = {0}, [0]
        for u in queue:
            for i in adj[u]:
                v = self.arc(i)[1]
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
        assert len(seen) == self.order
        return self.order, len(self.edges), len(self.cycles)


def cubic_expansion(g):
    result = Graph()
    ends = {}
    for adj in g.adj():
        assert len(adj) >= 3
        for i in adj:
            ends[i] = result.add_vertex()
        for j, i in enumerate(adj):
            result.link(ends[adj[j - 1]], ends[i])
    for i in range(1, len(g.edges) + 1):
        a, b, c, d = [result.add_vertex() for _ in range(4)]
        for u, v in [(a, c), (a, d), (b, c), (b, d), (c, d)]:
            result.link(u, v)
        result.link(a, ends[i])
        result.link(b, ends[-i])
    assert result.order == 6 * len(g.edges)
    assert set(result.degrees().values()) == {3}
    result.check_simple()


def reverse(word):
    return [-i for i in reversed(word)]


def product(g):
    m = g.order
    assert set(g.degrees().values()) == {3}
    result = Graph(m * m)
    # The initial edges of layer 0 retain their old indices.
    horizontal = [
        [result.link(u + m * j, v + m * j) for u, v in g.edges] for j in range(m)
    ]
    vertical = [
        [result.link(u + m * j, u + m * (j + 1)) for u in range(m)]
        for j in range(m - 1)
    ]
    for j, links in enumerate(vertical):
        for i, (u, v) in enumerate(g.edges):
            result.cycles.append(
                [horizontal[j][i], links[v], -horizontal[j + 1][i], -links[u]]
            )
    adj = g.adj()
    paths, tree, queue = {0: []}, set(), deque([0])
    while queue:
        u = queue.popleft()
        for i in adj[u]:
            v = g.arc(i)[1]
            if v not in paths:
                paths[v] = paths[u] + [i]
                tree.add(abs(i))
                queue.append(v)
    for i, (u, v) in enumerate(g.edges, 1):
        if i in tree:
            continue
        a, b = paths[u], paths[v]
        while a and b and a[0] == b[0]:
            a, b = a[1:], b[1:]
        result.cycles.append(a + [i] + reverse(b))
    assert sum(map(len, result.cycles)) <= 4 * (m - 1) * 3 * m // 2 + m * (m // 2 + 1)
    result.check_basis(5, max(m, 4))
    return result


def ladders(g):
    out = Graph(g.order)
    last = {}
    vertex = list(range(g.order))
    paths = [[] for _ in vertex]
    for i, (u, v) in enumerate(g.edges, 1):
        last[i] = out.link(u, v), 0, 0
    for word in g.cycles:
        for arc in word:
            u = g.arc(arc)[0]
            new = out.add_vertex()
            paths[u].append(out.link(vertex[u], new))
            vertex[u] = new
        lift = []
        for arc in word:
            i = abs(arc)
            u, v = g.arc(i)
            old, a, b = last[i]
            new = out.link(vertex[u], vertex[v])
            out.cycles.append([old] + paths[v][b:] + [-new] + reverse(paths[u][a:]))
            lift.append(new if arc > 0 else -new)
            last[i] = new, len(paths[u]), len(paths[v])
        out.cycles.append(lift)
    out.check_basis(6, occurrences=5)
    return out


def triangles(g):
    out = Graph(g.order)
    out.edges = g.edges.copy()
    for word in g.cycles:
        work = deque(word)
        first = True
        while len(work) > 3:
            if first:
                work.rotate(1)
            else:
                work.rotate(2)
            a, b = work.popleft(), work.popleft()
            diag = out.link(out.arc(a)[0], out.arc(b)[1])
            out.cycles.append([a, b, -diag])
            work.append(diag)
            first = not first
        out.cycles.append(list(work))
    out.check_basis(36, 3, 5)
    return out


def final_split(g):
    out = Graph()
    attachment, pos, paths = {}, {}, []
    for adj in g.adj():
        path = []
        for j, i in enumerate(adj):
            pos[i] = j
            attachment[i] = out.add_vertex()
            if j:
                path.append(out.link(attachment[adj[j - 1]], attachment[i]))
        paths.append(path)
    lifts = {}
    for i in range(1, len(g.edges) + 1):
        a, b = out.add_vertex(), out.add_vertex()
        lifts[i] = [
            out.link(attachment[i], a),
            out.link(a, b),
            out.link(b, attachment[-i]),
        ]
        lifts[-i] = reverse(lifts[i])
    for word in g.cycles:
        lift = []
        for j, i in enumerate(word):
            a, b = pos[-word[j - 1]], pos[i]
            path = paths[g.arc(i)[0]]
            lift += path[a:b] if a <= b else reverse(path[b:a])
            lift += lifts[i]
        out.cycles.append(lift)
    out.check_simple()
    return out.check_basis(3, 114, 90)


def main():
    check_parameters()
    test = Graph(2)
    for u, v in [(0, 0), (1, 1), (0, 1), (0, 1)]:
        test.link(u, v)
    cubic_expansion(test)
    for m in [4, 6, 8]:
        g = Graph(m)
        if m == 4:
            for u, v in combinations(range(m), 2):
                g.link(u, v)
        else:
            h = m // 2
            for i in range(h):
                g.link(i, i + h)
                for shift in [0, h]:
                    g.link(shift + i, shift + (i + 1) % h)
        print(m, final_split(triangles(ladders(product(g)))))


if __name__ == "__main__":
    main()
