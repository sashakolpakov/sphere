"""Exact selection constants and explicit tests of rechecking and first contacts."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations


def weight(j):
    return max(Q(2), Q(3 * j, 2) - 2)


delta, beta = Q(24, 2261), Q(81, 2261)
rho, coeff = Q(347, 2405), Q(833, 2405)


def a(j):
    if j in (3, 4):
        return (1 - (3 * j - 6) * delta) / weight(j)
    if j == 5:
        return 1 / weight(6) + beta
    return 1 / weight(j) if j <= 10 else Q(0)


for j in range(1, 11):
    assert a(j) >= a(j + 1) >= 0
    assert 1 - weight(j) * a(j) >= {3: 3, 4: 6}.get(j, 0) * delta
assert Q(3, 2) * a(6) - Q(9, 2) * (a(5) - a(6)) == 5 * delta
assert min(a(6) - a(7), beta) >= delta
for q in range(1, 12):
    floor = a(6) + (6 - q) * beta + delta * (q >= 7)
    assert a(q) >= floor
    assert (a(q) == floor) == (q in (5, 6, 7))
assert (a(6) + delta) / (1 + 6 * delta) == rho
assert (a(6) + 6 * beta + delta) / (1 + 6 * delta) == coeff
theta = Q(51, 256)
assert theta * (1 - rho) == Q(52479, 307840)
assert 1 - theta + theta * coeff == Q(133877, 153920)
assert (1 - rho) / 5 == Q(2058, 12025)
assert (4 + coeff) / 5 == Q(10453, 12025)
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
            rhs -= Q(3, 2) * special
        if phase == 10:
            rhs -= automatic
        if phase == 6:
            small_six = small
            rhs -= small
            charges = Counter()
            edge_charges = Counter()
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
                    shared = min(c & trigger)
                    assert not set(edges[shared]).intersection(before)
                    key = frozenset(trigger)
                    edge_charges[key] += 1
                    assert edge_charges[key] <= (2 * j if j <= 4 else 6)
                    stats["edge charges"] += 1
            assert sum(charges.values()) <= len(adj) + lost
            assert m <= 6 * len(history) + 3 * k[3] + 6 * k[4] + (
                5 * special + small + lost + Q(n, limit)
            )
        assert m <= rhs
    assert costly <= rank(used) - len(history) + automatic
    assert len(history) >= (
        sum(a(len(c)) for c in cycles)
        + delta * (3 * k[3] + 6 * k[4] + 5 * special)
        + (a(6) - a(7)) * small_six
        + Q(automatic, 13)
        - Q(3 * n, 2 * limit)
    )
    defect = n + 1 - len(cycles)
    assert len(history) >= (
        rho * n
        - coeff * defect
        + (Q(automatic, 13) - (Q(3, 2) + delta) * Q(n, limit)) / (1 + 6 * delta)
    )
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


def edge_contact():
    # The first four-cycle brings in an edge of the six-cycle before
    # any vertex of the latter has appeared. Its second old edge is far away.
    edges, cycles = [], []
    for i in range(12):
        edges.extend([(i, i + 1), (i + 1, 13 + i), (13 + i, i)])
        cycles.append(set(range(3 * i, 3 * i + 3)))
    for root, x in [(0, 25), (12, 28)]:
        start = len(edges)
        edges.extend([(root, x), (x, x + 1), (x + 1, x + 2), (x + 2, root)])
        cycles.append(set(range(start, start + 4)))
    edges.extend([(26, 31), (31, 28), (29, 32), (32, 25)])
    cycles.append({37, 41, 44, 45, 46, 47})
    check(edges, cycles, 3)


def signed_flag_example():
    # One regular tetrahedral orbit, written as ordered pairs of distinct
    # ports. The involution ab reverses the pair, at crosses a slot.
    order = [(1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1)]
    cross = {
        (p, q): (p ^ 1, order[p ^ 1][2 - i])
        for p in range(4)
        for i, q in enumerate(order[p])
    }
    assert all(cross[cross[t]] == t for t in cross)
    seen, words = set(), []
    for start in cross:
        if start in seen:
            continue
        x = start
        word = []
        while x not in seen:
            seen.update((x, x[::-1]))
            p = x[1]
            word.append((1 + p // 2) * (-1) ** (p % 2))
            x = cross[x[::-1]]
        assert x == start
        words.append(word)
    assert len(seen) == 12 and sum(map(len, words)) == 6
    vectors = [[w.count(i) - w.count(-i) for i in (1, 2)] for w in words]
    assert vectors == [[-2, -2], [-1, 1]]
    det = vectors[0][0] * vectors[1][1] - vectors[0][1] * vectors[1][0]
    assert det == -4
    # Each traversal of either loop is a simple signed summand. Choosing
    # one from each word recovers the full determinant by multilinearity.
    terms = [
        ((-1) ** ((i < 0) + (j < 0))) * (abs(j) - abs(i))
        for i in words[0]
        for j in words[1]
    ]
    assert sum(terms) == det and any(terms)
    assert [[x % 2 for x in v] for v in vectors] == [[0, 0], [1, 1]]


if __name__ == "__main__":
    edge_contact()
    signed_flag_example()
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
            "edge charges",
        )
    )
    print("All checks passed.", dict(stats))
