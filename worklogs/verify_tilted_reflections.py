"""Check the doubled graph, the tilted zigzag elimination, and the two arrays."""

from collections import defaultdict, deque
from itertools import pairwise, product
from math import gcd


def component(root, maps):
    seen = {root}
    todo = [root]
    while todo:
        x = todo.pop()
        for perm in maps:
            y = perm[x]
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def check_plane(t, u, vertices, edges):
    """Here t rotates edge occurrences, u pairs turns at one shore."""
    size = len(t)
    assert sorted(t) == sorted(u) == list(range(size))
    assert all(u[x] != x and u[u[x]] == x for x in range(size))
    assert all(vertices[x] == vertices[u[x]] == vertices[t[x]] for x in range(size))
    unseen = set(range(size))
    orbits = 0
    while unseen:
        unseen -= component(next(iter(unseen)), (t, u))
        orbits += 1
    assert orbits == len(set(vertices))
    faces = 0
    used = set()
    for x in range(size):
        if x not in used:
            faces += 1
            while x not in used:
                used.add(x)
                x = t[u[x]]
    assert edges + faces == 2 * orbits + size // 2


def check_walks(orders, phases):
    """Left and right slots use the same order after reversing the right shore."""
    darts = {(i, j) for i, row in orders.items() for j in row}
    assert all((j, i) in darts for i, j in darts)
    diagonals = {(i, None) for i in orders}
    slots = defaultdict(list)
    words = []
    hub = {}
    # Code each occurrence at a hub by the incident dart of that star.
    for i, j in sorted(darts):
        if i < j:
            a = len(words)
            words.append([(i, j), (j, None), (j, i), (i, None)])
            hub[i, j] = a, 3
            hub[j, i] = a, 1
        elif i == j:
            hub[i, i] = len(words), 1
            words.append([(i, i), (i, None)])
    num_base = len(words)
    # The phase-one turns come first at each leaf at X.
    for squares in reversed(phases):
        active = set()
        for i, j, ii, jj in squares:
            word = [(i, j), (ii, j), (ii, jj), (i, jj)]
            assert i != ii and j != jj and set(word) <= darts
            assert active.isdisjoint(word)
            active.update(word)
            words.append(word)

    left, right, p, q, start = [], [], [], [], []
    for row, word in enumerate(words):
        base = len(left)
        start.append(base)
        for k, (i, j) in enumerate(word):
            t = base + k
            left.append(i)
            right.append(i if j is None else j)
            slots[i, j].append(t)
            p.append(base + (k + (1 if k % 2 else -1)) % len(word))
            q.append(t + (-1 if k % 2 else 1))
    assert (
        start[num_base] == 2 * len(darts)
        if num_base < len(words)
        else len(left) == 2 * len(darts)
    )
    for i, row in orders.items():
        seq = [start[hub[i, j][0]] + hub[i, j][1] for j in row]
        assert set(seq) == set(slots[i, None])
        slots[i, None] = seq
    assert set(slots) == darts | diagonals
    t = [None] * len(left)
    for seq in slots.values():
        for x, y in zip(seq, seq[1:] + seq[:1], strict=True):
            assert t[x] is None
            t[x] = y
    check_plane(t, p, left, len(slots))
    check_plane(t, q, right, len(slots))
    assert len(component(0, (t, p, q))) == len(t)
    return len(t)


def matching(n, p):
    return [(x, (p - x) % n) for x in range(n) if x < (p - x) % n]


def rectangle(rows, cols, p, r, s):
    return [
        (rows[i], cols[j], rows[ii], cols[jj])
        for (i, ii), (j, jj) in product(
            matching(len(rows), p + r), matching(len(cols), p + s)
        )
    ]


