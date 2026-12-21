"""Replay the registration reduction without block names or a schedule.

python3 -B worklogs/verify_one_contour_registration.py
"""

from collections import Counter
from itertools import combinations
from random import Random

from verify_cubic_parity_decoder import connect
from verify_forward_star_queues import build, solve

RNG = Random(71398)
STATS = Counter()


def partition(words):
    """The fixtures have a nonzero diagonal. All occurrences give arrows."""
    reach = {i: {abs(x) - 1 for x in w} for i, w in enumerate(words)}
    for v, edges in reach.items():
        for nbrs in reach.values():
            if v in nbrs:
                nbrs.update(edges)
    return {i: frozenset(j for j in js if i in reach[j]) for i, js in reach.items()}


def tree(sets):
    """Tight subset recursion. Expand contracted endpoints on the way out."""
    if not sets:
        return {}
    rows = sorted(sets)
    for size in range(1, len(rows)):
        for family in combinations(rows, size):
            union = set().union(*(sets[i] for i in family))
            assert len(union) > size
            if len(union) == size + 1:
                result = tree({i: sets[i] for i in family})
                STATS["tight contractions"] += 1
                break
        else:
            continue
        break
    else:
        i = rows[0]
        result = {i: tuple(sorted(sets[i])[:2])}
        union = set(result[i])
    root = min(union)
    outside = {
        i: {root if j in union else j for j in js}
        for i, js in sets.items()
        if i not in result
    }
    for i, edge in tree(outside).items():
        result[i] = tuple(min(sets[i] & union) if j == root else j for j in edge)
    return result


def reach_block(start, active, internal, installed, fixed, labels):
    """Follow only the local colour of a port, never the planted partition."""
    stack, found, projected = [start], set(), {}
    while stack:
        v = stack.pop()
        if v in found:
            continue
        found.add(v)
        for x in internal[v]:
            y = fixed[x]
            while y[0] in installed:
                y = fixed[installed[y[0]], labels[y]]
                STATS["old crossings traversed"] += 1
            assert y[0] in active
            if y not in internal[y[0]]:
                STATS["blocked scans"] += 1
                return None
            projected[x] = y
            stack.append(y[0])
    assert all(projected[y] == x for x, y in projected.items())
    return found, projected


def walk(start, projected, step):
    """Return incoming ports at local joins and seed steps, plus the exit."""
    x = projected[start]
    points = []
    while x in step:
        points.append(x)
        x = projected[step[x]]
        if x == projected[start]:
            assert start in step
            return points, None
        assert len(points) <= len(step) // 2
    return points, x


def rank_test(order, ticks, pairs, owned, face, vertices, tree_edges):
    """Evaluate both the combinatorial intervals and the subtree indicators."""
    pos = {v: i for i, (v, _) in enumerate(order)}
    indexes = sorted(v for v, w in pairs.items() if pos[v] < pos[w] and v in owned)
    m = len(indexes)
    columns = {}
    for v in indexes:
        left, right = pos[v], pos[pairs[v]]
        interior = {f for v0, f in ticks[left + 1 : right + 1] if v0 != v}
        # A face with no gap or seed can still occur in the subtree.
        root = ticks[left + 1][1]
        verts = {root}
        while True:
            old = len(verts)
            for x, y in tree_edges:
                if {x, y} == set(face[v]):
                    continue
                if {x, y} & verts:
                    verts.update((x, y))
            if len(verts) == old:
                break
        assert interior <= verts < vertices
        assert ticks[left][1] not in verts
        for i, (_, f) in enumerate(ticks):
            assert (left < i <= right) == (f in verts)
        columns[v] = verts
    seed_faces = [f for label, f in ticks if label == "seed"]
    assert len(seed_faces) == 3
    gap = {v: f for v, f in ticks if isinstance(v, int)}
    matrix = []
    for v in indexes:
        f = gap[v] if v in gap else gap[pairs[v]]
        matrix.append(
            [
                int(v == u)
                ^ int(f in columns[u])
                ^ (sum(j in columns[u] for j in seed_faces) % 2)
                for u in indexes
            ]
        )
    assert len(matrix) == m and solve(matrix, 2) is not None
    STATS["gap matrices"] += 1


