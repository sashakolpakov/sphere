"""Test four-symbols-and-one-binary-matrix-for-the-permutation-search.md."""

from itertools import accumulate, pairwise
from random import Random

from verify_isolated_three_letter_words import (
    assert_basis,
    chart,
    inserted,
    metric,
    mul,
    rank,
    variation,
)
from verify_one_cut_per_merge import front


def cancel(rows):
    result = []
    for row in rows:
        for j in row:
            if result and result[-1] == j:
                result.pop()
            else:
                result.append(j)
    return result


def read(row):
    return mul([(-j if i % 2 == 0 else j) for i, j in enumerate(row) if j])


def bits(row):
    v = 0
    for j in row:
        if j:
            v ^= 1 << (j - 1)
    return v


def independent(vectors):
    pivots = {}
    for v in vectors:
        while v and v.bit_length() in pivots:
            v ^= pivots[v.bit_length()]
        assert v
        pivots[v.bit_length()] = v


def verify(u, rows):
    n = len(u)
    assert sorted(u) == list(range(n))
    assert all(
        len(row) == 4
        and min(row) >= 0
        and max(row) <= n
        and (row[1] == 0) != (row[2] == 0)
        for row in rows
    )
    independent([bits(row) for row in rows])
    values = list(map(read, rows))
    assert max(map(len, values)) <= 3
    prefixes = inserted(u, [values[i] for i in u])[0]
    distinct = {}
    for k, t in enumerate(u):
        prev = sorted(i for i in u[:k] if i < t)
        q = cancel(rows[i] for i in prev)
        assert read(q) == prefixes[k]
        if not prev:
            assert not q
            continue
        assert len(q) == 2 and q[0] == 0 and q[1] > 0
        key = sum(1 << j for j in prev)
        assert distinct.setdefault(key, q[1]) == q[1]
    independent(distinct)
    assert len(set(distinct.values())) == len(distinct)
    assert metric(values) + variation(prefixes + [[]]) <= 5 * n - 2
    return values


def convert(t, w):
    m = len(t)
    p = inserted(t, w)[0]
    order, words = front(t, w, [], True)
    n = metric(w) + variation(p) + 2 * m - 1
    # front() reserves indices m+1,...,2m for optional extra letters.
    words = [
        [i if abs(i) <= m else i - (m if i > 0 else -m) for i in word] for word in words
    ]
    starts = list(accumulate(map(len, words), initial=0))
    assert starts[-1] == n
    key = []
    f = 2 * m
    rows = []
    for j, word in zip(order, words, strict=True):
        a = 0
        for k, c in enumerate(word):
            b = 0
            if k + 1 < len(word):
                f += 1
                b = f
            rows.append([a, c, 0, b] if c > 0 else [a, 0, -c, b])
            key.append((j, k))
            a = b
    assert f == n
    ids = rank(key)
    u = [ids[k] for l, r in pairwise(starts) for k in reversed(range(l, r))]
    positions = [rows[i] for i in sorted(range(n), key=ids.__getitem__)]
    values = verify(u, positions)
    assert_basis(values)
    assert rank([u[i] for i in starts[1::2]]) == t
    return n


def main():
    rng = Random(193)
    # Binary independence also works when the initial ambient basis is not generated.
    assert verify([1, 0], [[2, 1, 0, 2], [1, 2, 0, 1]]) == [[-2, 1, 2], [-1, 2, 1]]
    count = total = 0
    for m in (1, 2, 3, 5, 8, 12):
        for _ in range(10):
            t = rng.sample(range(m), m)
            w = chart(m, rng) if m > 1 else [[-1]]
            total += convert(t, w)
            count += 1
    print(
        count,
        "transfers with",
        total,
        "rows passed both readings, full rank, prefixes and recovery.",
    )


if __name__ == "__main__":
    main()
