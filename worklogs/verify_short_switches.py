"""Check the short-switch proof and decode the record without the stage list."""

from collections import Counter, deque
from fractions import Fraction
from itertools import pairwise, permutations, product


def mul(*args):
    p = args[-1]
    for left in args[-2::-1]:
        p = tuple(left[x] for x in p)
    return p


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def rigid(v, z):
    rows = {}
    for i in range(len(v)):
        a = (1 << i) ^ (1 << v[i]) ^ (1 << z[i])
        while a and a.bit_length() in rows:
            a ^= rows[a.bit_length()]
        if not a:
            return False
        rows[a.bit_length()] = a
    return True


def neighbors(d, z):
    graph = [set() for _ in d]
    for x in range(len(d)):
        triple = {x, d[x], z[x]}
        for v in triple:
            graph[v].update(triple - {v})
    assert max(map(len, graph)) <= 6
    return [sorted(s) for s in graph]


def paths(graph, b):
    short = {}
    for root in range(len(graph)):
        short[root, root] = ()
        queue = deque([root])
        while queue:
            v = queue.popleft()
            if len(short[root, v]) == b - 1:
                continue
            for i, u in enumerate(graph[v]):
                if (root, u) not in short:
                    short[root, u] = short[root, v] + (i,)
                    queue.append(u)
    return short


def shifts(d, z, b):
    words = {(): tuple(range(len(d)))}
    for _ in range((b - 1).bit_length()):
        for w, p in list(words.items()):
            words[w + (0,)] = mul(z, p)
            words[w + (1,)] = mul(z, inv(d), p)
    assert len(words) < 4 * b
    return words


def partitions(n, steps):
    parts = [frozenset([i]) for i in range(n)]
    history = [parts[:]]
    for p in steps:
        for i, j in enumerate(p):
            if j not in parts[i]:
                comp = parts[i] | parts[j]
                for v in comp:
                    parts[v] = comp
        history.append(parts[:])
    return history


def encode_partition(parts, b, short):
    table = []
    for orbit_list in zip(*parts):
        table.append(max((a for a in orbit_list if len(a) <= b), key=len))
    records = [None] * len(table)
    for orbit in set(table):
        visited = {min(orbit)}
        while visited != orbit:
            i, j = next(
                (i, j) for i in orbit - visited for j in visited if (i, j) in short
            )
            records[i] = short[i, j]
            visited.add(i)
        assert all(table[v] == orbit for v in orbit)
    return table, records


def decode(d, z, b, record):
    graph = neighbors(d, z)
    words = shifts(d, z, b)

    def walk(x, code):
        assert len(code) < b
        for number in code:
            x = graph[x][number]
        return x

    trees, counts, links = record
    tables = []
    for tree in trees:
        parent = tuple(walk(i, path or ()) for i, path in enumerate(tree))
        tables.append(partitions(len(d), [parent])[-1])
    assert all(2 <= count <= 8 * b + 2 for count in counts)
    assert sum(counts) <= 18 * len(d)
    routes = {}
    for (x, serial), (first, middle, last, arrival) in links.items():
        y = walk(x, first)
        if middle is not None:
            word, side, index = middle
            orbit = tables[side][words[word][y]]
            assert len(orbit) <= b
            y = inv(words[word])[sorted(orbit)[index]]
        y = walk(y, last)
        assert 0 < arrival < counts[y]
        routes[x, serial] = y, arrival
    result = []
    for x in range(len(d)):
        v = (x, 0)
        while v[1] < counts[v[0]] - 1:
            v = routes.pop(v)
        result.append(v[0])
    assert not routes
    return tuple(result)


