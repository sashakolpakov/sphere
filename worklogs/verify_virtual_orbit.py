"""Check virtual contacts, reordering and marked recovery on the two orbit graphs."""

from collections import Counter, defaultdict
from itertools import combinations
from random import Random

from verify_acyclic_tree_bijections import chain, vertices
from verify_residue_complements import cycles
from verify_tight_chains import describe, path, recover, swap
from verify_two_hub_rotations import inv, mul, o, plane
from verify_two_orbit_closure import join_blocks


def quotient(rot, actual, old, new):
    """Take a forest in the component quotient, recording the contact paths."""
    v = vertices(rot)
    old_forest = []
    for i in sorted(old):
        a, b = v[i], v[actual[i]]
        if path(old_forest, a, b) is None:
            old_forest.append((a, b, i))
    forest = old_forest.copy()
    seen, virtual = set(), []
    for i in sorted(new):
        a, b = v[i], v[actual[i]]
        p = path(forest, a, b)
        if p is None:
            forest.append((a, b, i))
            continue
        cycle = {i, *(set(p) - old)}
        if seen & cycle:
            return None
        seen.update(cycle)
        last = i
        current = a
        for j in p:
            x, y = j, actual[j]
            if v[x] != current:
                x, y = y, x
            assert v[x] == current
            current = v[y]
            if j not in old:
                virtual.append((last, x, len(cycle)))
                last = y
        assert current == b
        virtual.append((last, actual[i], len(cycle)))
    return virtual, forest[len(old_forest) :]


def groups(slots, links):
    todo = set(slots)
    while todo:
        group = {min(todo)}
        while True:
            more = group | {
                i for x, y in links if x in group or y in group for i in (x, y)
            }
            if more == group:
                break
            group = more
        todo -= group
        yield group


def look(rotations, q, actual, old, new):
    records = [quotient(rot, actual, old, new) for rot in rotations]
    if any(z is None for z in records):
        return None
    slots = new | {actual[i] for i in new}
    links = [(x, q[x]) for x in slots]
    links += [(x, y) for chords, _ in records for x, y, _ in chords]
    return records if next(groups(slots, links)) == slots else None


def schedule(rotations, q, actual, old, batches, stats):
    active = set(old)
    layer = {i: 0 for i in old}
    forests = [quotient(rot, actual, set(), old)[1] for rot in rotations]
    output = defaultdict(list)
    verts = list(map(vertices, rotations))
    for new in batches:
        records = look(rotations, q, actual, active, new)
        assert records
        starters = []
        for s, (chords, _) in enumerate(records):
            for x, y, size in chords:
                p = path(forests[s], verts[s][x], verts[s][y])
                assert p is not None
                starters.append((max([0, *(layer[i] for i in p)]), s, x, y))
                stats["longest_cycle"] = max(stats["longest_cycle"], size)
        a, s, x, y = max(starters)
        h = a + 1
        for i in new:
            layer[i] = h
        for forest, (_, added) in zip(forests, records):
            forest.extend(added)
        output[h].append((new, (s, x, y), records))
        active.update(new)
    return output


def decode(rotations, q, actual, seeds, batches, stats):
    layers = schedule(rotations, q, actual, seeds, batches, stats)
    known = {}
    current = list(rotations)
    n = len(q) // 2

    def add(i, j):
        assert i not in known and j not in known and i < n <= j
        assert actual[i] == j
        known[i], known[j] = j, i
        for s in (0, 1):
            current[s] = swap(current[s], (i, j))

    for i in seeds:
        add(i, actual[i])
    marks = set(range(2 * n))
    stats["depth"] = max(stats["depth"], len(layers))
    for t in range(1, len(layers) + 1):
        layer = layers[t]
        slots = set().union(*(record[0] for record in layer))
        chosen = [start for _, start, _ in layer]
        remaining, long = [], [set(), set()]
        for s in (0, 1):
            # Check that the reordered quotient gives the original contacts.
            old = {i for i in known if i < n}
            expected = quotient(rotations[s], actual, old, slots)[0]
            before = [e for _, _, records in layer for e in records[s][0]]
            canon = lambda es: {(min(x, y), max(x, y), d) for x, y, d in es}
            assert canon(before) == canon(expected)
            for x, y, d in before:
                remaining.append((s, x, y))
                if d >= 3:
                    long[s].update((x, y))
        working, reached, links = list(current), set(), []
        while chosen:
            got = []
            for s, p in enumerate(working):
                todo = [(x, y) for a, x, y in chosen if a == s]
                for z in cycles(p):
                    use = [e for e in todo if e[0] in z]
                    if not marks.intersection(z):
                        assert not use
                        continue
                    record = describe(z, use, marks, stats)
                    got.extend((s, x, y) for x, y in recover(z, record))
            assert len(got) == len(chosen)
            for e in chosen:
                remaining.remove(e)
            fresh = set()
            for s, x, y in got:
                working[s] = swap(working[s], (x, y))
                links.append((s, x, y))
                fresh.update((x, y, q[x], q[y]))
            marks = fresh - reached
            reached.update(fresh)
            chosen = [e for e in remaining if marks.intersection(e[1:])]
        assert not remaining
        graph = [(x, q[x]) for x in reached] + [(x, y) for _, x, y in links]
        targets = {frozenset(z) for z, _, _ in layer}
        for block in groups(reached, graph):
            left = frozenset(i for i in block if i < n)
            targets.remove(left)
            if len(left) > 2:
                stats["large_batch"] += 1
            # Seed only assignments touching a long cycle. Without any
            # such assignment, one starting image suffices.
            pins = (block & (long[0] | long[1])) or {min(block)}
            result = {i: actual[i] for i in pins}
            adj = defaultdict(list)
            for x in block:
                adj[x].append(q)
            for s in (0, 1):
                virtual = {x: x for x in block}
                for a, x, y in links:
                    if a == s and x in block:
                        virtual[x], virtual[y] = y, x
                for x in block - long[s]:
                    adj[x].append(virtual)
            assert set(result.values()) <= block, (
                links,
                block,
                result,
                reached,
                targets,
            )
            todo = list(result)
            for x in todo:
                assert result[x] == actual[x]
                for perm in adj[x]:
                    y, z = perm[x], perm[result[x]]
                    if y not in result:
                        result[y] = z
                        todo.append(y)
                    assert result[y] == z
            assert set(result) == block
            for i in left:
                add(i, result[i])
        assert not targets
        marks = reached
    assert tuple(known[i] for i in range(2 * n)) == actual
    stats["decodings"] += 1


