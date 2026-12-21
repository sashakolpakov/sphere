"""Check trigger costs and recover v without transmitting face identities or times."""

from collections import defaultdict
from random import Random

from verify_hexagon_strips import diagram, flags


def action(length):
    u, v = flags(*diagram(length))
    index = {x: i for i, x in enumerate(u)}
    return tuple(index[u[x]] for x in u), tuple(index[v[x]] for x in u)


def a(x):
    return x - x % 3 + (x + 1) % 3


def rings(u, v):
    used = set()
    for x in range(len(u)):
        if x in used:
            continue
        start = x
        row = []
        while x not in used:
            row.append(x)
            used.update((x, u[x]))
            x = u[v[x]]
        assert x == start
        yield row


def connect(parent, i, j):
    def root(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    x, y = root(i), root(j)
    parent[x] = y
    return x != y


def recover(u, lengths, seeds):
    n = len(u) // 12
    parent = list(range(n + len(lengths)))
    assert sum(connect(parent, n + e, x // 12) for (e, i), x in seeds.items()) == (
        len(parent) - 1
    )
    known = dict(seeds)
    mates = {}
    while True:
        before = len(known) + len(mates)
        for e, length in enumerate(lengths):
            for i in range(length):
                j = (i + 1) % length
                if (e, i) in known and (e, j) in known:
                    x, y = known[e, i], u[known[e, j]]
                    for _ in range(3):
                        assert mates.setdefault(x, y) == y
                        assert mates.setdefault(y, x) == x
                        x, y = a(x), a(a(y))
                if (x := known.get((e, i))) in mates:
                    known[e, j] = u[mates[x]]
                if (y := known.get((e, j))) is not None and u[y] in mates:
                    known[e, i] = mates[u[y]]
        if before == len(known) + len(mates):
            return known, mates


def check(u, v, rng, nominal):
    assert all(v[a(v[a(i)])] == i and i // 3 != v[i] // 3 for i in range(len(v)))
    lists = list(rings(u, v))
    occurrences = defaultdict(list)
    for e, row in enumerate(lists):
        for i, x in enumerate(row):
            occurrences[min(x, v[x]) // 3].append((e, i))
    assert all(len(o) == 3 for o in occurrences.values())
    order = list(occurrences)
    rng.shuffle(order)
    time = {p: t for t, f in enumerate(order) for p in occurrences[f]}
    latest, maxima = set(), defaultdict(list)
    for e, row in enumerate(lists):
        h = [time[e, i] for i in range(len(row))]
        latest.add(max(h))
        for i, t in enumerate(h):
            if h[i - 1] <= t >= h[(i + 1) % len(h)]:
                maxima[order[t]].append((e, i))
    ceiling = sum(len(points) - 1 for points in maxima.values())
    costs = []
    for use_maxima in (False, True):
        cuts = {
            rng.choice((maxima[f] if use_maxima else []) or occurrences[f])
            for f in order
        }
        seeds = {}
        bad = 0
        for e, row in enumerate(lists):
            k = len(row)
            cut = [i for i in range(k) if (e, i) in cuts]
            if not cut:
                bad += 1
                seeds[e, 0] = row[0]
                continue
            for lft, rgt in zip(cut, cut[1:] + [cut[0] + k]):
                i, j = (lft + 1) % k, rgt % k
                left, right = time[e, lft], time[e, j]
                p = i if left <= right else j
                seeds[e, p] = row[p]
                if any(time[e, t % k] >= max(left, right) for t in range(lft + 1, rgt)):
                    bad += 1
                    seeds[e, i], seeds[e, j] = row[i], row[j]
        assert len(seeds) == len(order) + bad
        assert len(lists) - len(latest) <= bad
        if use_maxima:
            assert bad <= ceiling
        known, mates = recover(u, list(map(len, lists)), seeds)
        assert mates == dict(enumerate(v))
        assert known == {
            (e, i): x for e, row in enumerate(lists) for i, x in enumerate(row)
        }
        costs.append(len(v) // 12 - len(lists) + 1 + bad)
    if nominal:
        # Earlier angles connect ends by v*a while ends are the cycles of u*v.
        parent = list(range(len(v)))
        for i in range(len(v)):
            connect(parent, i, u[v[i]])
        score = 0
        for f in reversed(order):
            changes = [connect(parent, i, v[a(i)]) for i in range(3 * f, 3 * f + 3)]
            score += any(changes)
        assert len(latest) <= score and len(v) // 12 + 1 - score <= min(costs)
    return costs


if __name__ == "__main__":
    rng = Random(21907)
    u, _ = action(0)
    # One packet, two loops, including a repeated face and singleton lists.
    v = (4, 3, 5, 1, 0, 2, 10, 9, 11, 7, 6, 8)
    print("loops", check(u[:12], v, rng, False))
    for length in (0, 1, 7):
        print(length, check(*action(length), rng, True))