def check(d, z, b, steps, stats, rank=True):
    # A trajectory interval [l,h] here includes position times l,..,h,
    # and steps l,..,h-1. Step i joins positions i and i+1.
    n, s = len(d), len(steps)
    left = inv(d)
    y = mul(d, d, inv(z), left)
    alpha = [mul(left, p, d) for p in steps]
    graph = neighbors(d, z)
    short = paths(graph, b)
    for i, p in enumerate(steps):
        assert sum(x != j for j, x in enumerate(p)) <= b
        v = mul(d, p)
        assert mul(v, v) == mul(y, v, z)
        assert mul(inv(z), p, z) == mul(alpha[i], p)
        if rank:
            assert rigid(v, z)
        for x, u in enumerate(p):
            assert (x, u) in short
        for j in range(i):
            assert mul(steps[j], alpha[i]) == mul(alpha[i], steps[j])
            v = mul(d, steps[j], p)
            assert mul(v, v) == mul(y, v, z)
    prefix = partitions(n, steps)
    suffix = partitions(n, steps[::-1])[::-1]
    tables, trees = zip(*(encode_partition(p, b, short) for p in (prefix, suffix)))
    marks = set()
    for i in range(s):
        for v in range(n):
            if len(prefix[i][v]) <= b < len(prefix[i + 1][v]):
                marks.add((i, 0, v))
            if len(suffix[i + 1][v]) <= b < len(suffix[i][v]):
                marks.add((i, 1, v))
    assert len(marks) == len({(kind, v) for _, kind, v in marks}) <= 2 * n
    stats["marks"] += len(marks)
    words = shifts(d, z, b)
    k = (b - 1).bit_length()
    wires = []
    for root in range(n):
        wire = [root]
        for p in steps:
            wire.append(p.index(wire[-1]))
        wires.append(wire)
    assert all(sorted(col) == list(range(n)) for col in zip(*wires))
    charge = Counter()
    used = set()
    assignments = {}
    eligible = Counter()
    segments = []

    def valid(u, lo, hi):
        return all(steps[i][u[i + 1]] == u[i] for i in range(lo, hi))

    for x in wires:
        shifted = {w: tuple(p[j] for j in x) for w, p in words.items()}
        good = {}
        hits = set()
        for i, kind, v in marks:
            if any(u[i + kind] == v for u in shifted.values()):
                hits.add((i, kind))
                eligible[x[i + kind]] += 1
        bad = []
        for lo in range(s):
            for hi in range(lo + 1, s + 1):
                if len(set(x[lo : hi + 1])) == 1:
                    good[lo, hi] = None
                    continue
                for w, u in shifted.items():
                    if not valid(u, lo, hi):
                        continue
                    for side, table in enumerate(tables):
                        part = table[u[lo]]
                        if set(u[lo : hi + 1]) <= part:
                            good[lo, hi] = (w, side, sorted(part).index(u[hi]))
                if (lo, hi) not in good:
                    sublist = sorted(h for h in hits if lo <= h[0] < hi)
                    assert sublist
                    bad.append((sublist[-1], lo, hi, sublist))

        # Greedy piercing and verification of disjoint witnesses.
        chosen, covered = set(), set()
        cuts = {0, s}
        for last, lo, hi, sublist in sorted(bad):
            if chosen.intersection(sublist):
                continue
            assert not covered.intersection(sublist)
            covered.update(sublist)
            chosen.add(last)
            cuts.add(sum(last))
            stats["witnesses"] += 1
            assignments[x[0], lo, hi] = sublist
        assert all(set(sublist) & chosen for _, _, _, sublist in bad)
        stats["bad"] += len(bad)

        # Check both children even on good intervals whenever neither rule hits.
        for lo in range(s):
            for hi in range(lo + 1, s + 1):
                if len(set(x[lo : hi + 1])) == 1:
                    continue
                witness = (x[0], lo, hi) in assignments
                stopped = Fraction()
                seen = set()
                todo = [()]
                for w in todo:
                    u = shifted[w]
                    h = len(w)
                    assert valid(u, lo, hi)
                    for j in range(lo, hi):
                        if u[j] != u[j + 1]:
                            assert (h, j, u[j]) not in seen
                            seen.add((h, j, u[j]))
                    p_hit = any(alpha[i][u[i]] != u[i] for i in range(lo, hi))
                    q_hit = any(
                        steps[i][left[u[i + 1]]] != left[u[i + 1]]
                        for i in range(lo, hi)
                    )
                    if not (p_hit or q_hit):
                        stats["branch"] += 1
                        children = [tuple(g[v] for v in u) for g in (z, mul(z, left))]
                        assert all(valid(child, lo, hi) for child in children)
                        for j in range(lo, hi):
                            if u[j] != u[j + 1]:
                                assert children[0][j] != children[1][j]
                        if h < k:
                            todo.extend([w + (0,), w + (1,)])
                        continue

                    # The weight argument is needed on witnesses only, but run
                    # the stopping test on every bad interval.
                    if (lo, hi) in good:
                        continue
                    kind = int(not p_hit or (q_hit and s % 2 == 1))
                    mark = next(
                        (i, kind, u[i + kind])
                        for i in range(lo, hi)
                        if (i, kind, u[i + kind]) in marks
                    )
                    i, _, v = mark
                    weight = Fraction(1, 2**h)
                    stopped += weight
                    if witness:
                        assert (i, kind) in assignments[x[0], lo, hi]
                        t = i + kind
                        prev = [j for j in range(lo, t) if u[j] != u[j + 1]]
                        after = [j for j in range(t, hi) if u[j] != u[j + 1]]
                        j = prev[-1] if prev else after[0]
                        position = u[j]
                        assert (mark, h, bool(prev)) not in used
                        used.add((mark, h, bool(prev)))
                        charge[mark] += weight
                        for letter in reversed(w):
                            mid = z.index(position)
                            assert (alpha[j][mid] != mid) == bool(letter)
                            position = d[mid] if letter else mid
                        assert position == x[j]
                        stats["charge" + str(kind)] += 1
                if (lo, hi) not in good:
                    assert Fraction(1, 2) <= stopped <= 1
        ordered = sorted(cuts)
        for lo, hi in pairwise(ordered):
            first = short[x[lo], x[lo + 1]]
            last = short[x[hi - 1], x[hi]] if hi > lo + 1 else ()
            middle = good[lo + 1, hi - 1] if hi > lo + 2 else None
            segments.append((x[lo], lo, first, middle, last, x[hi], hi))

    assert all(size < 8 * b for size in eligible.values())
    assert all(q < 4 for q in charge.values())
    assert len(assignments) <= 16 * n
    serial = []
    for site in range(n):
        ticks = sorted({i for x, i, *_ in segments if x == site} | {s})
        serial.append({t: i for i, t in enumerate(ticks)})
    counts = list(map(len, serial))
    links = {
        (x, serial[x][lo]): (a, mid, c, serial[u][hi])
        for x, lo, a, mid, c, u, hi in segments
    }
    assert decode(d, z, b, (trees, counts, links)) == inv(mul(*steps))
    stats["inputs"] += 1
    stats["segments"] += len(segments)


