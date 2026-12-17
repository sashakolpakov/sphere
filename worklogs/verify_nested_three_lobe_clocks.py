"""Compare the normalized through-path equation with the actual third map."""
from itertools import permutations
from verify_opposite_clocks_on_two_lobes import compose, inv, orbits, planar
from verify_clock_cycle_substitution import cycles


def from_order(items):
    row = list(range(len(items)))
    for i, j in zip(items, items[1:] + items[:1]):
        row[i] = j
    return tuple(row)


def bank(seq):
    return from_order(tuple(3*i for i in seq) + tuple(3*i+1 for i in reversed(seq))
                      + tuple(3*i+2 for i in seq))


def move_before(order, moving, root):
    if moving == root:
        return from_order(order)
    left = list(order)
    left.remove(moving)
    left.insert(left.index(root), moving)
    return from_order(left)


def check(k):
    numer = tuple(range(k))
    C = from_order(numer)
    U = tuple(3*i+j for i in numer for j in (1, 0, 2))
    V = tuple(3*i+j for i in numer for j in (0, 2, 1))
    Y = inv(compose(V, bank(numer)))
    seen = successful = 0
    for seq in permutations(numer):
        if seq[-1] == 0:
            continue
        S = from_order(seq)
        X = inv(compose(bank(seq), U))
        assert orbits(X, Y) == 1
        i0 = inv(C)[seq[-1]]
        j0 = S[0]
        sp = move_before(seq, i0, seq[0])
        cp = move_before(numer, j0, 0)
        h = compose(S, C)
        eq = compose(h, sp) == compose(cp, h)
        assert eq == planar(X, Y), (k, seq)
        if eq:
            J = compose(C, h)
            cube = compose(h, compose(h, h))
            assert sum(x != y for x, y in zip(compose(J, J), cube)) <= 6
            successful += 1
        seen += 1
    return seen, successful


if __name__ == '__main__':
    for n in range(2, 8):
        print(n, check(n))
