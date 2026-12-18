"""Exercise the 9/(4d) recovery proof and decode three-ended ports."""

from collections import Counter
from fractions import Fraction as F
from random import Random

from verify_flag_cofactor_deletions import colour, inverse


def credit(d):
    return min(F(1), F(9, 4 * d))


def step(a, stats):
    """Return designated rows, incident columns, output and seed flags."""
    n = len(a)
    support = [{j for j, v in enumerate(r) if v} for r in a]
    deg = list(map(len, support))
    low = min(range(n), key=deg.__getitem__)
    if deg[low] <= 2:
        stats[f"degree {deg[low]}"] += 1
        return [low], sorted(support[low]), deg[low] == 2, False
    inv = inverse(a)
    delta = [credit(d - 1) - credit(d) for d in deg]
    threshold = [min(F(3, 4), credit(d - 1)) for d in deg]
    assert all(d * x == t for d, x, t in zip(deg, delta, threshold))
    for j in range(n):
        total = sum(delta[i] for i in range(n) if a[i][j])
        rows = [i for i, v in enumerate(inv[j]) if v]
        if total < min(threshold[i] for i in rows):
            continue
        for i in rows:
            if total >= credit(deg[i] - bool(a[i][j])):
                stats["seed"] += 1
                stats["off support"] += int(not a[i][j])
                return [i], [j], False, True
        assert F(3, 4) <= total < 1
        assert 2 <= len(rows) <= 3
        assert all(deg[i] == 3 and a[i][j] for i in rows)
        x = sorted(set.union(*(support[i] for i in rows)) - {j})
        s = len(rows)
        assert len(x) in (s - 1, s)
        stats[f"local {s}/{len(x)}"] += 1
        return rows, [j, *x], len(x) == s, False
    raise AssertionError("no matching option")


def eliminate(cols, rows, mass, cap, stats):
    def project():
        return [[c[r] for c in cols] for r in rows]

    def potential():
        return sum(credit(sum(map(bool, r))) for r in project())

    def size(group):
        return sum(mass[j] for j in group)

    initial = potential()
    packages, targets, extra = [], [], 0
    hist = [{j} for j in range(len(cols))]
    while rows:
        a = project()
        assert inverse(a)
        old = potential()
        which, use, merge, seed = step(a, stats)
        large = {j for j in use if size(hist[j]) > cap}
        small = set().union(*(hist[j] for j in use if j not in large))
        omit = None
        if merge:
            choices = use[1:] if len(which) > 1 else use
            omit = max(choices, key=lambda j: size(hist[j]))
        if seed:
            assert len(which) == len(use) == 1 and not merge
        else:
            take = [j for j in use if j != omit]
            inv = inverse([[a[i][j] for j in take] for i in which])
            assert inv
            witnesses = [
                [
                    sum(x * v for x, v in zip(weights, vals))
                    for vals in zip(*(cols[j] for j in take))
                ]
                for weights in zip(*inv)
            ]
            for i, w in zip(which, witnesses):
                assert all(w[rows[r]] == (r == i) for r in which)
                if large - {omit}:
                    extra += 1
                else:
                    targets.append((rows[i], small))
            if merge:
                m = [
                    v - sum(a[i][omit] * x for i, x in zip(which, vals))
                    for v, vals in zip(cols[omit], zip(*witnesses))
                ]
                assert all(not m[rows[i]] for i in which)
                cols[omit] = m
                carry = [
                    j
                    for j in use
                    if not (len(which) > 1 and j == use[0] and j in large)
                ]
                hist[omit] = set.union(*(hist[j] for j in carry))
        if small and (not merge or size(hist[omit]) > cap):
            packages.append(small)
        for i in sorted(which, reverse=True):
            rows.pop(i)
        for j in sorted(set(use) - {omit}, reverse=True):
            cols.pop(j)
            hist.pop(j)
        assert potential() + (0 if seed else len(which)) >= old
    assert len(targets) + extra >= initial
    assert extra * cap <= 6 * sum(mass)
    assert all(size(p) <= 4 * cap for p in packages)
    assert sum(map(len, packages)) == len(set().union(*packages))
    stats["exceptional seeds"] += extra
    stats["matrices"] += 1
    return [
        (r, next(i for i, p in enumerate(packages) if t <= p)) for r, t in targets
    ], packages


