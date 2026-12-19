"""Alternating circuits, interval pivots, and the four-block mother."""

from itertools import combinations, permutations, product
from random import Random

from verify_five_directed_returns import parts
from verify_four_block_full_return import chart, check_lift, path
from verify_uniform_eight_cycle import cycles, inv, perm


def rank(rows):
    basis = {}
    for x in rows:
        while x:
            bit = x.bit_length()
            if bit not in basis:
                basis[bit] = x
                break
            x ^= basis[bit]
    return len(basis)


def differences(values):
    return [x ^ values[0] for x in values[1:]]


def check_exception():
    # A_0 = 0 by translation. H_i + H_0 = e_i + e_0 in quotient coordinates.
    for k in range(2, 6):
        even = [v for v in range(1 << k) if v.bit_count() % 2 == 0]
        tests = [
            (i, j, (1 << j) - (1 << i), (1 << (j + 1)) - (1 << (i + 1)))
            for i, j in combinations(range(k), 2)
        ]
        count = 0
        for tail in product(even, repeat=k - 1):
            A = (0, *tail)
            if any(
                ((A[i] ^ A[j]) & left).bit_count() % 2
                or ((A[i] ^ A[j]) & right).bit_count() % 2 == 0
                for i, j, left, right in tests
            ):
                continue
            count += 1
            F = [sum(((j - i) % k % 2) << j for j in range(k)) for i in range(k)]
            assert differences(F) == list(tail)
            assert rank(tail) == k - 1
        assert count == k % 2


def circuits(P, J):
    result = []
    for orbit in parts(P, J):
        a = [orbit[0]]
        while J[P[a[-1]]] != a[0]:
            a.append(J[P[a[-1]]])
        assert len(a) * 2 == len(orbit)
        result.append((a, [P[i] for i in a]))
    return result


def choose(P, J, X):
    d = len(P)
    unit = {i: 1 << j for j, row in enumerate(parts(X)) for i in row}
    target = cycles(X) - 1
    chosen = []
    Q, current = perm(d), J
    exceptional = []

    def rows(K):
        return [
            x
            for a, b in circuits(P, K)
            for x in differences([unit[i] ^ unit[j] for i, j in zip(a, b)])
        ]

    def add(i, j):
        nonlocal current, Q
        swap = perm(d, (i, j))
        chosen.append(unit[i] ^ unit[j])
        Q = path(swap, Q)
        current = path(swap, current, swap)

    while current != P:
        assert rank(chosen + rows(current)) == target
        a, b = next(o for o in circuits(P, current) if len(o[0]) > 1)
        for i, j in combinations(range(len(a)), 2):
            for bank in (a, b):
                swap = perm(d, (bank[i], bank[j]))
                K = path(swap, current, swap)
                # Check the actual split by recomputing its two pair-index sets.
                lo = i + (bank is b)
                hi = j + (bank is b)
                left, right = set(a[lo:hi]), set(a[:lo] + a[hi:])
                support = set(a)
                pieces = [support.intersection(o) for o in parts(P, K)]
                assert left in pieces and right in pieces
                after = chosen + rows(K) + [unit[bank[i]] ^ unit[bank[j]]]
                assert len(after) == target
                if rank(after) == target:
                    add(bank[i], bank[j])
                    break
            else:
                continue
            break
        else:
            exceptional.append(len(a))
            assert len(a) % 2 == 1
            for i in reversed(a[1:]):
                add(a[0], i)
            assert all(current[i] == P[i] for i in a)
            assert rank(chosen + rows(current)) == target

    assert rank(chosen) == len(chosen) == target
    assert path(inv(Q), P, Q) == J
    assert cycles(Q) == d - target and cycles(path(Q, X)) == 1
    assert list(map(sorted, parts(P, Q))) == list(map(sorted, parts(P, J)))
    return Q, exceptional


def signed(T, P, J, Q, X):
    """Compare signed products against actual potentials for S_3 assignments."""
    labels = {}
    for k, (a, b) in enumerate(circuits(P, J), 1):
        labels.update(dict.fromkeys(a, k))
        labels.update(dict.fromkeys(b, -k))
    assert all(labels[i] == labels[Q[i]] == -labels[P[i]] for i in labels)
    for values in product(permutations(range(3)), repeat=cycles(T) - 1):
        u = {i: values[abs(k) - 1] for i, k in labels.items()}
        for i, k in labels.items():
            if k < 0:
                u[i] = inv(u[i])
        rows = all(path(*(u[i] for i in row)) == perm(3) for row in parts(T))
        g = {0: perm(3)}
        todo = [0]
        consistent = True
        for i in todo:
            for j, value in ((X[i], g[i]), (P[i], path(inv(u[P[i]]), g[i]))):
                if j not in g:
                    g[j] = value
                    todo.append(j)
                consistent &= g[j] == value
        assert len(g) == len(P) and rows == consistent
        if consistent:
            assert all(path(g[i], inv(g[P[i]])) == inv(u[i]) for i in labels)


def test(T, P, J):
    assert chart(T, P) and chart(T, J)
    assert len(parts(P, J)) == cycles(T) - 1
    X = path(T, P)
    Q, exceptional = choose(P, J, X)
    signed(T, P, J, Q, X)
    assert path(P, inv(Q), P, Q, X) == path(P, J, T, P)
    assert check_lift(P, Q, X) == 0
    return exceptional


def block(k, exceptional=False):
    # One circuit. Ordinary blocks have a singleton T row. Exceptional
    # ones have two signed powers of odd length k, giving the group C_k.
    P = perm(2 * k, *((2 * i, 2 * i + 1) for i in range(k)))
    J = perm(2 * k, *((2 * i + 1, (2 * i + 2) % (2 * k)) for i in range(k)))
    T = path(J, P) if exceptional else perm(2 * k, tuple(range(1, 2 * k)))
    return T, P, J


def join(first, second, rng):
    n = len(first[0])
    T, P, J = [a + tuple(n + i for i in b) for a, b in zip(first, second)]
    return path(T, perm(len(T), (rng.randrange(n), rng.randrange(n, len(T))))), P, J


def main():
    check_exception()
    rng = Random(8934)
    for k in range(1, 13):
        test(*block(k))
        if k > 1 and k % 2:
            assert test(*block(k, True)) == [k]
    for _ in range(20):
        data = block(rng.randrange(1, 7))
        for _ in range(rng.randrange(1, 3)):
            data = join(data, block(rng.choice([1, 3, 5]), rng.randrange(2)), rng)
        test(*data)
    print("Interval splits, all-failed matrices, signed products and lifts verified")


if __name__ == "__main__":
    main()
