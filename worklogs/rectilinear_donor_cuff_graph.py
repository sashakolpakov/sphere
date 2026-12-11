"""Green cuff graph of any selected family of native rectilinear variation bands."""

from bisect import bisect_right
from itertools import pairwise


def strip_variations(permutation):
    """Use zero-based site indices and signed one-based temporal prefix letters."""
    n = len(permutation)
    times = [0] * n
    for t, site in enumerate(permutation, 1):
        times[site] = t
    variations = []
    for i, (a, b) in enumerate(pairwise(times)):
        lo, hi = sorted((a, b))
        flags = [
            False,
            *(lo <= s < hi and permutation[s - 1] <= i for s in range(1, n + 1)),
            False,
        ]
        w = [s if flags[s] else -s for s in range(1, n + 1) if flags[s] != flags[s + 1]]
        variations.append(w if a < b else [-s for s in reversed(w)])
    return variations


def cuff_graph(permutation, kept, variations=None):
    """An edge is (intersection cost, left cuff, right cuff, temporal letter)."""
    n = len(permutation)
    variations = strip_variations(permutation) if variations is None else variations
    kept = sorted(kept)
    selected = set(kept)
    if len(selected) != len(kept) or not selected <= set(range(n - 1)):
        raise ValueError("separators must be distinct indices between sites")
    cuts = [[] for _ in range(n + 1)]
    for i, word in enumerate(variations):
        for z in word:
            cuts[abs(z)].append(i)
    edges = []
    for t, a in enumerate(permutation, 1):
        b = permutation[t] if t < n else 0
        before = bisect_right(kept, a - 1)
        cost = 0
        for i in sorted(cuts[t], reverse=a > b):
            if i in selected:
                cost += 1
            else:
                after = bisect_right(kept, i)
                edges.append((cost, before, after, t))
                before, cost = after, 0
        edges.append((cost, before, bisect_right(kept, b - 1), t))
    return edges


def green_tree(permutation, kept, variations=None):
    """Return a minimum-weight spanning tree of actual green fragments."""
    edges = cuff_graph(permutation, kept, variations)
    parent = list(range(len(kept) + 1))

    def root(a):
        while a != parent[a]:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    result = []
    for edge in sorted(edges):
        _, a, b, _ = edge
        a, b = root(a), root(b)
        if a != b:
            parent[a] = b
            result.append(edge)
    assert len(result) == len(kept)
    return result
