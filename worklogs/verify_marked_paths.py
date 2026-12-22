"""Test cut-to-cut queries using ranks from independently ordered branch lists."""

from collections import Counter
from functools import cache
from random import Random

from verify_path_queries import build, encode, local_query, path
from verify_residue_complements import from_cycles


def check(tree, pairing, rng, counts):
    mate = {i: j for x, y in pairing for i, j in ((~x, ~y), (~y, ~x))}

    @cache
    def leaves(v, u):
        ports = tree[u]
        if len(ports) == 1:
            return (u,) if u in mate else ()
        j = ports.index(v)
        return leaves(u, ports[(j + 1) % 3]) + leaves(u, ports[(j - 1) % 3])

    @cache
    def order(v, u):
        items = leaves(v, u)
        side = set(items)
        return tuple(x for x in items if mate[x] not in side)

    def term(v, u, i):
        strand = order(v, u)
        a = strand.index(i)
        b = len(strand) - 1 - a
        return min(a, b), b < a

    work = []
    extra = Counter()
    for x, y in pairing:
        i, j = ~x, ~y
        seq = path(tree, i, j)
        for _ in range(5):
            a = rng.randrange(1, len(seq) - 1)
            b = rng.randrange(a, len(seq) - 1)
            if rng.randrange(2):
                b = min(b, a + rng.randrange(3))
            if rng.randrange(2):
                a = b
            u, v = seq[a], seq[b]
            left = term(u, seq[a - 1], i)
            right = term(v, seq[b + 1], j)
            if rng.randrange(3) == 0:
                alternate = rng.choice(order(v, seq[b + 1]))
                if alternate != j:
                    right = term(v, seq[b + 1], alternate)
            extra[u] = max(extra[u], left[0] + 1)
            extra[v] = max(extra[v], right[0] + 1)
            work.append(
                (seq[a - 1 : b + 2], left, right, right == term(v, seq[b + 1], j))
            )
    marks = encode(tree, pairing, extra)
    for seq, left, right, answer in work:
        data = [
            (tree[v].index(a), tree[v].index(b), marks[v])
            for a, v, b in zip(seq, seq[1:], seq[2:])
        ]
        bonus = {i: extra[v] for i, v in enumerate(seq[1:-1])}
        assert local_query(data, counts, (left, right), bonus) == answer
        counts["matched" if answer else "rejected"] += 1


def main():
    rng = Random(7352)
    counts = Counter()

    def clock(n):
        return tuple((i + 1) % n for i in range(n))

    for n in (12, 70, 442):
        check(
            build(clock(n), set(), {}),
            [(i, n - 1 - i) for i in range(n // 2)],
            rng,
            counts,
        )
    for _ in range(70):
        n = 36
        # Cyclic lists with a connector tree whose links separate consecutive intervals.
        rows = []
        edge = {}
        start = 2 * n

        def branch(lo, hi, edge=edge, rows=rows):
            nonlocal start
            if hi == lo + 1:
                return lo
            k = rng.randrange(lo + 1, hi)
            a, b = start, start + 1
            start += 2
            edge[a], edge[b] = b, a
            row = (b, branch(lo, k), branch(k, hi))
            rows.append(row)
            return a

        rows.append((branch(0, 2 * n),))
        tree = build(from_cycles(rows), set(edge), edge)
        free = list(range(2 * n))
        pairing = []
        while free:
            j = rng.randrange(len(free) - 1)
            pairing.append((free.pop(j), free.pop(j)))
        check(tree, pairing, rng, counts)
    # With only the near-boundary ranks marked, far-side comparisons use overflow.
    n = 442
    tree = build(clock(n), set(), {})
    pairs = [(i, n - 1 - i) for i in range(n // 2)]
    marks = encode(tree, pairs, {i: 1 for i in range(n)})
    full = encode(tree, pairs, full=True)
    for i in range(1, n // 2 - 1):
        for end in (False, True):
            data = [(0, 2, marks[i])]
            h = local_query(data, counts, ((0, False), (0, end)), {0: 1})
            assert h == local_query(
                [(0, 2, full[i])], Counter(), ((0, False), (0, end)), {0: 1}
            )
    assert counts["overflow"] and counts["rejected"]
    print(dict(counts))


if __name__ == "__main__":
    main()
