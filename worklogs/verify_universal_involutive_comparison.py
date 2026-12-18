"""Construct the involutive shore and recover the entire input four-matching table."""

from collections import defaultdict, deque
from itertools import combinations
from random import Random

from verify_crossing_comparison_pairing import rank
from verify_positive_tree_branch_extension import cycles, inverse, product
from verify_prime_block_symmetric_monodromy import insert_melon, simplex_chambers
from verify_rigid_plane_pair import components, returns, splice_white


def open_polygon(rows, i, j):
    y = len(rows[0])
    for col, source in ((0, i), (2, j)):
        rows[col].append(rows[col][source])
        rows[col][source] = y
    for col in (1, 3):
        rows[col].append(y)
    return y


def directed_tree(rows):
    a, d = returns(rows)
    comp = components(a, d)
    incoming = defaultdict(list)
    a_pre, d_pre = inverse(rows[0]), inverse(rows[1])
    for w in range(len(a)):
        i, j = a_pre[w], d_pre[w]
        incoming[comp[j]].append((comp[i], w, i, a[i]))
    seen = {comp[0]}
    queue = deque(seen)
    selected = []
    while queue:
        node = queue.popleft()
        for child, w, i, j in incoming[node]:
            if child not in seen:
                seen.add(child)
                queue.append(child)
                selected.append((w, i, j))
    if len(seen) != len(set(comp.values())):
        raise ValueError("Input table is disconnected")
    return selected


def build(chart):
    rows = [list(row) for row in chart]
    m = len(rows[0])
    tree = directed_tree(rows)
    old_a, _ = returns(rows)
    patches = [(splice_white(rows, w), i, j) for w, i, j in tree]
    cuts = []
    for x, a, b in patches:
        current, _ = returns(rows)
        assert (current[a], current[x], current[b]) == (x, b, a)
        y = open_polygon(rows, x, a)
        current, _ = returns(rows)
        assert (current[a], current[x], current[b], current[y]) == (x, a, y, b)
        cuts.append(y)
    root_b = old_a[0]
    cuts.append(open_polygon(rows, root_b, root_b))
    fixed = root_b
    assert len(rows[0]) == m + 2*len(tree) + 1
    padding = 0
    while len(rows[0]) < 2*m-1:
        x = len(rows[0])
        insert_melon(rows, 0, fixed)
        insert_melon(rows, 1, x)
        fixed = x + 1
        padding += 1
    a, d = returns(rows)
    assert [i for i, j in enumerate(a) if i == j] == [fixed]
    assert all(a[j] == i for i, j in enumerate(a))
    assert max(map(len, cycles(d))) <= 4
    h = 2*m-1
    clock = product(d, a)
    assert len(cycles(clock)) == 1 and len(cycles(a))+len(cycles(d)) == h+1
    assert len(rows[0]) == h
    names = []
    i = fixed
    for _ in range(h):
        names.append(i)
        i = clock[i]
    rename = inverse(names)
    a0 = product(rename, product(a, names))
    p0 = product(rename, product(product(inverse(rows[2]), rows[3]), names))
    d0 = tuple((j+1) % h for j in a0)
    assert a0[0] == 0
    reconstructed = (a0, product(p0, d0), tuple(range(h)), p0)
    for col, row in enumerate(reconstructed):
        assert tuple(rows[col][i] for i in names) == tuple(rows[2][names[j]] for j in row)
    return rows, padding, cuts, [x for x, _, _ in patches]


def predecessor(row, value):
    return next(i for i, j in row.items() if j == value)


def undo_melon(rows, centre, col):
    z = rows[(col+1) % 4][centre]
    prev = predecessor(rows[col], z)
    rows[col][prev] = rows[col][centre]
    for row in rows:
        del row[centre]
    return prev


def read_back(rows, padding, cuts, patches):
    for _ in range(padding):
        centre, = [i for i in rows[0] if rows[0][i] == rows[2][i]]
        x = undo_melon(rows, centre, 1)
        undo_melon(rows, x, 0)
    for y in cuts:
        z = rows[1][y]
        assert rows[3][y] == z
        for col in (0, 2):
            i = predecessor(rows[col], z)
            rows[col][i] = rows[col][y]
        for row in rows:
            del row[y]
    for x in patches:
        w0, w2 = rows[0][x], rows[2][x]
        assert w0 == rows[1][x] and w2 == rows[3][x] and w0 != w2
        for row in rows:
            del row[x]
        for col in (0, 1):
            rows[col][predecessor(rows[col], w2)] = w0
    return rows


def first_betti_mod_two(rows):
    size = len(rows[0])
    relations = []
    for first, second in combinations(range(4), 2):
        for cycle in cycles(product(inverse(rows[second]), rows[first])):
            incidence = sum(1 << i for i in cycle)
            relations.append((incidence << (first * size)) | (incidence << (second * size)))
    return 2*size + 1 - rank(relations)


def check(chart, rng):
    rows, padding, cuts, patches = build(chart)
    assert first_betti_mod_two(chart) == first_betti_mod_two(rows)
    black, white = (rng.sample(range(len(rows[0])), len(rows[0])) for _ in range(2))

    def scramble(table):
        return [{black[i]: white[j] for i, j in enumerate(row)} for row in table]

    rng.shuffle(cuts)
    rng.shuffle(patches)
    assert read_back(scramble(rows), padding, [black[i] for i in cuts],
                     [black[i] for i in patches]) == scramble(chart)


def main():
    rng = Random(927)
    check(simplex_chambers(), rng)
    tested = 1
    for n in (2, 4, 8, 16, 30):
        for _ in range(30):
            def matching():
                names = rng.sample(range(n), n)
                return [names[names.index(i) ^ 1] for i in range(n)]

            a, d = matching(), matching()
            p = rng.sample(range(n), n)
            rows = [a, product(p, d), list(range(n)), p]
            try:
                directed_tree(rows)
            except ValueError:
                continue
            check(rows, rng)
            tested += 1
    print(f"Constructed and inverted {tested} connected tables, including 4-simplex flags.")


if __name__ == "__main__":
    main()
