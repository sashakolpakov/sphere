"""Exhaust the axis-bounded word equations for three registered barbell pages."""

from collections import Counter

from verify_one_sided_free_quotients import canonical, invert_word, reduce_word


X, Y = (1,), (2,)


def multiply(*words):
    return reduce_word(letter for word in words for letter in word)


def conjugate(prefix, word):
    return multiply(prefix, word, invert_word(prefix))


def axis_data(word):
    i = 0
    while len(word) - 2 * i >= 2 and word[i] == -word[-1 - i]:
        i += 1
    return word[:i], word[i:len(word) - i]


def axis_points(word, radius):
    prefix, period = axis_data(word)
    points = {prefix}
    for direction in (period, invert_word(period)):
        point = prefix
        for i in range(radius + len(prefix) + 1):
            point = multiply(point, (direction[i % len(direction)],))
            if len(point) <= radius:
                points.add(point)
    return points


def page_models():
    models = []
    for connector in ((2, -1), (-2, 1)):
        z = conjugate(connector, Y)
        models.extend((
            (X, invert_word(z)), (X, multiply(X, z)),
            (invert_word(X), z), (invert_word(X), multiply(invert_word(z), invert_word(X))),
        ))
    return models


def registered(word, sign):
    # The marked immersion is an x-loop, a y then inverse-x path, and a y-loop.
    steps = {
        (0, 1): 0, (0, -1): 0, (0, 2): 1, (1, -2): 0,
        (1, -1): 2, (2, 1): 1, (2, 2): 2, (2, -2): 2,
    }
    vertex = 0
    for letter in word:
        vertex = steps.get((vertex, sign * letter))
        if vertex is None:
            return False
    return vertex == 0


def main():
    z = conjugate((2, -1), Y)
    profiles = {canonical(z), canonical(multiply(X, z))}
    # Independent check of the two minimal connectors between the x and y axes.
    connectors = [
        (i, j) for i in (2, -2) for j in (1, -1)
        if canonical(multiply(X, conjugate((i, j), Y))) == canonical(multiply(X, z))
    ]
    assert set(connectors) == {(2, -1), (-2, 1)}
    counts = Counter()
    for x0, w0 in page_models():
        e = multiply(w0, invert_word(x0))
        for x1_base, w1_base in page_models():
            d = multiply(invert_word(w1_base), x1_base)
            if (len(w0) + len(d)) % 2 == 0:
                continue  # Their product must be conjugate to x or inverse x.
            radius_to_axis = max(len(axis_data(w)[0]) for w in (x0, w0, e, x1_base, w1_base, d))
            length_bound = 2 * (radius_to_axis + 2 + 6) + 2
            radius = 2 * length_bound + radius_to_axis
            first = axis_points(w0, radius)
            second = [invert_word(point) for point in axis_points(d, radius)]
            conjugators = {multiply(left, right) for left in first for right in second}
            for h in conjugators:
                if len(h) > length_bound:
                    continue
                x1, w1 = (conjugate(h, word) for word in (x1_base, w1_base))
                t = multiply(x1, w0)
                x2, w2 = multiply(t, invert_word(w1)), multiply(t, invert_word(x0))
                if canonical(x2) != canonical(X):
                    continue
                if {canonical(w2), canonical(multiply(x2, invert_word(w2)))} != profiles:
                    continue
                images = (x0, x1, x2, t)
                membership = tuple(all(registered(word, sign) for word in images) for sign in (1, -1))
                counts[membership] += 1
    assert counts == {(True, False): 12, (False, True): 12}
    print('24 normalized solutions: 12 inside each registered subgroup, none outside both.')


if __name__ == '__main__':
    main()
