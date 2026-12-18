"""Verify the central lifts over the two nontrivial mixed braid packets."""

from itertools import product

from verify_neutral_schreier_rows import cyclically_reduce, inverse, reduce_word, substitute


def cycles(p):
    seen = set()
    result = []
    for i in range(len(p)):
        if i in seen:
            continue
        cycle = []
        while i not in seen:
            seen.add(i)
            cycle.append(i)
            i = p[i]
        result.append(cycle)
    return result


def lifts(p, power, order):
    for shift in product(range(order), repeat=len(p)):
        if any(power // len(c) * sum(shift[i] for i in c) % order != 1 % order
               for c in cycles(p)):
            continue
        yield tuple(p[i] * order + (j + shift[i]) % order
                    for i in range(len(p)) for j in range(order))


def eliminate(a, d):
    rows = [reduce_word((-(i + 1), a[i] + 1, d.index(i) + 1)) for i in range(len(a))]
    remaining = len(a)
    while True:
        rows = [v for w in rows if (v := cyclically_reduce(w))]
        choices = [(len(w), i, j) for i, w in enumerate(rows) for j, x in enumerate(w)
                   if sum(abs(t) == abs(x) for t in w) == 1]
        if not choices:
            return remaining, rows
        _, i, j = min(choices)
        w = rows.pop(i)
        replacement = inverse(w[:j]) + inverse(w[j + 1:])
        rows = [substitute(word, w[j], replacement) for word in rows]
        remaining -= 1


def verify(x_blocks, y_blocks, order, success):
    valid = 0
    inventory = None
    for x in lifts(x_blocks, 2, order):
        for y in lifts(y_blocks, 3, order):
            a = tuple(y.index(i) for i in x)
            profile = tuple(sorted(map(len, cycles(a))))
            if profile[-1] > 3:
                continue
            assert inventory in (None, profile)
            inventory = profile
            d = tuple(x.index(y[y[i]]) for i in range(len(x)))
            assert all(y.index(a[d[i]]) == i for i in range(len(x)))
            generators, rows = eliminate(a, d)
            if success:
                assert not rows and generators == len(profile) - 1
            else:
                assert generators == 2 and len(rows) == 1 and rows[0] == (2, 1, 2, 1)
            valid += 1
    # The blockwise shift gauges have a diagonal stabilizer of size order.
    assert valid == order ** (len(x_blocks) - 1)
    print('degree', len(x_blocks) * order, 'A lengths', inventory, 'lift tables', valid)


if __name__ == '__main__':
    for ell in (1, 3):
        verify((1, 0, 2), (1, 2, 0), ell, True)
    for ell in (1, 2, 4):
        verify((1, 0, 3, 2), (1, 2, 0, 3), ell, ell != 1)
