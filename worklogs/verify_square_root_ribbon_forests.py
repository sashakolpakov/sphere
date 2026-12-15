"""Check the cyclic orders, omitted bands and quotient faces of square-root dipoles."""

from collections import Counter
from itertools import product
from math import prod


def pairings(sites):
    if not sites:
        yield ()
        return
    first, *others = sites
    for index, partner in enumerate(others):
        for rest in pairings(others[:index] + others[index + 1:]):
            yield ((first, partner),) + rest


def cycles(permutation):
    seen = set()
    result = []
    for start in range(len(permutation)):
        if start in seen:
            continue
        orbit = []
        site = start
        while site not in seen:
            seen.add(site)
            orbit.append(site)
            site = permutation[site]
        assert site == start
        result.append(orbit)
    return result


def check(r, h):
    blocks = 2 * r
    width = blocks * h
    charts = Counter()
    for matching in pairings(list(range(blocks))):
        partner = [None] * blocks
        for u, v in matching:
            partner[u], partner[v] = v, u
        quotient_walk = [(partner[x] + 1) % blocks for x in range(blocks)]
        quotient_rims = len(cycles(quotient_walk))
        assert (r + 1 - quotient_rims) % 2 == 0
        for shifts in product(range(h), repeat=r):
            exchange = [None] * width
            for (u, v), shift in zip(matching, shifts):
                for j in range(h):
                    exchange[u + blocks * j] = v + blocks * ((j + shift) % h)
                    exchange[v + blocks * j] = u + blocks * ((j + 1 - shift) % h)
            white = [None] * width
            for i, image in enumerate(exchange):
                assert exchange[image] == (i + blocks) % width
                white[image] = exchange[(i + 1) % width]
            assert all(exchange[white[i]] == (exchange[i] + 1) % width for i in range(width))
            orbits = cycles(exchange)
            assert len(orbits) == r and all(len(orbit) == 2 * h for orbit in orbits)
            # A retained path through each orbit supplies one fewer band than vertices.
            assert sum(len(orbit) - 1 for orbit in orbits) == width - r
            # Darts 0..width-1 point from the first vertex to the second;
            # darts width..2*width-1 point in the reverse direction.
            face_next = [width + white[i] for i in range(width)]
            face_next.extend((i + 1) % width for i in range(width))
            faces = cycles(face_next)
            face_of = {dart: index for index, face in enumerate(faces) for dart in face}
            rim_action = []
            for face in faces:
                images = {face_of[exchange[d % width] + (width if d < width else 0)]
                          for d in face}
                assert len(images) == 1
                rim_action.append(images.pop())
            assert len(cycles(rim_action)) == quotient_rims
            charts[tuple(white)] += 1
    total = h ** r * prod(range(1, blocks, 2))
    assert sum(charts.values()) == total and max(charts.values()) <= width
    return total


if __name__ == '__main__':
    for r, h in [(1, 1), (2, 1), (3, 1), (4, 1), (5, 1),
                 (2, 2), (3, 2), (4, 2), (2, 3), (3, 3)]:
        print(f'{r=}, {h=}, {check(r, h)} square roots')
