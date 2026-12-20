"""Two registrations from carried orders, including nested turn loops."""

import itertools
from collections import defaultdict
from random import Random


def cyclic(row):
    j = row.index(min(row))
    return row[j:] + row[:j]


def parts(rotation, *edges):
    out = {}
    for root in rotation:
        if root in out:
            continue
        stack = [root]
        for u in stack:
            if u in out:
                continue
            out[u] = root
            stack.extend(e[u] for e in (rotation, *edges) if u in e)
    return out


def example(packs, size, branch):
    # In each pack use all root paths. Their first edge is common.
    # Compare the longest or the second path to every other path.
    # Comparisons between adjacent packs connect the centres.
    paths, comparisons = {}, []
    n = size * packs
    for r in range(0, n, size):
        centre = r + (1 if branch else size - 1)
        for i in range(r, r + size):
            paths[i] = [r, i] if branch and i > r else list(range(r, i + 1))
            if i != centre:
                comparisons.append((centre, i))
        if r:
            comparisons.append((centre - size, centre))
    root = 1 if branch else size - 1
    helpers = {i: i + n for i in range(n) if i % 3 == 0}
    orders, triples = defaultdict(list), defaultdict(list)
    words, templates, starts, stops = [], {}, set(), set()
    original_starts, original_stops = set(), set()
    turns, cuts, mates, roles = {}, set(), {}, {}
    labels = []

    def occurrence(i):
        t = 2 * len(labels)
        labels.append(i)
        mates[t], mates[t + 1] = t + 1, t
        return [t, t + 1]

    def piece(i):
        seq = []
        for x in paths[i]:
            y = helpers.get(x, x)
            if x % 2 == 0:
                # Replace x by x x^-1 x. Sort the three columns
                # forward/backward/forward to nest the two sets of loops.
                a, b, c = (occurrence(y) for _ in range(3))
                triples[y].append((a[0], b[0], c[0]))
                seq.extend(a + b[::-1] + c)
            else:
                a = occurrence(y)
                orders[y].append(a[0])
                seq.extend(a)
        roles[seq[0]], roles[seq[-1]] = 0, 1
        templates[seq[0]], templates[seq[-1]] = i, i
        cuts.update((seq[0], seq[-1]))
        for a, b in ((seq[0], seq[-1]), (seq[-1], seq[0])):
            expected[a] = b
        return seq

    expected = {}
    first = piece(root)
    words.append(first)
    starts.add(first[-1])
    stops.add(first[0])
    for i, j in comparisons:
        a, b = piece(i), piece(j)[::-1]
        words.append(a + b)
        starts.add(b[-1])
        stops.add(b[0])
    for i, cols in triples.items():
        orders[i] = (
            [a for a, _, _ in cols]
            + [b for _, b, _ in cols[::-1]]
            + [c for _, _, c in cols]
        )
    for i, y in helpers.items():
        a, b = occurrence(i), occurrence(y)
        orders[i].append(a[0])
        orders[y].append(b[0])
        words.append(a + b[::-1])
        original_starts.add(b[0])
        original_stops.add(b[1])
    for w in words:
        for j in range(1, len(w), 2):
            a, b = w[j], w[(j + 1) % len(w)]
            turns[a], turns[b] = b, a
    rot = {}
    for row in orders.values():
        for i, b in enumerate(row):
            a = row[i - 1]
            rot[a], rot[b + 1] = b, a + 1
    assert len(set(parts(rot, turns).values())) == 1
    face = {u: rot[turns[u]] for u in turns}
    assert len(set(parts(face).values())) + 2 * len(orders) == 2 + len(labels)
    inner = {u: v for u, v in turns.items() if u not in cuts}
    forest = [(orders[i][0], orders[i][0] + 1) for i in range(n)]
    return (
        rot,
        turns,
        inner,
        mates,
        roles,
        templates,
        starts,
        stops,
        expected,
        forest,
        original_starts,
        original_stops,
    )


