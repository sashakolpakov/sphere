"""Check the full symmetric restricted action and the native sphere extensions."""

from itertools import product

from verify_fixed_barbell_action import CHOICES, RESTRICTED, blocks
from verify_four_comparisons_for_paired_doublets import (
    components, compose, cycles, inverse, planar, trivial_by_elimination,
)
from verify_imprimitive_barbell_lifts import lifted_table


def power(permutation, exponent):
    result = list(range(len(permutation)))
    for _ in range(exponent):
        result = compose(permutation, result)
    return result


def conjugate(left, permutation):
    return compose(left, compose(permutation, inverse(left)))


def support(permutation):
    return {i for i, image in enumerate(permutation) if image != i}


def check_generation(degree, count, x, z):
    padding = degree - 9 * count
    assert 5 <= padding <= 22 and degree > 2 * (padding + 2)
    pairs = power(z, 5)
    assert {frozenset(c) for c in cycles(pairs) if len(c) > 1} == {
        frozenset((9*j + 6, 9*j + 8)) for j in range(count)
    }
    ends = compose(pairs, conjugate(power(x, 9), pairs))
    shifted = conjugate(power(x, padding+2), ends)
    commutator = compose(conjugate(ends, shifted), inverse(shifted))
    assert support(commutator) == {6, 8, 10}
    assert len(cycles(commutator)) == degree - 2
    assert (degree - len(cycles(z))) % 2 == 1
    if degree % 2 == 0:
        fixed_even = [i for i in range(9*count, degree) if i % 2 == 0]
        a, b = fixed_even[:2]
        assert (z[a], z[b], z[2]) == (a, b, 1)


def check_action(bits, degree, x, z):
    boundary = 9*len(bits)
    y = blocks([CHOICES[bit] for bit in bits]) + list(range(boundary, degree))
    t = compose(inverse(x), y)
    assert compose(inverse(t), compose(y, t)) == z
    assert len(cycles(z)) + len(cycles(compose(z, x))) == degree + 1
    words = [[i+1, t[i]+1, -z[i]-1] for i in range(degree)]
    assert trivial_by_elimination(words, degree)
    p, b, mate = lifted_table(y)
    assert len(set(components(p, b))) == 1
    assert len(cycles(p)) + len(cycles(b)) + len(cycles(compose(p, inverse(b)))) == len(p) + 2
    assert planar(p, mate) and planar(b, mate)
    return tuple(y)


def main():
    for degree in (53, 54, 97, 128):
        count = (degree-5)//9
        if count % 2 == 0:
            count -= 1
        x = [(i+1) % degree for i in range(degree)]
        z = blocks([RESTRICTED]*count) + list(range(9*count, degree))
        check_generation(degree, count, x, z)
        if degree <= 54:
            choices = product((0, 1), repeat=count)
        else:
            choices = [tuple(value for _ in range(count)) for value in (0, 1)]
            choices.append(tuple(i % 2 for i in range(count)))
        images = [check_action(bits, degree, x, z) for bits in choices]
        assert len(set(images)) == len(images)
        print(f'd={degree}  cells={count}  distinct sphere extensions checked={len(images)}')


if __name__ == '__main__':
    main()
