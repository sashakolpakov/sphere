"""Check boundary queues against the live edit trace and the six-return action."""

from itertools import permutations, product
from math import comb, factorial, prod
from random import Random

from verify_live_factor_mother import build
from verify_one_walk_free_group import inverse, mul


def blocks(d):
    """Name an internal vertex by the number of buckets to its left in inorder."""
    for j in reversed(range(d)):
        m = 2 ** (d - j - 1)
        for v in range(m, 2**d, 2 * m):
            yield j, m, v


def size(d):
    return prod(comb((j + 1) * m, m) ** 2 for j, m, _ in blocks(d))


def sample(d, rng, one_per_bucket):
    owner = {}
    for j, m, v in blocks(d):
        for a in (v - m, v):
            buckets = range(a, a + m)
            options = [
                [t for t in range(d * b, d * (b + 1)) if t not in owner]
                for b in buckets
            ]
            available = [t for times in options for t in times]
            assert len(available) == m * (j + 1)
            if one_per_bucket:
                chosen = [rng.choice(times) for times in options]
            else:
                chosen = rng.sample(available, m)
            for t in chosen:
                owner[t] = v
    return tuple(owner[i] for i in range(d * 2**d))


def events(d, owner, closing):
    """Read the two lists and recover the assignments from pairs of times."""
    pairs = []
    for _, m, v in blocks(d):
        left = [t for t, w in enumerate(owner) if w == v and v - m <= t // d < v]
        right = [t for t, w in enumerate(owner) if w == v and v <= t // d < v + m]
        if len(left) != m or len(right) != m:
            return None
        pairs.extend((left[i], t) for i, t in zip(closing[v], right, strict=True))
    decoded = {}
    for a, b in pairs:
        x, y = a // d, b // d
        assert x < y
        shift = (x ^ y).bit_length() - 1
        v = (y >> shift) << shift
        decoded[a] = decoded[b] = v
    assert tuple(decoded[t] for t in range(len(owner))) == owner
    return tuple(sorted(pairs))


def counts(d):
    assignments = set()
    unrestricted = set()
    by_bucket = 0
    vertices = [v for _, _, v in blocks(d)]
    orders = [list(permutations(range(m))) for _, m, _ in blocks(d)]
    for owner in product(vertices, repeat=d * 2**d):
        for i, choice in enumerate(product(*orders)):
            pairs = events(d, owner, dict(zip(vertices, choice, strict=True)))
            if pairs is None:
                break
            assert pairs not in unrestricted
            unrestricted.add(pairs)
            if i == 0:
                assignments.add(pairs)
                by_bucket += all(
                    len(set(owner[t : t + d])) == d for t in range(0, len(owner), d)
                )
    assert len(assignments) == size(d)
    assert len(unrestricted) == size(d) * prod(map(len, orders))
    assert by_bucket == factorial(d) ** (2**d)


def verify(d, owner, rng, arbitrary, action):
    lengths = {v: m for _, m, v in blocks(d)}
    closing = {}
    order = {}
    states = {}
    letters = {}
    for v, m in lengths.items():
        ids = list(range(m))
        closing[v] = rng.sample(ids, m) if arbitrary else ids
        order[v] = rng.sample(ids, m) if arbitrary else ids[::-1]
        for k in ids:
            letters[v, k] = [len(letters) + 1]

    pairs = events(d, owner, closing)
    n = len(letters)
    # Apply elementary Nielsen changes to the P coordinates.
    if n > 1:
        for _ in range(n):
            a, b = rng.sample(list(letters), 2)
            letters[a] = mul(inverse(letters[b]), letters[a])
    factors = {}
    for v, m in lengths.items():
        states[v] = [[]] + [letters[v, k] for k in range(m)]
        for k in range(m):
            factors[v, k] = mul(states[v][k + 1], inverse(states[v][k]))

    def read(row):
        return mul(*(factors[x] for x in row))

    def at(b, j):
        m = 2 ** (d - j - 1)
        return b // (2 * m) * (2 * m) + m

    # Compare an explicit global live list with paths of queue states.
    live = []
    queues = {v: [] for v in lengths}
    opened = dict.fromkeys(lengths, 0)
    closed = dict.fromkeys(lengths, 0)
    indices = {}
    trace = []
    total = sum(map(len, factors.values()))
    price, bound = total, 3 * total
    last_prefix, last_b = [], []
    for t, v in enumerate(owner):
        bucket = t // d
        insertion = bucket < v
        path = [at(bucket, j) for j in range(d)]
        below = path[path.index(v) + 1 :]
        selected = [w for w in below if (bucket < w) == insertion]
        if insertion:
            selected.reverse()
        q = mul(*(read(queues[w]) for w in selected))
        h = []
        if t and t % d == 0:
            assert opened[bucket] == lengths[bucket] and closed[bucket] == 0
            h = read(queues[bucket])
        row = queues[v]
        if insertion:
            key = (v, opened[v])
            opened[v] += 1
            indices[key] = len(indices) + 1
            rank = order[v].index(key[1])
            k = sum(order[v].index(i) < rank for w, i in row)
            u = read(row[:k])
            a = b = mul(q, u)
            bound += 2 * (len(q) + len(u))
            position = sum(w < v for w, _ in live) + k
            trace.append((indices[key], position))
            row.insert(k, key)
            live.insert(position, key)
            if not arbitrary:
                assert u == [] and read(row) == states[v][opened[v]]
        else:
            key = (v, closing[v][closed[v]])
            closed[v] += 1
            k = row.index(key)
            tail = read(row[k + 1 :])
            b = mul(inverse(q), inverse(tail))
            a = mul(b, inverse(factors[key]))
            bound += 2 * (len(q) + len(tail))
            position = live.index(key)
            trace.append((-indices[key], position))
            row.pop(k)
            live.pop(position)
            if not arbitrary:
                assert tail == []
                assert read(row) == mul(states[v][-1], inverse(states[v][closed[v]]))

        assert live == [x for w in sorted(queues) for x in queues[w]]
        prefix = read(live[:position])
        step = mul(inverse(last_b), h, a)
        assert step == mul(inverse(last_prefix), prefix)
        if t:
            price += len(step)
        else:
            assert not step
        last_prefix, last_b = prefix, b
    assert not live and price <= bound
    names = [i for i, _ in trace]
    assert pairs == tuple((t, names.index(-i)) for t, i in enumerate(names) if i > 0)
    if action:
        basis = {indices[key]: word for key, word in factors.items()}
        build(trace, basis, actual=n <= 4)


def main():
    counts(1)
    counts(2)
    rng = Random(226047)
    for d in range(1, 7):
        for one_per_bucket in [True, False]:
            for i in range(5):
                owner = sample(d, rng, one_per_bucket)
                for arbitrary in [True, False]:
                    verify(d, owner, rng, arbitrary, action=d <= 3 and i == 0)
    print(
        "Queue counts, partner recovery, free products, exact costs and six returns passed."
    )


if __name__ == "__main__":
    main()