def decode(strand, mate, circuits, targets, packs, stats):
    # Slots 3i,3i+1,3i+2 belong to port i. The true pairs are
    # (2j,2j+1) here only to generate and verify the record.
    spots = {i: {x // 3 for c in p for x in circuits[c]} for i, p in enumerate(packs)}
    tags = colour(spots)
    names = colour(
        {v: {i for i, s in spots.items() if v in s} for v in range(len(mate) // 3)}
    )
    labels = {x: tags[i] for i, p in enumerate(packs) for c in p for x in circuits[c]}
    pending = {2 * r: (tags[p], names[2 * r + 1]) for r, p in targets}
    installed = {x: y for x, y in mate.items() if 2 * (x // 6) not in pending}
    while pending:
        for src, (tag, target) in pending.items():
            stack = [3 * src + i for i in range(3) if labels.get(3 * src + i) == tag]
            seen = set()
            while stack:
                x = stack.pop()
                if x in seen:
                    continue
                seen.add(x)
                stack.append(strand[x])
                if x in installed:
                    stack.append(installed[x])
                stack.extend(
                    i for i in range(x // 3 * 3, x // 3 * 3 + 3) if labels.get(i) == tag
                )
            found = {x // 3 for x in seen if names[x // 3] == target}
            if found:
                assert found == {src + 1}
                for x in range(3 * src, 3 * src + 3):
                    y = mate[x]
                    assert y // 3 in found
                    installed[x], installed[y] = y, x
                del pending[src]
                stats["decoded"] += 1
                break
        else:
            raise AssertionError("decoder stalled")
    assert installed == mate


def independent(vectors):
    pivots = {}
    for k, v in enumerate(vectors):
        v = list(map(F, v))
        for i in range(len(v)):
            if not v[i]:
                continue
            if i in pivots:
                v = [x - v[i] * y for x, y in zip(v, pivots[i][0])]
            else:
                pivots[i] = ([x / v[i] for x in v], k)
                break
    return [k for _, k in pivots.values()]


def trial(n, rng, stats, cap):
    mate = {}
    for i in range(n):
        for j, k in enumerate(rng.sample(range(3), 3)):
            x, y = 6 * i + j, 6 * i + 3 + k
            mate[x], mate[y] = y, x
    # Make circuits of random signed triple occurrences.
    ends = [i for i in range(6 * n) if i % 6 < 3]
    rng.shuffle(ends)
    columns, circuits, strand = [], [], {}
    while ends:
        length = min(len(ends), rng.choice([1, 2, 3, 3, 4, 5]))
        darts = [ends.pop() for _ in range(length)]
        darts = [x if rng.randrange(2) else mate[x] for x in darts]
        v = [0] * n
        for x, y in zip(darts, darts[1:] + darts[:1]):
            v[x // 6] += 1 if x % 6 < 3 else -1
            strand[mate[x]], strand[y] = y, mate[x]
        columns.append(v)
        circuits.append(set(darts) | {mate[x] for x in darts})
    chosen = independent(columns)
    if not chosen:
        return
    cols = [columns[i] for i in chosen]
    rows = independent(list(zip(*cols)))
    assert len(cols) == len(rows)
    circuits = [circuits[i] for i in chosen]
    targets, packs = eliminate(cols, rows, [len(c) // 2 for c in circuits], cap, stats)
    decode(strand, mate, circuits, targets, packs, stats)


if __name__ == "__main__":
    stats = Counter()
    rng = Random(32179)
    for a in (
        [[1, 1, 1], [-1, 1, 1], [1, 1, -1]],
        [[1, 1, 1], [1, 1, -2], [1, -2, 1]],
        [[1, 1, -1, 0], [1, 0, 1, -1], [1, -1, 0, 1], [0, 1, 1, 1]],
        [[int(i != j) for j in range(4)] for i in range(4)],
    ):
        eliminate(list(zip(*a)), list(range(len(a))), [1] * len(a), 2, stats)
    for n in range(4, 18):
        for cap in (1, 2, 6, 16, 60):
            trial(n, rng, stats, cap)
    print(dict(stats))
    assert all(
        stats[k]
        for k in (
            "decoded",
            "local 2/2",
            "local 3/2",
            "local 3/3",
            "off support",
            "exceptional seeds",
        )
    )
