"""Simplify the signed group of every rooted packet emitted by the tree census."""
import sys
from collections import Counter

from verify_full_wreath_native_doubling import compose, inverse
from verify_tree_square_groups_for_the_four_letter_test import square_group


def main():
    inventory = Counter()
    binary = Counter()
    total = 0
    for line in sys.stdin:
        a, n = (tuple(ord(ch) - ord('A') for ch in encoded) for encoded in line.split())
        k = len(a)
        assert len(n) == k
        b = compose(inverse(a), tuple((i + 1) % k for i in range(k)))
        group = square_group(a, b, n)
        assert group is not None
        hom = group.abelianisation()
        binary[hom.rank() + hom.torsionRank(2)] += 1
        if group.countGenerators() == 0:
            inventory['trivial'] += 1
        elif group.countGenerators() == 1 and hom.rank() == 0:
            inventory['nontrivial finite cyclic'] += 1
            inventory['C2'] += str(hom) == 'Z_2'
        total += 1
    print(f'Checked {total} commuting packets.')
    print('Simplified groups', dict(inventory))
    print('Binary homology dimensions', dict(sorted(binary.items())))


if __name__ == '__main__':
    main()
