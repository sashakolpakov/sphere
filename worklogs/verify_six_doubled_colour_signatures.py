"""Verify the double-colour seam, intrinsic crossing pair and sibling recoding."""

from collections import defaultdict
from itertools import combinations
from random import Random

from verify_edge_orbit_sphere_registration import triangulation

COLOURS = tuple(combinations(range(4), 2))


def cube():
    return tuple(tuple(v ^ (1 << c) for v in range(16)) for c in range(4))


def union(rows, other):
    return tuple(p + tuple(len(p) + j for j in q) for p, q in zip(rows, other))


def force(rows, x, y, colours):
    result = [list(row) for row in rows]
    for c in colours:
        row = result[c]
        a, b = row[x], row[y]
        if a != y:
            row[x] = y
            row[y] = x
            row[a] = b
            row[b] = a
    return tuple(map(tuple, result))


def reachable(rows, start, excluded=(), erased=()):
    allowed = set(range(len(rows[0]))) - set(excluded)
    seen = {start}
    queue = [start]
    for v in queue:
        for c, row in enumerate(rows):
            w = row[v]
            e = (c, min(v, w))
            if w in allowed and w not in seen and e not in erased:
                seen.add(w)
                queue.append(w)
    return seen


def as_bipartite(rows):
    n = len(rows[0])
    sign = {0: 0}
    queue = [0]
    for v in queue:
        for row in rows:
            w = row[v]
            if w not in sign:
                sign[w] = 1 - sign[v]
                queue.append(w)
            assert sign[w] != sign[v]
    assert len(queue) == n
    b = [v for v in range(n) if not sign[v]]
    white = {v: i for i, v in enumerate(v for v in range(n) if sign[v])}
    return tuple(tuple(white[row[v]] for v in b) for row in rows)


def double_pairs(rows):
    result = defaultdict(list)
    for c, row in enumerate(rows):
        for x, y in enumerate(row):
            if x < y:
                result[x, y].append(c)
    return {k: tuple(v) for k, v in result.items() if len(v) > 1}


def undo_seam(rows, x, y, S):
    live = reachable(rows, x) - {x, y}
    other = next(i for i in range(4) if i not in S)
    start, end = rows[other][x], rows[other][y]
    # Every separating cut strikes this particular surviving path.
    previous = {start: None}
    queue = [start]
    for i in queue:
        if i == end:
            break
        for c, p in enumerate(rows):
            j = p[i]
            if j in live and j not in previous:
                previous[j] = (i, c)
                queue.append(j)
    path = []
    last = end
    while last != start:
        i, c = previous[last]
        if c in S:
            path.append((c, min(i, last)))
        last = i
    cuts = set()
    for first in path:
        c = next(q for q in S if q != first[0])
        for i in sorted(live):
            j = rows[c][i]
            if j not in live or i > j:
                continue
            candidate = frozenset((first, (c, i)))
            if end not in reachable(rows, start, (x, y), candidate):
                cuts.add(candidate)
    assert len(cuts) == 1
    edges = cuts.pop()
    left = reachable(rows, start, (x, y), edges)
    result = [list(row) for row in rows]
    for c, i in edges:
        j = rows[c][i]
        a, b = (i, j) if i in left else (j, i)
        result[c][x], result[c][a] = a, x
        result[c][y], result[c][b] = b, y
    return tuple(map(tuple, result))


def puncture_good(rows, z):
    live = set(range(len(rows[0]))) - {z}
    edges = [
        (i, j)
        for i, q in enumerate(rows)
        for j, k in enumerate(q)
        if j < k and j in live and k in live
    ]

    def has_bridge(blocked):
        discovered = {}

        def dfs(v, parent):
            discovered[v] = t = len(discovered)
            low = t
            for c, row in enumerate(rows):
                w = row[v]
                incidence = (c, min(v, w))
                if w == z or incidence in (parent, blocked):
                    continue
                if w in discovered:
                    low = min(low, discovered[w])
                else:
                    back = dfs(w, incidence)
                    if back > t:
                        raise StopIteration
                    low = min(low, back)
            return low

        try:
            dfs(min(live), None)
        except StopIteration:
            return True
        return len(discovered) != len(live)

    return not has_bridge(None) and all(not has_bridge(edge) for edge in edges)


def nonrobust_example():
    C = cube()
    first = force(union(C, C), 0, 16, (0, 1))
    rows = union(first, C)
    # Delete station 16, one endpoint of the double, and station 32 from
    # the third cube. Ordinary tetrahedral connected sum restores simplicity.
    remaining = sorted(set(range(48)) - {16, 32})
    names = {v: i for i, v in enumerate(remaining)}
    output = []
    for row in rows:
        q = list(row)
        a, b = q[16], q[32]
        q[a], q[b] = b, a
        output.append(tuple(names[q[i]] for i in remaining))
    return tuple(output)


