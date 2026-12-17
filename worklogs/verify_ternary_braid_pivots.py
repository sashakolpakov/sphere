"""Verify the ternary triangular rows, all orientations of a two-triple bank, and a finite seed."""
from itertools import permutations, product

from verify_full_wreath_native_doubling import cycles, inverse
from verify_reversing_cycle_registrations import group_from_words
from verify_six_sheet_three_page_returns import path
from verify_two_block_cubic_six_words import filled_group


def count(permutation):
    return len(list(cycles(permutation)))


def main():
    cases = 0
    for s in permutations(range(4)):
        for signs in product((0, 1), repeat=2):
            a, b = list(range(6)), list(range(6))
            swaps = [list(range(4)), list(range(4))]
            for i, sign in enumerate(signs):
                row = (3*i, 3*i+1, 3*i+2) if sign == 0 else (3*i, 3*i+2, 3*i+1)
                for j, site in enumerate(row):
                    a[site] = row[(j+1) % 3]
                b[3*i+2] = 3*i
                swaps[sign][2*i], swaps[sign][2*i+1] = 2*i+1, 2*i
            for j, image in enumerate(s):
                b[3*(j//2)+j%2] = 3*(image//2)+(1 if image%2 else 2)
            assert count(path(b, inverse(a))) == signs.count(0) + count(path(s, swaps[0]))
            assert count(path(a, b)) == signs.count(1) + count(path(s, swaps[1]))
            pure = sum(all(j % 2 == 0 for j in cycle) for cycle in cycles(s))
            group = group_from_words(6, [[a[a[i]]+1, a[i]+1, -b[i]-1] for i in range(6)])
            assert group.countGenerators() == pure and group.countRelations() == 0
            cases += 1
    a = (1, 2, 0, 4, 5, 3, 7, 8, 6)
    b = (3, 4, 6, 1, 8, 7, 2, 5, 0)
    p, q = path(b, inverse(a)), path(a, b)
    assert count(p) + count(q) + count(path(p,q)) == 11
    seen, pending = {0}, [0]
    while pending:
        j = pending.pop()
        for dest in (p[j], q[j]):
            if dest not in seen:
                seen.add(dest)
                pending.append(dest)
    assert len(seen) == 9
    x, y = path(inverse(a), b), path(inverse(b), a, a)
    original = filled_group({'x': x, 'y': y}, ('x','y','xyxYXY'))
    triangle = group_from_words(9, [[a[a[i]]+1, a[i]+1, -b[i]-1] for i in range(9)])
    for group in (original, triangle):
        group.simplify()
        assert group.countGenerators() == 1 and str(group.abelianisation()) == 'Z_3'
    print(f'Checked {cases} mixed-orientation banks and the nine-site native cyclic group of order three.')


if __name__ == '__main__':
    main()
