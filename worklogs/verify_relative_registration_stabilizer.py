"""Schreier rewrite the two chart loop subgroups in the point stabilizer."""

from verify_four_cycle_registration_words import labels
from verify_four_cycle_rotations import (
    inverse,
    mul,
    regina_group,
)
from verify_mixed_four_cycle_action import charts
from verify_two_based_registration_returns import check


def back(word):
    return [-x for x in reversed(word)]


def generators(adj, root):
    queue = [root]
    paths = {root: []}
    loops = []
    for u in queue:
        for v, row in adj[u]:
            extended = paths[u] + row
            if v not in paths:
                queue.append(v)
                paths[v] = extended
            else:
                loops.append(extended + back(paths[v]))
    return paths, loops


def graph(n, pairs):
    adj = [[] for _ in range(n)]
    for start, end, row in pairs:
        adj[start].append((end, row))
        adj[end].append((start, back(row)))
    return adj


def loops(tau, X, join):
    u, k, j = charts(tau)
    f, e = labels(tau)
    rows = []
    for a, b, w in [(X, k, e), (mul(X, inverse(u)), mul(u, j), f)]:
        edges = [(i, z, []) for i, z in enumerate(a)]
        edges.extend((i, z, [w[i]]) for i, z in enumerate(b))
        paths, rel = generators(graph(len(a), edges), X[join])
        assert len(paths) == len(a)
        rows += rel
    return [r for r in rows if r]


def rewrite(rows, sig):
    k = len(sig[0])
    adj = graph(
        k, [(s, t, [i + 1]) for i, p in enumerate(sig) for s, t in enumerate(p)]
    )
    pre = list(map(inverse, sig))

    def follow(s, w):
        out = []
        for x in w:
            i = abs(x) - 1
            if x < 0:
                s = pre[i][s]
            out.append((i * k + s + 1) * (1 if x > 0 else -1))
            if x > 0:
                s = sig[i][s]
        return s, out

    branches = graph(k, [(s, *follow(s, row)) for row in rows for s in range(k)])
    seen = set()
    for o in range(k):
        if o in seen:
            continue
        tree, _ = generators(adj, o)
        orbit, T = generators(branches, o)
        assert tree.keys() == orbit.keys()
        seen.update(tree)
        # Collapse only the edges of a Schreier tree for F. The other
        # edges give a free basis of B, and T gives B intersect L.
        edges = {i * k + s + 1 for s in tree for i in range(len(sig))}
        for s, word in tree.items():
            end, path = follow(o, word)
            assert end == s
            if path:
                edges.remove(abs(path[-1]))
        assert len(edges) == 1 + (len(sig) - 1) * len(tree)
        names = {a: j + 1 for j, a in enumerate(sorted(edges))}
        relations = [
            [names[abs(x)] * (1 if x > 0 else -1) for x in row if abs(x) in names]
            for row in T
        ]
        assert not regina_group(len(edges), relations).countGenerators()


def main():
    tau = (1, 2, 0)
    X = (10, 9, 11, 7, 4, 8, 2, 3, 5, 1, 0, 6)
    sig = ((0, 2, 1), (1, 0, 2), (1, 0, 2))
    check(tau, X, 4, sig)
    rewrite(loops(tau, X, 4), sig)
    unit = tuple(range(3))
    check(tau, X, 7, (unit,) * 3)
    rewrite(loops(tau, X, 7), (unit,) * 3)
    tau = (1, 0)
    X = (0, 1, 7, 5, 4, 6, 2, 3)
    sig = ((1, 2, 0), (0, 2, 1))
    check(tau, X, 2, sig)
    rewrite(loops(tau, X, 2), sig)
    print("Verified the relative normal generation in the free Schreier stabilizers.")


if __name__ == "__main__":
    main()
