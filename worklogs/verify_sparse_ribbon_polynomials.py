"""Exact arithmetic checks for two sparse ribbon polynomial models.

Standard library only. This verifies polynomial/word identities and an inverse;
it does not construct a ribbon surface, triangulation, or sphere host.

For pi in S_m, W has vertices L_1,...,L_m,R_1,...,R_m. Each left row
before the last has its successor and its matching exit, both of weight one.
L_m has a weight-two matching exit. Right successors and R_m -> L_1 have
weight two. Put k=2m, B=W-2I, d=k-1, and f(t)=det(I+(t-1)B).

The decoder receives only normalized Delta(t)=f(t)t^d f(1/t), with lowest
exponent zero and Delta(1)=1. It reconstructs m, q_B=char_B/x by actual
coprime mod-two Hensel lifting, char_W(y)=char_B(y-2), and pi. It does not
receive the original matrix, f, zero eigenvector, or permutation.

Default exhaustive threshold: m<=6 (873 permutations). Independent dense
integer Bareiss, full abelianized Fox, and Seifert-form checks run on EVERY
input with m<=4 (33 permutations). Their evaluation sets are large enough
to certify the respective bounded-degree polynomial identities. Sixteen
deterministic larger cases, through m=16, exercise the inverse as well.
Use --max-m or --matrix-max-m to change the exhaustive thresholds.

For C symmetric and V=[[0,B],[B^T-I,C]], the RAW Seifert determinant is
t*Delta(t); normalization removes that unit. The polynomial has degree
4m-2. This gives genus >=2m-1 if geometrically realized, not by itself an
exact-genus or a quantitative geometric realization theorem.

A separate marked-tree family has reduced Fox rows
e_v-t*e_parent+(t-1)*e_mark and determinant
f=1-sum_i t^(i-1)*(1-t)^(m-pi(i)+2). Its Taylor inverse receives m:
different sizes can give the same polynomial. Default --tree-max-m=7
checks all 5913 inputs, reporting collisions of the normalized norms.
Replacing each mark word x_mark by x_mark*x_parent^-1*x_mark changes
the determinant to F(t)=f(2t-1). Since F mod 2 is 1, the same exact Hensel
inverse separates its reciprocal factors. This uses three word letters
per old mark; no geometric realization or price is asserted here.

The second exact separator restricts pi(m)=1 and replaces only the last
return word by x_root^(2m+1)*x_L1. Its determinant is 1-t^(2m+1)*P(t),
where P=1-f has degree 2m. The high Fourier coefficients of its norm
recover P without reciprocal factorization; its degree also recovers m.
All 874 sentinel inputs through m=7 are checked by default. Actual Fox
and determinant checks use the same --matrix-max-m threshold as above.

Finally, all words with 1<=b,k<=4 test repeated labels using Taylor
peeling at t=0. Appending label 1 gives the exact degree-separated norm
inverse for supplied b,k. No inverse across unknown pairs (b,k) is claimed.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import random
from functools import cache

Poly = list[int]  # coefficients in increasing powers
Matrix = list[list[int]]


def multiply(a: Poly, b: Poly) -> Poly:
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def evaluate(poly: Poly, x: int) -> int:
    result = 0
    for coefficient in reversed(poly):
        result = result * x + coefficient
    return result


def shift(poly: Poly, amount: int) -> Poly:
    """Return poly(x+amount), preserving its degree."""
    result = [0] * len(poly)
    for j, coefficient in enumerate(poly):
        for i in range(j + 1):
            result[i] += coefficient * math.comb(j, i) * amount ** (j - i)
    return result


def validate_permutation(pi: tuple[int, ...]) -> None:
    if not pi or sorted(pi) != list(range(1, len(pi) + 1)):
        raise ValueError("pi must be a nonempty permutation of 1,...,m")


def weighted_matrix(pi: tuple[int, ...]) -> Matrix:
    validate_permutation(pi)
    m = len(pi)
    w = [[0] * (2 * m) for _ in range(2 * m)]
    for i, destination in enumerate(pi):
        if i < m - 1:
            w[i][i + 1] += 1
        w[i][m + destination - 1] += 2 if i == m - 1 else 1
    for j in range(m):
        w[m + j][m + j + 1 if j < m - 1 else 0] = 2
    assert all(sum(row) == 2 for row in w)
    return w


def strongly_connected(w: Matrix) -> bool:
    for transpose in (False, True):
        visited = {0}
        stack = [0]
        while stack:
            i = stack.pop()
            for j in range(len(w)):
                weight = w[j][i] if transpose else w[i][j]
                if weight and j not in visited:
                    visited.add(j)
                    stack.append(j)
        if len(visited) != len(w):
            return False
    return True


def cycle_characteristic(pi: tuple[int, ...]) -> Poly:
    """Independent simple-cycle expansion: every cycle uses the return edge."""
    validate_permutation(pi)
    m = len(pi)
    result = [0] * (2 * m) + [1]
    for i, destination in enumerate(pi, 1):
        r = m - destination
        length = i + 1 + r
        weight = 2 ** (r + 1 + (i == m))
        result[2 * m - length] -= weight
    return result


def encode(pi: tuple[int, ...]) -> tuple[Poly, Poly, Poly]:
    char_b = shift(cycle_characteristic(pi), 2)
    assert char_b[0] == 0 and char_b[1] != 0
    q = char_b[1:]
    d = len(q) - 1
    assert d == 2 * len(pi) - 1
    assert [x % 2 for x in q] == [0] * d + [1]
    # f(t)=(1-t)^d q(1/(1-t)).
    f = [0] * (d + 1)
    for j, coefficient in enumerate(q):
        for i in range(d - j + 1):
            f[i] += coefficient * (-1) ** i * math.comb(d - j, i)
    assert f[0] % 2 == 1 and f[-1] != 0 and evaluate(f, 1) == 1
    assert [x % 2 for x in f] == [1] + [0] * d
    alexander = multiply(f, f[::-1])
    assert alexander == alexander[::-1] and evaluate(alexander, 1) == 1
    assert [x % 2 for x in alexander] == [0] * d + [1] + [0] * d
    return alexander, q, f


def transformed_norm(alexander: Poly) -> Poly:
    """x^D Delta(1-1/x), D=deg Delta; this is monic since Delta(1)=1."""
    degree = len(alexander) - 1
    result = [0] * (degree + 1)
    for j, coefficient in enumerate(alexander):
        for i in range(j + 1):
            result[degree - i] += coefficient * (-1) ** i * math.comb(j, i)
    assert result[-1] == 1
    return result


@cache
def inverse_binomial_mod_x(d: int) -> tuple[int, ...]:
    """Inverse of (1+x)^d in F_2[x]/(x^d)."""
    b = [math.comb(d, i) % 2 for i in range(d)]
    inverse = [1]
    for j in range(1, d):
        inverse.append(sum(b[i] * inverse[j - i] for i in range(1, j + 1)) % 2)
    assert [x % 2 for x in multiply(b, inverse)[:d]] == [1] + [0] * (d - 1)
    return tuple(inverse)


def hensel_factor(norm: Poly) -> tuple[Poly, int]:
    """Recover the monic factor reducing to x^d, without a supplied factor.

    The companion factor reduces to (x-1)^d, so the lift is unique. Center
    the residues and stop only when their integer product equals norm.
    A Cauchy-root bound gives a finite safeguard: if H bounds the norm's
    coefficients, a monic degree-d factor has coefficients <=(H+2)^d.
    """
    assert len(norm) >= 3 and (len(norm) - 1) % 2 == 0 and norm[-1] == 1
    d = (len(norm) - 1) // 2
    a = [0] * d + [1]
    b = [math.comb(d, j) % 2 for j in range(d + 1)]
    assert [x % 2 for x in norm] == [x % 2 for x in multiply(a, b)]
    inverse = list(inverse_binomial_mod_x(d))
    modulus = 2
    max_bits = 2 + d * (2 + max(abs(x) for x in norm)).bit_length()
    for bits in range(1, max_bits + 1):
        centered_a = [x if x < modulus // 2 else x - modulus for x in a[:-1]] + [1]
        centered_b = [x if x < modulus // 2 else x - modulus for x in b[:-1]] + [1]
        if multiply(centered_a, centered_b) == norm:
            return centered_a, bits
        product = multiply(a, b)
        error = []
        for expected, actual in zip(norm, product, strict=True):
            assert (expected - actual) % modulus == 0
            error.append(((expected - actual) // modulus) % 2)
        assert error[-1] == 0
        u = [x % 2 for x in multiply(error[:d], inverse)[:d]]
        ub = multiply(u, [x % 2 for x in b])
        remainder = [
            (error[i] - (ub[i] if i < len(ub) else 0)) % 2 for i in range(2 * d)
        ]
        assert not any(remainder[:d])
        for i in range(d):
            a[i] += modulus * u[i]
            b[i] += modulus * remainder[d + i]
        modulus *= 2
    raise AssertionError("no integer factor within the Cauchy coefficient bound")


def decode(alexander: Poly) -> tuple[tuple[int, ...], int]:
    """Recover pi from only its normalized polynomial, including the last exit."""
    degree = len(alexander) - 1
    assert degree >= 2 and degree % 4 == 2
    assert alexander[0] and alexander[-1]
    assert alexander == alexander[::-1] and evaluate(alexander, 1) == 1
    d = degree // 2
    m = (d + 1) // 2
    q, bits = hensel_factor(transformed_norm(alexander))
    char_w = shift([0] + q, -2)
    k = 2 * m
    assert len(char_w) == k + 1 and char_w[-1] == 1
    cycles = [0] + [-char_w[k - length] for length in range(1, k + 1)]
    assert all(x >= 0 and x % 2 == 0 for x in cycles)
    extra = sum(cycles) // 2 - (2**m - 1)
    assert extra > 0 and extra & (extra - 1) == 0
    last_r = extra.bit_length() - 1
    assert last_r < m
    last_length = m + 1 + last_r
    assert cycles[last_length] >= 4 * extra
    # Remove only the extra last-left contribution, BEFORE reading binary bits.
    cycles[last_length] -= 2 * extra
    pi = [0] * m
    used_r = set()
    for length in range(1, k + 1):
        digits = cycles[length] // 2
        r = 0
        while digits:
            if digits & 1:
                i = length - 1 - r
                assert 1 <= i <= m and r < m and not pi[i - 1]
                assert r not in used_r
                pi[i - 1] = m - r
                used_r.add(r)
            r += 1
            digits >>= 1
    assert used_r == set(range(m)) and pi[-1] == m - last_r
    result = tuple(pi)
    validate_permutation(result)
    assert cycle_characteristic(result) == char_w
    return result, bits


def bareiss(matrix: Matrix) -> int:
    n = len(matrix)
    assert all(len(row) == n for row in matrix)
    if not n:
        return 1
    a = [row[:] for row in matrix]
    previous = 1
    sign = 1
    for pivot_index in range(n - 1):
        if not a[pivot_index][pivot_index]:
            replacement = next(
                (i for i in range(pivot_index + 1, n) if a[i][pivot_index]), None
            )
            if replacement is None:
                return 0
            a[pivot_index], a[replacement] = a[replacement], a[pivot_index]
            sign *= -1
        pivot = a[pivot_index][pivot_index]
        for i in range(pivot_index + 1, n):
            for j in range(pivot_index + 1, n):
                value = a[i][j] * pivot - a[i][pivot_index] * a[pivot_index][j]
                assert value % previous == 0
                a[i][j] = value // previous
            a[i][pivot_index] = 0
        previous = pivot
    return sign * a[-1][-1]


def fox(word: list[int], generators: int) -> list[dict[int, int]]:
    """Abelianized Fox derivatives, all generators mapping to t; allow Laurent terms."""
    result: list[dict[int, int]] = [{} for _ in range(generators)]
    exponent = 0
    for letter in word:
        if not 1 <= abs(letter) <= generators:
            raise ValueError("invalid free-group letter")
        power = exponent if letter > 0 else exponent - 1
        column = result[abs(letter) - 1]
        column[power] = column.get(power, 0) + (1 if letter > 0 else -1)
        exponent += 1 if letter > 0 else -1
    return [
        {power: value for power, value in column.items() if value} for column in result
    ]


def matrix_checks(pi: tuple[int, ...], alexander: Poly, f: Poly) -> dict[str, int]:
    w = weighted_matrix(pi)
    assert strongly_connected(w)
    k = len(w)
    b = [[w[i][j] - 2 * (i == j) for j in range(k)] for i in range(k)]
    # Compute actual free words rather than substituting their claimed derivatives.
    fox_rows = []
    for v in range(k):
        word = []
        for j, multiplicity in enumerate(w[v]):
            for _ in range(multiplicity):
                word.extend([j + 1, -(v + 1)])
        assert len(word) == 4
        relation = [v + 1] + word + [-(k + 1)] + [-x for x in reversed(word)]
        derivatives = fox(relation, k + 1)
        assert derivatives[-1] == {0: -1}
        for j in range(k):
            expected = {0: int(v == j) - b[v][j], 1: b[v][j]}
            assert derivatives[j] == {power: x for power, x in expected.items() if x}
        fox_rows.append(derivatives[:-1])
    # A nonzero symmetric C checks that it drops out of the norm formula.
    c = [[((i + 1) * (j + 1) + sum(pi)) % 5 - 2 for j in range(k)] for i in range(k)]
    v = [[0] * (2 * k) for _ in range(2 * k)]
    for i in range(k):
        for j in range(k):
            v[i][k + j] = b[i][j]
            v[k + i][j] = b[j][i] - (i == j)
            v[k + i][k + j] = c[i][j]
    for i in range(2 * k):
        for j in range(2 * k):
            expected = int(j == i + k) - int(i == j + k)
            assert v[i][j] - v[j][i] == expected
    characteristic = cycle_characteristic(pi)
    for y in range(-k // 2, k // 2 + 1):  # k+1 evaluations, degree <=k
        actual = bareiss([[y * (i == j) - w[i][j] for j in range(k)] for i in range(k)])
        assert actual == evaluate(characteristic, y)
    for t in range(-k // 2, k // 2 + 1):  # k+1 evaluations, degree <=k
        reduced = [
            [sum(value * t**power for power, value in column.items()) for column in row]
            for row in fox_rows
        ]
        assert bareiss(reduced) == evaluate(f, t)
    for t in range(-k, k + 1):  # 2k+1 evaluations, raw determinant degree <=2k
        actual = bareiss(
            [[v[i][j] - t * v[j][i] for j in range(2 * k)] for i in range(2 * k)]
        )
        assert actual == t * evaluate(alexander, t)
    return {"characteristic": k + 1, "fox": k + 1, "seifert": 2 * k + 1}


def controls() -> None:
    assert bareiss([]) == 1
    assert bareiss([[0, 1], [1, 0]]) == -1
    assert bareiss([[1, 2], [2, 4]]) == 0
    assert fox([1, 2, -1, -2], 2) == [{0: 1, 1: -1}, {1: 1, 0: -1}]
    # Validate before cancellation: these letters must not disappear silently.
    try:
        fox([3, -3], 2)
    except ValueError:
        pass
    else:
        raise AssertionError("out-of-range cancelling letters accepted")
    for invalid in ((), (1, 1), (0, 1)):
        try:
            weighted_matrix(invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid permutation accepted")
    alexander, q, f = encode((1,))
    assert q == [4, 1] and f == [5, -4] and alexander == [-20, 41, -20]
    assert decode(alexander)[0] == (1,)
    # A different reciprocal norm passes factor separation but is not this model.
    try:
        decode([-2, 5, -2])
    except AssertionError:
        pass
    else:
        raise AssertionError("an unrelated genus-one norm was accepted")


def trim(poly: Poly) -> Poly:
    result = poly[:]
    while len(result) > 1 and not result[-1]:
        result.pop()
    return result


def tree_polynomial(pi: tuple[int, ...]) -> Poly:
    validate_permutation(pi)
    m = len(pi)
    result = [1] + [0] * (2 * m)
    for i, destination in enumerate(pi):
        exponent = m - destination + 2
        for j in range(exponent + 1):
            result[i + j] -= (-1) ** j * math.comb(exponent, j)
    result = trim(result)
    assert result[0] == 0 and result[1] > 0 and evaluate(result, 1) == 1
    assert result[1] == (2 if m == 1 else m - pi[0] + 1)
    return result


def tree_taylor_inverse(f: Poly, m: int) -> tuple[int, ...]:
    """Read pi from f and supplied m; no norm factor is supplied implicitly."""
    assert m >= 1 and len(f) <= 2 * m + 1
    shifted = shift(f, 1)
    remainder = [0] * (2 * m + 2)
    remainder[0] = 1
    for j, coefficient in enumerate(shifted):
        remainder[j] -= (-1) ** j * coefficient
    pi = [0] * m
    for r in range(m):
        assert not any(remainder[: r + 2]) and remainder[r + 2] == 1
        exponent = int(r + 1 < m) - remainder[r + 3]
        assert 0 <= exponent < m and not pi[exponent]
        pi[exponent] = m - r
        for j in range(exponent + 1):
            remainder[r + 2 + j] -= (-1) ** j * math.comb(exponent, j)
    assert not any(remainder)
    result = tuple(pi)
    validate_permutation(result)
    assert tree_polynomial(result) == f
    return result


def undo_doubled_variable(f: Poly) -> Poly:
    """Compute f((t+1)/2), asserting integral coefficients exactly."""
    degree = len(f) - 1
    denominator = 2**degree
    result = [0] * len(f)
    for j, coefficient in enumerate(f):
        for i in range(j + 1):
            result[i] += coefficient * 2 ** (degree - j) * math.comb(j, i)
    assert all(x % denominator == 0 for x in result)
    return trim([x // denominator for x in result])


def norm_factor_inverse(norm: Poly) -> Poly:
    """Recover F with F(1)=1 and F mod 2=1 from only its normalized norm."""
    q, _ = hensel_factor(transformed_norm(norm))
    degree = len(q) - 1
    result = [0] * (degree + 1)
    for j, coefficient in enumerate(q):
        for i in range(degree - j + 1):
            result[i] += coefficient * (-1) ** i * math.comb(degree - j, i)
    assert result[0] and result[-1]
    assert multiply(result, result[::-1]) == norm
    assert evaluate(result, 1) == 1
    return result


def tree_fox_checks(pi: tuple[int, ...], f: Poly) -> int:
    """Actual relation words; all generators, including the root, map to t."""
    m = len(pi)
    k = 2 * m
    root = k + 1
    parents = list(range(2, m + 1)) + [root] + [root] * m
    marks = [m + x for x in pi] + list(range(m + 2, k + 1)) + [1]
    assert len(parents) == len(marks) == k
    for doubled in (False, True):
        rows = []
        for v, (parent, mark) in enumerate(zip(parents, marks, strict=True), 1):
            word = [mark, -parent, mark] if doubled else [mark]
            relation = [v] + word + [-parent] + [-x for x in reversed(word)]
            derivatives = fox(relation, root)
            expected: list[dict[int, int]] = [{} for _ in range(root)]
            terms = [(v, 0, 1), (parent, 1, -1), (mark, 1, 1), (mark, 0, -1)]
            if doubled:
                terms += [(parent, 1, -1), (parent, 0, 1), (mark, 1, 1), (mark, 0, -1)]
            for generator, power, value in terms:
                column = expected[generator - 1]
                column[power] = column.get(power, 0) + value
            expected = [{p: x for p, x in column.items() if x} for column in expected]
            assert derivatives == expected
            rows.append(derivatives[:-1])
        for t in range(-m, m + 1):  # k+1 points certify degree <=k.
            matrix = [
                [
                    sum(value * t**power for power, value in column.items())
                    for column in row
                ]
                for row in rows
            ]
            assert bareiss(matrix) == evaluate(f, 2 * t - 1 if doubled else t)
    return 2 * (k + 1)


def tree_family_checks(max_m: int, matrix_max_m: int) -> dict:
    by_m = {}
    inputs = evaluations = 0
    for m in range(1, max_m + 1):
        seen = {}
        doubled_seen = set()
        collisions = []
        for pi in itertools.permutations(range(1, m + 1)):
            f = tree_polynomial(pi)
            assert tree_taylor_inverse(f, m) == pi
            g = f[1:]  # The only zero at t=0 is simple.
            norm = tuple(multiply(g, g[::-1]))
            if norm in seen:
                if len(collisions) < 3:
                    collisions.append([seen[norm], pi])
            else:
                seen[norm] = pi
            doubled = [2**j * x for j, x in enumerate(shift(f, -1))]
            assert doubled[0] % 4 == 1
            assert [x % 2 for x in doubled] == [1] + [0] * (len(doubled) - 1)
            doubled_norm = multiply(doubled, doubled[::-1])
            recovered = norm_factor_inverse(doubled_norm)
            assert recovered == doubled
            assert tree_taylor_inverse(undo_doubled_variable(recovered), m) == pi
            assert tuple(doubled_norm) not in doubled_seen
            doubled_seen.add(tuple(doubled_norm))
            if m <= matrix_max_m:
                evaluations += tree_fox_checks(pi, f)
            inputs += 1
        by_m[str(m)] = {
            "inputs": math.factorial(m),
            "distinct_original_norms": len(seen),
            "original_collision_examples": collisions,
            "distinct_three_letter_norms": len(doubled_seen),
        }
    # Size must be given: these two different sizes have the same f.
    assert tree_polynomial((1,)) == tree_polynomial((1, 2))
    return {
        "max_m": max_m,
        "inputs": inputs,
        "fox_bareiss_evaluations": evaluations,
        "by_m": by_m,
        "scope": "finite original-norm collision data; exact Taylor and Hensel identities",
    }


def separated_tree_encode(pi: tuple[int, ...]) -> tuple[Poly, Poly]:
    assert pi[-1] == 1
    m = len(pi)
    f = tree_polynomial(pi)
    p = [-x for x in f]
    p[0] += 1
    assert len(p) == 2 * m + 1 and p[-1] == (-1) ** (m + 1)
    delay = 2 * m + 1
    result = [1] + [0] * (delay - 1) + [-x for x in p]
    assert len(result) == 4 * m + 2 and evaluate(result, 1) == 1
    return multiply(result, result[::-1]), result


def separated_tree_decode(norm: Poly) -> tuple[int, ...]:
    """Use only the normalized norm; both m and P are recovered from it."""
    assert norm[0] and norm == norm[::-1] and evaluate(norm, 1) == 1
    assert (len(norm) - 1) % 2 == 0
    degree = (len(norm) - 1) // 2
    assert degree >= 5 and (degree - 1) % 4 == 0
    m = (degree - 1) // 4
    delay = 2 * m + 1
    # norm[t^(degree+e)] is the coefficient of t^e in F(t)F(t^-1).
    p = [-norm[degree + delay + j] for j in range(2 * m + 1)]
    assert p[0] == 1 and p[-1] == (-1) ** (m + 1)
    f = [-x for x in p]
    f[0] += 1
    pi = tree_taylor_inverse(trim(f), m)
    assert pi[-1] == 1 and separated_tree_encode(pi)[0] == norm
    return pi


def separated_tree_fox_checks(pi: tuple[int, ...], polynomial: Poly) -> int:
    m = len(pi)
    k = 2 * m
    root = k + 1
    delay = 2 * m + 1
    parents = list(range(2, m + 1)) + [root] + [root] * m
    marks = [m + x for x in pi] + list(range(m + 2, k + 1)) + [1]
    rows = []
    for v, (parent, mark) in enumerate(zip(parents, marks, strict=True), 1):
        word = [root] * delay + [mark] if v == k else [mark]
        relation = [v] + word + [-parent] + [-x for x in reversed(word)]
        derivatives = fox(relation, root)
        if v == k:
            expected: list[dict[int, int]] = [{} for _ in range(root)]
            expected[v - 1] = {0: 1}
            expected[mark - 1] = {delay + 1: 1, delay: -1}
            expected[root - 1] = {delay + 1: -1, delay: 1, 0: -1}
            assert derivatives == expected
        rows.append(derivatives[:-1])
    degree = 4 * m + 1  # The unique delayed entry certifies this bound.
    for t in range(-(degree // 2), degree // 2 + 2):
        matrix = [
            [sum(value * t**power for power, value in column.items()) for column in row]
            for row in rows
        ]
        assert bareiss(matrix) == evaluate(polynomial, t)
    return degree + 1


def separated_tree_checks(max_m: int, matrix_max_m: int) -> dict:
    inputs = evaluations = 0
    seen = set()
    by_m = {}
    for m in range(1, max_m + 1):
        count = 0
        for prefix in itertools.permutations(range(2, m + 1)):
            pi = (*prefix, 1)
            norm, polynomial = separated_tree_encode(pi)
            assert separated_tree_decode(norm) == pi
            key = tuple(norm)
            assert key not in seen  # Includes cross-size comparisons.
            seen.add(key)
            if m <= matrix_max_m:
                evaluations += separated_tree_fox_checks(pi, polynomial)
            inputs += 1
            count += 1
        assert count == math.factorial(m - 1)
        by_m[str(m)] = count
    return {
        "inputs": inputs,
        "distinct_norms_including_across_sizes": len(seen),
        "by_m": by_m,
        "fox_bareiss_evaluations": evaluations,
        "scope": "exact norm-only inverse, including size; no geometric realization test",
    }


def word_polynomial(labels: tuple[int, ...], k: int) -> Poly:
    """P(t) for a nonempty word on the known alphabet 1,...,k."""
    assert labels and k >= 1 and all(1 <= x <= k for x in labels)
    result = [0] * (len(labels) + k + 1)
    for i, label in enumerate(labels):
        exponent = k - label + 2
        for j in range(exponent + 1):
            result[i + j] += (-1) ** j * math.comb(exponent, j)
    return trim(result)


def word_zero_inverse(p: Poly, b: int, k: int) -> tuple[int, ...]:
    assert b >= 1 and k >= 1 and len(p) <= b + k + 1
    remainder = p + [0] * (b + k + 1 - len(p))
    labels = []
    for i in range(1, b + 1):
        assert not any(remainder[: i - 1]) and remainder[i - 1] == 1
        r = int(i < b) - remainder[i] - 2
        assert 0 <= r < k
        labels.append(k - r)
        for j in range(r + 3):
            remainder[i - 1 + j] -= (-1) ** j * math.comb(r + 2, j)
    assert not any(remainder)
    return tuple(labels)


def repeated_label_checks() -> dict:
    inputs = evaluations = max_fibre = 0
    for b in range(1, 5):
        for k in range(1, 5):
            original_norms: dict[tuple[int, ...], int] = {}
            sentinel_norms = set()
            for labels in itertools.product(range(1, k + 1), repeat=b):
                p = word_polynomial(labels, k)
                assert word_zero_inverse(p, b, k) == labels
                f = [-x for x in p]
                f[0] += 1
                assert f[0] == 0 and f[1] == k - labels[0] + 2 - int(b > 1)
                assert f[1] > 0 and evaluate(f, 1) == 1
                norm = tuple(multiply(f[1:], f[:0:-1]))
                original_norms[norm] = original_norms.get(norm, 0) + 1
                extended = (*labels, 1)
                extended_b = b + 1
                p_extended = word_polynomial(extended, k)
                d = extended_b + k
                assert len(p_extended) == d + 1 and p_extended[-1] == (-1) ** (k + 1)
                delay = d + 1
                delayed_f = [1] + [0] * (delay - 1) + [-x for x in p_extended]
                delayed_norm = multiply(delayed_f, delayed_f[::-1])
                degree = 2 * d + 1
                assert len(delayed_norm) == 2 * degree + 1
                recovered_p = [-delayed_norm[degree + delay + j] for j in range(d + 1)]
                assert word_zero_inverse(recovered_p, extended_b, k) == extended
                assert tuple(delayed_norm) not in sentinel_norms
                sentinel_norms.add(tuple(delayed_norm))
                if b + k <= 5:
                    # Independent actual words, before and after the sentinel/delay.
                    for data, power, expected in (
                        (labels, 0, f),
                        (extended, delay, delayed_f),
                    ):
                        left = len(data)
                        size = left + k
                        root = size + 1
                        parents = list(range(2, left + 1)) + [root] * (k + 1)
                        marks = (
                            [left + x for x in data]
                            + list(range(left + 2, size + 1))
                            + [1]
                        )
                        rows = []
                        for v, (parent, mark) in enumerate(
                            zip(parents, marks, strict=True), 1
                        ):
                            word = [root] * power + [mark] if v == size else [mark]
                            relation = (
                                [v] + word + [-parent] + [-x for x in reversed(word)]
                            )
                            rows.append(fox(relation, root)[:-1])
                        bound = size + power
                        for t in range(bound + 1):
                            matrix = [
                                [
                                    sum(
                                        value * t**exponent
                                        for exponent, value in column.items()
                                    )
                                    for column in row
                                ]
                                for row in rows
                            ]
                            assert bareiss(matrix) == evaluate(expected, t)
                        evaluations += bound + 1
                inputs += 1
            assert len(sentinel_norms) == k**b
            max_fibre = max(max_fibre, max(original_norms.values()))
            assert max(original_norms.values()) <= 2 ** (b + k - 1)
    return {
        "inputs": inputs,
        "range": "all words with 1<=b,k<=4",
        "max_original_norm_fibre_in_these_tests": max_fibre,
        "fox_bareiss_evaluations": evaluations,
        "scope": "b,k supplied; sentinel norm inverse exact; no cross-parameter claim",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-m", type=int, default=6)
    parser.add_argument("--matrix-max-m", type=int, default=4)
    parser.add_argument("--tree-max-m", type=int, default=7)
    args = parser.parse_args()
    if args.max_m < 1 or not 0 <= args.matrix_max_m <= args.max_m:
        parser.error("require max-m>=1 and 0<=matrix-max-m<=max-m")
    if args.tree_max_m < 1:
        parser.error("require tree-max-m>=1")
    controls()
    exhaustive = 0
    matrix_inputs = 0
    evaluations = {"characteristic": 0, "fox": 0, "seifert": 0}
    max_hensel_bits = 0
    by_m = {}
    for m in range(1, args.max_m + 1):
        seen = set()
        for pi in itertools.permutations(range(1, m + 1)):
            alexander, q, f = encode(pi)
            recovered, bits = decode(alexander)
            assert recovered == pi
            norm = transformed_norm(alexander)
            reflected = [
                (-1) ** (len(q) - 1 + j) * x for j, x in enumerate(shift(q, 1))
            ]
            assert norm == multiply(q, reflected)
            key = tuple(alexander)
            assert key not in seen
            seen.add(key)
            exhaustive += 1
            max_hensel_bits = max(max_hensel_bits, bits)
            if m <= args.matrix_max_m:
                counts = matrix_checks(pi, alexander, f)
                matrix_inputs += 1
                for name, value in counts.items():
                    evaluations[name] += value
        assert len(seen) == math.factorial(m)
        by_m[str(m)] = len(seen)
    rng = random.Random(20261210)
    larger = 0
    for m in (7, 9, 12, 16):
        for _ in range(4):
            pi = list(range(1, m + 1))
            rng.shuffle(pi)
            alexander, _, _ = encode(tuple(pi))
            recovered, bits = decode(alexander)
            assert recovered == tuple(pi) and strongly_connected(
                weighted_matrix(tuple(pi))
            )
            max_hensel_bits = max(max_hensel_bits, bits)
            larger += 1
    print(
        json.dumps(
            {
                "status": "PASS",
                "scope": "exact arithmetic and based words; no geometric realization test",
                "exhaustive_max_m": args.max_m,
                "exhaustive_inputs": exhaustive,
                "distinct_polynomials_by_m": by_m,
                "matrix_max_m": args.matrix_max_m,
                "independent_matrix_inputs": matrix_inputs,
                "bareiss_evaluations": evaluations,
                "larger_deterministic_inputs": larger,
                "max_hensel_modulus_bits": max_hensel_bits,
                "raw_seifert_unit": "det(V-tV^T)=t*Delta(t)",
                "marked_tree_family": tree_family_checks(
                    args.tree_max_m, args.matrix_max_m
                ),
                "degree_separated_tree_family": separated_tree_checks(
                    args.tree_max_m, args.matrix_max_m
                ),
                "repeated_labels": repeated_label_checks(),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