def tilt(n):
    names = list(range(n))
    phases = [rectangle(names, names, p, 2, 0) for p in range(2)]
    assert check_walks(dict.fromkeys(names, names), phases) == 2 * (
        n * n + (n - 1) ** 2
    )
    v = [((1 if i % 2 else -1) * ((i + 1) // 2)) % n for i in names]
    w = [v.index((x + 1) % n) for x in v]
    rows = {
        (frozenset((i, ii)), frozenset((j, jj)))
        for phase in phases
        for i, j, ii, jj in phase
    }
    known = [[abs(i - j) <= 1 for j in names] for i in names]

    def apply(i, x, y):
        # Before transposition, w indices are row numbers and i is a column number.
        assert (frozenset((v[x], v[y])), frozenset((v[i], v[i + 1]))) in rows
        new = [(a, b) for a, b in product((i, i + 1), (x, y)) if not known[a][b]]
        # A single surviving occurrence can be read in either direction.
        assert len(new) <= 1, (n, i, x, y, new)
        for a, b in new:
            known[a][b] = known[b][a] = True

    for a in range(2, n, 2):
        b = min(a + 1, n - 1)
        near = {j % 2: x + y - b for j, (x, y) in enumerate(pairwise(w)) if b in (x, y)}
        assert len(near) == 2 and max(near.values()) < a
        if b == a:
            for i in range(a - 2, -1, -1):
                apply(i, b, near[i % 2])
            break
        if a > 2:
            apply(a - 1, a - 4, a - 1)
        apply(a, near[0], b)
        seed = near[0]
        for i in range(seed, a - 1):
            apply(i, b, near[i % 2])
        for i in range(seed - 1, -1, -1):
            apply(i, b, near[i % 2])
        assert all(known[b][: b + 1])
        segment = w[:b]
        assert set(segment) == set(range(b + 1)) - {a}
        for j in range(segment.index(b), len(segment) - 1):
            apply(a - j % 2, segment[j], segment[j + 1])
        for j in range(segment.index(b) - 1, -1, -1):
            apply(a - j % 2, segment[j], segment[j + 1])
        assert all(known[a][: b + 1])
    assert all(map(all, known))


def arrays(h, k, s):
    rows, cols = list(range(h)), list(range(h, h + k))
    phases = []
    adj = defaultdict(lambda: defaultdict(list))
    if isinstance(s, int):
        s = [s] * h
        eta = [1] * h
    else:
        eta = [pow(t, -1, k) for t in s]
    assert len({t * r % k for t, r in zip(s, eta, strict=True)}) == 1
    centre = {0: 0}
    path = [((1 if i % 2 else -1) * ((i + 1) // 2)) % h for i in rows]
    for i, ii in pairwise(path):
        p = (i + ii) % h
        centre[ii] = (centre[i] + p * (eta[i] - eta[ii])) % k
    for p in range(2):
        positive = []
        negative = []
        for i, ii in matching(h, p):
            for q in (0, 1):
                phase = (centre[i] + (p + q * s[i]) * eta[i]) % k
                assert phase == (centre[ii] + (p + q * s[ii]) * eta[ii]) % k
                for j, jj in matching(k, phase):
                    if q:
                        negative.append((cols[j], i, cols[jj], ii))
                    else:
                        positive.append((i, cols[j], ii, cols[jj]))
        phases.append(positive + negative)
        for i, j, ii, jj in positive + negative:
            if i >= h:
                i, j, ii, jj = j, i, jj, ii
            adj[i, ii][j].append(jj)
            adj[i, ii][jj].append(j)
    orders = {
        i: [cols[(eta[i] * j) % k] for j in range(k)] for i in rows
    } | dict.fromkeys(cols, rows)
    assert check_walks(orders, phases) == 4 * h * k + 4 * (h - 1) * (k - 1)

    def connected(graph, start, total):
        queue = deque([start])
        visited = {start}
        while queue:
            x = queue.popleft()
            for y in graph[x]:
                if y not in visited:
                    visited.add(y)
                    queue.append(y)
        return len(visited) == total

    tree = defaultdict(list)
    for (i, ii), graph in adj.items():
        assert connected(graph, h, k) == (gcd(s[i], k) == 1)
        tree[i].append(ii)
        tree[ii].append(i)
    assert connected(tree, 0, h)


if __name__ == "__main__":
    for n in range(3, 66, 2):
        tilt(n)
    print("All odd tilts from 3 to 65 passed.")
    count = 0
    for h in (1, 3, 5, 9, 13):
        for k in (3, 5, 9, 11, 15):
            for s in range(1, k):
                if gcd(s, k) == 1:
                    arrays(h, k, s)
                    count += 1
    print(count, "two-array tests passed.")

    for h, k in product((3, 5, 7, 11), (5, 9, 15, 21)):
        units = [s for s in range(k) if gcd(s, k) == 1]
        for t in range(k):
            arrays(h, k, [units[(t + i) % len(units)] - k * i for i in range(h)])
            if gcd(t, k) > 1:
                arrays(h, k, t)
    print("Variable row powers and nonunit obstructions passed.")
