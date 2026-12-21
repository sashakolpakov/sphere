"""Check partial flag records, transported columns, split links and recovery.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_split_vertex_angles.py
"""

from collections import Counter
from random import Random

from verify_flag_origami_realization import (
    decode_triangulation,
    flag_matchings,
    origami_tables,
    regina,
)
from verify_opposite_return_cuts import matrix, no_k4
from verify_residue_complements import cycles, inv
from verify_three_active_roles import ids


def components(vertices, links):
    parent = {i: i for i in vertices}

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, j in links:
        parent[root(i)] = root(j)
    return {i: root(i) for i in parent}


def count(parts):
    return len(set(parts.values()))


def rank(rows):
    pivots = {}
    for value in rows:
        while value:
            pivot = value.bit_length()
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return len(pivots)


def bits(row):
    return sum(1 << i for i, v in row.items() if v % 2)


def split(p, q, cuts, erased, base, transport):
    """Build the alternating circuits independently of the owner count."""
    n = len(p)
    a, b = inv(p), inv(q)
    skip = {(i, 3) for i in cuts} | {(p[i], 1) for i in cuts}
    affected = cuts | {p[i] for i in cuts}
    gone = {i for i in cuts if a[i] in cuts}
    assert len(gone) == erased
    assert len(skip) == 2 * len(cuts)

    def half(i, t):
        return 0 if i in affected else int(t >= 2)

    links = []
    nxt = {}
    for i in range(n):
        for t, j in enumerate((p[i], q[i], a[i], b[i])):
            if (i, t) in skip or t == 0 and i in cuts or t == 2 and a[i] in cuts:
                continue
            if t % 2:
                while (j, t) in skip:
                    j = (q if t == 1 else b)[j]
            u = (t + 1) % 4
            nxt[i, t] = j, u
            links.append(((t % 2, i, half(i, t)), (t % 2, j, half(j, u))))
    assert set(nxt) == set(nxt.values())
    unseen = set(nxt)
    cols = []
    while unseen:
        start = i, t = next(iter(unseen))
        col = 0
        while (i, t) in unseen:
            unseen.remove((i, t))
            col ^= 1 << (2 * i + half(i, t))
            i, t = nxt[i, t]
        assert (i, t) == start
        cols.append(col)
    # M(ker H) is contained in the projection adding the split coordinates.
    projected = []
    evens = ((1 << (2 * n)) - 1) // 3
    for col in cols:
        projected.append((col ^ (col >> 1)) & evens)
    r = rank(projected)
    assert rank(projected + transport) == r
    assert r <= base
    for i in set(range(n)) - affected:
        for side in (0, 1):
            links.append(((side, i, 0), (side, i, 1)))
        cols.append(3 << (2 * i))
    assert rank(cols) == r + n - len(affected)
    deg = Counter(u for link in links for u in link)
    assert set(deg) == {
        (side, i, t)
        for i in range(n)
        if i not in gone
        for side in (0, 1)
        for t in range(1 if i in affected else 2)
    }
    assert all(d == (2 if i in affected else 3) for (_, i, _), d in deg.items())
    no_k4(links)


def local_word(i, target, p1, known, back):
    paths = {i: ()}
    todo = [i]
    for u in todo:
        if u == target:
            assert len(paths[u]) <= 11
            return paths[u]
        for letter, v in ((0, p1[u]), (1, known.get(u)), (-1, back.get(u))):
            if v is not None and v not in paths:
                paths[v] = paths[u] + (letter,)
                todo.append(v)
    return None


def decode(words, p1, p2, initial):
    remaining = dict(words)
    steps = initial.copy()
    back = {j: i for i, j in steps.items()}
    tables = {0: p1, 1: steps, -1: back, 2: p2}
    # Scan sources in decreasing order. The encoder scanned in increasing order.
    while remaining:
        before = len(remaining)
        for i in sorted(remaining, reverse=True):
            j = i
            try:
                for letter in remaining[i]:
                    j = tables[letter][j]
            except KeyError:
                continue
            assert j not in back
            steps[i] = j
            back[j] = i
            del remaining[i]
        assert len(remaining) < before
    return steps


