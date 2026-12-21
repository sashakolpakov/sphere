"""Signed two-occurrence selection and comparison on fixed links in A4 *_C3 S3.

python3 -B worklogs/verify_two_occurrence_folding.py
"""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random

stats = Counter()
rng = Random(6429)


def circuits(x, perm):
    """Read the signed crossing list by traversing X alternating with the bijection."""
    n = len(perm)
    mates = {i: n + j for i, j in enumerate(perm)}
    mates.update({v: k for k, v in mates.items()})
    seen = {}
    oriented = {}
    m = 0
    for start in x:
        if start in seen:
            continue
        a = start
        while a not in seen:
            i, j = a
            b = mates[i], j
            assert b not in seen
            seen[a] = seen[b] = m
            oriented[min(i, mates[i]), j] = (m, 1 if i < n else -1)
            a = x[b]
        assert a == start
        m += 1
    return [[oriented[i, j] for j in range(3)] for i in range(n)], m


def det(mat):
    if not mat:
        return 1
    return sum(
        (-1) ** i * a * det([r[:i] + r[i + 1 :] for r in mat[1:]])
        for i, a in enumerate(mat[0])
        if a
    )


def minor(rows, cols):
    return det([[sum(e for v, e in r if v == c) for c in cols] for r in rows])


def graph(rows, m):
    """Orient retained edges by leaf deletion and then along each remaining cycle."""
    left = set(range(len(rows)))
    orientation = {}
    cyclic = set()
    while left:
        cells = defaultdict(list)
        for i in left:
            for j, (x, _) in enumerate(rows[i]):
                cells[x].append((i, j))
        leaf = next((x for x in cells if len(cells[x]) == 1), None)
        if leaf is not None:
            i, j = cells[leaf][0]
            orientation[i] = j
            left.remove(i)
            continue
        if any(len(z) != 2 for z in cells.values()):
            return None
        start = min(cells)
        q = start
        while True:
            i, j = next((i, j) for i, j in cells[q] if i in left)
            orientation[i] = j
            cyclic.add(i)
            left.remove(i)
            q = rows[i][1 - j][0]
            if q == start:
                break
    assert len({rows[i][j][0] for i, j in orientation.items()}) == len(rows) <= m
    return orientation, cyclic


def count_tight(rows):
    tight = []
    for k in range(1, len(rows) + 1):
        for s in combinations(range(len(rows)), k):
            qs = {q for i in s for q, _ in rows[i]}
            assert len(qs) >= k
            if len(qs) == k and not any(t <= set(s) for t in tight):
                tight.append(set(s))
    return len(tight)


def forest_deficit(pairs, m):
    labels = list(range(m))
    excess = 0
    for (v, _), (w, _) in pairs:
        a, b = labels[v], labels[w]
        if a == b:
            excess += 1
        labels = [b if j == a else j for j in labels]
    return excess


def sign_test(classes, cyclic):
    adj = defaultdict(set)
    for key, pairs in classes.items():
        if key not in cyclic:
            continue
        for (x, y), (p, q) in combinations(pairs, 2):
            if x == p:
                assert y == q
                continue
            if y == q:
                return False
            for a, b in [((x, p), (y, q)), ((p, x), (q, y))]:
                adj[a].add(b)
                adj[b].add(a)
    checked = set()
    for t in adj:
        if t in checked:
            continue
        stack = [t]
        part = {t}
        for a in stack:
            for b in adj[a] - part:
                if b[::-1] in part:
                    return False
                stack.append(b)
                part.add(b)
        checked.update(part)
    return True


def fold(rows, mark, parts, m):
    """Least equivalence for omitted slots and the two directed inference rules."""
    labels = list(range(m))
    groups = defaultdict(list)
    for i, c in enumerate(parts):
        groups[c].append(i)
    cyclic = {parts[i] for i in mark}
    while True:
        new = labels.copy()
        for c, items in groups.items():
            for i, j in combinations(items, 2):
                a, b, d = [labels[q] for q in rows[i]]
                x, y, z = [labels[q] for q in rows[j]]
                pairs = [(a, x)]
                if b == y:
                    pairs.append((d, z))
                if c in cyclic and d == z:
                    pairs.append((b, y))
                for u, v in pairs:
                    s, t = new[u], new[v]
                    new = [min(s, t) if k in (s, t) else k for k in new]
        if new == labels:
            break
        labels = new
    maps = {
        c: [(labels[rows[i][1]], labels[rows[i][2]]) for i in items]
        for c, items in groups.items()
    }
    if not sign_test(maps, cyclic):
        stats["comparison failures"] += 1
        return parts
    refined = [(parts[i], labels[r[1]]) for i, r in enumerate(rows)]
    names = {x: i for i, x in enumerate(refined)}
    return [names[x] for x in refined]


