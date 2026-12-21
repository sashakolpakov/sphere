"""Check signed rank, orientations, and both possible endpoints at a double pivot."""

from collections import Counter, defaultdict
from fractions import Fraction
from random import Random

import verify_parallel_turns as turns
from verify_parallel_turns import pair, shrink

rng = Random(60229)
stats = Counter()


def rank(columns):
    basis = {}
    for values in columns:
        row = {i: Fraction(v) for i, v in values.items() if v}
        while row:
            p = min(row)
            if p not in basis:
                basis[p] = row
                break
            z = row[p] / basis[p][p]
            for i, y in basis[p].items():
                row[i] = row.get(i, 0) - z * y
                if not row[i]:
                    del row[i]
    return len(basis)


def reduce(links, cross, sites):
    a, c = links.copy(), cross.copy()
    mates = sites.copy()
    history = {p: col for col in turns.circuits(a, c) for p in col}
    sign = {}
    for p in links:
        while p not in sign:
            sign[p], sign[c[p]] = 1, -1
            p = a[c[p]]

    def defect():
        assert a.keys() == c.keys()
        columns = defaultdict(Counter)
        for p in a:
            for q in [a[p], c[p]]:
                assert sign[p] == -sign[q] and history[p] is history[q]
            assert mates[p[0]] == c[p][0]
            if p[0] < c[p][0]:
                columns[id(history[p])][p[0]] += sign[p]
        return len(mates) // 2 - rank(columns.values())

    initial = last = defect()
    seeds = 0
    fixed, marks, hidden, partners = {}, {}, {}, {}
    events, terminals = [], []
    double = {}

    def pivot(tag, p, q, slots):
        nonlocal seeds
        h, k = history[p], history[q]
        if len(k) < len(h):
            p, q, h, k = q, p, k, h
        if h is k:
            if sign[p] != sign[q]:
                seeds += 1
                if tag == "splice":
                    events.append(("seed", p, 0, slots))
                return set(), True
            stats["double " + tag] += 1
            events.append((tag, p, len(h), slots))
            double[p] = q
            return h, False
        events.append((tag, p, len(h), slots))
        if sign[p] == sign[q]:
            for x in k:
                sign[x] *= -1
        h = h | k
        for x in h:
            history[x] = h
        return set(), False

    while mates:
        by = {i: [p for p in a if p[0] == i] for i in mates}
        multi = [
            (i, j)
            for i in by
            for j, count in Counter(a[p][0] for p in by[i]).items()
            if i != j and count >= 2 and len(by[i]) == len(by[j]) == 3
        ]
        if multi:
            i, j = rng.choice(multi)
            x, y = [p for p in by[i] if a[p][0] == j][:2]
            p = next(u for u in by[i] if u not in (x, y))
            q = next(u for u in by[j] if u not in (a[x], a[y]))
            marks[i], marks[j] = [p, x, y], [q, a[x], a[y]]
            for u, v in zip(marks[i], marks[j]):
                pair(partners, u, v)
            blocks = marks[i] + marks[j]
            gone = set(blocks)
            if mates[i] == j:
                del mates[i], mates[j]
                terminals.append((i, j, True))
                a = shrink(a, gone, {p: q, q: p})
                c = {u: v for u, v in c.items() if u not in gone}
            else:
                dropped, _ = pivot("splice", p, q, blocks)
                left, right = mates.pop(i), mates.pop(j)
                mates[left], mates[right] = right, left
                hidden.update({u: partners[u] for u in blocks})
                a = shrink(a, gone | dropped, {p: q, q: p})
                c = shrink(c, gone | dropped, hidden)
        else:
            options = [
                i
                for i, ps in by.items()
                if len(ps) < 3 or any(a[p][0] == i for p in ps)
            ]
            i = rng.choice(options)
            j = mates.pop(i)
            del mates[j]
            ps = by[i]
            gone = set(ps + by[j])
            seeded = False
            if not ps:
                seeds += 1
                seeded = True
            elif len(ps) == 2:
                p, q = ps
                dropped, seeded = pivot("two", p, q, [p, q])
                gone |= dropped
                if not dropped:
                    pair(fixed, p, q)
                    pair(fixed, c[p], c[q])
            else:
                p = ps[0] if len(ps) == 1 else next(p for p in ps if a[p][0] != i)
                h = history[p]
                events.append(("one", p, len(h), [u for u in ps if u != p]))
                live = [u for u in by[j] if u not in h]
                if live:
                    pair(fixed, *live)
                gone |= h
            terminals.append((j, i, seeded))
            a = shrink(a, gone, fixed)
            c = {u: v for u, v in c.items() if u not in gone}
        new = defect()
        assert new <= last and new + seeds <= initial
        last = new
    assert turns.recover_parallel(links, fixed, marks) == partners
    return (hidden, terminals, events), double


def check(links, cross):
    sites = {p[0]: q[0] for p, q in cross.items()}
    chart, double = reduce(links, cross, sites)
    # Use the original anonymous paths. Cut the two special bypasses
    # of a double pivot and put its second copy on the destination list.
    old = turns.reduce_chart
    try:
        turns.reduce_chart = lambda *args: chart
        wires, initial, by, codes, targets, order, copy, _ = turns.encode(
            links, cross, (), sites
        )
    finally:
        turns.reduce_chart = old
    for p, q in double.items():
        for x in [p, q, copy[p], copy[q]]:
            del by[x]
        targets[copy[q]] = targets[copy[p]]
    masks = (
        range(1 << len(order))
        if len(order) <= 6
        else [rng.getrandbits(len(order)) for _ in range(16)]
    )
    for mask in masks:
        known = initial.copy()
        for j, p in enumerate(order):
            if mask >> j & 1:
                turns.put(known, p, copy[p], codes, targets)
        for p in reversed(order):
            if p in known:
                continue
            actual = {copy[p], copy[double.get(p, p)]}
            witness = list(turns.trace(wires, known, by, p, codes[p][0], targets))
            assert actual.intersection(witness)
            if copy[p] not in witness:
                stats["needed second destination"] += 1
            break
    known = initial.copy()
    for p in reversed(order):
        target = next(
            t
            for t in turns.trace(wires, known, by, p, codes[p][0], targets)
            if targets[t] is targets[copy[p]]
        )
        turns.put(known, p, target, codes, targets)
    assert {p: known[wires[known[p]]] for p in links} == cross


def main():
    for _ in range(1200):
        n = 2 * rng.randrange(2, 13)
        k = rng.choice([2, 3, 3])
        links, cross = {}, {}
        for i in range(n):
            pair(links, (i, 0), ((i + 1) % n, 1))
            if k == 3 and i % 2 == 0:
                pair(links, (i, 2), (i + 1, 2))
        order = rng.sample(range(n), n)
        for i, j in zip(order[::2], order[1::2]):
            for x, y in enumerate(rng.sample(range(k), k)):
                pair(cross, (i, x), (j, y))
        check(links, cross)
    assert all(
        stats[k] for k in ["double two", "double splice", "needed second destination"]
    )
    print(stats)


if __name__ == "__main__":
    main()