def examine(component, projected, internal, seeds, local, labels, true, circ, block, p):
    # From here onwards the only public names are the discovered site numbers.
    seed = component & seeds
    assert len(seed) == 2
    a, b = seed
    result = {a: b, b: a}
    STATS["blocks"] += 1
    if len(component) == 2:
        return result
    step, face, tree_edges = {}, {}, set()
    for x in internal[a]:
        connect(step, x, (b, labels[x]))
    for v in component - seed:
        x, y = local[v]
        connect(step, x, y)
        face[v] = (circ[x], circ[y])
        tree_edges.add(tuple(sorted(face[v])))
    assert len(tree_edges) == len(block) - 1
    loose = set(projected) - step.keys()
    owned = {x[0] for x in loose}
    assert len(owned) == len(loose)
    if loose:
        paths = {x: walk(x, projected, step) for x in loose}
        assert all(paths[y][1] == x for x, (_, y) in paths.items())
        # Encoder supplies one orientation bit per path and the cyclic order.
        first = min(loose)
        entrances = [first]
        while True:
            _, (v, k) = paths[entrances[-1]]
            z = (true[v], labels[v, k])
            if z == first:
                break
            assert z not in entrances
            entrances.append(z)
        assert len(entrances) * 2 == len(loose)
        order = []
        for x in entrances:
            points, y = paths[x]
            order.extend((z[0], z) for z in points)
            order.append(("gap", y))
        STATS["paths"] += len(entrances)
        STATS["empty paths"] += sum(not paths[x][0] for x in entrances)
    else:
        points, last = walk(min(step), projected, step)
        assert last is None
        order = [(x[0], x) for x in points]
        STATS["closed contours"] += 1
    assert 2 * len(order) == len(projected)
    # The encoder marks parentheses. Matching them only uses the path order.
    stack, pairs, ticks, seen = [], {}, [], set()
    for v, port in order:
        if v == "gap":
            ticks.append((port[0], circ[port]))
        elif v in seed:
            ticks.append(("seed", circ[port]))
        else:
            ticks.append((None, circ[port]))
            if true[v] not in seen:
                stack.append(v)
            else:
                w = stack.pop()
                connect(pairs, v, w)
            seen.add(v)
    assert not stack and seen == component - seed
    assert all(pairs[v] == true[v] for v in pairs)
    if loose:
        for x, y in zip(entrances, entrances[1:] + entrances[:1]):
            exit_port = paths[x][1]
            assert pairs[exit_port[0]] == y[0]
            assert labels[exit_port] == y[1]
    # Reinstating every chord must split the current circle, in any order.
    installed = step.copy()
    tasks = [(x, y) for x, y in pairs.items() if x < y]
    if loose:
        for x in loose:
            installed[x] = pairs[x[0]], labels[x]
    RNG.shuffle(tasks)
    for count, (x, y) in enumerate(tasks, 2):
        xx, xy = local[x]
        yy, yx = local[y]
        for z in xx, xy, yy, yx:
            installed[z] = pairs[z[0]], labels[z]
        pending = set(projected)
        circles = 0
        while pending:
            pts, last = walk(min(pending), projected, installed)
            assert last is None
            pending.difference_update(pts)
            pending.difference_update(installed[t] for t in pts)
            circles += 1
        assert circles == count
        STATS["verified splits"] += 1
    result.update(pairs)
    if p == 2:
        rank_test(order, ticks, pairs, owned, face, block, tree_edges)
    return result


def run(words, p):
    n = len(words)
    block = partition(words)
    ends, fixed, labels, circ, _ = build(words, n)
    true = {v: w for a, b in ends for v, w in ((a, b), (b, a))}
    internal = {
        v: {x for x in fixed if x[0] == v and circ[x] in block[i]}
        for i, pair in enumerate(ends)
        for v in pair
    }
    local, seeds = {}, set()
    for part in set(block.values()):
        odd = [i for i in part if len(internal[ends[i][0]]) % 2]
        seed = RNG.choice(odd if p == 2 else sorted(part))
        seeds.update(ends[seed])
        if len(part) == 1:
            continue
        neighbors = {i: {circ[x] for x in internal[ends[i][0]]} for i in part - {seed}}
        for i, (u, v) in tree(neighbors).items():
            a, b = ends[i]
            x, y = (min(z for z in internal[a] if circ[z] == f) for f in (u, v))
            local[a] = (x, y)
            local[b] = ((b, labels[x]), (b, labels[y]))
    active = set(internal)
    installed = {}
    while active:
        for start in sorted(active):
            data = reach_block(start, active, internal, installed, fixed, labels)
            if data:
                break
        else:
            raise AssertionError("no block ready")
        component, projected = data
        planted = {
            i for i, (a, b) in enumerate(ends) if a in component or b in component
        }
        assert all(block[i] == planted for i in planted)
        decoded = examine(
            component, projected, internal, seeds, local, labels, true, circ, planted, p
        )
        assert all(decoded[v] == true[v] for v in component)
        installed.update(decoded)
        active -= component
    assert installed == true
    STATS[f"instances over F{p}"] += 1


