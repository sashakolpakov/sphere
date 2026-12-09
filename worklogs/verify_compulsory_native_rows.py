"""Occurrence checks for a parameter family with compulsory row seeds.

This is a check of the explicit construction, not a census or an asymptotic
count inferred from examples. The all-size proof uses proper dipoles,
connected sum, and the exact remaining-dual bridge criterion.
"""

from itertools import combinations

import regina


def module(half_length=5, colours=(0, 1, 2, 3), offset=0):
    m = half_length
    assert m >= 5 and m % 2 == 1
    n = 2 * m
    table = {i: [(-1-i) % n, (1-i) % n,
                 i + (1 if i % 2 == 0 else -1),
                 (i + (1 if i % 2 else -1)) % n]
             for i in range(n)}
    a, b = n, n + 1
    table[a] = [b, b, m, n - 1]
    table[b] = [a, a, m - 1, 0]
    table[m - 1][2] = b
    table[m][2] = a
    table[n - 1][3] = a
    table[0][3] = b
    out = {}
    for i, mates in table.items():
        row = [None] * 4
        for old_colour, mate in enumerate(mates):
            row[colours[old_colour]] = mate + offset
        out[i + offset] = row
    signs = {i + offset: i % 2 for i in table}
    protected = (tuple(colours[:2]), set(range(offset, offset + n)))
    return out, signs, a + offset, b + offset, protected


def chain(colour_orders, half_length=5):
    table, signs, protected = {}, {}, []
    right = None
    for index, colours in enumerate(colour_orders):
        block, block_signs, left, new_right, row = module(
            half_length, colours, index * (2 * half_length + 2))
        table.update(block)
        signs.update(block_signs)
        protected.append(row)
        if right is not None:
            assert signs[right] != signs[left]
            right_mates, left_mates = table[right], table[left]
            for colour, (x, y) in enumerate(zip(right_mates, left_mates)):
                table[x][colour] = y
                table[y][colour] = x
            del table[right], table[left], signs[right], signs[left]
        right = new_right
    for x, mates in table.items():
        for colour, y in enumerate(mates):
            assert x != y and table[y][colour] == x
            assert signs[x] != signs[y]
    return table, signs, protected


def components(table, colours):
    labels, parts = {}, []
    for start in table:
        if start in labels:
            continue
        part = set()
        stack = [start]
        labels[start] = len(parts)
        while stack:
            x = stack.pop()
            part.add(x)
            for colour in colours:
                y = table[x][colour]
                if y not in labels:
                    labels[y] = len(parts)
                    stack.append(y)
        parts.append(part)
    return labels, parts


def component_count(vertex_count, edges, omit=None):
    neighbours = [[] for _ in range(vertex_count)]
    for index, (x, y) in enumerate(edges):
        if index != omit:
            neighbours[x].append(y)
            neighbours[y].append(x)
    seen, count = set(), 0
    for start in range(vertex_count):
        if start in seen:
            continue
        count += 1
        seen.add(start)
        stack = [start]
        while stack:
            for y in neighbours[stack.pop()]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
    return count


def check(colour_orders, half_length=5):
    table, signs, protected = chain(colour_orders, half_length)
    size = len(table)
    assert size == 2 * half_length * len(colour_orders) + 2
    for omitted in range(4):
        triple = tuple(c for c in range(4) if c != omitted)
        assert len(components(table, triple)[1]) == 1
        returns = sum(len(components(table, pair)[1])
                      for pair in combinations(triple, 2))
        assert returns - size // 2 == 2
    forced = {}
    for pair, flags in protected:
        row_labels, rows = components(table, pair)
        assert rows[row_labels[min(flags)]] == flags
        other = tuple(c for c in range(4) if c not in pair)
        beta, beta_parts = components(table, other)
        column = [0] * len(beta_parts)
        for x in flags:
            column[beta[x]] += 1 if signs[x] else -1
        assert sorted(x for x in column if x) == [-1, 1]
        for colour in pair:
            edges = [(beta[x], beta[table[x][colour]])
                     for x in flags if x < table[x][colour]]
            assert len(edges) == half_length
            count = component_count(len(beta_parts), edges)
            assert all(component_count(len(beta_parts), edges, i) == count
                       for i in range(len(edges)))
        key = tuple(sorted(pair))
        forced[key] = forced.get(key, 0) + 1
    tri = regina.Triangulation3()
    cells = {x: tri.newTetrahedron() for x in table}
    for x, mates in table.items():
        for colour, y in enumerate(mates):
            if x < y:
                cells[x].join(colour, cells[y], regina.Perm4())
    assert tri.isValid() and tri.isClosed() and tri.isOrientable()
    assert tri.countVertices() == 4 and tri.isSphere()
    return {'tetrahedra': size, 'sphere': True,
            'compulsory_rows_by_pair': sorted(forced.items())}


if __name__ == '__main__':
    for length, repetitions in ((5, 1), (7, 1), (5, 4)):
        print(check([(0, 1, 2, 3)] * repetitions, length), flush=True)
    all_pairs = [(*pair, *(c for c in range(4) if c not in pair))
                 for pair in combinations(range(4), 2)]
    print(check(all_pairs), flush=True)
