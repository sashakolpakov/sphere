"""Verify the three-block commutator and both potential readings."""

from itertools import permutations, product
from random import Random

from verify_five_directed_returns import parts
from verify_four_block_full_return import chart, path
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, inv, perm


def power(p, k):
    q = perm(len(p))
    for _ in range(k):
        q = path(q, p)
    return q


def full(d, step=1):
    return tuple((i + step) % d for i in range(d))


def labels(p):
    return {i: j for j, orbit in enumerate(parts(p)) for i in orbit}


def check(P, Q, R, S, nonabelian=False):
    d = len(P)
    s = path(inv(P), Q)
    C = path(inv(R), s, R, inv(s))
    assert cycles(s) == 1
    assert cycles(P) + cycles(Q) == cycles(R) + cycles(S) == d + 1
    assert C == path(inv(S), inv(P), S, P)
    A = tuple(range(d, 2 * d)) + Q + tuple(i + 2 * d for i in P)
    W = R + tuple(range(2 * d, 3 * d)) + tuple(i + d for i in S)
    assert cycles(A) == cycles(W) == d + 1
    assert chart(A, path(inv(W), inv(A), W))
    comm = path(A, W, inv(A), inv(W))
    assert cycles(comm) == d and power(comm, 3) == perm(3 * d)
    # Compare positive words with each lifted cycle in its actual order.
    x = [labels(R)[i] + 1 for i in range(d)]
    y = [labels(S)[i] + cycles(R) + 1 for i in range(d)]
    words = [[a for i in row for a in (x[i], y[i])] for row in parts(Q)]
    words.extend([y[i] for i in row] for row in parts(P))
    fine = x + y + y
    assert words == [[fine[i] for i in row] for row in parts(A)]
    assert all(fine[i] == fine[W[i]] for i in range(3 * d))
    defect = nullity((perm(d + 1),), words)
    prev = inv(s)
    rows = [[i + 1, prev[i] + 1, R[i] + 1, prev[R[i]] + 1] for i in range(d)]
    rows.extend([i + 1, P[i] + 1, S[i] + 1, P[S[i]] + 1] for i in range(d))
    assert defect == nullity((perm(d),), [[1], *rows])
    if defect == 0:
        U, V = path(s, R, prev), path(inv(P), S, P)
        r, u = len(parts(R, U)), len(parts(S, V))
        assert len(parts(R, U, S, V)) == 1
        assert cycles(C) == r + u - 1
        assert 2 * cycles(R) + cycles(C) == d + 2 * r
        assert 2 * cycles(S) + cycles(C) == d + 2 * u
    if nonabelian:
        one = perm(3)
        group = list(permutations(range(3)))
        solutions = {
            g
            for g in product(group, repeat=d + 1)
            if all(path(*(g[a - 1] for a in w)) == one for w in words)
        }
        found = set()
        for tail in product(group, repeat=d - 1):
            f = (one, *tail)
            xx = [path(inv(f[prev[i]]), f[i]) for i in range(d)]
            yy = [path(inv(f[i]), f[P[i]]) for i in range(d)]
            if all(xx[i] == xx[R[i]] and yy[i] == yy[S[i]] for i in range(d)):
                vals = tuple(xx[o[0]] for o in parts(R)) + tuple(
                    yy[o[0]] for o in parts(S)
                )
                assert vals not in found
                found.add(vals)
        assert solutions == found
    return defect


def signed(L, a, nonabelian=False):
    d = len(L)
    m = d // 2
    Q = tuple((-i) % d for i in range(d))
    s = full(d)
    P, R = path(s, Q), path(full(d, a), L)
    assert path(L, Q) == path(Q, L)
    J = path(inv(L), P, L)
    S = list(range(d))
    for orbit in parts(P, J):
        start = next((i for i in orbit if i == P[i]), orbit[0])
        bank = [start]
        while True:
            j = J[bank[-1]]
            if j == bank[-1] or P[j] == start:
                break
            bank.append(P[j])
        for i, j in zip(bank, bank[-1:] + bank[:-1]):
            S[i] = j
    S = tuple(S)
    assert path(inv(S), P, S) == J
    assert cycles(path(P, J)) == 2 * len(parts(P, J)) - 1
    numerical = 2 * cycles(R) + cycles(path(s, inv(L), inv(s), L)) == d + 2
    assert numerical == (cycles(R) + cycles(S) == d + 1)
    if not numerical:
        return False
    check(P, Q, R, S, nonabelian)
    if nonabelian:
        one = perm(3)
        names = labels(R)
        for vals in product(permutations(range(3)), repeat=cycles(R)):
            x = [vals[names[i]] for i in range(d)]
            y = [None] * d
            y[0] = inv(x[0])
            for i in range(1, m + 1):
                y[i] = path(inv(x[i]), y[i - 1], inv(x[-i]))
                y[-i] = inv(y[i - 1])
            if y[m] != one:
                continue
            intervals = all(
                inv(y[L[i]]) == path(*(x[(j - a) % d] for j in range(-i, i + 1)))
                for i in range(m + 1)
            )
            assert intervals == all(y[i] == y[S[i]] for i in range(d))
    return True


def inflate(g, w):
    n = len(g) // 2
    m = n * w
    d = 2 * m + 1
    blocks = [(0,)] + [tuple(range(i, i + w)) for i in range(1, d, w)]
    L = tuple(j for i in g for j in blocks[i])
    s, t = full(d), full(len(g))
    assert cycles(path(s, L)) == cycles(path(t, power(g, w)))
    assert cycles(path(s, inv(L), inv(s), L)) == 2 * n * (w - 1) + cycles(
        path(t, inv(g), inv(t), g)
    )
    sites = labels(path(s, L))
    for i, block in enumerate(blocks[1:], 1):
        it = i
        for j in reversed(block):
            assert sites[j] == sites[blocks[it][-1]]
            it = g[it]
    return signed(L, 1)


def main():
    d = 3
    for P, R, S in product(permutations(range(d)), repeat=3):
        Q = path(P, full(d))
        if cycles(P) + cycles(Q) == cycles(R) + cycles(S) == d + 1 and path(
            inv(R), full(d), R, full(d, -1)
        ) == path(inv(S), inv(P), S, P):
            check(P, Q, R, S, True)
    rng = Random(34964)
    tested = powers = 0
    for n in range(1, 8):
        for _ in range(24):
            d = 2 * n + 1
            p = [rng.choice((i, d - i)) for i in rng.sample(range(1, n + 1), n)]
            L = (0, *p, *(d - i for i in reversed(p)))
            tested += signed(L, rng.randrange(d), n <= 2)
            powers += inflate(L, rng.randrange(1, 5))
    assert tested and powers
    print("Three-block potentials, signed paths and power comparisons verified")


if __name__ == "__main__":
    main()
