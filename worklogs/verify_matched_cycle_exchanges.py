"""Check the free-letter table, the two trees and anonymous reconstruction."""

from collections import defaultdict
from itertools import permutations, product
from random import Random

from verify_uniform_eight_cycle import cycles, inv, mul, perm, reduce_word, transitive

RED = (5, 6, 8, 10, 11, 19, 20, 21)
CHORDS = ((3, 21), (7, 19), (11, 17))


def table():
    a, b, c, e, t = [[i] for i in range(1, 6)]
    A, C, B, D = [-1, -2], [-3, -4], [-2, -5], [-5, -3]
    tab = [a, b, A, a, b, t, B, b, t, c, D, t, c, e] + [
        c,
        e,
        C,
        c,
        e,
        C,
        c,
        D,
        t,
        B,
        b,
        A,
        a,
        b,
    ]

    def ix(i):
        return i + 1 if i < 12 else i + 3

    sw = perm(24, *CHORDS)
    rows = [(ix(i), ix(i) - 1, ix(sw[i]) + 1) for i in range(24)]
    assert all(not reduce_word(tab[i] + tab[j] + tab[k]) for i, j, k in rows)
    known = {0, 1, 14, 15, 5}
    for i in [
        0,
        1,
        2,
        12,
        13,
        14,
        15,
        16,
        4,
        5,
        6,
        7,
        21,
        20,
        18,
        19,
        8,
        9,
        10,
        17,
        3,
        22,
        23,
    ]:
        assert len(set(rows[i]) - known) == 1
        known.update(rows[i])
    assert len(known) == 28
    pos = defaultdict(list)
    for i in RED:
        for j, x in enumerate(rows[i]):
            pos[x].append((i, j))
    edges = []
    for (i, j), (u, v) in pos.values():
        assert i != u and j != v
        edges.append((i, u))
    for k in range(len(edges)):
        assert transitive(
            *(
                perm(8, (RED.index(i), RED.index(j)))
                for i, j in edges[:k] + edges[k + 1 :]
            )
        )
    return {(i, j): l for pair in pos.values() for (i, j), (k, l) in permutations(pair)}


def build(pairs):
    d = len(pairs)
    n = 24 * d + 1
    shift = perm(n, list(range(n)))
    dual = mul(perm(2 * d, list(range(2 * d))), perm(2 * d, *pairs))
    assert cycles(dual) == 1
    names = [[12 * v + k for v in pair for k in range(12)] for pair in pairs]
    alpha = perm(n, *[(w[i], w[j]) for w in names for i, j in CHORDS])
    cols = (perm(n), inv(shift), mul(shift, alpha))
    assert counts(cols) == (1, 3 * d + 1, n - 3 * d)
    return names, cols, dual


def counts(cols):
    x, y, z = cols
    p, q = mul(x, inv(y)), mul(x, inv(z))
    a, c = mul(p, p, inv(q)), mul(q, q, inv(p))
    assert transitive(a, c)
    return cycles(a), cycles(c), cycles(mul(a, c))


def binary_defect(cols):
    piv = {}
    for x, y, z in zip(*cols):
        v = (1 << x) ^ (1 << y) ^ (1 << z)
        while v:
            k = v.bit_length()
            if k not in piv:
                piv[k] = v
                break
            v ^= piv[k]
    return len(cols[0]) - len(piv)


def check_restore(cols, names, comp, exchanges, rng):
    n = len(cols[0])
    row = list(range(n))
    letter = list(range(n))
    rng.shuffle(row)
    rng.shuffle(letter)
    orig = [[letter[col[i]] for i in inv(row)] for col in cols]
    data = [list(c) for c in orig]
    marks = {(row[w[i]], j): k for w in names for (i, j), k in comp.items()}
    damage = {}
    for i, u, j in exchanges:
        i, u = row[i], row[u]
        assert i not in damage and u not in damage
        data[j][i], data[j][u] = data[j][u], data[j][i]
        damage[i] = (j, True)
        damage[u] = (j, False)
    assert not binary_defect(data)
    recovered = set()
    while damage:
        lookup = [inv(c) for c in data]
        for i, (j, child) in damage.items():
            if not child:
                continue
            todo = [i]
            lost = []
            for x in todo:
                for col in range(3):
                    if x in damage and col == damage[x][0]:
                        continue
                    target = marks[x, col]
                    y = lookup[target][data[col][x]]
                    if y in damage and damage[y][0] == target:
                        lost.append(data[col][x])
                    elif y not in todo:
                        todo.append(y)
            if len(todo) != 8 or sum(x in damage for x in todo) != 1:
                continue
            assert len(lost) == 1
            u = lookup[j][lost[0]]
            assert damage[u] == (j, False)
            recovered.add((i, u, j))
            data[j][i], data[j][u] = data[j][u], data[j][i]
            del damage[i], damage[u]
            break
        else:
            raise AssertionError("no leaf")
    assert recovered == {(row[i], row[u], j) for i, u, j in exchanges}
    assert data == orig
    p = mul(data[0], inv(data[1]))
    alpha = mul(inv(p), data[2], inv(data[0]))
    site = data[0][row[n - 1]]
    order = []
    for _ in range(n):
        site = p[site]
        order.append(site)
    assert mul(inv(order), alpha, order) == mul(cols[1], cols[2])


def noncrossing(dual, pairs, colours):
    pos = {}
    i = 0
    while i not in pos:
        pos[i] = len(pos)
        i = dual[i]
    for idx, (i, j) in enumerate(pairs):
        a, b = sorted((pos[i], pos[j]))
        for k, (u, v) in enumerate(pairs[:idx]):
            if colours[k] == colours[idx] and ((a < pos[u] < b) != (a < pos[v] < b)):
                return False
    return True


def check(pairs, comp, rng):
    d = len(pairs)
    names, cols, dual = build(pairs)
    assert binary_defect(cols) == d
    for seed in range(3):
        ex = []
        for i, w in enumerate(names):
            j = (i + seed) % 3
            a, b = [(5, 19), (5, 19), (8, 19)][j]
            if i + 1 < d:
                ex.append((w[a], names[i + 1][b], j))
            else:
                ex.append((w[a], w[1], j))
        check_restore(cols, names, comp, ex, rng)
    palette = (
        product(range(3), repeat=d)
        if d <= 4
        else [rng.choices(range(3), k=d) for _ in range(14)]
    )
    for colours in palette:
        ex = []
        for w, t in zip(names, colours):
            a, b = CHORDS[t]
            if b in RED:
                a, b = b, a
            assert a in RED and b not in RED
            ex.append((w[a], w[b], 2))
        z = mul(cols[2], perm(len(cols[0]), *((i, j) for i, j, _ in ex)))
        ca, cc, cac = counts((*cols[:2], z))
        assert (cc, cac) == (d + 1, len(z) - 2 * d)
        assert (ca == d + 1) == noncrossing(dual, pairs, colours)
        if ca == d + 1:
            check_restore(cols, names, comp, ex, rng)


if __name__ == "__main__":
    comp = table()
    rng = Random(47123)
    for d in (2, 4, 6, 8):
        for pi in permutations(range(d // 2)):
            pairs = [(i, d + 2 * pi[i // 2] + i % 2) for i in range(d)]
            check(pairs, comp, rng)
        pairs = [(4 * i + j, 4 * i + j + 2) for i in range(d // 2) for j in (0, 1)]
        check([pair[::-1] if rng.randrange(2) else pair for pair in pairs], comp, rng)
    print(
        "Free table, mixed exchanges, dual order, cycle test and anonymous decoding passed."
    )
