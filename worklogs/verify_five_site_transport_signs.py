"""Check possible projections of a transport seam locally for every fibre size."""

from itertools import product

from verify_four_comparisons_for_paired_doublets import compose


A = ((3, 1, 4, 2, 0), (4, 2, 1, 0, 3))
B = ((4, 0, 3, 2, 1), (3, 4, 0, 1, 2))
W = ((0, 2, 1, 4, 3), (1, 3, 2, 0, 4), tuple(range(5)))


def main():
    for a, b in zip(A, B):
        c = compose(b, a)
        assert tuple(compose(W[0], compose(c, b))) == a
        assert tuple(compose(W[1], compose(a, c))) == b
    assert [compose(b, a) for a, b in zip(A, B)] == [[2, 0, 1, 3, 4], [2, 0, 4, 3, 1]]
    assert all(first != second for table in (A, B) for first, second in zip(*table))
    for direct, step, w in ((A, B, W[0]), (B, A, W[1])):
        counts = []
        for i in range(5):
            valid = [
                (g, e, f, h) for g, e, f, h in product(range(2), repeat=4)
                if direct[g][i] == w[step[h][direct[f][step[e][i]]]]
            ]
            assert all(sum(bits) % 2 == 0 for bits in valid)
            counts.append(len(valid))
        print(f'Even seam patterns per source: {counts}')
    mixed = [
        (a, b) for a, b in product(range(2), repeat=2)
        if tuple(compose(W[0], compose(B[b], compose(A[a], B[b])))) == A[a]
        and tuple(compose(W[1], compose(A[a], compose(B[b], A[a])))) == B[b]
    ]
    assert mixed == [(0, 0), (1, 1)]


if __name__ == '__main__':
    main()
