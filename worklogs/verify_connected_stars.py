"""Dynamic components for the signed batch queries on registered ports.

Run python3 -B worklogs/verify_connected_stars.py
"""

from collections import Counter, defaultdict
from itertools import product
from random import Random


def rank(rows, prime=5):
    pivots = {}
    for vec in rows:
        row = [x % prime for x in vec]
        for i in range(len(row)):
            x = row[i]
            if not x:
                continue
            if i not in pivots:
                pivots[i] = [(y * pow(x, -1, prime)) % prime for y in row]
                break
            row = [(y - x * z) % prime for y, z in zip(row, pivots[i])]
    return len(pivots)


def chain(size, fixed=False, signed=False):
    rows, batches = [], []
    for step in range(size):
        start = len(rows)
        old = 1 if fixed or step == 0 else (2 * step if signed else 1 + 3 * step)
        a = start + 2
        if signed:
            # b=0 and a=-old. The discarded b ports must be separated.
            b = a + 1
            rows.extend([(old, a, b), (old, a, -b)])
        else:
            b, z = a + 1, a + 2
            rows.extend([(old, a, b), (old, b, z), (old, z, a)])
        batches.append((list(range(start, len(rows))), set(range(a, len(rows) + 2))))
    last = 1 if fixed else len(rows) + 1
    if signed:
        last -= 1
    support = {1}
    for i in range(size):
        if signed:
            support.add(2 * i + 2)
        else:
            support.update((3 * i + 2, 3 * i + 3, 3 * i + 4))
    batches.append(([len(rows)], support))
    rows.append((last, last, last))
    return rows, batches, signed


