"""Exact checks of the packet trace proof, using only integer and rational arithmetic."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import lcm

TRACE_ERROR = Q(1, 10**6)
BOUND_ERROR = Q(1, 10**4)
RATE = Q(3551, 25000)
STAGES = range(16, 10, -1)


def minimum_diagonal(h):
    return Q(26, 9 * (h + 1))


def spectral_constants():
    # The proof uses ell = 3*b*2**b. All checks avoid constructing this power.
    b = 10**8
    assert 3 * 5 <= 2**4
    assert 6 * (Q(4, b) + Q(1, 1 + b)) < TRACE_ERROR
    assert Q(2, 3) ** 9 < Q(1, 27)
    for h in (4, 5, 6):
        # All possible local normalizations at a corner.
        for counts in combinations_with_replacement(range(1, h), 3):
            alpha = sum(Q(1, p) for p in counts)
            moment = alpha**2 + sum(Q(p - 1, p**2) for p in counts)
            assert moment / alpha <= 1 + Q(2, 3) * alpha <= 3
            t = 1 + Q(2, 3) * alpha
            assert alpha * (1 - (1 - t / 3) ** 9) / t >= minimum_diagonal(h)


def cost():
    dual = dict(zip(STAGES, (4897, 6833, 8542, 10360, 12333, 15000), strict=True))
    table = [(14, 2), (15, 4), (10, 4), (11, 6), (6, 4), (7, 6)]
    stops = {}
    for g, (gamma, alpha) in zip(STAGES, table, strict=True):
        h = (g + 1) // 2 - 2
        assert 4 <= h <= 6 and h + 1 < Q(g, 2) <= h + 2
        assert gamma == 6 * h - g - 6 and alpha == 2 * gamma + 4 - h * (h - 1)
        beta = minimum_diagonal(h)
        assert 4 * beta / (4 - beta) >= Q(4, gamma)
        for degree in range(1, h + 1):
            # Sum over x and use sum h_x=3T.
            assert degree**2 >= (2 * h - 1) * degree - h * (h - 1)
            assert degree**2 - Q(g + 3, 3) * degree + 4 >= alpha - gamma * (
                2 - Q(degree, 3)
            )
        stops[g] = Q(gamma, alpha) + BOUND_ERROR
        assert 0 < 1 / (Q(alpha, gamma) - TRACE_ERROR) <= stops[g]
    multiplier = {g: Q(dual[g], 10**6) for g in STAGES}
    assert RATE < Q(1, 7)
    paid = []
    for i in range(16, 9, -1):
        price = Q(i, 2)
        coefficient = RATE * price + sum(
            multiplier[g] * (price if i < g else -stops[g]) for g in STAGES
        )
        paid.append(coefficient)
    free = RATE - sum(stops[g] * multiplier[g] for g in STAGES)
    assert min(paid) >= 1 and free >= Q(1, 200)
    print(f"rate {RATE}, minimum paid coefficient {min(paid)}, free coefficient {free}")


def rank(columns):
    basis = {}
    for col in columns:
        row = {i: Q(t) for i, t in col.items() if t}
        while row:
            pivot = min(row)
            if pivot not in basis:
                basis[pivot] = {i: t / row[pivot] for i, t in row.items()}
                break
            scale = row[pivot]
            for i, t in basis[pivot].items():
                row[i] = row.get(i, 0) - scale * t
                if row[i] == 0:
                    del row[i]
    return len(basis)


def signed_corners(faces):
    """On fixed index triples use every four-row virtual packet they support."""
    names = sorted({v for f in faces for v in f})
    packets = [t for t in combinations(names, 4) if set(combinations(t, 3)) <= faces]
    columns = []
    dependencies = []
    quotient = []
    for j, t in enumerate(packets):
        # Vary the common orientation and corner order independently.
        dep = {f: (-1) ** (i + j) for i, f in enumerate(combinations(t, 3))}
        dependencies.append(dep)
        signed = Counter()
        for f, sign in dep.items():
            for k, e in enumerate(combinations(f, 2)):
                signed[e] += sign * (-1) ** k
        assert len(signed) == 6 and not any(signed.values())
        order = t[j % 4 :] + t[: j % 4]
        for a in order:
            col = {(f, a): sign for f, sign in dep.items() if a in f}
            columns.append(col)
            quotient.append(
                {
                    (f, b): col.get((f, b), 0) - col.get((f, f[2]), 0)
                    for f in dep
                    for b in f[:2]
                }
            )
    counts = Counter(f for dep in dependencies for f in dep)
    for x, y in combinations(columns, 2):
        assert len(x.keys() & y.keys()) <= 1
    r, z = rank(columns), rank(dependencies)
    assert rank(quotient) <= r - z
    return columns, counts, z, r


def trace_check(faces, ell):
    # These examples check the spectral step. It does not require full return rank.
    h = max(Counter(e for face in faces for e in combinations(face, 2)).values())
    assert 4 <= h <= 6
    cols, counts, z, r = signed_corners(faces)
    assert 1 <= max(counts.values()) < h
    size = len(cols)
    a = size // 4
    scale = lcm(*counts.values())
    # Integral scaled Gram matrix, then F via powers of the lazy step.
    gram = [
        [
            sum(
                col[t] * other[t] * (scale // counts[t[0]])
                for t in col.keys() & other.keys()
            )
            for other in cols
        ]
        for col in cols
    ]
    assert rank([dict(enumerate(row)) for row in gram]) == r
    step = 3 * scale
    lazy = [
        [(step if i == j else 0) - t for j, t in enumerate(row)]
        for i, row in enumerate(gram)
    ]
    sparse = [[(i, x) for i, x in enumerate(row) if x] for row in lazy]
    power = lazy
    for _ in range(1, ell):
        power = [
            [sum(t * row[i] for i, t in entries) for entries in sparse] for row in power
        ]
    unit = step**ell
    hat = [
        [(unit if i == j else 0) - t for j, t in enumerate(row)]
        for i, row in enumerate(power)
    ]
    beta = minimum_diagonal(h)
    assert all(hat[i][i] >= beta * unit for i in range(size))
    grouped = []
    for i in range(0, size, 4):
        row = {}
        for j in range(0, size, 4):
            support = [
                (k, l) for k in range(i, i + 4) for l in range(j, j + 4) if hat[k][l]
            ]
            assert len({k for k, _ in support}) == len(support)
            assert len({l for _, l in support}) == len(support)
            if i == j:
                assert all(k == l for k, l in support)
            else:
                assert len(support) <= 3
            row[j // 4] = Q(sum(hat[k][l] for k, l in support), 4 * unit)
        grouped.append(row)
    assert rank(grouped) == z
    m = Q(sum(row[i] for i, row in enumerate(hat)), unit)
    square = Q(sum(t * t for row in hat for t in row), unit**2)
    diag = [row[i] for i, row in enumerate(grouped)]
    off = sum(t**2 for i, row in enumerate(grouped) for j, t in row.items() if i != j)
    assert m == 4 * sum(diag)
    assert r >= m >= square >= 4 * sum(t**2 for t in diag) + Q(16, 3) * off
    assert 4 * z - m >= sum(t * (1 - t) for t in diag) >= beta * (a - m / 4)
    assert 4 * z - m >= 4 * beta / (4 - beta) * (a - z)
    print(f"{a} packet types, r={r}, z={z}, ell={ell}, trace={m}")


if __name__ == "__main__":
    spectral_constants()
    cost()
    trace_check(set(combinations(range(6), 3)), 9)
    trace_check(set(combinations(range(7), 3)) - {(0, 1, 2), (0, 4, 5)}, 10)
    trace_check(set(combinations(range(8), 3)), 9)
