"""Replay forward components using local queues and no operation identifiers.

python3 -B worklogs/verify_forward_star_queues.py
"""

from collections import Counter, defaultdict
from fractions import Fraction
from random import Random

from verify_cubic_parity_decoder import model

STATS = Counter()
RNG = Random(2904)


def reduce_to_field(x, p):
    return x % p if p else Fraction(x)


def solve(matrix, p):
    """Return the signed solution through the first active unit vector."""
    rows = [r + [int(i == 0)] for i, r in enumerate(matrix)]
    for j in range(len(rows)):
        k = next((k for k in range(j, len(rows)) if rows[k][j]), None)
        if k is None:
            return None
        rows[j], rows[k] = rows[k], rows[j]
        a = rows[j][j]
        inv = pow(a, -1, p) if p else Fraction(1, a)
        rows[j] = [reduce_to_field(x * inv, p) for x in rows[j]]
        for i, r in enumerate(rows):
            if i != j and r[j]:
                rows[i] = [reduce_to_field(x - r[j] * y, p) for x, y in zip(r, rows[j])]
    return [r[-1] for r in rows]


def build(words, n):
    """Realise signed columns as physical circuits, then trace their signs."""
    names = RNG.sample(range(2 * len(words)), 2 * len(words))
    ends = list(zip(names[::2], names[1::2]))
    row_of = {v: i for i, pair in enumerate(ends) for v in pair}
    cols = [[] for _ in range(n)]
    for i, w in enumerate(words):
        for x in w:
            cols[abs(x) - 1].append((i, 1 if x > 0 else -1))
    for col in cols:
        RNG.shuffle(col)
    mates, fixed, labels, occ = model(ends, cols)
    circuit, sign = {}, {}
    for j, col in enumerate(cols):
        _, x, y = occ[j, 0]
        start = x if col[0][1] > 0 else y
        x = start
        seen = []
        while x not in circuit:
            y = mates[x[0]], labels[x]
            assert y not in circuit
            circuit[x] = circuit[y] = j
            sign[x], sign[y] = 1, -1
            i = row_of[x[0]]
            assert row_of[y[0]] == i
            seen.append((i, 1 if x[0] == ends[i][0] else -1))
            x = fixed[y]
        assert x == start and seen == col
    assert circuit.keys() == fixed.keys()
    return ends, fixed, labels, circuit, sign


def pivots(words, n, rev, p):
    """Disjoint column histories with actual coefficients over Q or a prime field."""
    histories = [{j: 1} for j in range(n)]

    def value(i, vector):
        return reduce_to_field(
            sum((1 if x > 0 else -1) * vector.get(abs(x) - 1, 0) for x in words[i]), p
        )

    def combine(weights):
        return {
            j: reduce_to_field(x * y, p)
            for x, vec in zip(weights, histories)
            if x
            for j, y in vec.items()
        }

    for i in range(n):
        active = [[value(r, v) for v in histories] for r in range(i, n)]
        if i in rev:
            used = [j for j, x in enumerate(active[0]) if x]
            assert len(used) in (1, 2)
            if len(used) == 2:
                j, k = used
                weights = [0] * len(histories)
                weights[j], weights[k] = active[0][k], -active[0][j]
                histories[j] = combine(weights)
            histories.pop(used[-1])
            assert all(value(i, v) == 0 for v in histories)
            yield i, None, {j: k for k, vec in enumerate(histories) for j in vec}
        else:
            weights = solve(active, p)
            assert weights is not None
            vec = combine(weights)
            assert all(value(r, vec) == (i == r) for r in range(i, n))
            assert all(value(r, vec) == 0 for r in rev if r < i)
            used = [j for j, x in enumerate(weights) if x]
            assert all(vec.values())
            # At a cubic stage all active occurrences in these histories
            # are visible as nonzero entries, with no repetition.
            if all(sum(bool(x) for x in r) == 3 for r in active):
                visits = sum(abs(x) - 1 in vec for r in words[i:n] for x in r)
                assert visits == sum(bool(r[j]) for r in active for j in used)
                if max(sum(bool(x) for x in c) for c in zip(*active)) <= 4:
                    assert visits <= 4 * len(used)
                    STATS["bounded cubic"] += 1
            histories.pop(
                max(
                    used,
                    key=lambda j: sum(
                        abs(x) - 1 in histories[j] for w in words for x in w
                    ),
                )
            )
            yield i, vec, None


def encode(words, n, rev, p):
    ends, fixed, labels, circuit, sign = build(words, n)
    sites = {v: i for i, pair in enumerate(ends) for v in pair}
    ports = {v: {x for x in fixed if x[0] == v} for v in sites}
    queues = {v: [] for v in sites}
    default, truth = {}, {}
    seeds = {v: u for a, b in ends[n:] for v, u in ((a, b), (b, a))}
    for i, witness, groups in pivots(words, n, rev, p):
        if i in rev:
            for v in ends[i]:
                for x in ports[v]:
                    group = groups.get(circuit[x])
                    default[x] = (
                        {y for y in ports[v] if groups.get(circuit[y]) == group}
                        if group is not None
                        else {x}
                    )
            continue
        selected = {x for x in fixed if circuit[x] in witness}
        local = {}
        src, dst = ends[i]
        for x in selected:
            v = x[0]
            r = sites[v]
            if r >= n or (r < i and r not in rev):
                mate = ends[r][int(v == ends[r][0])]
                local[x] = {x, (mate, labels[x])}
            elif r < i:
                local[x] = default[x]
            else:
                local[x] = ports[v] & selected
            assert local[x] <= selected and fixed[x] in selected
            flow = sum(sign[y] * witness[circuit[y]] for y in local[x])
            assert reduce_to_field(flow - (v == src) + (v == dst), p) == 0

        # Compute components independently of the receiver's exploration.
        adj = defaultdict(set)
        for x in selected:
            adj[x].update(local[x] | {fixed[x]})
        component = ports[src] & selected
        while (larger := set.union(*(adj[x] for x in component))) != component:
            component = larger
        assert ports[dst] & component
        event_sites = {v for v, _ in component if i <= sites[v] < n}
        for v in event_sites:
            mask = frozenset(y for y in ports[v] if y in selected)
            assert mask and mask <= component
            queues[v].append((mask, int(v == src) - int(v == dst)))
        truth[src] = (i, dst, component, event_sites)
        STATS["discarded components"] += component != selected
        STATS["events"] += len(event_sites)
        STATS["current branches"] += sum(
            len(ports[v] & selected) == 3 for v in event_sites
        )
        STATS["links"] += len(component) // 2
    return (fixed, labels, default, queues, seeds), truth