def check(P, R, Q, rng, stats):
    n = len(P)
    b = tuple(rng.sample(range(n), n))
    W = mul(b, R, inv(b))
    J = mul(b, Q, inv(b))
    rotations = [
        x + tuple(n + i for i in inv(y)) for x, y in ((P, W), (mul(P, Q), mul(W, J)))
    ]
    q = Q + tuple(n + i for i in J)
    actual = tuple(n + j for j in b) + inv(b)
    for bound in (1, 3):
        pairs = [set(pair) for pair in cycles(Q)]
        rng.shuffle(pairs)
        seeds = set()
        # Find a sequence, restarting the scan after adding a seed.
        while True:
            left = pairs.copy()
            used = seeds.copy()
            batches = []
            while left:
                move = None
                for size in range(min(len(left), bound), 0, -1):
                    for sub in combinations(left, size):
                        new = set.union(*sub)
                        records = look(rotations, q, actual, used, new)
                        if records:
                            move = sub
                            if size == 1 and not any(
                                d == 1 for es, _ in records for _, _, d in es
                            ):
                                stats["crossed_only"] += 1
                            break
                    if move:
                        break
                if not move:
                    break
                for pair in move:
                    left.remove(pair)
                used.update(new)
                batches.append(new)
            if not left:
                break
            seeds.update(left[0])
            pairs.remove(left[0])
        decode(rotations, q, actual, seeds, batches, stats)


def crossed_witness(stats):
    from verify_two_orbit_closure import analyze, closure

    P = (3, 2, 8, 4, 6, 7, 0, 5, 1, 9)
    R = (5, 2, 6, 4, 7, 9, 1, 3, 0, 8)
    Q = tuple(i ^ 1 for i in range(10))
    for x, y in ((P, R), (P, Q), (R, Q), (mul(P, Q), mul(R, Q))):
        assert plane(x, y) and o(x, y) == 1
    rotations = [
        x + tuple(10 + j for j in inv(y)) for x, y in ((P, R), (mul(P, Q), mul(R, Q)))
    ]
    q = tuple(i ^ 1 for i in range(20))
    actual = tuple((i + 10) % 20 for i in range(20))
    seeds = {6, 7, 8, 9}
    new = {0, 1}
    _, moves = analyze(P, R, Q)
    assert not moves[24] and closure(moves, 25) == 31
    records = look(rotations, q, actual, seeds, new)
    assert records and all(d == 2 for es, _ in records for _, _, d in es)
    stats["crossed_only"] += 1
    decode(rotations, q, actual, seeds, [new, {2, 3}, {4, 5}], stats)


def main():
    rng, stats = Random(7321829), Counter()
    crossed_witness(stats)
    for m in range(2, 9):
        check(*chain(m), rng, stats)
        n = 2 * m
        for _ in range(1200):
            p = list(range(1, n)) + [0]
            r = p.copy()
            free = list(range(n))
            for _ in range(m):
                j = rng.randrange(len(free) - 1)
                x, y = free[j : j + 2]
                del free[j : j + 2]
                z = rng.choice([p, r])
                z[x], z[y] = z[y], z[x]
            q = list(range(n))
            seq = rng.sample(q, n)
            for x, y in zip(seq[::2], seq[1::2]):
                q[x], q[y] = y, x
            P, R, Q = map(tuple, (p, r, q))
            if all(
                plane(x, y) and o(x, y) == 1
                for x, y in ((P, Q), (R, Q), (mul(P, Q), mul(R, Q)))
            ):
                check(P, R, Q, rng, stats)
    for t in (1, 2):
        check(*join_blocks(t), rng, stats)
    print("Virtual contacts", stats)
    assert (
        stats["crossed_only"] and stats["large_batch"] and stats["longest_cycle"] >= 4
    )


if __name__ == "__main__":
    main()
