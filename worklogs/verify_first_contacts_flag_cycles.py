"""Exact selection constants and explicit tests of rechecking and first contacts."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations


def weight(j):
    return max(Q(2), Q(3 * j, 2) - 2)


def a(j):
    return 1 / weight(j) if j <= 10 else Q(0)


delta, beta = Q(27, 3808), Q(123, 3808)
rho, coeff = Q(571, 3970), Q(1309, 3970)
eta = Q(3, 2) * (a(6) - a(7))
assert Q(3, 2) * a(6) - Q(9, 2) * (a(5) - a(6)) >= eta >= 5 * delta
assert min(a(6) - a(7), beta) >= delta
for q in range(1, 12):
    assert a(q) >= a(6) + (6 - q) * beta + delta * (6 * (q <= 4) + (q >= 7))
assert (a(6) + delta) / (1 + 6 * delta) == rho
assert (a(6) + 6 * beta + delta) / (1 + 6 * delta) == coeff
theta = Q(51, 256)
assert theta * (1 - rho) == Q(173349, 1016320)
assert 1 - theta + theta * coeff == Q(880609, 1016320)
assert (1 - rho) / 5 == Q(3399, 19850)
assert (4 + coeff) / 5 == Q(17189, 19850)
stats = Counter()


def distance(graph, start):
    order = [start]
    dist = {start: 0}
    for x in order:
        for y in graph[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                order.append(y)
    return dist


def components(graph):
    unseen = set(graph)
    while unseen:
        part = set(distance(graph, min(unseen)))
        unseen -= part
        yield part


def check(edges, cycles, limit):
    def graph(used):
        adj = defaultdict(list)
        for j in used:
            u, v = edges[j]
            adj[u].append(v)
            adj[v].append(u)
        return dict(adj)

    def rank(used):
        adj = graph(used)
        return len(used) - len(adj) + len(list(components(adj)))

    def eligible(c, used):
        adj = graph(used)
        for part in components(adj):
            if len(part) > limit:
                meet = sorted(part.intersection(graph(c)))
                for x, y in combinations(meet, 2):
                    if distance(adj, x)[y] > 10:
                        return False
        return True

    n = len(graph(range(len(edges))))
    assert max(map(len, graph(range(len(edges))).values())) <= 4
    assert max(Counter(e for c in cycles for e in c).values()) <= 3
    basis = {}
    turns = Counter()
    for c in cycles:
        assert rank(c) == 1 and all(
            len(neighbours) == 2 for neighbours in graph(c).values()
        )
        mask = sum(1 << e for e in c)
        while mask and mask.bit_length() in basis:
            mask ^= basis[mask.bit_length()]
        assert mask
        basis[mask.bit_length()] = mask
        for v in graph(c):
            turns[v, tuple(sorted(e for e in c if v in edges[e]))] += 1
    lost = 6 * n - sum(map(len, cycles))
    assert sum(m - 1 for m in turns.values()) <= lost
    remaining = list(cycles)
    history = []
    used = set()
    k = Counter()
    early = special = automatic = costly = 0

    def accept(c, phase):
        nonlocal early, special, automatic, costly
        assert eligible(c, used)
        old = graph(used)
        new = c - used
        repeated = any(
            len(part) <= limit
            and len(
                list(
                    components(
                        {
                            v: [w for w in graph(c & used).get(v, []) if w in part]
                            for v in part.intersection(graph(c))
                        }
                    )
                )
            )
            > 1
            for part in components(old)
        )
        increment = rank(used | c) - rank(used)
        assert increment >= bool(new) + repeated
        costly += repeated
        automatic += not new
        early += len(c) > phase
        special += phase in (5, 6) and bool(c & used)
        k[max(len(c), phase)] += 1
        history.append((phase, used.copy(), c))
        used.update(c)
        remaining.remove(c)
        stats["late rechecks"] += len(c) < phase

    for phase in range(1, 11):
        while ready := [c for c in remaining if len(c) <= phase and eligible(c, used)]:
            trigger = ready[0]
            old = graph(used)
            batch = phase in (5, 6) and not trigger & used
            accept(trigger, phase)
            if batch:
                for c in remaining.copy():
                    if (
                        len(c) <= 6
                        and c & trigger
                        and not set(graph(c)).intersection(old)
                    ):
                        accept(c, phase)
        short = [c for c in remaining if len(c) <= phase]
        adj = graph(used)
        small = sum(len(part) <= limit for part in components(adj))
        large = set().union(*(p for p in components(adj) if len(p) > limit))
        for c in short:
            assert sum(v in large for e in c - used for v in edges[e]) >= 4
        m = sum(len(c) <= phase for c in cycles)
        rhs = sum(weight(j) * k[j] for j in range(1, phase + 1)) + Q(3 * n, limit)
        if phase == 5:
            rhs += Q(9, 2) * early
        if phase >= 6:
            rhs -= Q(3, 2) * early
        if phase == 10:
            rhs -= automatic
        if phase == 6:
            rhs -= Q(3, 2) * (special - early) + small
            charges = Counter()
            for c in short:
                event = next((item for item in history if c & item[2]), None)
                before = graph(event[1]) if event else adj
                if hit := set(graph(c)).intersection(before):
                    v = min(hit)
                    assert len(before[v]) == 2
                    charges[v] += 1
                    stats["isolated contacts"] += 1
                else:
                    j, known, trigger = event
                    assert j <= 4 or trigger & known
            assert sum(charges.values()) <= len(adj) + lost
            assert m <= 6 * len(history) + 6 * sum(len(c) <= 4 for c in cycles) + (
                5 * special + small + lost + Q(n, limit)
            )
        assert m <= rhs
    assert costly <= rank(used) - len(history) + automatic
    stats["promotions"] += early
    stats["automatic"] += automatic
    stats["costly"] += costly
    stats["stalled"] += len(remaining)


def chain(shortcut, limit):
    # Twelve triangles in a chain. The two end vertices initially lie
    # too far apart to accept the six-cycle. A nine-cycle shortens the path.
    edges, cycles = [], []
    for i in range(12):
        edges.extend([(i, i + 1), (i + 1, 13 + i), (13 + i, i)])
        cycles.append(set(range(3 * i, 3 * i + 3)))
    edges.extend([(0, 25), (25, 26), (26, 12), (12, 27), (27, 28), (28, 0)])
    cycles.append(set(range(36, 42)))
    if shortcut:
        edges.append((14, 21))
        cycles.append({4, 26, 42, *range(6, 24, 3)})
    check(edges, cycles, limit)


if __name__ == "__main__":
    chain(False, 3)
    chain(True, 3)
    chain(True, 50)
    check(
        [
            (0, 1),
            (1, 2),
            (2, 3),
            (3, 4),
            (4, 0),
            (0, 5),
            (5, 6),
            (6, 7),
            (7, 8),
            (8, 1),
        ],
        [set(range(5)), {0, 5, 6, 7, 8, 9}],
        2,
    )
    check(
        [(0, i) for i in range(2, 6)] + [(i, 1) for i in range(2, 6)],
        [{0, 1, 4, 5}, {2, 3, 6, 7}, {0, 2, 4, 6}],
        10,
    )
    check([(0, 0), (0, 1), (1, 0), (1, 1)], [{0}, {1, 2}, {3}], 1)
    assert all(
        stats[key]
        for key in (
            "late rechecks",
            "promotions",
            "automatic",
            "costly",
            "stalled",
            "isolated contacts",
        )
    )
    print("All checks passed.", dict(stats))
