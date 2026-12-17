"""Check the two-variable peripheral presentation after contracting a private site per sheet."""
from itertools import permutations, product
from random import Random

from verify_full_wreath_native_doubling import cycles, inverse
from verify_reversing_cycle_registrations import group_from_words
from verify_six_sheet_three_page_returns import path
from verify_two_block_cubic_six_words import filled_group


def check(x, y):
    size = len(x)
    unit = tuple(range(size))
    # In the four-letter model A = x^-1 and B = y on the first copy.
    perm = {'a': inverse(x) + tuple(size+i for i in unit),
            'b': y + tuple(size+i for i in unit),
            'n': tuple(size+i for i in unit) + unit}
    w = 'BAbnAba'
    commutator = w + 'n' + w.swapcase()[::-1] + 'n'
    large = filled_group(perm, ('a', 'b', 'n', commutator))
    small = filled_group({'x': x, 'y': y}, ('x', 'y', 'xyxYXY'))
    assert large.abelianisation() == small.abelianisation()
    large.simplify()
    small.simplify()
    assert (small.countGenerators() == 0) == (large.countGenerators() == 0)
    h = path(x, y)
    xprime = path(h, x, inverse(h))
    r = path(xprime, inverse(y))
    seen, todo = {0}, [0]
    while todo:
        i = todo.pop()
        for j in (xprime[i], y[i]):
            if j not in seen:
                seen.add(j)
                todo.append(j)
    plane = (len(seen) == size and
             sum(len(list(cycles(z))) for z in (xprime, y, r)) == size+2)
    if plane:
        rows = [[i+1, -(x[i]+1), h[i]+1] for i in unit]
        triple = group_from_words(size, rows)
        assert triple.abelianisation() == small.abelianisation()
        assert (triple.countGenerators() == 0) == (small.countGenerators() == 0)
    return small.countGenerators() == 0, plane


def main():
    rng = Random(9391)
    tested = trivial = planar = 0
    for size in range(1, 8):
        unit = tuple(range(size))
        stock = list(permutations(unit)) if size <= 4 else []
        pairs = product(stock, repeat=2) if stock else (
            (tuple(rng.sample(unit, size)), tuple(rng.sample(unit, size))) for _ in range(60))
        for x, y in pairs:
            reached, pending = {0}, [0]
            while pending:
                i = pending.pop()
                for j in (x[i], y[i]):
                    if j not in reached:
                        reached.add(j)
                        pending.append(j)
            if len(reached) == size:
                tested += 1
                success, plane = check(x, y)
                trivial += success
                planar += plane
    print(f'Compared {tested} transitive braid-word presentations, with {trivial} trivial simplifications.')
    print(f'Checked the balanced triangular presentation for {planar} connected planar comparisons.')


if __name__ == '__main__':
    main()
