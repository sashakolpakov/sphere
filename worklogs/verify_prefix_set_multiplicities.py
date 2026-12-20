"""Check order recovery from counts and four-symbol expansions of arbitrary edits."""

from collections import Counter
from random import Random

from verify_four_symbol_matrix import bits, cancel, chart, independent, read
from verify_isolated_three_letter_words import inverse, metric, mul, variation


def recover_permutation(t):
    d = Counter(j for k, v in enumerate(t) for j in t[:k] if j < v)
    a = []
    for i in reversed(range(len(t))):
        a.insert(len(a) - d[i], i)
    assert a == t


def front_only(n, events):
    l, r = [None] * n, [None] * n
    for k, j in enumerate(events):
        if l[j] is None:
            l[j] = k
        else:
            r[j] = k
    assert sorted(l) == l
    active = []
    d = Counter()
    for j in events:
        if j in active:
            d.update(active[: active.index(j)])
            active.remove(j)
        else:
            active.insert(0, j)
    free = sorted(r)
    for j in reversed(range(n)):
        y = [x for x in free if x > l[j]][d[j]]
        assert y == r[j]
        free.remove(y)


def expand(events, positions, words):
    n = len(words)
    active = set()
    p = []
    for i in events:
        p.append(
            mul(
                *(
                    words[j]
                    for j in sorted(active, key=positions.__getitem__)
                    if positions[j] < positions[i]
                )
            )
        )
        active.symmetric_difference_update({i})
    m = metric(words) + variation(p) + 4 * n - 1
    extra = []
    steps = []
    q = [[]] + [[n + i + 1] for i in range(2 * n)]
    for k, i in enumerate(events):
        extra.append(mul(q[k + 1], inverse(p[k]), p[k - 1] if k else [], inverse(q[k])))
        steps.extend([n + k, i])
    steps.extend(reversed(range(n, 3 * n)))
    rows = []
    blocks = []
    f = 3 * n
    for w in words + extra:
        block = []
        a = 0
        for j, c in enumerate(w):
            b = 0
            if j + 1 < len(w):
                f += 1
                b = f
            block.append(len(rows))
            rows.append([a, c, 0, b] if c > 0 else [a, 0, -c, b])
            a = b
        blocks.append(block)
        assert mul(*(read(rows[i]) for i in block)) == w
    assert len(rows) == m == f
    independent([bits(row) for row in rows])
    order = [
        i
        for j in [
            *reversed(range(n, 3 * n)),
            *sorted(range(n), key=positions.__getitem__),
        ]
        for i in blocks[j]
    ]
    key = {i: j for j, i in enumerate(order)}
    starts = []
    matching = []
    active = set()
    for k, j in enumerate(steps):
        starts.append(len(matching))
        seq = blocks[j]
        if seq[0] not in active:
            seq = seq[::-1]
        for i in seq:
            result = cancel(
                rows[s] for s in sorted(active, key=key.get) if key[s] < key[i]
            )
            assert result == ([] if j >= n else [0, *q[k // 2 + 1]])
            active.symmetric_difference_update({i})
            matching.append(i)
    assert not active
    owner = {}
    marked = set(starts)
    k = -1
    mate = {}
    for a, i in enumerate(matching):
        k += int(a in marked)
        if i in owner:
            v = owner[i]
            assert mate.setdefault(v, k) == k
            mate[k] = v
        else:
            owner[i] = k
    for k, i in enumerate(events):
        assert events[(mate[2 * k + 1] - 1) // 2] == i and mate[2 * k + 1] != 2 * k + 1


def main():
    rng = Random(285)
    count = 0
    for n in [2, 3, 4, 7, 12]:
        for _ in range(9):
            order = rng.sample(range(n), n)
            recover_permutation(order)
            pairs = list(range(n)) * 2
            rng.shuffle(pairs)
            name = {}
            events = [name.setdefault(j, len(name)) for j in pairs]
            front_only(n, events)
            expand(events, order, chart(n, rng))
            count += 1
    print(
        count, "order inverses, closing inverses and full four-symbol schedules passed."
    )


if __name__ == "__main__":
    main()
