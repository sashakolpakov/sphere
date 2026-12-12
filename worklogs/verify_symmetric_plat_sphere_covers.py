"""Check the three-colour sphere-cover actions and the two fixed six-strand plats."""

from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Run without -O to enable the regression checks.")


def compose(left, right):
    return tuple(left[site] for site in right)


def cycles(permutation):
    unseen = set(range(len(permutation)))
    result = []
    while unseen:
        site = min(unseen)
        cycle = []
        while site in unseen:
            unseen.remove(site)
            cycle.append(site)
            site = permutation[site]
        assert site == cycle[0]
        result.append(cycle)
    return result


def rotations(choices):
    """Use four vertices per tripod, then identify the disjoint pairs of leaves."""
    h = 2 * len(choices) + 1
    representatives = list(range(4 * h))
    for j, colour in enumerate(choices):
        middle = 2 * j + 1
        # Offsets 0,1,2,3 within a tripod are its centre and A,B,C leaves.
        representatives[4 * middle + colour] = 4 * (middle - 1) + 2
        representatives[4 * (middle + 1) + colour] = 4 * middle + (4 - colour)
    names = {v: i for i, v in enumerate(sorted(set(representatives), reverse=True))}
    rows = [list(range(len(names))) for _ in range(3)]
    for tripod in range(h):
        centre = names[representatives[4 * tripod]]
        for colour, row in enumerate(rows, start=1):
            leaf = names[representatives[4 * tripod + colour]]
            assert row[centre] == centre and row[leaf] == leaf
            row[centre], row[leaf] = leaf, centre
    return tuple(map(tuple, rows))


def decode(rows):
    a, _, c = rows
    centres = {v for v in range(len(a)) if all(row[v] != v for row in rows)}
    short, = [cycle for cycle in cycles(compose(a, c)) if len(cycle) == 3]
    current, = centres.intersection(short)
    previous = None
    choices = []
    while True:
        neighbours = []
        for first, row in enumerate(rows, start=1):
            junction = row[current]
            for last, other in enumerate(rows, start=1):
                candidate = other[junction]
                if candidate in centres and candidate not in (current, previous):
                    neighbours.append((candidate, first, last))
        if not neighbours:
            return tuple(choices)
        (following, first, last), = neighbours
        if first == 2:
            assert last in (1, 3)
            choices.append(last)
        previous, current = current, following


def plat(first_power):
    for row in range(13):
        starts = (1, 3) if row % 2 == 0 else (0, 2, 4)
        for left in starts:
            yield left, first_power if row == 0 else 30


def check_plat(first_power):
    strands = list(range(6))
    signed_crossings = {(0, 1): 0, (1, 2): 0, (0, 2): 0}
    for left, exponent in plat(first_power):
        for _ in range(exponent):
            x, y = strands[left:left + 2]
            pair = tuple(sorted((x // 2, y // 2)))
            if pair in signed_crossings:
                signed_crossings[pair] += 1 if x % 2 == y % 2 else -1
            strands[left:left + 2] = (y, x)
    # Overlay the two adjacent-pair matchings in top-strand names.
    bottom = {strands[i]: strands[i ^ 1] for i in range(6)}
    components = cycles(tuple(bottom[i ^ 1] for i in range(6)))
    assert len(components) == (2 if first_power == 15 else 6)
    if first_power == 30:
        assert signed_crossings == {(0, 1): -210, (1, 2): -210, (0, 2): 0}


def check_action(choices):
    h = 2 * len(choices) + 1
    rows = rotations(choices)
    a, b, c = rows
    d = len(a)
    assert d == 3 * h + 1 and decode(rows) == choices
    for row in rows:
        assert sorted(map(len, cycles(row))) == [1] * (h + 1) + [2] * h
    for first, second in combinations(rows, 2):
        assert set(map(len, cycles(compose(first, second)))) <= {1, 3, 5}
    ac = compose(a, c)
    fifth = tuple(range(d))
    for _ in range(5):
        fifth = compose(ac, fifth)
    selected, = [cycle for cycle in cycles(fifth) if len(cycle) > 1]
    assert len(selected) == 3
    whole, = cycles(compose(b, compose(c, a)))
    assert any({whole[(i + j) % d] for j in range(3)} == set(selected) for i in range(d))
    # Replay both complete braids on the smallest cases; the all-pairs order check covers the others.
    if len(choices) <= 3:
        initial = tuple(row for row in rows for _ in range(2))
        for first_power in (15, 30):
            boundary = list(initial)
            for left, exponent in plat(first_power):
                x, y = boundary[left:left + 2]
                for _ in range(exponent):
                    x, y = compose(x, compose(y, x)), x
                boundary[left:left + 2] = (x, y)
                assert tuple(boundary) == initial


if __name__ == "__main__":
    for power in (15, 30):
        check_plat(power)
    count = 0
    for m in range(1, 9):
        for choices in product((1, 3), repeat=m):
            check_action(choices)
            count += 1
    print(f"{count} decoded actions; both fixed plats and 28 complete boundary-tuple replays passed")
