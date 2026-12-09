"""Compare the doubled-tree sphere criterion with Regina on specified registrations.

An input JSON object supplies two plane trees under keys `a`,`b`. Each tree
has `first` and `second` arrays of vertex rotations, with edges numbered from
zero. `pairing` maps the doubled edge names of a to those of b. Use --all
to check every such pairing, or omit the input file for a regression suite.
"""

import argparse
from collections import Counter
from itertools import permutations
import json

import regina


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def compose(p, q):
    return [p[j] for j in q]


def orbits(*generators):
    seen = set()
    count = 0
    for i in range(len(generators[0])):
        if i in seen:
            continue
        count += 1
        stack = [i]
        seen.add(i)
        while stack:
            j = stack.pop()
            for p in generators:
                if p[j] not in seen:
                    seen.add(p[j])
                    stack.append(p[j])
    return count


def permutation(cycles, n):
    if any(not cycle for cycle in cycles):
        raise ValueError('Every input vertex must meet an edge')
    if sorted(i for cycle in cycles for i in cycle) != list(range(n)):
        raise ValueError('Each vertex class must partition the edge names 0,...,n-1')
    result = [0] * n
    for cycle in cycles:
        for i, j in zip(cycle, cycle[1:] + cycle[:1]):
            result[i] = j
    return result


def chart(tree):
    first, second = tree['first'], tree['second']
    n = sum(map(len, first))
    r, h = permutation(first, n), permutation(second, n)
    if not n or len(first) + len(second) != n + 1 or orbits(r, h) != 1:
        raise ValueError('The two vertex classes must describe a nonempty connected tree')

    def double(rotations):
        return permutation([[slot for edge in cycle for slot in (2*edge, 2*edge+1)]
                            for cycle in rotations], 2*n)

    return double(first), double([list(reversed(cycle)) for cycle in second])


def check(a, b, pairing):
    m = len(a[0])
    if len(b[0]) != m or sorted(pairing) != list(range(m)):
        raise ValueError('The two charts and the pairing must have equal size')
    back = inverse(pairing)

    def to_a(p):
        return compose(back, compose(p, pairing))

    vertices = 0
    planar = True
    for ra, rb in zip(a, b):
        rb = to_a(rb)
        components = orbits(ra, rb)
        vertices += components
        characteristic = orbits(ra) + orbits(rb) - m + orbits(compose(ra, rb))
        planar &= characteristic == 2*components
    bundle = [i ^ 1 for i in range(m)]
    edges = orbits(bundle, to_a(bundle))
    rank = edges - vertices + 1
    assert rank >= 0
    prediction = planar and rank == 0

    # Positive A/B sites first, then their negative copies. All facet
    # identifications preserve tetrahedral vertex colours in local frames.
    tri = regina.Triangulation3()
    cells = [tri.newTetrahedron() for _ in range(4*m)]
    for side, (r, h) in enumerate((a, b)):
        b_mates, u_mates = inverse(r), inverse(h)
        for i in range(m):
            offset = side*m
            other = m + pairing[i] if side == 0 else back[i]
            mates = (other, offset+i, offset+u_mates[i], offset+b_mates[i])
            for colour, j in enumerate(mates):
                cells[offset+i].join(colour, cells[2*m+j], regina.Perm4())
    actual = tri.isValid() and tri.isClosed() and tri.isSphere()
    if actual != prediction:
        raise AssertionError((pairing, planar, rank, actual, tri.isoSig()))
    return 'sphere' if prediction else 'positive_rank' if planar else 'nonplanar'


def run(data, exhaustive):
    a, b = chart(data['a']), chart(data['b'])
    candidates = permutations(range(len(a[0]))) if exhaustive else [data['pairing']]
    return Counter(check(a, b, p) for p in candidates)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', nargs='?')
    parser.add_argument('--all', action='store_true')
    args = parser.parse_args()
    if args.input:
        with open(args.input) as source:
            print(dict(run(json.load(source), args.all)))
    else:
        path = dict(first=[[0], [1, 2]], second=[[0, 1], [2]])
        star = dict(first=[[0, 1, 2]], second=[[0], [1], [2]])
        opposite = dict(first=star['second'], second=star['first'])
        for name, a, b in [('paths', path, path), ('path/star', path, star),
                           ('opposite stars', star, opposite)]:
            print(name, dict(run(dict(a=a, b=b), True)))


if __name__ == '__main__':
    main()
