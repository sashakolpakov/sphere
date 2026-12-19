"""Verify both universal fixed slot lifts with signed paths and literal returns."""

from itertools import combinations
from random import Random

from verify_five_directed_returns import parts
from verify_nine_k33_returns import cyclic_word, first_words
from verify_twelve_slot_action import packets
from verify_two_block_five_returns import nullity, relations
from verify_uniform_eight_cycle import inv, inverse, mul, perm, transitive

SEED = {
    3: ((0, 1), (2, 6), (3, 9), (4, 7), (5, 11), (8, 10)),
    6: ((0, 1), (2, 3), (4, 8), (5, 9), (6, 7), (10, 11)),
}
PAIR = {
    3: [(1, -2), (1, 1, 2), (1, 2, 2)],
    6: [(1, -2), (1, 1, 1, 2, 2, 2)],
}
TABLE = [(1,), (2,), (3,), (1, -2), (1, -3), (2, -3)]
SLOT = [(1,), (2,), (1, 2), (3,), (1, 3), (2, 3)]


def backwards(w):
    return tuple(inverse(w))


def paths(q):
    if q == 3:
        return [(), (-2, 1), (-2,), (-1,), (-2,), (1,)]
    k = (2, 1, -2, -1)
    h = backwards(k) + (-1,) + k
    return [h, k, (2,), (1,), (2,), (2,)]


def family(words):
    return {cyclic_word(w) for w in words} - {()}


def substitute(words, images):
    def get(i):
        w = images[abs(i) - 1]
        return w if i > 0 else backwards(w)

    return family([j for i in w for j in get(i)] for w in words)


def signs(q):
    s = [0] * 12
    for j, (u, v) in enumerate(SEED[q], 1):
        s[u], s[v] = j, -j
    return s


def slot_words(q):
    s = signs(q)
    return [
        tuple(s[i] for i in orbit)
        for g in packets(1)
        for orbit in parts(mul(g, perm(12, *SEED[q])))
    ]


def squares():
    # Edge letters after diagonal contraction, indexed exactly as in relations().
    g = [[0] * 3 for _ in range(3)]
    for i in range(3):
        g[i][(i + 1) % 3] = i + 1
        g[(i + 1) % 3][i] = -i - 4
    pairs = list(combinations(range(3), 2))
    words = [
        cyclic_word([g[i][j], -g[k][j], g[k][l], -g[i][l]])
        for i, k in pairs
        for j, l in pairs
    ]
    step = (1, 2, 0)
    assert sorted(words) == sorted(
        cyclic_word(w) for w in relations((step, step), PAIR[3])
    )


def symbolic():
    assert substitute(slot_words(3), paths(3)) == family(PAIR[3])
    c = (1, 2, -1, -2, 1, 2, 1, -2, -1, 2, 1, -2)
    mixed = (2,) + c + (-2,) + backwards(c)
    long = [(1,), (2,), mixed]
    assert substitute(slot_words(6), paths(6)) == family(long)

    # Project through both swaps. B inverse can be replaced by B only
    # after its two-step returns, so keep the signs until this point.
    swap, one = (1, 0), (0, 1)
    layer = relations((one, swap), long)
    reduced = substitute(layer, [(1,), (2,), (), ()])
    assert reduced == family([(1,), (2,), (1, -2, 1, 2, -1, 2, -1, 2, -1, -2, 1, -2)])
    # A = JB. The two B arrows are inverse and both contract.
    banks = relations((swap, swap), list(reduced))
    assert substitute(banks, [(1,), (-2,), (), ()]) == family(PAIR[6])

    # Read all first returns on the clocks, retaining x,y,p on the seam
    # and the two exceptional R positions.
    table = substitute(TABLE, [(1,), (-3,), (-3, -2)])
    for q in (3, 6):
        forward = perm(q, tuple(range(q)))
        arrows = [()] * (2 * q)
        arrows[q - 1] = arrows[-1] = (3,)
        arrows[q], arrows[q + 1] = (1,), (2,)
        assert substitute(relations((forward, forward), PAIR[q]), arrows) == table


def evaluate(gens, word):
    p = perm(len(gens[0]))
    for i in word:
        g = gens[abs(i) - 1]
        p = mul(g if i > 0 else inv(g), p)
    return p


def defect(gens, words):
    return nullity(gens, relations(gens, words))


def swap(n):
    return tuple((i + n) % (2 * n) for i in range(2 * n))


def banks(g, h):
    return g + tuple(i + len(g) for i in h)


def check_pair(q, p, r):
    n = len(p)
    if q == 3:
        gens = p, r
    else:
        j, b = banks(p, inv(r)), swap(n)
        a = mul(b, j)
        gens = banks(a, b), swap(2 * n)
    t = tuple(evaluate(gens, w) for w in paths(q))
    s = signs(q)
    u = [None] * (12 * len(t[0]))
    for g, (a, b) in zip(t, SEED[q]):
        for i, j in enumerate(g):
            v, w = 12 * i + a, 12 * j + b
            u[v], u[w] = w, v
    e, f = packets(len(t[0]))
    u = tuple(u)
    assert transitive(e, f, u) == transitive(p, r)
    assert defect((e, f, u), SLOT) == defect((p, r), PAIR[q])

    # Signed packet edges in the two actual mixed families.
    def step(i, g):
        v = u[i]
        k = s[i % 12]
        edge = (abs(k) - 1) * len(t[0]) + (i if k > 0 else v) // 12 + 1
        return g[v], [edge if k > 0 else -edge]

    raw = [
        w for g in (e, f) for w in first_words(range(len(u)), lambda i, g=g: step(i, g))
    ]
    assert sorted(raw) == sorted(cyclic_word(w) for w in relations(t, slot_words(q)))

    def read(slot):
        return tuple(u[i] // 12 for i in range(slot, len(u), 12))

    if q == 3:
        assert [i for i in range(len(u)) if u[i] == e[i]] == list(range(0, len(u), 12))
        assert (read(8), inv(read(5))) == (p, r)
    else:
        first = read(5)
        j = mul(tuple(i - 2 * n for i in first[2 * n :]), first[: 2 * n])
        assert j == banks(p, inv(r))


def advance(row):
    n, q = len(row[0]), len(row)
    return tuple(n * ((k + 1) % q) + i for k, g in enumerate(row) for i in g)


def table_lift(q, u, v, w):
    n = len(u)
    x, y, p = u, mul(v, inv(w)), inv(v)
    one = perm(n)
    left = advance([one] * (q - 1) + [p])
    right = advance([x, y] + [one] * (q - 3) + [p])
    assert transitive(u, v, w) == transitive(left, right)
    assert defect((u, v, w), TABLE) == defect((left, right), PAIR[q])
    assert u == tuple(i - n for i in right[:n])
    assert v == inv(left[-n:])
    assert w == inv(mul(left[-n:], tuple(i - 2 * n for i in right[n : 2 * n])))
    check_pair(q, left, right)


def main():
    symbolic()
    squares()
    rng = Random(1381)
    for n in range(1, 7):

        def pick(n=n):
            return tuple(rng.sample(range(n), n))

        for q in (3, 6):
            table_lift(q, perm(n), perm(n), perm(n, tuple(range(n))))
            for _ in range(3):
                check_pair(q, pick(), pick())
                table_lift(q, pick(), pick(), pick())
    print(
        "Both fixed seed lifts, signed returns, table clocks, ranks and readback passed."
    )


if __name__ == "__main__":
    main()
