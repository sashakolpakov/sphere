"""Verify the modular reduction, its quaternion table, and its deck marker."""

from itertools import combinations, product

from verify_five_directed_returns import parts
from verify_four_block_full_return import path
from verify_nine_quaternion_comparisons import SQUARES, cyclic_class, square_word
from verify_three_quaternion_returns import quaternion_multiply
from verify_uniform_eight_cycle import inv, perm, transitive

RED = {(0, 0): "A", (2, 0): "B", (1, 1): "C", (3, 1): "D"}
BLUE = {(0, 1): "0", (1, 0): "1", (2, 1): "2", (3, 0): "3"}
SLOTS = list(product((1, -1), range(3), product(range(4), range(2))))
TABLE = ((0, 0, 0, 0), (0, 0, 1, 1), (0, 0, 0, 2), (0, 0, 0, 3))


def matrix_check():
    def times(x, y):
        a, b, c, d = x
        e, f, g, h = y
        return (
            (a * e + b * g) % 3,
            (a * f + b * h) % 3,
            (c * e + d * g) % 3,
            (c * f + d * h) % 3,
        )

    one, b, z = (1, 0, 0, 1), (0, 1, 1, 0), (1, 1, 0, 1)
    group = [one]
    for i in group:
        for j in (b, z):
            if times(i, j) not in group:
                group.append(times(i, j))
    x = times(b, z)
    x2 = times(x, x)
    assert len(group) == 48 and times(x2, x2) == (2, 0, 0, 2)
    w = times(times(x2, x), z)
    assert w != one and times(w, w) == one


def cross(sign, i, q):
    r = ((0, 0), (0, 1), (1, 0)) if sign == 1 else ((0, 0), (2, 1), (3, 0))
    return -sign, i, quaternion_multiply(q, r[i])


def regular():
    b = tuple(SLOTS.index(cross(*x)) for x in SLOTS)
    z = tuple(SLOTS.index((s, (i + s) % 3, q)) for s, i, q in SLOTS)
    assert path(b, b) == path(z, z, z) == perm(48) and transitive(b, z)
    step = (inv(z), b, z, b, z, b)
    w = path(*step)
    assert all(len(o) == 2 for o in parts(w))
    rect = {}
    for start in range(48):
        word = ""
        vertices = []
        j = start
        for move in step * 2:
            s, i, q = SLOTS[j]
            if move == b and i:
                word += (" ur" if s == 1 else " UR")[i]
                vertices.append(q)
            j = move[j]
        assert j == start and len(set(vertices)) == 4
        if SLOTS[start][0] == 1:
            assert word == ("rUru", "RUrU", "uuRR")[SLOTS[start][1]]
        row = "".join(sorted(RED[q] for q in vertices if q in RED))
        col = "".join(sorted(BLUE[q] for q in vertices if q in BLUE))
        rect[start] = row + col
    assert set(rect.values()) == {r + c for r in SQUARES for c in SQUARES[r]}
    return b, z, rect


def verify_rectangles(rect):
    before = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 4, 5, 6), (0, 7, 8, 9))
    eliminated = ["AB01", "AB23", "AC01", "AC02", "AD01", "AD12"]
    expected = [(1,), (2, -3), (4,), (5,), (7,), (7, -8)]
    for label, target in zip(eliminated, expected):
        assert cyclic_class(square_word(before, label[:2], label[2:])) == cyclic_class(
            target
        )
    classes = {k: cyclic_class(square_word(TABLE, k[:2], k[2:])) for k in rect.values()}
    assert set(classes.values()) == {
        cyclic_class((i, -j)) for i, j in combinations(range(4), 2)
    } | {()}
    assert {k for k in classes if not classes[k]} == {
        "AB01",
        "AB23",
        "AC01",
        "AC02",
        "AC12",
        "AD01",
        "AD12",
        "BC01",
        "BD01",
        "CD12",
    }
    return {i for i, k in rect.items() if not classes[k]}


def check_deck(b, z, marked):
    assert [
        [i % 8 for i in range(j, j + 8) if i in marked] for j in range(0, 48, 8)
    ] == [[0, 2, 3], [1, 2, 7], [0, 4, 5, 7], [0, 1, 3], [0, 1, 3, 4], [2, 5, 7]]
    r = path(inv(z), b, inv(z), b)
    u = path(z, b, z, b)
    candidates = [i for i in marked if r[i] in marked and u[r[i]] in marked]
    assert sorted(candidates) == [0, 35]
    assert [i for i in candidates if inv(r)[i] not in marked] == [0]
    for j in range(48):
        deck = {0: j}
        known = [0]
        for i in known:
            for move in (b, z):
                if move[i] not in deck:
                    known.append(move[i])
                    deck[move[i]] = move[deck[i]]
                assert deck[move[i]] == move[deck[i]]
        assert len(set(deck.values())) == 48
        assert ({deck[i] for i in marked} == marked) == (j == 0)


def lift(b, z, mark):
    # Some comparisons have fixed points. Test the entire transported fibre.
    for d in (4, 7):
        colours = [perm(d), perm(d, (0, 1)), perm(d, (1, 2)), perm(d, tuple(range(d)))]
        B, Z = [], []
        for i, (_, _, q) in enumerate(SLOTS):
            p = SLOTS[b[i]][2]
            if p == q:
                transport = colours[0]
            else:
                j, k = (q, p) if q in RED else (p, q)
                transport = colours[TABLE["ABCD".index(RED[j])][int(BLUE[k])]]
                if q in BLUE:
                    transport = inv(transport)
            B.extend(d * b[i] + t for t in transport)
            Z.extend(d * z[i] + t for t in range(d))
        assert path(B, B) == path(Z, Z, Z) == perm(48 * d) and transitive(B, Z)
        W = path(inv(Z), B, Z, B, Z, B)
        W2 = path(W, W)
        assert {
            i for i in range(48) if all(W2[i * d + j] == i * d + j for j in range(d))
        } == mark


if __name__ == "__main__":
    matrix_check()
    b, z, rect = regular()
    mark = verify_rectangles(rect)
    check_deck(b, z, mark)
    lift(b, z, mark)
    print(
        "Quaternion words, 24 rectangles, 48 deck maps and the distinguished projection verified"
    )
