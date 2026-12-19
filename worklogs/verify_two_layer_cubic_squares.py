"""Compare cubic wire words and the four simultaneous order-four returns to six colours."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_cubic_four_copies import turn
from verify_positive_tree_branch_extension import cycles, inverse, invert_word
from verify_seven_block_lifts import compose, inv


def key(word):
    return min(w[i:] + w[:i] for w in (word, invert_word(word)) for i in range(len(w)))


def add_cycles(answer, arrow):
    perm, names = arrow
    for cycle in cycles(perm):
        word = tuple(k for i in cycle for k in names[i])
        answer[key(word)] += 1


def colour_arrows(match):
    n = len(match[0])
    result = []
    for c, m in enumerate(match):
        rev = inverse(m)
        perm = tuple(n + i for i in m) + rev
        positive = [c * n + i + 1 for i in range(n)]
        names = [(k,) for k in positive] + [(-positive[rev[i]],) for i in range(n)]
        result.append((perm, names))
    return result


def check(match):
    n = len(match[0])
    chambers = 2 * n
    arrows = colour_arrows(match)
    by_pair = {}
    for i, j in combinations(range(4), 2):
        prod, words = compose(arrows[j], arrows[i])
        # Start on the black shore to read each alternating polygon just once.
        data = Counter()
        add_cycles(data, (prod[:n], words[:n]))
        by_pair[i, j] = data

    # Build the split cubic graph. A colour half-edge has its actual original
    # signed edge letter; the connector name is empty.
    ports, labels, parameters = {}, [], []
    for v in range(chambers):
        for group in ((0, 1, 4), (4, 2, 3)):
            row = group if v < n else tuple(reversed(group))
            for c in row:
                ports[v, c, group] = len(labels)
                labels.append(arrows[c][1][v] if c < 4 else ())
                parameters.append(3 if c < 4 else (2 if v < n else 0))
    mates = [None] * len(labels)
    for (v, c, group), h in ports.items():
        if c < 4:
            mates[h] = ports[arrows[c][0][v], c, group]
        else:
            other = (4, 2, 3) if group == (0, 1, 4) else (0, 1, 4)
            mates[h] = ports[v, c, other]
    steps = []
    for h, other in enumerate(mates):
        for slot in range(4):
            k, s = turn(other, (parameters[h] - slot) % 4)
            steps.append(4 * k + s)
    cubic = Counter()
    for cycle in cycles(steps):
        word = tuple(x for i in cycle for x in labels[i // 4])
        cubic[key(word)] += 1
    ordinary = sum(by_pair.values(), Counter())
    twice_shared = ordinary + by_pair[0, 1] + by_pair[2, 3]
    # The step permutation at all four slots reads each wire in both directions.
    assert cubic == twice_shared + twice_shared

    if any(len(w) != 4 for pair in [(0, 1), (2, 3)]
           for w in by_pair[pair]):
        return False

    def alternating(c, d):
        return (arrows[c][0][:n] + arrows[d][0][n:],
                arrows[c][1][:n] + arrows[d][1][n:])

    a = alternating(0, 1)
    b = alternating(2, 3)
    assert all(len(w) == 4 for perm, _ in (a, b) for w in cycles(perm))
    four = Counter()
    for arrow in [a, b, compose(a, b), compose(a, inv(b))]:
        add_cycles(four, arrow)
    assert four == ordinary
    for c, arr in enumerate([a, inv(a), b, inv(b)]):
        assert arr[0][:n] == arrows[c][0][:n]
    return True


def main():
    rng = Random(190327)
    tables = squares = 0
    for n in range(1, 15):
        for _ in range(12):
            match = [tuple(rng.sample(range(n), n)) for _ in range(4)]
            squares += check(match)
            tables += 1
    for n in (2, 4, 6, 20, 54):
        for _ in range(15):
            match = []
            for _ in range(2):
                m = tuple(rng.sample(range(n), n))
                order = rng.sample(range(n), n)
                mate = dict(zip(order, (order[i ^ 1] for i in range(n))))
                match.extend([m, tuple(m[mate[i]] for i in range(n))])
            assert check(match)
            tables += 1
            squares += 1
    print(f"{tables} four-colour returns compared in both cubic rotations; "
          f"{squares} square tables compared to the four free-product return families")


if __name__ == "__main__":
    main()
