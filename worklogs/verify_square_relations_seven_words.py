"""Construct square actions and verify the seven-word transfer by group eliminations.

Input uses stations 0..n-1, colours 0..d-1 and zero-based square indices.
omega[u, c] lists incident square indices in the input cyclic order.
"""

from itertools import permutations

from verify_all_commuting_registers import based, double
from verify_five_directed_returns import parts
from verify_individual_cycle_thinning import rotations
from verify_two_stem_rotation_transfers import rank
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm, transitive


def plane(p, q):
    return cycles(p) + cycles(q) + cycles(mul(p, q)) == len(p) + 2 * len(parts(p, q))


def common_cycle(alpha, beta):
    """Merge alpha cycles on a shortest path to beta through a full cycle."""
    n = len(alpha)
    assert n and transitive(alpha, beta) and plane(alpha, inv(beta))
    gamma = alpha
    while cycles(gamma) > 1:
        labels = {i: cycle[0] for cycle in parts(gamma) for i in cycle}
        step = mul(inv(gamma), beta)
        i = next(i for i in range(n) if labels[i] != labels[step[i]])
        gamma = mul(gamma, perm(n, (i, step[i])))
    for rho in (alpha, beta):
        assert cycles(rho) + cycles(mul(inv(rho), gamma)) == n + 1
    return parts(gamma)[0]


def check_links(n, d, squares, omega):
    assert len(squares) == (n - 1) * (d - 1) and min(n, d) >= 2
    left = {i for i, _, _, _ in squares}
    right = {j for _, j, _, _ in squares}
    assert not left & right and left | right == set(range(n))
    expected = {(u, c): [] for u in range(n) for c in range(d)}
    for e, (i, j, a, b) in enumerate(squares):
        assert a != b
        for u in (i, j):
            for c in (a, b):
                expected[u, c].append(e)
    assert set(expected) == set(omega)
    for key, edges in expected.items():
        assert edges and sorted(omega[key]) == edges
    for u in range(n):
        labels = [e for e, (i, j, _, _) in enumerate(squares) if u in (i, j)]
        darts = {
            (e, c): 2 * t + k
            for t, e in enumerate(labels)
            for k, c in enumerate(squares[e][2:])
        }
        turn = rotations([[darts[e, c] for e in omega[u, c]] for c in range(d)])
        flip = tuple(i ^ 1 for i in range(len(turn)))
        assert transitive(turn, flip) and plane(turn, flip)
    orders = {}
    for c in range(d):
        labels = [e for e, (_, _, a, b) in enumerate(squares) if c in (a, b)]
        index = {e: k for k, e in enumerate(labels)}
        alpha, beta = (
            rotations([[index[e] for e in omega[u, c]] for u in side])
            for side in (left, right)
        )
        orders[c] = [labels[k] for k in common_cycle(alpha, beta)]
    return left, right, orders


def build(n, d, squares, omega):
    left, right, orders = check_links(n, d, squares, omega)
    # An x slot has even number and its r slot follows it.
    x = {
        (e, c): 4 * e + 2 * k
        for e, square in enumerate(squares)
        for k, c in enumerate(square[2:])
    }
    p = rotations(
        [
            [x[e, c] + (u in right) for e in omega[u, c]]
            for u in range(n)
            for c in range(d)
        ]
    )
    q = rotations(
        [[4 * e, 4 * e + 2] for e in range(len(squares))]
        + [[x[e, c] + 1 for e in reversed(orders[c])] for c in range(d)]
    )
    h = tuple(i ^ 1 for i in range(len(p)))
    pp = mul(h, p, inv(h))
    assert plane(p, q) and plane(pp, q)
    assert len(parts(p, q)) == len(left) + d
    assert len(parts(pp, q)) == len(right) + d
    assert transitive(p, q, h)
    return p, q, h


def layers(p, q, h):
    k = len(p)
    a = p + tuple(range(k, 2 * k))
    b = perm(k) + tuple(i + k for i in q)
    diagonal = h + tuple(i + k for i in h)
    swap = tuple(range(k, 2 * k)) + perm(k)
    y = mul(inv(diagonal), swap)
    assert transitive(a, b, diagonal, y)
    assert mul(y, diagonal) == mul(diagonal, y) == swap
    return a, b, diagonal, y