def recovery(p0, p1, p2, keep, stats):
    initial = {i: p0[i] for i in keep}
    known = initial.copy()
    back = {j: i for i, j in known.items()}
    words = {}
    while True:
        before = len(known)
        for i, j in enumerate(p0):
            if i in known:
                continue
            if known.get(p2[j]) == p2[i]:
                word = (2, -1, 2)
                stats["face"] += 1
            else:
                word = local_word(i, j, p1, known, back)
                if word is None:
                    continue
                stats["packet"] += 1
                stats["uses P1"] += int(0 in word)
            assert j not in back
            known[i], back[j] = j, i
            words[i] = word
        if len(known) == before:
            break
    recovered = decode(words, p1, p2, initial)
    assert recovered == known
    if len(known) == len(p0):
        assert tuple(recovered[i] for i in range(len(p0))) == p0
        stats["complete"] += 1
        return True
    stats["partial"] += 1
    return False


def patterns(p0, p1, p2, rng):
    sides = cycles(p0)
    side = {i: min(row) for row in sides for i in row}
    yield set()
    yield {i for row in sides for i in row[:2]}
    yield {i for row in sides if min(row) < side[p2[row[0]]] for i in row[:2]}
    # Retain a spanning tree of the six edge occurrences inside each packet.
    tree = set()
    links = list(enumerate(p1))
    for i, j in enumerate(p0):
        parts = components(range(len(p0)), links)
        if parts[i] != parts[j]:
            links.append((i, j))
            tree.add(i)
    yield tree
    for _ in range(8):
        yield {i for row in sides for i in rng.sample(row, rng.randrange(3))}


def check(tri, rng, stats):
    tables = flag_matchings(tri)
    p0, p1, p2 = tables
    p, q = origami_tables(tables)
    n = tri.size()
    v = tri.countVertices()
    labels, h, m = matrix(p, q)
    nf = len(set(labels.values()))
    assert nf == 12 * n + 2 * v
    assert len(set(ids(p1, p2))) == n + v
    ends = {i: labels[3 * i + 1] for i in range(len(p0))}
    assert len(set(ends.values())) == 2 * (n + v)
    p0_inverse = inv(p0)
    assert all(p2[p0[p2[i]]] == p0_inverse[i] for i in range(len(p0)))
    q_inverse = inv(q)
    rows = list(map(bits, m))
    beta = 8 * n + 1
    assert rank(rows) == beta
    for mode, keep in enumerate(patterns(p0, p1, p2, rng)):
        cuts = {3 * i for i in range(len(p0)) if i not in keep}
        erased = empty = 0
        for row in cycles(p0):
            r = len(keep.intersection(row))
            assert r <= 2
            erased += (3, 1, 0)[r]
            empty += int(r == 0)
        # Each P0 arrow joins ab to ca at a. Use P1 to read the a end of ca.
        germs = set(ends.values())
        angles = [(ends[i], ends[p1[p0[i]]]) for i in keep]
        parts = components(germs, angles)
        joins = [(ends[i], ends[p1[i]]) for i in ends]
        c = count(components(germs, angles + joins))
        charge = n + v - count(parts) + c
        owner_links = (
            list(enumerate(p1)) + list(enumerate(p2)) + [(i, p0[i]) for i in keep]
        )
        assert c == count(components(range(len(p0)), owner_links))
        bp = len(p) - erased - len(cycles(p)) - len(cycles(q)) + empty + c
        assert bp == beta - (len(cuts) - 4 * n) + c - 1

        cutrows = [bits(h[i]) for i in cuts]
        rh = rank(cutrows)
        assert len(cuts) - rh == count(parts) - v
        both = rank(rows + cutrows)
        assert both - beta == 3 * n - 1
        assert bp - both + rh == charge
        # One coordinate vector per component of the equality graph on K cycles.
        parts_h = components(
            range(nf), [(labels[i], labels[q_inverse[i]]) for i in cuts]
        )
        assert count(parts_h) == nf - rh
        projected = dict.fromkeys(parts_h.values(), 0)
        for i, row in enumerate(m):
            for label, value in row.items():
                if value % 2:
                    projected[parts_h[label]] ^= 1 << (2 * i)
        transport = list(projected.values())
        assert rank(transport) == both - rh
        split(p, q, cuts, erased, bp, transport)
        full = recovery(p0, p1, p2, keep, stats)
        if mode == 0:
            assert charge == 0 and c == n + v and not full
        if mode in (1, 2, 3):
            assert full
        stats["disconnected"] += int(c > 1)
        stats["records"] += 1
    assert decode_triangulation(tables).isoSig() == tri.isoSig()


def main():
    rng = Random(59081)
    stats = Counter()
    for tri in (
        regina.Example3.threeSphere(),
        regina.Example3.sphere(),
        regina.Example3.simplicialSphere(),
    ):
        check(tri, rng, stats)
    assert all(
        stats[k] for k in ("uses P1", "face", "complete", "partial", "disconnected")
    )
    print(dict(stats))


if __name__ == "__main__":
    main()