def code_orders(rot, inner, mates, roles):
    pole = parts(rot)

    def ordered(ports):
        root = min(ports)
        row = [root]
        while rot[row[-1]] != root:
            row.append(rot[row[-1]])
        return [u for u in row if u in ports]

    charge = 0

    def encode(ids, here):
        nonlocal charge
        charge += len(ids)
        incoming = {i: mates[here[i]] for i in ids}
        arrivals = ids[::-1]
        assert cyclic([incoming[i] for i in arrivals]) == ordered(
            set(incoming.values())
        )
        dest = {i: inner[x] for i, x in incoming.items() if x in inner}
        groups = defaultdict(list)
        loop = []
        for i in arrivals:
            if i in dest:
                if pole[dest[i]] == pole[incoming[i]]:
                    loop.append(i)
                else:
                    groups[pole[dest[i]]].append(i)
        shape = [
            tuple(arrivals.index(i) for i in members) for members in groups.values()
        ]
        for block in shape:
            for a, b in itertools.pairwise(block):
                for other in shape:
                    inside = [a < k < b for k in other]
                    assert not any(inside) or all(inside)
        children = [encode(row[::-1], dest) for row in groups.values()]
        mask = brackets = None
        if loop:
            ins = {incoming[i]: i for i in loop}
            all_ports = set(ins) | {dest[i] for i in loop}
            assert len(all_ports) == 2 * len(loop)
            line = ordered(all_ports)
            j = line.index(incoming[loop[0]])
            line = line[j:] + line[:j]
            assert [ins[u] for u in line if u in ins] == loop
            mask = [u in ins for u in line]
            brackets = [line.index(inner[u]) > j for j, u in enumerate(line)]
            lookup = {dest[i]: i for i in loop}
            children.append(encode([lookup[u] for u in line if u in lookup], dest))
        return shape, [arrivals.index(i) for i in loop], mask, brackets, children

    outputs = {}

    def decode(ids, data):
        shape, loop, mask, brackets, children = data
        ids = ids[::-1]
        held = set(loop).union(*map(set, shape))
        ends = [v for j, v in enumerate(ids) if j not in held]
        for i in ends:
            outputs[i] = ends
        for block, child in zip(shape, children):
            decode([ids[j] for j in block[::-1]], child)
        if loop:
            stack, pairs = [], {}
            for j, opening in enumerate(brackets):
                if opening:
                    stack.append(j)
                else:
                    h = stack.pop()
                    pairs[h], pairs[j] = j, h
            it = iter([ids[j] for j in loop])
            known = {j: next(it) for j, f in enumerate(mask) if f}
            decode([known[pairs[j]] for j, f in enumerate(mask) if not f], children[-1])

    buckets = defaultdict(set)
    for u, role in roles.items():
        buckets[pole[u], role].add(u)
    for ports in buckets.values():
        ids = ordered(ports)
        decode(ids, encode(ids, {i: i for i in ids}))
    return outputs, ordered, charge


def scan(turn, known, starts, stops, install):
    pending = set(starts)
    while pending:
        old = len(pending)
        for u in sorted(pending):
            v = turn[u]
            while v not in stops and v in known:
                v = turn[known[v]]
            if v in stops:
                install(u, v)
                pending.remove(u)
        assert len(pending) < old


def verify(data, rng):
    (
        rot,
        turns,
        inner,
        mates,
        roles,
        templates,
        starts,
        stops,
        expected,
        forest,
        oldstarts,
        oldstops,
    ) = data
    carried, ordered, charge = code_orders(rot, inner, mates, roles)
    assert charge == len(rot) - 4 * len(oldstarts)
    assert len({tuple(row) for row in carried.values()}) == 2 * len(
        set(templates.values())
    )
    abstract = {}

    def add(u, v):
        if roles[u]:
            u, v = v, u
        a, b = carried[u], ordered(set(carried[v]))
        assert len(a) == len(b)
        shift = b.index(v) - a.index(u)
        for j, x in enumerate(a):
            y = b[(j + shift) % len(a)]
            abstract[x], abstract[y] = y, x

    scan(turns, abstract, starts, stops, add)
    assert abstract == expected

    # Independent anonymous second copy with only uncut turns.
    ports = list(rot)
    rng.shuffle(ports)
    rename = dict(zip(rot, ports))

    def renamed(edge):
        return {rename[u]: rename[v] for u, v in edge.items()}

    r, t = renamed(rot), renamed(inner)
    back = {v: u for u, v in r.items()}
    physical = {}

    def install(u, v):
        while u not in physical:
            physical[u], physical[v] = v, u
            u, v = r[u], back[v]
        assert physical[u] == v

    for u, v in forest:
        install(rename[u], rename[v])
    scan(
        t,
        physical,
        set(map(rename.get, oldstarts)),
        set(map(rename.get, oldstops)),
        install,
    )
    assert physical == renamed(mates)
    through = {}
    for u in r.keys() - t.keys():
        x = physical[u]
        while x in t:
            x = physical[t[x]]
        through[u] = x
    match = {}
    for root in set(parts(rot, inner, abstract).values()):
        queue = [(root, rename[root])]
        for u, v in queue:
            if u in match:
                assert match[u] == v
                continue
            match[u] = v
            queue.append((rot[u], r[v]))
            queue.append((inner[u], t[v]) if u in inner else (abstract[u], through[v]))
    assert match == rename


def main():
    rng = Random(7091)
    for packs in (1, 2, 5):
        for size in (3, 5, 9, 15):
            for branch in (False, True):
                verify(example(packs, size, branch), rng)
    print(
        "Verified carried orders, nested loop turns, witness scans and forest alignment."
    )


if __name__ == "__main__":
    main()
