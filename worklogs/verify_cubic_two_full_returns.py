"""Check the two full-cycle returns of the balanced 18-state action."""

from collections import Counter

from verify_complementary_cuts import check
from verify_original_index_mixed_direction import determinant
from verify_uniform_reset_doubly_cubic import connected, cycles, product, set_cycle

o = (0, 12, 9, 11, 7, 14, 16, 4, 6, 17, 2, 13, 1, 8, 10, 15, 3, 5)
n = len(o)
pairs = [(o.index(x) // 2 * 2, (o.index(x) - 1) % n // 2 * 2 + 1) for x in range(n)]

w = [-1, 0, 1, 1, 2, 1, 2, -3, -1, -1, -1, -1, -1, 0, -2, -1, -2, 1]
W = [0] * (6 * n)
J = [6 * i + k for i in range(n) for k in (3, 4, 5, 0, 1, 2)]
Z = W.copy()
vol = W.copy()
for i in range(n):
    h = 6 * i
    set_cycle(W, [h, h + 1, h + 2])
    set_cycle(W, [h + 3, h + 5, h + 4])
    slots = [6 * o[i] + i % 2, 6 * o[(i + 1) % n] + i % 2]
    positive = [h + 5] + slots
    set_cycle(Z, positive)
    set_cycle(Z, [J[x] for x in positive[::-1]])
    for x in slots:
        vol[x] = vol[J[x]] = w[x // 6] + int(x == 1)
JP = product(J, Z)
p = product(W, JP)
sh = [vol[p[i]] - vol[W[i]] for i in range(6 * n)]

assert len(cycles(p)) == 20 and connected(W, JP)
assert [r for r in cycles(p) if len(r) == 1] == [[2], [91]]
assert all(JP[JP[i]] == i and JP[i] != i for i in range(6 * n))
assert all(len(c) == 3 for c in cycles(product(JP, J)))
assert all(sum(sh[i] for i in r) == (2 in r) - (91 in r) for r in cycles(p))
assert all(vol[i] == vol[J[i]] for i in range(6 * n))
check(o, (0, 1) * 9)


# Retain all three raw occurrences in the determinant, even at a fixed slot.
def dfs(i, used, sgn, degree):
    if i == n:
        coeffs[degree] += sgn
        return
    a, b = pairs[i]
    for col, mul, ex in ((i, 1, 0), (a, -1, -w[i]), (b, -1, -w[i] - int(i == 0))):
        if used >> col & 1:
            continue
        sign = (-1) ** ((used >> (col + 1)).bit_count())
        dfs(i + 1, used | (1 << col), sgn * mul * sign, degree + ex)


coeffs = Counter()
dfs(0, 0, 1, 0)

assert {e: c for e, c in coeffs.items() if c} == dict(
    enumerate((3, -16, 38, -51, 38, -16, 3))
)
# Check the same determinant on actual cyclic fibres in small degrees.
for q in (1, 2, 3, 4):
    size = n * q
    mat = [[0] * size for _ in range(size)]
    for i, (a, b) in enumerate(pairs):
        for k in range(q):
            row = mat[q * i + k]
            row[q * i + k] += 1
            row[q * a + (k - w[i]) % q] -= 1
            row[q * b + (k - w[i] - int(i == 0)) % q] -= 1
    circ = [
        [sum(v for e, v in coeffs.items() if (i + e) % q == j) for j in range(q)]
        for i in range(q)
    ]
    val = determinant(mat)
    assert val == determinant(circ)
    assert (abs(val) > 1) == (q > 1)
print(
    "Checked 108 darts, the two nonzero return sums, and the exact Laurent determinant."
)
