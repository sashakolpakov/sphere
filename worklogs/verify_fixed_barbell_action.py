"""Check the fixed restricted action and the two nonabelian filling choices."""
from itertools import product

from verify_four_comparisons_for_paired_doublets import (
    compose, components, cycles, inverse, trivial_by_elimination,
)
from verify_imprimitive_barbell_lifts import lifted_table


CHOICES = (
    (0, 7, 4, 6, 5, 3, 2, 1, 8),
    (0, 7, 5, 4, 6, 3, 2, 1, 8),
)
RESTRICTED = (0, 5, 1, 2, 3, 4, 8, 7, 6)


def blocks(choices):
    return [9*j+x for j, block in enumerate(choices) for x in block]


def check(bits):
    # Repeating the word gives n/2 two-element blocks for the coset action.
    y = blocks([CHOICES[bit] for bit in bits] * 2)
    n = len(y)
    x = [(j+1) % n for j in range(n)]
    t = [(v-1) % n for v in y]
    z = compose(inverse(t), compose(y, t))
    assert z == blocks([RESTRICTED] * (2 * len(bits)))
    assert all(y[(j+n//2) % n] == (y[j]+n//2) % n for j in range(n))
    assert len(cycles(z)) + len(cycles(compose(z, x))) == n + 1
    words = [[i+1, t[i]+1, -z[i]-1] for i in range(n)]
    assert trivial_by_elimination(words, n)
    p, b, mate = lifted_table(y)
    assert len(set(components(p, b))) == 1
    assert len(cycles(p)) + len(cycles(b)) + len(cycles(compose(p, inverse(b)))) == len(p) + 2
    for rotation in (p, b):
        orbit_count = len(set(components(rotation, mate)))
        assert len(cycles(rotation)) + len(cycles(mate)) + len(cycles(compose(rotation, mate))) == len(p) + 2*orbit_count
    return y


if __name__ == '__main__':
    for h in range(1, 5):
        choices = {tuple(check(bits)) for bits in product((0, 1), repeat=h)}
        assert len(choices) == 2**h
        print(f'{2**h} extensions over one fixed restricted action on {18*h} sheets')
