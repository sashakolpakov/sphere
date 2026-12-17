"""Compare all ordinary face gluings on small looped cycles to the transfer count."""

from collections import Counter
from itertools import permutations, product
from math import comb

from regina import engine as regina


def options(source, target, first):
    result = [regina.Perm4(*images) for images in permutations(range(4))
              if images[source] == target and regina.Perm4(*images).sign() == -1]
    return [first] + [p for p in result if p != first]


LOOPS = options(2, 3, regina.Perm4(2, 3))
BRIDGES = options(1, 0, regina.Perm4(0, 1))


def ordinary_ring(loop_states, bridges):
    tri = regina.Triangulation3()
    tetra = tri.newTetrahedra(len(loop_states))
    for i, (state, bridge) in enumerate(zip(loop_states, bridges)):
        tetra[i].join(2, tetra[i], LOOPS[state])
        tetra[i].join(1, tetra[(i+1) % len(tetra)], BRIDGES[bridge])
    return tri


def predicted(n):
    return sum(n * comb(n-k, k) * 2**k * 3**(n-2*k) // (n-k) for k in range(n//2+1))


def check(n):
    count = 0
    types = set()
    by_twists = Counter()
    for states in product(range(3), repeat=n):
        twists = sum(s != 0 for s in states)
        consecutive = any(states[i-1] and states[i] for i in range(n))
        expected = 0 if consecutive else 3**(n-2*twists)
        winners = 0
        for phases in product(range(3), repeat=n):
            tri = ordinary_ring(states, phases)
            if tri.isValid() and not tri.isIdeal() and tri.isSphere():
                winners += 1
                types.add(tri.isoSig())
        assert winners == expected, (states, winners, expected)
        by_twists[twists] += winners
        count += winners
    assert count == predicted(n)
    print(n, count, len(types), dict(by_twists), flush=True)


if __name__ == '__main__':
    for size in (3, 4, 5):
        check(size)
