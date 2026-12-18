"""Check synchronized pages and the complete compressed winding-two readout."""

from collections import Counter
from random import Random

from verify_two_step_matching_rotation import cycles, inverse, mod_two_rank


def perm(order):
    result = [None] * len(order)
    for i, j in zip(order, order[1:] + order[:1]):
        result[i] = j
    return result


def product(left, right):
    return [left[i] for i in right]


def based(row, start):
    index = row.index(start)
    return row[index:] + row[:index]


def cyclic(row):
    return min(tuple(row[i:] + row[:i]) for i in range(len(row)))


def on_support(successor, support):
    result = list(range(len(successor)))
    for i in support:
        j = successor[i]
        while j not in support:
            j = successor[j]
        result[i] = j
    return result


def native(mate, first, second, colour):
    n = len(mate)
    t, s = perm(first), perm(second)
    for c in set(colour):
        assert [x for x in first if colour[x] == c] == [
            x for x in reversed(second) if colour[x] == c]
    physical = list(range(2 * n))
    numerical = perm(first + [n + x for x in second])
    moving = mate + [n + i for i in mate]
    for c in range(2):
        page = [((i + n) % (2 * n) if colour[i % n] == c else i)
                for i in physical]
        assert product(page, moving) == product(moving, page)
        assert len(cycles(page)) + len(cycles(product(numerical, page))) == 2 * n + 1
        for i, j in enumerate(mate):
            assert colour[j] == colour[i]
            assert product(page, moving)[i] == j + (n if colour[i] == c else 0)

    a = product(t, mate)
    b = product(s, mate)
    rows_a, rows_b = cycles(a), cycles(b)
    cut_a = next(row for row in rows_a if first[0] in row)
    cut_b = next(row for row in rows_b if second[0] in row)
    kept = ([row for row in rows_a if row is not cut_a]
            + [row for row in rows_b if row is not cut_b])
    merged = based(cut_a, first[0]) + based(cut_b, second[0])
    rows = [[v % n for v in row] for row in cycles(product(numerical, moving))]
    assert Counter(map(cyclic, rows)) == Counter(map(cyclic, kept + [merged]))
    return kept


def example():
    first = list(range(10))
    second = [9, 6, 8, 4, 7, 5, 3, 2, 1, 0]
    mate = [7, 6, 8, 4, 3, 9, 1, 0, 2, 5]
    colour = [int(i in (1, 3, 4, 6)) for i in first]
    kept = native(mate, first, second, colour)
    t, s = perm(first), perm(second)
    a = product(t, mate)
    f = product(inverse(a), mate)
    l = product(mate, product(s, product(t, mate)))
    blocks = [row for row in cycles(l) if len(row) > 1]
    assert sorted(map(cyclic, blocks)) == [(0, 3, 4), (1, 9, 2)]
    assert all(not (set(v) & set(blocks[0]) and set(v) & set(blocks[1]))
               for v in cycles(a))

    def face_vector(row):
        value = 0
        for i in row:
            value ^= 1 << min(i, mate[i])
        return value

    compressed = []
    representatives = []
    for block in blocks:
        assert [l[i] for i in block] == [on_support(f, block)[i] for i in block]
        k = on_support(inverse(a), block)
        faces = cycles(product(k, f))
        compressed.extend(faces)
        bit_rows = [face_vector(row) for row in faces]
        assert mod_two_rank(bit_rows) == 1
        representatives.extend(bit_rows)
    assert mod_two_rank(representatives) == 2
    observed = []
    for orbit in cycles(product(inverse(a), l)):
        seq = []
        for i in orbit:
            j = i
            while j != l[i]:
                seq.append(j)
                j = f[j]
        if seq:
            observed.append(seq)
    assert Counter(map(cyclic, compressed)) == Counter(map(cyclic, observed))

    alive = set(first)
    while alive:
        singleton = next(row for row in ([v for v in c if v in alive] for c in kept)
                         if len(row) == 1)
        i = singleton[0]
        alive.difference_update([i, mate[i]])


def growing_pair(m):
    r = 4 * m + 1
    size = r + 2
    first = list(range(2 * size))
    second = []
    mate = first[:]
    colour = [0] * len(first)
    blocks = []
    for a in (0, size):
        b = a + size - 1
        mate[a], mate[b] = b, a
        block = list(range(a + 1, b))
        blocks.append(block)
        for j in range(0, r - 1, 4):
            for v in (block[j], block[j + 1]):
                mate[v], mate[v + 2] = v + 2, v
        for v in block[1::2]:
            colour[v] = 1
    for block in reversed(blocks):
        second += ([block[-1] + 1] + list(reversed(block[1::2]))
                   + list(reversed(block[::2])) + [block[0] - 1])
    kept = native(mate, first, second, colour)
    t, s = perm(first), perm(second)
    pc = product(mate, product(s, product(t, mate)))
    assert sorted(len(c) for c in cycles(pc) if len(c) > 1) == [r, r]
    a = product(t, mate)
    f = product(inverse(a), mate)
    for block in blocks:
        k = on_support(inverse(a), block)
        vv = []
        for c in cycles(product(k, f)):
            val = 0
            for v in c:
                if v != mate[v]:
                    val ^= 1 << min(v, mate[v])
            vv.append(val)
        assert mod_two_rank(vv) == 2 * m
    alive = {i for i in first if i != mate[i]}
    while alive:
        singleton = next(row for row in ([v for v in c if v in alive] for c in kept)
                         if len(row) == 1)
        i = singleton[0]
        alive.difference_update([i, mate[i]])


if __name__ == '__main__':
    example()
    rng = Random(15)
    for n in range(2, 33):
        for _ in range(12):
            first = list(range(n))
            rng.shuffle(first)
            colour = [rng.randrange(2) for i in first]
            mate = list(range(n))
            classes = [[i for i in first if colour[i] == c] for c in range(2)]
            for group in classes:
                shuffled = group[:]
                rng.shuffle(shuffled)
                for i, j in zip(shuffled[::2], shuffled[1::2]):
                    mate[i], mate[j] = j, i
            second = []
            for _ in first:
                c = rng.choice([j for j in range(2) if classes[j]])
                second.append(classes[c].pop())
            native(mate, first, second, colour)
    print('Checked 372 synchronized pages and two-lane ranks through 24 per lane.')
