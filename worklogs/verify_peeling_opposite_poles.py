"""Recover the physical row permutation from marked turns and supplied seed pairs."""

from collections import Counter
from itertools import permutations

from verify_adaptive_cycle_certificates import compose
from verify_clock_cycle_substitution import cycles, inverse
from verify_smoothing_complete_bigons import rotation


def variable_blocks(n, minimum=1):
    if not n:
        yield []
    for first in range(minimum, n + 1):
        for rest in variable_blocks(n - first, first):
            yield [first, *rest]


def first_return_marks(r, f, seed_high=False):
    """Encoder only: choose a row with one unknown variable, seed a high pole if stuck."""
    variables = cycles(r)
    name = {a: i for i, pole in enumerate(variables) for a in pole}
    rows = cycles(f)
    unseen = set(range(len(variables)))
    finv = inverse(f)
    seeds, out_mark, in_mark = [], {}, set()

    def seed(i):
        a = variables[i][0]
        seeds.append((finv[a], a))
        unseen.remove(i)

    if seed_high:
        for i, pole in enumerate(variables):
            if len(pole) > 2:
                seed(i)
    while unseen:
        for row in rows:
            left = [a for a in row if name[a] in unseen]
            if left and all(name[a] == name[left[0]] for a in left):
                a = left[0]
                next_site = left[1 % len(left)]
                k, target = 0, a
                while target != next_site:
                    target = r[target]
                    k += 1
                out_mark[a] = k
                in_mark.add(finv[next_site])
                unseen.remove(name[a])
                break
        else:
            if seed_high:
                return
            # Choose a larger-degree seed when possible.
            seed(max(unseen, key=lambda i: (len(variables[i]), -i)))
    return seeds, out_mark, in_mark


def decode(r, s, seeds, out_mark, in_mark):
    """No f, row IDs, variable names, or removal chronology."""
    known, done = {}, set()

    def pair(in_site, out_site):
        i, o = in_site, out_site
        while i not in known:
            assert o not in done
            known[i] = o
            done.add(o)
            i, o = s[i], r[o]
        assert (i, o) == (in_site, out_site)

    for i, o in seeds:
        pair(i, o)
    while len(known) < len(r):
        for a, offset in out_mark.items():
            if a in done:
                continue
            b = a
            while b in known:
                b = known[b]
            if b in in_mark:
                o = a
                for _ in range(offset):
                    o = r[o]
                pair(b, o)
                break
        else:
            raise AssertionError("Incomplete decoding")
    return [known[i] for i in range(len(r))]


def low_columns_independent(r, f):
    rows = cycles(f)
    row = {site: i for i, sites in enumerate(rows) for site in sites}
    pivots = {}
    for pole in cycles(r):
        if len(pole) > 2:
            continue
        column = 0
        for a in pole:
            column ^= 1 << row[a]
        while column:
            bit = column.bit_length() - 1
            if bit not in pivots:
                pivots[bit] = column
                break
            column ^= pivots[bit]
        if not column:
            return False
    return True


def check(n):
    counts = Counter()
    for blocks in variable_blocks(n):
        pos = 0
        poles = []
        for d in blocks:
            poles.append(list(range(pos, pos + d)))
            pos += d
        r = rotation(poles)
        for f in permutations(range(n)):
            s = compose(inverse(f), compose(r, f))
            data = first_return_marks(r, f)
            assert decode(r, s, *data) == list(f)
            counts["all"] += 1
            if any(k != 0 for k in data[1].values()):
                counts["nonzero_offset"] += 1
            if low_columns_independent(r, f):
                data = first_return_marks(r, f, seed_high=True)
                assert data is not None and len(data[0]) == sum(d > 2 for d in blocks)
                assert decode(r, s, *data) == list(f)
                counts["independent_low"] += 1
    return dict(counts)


if __name__ == "__main__":
    for n in range(1, 8):
        print(n, check(n), flush=True)
