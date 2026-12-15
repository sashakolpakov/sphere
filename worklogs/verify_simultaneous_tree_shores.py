"""Check the tree construction and recover native matchings from ancestry bits."""

from collections import Counter, defaultdict
from math import isqrt
from random import Random

from verify_prime_block_symmetric_monodromy import cycle_type, insert_melon, recover, simplex_chambers
from verify_rigid_plane_pair import components, returns, splice_white
from verify_two_planar_shores import invert


def partition(rows):
    r, v = returns(rows)
    labels = components(r, v)
    ranks = {label: 1 for label in labels.values()}
    for label in labels.values():
        ranks[label] += 1
    for perm in (r, v):
        unexplored = set(range(len(r)))
        while unexplored:
            i = next(iter(unexplored))
            ranks[labels[i]] -= 1
            while i in unexplored:
                unexplored.remove(i)
                i = perm[i]
    return labels, ranks


def double_cut(rows, b_owner, w_owner, x, colour):
    # The member paired with colour in the fixed split 02|13.
    partner = (2, 3, 0, 1)[colour]
    w = rows[colour][x]
    u = rows[partner].index(w)
    assert u != x
    y = len(rows[0])
    insert_melon(rows, partner, x)
    z = y + 1
    for row in rows:
        row.append(z)
    rows[partner][u], rows[partner][z] = z, w
    rows[colour][y], rows[colour][z] = z, y
    owners = (b_owner[x], w_owner[w])
    b_owner.extend(owners)
    w_owner.extend(owners)


def absorb(rows, b_owner, w_owner, b_root, w_root):
    b_labels, _ = partition(rows)
    w_labels, _ = partition(invert(rows))
    for w in range(len(rows[0])):
        if w_labels[w] != w_labels[w_root]:
            continue
        b2, b3 = rows[2].index(w), rows[3].index(w)
        roots = b_labels[b2] == b_labels[b_root], b_labels[b3] == b_labels[b_root]
        if roots[0] == roots[1]:
            continue
        x, colour = (b3, 3) if roots[0] else (b2, 2)
        splice_white(rows, w)
        b_owner.append(w_owner[w])
        w_owner.append(w_owner[w])
        double_cut(rows, b_owner, w_owner, x, colour)
        return True
    return False


def check_ancestry(original, rows, b_owner, w_owner):
    old_size = len(original[0])
    size = len(rows[0])
    neighbours = defaultdict(set)
    internal = defaultdict(set)
    for colour, row in enumerate(rows):
        assert sorted(row) == list(range(size))
        for b, w in enumerate(row):
            source, target = b_owner[b], w_owner[w]
            if source == target:
                internal[b].add(size + w)
                internal[size + w].add(b)
            else:
                neighbours[source, colour].add(target)
                neighbours[target, colour].add(source)
    unseen = set(range(2 * size))
    pieces = []
    owner = b_owner + w_owner
    while unseen:
        start = unseen.pop()
        queue = [start]
        for q in queue:
            for y in internal[q] & unseen:
                unseen.remove(y)
                queue.append(y)
        assert all(owner[q] == owner[start] for q in queue)
        pieces.append(owner[start])
    assert sorted(pieces) == list(range(2 * old_size))
    for colour, row in enumerate(original):
        for b, w in enumerate(row):
            assert neighbours[b, colour] == {old_size + w}
            assert neighbours[old_size + w, colour] == {b}


def grow(original, reverse_first=False):
    rows = [row.copy() for row in original]
    m = len(rows[0])
    b_owner, w_owner = list(range(m)), list(range(m, 2 * m))
    b_root, w_root = 0, rows[3][0]
    old_counts = []
    for diagram in (rows, invert(rows)):
        labels, ranks = partition(diagram)
        assert all(r == 1 for r in ranks.values())
        old_counts.append(len(set(labels.values())))
    double_cut(rows, b_owner, w_owner, b_root, 3)
    steps = Counter()
    for turn in range(sum(old_counts) - 2):
        for mirror in (reverse_first ^ bool(turn % 2), not (reverse_first ^ bool(turn % 2))):
            if mirror:
                reflected = invert(rows)
                if not absorb(reflected, w_owner, b_owner, w_root, b_root):
                    continue
                rows = invert(reflected)
            elif not absorb(rows, b_owner, w_owner, b_root, w_root):
                continue
            steps[mirror] += 1
            break
        else:
            raise AssertionError("Neither root tree can grow")
        for diagram, root in ((rows, b_root), (invert(rows), w_root)):
            labels, ranks = partition(diagram)
            assert ranks[labels[root]] == 0
            assert all(rank == 1 for label, rank in ranks.items() if label != labels[root])
    for diagram in (rows, invert(rows)):
        labels, ranks = partition(diagram)
        assert list(ranks.values()) == [0]
    assert len(rows[0]) == m + 2 + 3 * (sum(old_counts) - 2)
    assert not recover(rows)[0]
    check_ancestry(original, rows, b_owner, w_owner)
    return rows, steps


def random_polygon_input(m, rng):
    def matching():
        labels = list(range(m))
        rng.shuffle(labels)
        result = [0] * m
        for x, y in zip(labels[::2], labels[1::2]):
            result[x], result[y] = y, x
        return result

    while True:
        r, v = matching(), matching()
        t = list(range(m))
        rng.shuffle(t)
        seen, queue = {0}, [0]
        for x in queue:
            for y in (r[x], v[x], t[x]):
                if y not in seen:
                    seen.add(y)
                    queue.append(y)
        if len(seen) == m:
            return [r, [t[i] for i in v], list(range(m)), t]


def least_prime_above(n):
    return next(q for q in range(n + 1, 2 * n) if all(q % i for i in range(2, isqrt(q) + 1)))


def verify_prime_padding(stock, m):
    rows = [row.copy() for row in stock]
    k = least_prime_above(4 * m + 10)
    p = least_prime_above(24 * m + 100)
    r, _ = returns(rows)
    primary = {0}
    x = r[0]
    while x not in primary:
        primary.add(x)
        x = r[x]
    aux = next(x for x in range(len(r)) if x not in primary)
    count = k - len(primary)
    for _ in range(count):
        insert_melon(rows, 0, 0)
    if (len(rows[0]) - sum(cycle_type(returns(rows)[0]).values())) % 2 == 0:
        insert_melon(rows, 0, aux)
        count += 1
    for _ in range(2):
        insert_melon(rows, 1, 0)
    filler = p - len(rows[0])
    for _ in range(filler):
        insert_melon(rows, 3, 0)
    assert recover(rows) == ({0: count, 1: 2, 3: filler}, stock)
    for diagram in (rows, invert(rows)):
        r, v = returns(diagram)
        assert list(partition(diagram)[1].values()) == [0]
        assert cycle_type(r)[k] == 1 and all(j == k or j < k for j in cycle_type(r))
        assert all((p - sum(cycle_type(perm).values())) % 2 for perm in (r, v))
    return p, k


if __name__ == "__main__":
    original = simplex_chambers()
    for orientation in (False, True):
        result, steps = grow(original, orientation)
        print("Sphere:", len(original[0]), "to", len(result[0]), "sites;", dict(steps))
    print("Prime degree and isolated cycle length:", verify_prime_padding(result, len(original[0])))
    rng = Random(52714)
    for m in (6, 12, 22, 42):
        for case in range(10):
            grow(random_polygon_input(m, rng), bool(case % 2))
    print("Recovered every coloured adjacency on 40 additional connected polygon inputs.")