def together(*parts):
    out = []
    for p in parts:
        j = len(out)
        out.extend(x + j for x in p)
    return tuple(out)


def main():
    stats = Counter()
    # Explicit binary-rigid examples, including a simultaneous switch on
    # distant components and a switch for which both translated children occur.
    six = tuple(range(6))
    eight = tuple(range(8))
    z0 = (3, 5, 4, 1, 0, 2)
    r = (1, 2, 0, 4, 5, 3)
    d1 = (1, 5, 7, 0, 2, 6, 4, 3)
    v1 = (1, 2, 4, 7, 3, 6, 0, 5)
    z1 = (2, 1, 0, 3, 5, 4, 6, 7)
    p1 = mul(inv(d1), v1)
    d = together(six, six, d1)
    z = together(z0, z0, z1)
    a = together(r, six, eight)
    b = together(six, r, eight)
    c = together(six, six, p1)
    for i in range(5):
        check(d, z, 6, [a, b, a, b][:i] + [c] + [a, b, a, b][i:], stats)
    for order in permutations((a, b, c, mul(a, b))):
        check(d, z, 12, order, stats)
    assert stats["branch"]
    print("Binary-rigid tests:", dict(stats))

    # Additional examples of the combinatorial lemma. They have the numerical
    # relations and the short-step property but need not be binary-rigid.
    # The generated prefix and suffix cross the small-orbit threshold.
    stats = Counter()
    p = (1, 2, 0, 3)
    r = (3, 0, 2, 1)
    d = (1, 0, 3, 2)
    z = (3, 2, 0, 1)
    unit = tuple(range(4))
    for i, j, k in product(range(3), repeat=3):
        word = [unit] * i + [p] + [unit] * j + [r] + [unit] * k
        check(d, z, 3, word, stats, rank=False)
    for order in permutations((0, 1, 2, 3)):
        if order.index(0) > order.index(1) or order.index(2) > order.index(3):
            continue
        moves = (
            together(p, unit),
            together(r, unit),
            together(unit, p),
            together(unit, r),
        )
        check(
            together(d, d),
            together(z, z),
            3,
            [moves[i] for i in order],
            stats,
            rank=False,
        )
    assert stats["witnesses"] and stats["charge0"] and stats["charge1"]
    print("Additional short-step tests:", dict(stats))


if __name__ == "__main__":
    main()
