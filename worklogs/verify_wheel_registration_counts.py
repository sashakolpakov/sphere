"""Check the wheel boundary and residual-rank identities over F_2."""

from itertools import permutations, product
from random import Random


def inverse(row):
    return tuple(row.index(i) for i in range(len(row)))


def compose(left, right):
    return tuple(left[i] for i in right)


def cycles(row):
    unseen = set(range(len(row)))
    blocks = []
    while unseen:
        i = min(unseen)
        block = []
        while i in unseen:
            block.append(i)
            unseen.remove(i)
            i = row[i]
        blocks.append(block)
    return blocks


def components(rows):
    black = [compose(inverse(rows[0]), row) for row in rows[1:]]
    unseen = set(range(len(rows[0])))
    count = 0
    while unseen:
        stack = [min(unseen)]
        while stack:
            i = stack.pop()
            if i in unseen:
                unseen.remove(i)
                stack.extend(row[i] for row in black)
        count += 1
    return count


def rank(columns):
    pivots = {}
    for column in columns:
        while column:
            i = column.bit_length() - 1
            if i not in pivots:
                pivots[i] = column
                break
            column ^= pivots[i]
    return len(pivots)


def verify(rows):
    m = len(rows[0])
    pairs = ((0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 3), (3, 4), (1, 4))
    columns = {}
    for a, b in pairs:
        black = compose(inverse(rows[b]), rows[a])
        columns[a, b] = [sum((1 << (a * m + i)) + (1 << (b * m + black[i]))
                             for i in block) for block in cycles(black)]
    lists = ((0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (1, 2, 3, 4))
    genera = []
    for colours in lists:
        faces = sum(len(columns[tuple(sorted((a, b)))])
                    for a, b in zip(colours, colours[1:] + colours[:1]))
        chi = (2 - len(colours)) * m + faces
        genus_twice = 2 * components([rows[c] for c in colours]) - chi
        assert genus_twice >= 0 and genus_twice % 2 == 0
        genera.append(genus_twice // 2)
    graph_rank = 3 * m + 1
    homology = graph_rank - rank(col for family in columns.values() for col in family)
    assert homology >= sum(genera)
    if not (genera[0] or genera[3] or genera[4]):
        a, d, c = rows[2:]
        s = components([a, rows[1], c])
        t = components(rows[1:])
        p = components([a, d, c])
        k = components([a, c])
        assert k == s + p - t
        before = graph_rank - rank(col for pair, family in columns.items()
                                   if pair != (0, 3) for col in family)
        assert before == s - t
        assert before - homology <= len(cycles(d)) - 1
    return homology


def main():
    checked = 0
    rng = Random(814)
    for m in range(1, 9):
        sites = tuple(range(m))
        clock = sites[1:] + sites[:1]
        if m <= 3:
            triples = product(permutations(sites), repeat=3)
        else:
            triples = (tuple(tuple(rng.sample(sites, m)) for _ in range(3)) for _ in range(60))
        for a, d, c in triples:
            verify((sites, clock, a, d, c))
            checked += 1
    assert verify(((0, 1, 2, 3), (1, 2, 3, 0), (2, 1, 3, 0),
                   (3, 0, 2, 1), (1, 2, 0, 3))) == 0
    print(f"Boundary and rank identities verified for {checked + 1} wheels.")


if __name__ == '__main__':
    main()