def try_read(source, fixed, labels, default, front, installed):
    """The only inputs available to a front query are the visible records."""
    todo = list(front[source][0])
    seen = set(todo)
    touched = set()
    for x in todo:
        v = x[0]
        if v in front:
            step = front[v][0]
            if x not in step:
                STATS["blocked"] += 1
                return None
            touched.add(v)
        elif v in installed:
            step = {(installed[v], labels[x])}
            STATS["installed crossings"] += 1
        else:
            step = default[x]
            STATS["empty reverse queues"] += 1
            STATS["branching defaults"] += len(step) == 3
        for y in step | {fixed[x]}:
            if y not in seen:
                seen.add(y)
                todo.append(y)
    sources = {v for v in touched if front[v][1] == 1}
    destinations = {v for v in touched if front[v][1] == -1}
    assert sources == {source} and len(destinations) == 1
    return destinations.pop(), seen, touched


def replay(record, truth):
    fixed, labels, default, queues, seeds = record
    previous = set()
    for x, star in default.items():
        if queues[x[0]] and len(star) == 3:
            STATS["branches after events"] += 1

    def visit(offsets, installed):
        state = tuple(sorted(installed.items()))
        if state in previous:
            return
        previous.add(state)
        STATS["states"] += 1
        front = {v: q[offsets[v]] for v, q in queues.items() if offsets[v] < len(q)}
        assert all(x[0] in front or x[0] in installed or x in default for x in fixed)
        assert not (front.keys() & installed.keys())
        missing = set(truth) - installed.keys()
        if not missing:
            assert not front
            return

        first = min(missing, key=lambda v: truth[v][0])
        ready = set()
        for v, (_, mark) in front.items():
            if mark != 1:
                continue
            result = try_read(v, fixed, labels, default, front, installed)
            if result is None:
                continue
            ready.add(v)
            # Check the entire selected component, not only the mate.
            assert result == truth[v][1:]
            dst, _, touched = result
            newer = offsets.copy()
            for u in touched:
                newer[u] += 1
            updated = installed | {v: dst, dst: v}
            consumed = truth.keys() & updated.keys()
            assert all(
                newer[u] == sum(u in truth[src][3] for src in consumed) for u in newer
            )
            STATS["out of order"] += v != first
            visit(newer, updated)
        assert first in ready

    visit({v: 0 for v in queues}, seeds)
    STATS["records"] += 1


def sample(p, n):
    # Signed row triples with an invertible matrix, independent of the queues.
    while True:
        words = [
            tuple(j * RNG.choice((-1, 1)) for j in RNG.sample(range(1, n + 1), 3))
            for _ in range(n)
        ]
        matrix = [
            [reduce_to_field(w.count(j) - w.count(-j), p) for j in range(1, n + 1)]
            for w in words
        ]
        if solve(matrix, p) is not None:
            return words


def main():
    for p in (0, 2, 3, 5, 7):
        # A and B use different ports of one later star. A query for B
        # must wait for A. An independent fourth registration need not wait.
        replay(*encode([(1,), (2,), (1, 2, -3), (-4,)], 4, set(), p))
        # A reverse site is first met as an active event. After the
        # first pivot its queue empties and its default takes over.
        middle = (2, -3) if p == 2 else (2, 2, -3)
        replay(*encode([(1,), middle, (1, 3, 4), (4,), (-5,)], 5, {1}, p))
        for n in (4, 5, 7, 9):
            for _ in range(4):
                words = sample(p, n)
                replay(*encode(words + [(-1, 2, -n)], n, set(), p))
        for size in (1, 3, 14):
            # Two copies of the old variable and one new one give a
            # balanced three-port star in every characteristic except two.
            rows = [
                (i, -(i + 1)) if p == 2 else (i, i, -(i + 1))
                for i in range(1, size + 1)
            ]
            anchor = size + 1
            rows.extend(
                [
                    (anchor, -anchor, anchor + 1),
                    (anchor, anchor + 2),
                    (anchor + 2,),
                    (-(anchor + 3),),
                ]
            )
            replay(*encode(rows, anchor + 3, set(range(size + 1)), p))
    assert all(
        STATS[key]
        for key in (
            "branching defaults",
            "blocked",
            "out of order",
            "empty reverse queues",
            "current branches",
            "discarded components",
            "bounded cubic",
            "branches after events",
        )
    )
    print("All checks passed.", dict(STATS))


if __name__ == "__main__":
    main()
