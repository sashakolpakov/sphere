"""Check the four-sheet knot traces by direct lifts of six-strand braid words."""

from itertools import product

from verify_one_spare_unlink_phase_pages import degree_four_return_matrix, degree_four_trace


A = (1, 1)
D = (2, -1)
WINDINGS = (0, 5, 1)


def stabilization(step, turns):
    access = [0, 1] * (3 * turns) + list(range(2, 2 + step))
    return [(j, 1) for j in access] + [(2 + step, 1)] + [(j, -1) for j in reversed(access)]


def direct_matrix(word):
    return degree_four_return_matrix(WINDINGS, braid_word=word)


def read_trace(word):
    p = q = 1
    for letter in reversed(word):
        if letter == A:
            p += q
        else:
            assert letter == D
            q += p
    trace = 4 * p * p - 28 * p * q - 7 * q * q - 4 * p - 7 * q - 29
    rational = 7 * (16 * q + 3)
    radical = 4 * (2 * p - 7 * q - 1)
    assert rational * rational - 14 * radical * radical == -224 * trace - 6279
    return p, q, trace


if __name__ == '__main__':
    prefix = [A] + stabilization(0, 0) + stabilization(1, 5)
    assert direct_matrix(prefix) == ((-6, 5, -1, 0), (36, -30, 5, 0),
                                     (43, -36, 7, 0), (50, -42, 7, 1))
    assert direct_matrix([A]) == ((1, 0, 0, 0), (1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1))
    assert direct_matrix([D]) == ((0, 1, 0, 0), (-1, 2, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
    column, row = (-1, 0, 0, 1), (1, 0, 0, 1)
    rank_one_twist = tuple(tuple(int(i == j) + column[i] * row[j] for j in range(4)) for i in range(4))
    assert direct_matrix(stabilization(2, 1)) == rank_one_twist
    for length in range(15):
        pairs, traces = set(), set()
        for word in product((A, D), repeat=length):
            p, q, trace = read_trace(word)
            assert (p, q) not in pairs
            pairs.add((p, q))
            traces.add(trace)
            if length <= 8:
                assert trace == degree_four_trace(WINDINGS, final_old_motion=word)
        if length in (8, 12, 14):
            print(f'Length {length}: {len(traces)} distinct knot polynomials among {len(pairs)} braid words.')
