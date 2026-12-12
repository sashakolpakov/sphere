"""Check cycle splicing, local translation exceptions and imprimitive repair."""

from fractions import Fraction
from itertools import permutations, product
from random import Random


def cycle_labels(q, table):
    count = len(table)
    labels = [-1] * (q * count)
    lengths = []
    for i in range(len(labels)):
        if labels[i] != -1:
            continue
        x, length = i, 0
        while labels[x] == -1:
            labels[x] = len(lengths)
            length += 1
            a, u = divmod(x, count)
            x = q * u + table[u][a]
        assert x == i
        lengths.append(length)
    return labels, lengths


def clone_components(q, d, table):
    count, m = len(table), q // d
    parents = list(range(count * m))

    def root(x):
        while parents[x] != x:
            parents[x] = parents[parents[x]]
            x = parents[x]
        return x

    inverse = []
    for row in table:
        out = [row[a] // d for a in range(0, q, d)]
        assert sorted(row) == list(range(q)) and sorted(out) == list(range(m))
        assert all(row[a] // d == out[a // d] for a in range(q))
        inverse.append([out.index(b) for b in range(m)])
    for state in range(q * count):
        u, b = divmod(state, q)
        a, v = divmod(state, count)
        start = root(m * u + inverse[u][b // d])
        end = root(m * v + a // d)
        parents[start] = end
    return [root(x) for x in range(len(parents))]


def repair(q, k, d, initial):
    table = [list(row) for row in initial]
    count, m = len(table), q // d
    _, lengths = cycle_labels(q, table)
    original_cycles = len(lengths)
    upper = Fraction(q**k, k) + sum(Fraction((k - l) * q**l, k * l) for l in range(1, k))
    assert original_cycles <= upper
    coarse = clone_components(q, d, table)
    components = len(set(coarse))
    assert components <= original_cycles
    packet_swaps = components - 1
    while components > 1:
        u, left, right = next((u, a, b) for u in range(count) for a in range(m)
                              for b in range(a + 1, m) if coarse[m * u + a] != coarse[m * u + b])
        row = table[u]
        for offset in range(d):
            a, b = d * left + offset, d * right + offset
            row[a], row[b] = row[b], row[a]
        coarse = clone_components(q, d, table)
        assert len(set(coarse)) == components - 1
        components -= 1
    labels, lengths = cycle_labels(q, table)
    cycles = len(lengths)
    assert cycles <= upper
    switches = cycles - 1
    while cycles > 1:
        u, a, b = next((u, a, b) for u in range(count) for a in range(q)
                       for b in range(a + 1, (a // d + 1) * d)
                       if labels[a * count + u] != labels[b * count + u])
        table[u][a], table[u][b] = table[u][b], table[u][a]
        labels, lengths = cycle_labels(q, table)
        assert len(lengths) == cycles - 1
        cycles -= 1
    assert len(set(clone_components(q, d, table))) == 1
    changed = sum(a != b for old, new in zip(initial, table) for a, b in zip(old, new))
    assert changed <= 2 * (d * packet_swaps + switches)
    if d == q:
        assert packet_swaps == 0 and switches == original_cycles - 1
        assert sum(tuple(new) != old for old, new in zip(initial, table)) <= switches
    return packet_swaps, switches


def main():
    tested = packets = switches = 0
    for q, k, d in ((2, 2, 2), (2, 3, 2), (2, 4, 2), (3, 2, 3), (4, 2, 2)):
        if (q, k, d) == (3, 2, 3):
            actions = [tuple((a + c) % q for a in range(q)) for c in range(q)]
        else:
            actions = [row for row in permutations(range(q))
                       if all(row[a] // d == row[(a // d) * d] // d for a in range(q))]
        for table in product(actions, repeat=q ** (k - 1)):
            ds, ss = repair(q, k, d, table)
            packets += ds
            switches += ss
            tested += 1
    random = Random(20261212)
    for q, k, d in ((4, 3, 2), (6, 3, 2), (6, 3, 3), (5, 3, 5)):
        for _ in range(20):
            actions = [row for row in permutations(range(q))
                       if all(row[a] // d == row[(a // d) * d] // d for a in range(q))]
            table = [random.choice(actions) for _ in range(q ** (k - 1))]
            ds, ss = repair(q, k, d, table)
            packets += ds
            switches += ss
            tested += 1
    print(f"{tested} inputs, {packets} packet exchanges, {switches} individual cycle joins")


if __name__ == "__main__":
    main()