def check(data, rng, stats):
    rows, batches, signed = data
    n = len(rows)
    ids = set(range(n))
    group = {i: j for j, (b, _) in enumerate(batches) for i in b}
    seeds = ids - group.keys()
    occurrences = defaultdict(list)
    colour = {}
    special = defaultdict(set)
    stars = defaultdict(list)
    polarity = {}
    for i, row in enumerate(rows):
        for k, z in enumerate(row):
            incoming = (i, int(z < 0), k)
            outgoing = (i, 1 - incoming[1], k)
            occurrences[abs(z)].append((incoming, outgoing))
            for x in (incoming, outgoing):
                colour[x] = abs(z)
                polarity[x] = 1 if x == incoming else -1
                if i in group:
                    # Earlier signed rows put dropped slots in their own star.
                    star = int(signed and i < n - 1 and k == 2)
                    stars[x[:2], star].append(x)
                    if abs(z) in batches[group[i]][1]:
                        special[x[:2]].add(x)
    fixed = {}
    for occ in occurrences.values():
        rng.shuffle(occ)
        for prev, cur in zip(occ[-1:] + occ[:-1], occ):
            x, y = prev[1], cur[0]
            assert x != y and x not in fixed and y not in fixed
            fixed[x] = y
            fixed[y] = x
    assert len(fixed) == len(colour)

    def through(x):
        i, s, k = x
        return i, 1 - s, k

    # Trace the input signed circuits again, independently of the rows.
    unseen = set(fixed)
    measured = Counter()
    while unseen:
        x = next(iter(unseen))
        if polarity[x] < 0:
            x = through(x)
        start = x
        symbol = colour[x]
        while x in unseen:
            y = through(x)
            assert polarity[x] == 1 and colour[x] == symbol == colour[y]
            unseen.remove(x)
            unseen.remove(y)
            measured[symbol] += 1
            x = fixed[y]
        assert x == start
    assert measured == Counter({i: len(v) for i, v in occurrences.items()})

    def inflow(ports, support):
        cnt = Counter()
        for x in ports:
            cnt[colour[x]] += polarity[x]
        return [cnt[h] for h in support]

    def source(i):
        return [(i, 0, k) for k in range(len(rows[i]))]

    tags = {}
    for j, (batch, support) in enumerate(batches):
        mass = sum(measured[h] for h in support)
        m = 1 << (mass.bit_length() - 1)
        earlier, forbidden = [], set()
        for ((i, _), _), ports in stars.items():
            if group[i] >= j:
                continue
            use = [colour[x] in support for x in ports]
            assert all(use) or not any(use)
            if all(use):
                earlier.append(inflow(ports, support))
                if tags[i][0] == m:
                    forbidden.add(tags[i][1])
        extra = [inflow(source(i), support) for i in batch]
        assert rank(earlier + extra) == rank(earlier) + len(batch)
        tag = next(k for k in range(4 * m + 1) if k not in forbidden)
        stats["nonzero routing colours"] += int(tag > 0)
        for i in batch:
            tags[i] = (m, tag)
            assert all(special[i, s] for s in range(2))
    all_tags = set(tags.values())
    target = set(tags)
    matrix = [inflow(source(i), occurrences) for i in ids]
    assert rank(matrix) == len(occurrences)
    if not seeds and not signed and n > 4 and len(occurrences[1]) == n + 2:
        assert n - rank(matrix, 2) == (n - 1) // 3

    def candidates(installed):
        found = defaultdict(set)
        remaining = target - installed
        for tag in all_tags:
            current = {i for i in remaining if tags[i] == tag}
            if not current:
                continue
            m = tag[0]
            adj = {x: [y] for x, y in fixed.items()}
            for x in fixed:
                if x[0] in installed:
                    adj[x].append(through(x))
                elif x[0] in current:
                    active = special[x[:2]]
                    if x in active:
                        adj[x].extend(active)
                else:
                    k = int(signed and x[0] < n - 1 and x[2] == 2)
                    adj[x].extend(stars[x[:2], k])
            seen = set()
            for i in sorted(current):
                x = next(iter(special[i, 0]))
                if x in seen:
                    continue
                todo = [x]
                seen.add(x)
                for y in todo:
                    for z in adj[y]:
                        if z not in seen:
                            seen.add(z)
                            todo.append(z)
                if len(todo) > 4 * m:
                    stats["giant skips"] += 1
                    continue
                ends = {y[:2] for y in todo if y[0] in current and y in special[y[:2]]}
                for a, b in product(
                    [i for i, s in ends if not s], [i for i, s in ends if s]
                ):
                    found[a].add(b)
        if remaining:
            latest = max(group[i] for i in remaining)
            assert all(i in found[i] for i in remaining if group[i] == latest)
        stats["states"] += 1
        return {i: found[i] for i in remaining}

    if len(target) <= 10:
        for mask in range(1 << len(target)):
            candidates(
                seeds | {i for k, i in enumerate(sorted(target)) if mask & (1 << k)}
            )
    else:
        for _ in range(50):
            candidates(seeds | {i for i in target if rng.randrange(2)})

    # Ideal run and changes when one missing registration is installed.
    order = list(target)
    rng.shuffle(order)
    installed = set(seeds)
    conflicts = defaultdict(set)
    sequence = []
    previous = None
    while installed != ids:
        result = candidates(installed)
        if previous is not None:
            changes = Counter()
            for i in target:
                changes[tags[i]] += len(result.get(i, set()) ^ previous.get(i, set()))
            for (m, _), value in changes.items():
                assert value <= 2 * len(rows[sequence[-1]]) * 2 * (4 * m) ** 2
        for i, js in result.items():
            for j in js - {i}:
                conflicts[i].add(j)
                conflicts[j].add(i)
                stats["false candidates"] += 1
        i = next(i for i in order if i in result and i in result[i])
        installed.add(i)
        sequence.append(i)
        previous = result
    marks = {}
    for i in order:
        used = {marks[j] for j in conflicts[i] if j in marks}
        marks[i] = next(k for k in range(n + 1) if k not in used)
    installed = set(seeds)
    for expected in sequence:
        result = candidates(installed)
        i = next(
            i
            for i in order
            if i in result and any(marks[i] == marks[j] for j in result[i])
        )
        assert {j for j in result[i] if marks[i] == marks[j]} == {i} == {expected}
        installed.add(i)
    stats["tables"] += 1


def main():
    rng = Random(2604)
    stats = Counter()
    for size in (1, 2, 3, 8, 18):
        for fixed, signed in ((False, False), (True, False), (False, True)):
            check(chain(size, fixed, signed), rng, stats)
    # The first batch leaves a two-dimensional space in a single history.
    rows = [(1, 2, 3), (1, 3, 4), (1, 1, 1), (3, 3, 3)]
    for _ in range(8):
        check(
            (rows, [([0, 1], {1, 2, 3, 4}), ([2, 3], {1, 2, 3, 4})], False), rng, stats
        )
        # Same signed table, one seed and three same-mass batches.
        check((rows, [([i], {1, 2, 3, 4}) for i in range(3)], False), rng, stats)
    # Later missing sites join the early tags to a large component.
    # When only the early sites are missing all their queries are small.
    for count in (3, 10):
        rows = [(i + 2, 1, 1) for i in range(count)]
        rows += [(i + 2, i + count + 2, 1) for i in range(count)]
        rows.append((1, 1, 1))
        batches = [([i], {i + 2}) for i in range(count)]
        batches.append(
            (list(range(count, 2 * count + 1)), set(range(1, 2 * count + 2)))
        )
        check((rows, batches, False), rng, stats)
    assert all(
        stats[k]
        for k in (
            "nonzero routing colours",
            "false candidates",
            "states",
            "giant skips",
        )
    )
    print(dict(stats))


if __name__ == "__main__":
    main()
