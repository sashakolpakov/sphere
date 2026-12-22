"""Check arbitrary-length binary returns without revealing the new mate list."""

from collections import Counter
from random import Random

from verify_localized_returns import mask
from verify_registration_blocks import rank


def split(rows, rng, stats):
    # Build the old turns with independent directions and repeated visits.
    n = len(rows)
    uses = Counter()
    original = {}
    lengths = {}
    pairs = []
    for w in rows:
        visits = []
        for x in w:
            a = 2 * x + rng.randrange(2)
            visits.append(((a, uses[x]), (a ^ 1, uses[x])))
            uses[x] += 1
        edges = [(u[1], v[0]) for u, v in zip(visits, visits[1:] + visits[:1])]
        for a, b in edges:
            original[a] = b
            original[b] = a
        if len(w) > 3:
            stats["split"] += 1
            # Name the two poles from the x1 and xi ends of the two turns.
            root = edges[-1][1]
            lengths[root] = len(w) - 3
            for i in range(2, len(w) - 1):
                leaf = edges[i - 1][0]
                lengths[leaf] = 1
                pairs.append(((root, i - 2), (leaf, 0)))
    counts = {
        a: lengths.get(a, 0) + lengths.get(b, 0) for a, b in original.items() if a < b
    }
    assert sum(counts.values()) == 2 * len(pairs) <= 2 * sum(map(len, rows))

    # Turn graph read from original turns and counts only.
    turns = {}
    chains = {}
    next_pole = 2 * n
    for start in sorted(counts):
        end = original[start]
        cur = start
        chain = []
        for _ in range(counts[start]):
            p = next_pole
            next_pole += 1
            turns[cur] = (p, 0)
            turns[p, 0] = cur
            cur = (p, 1)
            chain.append((p, 0))
        turns[cur] = end
        turns[end] = cur
        chains[start] = chain
        chains[end] = [(p, 1) for p, _ in reversed(chain)]
    # Supply a witness on this graph to check the enlarged problem.
    crossings = {(p, i): (p ^ 1, i) for p, i in original}
    ids = {p: p // 2 for p, _ in original}
    for x, ((a, k), (b, j)) in enumerate(pairs, n):
        p, i = chains[a][k]
        q, l = chains[b][j]
        assert p not in ids and q not in ids
        ids[p] = ids[q] = x
        for bit in range(2):
            crossings[p, i ^ bit] = q, l ^ bit
            crossings[q, l ^ bit] = p, i ^ bit
    assert set(turns) == set(crossings)
    unseen = set(turns)
    new = []
    while unseen:
        start = cur = next(iter(unseen))
        w = []
        while True:
            w.append(ids[cur[0]])
            unseen.remove(cur)
            unseen.remove(crossings[cur])
            cur = turns[crossings[cur]]
            if cur == start:
                break
        assert 1 <= len(w) <= 3
        new.append(w)
    assert len(new) == n + len(pairs)
    assert rank(map(mask, new)) == len(new)
    assert sum(len(w) == 3 for w in new) == sum(max(0, len(w) - 2) for w in rows)
    for a, endpoint in original.items():
        cur = turns[a]
        while cur not in original:
            p, i = cur
            cur = turns[p, i ^ 1]
        assert cur == endpoint and crossings[a] == (a[0] ^ 1, a[1])


def remove(rows, v, j):
    return [[x for x in w if x != v] for i, w in enumerate(rows) if i != j]


def pivot(rows, v):
    for j, w in enumerate(rows):
        if w.count(v) % 2:
            small = remove(rows, v, j)
            if rank(map(mask, small)) == len(small):
                return j, small
    raise AssertionError("missing cofactor")


def eliminate(rows, stats):
    m = sum(map(len, rows))
    paid = 0
    while rows:
        sizes = Counter(x for w in rows for x in w)
        assert len(sizes) == len(rows) == rank(map(mask, rows))
        j = min(range(len(rows)), key=lambda j: len(rows[j]))
        if len(rows[j]) == 1:
            rows = remove(rows, rows[j][0], j)
            stats["one"] += 1
        elif len(rows[j]) == 2:
            v, t = rows[j]
            assert v != t
            rows = [
                [v if x == t else x for x in w] for i, w in enumerate(rows) if i != j
            ]
            stats["merge"] += 1
        elif max(sizes.values()) >= 6:
            v = max(sizes, key=sizes.get)
            j, small = pivot(rows, v)
            rest = [x for x in rows[j] if x != v]
            old = sum(map(len, rows))
            rows = small
            if not rest:
                stats["odd"] += 1
                continue
            paid += 1
            if len(rest) == 1:
                stats["extra"] += 1
                _, rows = pivot(rows, rest[0])
            else:
                stats["ordinary"] += 1
            assert old - sum(map(len, rows)) >= 8
        else:
            break
    h = sum(map(len, rows))
    assert 3 * len(rows) <= h <= 5 * len(rows)
    assert 8 * paid + h <= m and paid + (h - 2 * len(rows)) // 5 <= m // 8
    if rows:
        stats["tail"] += 1


def main():
    stats = Counter()
    rng = Random(424326)
    trials = [[[0] * 3], [[0] * 7 + [1], [1]], [[0] * 7 + [1], [1] * 3], [[0] * 33]]
    for n in range(1, 20):
        for _ in range(45):
            # Extend to a basis using units only if necessary.
            rows = []
            for _ in range(2 * n):
                w = rng.choices(range(n), k=rng.randint(2, rng.choice([3, 5, 9, 20])))
                if rank(map(mask, rows + [w])) > len(rows):
                    rows.append(w)
                if len(rows) == n:
                    break
            for i in range(n):
                if rank(map(mask, rows + [[i]])) > len(rows):
                    rows.append([i])
            trials.append(rows)
    for rows in trials:
        split(rows, rng, stats)
        eliminate(rows, stats)
    assert all(
        stats[key]
        for key in ("one", "merge", "odd", "extra", "ordinary", "tail", "split")
    )
    print(len(trials), stats)


if __name__ == "__main__":
    main()
