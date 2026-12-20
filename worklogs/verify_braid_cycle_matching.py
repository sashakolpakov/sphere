"""Check the two transitive permutation tables, full return equations and joins."""

from itertools import permutations, product

from verify_all_commuting_registers import based, invariants
from verify_diagonal_factorizations import s3count
from verify_five_directed_returns import parts
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import (
    cycles,
    eliminate,
    inv,
    inverse,
    mul,
    perm,
    transitive,
)


def W(u, v):
    return mul(u, v, u, inv(v), inv(u), inv(v))


u = (8, 2, 1, 4, 5, 6, 7, 3, 0)
v = (1, 3, 0, 5, 2, 7, 4, 6, 8)
s = (0, 1, 2, 3, 4, 6, 7, 5, 8)
v1 = mul(s, v, inv(s))
w = W(u, v)


def build(bits):
    r = len(bits)
    n = 11 * r
    c = perm(n, tuple(range(9 * r, n)))
    u0 = sum((tuple(i + 9 * k for i in u) for k in range(r)), ()) + c[9 * r :]
    v0 = (
        sum(
            (tuple(i + 9 * k for i in (v1 if b else v)) for k, b in enumerate(bits)), ()
        )
        + perm(n)[9 * r :]
    )
    sig = perm(n, *((9 * k + 1, 9 * r + 2 * k) for k in range(r)))
    U = mul(sig, u0)
    V = mul(v0, sig)
    k = mul(V, U)
    w0 = W(u0, v0)
    W1 = W(U, V)
    assert W1 == mul(sig, mul(u0, k), sig, inv(mul(u0, k)), w0)
    assert transitive(U, W1) and transitive(V, W1)
    assert cycles(U) + cycles(V) + cycles(W1) == n + 2
    return U, V, W1


def check(a, b):
    n = len(a)
    w = W(a, b)
    k = mul(b, a)
    y = mul(inv(w), a)
    assert y == mul(k, b, inv(k)) and mul(k, k) == mul(y, k, a)
    assert mul(b, w) == mul(k, k, a, inv(k), inv(k))
    assert transitive(a, w) and cycles(a) + cycles(b) + cycles(w) == n + 2
    square = [[i + 1, k[i] + 1, -a[i] - 1] for i in range(n)]
    o = parts(b, w)
    for orbit in o:
        left = [int(k[i] in orbit) - int(k[k[i]] in orbit) for i in range(n)]
        assert all(left[i] + left[inv(k)[i]] == left[inv(a)[i]] for i in range(n))
    assert nullity((perm(n),), square) >= len(o) - 1
    if len(o) > 1:
        return
    # The braid word is read in traversal order, with U=1 and V=2.
    raw = based((a, b), [(1,), (2,), (-2, -1, -2, 1, 2, 1)])
    z = {i: j for j, block in enumerate(parts(w)) for i in block}
    q = [[-z[i], z[b[i]], -z[a[b[i]]]] for i in range(n)]
    rows = [[s for s in q[i] + inverse(q[a[i]]) if s] for i in range(n)]
    assert (
        invariants(2 * n, raw)
        == invariants(n, square)
        == invariants(cycles(w) - 1, rows)
    )
    if n <= 4:
        assert s3count(n, square) == s3count(cycles(w) - 1, rows)
    return square


def main():
    for n in range(1, 5):
        for a, b in product(permutations(range(n)), repeat=2):
            if (
                transitive(a, W(a, b))
                and cycles(a) + cycles(b) + cycles(W(a, b)) == n + 2
            ):
                check(a, b)
    for r in range(1, 6):
        a0, b0, w0 = build([0] * r)
        seen = set()
        for bits in product((0, 1), repeat=r):
            a, b, word = build(bits)
            sig = perm(
                11 * r,
                *[
                    (9 * i + 5, 9 * i + 6, 9 * i + 7)
                    for i, bit in enumerate(bits)
                    if bit
                ],
            )
            assert a == a0 and w0 == word and mul(sig, w0) == mul(w0, sig)
            assert mul(sig, b0, inv(sig)) == b and b not in seen
            seen.add(b)
            assert cycles(word) == 6 * r + 1
            assert word == perm(
                11 * r,
                tuple(9 * j + t for j in range(r) for t in (1, 2)),
                *(
                    (9 * j + 4, 9 * r + 2 * j, 9 * r + 2 * j + 1, 9 * j + 8)
                    for j in range(r)
                ),
            )
            rows = (
                check(a, b)
                if r <= 2
                else [[i + 1, b[a[i]] + 1, -a[i] - 1] for i in range(11 * r)]
            )
            eliminate(rows, len(a))
    print(
        "Braid returns, left kernel, S3 labels and independent cycle permutations checked."
    )


if __name__ == "__main__":
    main()
