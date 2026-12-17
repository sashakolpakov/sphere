"""Check the simultaneous positive six-band relations on doubled partner orders."""

from itertools import permutations
from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon
from verify_reversing_cycle_registrations import compose, cycles, inverse
from verify_root_broken_secondary_rim_pivots import (
    build_root_broken_prism, free_image, pivot_free_words,
)


def doubled_order(blocks):
    return (0, *(1 + 2*t + bit for t in blocks for bit in range(2)))


def opening_path(k, i):
    """Directed new-layer bands starting on the lower main contour."""
    sites = 12*k
    new = 6*sites
    return (new + 3*(sites + 6*k + i) + 2, new + 3*i, new + 3*(11*k+i))


def pair_curves(k):
    return [opening_path(k, i) + opening_path(k, i+1) for i in range(1, k, 2)]


def reduced_pivot_images(rho, triples):
    """Images of all original positive letters after the entire pair batch."""
    k = len(triples)
    pairs = (k-1)//2
    # New generators 1,...,pairs; then z_0, the opening root and the closing root.
    images = [(pairs+1,)]
    for t in range(1, pairs+1):
        images.extend(((t,), (-t,)))
    images.extend(((pairs+2,), (pairs+3,)))
    return tuple(free_image(w, images) for w in pivot_free_words(rho, triples))


def verify(blocks):
    order = doubled_order(blocks)
    k = len(order)
    data = build_root_broken_prism(k, 1, 0, order)
    rho, triples = data[0], data[2]
    labels = tuple(data[8])*2
    rotation, ordinary, reversal = data[9:12]
    faces = compose(ordinary, rotation)
    partner = compose(inverse(rotation), reversal)
    paths = [opening_path(k, i) for i in range(k)]
    arrivals = {partner[p[-1]]: ('V', i) for i, p in enumerate(paths)}
    departures = {p[0]: ('U', i) for i, p in enumerate(paths)}
    selected = departures | arrivals
    main = next(f for f in cycles(faces) if paths[0][0] in f)
    contour = [selected[s] for s in main if s in selected]
    place = {mark: j for j, mark in enumerate(contour)}
    back = inverse(order)
    assert len(contour) == len(place) == 2*k
    for i in range(k):
        j = back[(order[i]-1) % k]
        pos = place['U', i]
        assert contour[(pos+1) % (2*k)] == ('V', j)
        assert contour[(pos+2) % (2*k)] == ('U', (j-1) % k)

    original = pivot_free_words(rho, triples)
    remaining = reduced_pivot_images(rho, triples)
    for i, path in enumerate(paths[1:], 1):
        assert [free_image([labels[dart]], original) for dart in path] == [
            (i+1,), (-(i+1),), (i+1,)
        ]
    curves = pair_curves(k)
    cut_normal_ribbon(faces, partner, labels, curves)
    for t, curve in enumerate(curves):
        word = [labels[s] for s in curve]
        assert free_image(word, original) == (2*t+2, 2*t+3)
        assert free_image(word, remaining) == ()

    # Verify the support and the free coordinates of the reduced bank prefixes.
    for i, j, _ in triples:
        t = i//2
        expected = (-t,) if i and i % 2 == 0 else ()
        assert remaining[3*k + i] == expected
        assert remaining[3*k + j] == tuple(-x for x in expected)
    assert max(len(w) for w in remaining) <= 2


if __name__ == '__main__':
    cases = [p for m in range(1, 5) for p in permutations(range(m))]
    rng = Random(23017)
    for m in (5, 8, 16, 32):
        order = list(range(m))
        rng.shuffle(order)
        cases.append(order)
    for order in cases:
        verify(order)
    print(f'Verified {len(cases)} doubled orders, through 32 simultaneous pair curves.')
