"""Round-trip the two chart anchors, offsets and small class restrictions."""

from collections import Counter, deque
from random import Random

from verify_residue_complements import cycles, inv, mul
from verify_signed_dual_pair import cycle_names, disjoint
from verify_stopping_h import linear, wheel


def opposite(i, n):
    return (i + n) % (2 * n)


def closure(p, v, d, erased, exceptions):
    # Independent fixed-point check with all eligible pairs.
    n = len(p)
    parts = list(range(2 * n))

    def join(i, j):
        a, b = parts[i], parts[j]
        if a == b:
            return
        parts[:] = [a if z == b else z for z in parts]

    for i, j in enumerate(disjoint(p, v)):
        join(i, j)
    for i in erased:
        join(i, i + n)
    for row in exceptions:
        for k in (0, n):
            for i in row:
                join(i + k, row[0] + k)
    while True:
        old = len(set(parts))
        for row in cycles(d):
            if row[0] in erased:
                continue
            for k in (0, n):
                for i in row:
                    for j in row:
                        if parts[i + k] == parts[j + k]:
                            join(i + n - k, j + n - k)
        if len(set(parts)) == old:
            return old == 1


def codec(inputs, recording, stats, truth=None):
    """The decoder receives only inputs and recording."""
    p, v, erased, exceptions, anon, stars, across, L, b = inputs
    n = len(p)

    def symbol(tag, encoder):
        if truth is None:
            name, z = recording.popleft()
            assert name == tag
            return z
        z = encoder()
        recording.append((tag, z))
        stats[tag] += 1
        return z

    free = set(range(n)) - erased - {i for row in exceptions for i in row}
    queue = deque((i, j, "arrow") for i, j in enumerate(disjoint(p, v)))
    queue.extend((i, n + i, "erased") for i in sorted(erased))
    for row in exceptions:
        for k in (0, n):
            queue.extend((row[0] + k, i + k, "exception") for i in row[1:])
    members = [{i} for i in range(2 * n)]
    images = {}
    trees = [[] for i in range(2 * n)]
    rep = {i: i for i in range(2 * n) if i % n in free}
    starname = cycle_names(stars)

    def implied(left, right, lookup):
        a = {starname[lookup[i]]: i for i in left}
        c = {starname[lookup[i]]: i for i in right}
        return sorted((a[k], c[k]) for k in a.keys() & c.keys())

    anchors = 0
    pairs = 0
    arrows = (anon, inv(anon))
    turns = (stars, inv(stars))
    while queue:
        i, j, kind = queue.popleft()
        a, c = members[i], members[j]
        if a is c:
            continue
        joint = a | c
        for w in joint:
            members[w] = joint

        def offset(i=i, j=j):
            x = truth[i]
            for h in range(b):
                if x == truth[j]:
                    return h
                x = stars[x]
            raise AssertionError

        shift = symbol(kind, offset) if kind in ("fold", "exception") else 0
        assert 0 <= shift < b
        trees[i].append((j, kind, shift, 0))
        trees[j].append((i, kind, shift, 1))
        left = {rep[z] for z in a if z in rep}
        right = {rep[z] for z in c if z in rep}
        if len(joint) >= L:
            if i not in images and j not in images:
                root = min(joint)
                images[root] = symbol("anchor", lambda root=root: truth[root])
                anchors += 1
            else:
                root = i if i in images else j
            reached = {root}
            active = [root]
            for r in active:
                for z, label, h, reverse in trees[r]:
                    if z in reached:
                        continue
                    reached.add(z)
                    active.append(z)
                    y = images[r]
                    if label == "arrow":
                        y = arrows[reverse][y]
                    elif label == "erased":
                        y = across[y]
                    else:
                        for _ in range(h):
                            y = turns[reverse][y]
                    assert images.setdefault(z, y) == y
            assert reached == joint
            matches = implied(left, right, images)
        else:
            order = sorted(joint)

            def local(order=order, left=left, right=right):
                return [
                    (order.index(u), order.index(w))
                    for u, w in implied(left, right, truth)
                ]

            matches = [(order[u], order[w]) for u, w in symbol("local", local)]
            if truth is not None:
                stats["small matches"] += len(matches)
        pairs += len(matches)
        for u, w in matches:
            assert u in left and w in right
            for z in joint:
                if rep.get(z) in {u, w}:
                    rep[z] = min(u, w)
            queue.append((opposite(u, n), opposite(w, n), "fold"))
    assert len(members[0]) == 2 * n and anchors * L <= 2 * n and pairs <= 2 * n
    reverse = {y: i for i, y in images.items()}
    assert len(reverse) == 2 * n
    return tuple(reverse[stars[images[i]]] for i in range(n))


def test(p, v, d, rng, stats):
    n = len(d)
    for b in {1, 2, 4, n}:
        labels = cycles(d)
        erased = {i for row in labels if len(row) > b for i in row} or set(labels[0])
        left = [row for row in labels if row[0] not in erased]
        exceptions = [row for row in left if rng.randrange(5) == 0]
        if not closure(p, v, d, erased, exceptions):
            continue
        perm = disjoint(*(tuple(rng.sample(range(n), n)) for _ in range(2)))

        def anon(data, perm=perm):
            return mul(perm, data, inv(perm))

        across = {perm[i + k]: perm[i + n - k] for i in erased for k in (0, n)}
        for L in {2, 4, n, 2 * n}:
            data = (
                p,
                v,
                erased,
                exceptions,
                anon(disjoint(p, v)),
                anon(disjoint(d, d)),
                across,
                L,
                b,
            )
            stream = deque()
            assert codec(data, stream, stats, perm) == d
            assert codec(data, stream, stats) == d
            assert not stream
            stats["runs"] += 1


def main():
    rng = Random(2026)
    stats = Counter()
    for p, v, d in [wheel(3), linear(2), linear(4)]:
        test(p, v, d, rng, stats)
    for n in range(3, 16):
        for _ in range(10):
            test(*(tuple(rng.sample(range(n), n)) for _ in range(3)), rng, stats)
    print(dict(stats))
    assert all(
        stats[t] > 0 for t in ("anchor", "local", "small matches", "exception", "fold")
    )


if __name__ == "__main__":
    main()