def return_presentation(a, b, h, y):
    # Direct traversal in a, b, h, T coordinates.
    words = [
        (3, 4, -3, -4),
        (1,),
        (2,),
        (3,),
        (2, 4),
        (1, 4),
        (1, 2, 4),
        (2, 4, -3, 1, 3),
    ]
    return based((a, b, h, mul(h, y)), words)


def small_groups(n, d, squares, omega):
    # Pin station 1 and colour 1.
    names = [(u, c) for u in range(n) for c in range(d) if u != 1 and c != 1]
    v = {pair: k + 1 for k, pair in enumerate(names)}
    first = []
    for i, j, c, other in squares:
        row = [
            v.get((j, c), 0),
            v.get((i, c), 0),
            -v.get((i, other), 0),
            -v.get((j, other), 0),
        ]
        first.append([x for x in row if x])
    second = [
        [(e + 1) * (1 if c == squares[e][2] else -1) for e in omega[u, c]]
        for u in range(n)
        for c in range(d)
    ]
    return first, second


def example(n, d):
    squares = [(i, 1, c, c + 1) for i in range(n) if i != 1 for c in range(d - 1)]
    omega = {
        (u, c): [
            e for e, (i, j, a, b) in enumerate(squares) if u in (i, j) and c in (a, b)
        ]
        for u in range(n)
        for c in range(d)
    }
    if (n, d) == (3, 3):
        omega[1, 1] = [0, 1, 3, 2]
    return squares, omega


def binary_rank(words):
    rows = []
    for word in words:
        row = 0
        for letter in word:
            row ^= 1 << (abs(letter) - 1)
        rows.append(row)
    return rank(rows)


def repeated_square():
    # In a product of two paths replace the central square with a second
    # copy of the first. The rotations still satisfy both plane conditions.
    pairs = [(i, j) for i in range(3) for j in range(3) if (i, j) != (1, 1)] + [(0, 0)]
    squares = [(i + i % 2, i + 1 - i % 2, j, j + 1) for i, j in pairs]
    omega = {}
    for u in range(4):
        for c in range(4):
            order = []
            for x, y in ((-1, -1), (-1, 0), (0, 0), (0, -1)):
                ids = [k for k, pair in enumerate(pairs) if pair == (u + x, c + y)]
                order.extend(reversed(ids) if (u, c) == (1, 0) else ids)
            omega[u, c] = order
    action = layers(*build(4, 4, squares, omega))
    first, second = small_groups(4, 4, squares, omega)
    assert binary_rank(first) == binary_rank(second) == len(squares) - 1
    rows = return_presentation(*action)
    assert binary_rank(rows) == 4 * len(action[0]) - 2


def main():
    # Include non-involutive rotations whose inverses are different.
    count = 0
    for k in range(1, 5):
        for a in permutations(range(k)):
            for b in permutations(range(k)):
                if transitive(a, b) and plane(a, inv(b)):
                    common_cycle(a, b)
                    count += 1
    print(f"Checked common extensions on {count} small transitive plane pairs.")
    for n, d in ((2, 2), (2, 3), (3, 2), (3, 3)):
        squares, omega = example(n, d)
        for words in small_groups(n, d, squares, omega):
            eliminate(words, len(squares))
        action = layers(*build(n, d, squares, omega))
        m = len(action[0])
        assert m == 8 * len(squares)
        eliminate(return_presentation(*action), 4 * m)
        if m <= 16:
            double(*action, solve=True)
        print(
            f"{n} stations, {d} colours, {m} sites, both groups and based returns trivial."
        )
    bad = omega.copy()
    bad[1, 1] = [0, 3, 1, 2]
    try:
        check_links(n, d, squares, bad)
    except AssertionError:
        pass
    else:
        raise AssertionError("An interlaced double edge passed the plane test")
    repeated_square()
    print("The interlaced order failed planarity and the repeated square failed rank.")


if __name__ == "__main__":
    main()
