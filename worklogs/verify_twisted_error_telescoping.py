"""Compare both telescoping formulae with the original positive return lists."""

from random import Random

from verify_cube_identifications import prefix
from verify_masked_successor_inverse import mul
from verify_permuted_square_rows import count, inverse, orbit_count
from verify_positive_tree_branch_extension import word_rows
from verify_twisted_square_cycles import check, shorten


def verify(y, k, z, d):
    _, c, m = check(y, k, z, d)
    n = len(d)
    unit = tuple(range(n))
    zz = mul(inverse(d), inverse(y), d, d)
    yy = mul(d, d, inverse(z), inverse(d))
    u = [(i + 1, -y[i] - 1, -inverse(d)[y[i]] - 1) for i in unit]
    w = [(-yy[i] - 1, -inverse(d)[yy[i]] - 1, i + 1) for i in unit]
    assert word_rows(m, u) == word_rows(m, w)
    for q, b, labels, small, big, right in (
        (mul(inverse(d), y), mul(d, inverse(y)), u, zz, z, zz),
        (inverse(yy), mul(d, inverse(z)), w, yy, y, z),
    ):
        assert word_rows(q, labels) == word_rows(inverse(b), [(-i - 1,) for i in unit])
        square = [(d[right[i]] + 1, -d[d[i]] - 1, -d[i] - 1) for i in unit]
        assert word_rows(unit, labels) == word_rows(unit, square)
        deficit = n - count(m) - count(q) + orbit_count(q, m)
        assert (deficit == 0) == prefix(small, big)
        if count(c) - orbit_count(c, b) < deficit:
            assert not full_rank(
                word_rows(c, [(i + 1,) for i in unit]) + word_rows(m, u), n
            )


def full_rank(words, n):
    basis = {}
    for word in words:
        vec = 0
        for x in word:
            vec ^= 1 << (abs(x) - 1)
        while vec:
            pivot = vec.bit_length()
            if pivot not in basis:
                basis[pivot] = vec
                break
            vec ^= basis[pivot]
    return len(basis) == n


def main():
    rng = Random(91059)
    for n in range(3, 22):
        v = tuple(range(1, n)) + (0,)
        for _ in range(8):
            k = shorten(v, rng)
            y, z = shorten(k, rng), shorten(v, rng)
            d = tuple(rng.sample(range(n), n))
            for first, second, third in ((y, k, z), (y, y, z), (y, k, k)):
                verify(first, second, third, d)
            verify(y, y, v, y)
    print(
        "Verified both cyclic word readings, prefix conditions and rank obstructions."
    )


if __name__ == "__main__":
    main()
