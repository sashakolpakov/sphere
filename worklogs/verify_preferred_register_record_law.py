"""Check original preferred-child record expectations and the eight-leaf physical estimate."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import exp, log


@lru_cache(maxsize=None)
def forward_records(height, p, q):
    if not height:
        return F(1)
    a = (1 - q) * p
    left = q + a
    right = q + a * q / left
    return forward_records(height - 1, p, left) / 2 + (
        right / (2 * q) * forward_records(height - 1, p, right)
    )


keys = tuple(product(range(2), repeat=3))


def leaf(bits):
    return 2 * bits[0] + bits[1 + bits[0]]


def preferred_kernel(p):
    transitions = {}
    for bits in keys:
        row = {}
        for top, bottom in product(range(2), repeat=2):
            successor = list(bits)
            successor[0] ^= top
            successor[1 + successor[0]] ^= bottom
            row[tuple(successor)] = (p if top else 1-p) * (p if bottom else 1-p)
        transitions[bits] = row
    return transitions


def solve(matrix, rhs):
    """Gauss–Jordan elimination with rational coefficients."""
    rows = [row[:] + [value] for row, value in zip(matrix, rhs)]
    for i in range(len(rows)):
        j = next(j for j in range(i, len(rows)) if rows[j][i])
        rows[j], rows[i] = rows[i], rows[j]
        pivot = rows[i][i]
        rows[i] = [value / pivot for value in rows[i]]
        for k, row in enumerate(rows):
            if k != i and row[i]:
                factor = row[i]
                rows[k] = [a - factor*b for a, b in zip(row, rows[i])]
    return [row[-1] for row in rows]


def hit_before_stopping(kernel, q, threshold):
    matrix, rhs = [], []
    for bits in keys:
        hit = leaf(bits) >= threshold
        matrix.append([
            F(bits == nxt) - (0 if hit else (1-q) * kernel[bits].get(nxt, 0))
            for nxt in keys
        ])
        rhs.append(F(hit))
    return dict(zip(keys, solve(matrix, rhs)))


def two_level_rewards(p, q):
    """One forward scan of a four-key child run, including its ultimate bookend test."""
    kernel = preferred_kernel(p)
    original = F(1)
    records = F(0)
    inserted = F(0)
    for initial in range(4):
        hit = hit_before_stopping(kernel, q, initial + 2)
        states = [(b, maximum) for b in keys for maximum in range(max(initial, leaf(b)), 4)]
        matrix, raw, charge, virtual = [], [], [], []
        for bits, maximum in states:
            row = kernel[bits]
            matrix.append([
                F((bits, maximum) == (nxt, m)) - (
                    (1-q)*row.get(nxt, 0) if m == max(maximum, leaf(nxt)) else 0
                ) for nxt, m in states
            ])
            improvements = [(nxt, prob) for nxt, prob in row.items() if leaf(nxt) > maximum]
            raw.append(sum((1-q)*prob for nxt, prob in improvements))
            saved = sum((1-q)*prob*hit[nxt] for nxt, prob in improvements)
            charge.append(saved)
            virtual.append(saved if leaf(bits) < maximum else F(0))

        def expectation(rewards):
            values = solve(matrix, rewards)
            return sum(value for (b, m), value in zip(states, values)
                       if leaf(b) == m == initial) / len(keys)

        original += expectation(raw)
        records += expectation(charge)
        inserted += expectation(virtual)
    return original, records, inserted


def main():
    for p, q in [(F(1, 2), F(1, 2)), (F(1, 4), F(1, 4)), (F(2, 3), F(1, 5)),
                 (F(1, 7), F(3, 4)), (F(2, 5), F(1))]:
        raw, records, inserted = two_level_rewards(p, q)
        assert raw == forward_records(2, p, q), (p, q, raw)
        if p == q == F(1, 2):
            assert (records, inserted) == (F(17, 105), F(1, 84))
        if p == q == F(1, 4):
            assert (records, inserted) == (F(3555, 15022), F(127089, 5528096))
            cost = 1 + 3*p + 2*p*(records + 2*inserted)
            entropy = -3*(p*log(p) + (1-p)*log(1-p))
            print('Eight-leaf mean cost bound and rate lower bound:', cost, exp(entropy/float(cost)))
    print('All five exact geometric-window comparisons passed.')


if __name__ == '__main__':
    main()
