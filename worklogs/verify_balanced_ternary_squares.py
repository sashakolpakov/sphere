"""Compare ternary branch determinants, square relations and actual return ranks."""

from random import Random

from regina.engine import MatrixInt
from verify_binary_four_return_rank import rank
from verify_ternary_orders import inverse, multiply, orders, rows, tree
from verify_ternary_pfaffians import signed
from verify_transport_folds import blocks
from verify_two_block_return_endomorphism import eliminate


def square(shape, bits, pi):
    r = len(pi)
    _, _, _, a, b, h, letters, _ = orders(shape, bits, pi)
    t = tuple(range(1, r)) + (0,)
    u = inverse(tuple(i // 2 for i in b[::2]))
    v = tuple(i // 2 for i in b[1::2])
    hi = blocks(u)
    gi = blocks(multiply(v, inverse(t)))
    gs = [0 if not j else max(hi) + j for j in gi]
    w = [[k for k in (hi[i], -gs[i], gs[t[j]], -hi[j]) if k] for i, j in enumerate(pi)]

    def par(w):
        z = 0
        for k in w:
            z ^= 1 << (abs(k) - 1)
        return z

    q = rows(multiply(a, h)) + rows(multiply(b, h))
    columns = [col[1:] for p in signed(shape, bits, letters)[1] for col in p]
    square_rows = [[row.count(i) - row.count(-i) for i in range(1, r)] for row in w]
    assert all(sum(row[i] for row in square_rows) == 0 for i in range(r - 1))
    assert abs(int(str(MatrixInt(square_rows[1:]).det()))) == abs(
        int(str(MatrixInt(columns).det()))
    )
    return (
        len(q) - r - 3,
        rank([par(vv) for vv in w]) == r - 1,
        rank([par([letters[j] for j in c]) for c in q]) == r,
        w,
    )


def main():
    rng = Random(561)
    n = (None, None, None)
    d, f, g, w = square(
        (None, ((None, n, None), None, None), None), (0, 1, 0, 1), (3, 4, 0, 1, 2)
    )
    assert d == -2 and f and not g
    eliminate(w, 4)
    for r in (3, 5, 7, 9, 11, 21):
        for _ in range(100):
            shape = tree(r - 1, rng)
            bits = rng.sample([0, 1] * ((r - 1) // 2), r - 1)
            for pi in (tuple(range(r)), tuple(rng.sample(range(r), r))):
                d, f, g, w = square(shape, bits, pi)
                assert (d >= 0 and f) == (d == 0 and g)
    print("Paired squares, branch determinants and cycle condition verified")


if __name__ == "__main__":
    main()
