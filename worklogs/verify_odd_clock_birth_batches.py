"""Verify odd-cycle squaring and anonymous leaf-pair birth batches.

Run: python3 -B worklogs/verify_odd_clock_birth_batches.py

Standard library only. Compare literal P, X_j, W_j permutations with an
independent cyclic-list update, then erase all birth names before decoding.
This checks the combinatorial record, not a geometric mesh bound.
"""

from __future__ import annotations

import json
from collections import Counter
from itertools import product
from random import Random


def compose(left, right):
    """Ordinary functions, composed right to left."""
    return tuple(left[right[x]] for x in range(len(left)))


def inverse(p):
    result = [0] * len(p)
    for x, y in enumerate(p):
        result[y] = x
    return tuple(result)


def cycle_permutation(row, degree):
    result = list(range(degree))
    for x, y in zip(row, row[1:] + row[:1]):
        result[x] = y
    return tuple(result)


def cycle_at(p, start):
    row = [start]
    x = p[start]
    while x != start:
        assert x not in row
        row.append(x)
        x = p[x]
    return tuple(row)


def rotate_to(row, vertex):
    j = row.index(vertex)
    return row[j:] + row[:j]


def square_row(row):
    assert len(row) % 2 == 1
    return tuple(row[(2 * j) % len(row)] for j in range(len(row)))


def root_row(row):
    assert len(row) % 2 == 1
    exponent = (len(row) + 1) // 2
    return tuple(row[(exponent * j) % len(row)] for j in range(len(row)))


def forward(h, q, colours):
    """Check the original permutations against an independent list update."""
    assert h >= 3 and h % 2 == 1
    assert len(colours) == h and all(1 <= c <= q for c in colours)
    degree = 3 * h
    identity = tuple(range(degree))
    p = list(identity)
    mates = {}
    for v in range(h):
        a, b = h + v, 2 * h + v
        p[a], p[b] = b, a
        mates[a], mates[b] = b, a
    p = tuple(p)
    assert compose(p, p) == identity
    w = cycle_permutation(tuple(range(h)), degree)
    row = tuple(range(h))
    born = set()

    for stage in range(1, q + 1):
        x = list(identity)
        active = [v for v in range(h) if colours[v] == stage]
        for v in active:
            a = h + v
            x[v], x[a] = a, v
        x = tuple(x)
        assert compose(x, x) == identity
        batch = compose(compose(compose(p, x), inverse(p)), x)
        expected_batch = list(identity)
        for v in active:
            a, b = h + v, 2 * h + v
            expected_batch[v], expected_batch[a], expected_batch[b] = a, b, v
        assert batch == tuple(expected_batch)
        w = compose(compose(w, w), batch)

        updated = []
        for v in square_row(row):
            updated.append(v)
            if v < h and colours[v] == stage:
                updated.extend((h + v, 2 * h + v))
        row = tuple(updated)
        born.update(active)
        assert cycle_at(w, 0) == row
        assert len(row) == h + 2 * len(born)
        assert w == cycle_permutation(row, degree)

    assert len(row) == degree
    return row, frozenset(range(h)), mates


