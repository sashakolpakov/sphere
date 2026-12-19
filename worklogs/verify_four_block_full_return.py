"""Verify the universal four-block transfer in left-to-right notation."""

from itertools import permutations, product
from random import Random

from verify_five_directed_returns import parts
from verify_minimal_transports import lift
from verify_nine_k33_returns import cyclic_word
from verify_one_common_fixed_site import allowed
from verify_two_block_five_returns import nullity, relations
from verify_two_free_involutions import MOTHER
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm, transitive


def path(*args):
    return mul(*reversed(args))


def chart(p, q):
    return transitive(p, q) and cycles(p) + cycles(q) + cycles(path(p, q)) == len(p) + 2


def compare_words(fine, R, X, S):
    """Contract the indicated edges. Compare actual signed, based arrow lists."""
    d = len(R)
    base = R, X, S
    words = [(1,), (-1, 2), (2,), (3,), (-3, 2), (-1, 3, 1, -3, 2)]
    back = tuple(inv(g) for g in base)
    change = {(1, 0): (-1, 2), (1, 2): (1,), (2, 1): (-2, 3, 1), (2, 2): (-1, -3, 2)}

    def expand(edge):
        bank, i = divmod(abs(edge) - 1, d)
        out = []
        for a in change.get(divmod(bank, 4), ()):
            k = abs(a) - 1
            if a < 0:
                i = back[k][i]
            out.append((k * d + i + 1) * (1 if a > 0 else -1))
            if a > 0:
                i = base[k][i]
        assert i == fine[bank // 4][(abs(edge) - 1) % (4 * d)] % d
        return out if edge > 0 else inverse(out)

    raw = relations(fine, MOTHER)
    converted = [cyclic_word([x for edge in w for x in expand(edge)]) for w in raw]
    small = relations(base, words)
    assert sorted(converted) == sorted(small + [()] * (6 * d))
    assert nullity(fine, raw) == nullity(base, small)
    return nullity(fine, raw)


def check_lift(P, Q, X):
    d = len(P)
    m = cycles(X)
    one = perm(d)
    R, S = path(P, X), path(Q, X)
    Qprime = path(P, Q, inv(P))
    assert chart(P, X) and cycles(S) == 1 and cycles(Q) + m == d + 1
    assert chart(inv(Qprime), S)
    A, B = path(inv(X), S, R), path(inv(R), X)
    x = lift((2, 3, 0, 1), [one] * 4)
    t = lift((1, 0, 2, 3), [B, one, R, one])
    y = lift((3, 2, 1, 0), [one, A, inv(A), one])
    assert path(x, x) == path(y, y) == perm(4 * d)
    xt, ty, xty = path(x, t), path(t, y), path(x, t, y)
    assert cycles(xt) == cycles(ty) == m
    assert cycles(t) == cycles(xty) == 2 * d + 2 - m
    assert chart(x, t) and chart(y, xt) and chart(x, ty)
    assert path(R, B) == X and path(R, inv(X)) == P
    assert path(X, A, inv(R), inv(X)) == Q
    # Read off the four transported families, independently of the basis change.
    defect = compare_words((x, t, y), R, X, S)
    labels = {i: j for j, orbit in enumerate(parts(X), 1) for i in orbit}
    prev = inv(P)
    h = [[labels[i], -labels[prev[i]]] for i in range(d)]
    rows = [h[i] + inverse(h[Q[i]]) for i in range(d)]
    assert nullity((perm(m),), [[1], *rows]) == defect
    if not defect:
        assert chart(y, t)
    return defect


def transfer(a, u, b):
    n = len(a)
    r, d = n // 2, 2 * n
    v = path(u, b)
    assert allowed(a, u, v)
    iu, iv = inv(u), inv(v)
    X = perm(d, *((i, n + i, j, n + j) for i, j in parts(a)))
    P = perm(d, *((i, n + iu[i]) for i in range(n)))
    J = perm(d, *((i, n + iv[i]) for i in range(n)))
    assert chart(P, X) and chart(J, X)
    assert path(P, J, P) == J
    label = {i: j for j, orbit in enumerate(parts(a), 1) for i in orbit}
    w = [[-label[iu[i]], label[i]] for i in range(n)]
    h = [[-label[i % n], label[P[i] % n]] for i in range(d)]
    ranks = [w[i] + w[j] for i, j in parts(b)]
    defect = nullity((perm(r),), [[1], *ranks])
    assert defect == nullity((a, u, b), relations((a, u, b), MOTHER))
    count = 0
    for omit in parts(b):
        # The parity of tree selections is exactly the binary cofactor.
        choices = 0
        for indices in product(*(o for o in parts(b) if o != omit)):
            Q = perm(d, *((i, J[i]) for i in indices))
            if not transitive(Q, X):
                continue
            choices += 1
            H = path(P, Q, P, Q)
            assert all(Q[i] == i or Q[P[i]] == P[i] for i in range(d))
            assert cycles(path(H, X)) == r
            for i in indices:
                assert h[i] == inverse(w[i]) and h[Q[i]] == w[b[i]]
            # Decode from just the signs of the darts and the three permutations.
            assert tuple(X[X[i]] for i in range(n)) == a
            assert tuple(P[X[i]] for i in range(n)) == u
            missing = [i for i in range(n) if H[i] == i]
            assert missing == omit
            assert all(P[H[i]] == b[i] for i in range(n) if i not in missing)
            if choices == 1:
                assert check_lift(P, Q, X) == defect
                count += 1
        assert choices % 2 == (defect == 0)
    return count


def main():
    rng = Random(431564)
    tested = 0
    # Include the more general substitution with P,Q of arbitrary order.
    for d in range(1, 4):
        for P, Q, X in product(permutations(range(d)), repeat=3):
            S = path(Q, X)
            if (
                chart(P, X)
                and cycles(S) == 1
                and cycles(Q) + cycles(X) == d + 1
                and chart(path(P, inv(Q), inv(P)), S)
            ):
                check_lift(P, Q, X)
                tested += 1
    lifted = 0
    for r in (1, 2, 3, 4, 6, 8):
        n = 2 * r
        a = perm(n, *((i, i + 1) for i in range(0, n, 2)))
        u = perm(n, *((i, i + 1) for i in range(1, n - 1, 2)))
        lifted += transfer(a, u, a)
        if n <= 8:
            for _ in range(75):
                u, p = (tuple(rng.sample(range(n), n)) for _ in range(2))
                b = path(p, a, inv(p))
                if allowed(a, u, path(u, b)):
                    lifted += transfer(a, u, b)
    print("Four-block words, charts and inverse readings", tested, lifted)


if __name__ == "__main__":
    main()
