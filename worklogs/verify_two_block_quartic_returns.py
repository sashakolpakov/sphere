"""Check the punctured rows, rotation count and explicit seventh-root stock."""

from itertools import permutations
from math import gcd
from random import Random

from verify_quartic_rail_equation import inv
from verify_schreier_fibre_forests import ct
from verify_three_residue_quartic import exposed, mul


def power(p, exponent):
    if exponent < 0:
        return power(inv(p), -exponent)
    result = list(range(len(p)))
    for _ in range(exponent):
        result = mul(p, result)
    return result


def forward(p, i, exponent):
    word = []
    backward = inv(p)
    for _ in range(abs(exponent)):
        if exponent > 0:
            word.append(i + 1)
            i = p[i]
        else:
            i = backward[i]
            word.append(-i - 1)
    return i, word


def reduce_word(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return result


def inverse_word(word):
    return [-x for x in reversed(word)]


def matrix_rank(rows):
    pivots = {}
    for row in rows:
        r = [x % 7 for x in row]
        for col in range(len(r)):
            if r[col] and col in pivots:
                m = r[col]
                r = [(a - m * b) % 7 for a, b in zip(r, pivots[col])]
            if r[col]:
                m = pow(r[col], -1, 7)
                pivots[col] = [(m * a) % 7 for a in r]
                break
    return len(pivots)


def check_rows(u, kappa):
    h = len(u)
    v = mul(kappa, power(u, 3))
    b = mul(inv(kappa), v, v, power(u, -14))
    rows = []
    for i in range(h):
        j, private = forward(u, i, 3)
        k, first = forward(u, j, 9)
        k, middle = forward(u, k, 2)
        end, last = forward(u, b[k], -3)
        assert end == kappa[j] == v[i]
        punctured = first + middle + (last if end else [])
        long_word = forward(u, i, 14)[1]
        second = forward(u, v[i], 3)[1] if end else []
        assert reduce_word(private + punctured + inverse_word(private)) == reduce_word(
            long_word + inverse_word(private + second)
        )
        counts = [0] * h
        for letter in punctured:
            counts[abs(letter) - 1] += 1 if letter > 0 else -1
        rows.append(counts)

    w = power(u, -3)
    p = mul(inv(v), w)
    d = h - ct(power(u, 14))
    c7 = sum(1 for cycle in cycles(u) if len(cycle) % 7 == 0)
    if ct(b) + ct(mul(kappa, b)) == h + 1 and matrix_rank(rows) == h:
        twice_g = h + 2 - ct(v) - ct(p) - ct(w)
        assert twice_g + ct(w) - c7 <= 2 + 3 * d
    assert sum(gcd(len(c), 14) for c in cycles(u)) == h - d
    return h - matrix_rank(rows)


def cycles(p):
    result = []
    unseen = set(range(len(p)))
    while unseen:
        i = next(iter(unseen))
        cycle = []
        while i in unseen:
            unseen.remove(i)
            cycle.append(i)
            i = p[i]
        result.append(cycle)
    return result


def check_stock(transport):
    b = len(transport)
    n = 7 * b
    h = 2 * n + 1
    q = [(i + 1) % h for i in range(h)]
    t = [(-i) % h for i in range(h)]
    v = mul(q, t)
    root = next(i for i in range(h) if v[i] == i)
    e = list(range(h))
    back = inv(transport)
    for index in range(n):
        j, a = divmod(index, 7)
        dest = transport[j] if a == 0 else back[j] if a == 1 else j
        nxt = 7 * dest + (a + 2) % 7 + 1
        e[index + 1] = nxt
        e[t[index + 1]] = t[nxt]
    w = mul(t, e)
    raw_u = power(w, 9)
    raw_kappa = mul(v, w)
    assert ct(raw_kappa) == 1
    order = []
    i = root
    for _ in range(h):
        order.append(i)
        i = raw_kappa[i]
    u = mul(inv(order), raw_u, order)
    kappa = [(i + 1) % h for i in range(h)]
    assert ct(mul(kappa, power(u, -4))) == 1
    assert power(u, 3)[0] == h - 1
    fine_b = [2 * ((i // 2 - 1) % h) if i % 2 == 0 else i for i in range(2 * h)]
    assert exposed(fine_b, 2 * (h - 1))
    assert check_rows(u, kappa) >= 6 * b
    return tuple(u)


if __name__ == "__main__":
    rng = Random(609154)
    for h in range(1, 42):
        kappa = [(i + 1) % h for i in range(h)]
        check_rows(rng.sample(range(h), h), kappa)
        cycle = list(range(1, h)) + [0]
        first = [forward(cycle, i, 14)[1] for i in range(h)]
        rows = [[word.count(i + 1) for i in range(h)] for word in first]
        assert matrix_rank(rows) == h - gcd(h, 14) + (h % 7 == 0)
    stocks = [check_stock(p) for p in permutations(range(3))]
    assert len(set(stocks)) == len(stocks)
    print("Verified exact free words, the mod-seven ranks and six distinct two-clock registrations.")