def one_sided_checks():
    C = cube()
    bad = nonrobust_example()
    assert triangulation(as_bipartite(bad)).isSphere() and not double_pairs(bad)
    live = set(range(len(bad[0])))
    for x, y in combinations(live, 2):
        assert len(reachable(bad, min(live - {x, y}), (x, y))) == len(live) - 2
    good = [z for z in live if puncture_good(bad, z)]
    assert 0 not in good and len(good) >= 1 + (len(live) + 2) // 2
    original = union(C, bad)
    trials = ambiguous = 0
    for S in COLOURS:
        whole = force(original, 1, 16, S)
        # The two endpoints of the true crossing pair have their prescribed
        # labels, independent of how many internal child cuts also separate.
        excluded = (1, 16)
        other = next(i for i in range(4) if i not in S)
        s, t = whole[other][1], whole[other][16]
        live = set(range(len(whole[0]))) - set(excluded)
        near = []
        c, d = S
        for i in live:
            a = whole[c][i]
            if a not in live or i > a:
                continue
            for j in live:
                b = whole[d][j]
                if b not in live or j > b:
                    continue
                reach = reachable(whole, 0, excluded, ((c, i), (d, j)))
                if s in reach and t not in reach:
                    near.append(reach)
        assert min(near, key=len) == set(range(16)) - {1}
        ambiguous += len(near) > 1
        trials += 1
    assert ambiguous
    print(
        "Nonrobust primitive",
        len(bad[0]),
        "chambers, robust stations",
        len(good),
        "signature tests",
        trials,
        "multiple same-colour candidate crossings",
        ambiguous,
    )


def main():
    one_sided_checks()
    primitive = cube()
    base = union(primitive, primitive)
    for signature in COLOURS:
        joined = force(base, 0, 16, signature)
        assert double_pairs(joined) == {(0, 16): signature}
        assert undo_seam(joined, 0, 16, signature) == base
        assert triangulation(as_bipartite(joined)).isSphere()
        for x, y in combinations(range(32), 2):
            z = next(i for i in range(32) if i not in (x, y))
            assert len(reachable(joined, z, (x, y))) == 30

    # The lists at each primitive root appear before and after its parent
    # edge; two old roles are mapped to each receiving chamber.
    children = {
        0: {0: [(1, 0), (2, 2)], 1: [(3, 1)], 4: [(4, 0)]},
        1: {0: [(5, 1)], 1: [(6, 0), (7, 2)]},
        2: {4: [(8, 2)]},
    }
    n = 9
    original = primitive
    for _ in range(1, n):
        original = union(original, primitive)
    joins = []
    for p, lists in children.items():
        buckets = defaultdict(list)
        for old_role, edges in sorted(lists.items()):
            buckets[2 + old_role // 2].extend(
                (old_role % 2, child, label) for child, label in edges
            )
        for carrier, arrivals in buckets.items():
            x = 16 * p + carrier
            for lane, child, label in arrivals:
                y = 16 * child
                joins.append((x, y, COLOURS[2 * label + lane]))
                x = y + 1

    want = None
    for trial in range(3):
        sequence = joins[:]
        Random(trial).shuffle(sequence)
        rows = original
        for x, y, S in sequence:
            rows = force(rows, x, y, S)
        assert want is None or rows == want
        want = rows
    assert triangulation(as_bipartite(want)).isSphere()
    markers = double_pairs(want)
    assert len(markers) == len(joins)
    split = want
    for (x, y), S in reversed(list(markers.items())):
        split = undo_seam(split, x, y, S)
    assert split == original

    # Recover which endpoint is the incoming root by orienting the tree
    # away from the top component. Integers here identify fixed cube sites.
    adjacency = defaultdict(list)
    for (x, y), S in markers.items():
        adjacency[x // 16].append((x, y, S))
        adjacency[y // 16].append((y, x, S))
    marked = {0}
    queue = [0]
    outward = defaultdict(dict)
    for p in queue:
        for x, y, S in adjacency[p]:
            q = y // 16
            if q in marked:
                continue
            marked.add(q)
            queue.append(q)
            assert y % 16 == 0
            outward[p][x % 16] = (q, S)
    recovered = defaultdict(lambda: defaultdict(list))
    for p, links in list(outward.items()):
        for s, (q, S) in links.items():
            if s == 1:
                continue
            while True:
                label, lane = divmod(COLOURS.index(S), 2)
                recovered[p][2 * (s - 2) + lane].append((q, label))
                if 1 not in outward[q]:
                    break
                q, S = outward[q][1]
    assert recovered == children
    print(
        "Six native signatures, all hub deletion pairs, eight restored joins, three assembly orders, and sibling-list decoding passed."
    )


if __name__ == "__main__":
    main()
