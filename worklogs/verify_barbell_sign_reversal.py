"""Check the native colour isomorphism over the free group, before any specialization."""

from verify_imprimitive_barbell_lifts import B, MATE, P
from verify_fixed_barbell_action import CHOICES
from verify_four_comparisons_for_paired_doublets import compose, inverse
from verify_one_sided_free_quotients import invert_word, reduce_word


def main():
    rows = (tuple(range(6)), MATE, P, B)
    turns = ((1,), (), (2,), (1,), (2,), ())
    colours = (1, 0, 3, 2)
    positives = (0, 5, 2, 3, 4, 1)
    negatives = (3, 1, 4, 0, 2, 5)

    def voltage(colour, site):
        if colour != 3:
            return ()
        return reduce_word(turns[site] + invert_word(turns[B[site]]))

    for colour, row in enumerate(rows):
        for source, target in enumerate(row):
            image_colour = colours[colour]
            assert rows[image_colour][positives[source]] == negatives[target]
            reflected = tuple(-letter for letter in voltage(colour, source))
            transported = voltage(image_colour, positives[source])
            assert reduce_word(transported + turns[target]) == reduce_word(turns[source] + reflected)
    x = list(range(1, 9)) + [0]
    for y in CHOICES:
        ti = compose(x, inverse(y))
        zi = compose(inverse(ti), compose(inverse(y), ti))
        assert inverse(zi) == [2, 1, 0, 7, 3, 4, 5, 6, 8]
    print('All 24 directed native face registrations agree as words in the free group.')
    print('Both nine-site sphere readings also agree on the second labelled page.')


if __name__ == '__main__':
    main()
