"""Check both guard directions against the original three Schreier word families."""

from random import Random

from verify_four_cycle_edge_registration import permutation
from verify_two_stem_rotation_transfers import circuits, compose, first_returns, inverse, rank


def random_tree_rotations(rng, r, parity):
    vertices = [[] for _ in range(r + 1)]
    for edge in range(r):
        j = rng.randrange(edge + 1)
        flip = rng.randrange(2)
        vertices[j].append(4 * edge + parity + 2 * flip)
        vertices[edge + 1].append(4 * edge + parity + 2 * (1 - flip))
    for ports in vertices:
        rng.shuffle(ports)
    return vertices


def insert_before(old, lengths):
    extended = list(old)
    for site, destination in enumerate(old):
        chain = list(range(len(extended), len(extended) + lengths[destination]))
        if chain:
            extended[site] = chain[0]
            extended.extend(chain[1:] + [destination])
    return tuple(extended)


def commutator(p, q):
    return compose(compose(p, q), compose(inverse(p), inverse(q)))


def genus(p, q):
    return 1 + (len(p) - len(list(circuits(commutator(p, q))))) // 2


def direct_rank(p, q):
    return len(p) + 1 - rank(
        row for word in [(1,), (2,), (-2, -1, 2, 1)]
        for row in first_returns((p, q), word)
    )


def restricted_rotation(rotation, kept):
    result = {}
    for cycle in circuits(rotation):
        survivors = [d for d in cycle if d in kept]
        for i, d in enumerate(survivors):
            result[d] = survivors[(i + 1) % len(survivors)]
    return result


def predicted_rank(p, q, guards):
    kept = {i for i, n in enumerate(guards) if not n}
    active = [i for i in range(1, len(q), 2) if q[i] != i]
    bit = {d: 1 << j for j, d in enumerate(active)}
    rows = []
    for cycle in circuits(q):
        if cycle[0] in bit:
            rows.append(sum(bit[d] for d in cycle))
    a = restricted_rotation(p, kept)
    b = restricted_rotation(compose(q, compose(inverse(p), inverse(q))), kept)
    unseen = set(kept)
    while unseen:
        d = min(unseen)
        row = 0
        while d in unseen:
            unseen.remove(d)
            row ^= bit.get(d, 0) ^ bit.get(b[d], 0)
            d = a[b[d]]
        rows.append(row)
    return len(bit) - rank(rows)


def mixed_check(rng, p, q, additions):
    old_q = q
    sectors = [i if i % 2 and q[i] != i else -1 for i in range(len(q))]
    for _ in range(additions):
        old_d = len(p)
        before = rng.randrange(old_d)
        if rng.randrange(2):
            sectors.append(sectors[inverse(q)[before]])
            q = list(q)
            predecessor = q.index(before)
            q[predecessor] = old_d
            q.append(before)
            p = tuple(p) + (old_d,)
            q = tuple(q)
        else:
            sectors.append(-1)
            p = list(p)
            predecessor = p.index(before)
            p[predecessor] = old_d
            p.append(before)
            q = tuple(q) + (old_d,)
            p = tuple(p)
    symbols = sorted(set(sectors) - {-1})
    bit = {symbol: 1 << i for i, symbol in enumerate(symbols)}
    edge = [0] * len(q)
    for x, y in enumerate(q):
        i, j = sectors[x], sectors[y]
        if i != j:
            assert i >= 0 and old_q[i] == j
            edge[y] = bit[i]
    assert sorted(x for x in edge if x) == sorted(bit.values())
    right = compose(q, compose(inverse(p), inverse(q)))
    rows = [sum(bit[x] for x in cycle)
            for cycle in circuits(old_q) if cycle[0] in bit]
    for face in circuits(compose(p, right)):
        row = 0
        for x in face:
            row ^= edge[x] ^ edge[right[x]]
        rows.append(row)
    assert len(symbols) - rank(rows) == direct_rank(p, q)


def main():
    rng = Random(182963)
    tested = 0
    for r in range(1, 16):
        d = 4 * r
        p = permutation(d, [range(i, i + 4) for i in range(0, d, 4)])
        for _ in range(20):
            q = permutation(d, random_tree_rotations(rng, r, 0)
                            + random_tree_rotations(rng, r, 1))
            guards = [rng.choices((0, 1, 2), (6, 3, 1))[0] for _ in range(d)]
            added = tuple(range(d, d + sum(guards)))
            p2, q2 = p + added, insert_before(q, guards)
            assert direct_rank(p2, q2) == predicted_rank(p, q, guards)
            p3, q3 = insert_before(p, guards), q + added
            assert genus(p3, q3) >= genus(p, q)
            mixed_check(rng, p, q, rng.randrange(d + 1))
            tested += 1
    print(f"{tested} direct word-rank comparisons and {tested} transposed genus comparisons, "
          f"plus {tested} adaptive mixed-guard comparisons")


if __name__ == "__main__":
    main()
