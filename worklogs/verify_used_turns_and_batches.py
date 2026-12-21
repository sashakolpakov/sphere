"""Exact weights, packet jumps and breadth-first batches of first contacts."""

from collections import Counter, defaultdict, deque
from fractions import Fraction as Q

from verify_first_contacts_flag_cycles import components, distance, weight

DELTA, BETA = Q(1, 63), Q(2, 63)
RHO, COEFF = Q(5, 34), Q(11, 34)
STATS = Counter()


def a(j):
    if j <= 4:
        return (1 - DELTA * (2, 2, 5, 6)[j - 1]) / weight(j)
    if j == 5:
        return Q(1, 7) + BETA
    if j == 6:
        return Q(1, 7)
    return (1 + 5 * DELTA) / weight(j) if j <= 11 else Q(0)


def check_weights():
    for j in range(1, 13):
        assert a(j) >= a(j + 1) >= 0
        floor = a(6) + (6 - j) * BETA + DELTA * (j > 6)
        assert a(j) >= floor
        assert (a(j) == floor) == (j in (5, 6, 7))
        cost = 1 + 5 * DELTA * (j > 6)
        savings = DELTA * (3 * (j == 3) + 6 * (j == 4) + 2 * (j <= 3))
        assert a(j) * weight(j) + savings <= cost
    assert Q(3, 2) * a(6) - Q(9, 2) * (a(5) - a(6)) == Q(9, 2) * DELTA
    assert a(6) - a(7) == DELTA and BETA >= DELTA and a(6) >= Q(3, 2) * DELTA
    denom = 1 + 5 * DELTA
    assert (a(6) + DELTA) / denom == RHO
    assert (a(6) + 6 * BETA + DELTA) / denom == COEFF
    assert a(11) / denom == Q(2, 29)
    for theta, left, right in [
        (Q(22, 113), Q(319, 1921), Q(1668, 1921)),
        (Q(1, 5), Q(29, 170), Q(147, 170)),
    ]:
        assert theta * (1 - RHO) == left
        assert 1 - theta + theta * COEFF == right


