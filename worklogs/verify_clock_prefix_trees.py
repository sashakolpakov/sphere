"""Check clock prefix rotations against gap lifetimes in literal ordered lists.

Run python3 -B worklogs/verify_clock_prefix_trees.py. No geometric meshes are
tested. Distinct leaf names allow empty real rows and previously joined pairs
to separate and meet again.
"""

from dataclasses import dataclass
from itertools import pairwise, product
from random import Random

from verify_clock_flow_ribbon import gate_list


@dataclass(frozen=True)
class Branch:
    priority: int
    left: object
    right: object


def fringe(tree):
    if isinstance(tree, Branch):
        return fringe(tree.left) + fringe(tree.right)
    return [tree]


def gap_times(rows, gates):
    working = [row.copy() for row in rows]
    live = {}
    expiry = {}
    for row in rows:
        for pair in pairwise(row):
            live[pair] = (0, pair)
    events = []
    for time, (source, target, count) in enumerate(gates, start=1):
        donor, receiver = working[source], working[target]
        assert 0 <= count < len(donor)
        if count == 0:
            events.append(None)
            continue
        broken = tuple(donor[count - 1 : count + 1])
        expiry[live.pop(broken)] = time
        joined = (donor[count - 1], receiver[0])
        assert joined not in live
        live[joined] = (time, joined)
        events.append(live[joined])
        working[target] = donor[:count] + receiver
        working[source] = donor[count:]
    survivors = sorted(live, key=lambda pair: (-live[pair][0], pair))
    for i, pair in enumerate(survivors, start=len(gates) + 1):
        expiry[live[pair]] = i
    return expiry, events, working


def from_list(row, priorities):
    if len(row) == 1:
        return row[0]
    pos = min(range(1, len(row)), key=lambda i: priorities[(row[i - 1], row[i])])
    return Branch(
        priorities[(row[pos - 1], row[pos])],
        from_list(row[:pos], priorities),
        from_list(row[pos:], priorities),
    )


def splice(left, right, seam):
    """Rotate the new seam down past the smaller child until heap-ordered."""
    left_key = left.priority if isinstance(left, Branch) else float("inf")
    right_key = right.priority if isinstance(right, Branch) else float("inf")
    if seam < min(left_key, right_key):
        return Branch(seam, left, right), 0
    if left_key < right_key:
        child, cost = splice(left.right, right, seam)
        return Branch(left_key, left.left, child), cost + 1
    child, cost = splice(left, right.left, seam)
    return Branch(right_key, child, right.right), cost + 1


def spine_count(tree, side, seam):
    count = 0
    while isinstance(tree, Branch) and tree.priority < seam:
        count += 1
        tree = getattr(tree, side)
    return count


def replay(rows, gates):
    expiry, events, final_rows = gap_times(rows, gates)
    live_keys = {pair: key for (birth, pair), key in expiry.items() if birth == 0}
    trees = [from_list(row, live_keys) for row in rows]
    literal = [row.copy() for row in rows]
    joins = rotations = 0
    for time, ((source, target, count), event) in enumerate(zip(gates, events), 1):
        if count == 0:
            continue
        donor = trees[source]
        assert donor.priority == time
        incoming = donor.left
        assert fringe(incoming) == literal[source][:count]
        seam = expiry[event]
        merged, cost = splice(incoming, trees[target], seam)
        assert cost == spine_count(incoming, "right", seam) + spine_count(
            trees[target], "left", seam
        )
        broken = tuple(literal[source][count - 1 : count + 1])
        assert live_keys.pop(broken) == time
        live_keys[event[1]] = seam
        literal[target] = literal[source][:count] + literal[target]
        literal[source] = literal[source][count:]
        trees[target], trees[source] = merged, donor.right
        assert trees[target] == from_list(literal[target], live_keys)
        assert trees[source] == from_list(literal[source], live_keys)
        rotations += cost
        joins += 1
    assert list(map(fringe, trees)) == final_rows == literal
    return joins, rotations


def unzip(tree, height):
    if height == 1:
        return tree
    left_even, left_odd = unzip(tree[0], height - 1)
    right_even, right_odd = unzip(tree[1], height - 1)
    return ((left_even, right_even), (left_odd, right_odd))


def perfect(items):
    if len(items) == 1:
        return items[0]
    mid = len(items) // 2
    return perfect(items[:mid]), perfect(items[mid:])


def leaves(tree):
    if isinstance(tree, int):
        return [tree]
    return leaves(tree[0]) + leaves(tree[1])


def check_outer(depth):
    width = 1 << (depth + 1)
    tree = perfect(list(range(width)))
    for stage in range(depth):
        order = leaves(tree)
        expected = {(a, b) for j, a, b in gate_list(depth) if j == stage}
        assert {(order[i + 1], order[i + 2]) for i in range(0, width, 4)} == expected
        tree = unzip(tree, depth + 1)
    tree = unzip(tree, depth + 1)
    assert leaves(tree) == list(range(width))


def random_clock(depth, rng):
    width = 1 << (depth + 1)
    site = 0
    rows = []
    for _ in range(width):
        length = 1 + rng.randrange(9)
        rows.append(list(range(site, site + length)))
        site += length
    sizes = [len(row) for row in rows]
    moves = []
    for _, a, b in gate_list(depth):
        count = rng.randrange(sizes[a])
        moves.append((a, b, count))
        sizes[a] -= count
        sizes[b] += count
    return replay(rows, moves)


def main():
    rng = Random(142857)
    cases = joins = rotations = 0
    # Alternating directions allow exactly the same two sites to meet again.
    rows = [[0, 1, 2], [3, 4, 5]]
    for counts in product(range(3), repeat=6):
        size = [3, 3]
        moves = []
        for time, count in enumerate(counts):
            a, b = time % 2, 1 - time % 2
            if count >= size[a]:
                break
            moves.append((a, b, count))
            size[a] -= count
            size[b] += count
        else:
            j, c = replay(rows, moves)
            cases += 1
            joins += j
            rotations += c
    for depth in range(1, 9):
        check_outer(depth)
        for _ in range(5):
            j, c = random_clock(depth, rng)
            cases += 1
            joins += j
            rotations += c
    assert rotations and joins > 1000
    print(
        f"{cases} histories, {joins} joins, {rotations} rotations; bit orders through depth 8"
    )


if __name__ == "__main__":
    main()
