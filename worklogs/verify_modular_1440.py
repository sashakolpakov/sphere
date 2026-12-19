"""Order-three modular transfer. Verify word reductions and both deck tests."""

from collections import Counter
from itertools import combinations

from verify_modular_regular_48 import BLUE, RED, TABLE
from verify_nine_k33_returns import cyclic_word
from verify_nine_quaternion_comparisons import cyclic_class
from verify_three_quaternion_returns import quaternion_multiply
from verify_uniform_eight_cycle import inv, inverse, mul, perm

# (zero-based relator, one-based letter). The 17th and 24th letters survive.
CUTS = [
    (0, 3), (1, 2), (2, 5), (4, 1), (6, 7), (10, 26), (18, 6), (20, 12),
    (26, 4), (28, 28), (36, 14), (50, 29), (57, 31), (5, 30), (7, 10),
    (8, 25), (9, 21), (11, 15), (14, 8), (15, 16), (16, 9), (22, 13),
    (23, 11), (24, 22), (30, 20), (31, 18), (35, 23), (46, 27), (3, 19),
]
WORDS = ((24, -17, 24, 17), (-24, -17, 24, -17), (17, 17, -24, -24))
ACTIVE = {19, 21, 29, 33, 41, 43, 44, 47, 54, 55, 56, 58}


def graph():
    # Right multiplication by permutations. The permutations are composed as functions.
    b = perm(5, (0, 1), (2, 3))
    z = perm(5, (0, 2, 4))
    gens = (b, mul(z, b, inv(z)), mul(inv(z), b, z))
    vertices = [perm(5)]
    tree = set()
    for i, p in enumerate(vertices):
        for t in gens:
            nxt = mul(p, t)
            if nxt not in vertices:
                tree.add((i, len(vertices)))
                vertices.append(nxt)
    assert len(vertices) == 60
    adj = [[vertices.index(mul(p, t)) for t in gens] for p in vertices]
    edges = {(i, j) for i, neighbours in enumerate(adj) for j in neighbours if i < j}
    labels = {e: i for i, e in enumerate(sorted(edges - tree), 1)}
    assert len(labels) == 31
    t = mul(b, z)
    w = mul(t, t, t, z)
    assert w != perm(5) and mul(w, w, w) == perm(5)

    rows = []
    for i, p in enumerate(vertices):
        j, a = i, 0
        word, steps = [], []
        for _ in range(3):
            # b z b z b Z, with a the current C3 coordinate.
            for sign in (1, 1, -1):
                steps.append(a)
                nxt = adj[j][a]
                x = labels.get((min(j, nxt), max(j, nxt)), 0)
                if x:
                    word.append(x if j < nxt else -x)
                j, a = nxt, (a + sign) % 3
            p = mul(p, w)
            assert mul(vertices[j], (perm(5), z, inv(z))[a]) == p
        assert (j, a) == (i, 0) and steps == [0, 1, 2, 1, 2, 0, 2, 0, 1]
        rows.append(word)
    return vertices, w, rows


def replace(word, letter, image):
    return [y for x in word for y in (
        image if x == letter else inverse(image) if x == -letter else [x]
    )]


def eliminate(original):
    rows = [list(w) for w in original]
    substitutions = []
    for j, x in CUTS:
        row = rows[j]
        (k,) = [i for i, y in enumerate(row) if abs(y) == x]
        image = row[k+1:] + row[:k]
        if row[k] > 0:
            image = inverse(image)
        substitutions.append((x, image))
        rows = [list(cyclic_word(replace(w, x, image))) for w in rows]
        assert not rows[j]
    assert set(range(1, 32)) - {x for x, _ in substitutions} == {17, 24}
    # Evaluate the original unsimplified walks on the resulting two letters.
    maps = {17: [17], 24: [24]}
    for x, image in reversed(substitutions):
        maps[x] = [a for y in image for a in (
            maps[y] if y > 0 else inverse(maps[-y])
        )]
    for row, old in zip(rows, original):
        raw = [a for y in old for a in (maps[y] if y > 0 else inverse(maps[-y]))]
        assert cyclic_word(raw) == tuple(row)
    assert {i for i, row in enumerate(rows) if row} == ACTIVE
    assert Counter(map(tuple, rows)) == Counter({
        (): 48, cyclic_word(WORDS[0]): 6, cyclic_word(WORDS[1]): 2, cyclic_word(WORDS[2]): 4
    })


def quotient_deck(vertices, w):
    support = {vertices[i] for i in ACTIVE}
    keep = []
    for h in vertices:
        for power in (perm(5), w, inv(w)):
            if {mul(h, i, power) for i in support} == support:
                keep.append((h, power))
    assert keep == [(perm(5), perm(5))]


def quaternion_deck():
    moves = {24: (1, 0), -24: (3, 0), 17: (0, 1), -17: (2, 1)}
    labels = set()
    marked = []
    for word in WORDS:
        fixed = set()
        for start in (*RED, *BLUE):
            p = start
            walk = []
            for x in word:
                q = quaternion_multiply(p, moves[x])
                a, b = (p, q) if p in RED else (q, p)
                val = TABLE["ABCD".index(RED[a])][int(BLUE[b])]
                walk.append(val if p in RED else -val)
                p = q
            assert p == start
            label = cyclic_class(walk)
            if label:
                labels.add(label)
            else:
                fixed.add(start)
        marked.append(len(fixed))
    assert labels == {cyclic_class((i, -j)) for i, j in combinations(range(4), 2)}
    assert marked == [3, 3, 4]


if __name__ == "__main__":
    points, step, rows = graph()
    eliminate(rows)
    quotient_deck(points, step)
    quaternion_deck()
    print("60 signed rows, 29 eliminations, 12 active returns and both projection tests")