def competitors(x, order, mark, parts):
    n = len(parts)

    # Renumber BOTH sites before changing mates. Their new slot numbers
    # must agree even if their old slot numbers did not.
    def slot(p):
        i, j = p
        return i, order[i % n].index(j)

    fixed = {slot(p): slot(q) for p, q in x.items()}
    for perm in permutations(range(n)):
        if any(parts[i] != parts[j] for i, j in enumerate(perm)):
            continue
        raw, m = circuits(fixed, perm)
        if m < n:
            continue
        chosen = [r[1:] for r in raw]
        tails = [r[0][0] for r in chosen]
        if len(set(tails)) < n:
            continue
        props = graph(chosen, m)
        if props is None or props[1] != mark:
            continue
        if any(minor(chosen, s) for s in combinations(range(m), n)):
            yield perm


def verify(x, n):
    raw, m = circuits(x, range(n))
    cols = next((s for s in combinations(range(m), n) if minor(raw, s)), None)
    if cols is None:
        return
    stats["full rank"] += 1
    deficit = n
    total = 0
    possible = []
    for omit in product(range(3), repeat=n):
        pairs = [
            [entry for j, entry in enumerate(r) if j != o] for r, o in zip(raw, omit)
        ]
        deficit = min(deficit, forest_deficit(pairs, m))
        v = minor(pairs, cols)
        total += v
        if v:
            arrows, mark = graph(pairs, m)
            possible.append((omit, arrows, mark))
            stats["selections"] += 1
    assert total == 2**n * minor(raw, cols)
    assert deficit == count_tight(raw)
    stats["minimal tight blocks"] += deficit
    for omit, arrows, mark in rng.sample(possible, min(3, len(possible))):
        order = []
        for i, j in enumerate(omit):
            u, v = sorted({0, 1, 2} - {j})
            order.append((j, v, u) if arrows[i] else (j, u, v))
        rows = [tuple(r[j][0] for j in o) for r, o in zip(raw, order)]
        parts = [(i in mark, rng.randrange(2)) for i in range(n)]
        rivals = list(competitors(x, order, mark, parts))
        assert tuple(range(n)) in rivals
        stats["other bijections"] += len(rivals) - 1
        for step in range(n):
            finer = fold(rows, mark, parts, m)
            for perm in rivals:
                assert all(finer[i] == finer[j] for i, j in enumerate(perm))
            if len(set(finer)) == len(set(parts)):
                break
            parts = finer
            stats["strict folds"] += 1
            stats["later folds"] += step > 0
        used = {q for r in rows for q in r[1:]}
        tail = {rows[i][1]: i for i in mark}
        ordered = []
        last = set()
        while tail:
            q = min(tail)
            while q in tail:
                ordered.append(q)
                i = tail.pop(q)
                q = rows[i][2]
            last.add(i)
        tags = [
            (i in mark, i in last, a if a in used else -1)
            for i, (a, _, _) in enumerate(rows)
        ]
        for i, j in combinations(mark, 2):
            if tags[i] == tags[j]:
                assert (ordered.index(rows[i][1]) < ordered.index(rows[j][1])) == (
                    ordered.index(rows[i][2]) < ordered.index(rows[j][2])
                )
        assert list(competitors(x, order, mark, tags)) == [tuple(range(n))]
        stats["one round"] += 1


def packet_links(n):
    """Use n-1 regular A4 packets, joined by a path of S3 packets."""
    u = {
        (h, i, j): (h, j, i)
        for h in range(n - 1)
        for i in range(4)
        for j in range(4)
        if i != j
    }

    def slots(h, i):
        p = [j for j in range(4) if j != i]
        if i % 2:
            p.reverse()
        return [(h, i, j) for j in p]

    v = {}
    for h in range(n - 2):
        for a, b in zip(slots(h, 1), reversed(slots(h + 1, 0))):
            v[a] = b
            v[b] = a
    sites = [(h, i) for h in range(n - 1) for i in range(4) if slots(h, i)[0] not in v]
    rng.shuffle(sites)
    index = {}
    for k, (h, i) in enumerate(sites):
        names = slots(h, i)
        if k >= n:
            names.reverse()
        shift = rng.randrange(3)
        for j, f in enumerate(names):
            index[f] = (k, (j + shift) % 3)
    x = {}
    for f, p in index.items():
        w = u[f]
        while w in v:
            w = u[v[w]]
        x[p] = index[w]
    assert all(x[x[q]] == q != x[q] for q in x)
    return x


if __name__ == "__main__":
    for n in range(2, 6):
        for _ in range(600):
            verify(packet_links(n), n)
    print(dict(stats))
    assert (
        stats["later folds"]
        and stats["other bijections"]
        and stats["minimal tight blocks"]
    )