def decode_oriented(row, old, mates, q):
    """Use only the oriented clock, old-site role, pair involution and q."""
    initial_readout = row
    stages = {}
    birth_pairs = {}
    batch_sizes = []
    for stage in range(q, 0, -1):
        deletion = set()
        for j, a in enumerate(row):
            b = row[(j + 1) % len(row)]
            if mates.get(a) != b:
                continue
            anchor = row[j - 1]
            if anchor not in old or anchor in stages:
                raise ValueError("An adjacent pair has no unused old predecessor")
            stages[anchor] = stage
            birth_pairs[anchor] = (a, b)
            deletion.update((a, b))
        batch_sizes.append(len(deletion) // 2)
        row = tuple(x for x in row if x not in deletion)
        row = root_row(row)

    if set(row) != set(old) or set(stages) != set(old):
        raise ValueError("The prescribed reverse stages did not remove all pairs")

    # Replay with the decoded births and orientations, using no original names.
    replay = row
    for stage in range(1, q + 1):
        updated = []
        for x in square_row(replay):
            updated.append(x)
            if x in old and stages[x] == stage:
                updated.extend(birth_pairs[x])
        replay = tuple(updated)
    if replay != initial_readout:
        raise ValueError("Decoded history does not reproduce the oriented readout")
    return row, stages, tuple(reversed(batch_sizes))


def unoriented_candidates(row, old, mates, q):
    """Try both orientations, rather than assuming reflection equivariance."""
    root = min(old)
    answer = []
    for oriented in (row, tuple(reversed(row))):
        oriented = rotate_to(oriented, root)
        try:
            answer.append(decode_oriented(oriented, old, mates, q))
        except ValueError:
            pass
    return answer


def canonical_readout(row, old, mates):
    """Forget all site names, keeping the unoriented circle and pair edges."""
    words = []
    for oriented in (row, tuple(reversed(row))):
        for root in old:
            names = {}
            word = []
            for x in rotate_to(oriented, root):
                if x in old:
                    word.append(0)
                else:
                    if x not in names:
                        name = 1 + len(names) // 2
                        names[x] = names[mates[x]] = name
                    word.append(names[x])
            words.append(tuple(word))
    return min(words)


def check_history(h, q, colours, rng):
    row, old, mates = forward(h, q, colours)
    record = canonical_readout(row, old, mates)
    initial, recovered, batch_sizes = decode_oriented(row, old, mates, q)
    assert initial == tuple(range(h))
    assert tuple(recovered[v] for v in range(h)) == colours
    assert batch_sizes == tuple(colours.count(j) for j in range(1, q + 1))

    # Randomly rename every station, including old sites, then reverse freely.
    images = list(range(3 * h))
    rng.shuffle(images)
    renamed = tuple(images[v] for v in row)
    renamed_old = frozenset(images[v] for v in old)
    renamed_mates = {images[a]: images[b] for a, b in mates.items()}
    if rng.randrange(2):
        renamed = tuple(reversed(renamed))
    start = rng.randrange(len(renamed))
    renamed = renamed[start:] + renamed[:start]
    candidates = unoriented_candidates(renamed, renamed_old, renamed_mates, q)
    assert 1 <= len(candidates) <= 2
    expected = {images[v]: colours[v] for v in range(h)}
    assert any(stages == expected for _, stages, _ in candidates)
    assert canonical_readout(renamed, renamed_old, renamed_mates) == record
    return record, 0 in batch_sizes


def sharpness_example(r):
    """Older-pair adjacency can occur one stage beyond the uniform range."""
    h = 2**r - 1
    q = r + 1
    colours = (1,) + (q,) * (h - 1)
    row, _, mates = forward(h, q, colours)
    a, b = h, 2 * h
    distance = (row.index(b) - row.index(a)) % len(row)
    assert min(distance, len(row) - distance) == 1
    assert mates[a] == b and colours[0] < q

    # Before the last batch, the cycle has length h+2 and has been powered
    # by 2**r == -1 mod(h+2). No old anchor lies between adjacent leaf ends,
    # so inserting the final batch cannot split that already adjacent pair.
    first = square_row(tuple(range(h)))
    expanded = []
    for v in first:
        expanded.append(v)
        if v == 0:
            expanded.extend((a, b))
    before_last_batch = tuple(expanded)
    for _ in range(r):
        before_last_batch = square_row(before_last_batch)
    assert len(before_last_batch) == h + 2
    assert (2**r) % (h + 2) == h + 1
    assert before_last_batch[(before_last_batch.index(b) + 1) % (h + 2)] == a
    return {"h": h, "q": q, "older_pair_still_adjacent": True}


def main():
    rng = Random(785103)
    exhaustive = []
    total = 0
    empty_batch_histories = 0
    for h in (3, 5, 7):
        q = h.bit_length()  # ceil(log2(h+1)) for odd h
        assert 2 ** (q - 1) < h + 1
        fibres = Counter()
        for colours in product(range(1, q + 1), repeat=h):
            record, has_empty = check_history(h, q, colours, rng)
            fibres[record] += 1
            empty_batch_histories += has_empty
            total += 1
        assert sum(fibres.values()) == q**h
        assert max(fibres.values()) <= 2 * h
        assert 2 * h * len(fibres) >= q**h
        exhaustive.append(
            {
                "h": h,
                "q": q,
                "histories": q**h,
                "anonymous_readouts": len(fibres),
                "maximum_fibre": max(fibres.values()),
            }
        )

    sampled = []
    for h in (9, 15, 17, 31, 33, 63):
        q = h.bit_length()
        for _ in range(100):
            colours = tuple(rng.randrange(1, q + 1) for _ in range(h))
            _, has_empty = check_history(h, q, colours, rng)
            empty_batch_histories += has_empty
            total += 1
        # These deterministic cases include all early and all late births.
        for stage in range(1, q + 1):
            _, has_empty = check_history(h, q, (stage,) * h, rng)
            empty_batch_histories += has_empty
            total += 1
        sampled.append({"h": h, "q": q, "histories": 100 + q})

    result = {
        "status": "PASS",
        "convention": "W_j = W_(j-1)^2 composed with P X_j P^-1 X_j",
        "scope": "permutation and anonymous-readout checks, no geometric cost assertion",
        "exhaustive": exhaustive,
        "deterministic_larger": sampled,
        "total_histories": total,
        "histories_with_empty_batches": empty_batch_histories,
        "nonadjacency_sharpness": [sharpness_example(r) for r in range(2, 7)],
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
