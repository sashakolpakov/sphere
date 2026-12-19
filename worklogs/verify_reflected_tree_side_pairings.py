"""Check the signed one-face map for pairings on a tree with paths cut at odd vertices."""

from collections import defaultdict
from random import Random


class Classes:
    def __init__(self, size):
        self.parent = list(range(size))

    def root(self, i):
        while i != self.parent[i]:
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i

    def join(self, i, j):
        self.parent[self.root(i)] = self.root(j)

    def count(self):
        return len({self.root(i) for i in range(len(self.parent))})


def prepare(edges):
    n = len(edges)
    adj = defaultdict(list)
    all_edges = edges.copy()
    for i, (u, v) in enumerate(edges):
        adj[u].append((i, v))
        adj[v].append((i, u))
    extra = n + 1
    odd = [v for v in range(n + 1) if len(adj[v]) % 2]
    for v in odd:
        i = len(all_edges)
        all_edges.append((extra, v))
        adj[extra].append((i, v))
        adj[v].append((i, extra))
    seen = set()
    stack = [(None, None, extra)]
    tour = []
    while stack:
        v = stack[-1][2]
        if not adj[v]:
            tour.append(stack.pop())
            continue
        i, u = adj[v].pop()
        if i not in seen:
            seen.add(i)
            stack.append((i, v, u))
    runs = []
    for i, u, v in reversed(tour[:-1]):
        if u == extra:
            runs.append([])
        if i < n:
            runs[-1].append((i, u, v))
    assert len(runs) == len(odd) // 2 and all(runs)
    positions = [step for run in runs for step in run]
    assert len(positions) == n
    return len(runs), {i: (j, u, v) for j, (i, u, v) in enumerate(positions)}


def check(edges, prepared, pairs):
    d, positions = prepared
    n = len(edges)
    quotient = Classes(n + 1)
    polygon = Classes(n)
    for i, j in pairs:
        a, u, _ = positions[i]
        b, x, _ = positions[j]
        same = (u == edges[i][0]) == (x == edges[j][0])
        quotient.join(edges[i][0], edges[j][0])
        quotient.join(edges[i][1], edges[j][1])
        polygon.join(a, b if same else (b + 1) % n)
        polygon.join((a + 1) % n, (b + 1) % n if same else b)
    rank = n // 2 + 1 - quotient.count()
    genus = n // 2 + 1 - polygon.count()
    assert 0 <= genus <= rank + d - 1
    return rank, genus


def pairings(names):
    if not names:
        yield []
        return
    i = names[0]
    for j in names[1:]:
        for p in pairings([x for x in names[1:] if x != j]):
            yield [(i, j)] + p


def tree(parents):
    colour = [0]
    result = []
    for v, u in enumerate(parents, 1):
        colour.append(1 - colour[u])
        result.append((u, v) if not colour[u] else (v, u))
    return result


def main():
    rng = Random(190419)
    total = trees = 0
    for n in range(2, 19, 2):
        parents = [[0] * n, list(range(n)), [(i - 1) // 2 for i in range(1, n + 1)]]
        parents.extend([[rng.randrange(i) for i in range(1, n + 1)] for _ in range(8)])
        for ps in parents:
            edges = tree(ps)
            prep = prepare(edges)
            if n <= 8:
                cases = pairings(list(range(n)))
            else:
                names = [rng.sample(range(n), n) for _ in range(150)]
                cases = (list(zip(seq[::2], seq[1::2])) for seq in names)
            for p in cases:
                b, _ = check(edges, prep, p)
                total += 1
                trees += b == 0
    print(f"Checked {total} paired trees, including {trees} with tree quotient.")


if __name__ == "__main__":
    main()
