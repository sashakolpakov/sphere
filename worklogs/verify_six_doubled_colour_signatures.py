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


def cut_shores(rows, holes, root):
    """Root sides of all two-edge cuts of a connected bridgeless puncture."""
    live = set(range(len(rows[0]))) - set(holes)
    edges = [
        (c, i)
        for c, p in enumerate(rows)
        for i, j in enumerate(p)
        if i in live and j in live and i < j
    ]
    near = []

    def collect_bridges(blocked):
        discovery = {}
        traversal = []

        def visit(v, parent):
            stamp = len(traversal)
            traversal.append(v)
            discovery[v] = stamp
            low = stamp
            for c, p in enumerate(rows):
                w = p[v]
                edge = (c, min(w, v))
                if w not in live or edge == parent or edge == blocked:
                    continue
                if w in discovery:
                    low = min(low, discovery[w])
                else:
                    first = len(traversal)
                    back = visit(w, edge)
                    if back > stamp and blocked < edge:
                        near.append(live - set(traversal[first:]))
                    low = min(back, low)
            return low

        visit(root, None)
        assert len(traversal) == len(live)

    for edge in edges:
        collect_bridges(edge)
    return near


def allowed(rows, z):
    neighbours = [p[z] for p in rows]
    root = next(i for i in range(len(rows[0])) if i != z)
    excluded = set()
    for side in cut_shores(rows, {z}, root):
        pair = tuple(i for i, w in enumerate(neighbours) if w in side)
        assert len(pair) == 2
        excluded.update((pair, tuple(i for i in range(4) if i not in pair)))
    assert len(excluded) in (0, 2)
    return sorted(set(COLOURS) - excluded)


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
    good = [z for z in live if len(allowed(bad, z)) == 6]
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


def partition_checks():
    bad = nonrobust_example()
    n = len(bad[0])
    original = set(range(n))
    valid = allowed(bad, 0)
    assert len(valid) == 4
    detected = 0
    for sig in COLOURS:
        joined = force(union(bad, bad), 0, n, sig)
        sides = cut_shores(joined, {0, n}, 1)
        root_class = set.intersection(*sides)
        if sig in valid:
            assert root_class == original - {0}
        else:
            detected += root_class != (original - {0})
    assert detected
    checks = 0
    for port in [p[0] for p in bad]:
        for sig in COLOURS:
            joined = force(union(bad, cube()), port, n, sig)
            assert set(valid) <= set(allowed(joined, 0))
            checks += 1
    print(
        "two nonrobust endpoints; valid parent signatures",
        len(valid),
        "prior adjacent-seam invariance checks",
        checks,
    )


def head_codes():
    rng = Random(932)
    checked = 0
    for d in (8, 10, 12, 14, 16, 18, 20, 30, 70):

        def inventory(i, size=d):
            bad = COLOURS[i % 3]
            omitted = (bad, tuple(x for x in range(4) if x not in bad))
            return (
                COLOURS if size < 16 else tuple(c for c in COLOURS if c not in omitted)
            )

        heads = [(v, s) for v in range(3, d) for s in inventory(v)]
        source = [(j, k) for j in range(d + 1) for k in range(3)]
        assert len(heads) >= len(source)
        assign = dict(zip(source, heads))
        reverse = {v: k for k, v in assign.items()}
        sibling = [(v, s) for v in (1, 2) for s in inventory(v)]
        assert len(sibling) >= 8
        for _ in range(100):
            lists = [
                [rng.randrange(3) for _ in range(rng.randrange(5))]
                for j in range(d + 1)
            ]
            bins = defaultdict(list)
            for index, word in enumerate(lists):
                if word:
                    carrier, first = assign[index, word[0]]
                    bins[carrier].append((first, word))
            streams = {}
            for t, entries in bins.items():
                wire = []
                remaining = []
                for s, word in sorted(entries):
                    if wire:
                        wire.append(sibling[3 + remaining.index(s)])
                    else:
                        wire.append((t, s))
                    remaining = [u for u in inventory(t) if u > s and (t, u) in reverse]
                    assert len(remaining) <= 5
                    wire.extend(sibling[k] for k in word[1:])
                streams[t] = wire
            decoded = [[] for _ in lists]
            for t, wire in streams.items():
                s = wire[0][1]
                j, first = reverse[t, s]
                decoded[j].append(first)
                for signal in wire[1:]:
                    k = sibling.index(signal)
                    if k < 3:
                        decoded[j].append(k)
                    else:
                        remaining = [
                            u for u in inventory(t) if u > s and (t, u) in reverse
                        ]
                        s = remaining[k - 3]
                        j, first = reverse[t, s]
                        decoded[j].append(first)
            assert decoded == lists
            checked += 1
    print(
        "recovered arbitrary lists with constrained first and sibling signatures",
        checked,
    )


def main():
    one_sided_checks()
    partition_checks()
    head_codes()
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
