"""The two matching lifts over eight slots, with no full-cycle tests."""

from random import Random

from verify_five_directed_returns import parts
from verify_four_mark_sheet_actions import WORDS
from verify_four_mark_sheet_actions import M as OLD_D
from verify_nine_k33_returns import cyclic_word, first_words
from verify_two_block_five_returns import nullity, relations
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm

# Edge paths are in traversal order, positive letters are a,...,f.
WORDS6 = [(1,), (3,), (1, 2), (3, 2), (4,), (6,), (5, 6), (4, 5)]
R = perm(8, (0, 5, 4, 1), (2, 3, 6, 7))
P0 = (1, 2, 3, 0)
Q0 = (2, 3, 1, 0)


def slots(n, r, i):
    return n * r + i


def make_mate(transport, successors, paths):
    n = len(transport[0])
    mate = [None] * (8 * n)
    labels = [[] for _ in mate]
    for k, j in enumerate(successors):
        step = paths[k]
        for i in range(n):
            p = slots(n, 2 * k + 1, i)
            q = slots(n, 2 * j, transport[step - 1][i] if step else i)
            assert mate[p] is None and mate[q] is None
            mate[p], mate[q] = q, p
            if step:
                labels[p] = [(step - 1) * n + i + 1]
                labels[q] = inverse(labels[p])
    return tuple(mate), labels


def expand_d(w):
    # d = b f^-1 c e^-1 a. For comparing words use the old
    # free basis c,h,D,L,f instead, with h=ba,D=fe,L=f,f_old=a.
    h, D, L, z = (2,), (3,), (4,), (5,)
    paths = [z, (*inverse(z), *h), (1,), OLD_D, (*D, *inverse(L)), L]
    return cyclic_word(
        [t for a in w for t in (paths[a - 1] if a > 0 else inverse(paths[-1 - a]))]
    )


def check(moves):
    a, b, c, d, e, f = moves
    n = len(a)
    assert mul(e, inv(c), f, inv(b), d) == a
    A, E, W = mul(b, a), mul(f, e), mul(f, a)
    assert mul(E, inv(c)) == mul(W, inv(d), A, inv(W))
    if len(parts(*moves)) > 1:
        return
    r = tuple(slots(n, R[k], i) for k in range(8) for i in range(n))
    m, ml = make_mate(moves, P0, [1, 2, 3, 0])
    q, ql = make_mate(moves, Q0, [4, 6, 5, 0])
    assert len(parts(r, m, q)) == 1
    assert (cycles(r), cycles(mul(m, q))) == (2 * n, 4 * n)
    data = c, mul(b, a), mul(f, e), f, a
    old_rels = relations(data, WORDS)
    b1 = nullity(data, old_rels)
    raw = relations(moves, WORDS6)
    face = []
    for mate, labels in ((m, ml), (q, ql)):
        face += first_words(
            range(8 * n), lambda i, mate=mate, labels=labels: (r[mate[i]], labels[i])
        )
    assert sorted(raw) == sorted(face)
    rel = relations(moves, [(4, -2, 6, -3, 5, -1)])
    assert nullity(moves, raw + rel) == b1 and len(rel) == n
    # Compare graph vectors to the five-generator Schreier test.
    x, y = mul(r, m), mul(r, q)
    rows = [
        [1 + p for j in orbit for p in (j, mate[j])]
        for h, mate in ((x, m), (y, q))
        for orbit in parts(h)
    ]
    rank = 8 * n - nullity((perm(8 * n),), rows)
    assert 4 * n + 1 - rank == b1
    i, j, o = (len(parts(*t)) for t in ((r, m), (r, q), (x, y)))
    assert i == len(parts(a, b, c)) and j == len(parts(d, e, f))
    D = cycles(x) + cycles(y)
    assert 4 * n + i + j + o - b1 <= D <= min(4 * n + 2 * i + 2 * j, 4 * n + 2 * o)
    # Tree paths between the v and x slots identify the two shores.
    for k in range(n):
        assert m[7 * n + k] == q[7 * n + k] == k
    assert (
        tuple(
            tuple(h[n * r + i] % n for i in range(n))
            for h, r in ((m, 1), (m, 3), (m, 5), (q, 1), (q, 5), (q, 3))
        )
        == moves
    )
    return b1, i, j


def main():
    assert sorted(expand_d(w) for w in WORDS6) == sorted(
        cyclic_word(list(w)) for w in WORDS
    )
    assert not expand_d([4, -2, 6, -3, 5, -1])
    rng = Random(313)
    for n in (1, 2, 5, 9, 15, 19):
        c = perm(n, tuple(range(n)))
        t = perm(n)
        for _ in range(10):
            a, b, d, e, f = (tuple(rng.sample(range(n), n)) for _ in range(5))
            c0 = mul(f, inv(b), d, inv(a), e)
            check((a, b, c0, d, e, f))
        assert check((t, t, c, c, t, t)) == (0, 1, 1)
        # The first triple fixes every point. The second has e=f^-1 but d=1.
        assert check((t, t, t, t, inv(c), c)) == (0, n, 1)
        for a, f in ((c, t), (t, c)):
            W = mul(f, a)
            Y = mul(W, f, inv(W))
            d = mul(inv(W), c, W)
            assert mul(W, W) == mul(Y, W, a)
            assert check((a, inv(a), c, d, inv(f), f)) == (0, 1, 1)
    print(
        "Eight returning words, graph ranks, disconnected marginals and twisted-square substitution checked."
    )


if __name__ == "__main__":
    main()