def carrier_decoder(arcs, bits):
    """Public frozen-state replay for the one-additional-crossing batch."""
    at, direct = {}, {}
    for h, (src, dst, positions) in enumerate(arcs):
        if src is not None:
            connect(direct, src, dst)
        for v in positions:
            at[v] = h

    def index(v):
        return arcs[at[v]][:2]

    result = {}
    for x, code in bits.items():
        if code in ("(", ")"):
            continue
        v = direct[x]
        for b in code:
            v = index(v)[b]
        result[x] = v
        result[v] = x
    for _, _, positions in arcs:
        stack = []
        for v in positions:
            if bits.get(v) == "(":
                stack.append(v)
            elif bits.get(v) == ")":
                w = stack.pop()
                result[v], result[w] = w, v
                a, b = direct[v], direct[w]
                result[a], result[b] = b, a
        assert not stack
    return result


def verify_carriers(arcs, owner, requests):
    """Check signed positions, full circuits and the short code on frozen arcs."""
    at, direct, mate = {}, {}, {}
    for obj, (u, v) in enumerate(arcs):
        if u is not None:
            connect(direct, u, v)
        for s in owner[obj]:
            at[abs(s) - 1] = obj
    for x in at:
        mate[x] = x ^ 1
        assert direct[x] != mate[x]
    bits = {}
    used = set()
    for i, j in requests:
        # Each site has ports 0 (terminal), 1, 2. A minus position reverses
        # bypass port order along this carrier. Equal bits across true pairs
        # certify that the tested subset really is a union of circuits.
        values = {}
        for obj, (u, v) in enumerate(arcs):
            on = (u // 2 in (i, j)) if u is not None else False
            if u is not None:
                values[u, 0] = int(on)
            for pos in owner[obj]:
                x = abs(pos) - 1
                a, b = (1, 2) if pos > 0 else (2, 1)
                values[x, a] = int(on)
                on ^= x // 2 == j
                values[x, b] = int(on)
            if u is None:
                assert not on
            else:
                values[v, 0] = int(on)
                assert on == (v // 2 in (i, j))
        for x in at:
            assert all(values[x, k] == values[mate[x], k] for k in range(3))
            assert sum(values[x, k] for k in range(3)) % 2 == (x // 2 == i)
        x = next(x for x in (2 * i, 2 * i + 1) if direct[x] // 2 == j)
        y = direct[x]
        if at[y] == at[mate[y]]:
            if i in used:
                continue
            used.update((i, j))
            a, b = sorted(
                (y, mate[y]), key=lambda z: [abs(p) - 1 for p in owner[at[y]]].index(z)
            )
            bits[a], bits[b] = "(", ")"
            STATS["noncrossing helper pairs"] += 1
        else:
            code = []
            while y != mate[x]:
                u, v = arcs[at[y]]
                k = 0 if values[u, 0] else 1
                code.append(k)
                y = (u, v)[k]
                assert len(code) <= 2
            bits[x] = code
            STATS[f"{len(code)} endpoint choices"] += 1
    data = [(u, v, [abs(p) - 1 for p in row]) for (u, v), row in zip(arcs, owner)]
    result = carrier_decoder(data, bits)
    assert all(v == mate[u] for u, v in result.items())
    assert all(2 * i in result for i, j in requests)


def helper_examples():
    for n in (2, 6, 18, 64):
        # Every consecutive pair of rows forms a four-cycle at the terminals.
        # Put ALL bypass positions on one path, or on one separate circle.
        arcs = [(x, x + 2) for x in range(2 * n) if x % 4 < 2]
        requests = [(i, i ^ 1) for i in range(n)]
        nested = list(range(1, 2 * n, 2)) + list(range(-2 * n, 0, 2))
        verify_carriers(arcs, [nested] + [[]] * (n - 1), requests)
        verify_carriers(arcs + [(None, None)], [[]] * n + [nested], requests)
    # The second helper site is reached by the first bounded choice in
    # one instance. The other instance reaches the target immediately.
    arcs = [(0, 2), (1, 4), (3, 6), (5, 7)]
    tail = [1, 2, 5, 6, 7, 8]
    verify_carriers(arcs, [[], [3], [4], tail], [(0, 1)])
    verify_carriers(arcs, [[], [4], [3], tail], [(0, 1)])


def main():
    helper_examples()
    for p in (2, 3, 5):
        run([[1], [2, 3, 3], [3, 2, 1]], p)
        for n in range(2, 10):
            for _ in range(30):
                words = []
                for i in range(n):
                    w = [i + 1]
                    for _ in range(RNG.choice((1, 2, 2))):
                        j = RNG.choice([j + 1 for j in range(n) if j != i])
                        w.append(RNG.choice((-j, j)))
                    words.append(w)
                matrix = [
                    [(w.count(j) - w.count(-j)) % p for j in range(1, n + 1)]
                    for w in words
                ]
                if solve(matrix, p) is not None:
                    run(words, p)
    print(dict(sorted(STATS.items())))


if __name__ == "__main__":
    main()