def check(edges, cycles, limit):
    def graph(used):
        adj = defaultdict(list)
        for e in used:
            u, v = edges[e]
            adj[u].append(v)
            adj[v].append(u)
        return dict(adj)

    def rank(used):
        adj = graph(used)
        return len(used) - len(adj) + sum(1 for _ in components(adj))

    def turn(c, v):
        return tuple(sorted(e for e in c for x in edges[e] if x == v))

    all_adj = graph(range(len(edges)))
    n = len(all_adj)
    assert max(map(len, all_adj.values())) <= 4
    assert max(Counter(e for c in cycles for e in c).values()) <= 3
    cycles = list(map(frozenset, cycles))
    vertices = {c: set(graph(c)) for c in cycles}
    loss = 6 * n - sum(map(len, cycles))
    turns, basis = Counter(), {}
    for c in cycles:
        assert rank(c) == 1 and all(len(t) == 2 for t in graph(c).values())
        turns.update((v, turn(c, v)) for v in vertices[c])
        vector = sum(1 << e for e in c)
        while vector and vector.bit_length() in basis:
            vector ^= basis[vector.bit_length()]
        assert vector
        basis[vector.bit_length()] = vector
    repetitions = sum(x - 1 for x in turns.values())
    assert repetitions <= loss

    used, remaining, history, jumped = set(), cycles.copy(), [], {}
    k = Counter()
    depths = Counter()
    heavy = Counter()
    parents = {}
    light_children = Counter()
    early = shared = multiple = automatic = costly = 0

    def eligible(c):
        adj = graph(used)
        for part in components(adj):
            if len(part) <= limit:
                continue
            meet = part & vertices[c]
            for x in meet:
                distances = distance(adj, x)
                if any(distances[y] > 10 * (limit + 1) for y in meet):
                    return False
        return True

    for phase in range(1, 12):
        while trigger := next(
            (c for c in remaining if len(c) <= phase and eligible(c)), None
        ):
            queue = deque([(trigger, 0)])
            while queue:
                c, d = queue.popleft()
                assert eligible(c)
                before = graph(used)
                remaining.remove(c)
                if d:
                    assert c & used
                    depths[d] += 1
                    if len(c & used) >= 2:
                        heavy[d] += 1
                    else:
                        light_children[parents[c]] += 1
                        assert d == 1 or light_children[parents[c]] <= 4
                if phase in (5, 6) and d < limit:
                    children = [
                        e
                        for e in remaining
                        if len(e) <= 6 and e & c and vertices[e].isdisjoint(before)
                    ]
                    assert len(children) <= (6 if d else 12)
                    for e in children:
                        assert e not in parents
                        parents[e] = c
                    queue.extend((e, d + 1) for e in children)
                for x in vertices[c] & before.keys():
                    if len(before[x]) == 2 and not any(e in used for e in turn(c, x)):
                        assert x not in jumped
                        jumped[x] = turn(c, x)
                old, new = c & used, c - used
                parts = list(components(before))
                fragments = list(components(graph(old)))
                isolated = vertices[c].intersection(before).difference(graph(old))
                expensive = any(
                    len(isolated & part) + sum(bool(f & part) for f in fragments) > 1
                    for part in parts
                )
                assert rank(used | c) - rank(used) >= bool(new) + expensive
                costly += expensive
                automatic += not new
                shared += phase in (5, 6) and bool(old)
                multiple += phase in (5, 6) and len(old) >= 2
                early += len(c) > phase
                k[max(phase, len(c))] += 1
                history.append((phase, d, used.copy(), c))
                used.update(c)

        adj = graph(used)
        parts = list(components(adj))
        small = [p for p in parts if len(p) <= limit]
        large = set().union(*(p for p in parts if len(p) > limit))
        short = [c for c in remaining if len(c) <= phase]
        for c in short:
            assert sum(v in large for e in c - used for v in edges[e]) >= 4
        m = sum(len(c) <= phase for c in cycles)
        rhs = sum(weight(j) * k[j] for j in range(1, phase + 1)) + Q(3 * n, limit)
        if phase == 5:
            rhs += Q(9, 2) * early
        if phase >= 6:
            rhs -= Q(3, 2) * shared + multiple
        if phase == 11:
            rhs -= automatic
        if phase == 6:
            ks = len(history)
            cs = len(small)
            plus = sum(
                any(max(j, len(c)) >= 4 and vertices[c] <= p for j, _, _, c in history)
                for p in small
            )
            rhs -= 2 * plus
            assert cs - plus <= k[1] + k[2] + k[3]
            assert sum(depths.values()) <= shared
            assert sum(heavy.values()) <= multiple
            for d in range(1, limit):
                assert depths[d + 1] <= 4 * depths[d] + heavy[d + 1]
            assert 4 * depths[limit] <= 3 * shared + multiple + Q(shared, limit)
            STATS["heavy children"] += sum(heavy.values())
            STATS["four-light parents"] += sum(light_children[c] == 4 for c in parents)
            assert len(adj) - len(jumped) <= (
                sum(j * k[j] for j in range(1, 7)) - 2 * rank(used) + 2 * len(parts)
            )
            vertex_charges, edge_charges = defaultdict(list), Counter()
            for c in short:
                event = next((item for item in history if c & item[-1]), None)
                before = graph(event[2]) if event else adj
                if hit := vertices[c].intersection(before):
                    x = min(hit)
                    assert len(before[x]) == 2
                    vertex_charges[x].append(turn(c, x))
                else:
                    j, d, _, parent = event
                    assert j <= 4 or d == limit
                    edge_charges[parent] += 1
                    assert edge_charges[parent] <= (2 * j if j <= 4 else 6)
                    STATS["terminal charges"] += d == limit
            for x, charged in vertex_charges.items():
                assert len(set(charged)) == 1
                if x in jumped:
                    assert charged[0] == jumped[x]
                    STATS["repeated on jump"] += len(charged)
            assert (
                sum(map(len, vertex_charges.values()))
                <= len(adj) - len(jumped) + repetitions
            )
            correction = (
                3 * k[3] + 6 * k[4] + Q(9, 2) * shared + Q(3, 2) * multiple + 2 * cs
            )
            error = Q(2 * n, limit) + Q(3 * shared, 2 * limit)
            assert m <= 5 * ks + correction + repetitions + error
            STATS["jumps"] += len(jumped)
            STATS["vertex charges"] += len(short) - sum(edge_charges.values())
            STATS["depth >= 2"] += sum(v for d, v in depths.items() if d >= 2)
        assert m <= rhs
    total = len(history)
    assert costly <= rank(used) - total + automatic
    prefix_error = a(1) * Q(3 * n, limit)
    assert total + 5 * DELTA * (total - ks) >= (
        sum(a(len(c)) for c in cycles)
        + DELTA * correction
        + a(11) * automatic
        - prefix_error
    )
    defect = n + 1 - len(cycles)
    assert total >= (
        RHO * n
        - COEFF * defect
        + Q(2 * automatic, 29)
        - (prefix_error + DELTA * error) / (1 + 5 * DELTA)
    )
    STATS["promotions"] += early
    STATS["automatic"] += automatic
    STATS["costly"] += costly
    STATS["instances"] += 1


