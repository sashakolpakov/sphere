"""Construct minimum-index witnesses for the (2,3,p) triangle quotient.

The signed lift supplies an imprimitive transitive witness on 2p sheets.
"""

from math import isqrt

from verify_full_wreath_native_doubling import compose, cycles


def rotations(p):
    vertices, leaves = divmod(p, 3)
    black = [[] for _ in range(vertices-1)]
    white = [[] for _ in range(vertices)]
    for j in range(vertices):
        internal = ([j-1] if j else []) + ([j] if j+1 < vertices else [])
        white[j].extend(internal)
        for _ in range(3-len(internal)):
            white[j].append(len(black))
            black.append([])
    singleton = range(vertices-1, len(black))
    white.extend([[b] for b in singleton[:leaves]])
    x, y = list(range(p)), list(range(p))
    edge = 0
    for incident in white:
        ids = list(range(edge, edge+len(incident)))
        for i, b in zip(ids, incident):
            black[b].append(i)
        for a, b in zip(ids, ids[1:] + ids[:1]):
            y[a] = b
        edge += len(ids)
    for incident in black:
        if len(incident) == 2:
            a, b = incident
            x[a], x[b] = b, a
    assert edge == p
    return tuple(x), tuple(y)


def transitive(generators):
    seen = {0}
    queue = [0]
    for s in queue:
        for g in generators:
            if g[s] not in seen:
                seen.add(g[s])
                queue.append(g[s])
    return len(seen) == len(generators[0])


def check(p):
    x, y = rotations(p)
    assert all(len(c) in (1, 2) for c in cycles(x))
    assert all(len(c) in (1, 3) for c in cycles(y))
    assert [len(c) for c in cycles(compose(x, y))] == [p]
    fixed = [s for s in range(p) if x[s] == s]
    flip = set(fixed[:2])
    assert len(flip) == 2
    xx = tuple(2*x[s] + (b ^ (s in flip)) for s in range(p) for b in (0, 1))
    yy = tuple(2*y[s] + b for s in range(p) for b in (0, 1))
    assert transitive((xx, yy))
    assert all(len(c) in (1, 2) for c in cycles(xx))
    assert all(len(c) in (1, 3) for c in cycles(yy))
    assert [len(c) for c in cycles(compose(xx, yy))] == [p, p]


if __name__ == '__main__':
    primes = [p for p in range(7, 1000) if all(p % t for t in range(2, isqrt(p)+1))]
    for p in primes:
        check(p)
    print('Verified primitive and imprimitive witnesses for', len(primes), 'primes through', primes[-1])
