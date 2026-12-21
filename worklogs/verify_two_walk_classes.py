"""Replay identifications of two classes using two independent local walks."""

from collections import Counter, defaultdict, deque
from random import Random

from verify_quarter_returns import fixture, ranks


def decode(graph, pins, lists, find, rng):
    """Only see supplied turns, pins and walk programs. Paired port ordinals agree."""
    paired = {}
    seen = {}

    def install(a, b):
        assert a != b
        if a in paired:
            assert paired[a] == b
            return False
        assert b not in paired
        paired[a] = b
        paired[b] = a
        return True

    def trace(i, path):
        for k, j in path:
            if k == "edge":
                if (i, j) not in seen:
                    return None
                i = seen[i, j]
            else:
                i, t = graph[i, k]
                for _ in range(j):
                    if i not in paired:
                        return None
                    i, t = graph[paired[i], t]
        return i

    for a, b in pins:
        install(a, b)

    waiting = [(a, j, w) for (a, j), w in lists.items()] + [
        (a, None, w) for a, w in find.items()
    ]
    while True:
        rng.shuffle(waiting)
        changed = False
        next_wait = []
        for i, j, w in waiting:
            y = trace(i, w)
            if y is None:
                next_wait.append((i, j, w))
                continue
            changed = True
            if j is None:
                install(i, y)
            else:
                seen[i, j] = y
        waiting = next_wait
        for (i, j), y in seen.items():
            if i in paired and (paired[i], j) in seen:
                changed |= install(y, seen[paired[i], j])
        if not changed:
            assert not waiting
            return paired


def check(rows, field, rng, stats):
    n = max(abs(x) for w in rows for x in w)
    if ranks(rows, field) < n:
        return
    graph, degree, mate, name = fixture(rows, rng)
    occurrences = Counter()
    slots = []
    for w in rows:
        entry = []
        for v in w:
            entry.append((name[v], occurrences[abs(v)]))
            occurrences[abs(v)] += 1
        slots.append(entry)
    poles = list(range(2 * n))
    group = {x: frozenset([x]) for x in poles}
    active = set(poles)
    lists, find, pins = {}, {}, []
    adj = defaultdict(list)
    sizes = Counter()

    def opposite(c):
        return group[mate[min(c)]]

    def pair(c):
        return min(min(c), min(opposite(c)))

    def steps():
        edges = {}
        for i in active:
            for j in range(degree[i]):
                y, t = graph[i, j]
                h = 0
                while y not in active:
                    h += 1
                    y, t = graph[mate[y], t]
                assert h <= 2
                edges[i, j] = (y, h)
        return edges

    def walks(x):
        dist = {x: 0}
        ways = {x: ()}
        queue = deque([x])
        while queue:
            a = queue.popleft()
            for b, label in adj[a]:
                if dist.get(b, 3) > dist[a]:
                    dist[b] = dist[a]
                    ways[b] = ways[a] + (("edge", label),)
                    queue.appendleft(b)
            for i in range(degree[a]):
                b, h = edges[a, i]
                if dist.get(b, 3) > dist[a] + 1:
                    dist[b] = dist[a] + 1
                    ways[b] = ways[a] + ((i, h),)
                    queue.append(b)
        return ways

    def combine(x, y, port=None):
        ends = [(x, y), (mate[x], mate[y])]
        assert pair(group[x]) != pair(group[y])
        records = []
        for u, v in ends:
            for a, b in ((u, v), (v, u)):
                if port is not None:
                    i = port if a in (x, mate[x]) else back_port
                    z, h = edges[a, i]
                    assert z == b
                    path = ((i, h),)
                    key = ("port", i)
                else:
                    path = walks(a)[b]
                    key = ("list", sizes[a])
                    sizes[a] += 1
                    if any(k == "edge" for k, _ in path):
                        stats["read earlier edges"] += 1
                records.append((a, b, key, path))
        for a, b, key, path in records:
            assert (a, key) not in lists
            lists[a, key] = path
            adj[a].append((b, key))
        for a, b in ends:
            c = group[a] | group[b]
            for i in c:
                group[i] = c
        stats["binary" if port is not None else "two walks"] += 1

    def disclose(x, path=None):
        if path is None:
            pins.append((x, mate[x]))
            stats["explicit"] += 1
        else:
            find[x] = path
            stats["one walk"] += 1
        active.difference_update(group[x] | group[mate[x]])

    while active:
        edges = steps()
        leader = {pair(group[x]) for x in active}
        data = [[v for v in w if name[v] in active] for w in rows]
        reduced = [
            [
                (pair(group[name[v]]) + 1)
                * (1 if min(group[name[v]]) == pair(group[name[v]]) else -1)
                for v in w
            ]
            for w in data
        ]
        r = len(leader)
        assert ranks(reduced, field) == r

        live = [[(a, j) for a, j in w if a in active] for w in slots]
        binary = next(
            (
                w
                for w in live
                if len(w) == 2 and pair(group[w[0][0]]) != pair(group[w[1][0]])
            ),
            None,
        )
        if binary:
            (v, port), (y, back_port) = binary
            combine(mate[v], y, port)
            continue
        found = False
        for x in sorted(leader):
            one = walks(x)
            two = walks(mate[x])
            if mate[x] in one:
                disclose(x, one[mate[x]])
                found = True
                break
            y = next((i for i in one if pair(group[i]) != x and mate[i] in two), None)
            if y is not None:
                combine(x, y)
                found = True
                break
        if found:
            continue
        supports = {
            frozenset(abs(v) - 1 for v in w) for w in reduced if ranks([w], field)
        }
        assert all(len(w) == 3 for w in supports)
        assert all(len(b & c) <= 1 for b in supports for c in supports if b != c)
        assert r <= len(supports) <= r * (r - 1) // 6
        deg = Counter(v for w in supports for v in w)
        z = max(leader, key=deg.get)
        assert deg[z] * r >= 3 * len(supports)
        stats["linear"] += 1
        disclose(z)
    recovered = decode(graph, pins, lists, find, rng)
    assert all(recovered[x] == mate[x] for x in poles)
    stats["replays"] += 1


def main():
    rng = Random(464)
    stats = Counter()
    for p in (0, 2, 5):
        for n in range(4, 25):
            for _ in range(4):
                labels = list(range(1, n + 1)) * 3
                rng.shuffle(labels)
                data = [
                    [i * rng.choice((-1, 1)) for i in labels[k : k + 3]]
                    for k in range(0, len(labels), 3)
                ]
                check(data, p, rng, stats)

    # Two translations in the group of unitriangular matrices modulo four.
    def v(x, y, z):
        return 1 + x % 4 + 4 * (y % 4 + 4 * (z % 4))

    example = [
        [v(x, y, z), v(x + 1, y, z), v(x, y + 1, z + x)]
        for x in range(4)
        for y in range(4)
        for z in range(4)
    ]
    check(example, 2, rng, stats)
    assert all(
        stats[k]
        for k in (
            "binary",
            "two walks",
            "one walk",
            "read earlier edges",
            "linear",
            "explicit",
        )
    )
    print(dict(stats))


if __name__ == "__main__":
    main()