def chain_fan(depth, limit):
    # A chain of pentagons. A child through a single old edge has
    # three available internal edges. Each receives both possible
    # charges from distant sixes when the depth equals the limit.
    cycles, edges, index = [], [], {}

    def add(seq):
        c = set()
        for x, y in zip(seq, seq[1:] + seq[:1]):
            key = frozenset((x, y))
            if key not in index:
                index[key] = len(edges)
                edges.append((x, y))
            c.add(index[key])
        cycles.append(c)

    size = 10 * (limit + 1) + 10
    for i in range(size):
        add([4 * i + j for j in range(5)])
    if depth == 0:
        # The last six first shares two edges of this pentagon at
        # a vertex jumping from two to four. Its turn is repeated.
        add([0, -1, -2, -3, -4])
        cycles.insert(1, cycles.pop())
        add([0, -1, -5, 4 * size, -6, -4])
        check(edges, cycles, limit)
        return
    x, y = 1, 2
    for d in range(depth):
        path = [-1 - 4 * d - j for j in range(4)]
        add([x, *path, y])
        x, y = path[1:3]
    for i in (0, 2, 1):
        for side in (0, 1):
            w = (size - 1 - 2 * i - side) * 4 + 1
            add(
                [
                    path[i],
                    path[i + 1],
                    -100 - 4 * side - i - 1,
                    w,
                    w + 1,
                    -100 - 4 * side - i,
                ]
            )
    check(edges, cycles, limit)


if __name__ == "__main__":
    check_weights()
    for depth in range(4):
        for limit in range(1, 4):
            chain_fan(depth, limit)
    check(
        [(0, i) for i in range(2, 6)] + [(i, 1) for i in range(2, 6)],
        [{0, 1, 4, 5}, {2, 3, 6, 7}, {0, 2, 4, 6}],
        10,
    )
    check([(0, 0), (0, 1), (1, 0), (1, 1)], [{0}, {1, 2}, {3}], 1)
    check([(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)], [{0, 1, 2}, {3, 4, 5}], 6)
    assert all(
        STATS[k]
        for k in (
            "jumps",
            "repeated on jump",
            "promotions",
            "terminal charges",
            "four-light parents",
            "heavy children",
            "depth >= 2",
            "automatic",
            "costly",
        )
    )
    print("All checks passed.", dict(STATS))
