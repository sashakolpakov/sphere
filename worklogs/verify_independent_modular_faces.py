"""Recover independently hidden face labels.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_independent_modular_faces.py
"""
from random import Random
from verify_two_planar_modular_actions import get_rows, inverse, multiply, orbits, regina


def labels(parts, n):
    result = [None] * n
    for i, part in enumerate(parts):
        for dart in part:
            result[dart] = i
    return result


def recover(up, um, a, b, exterior, three_inside):
    pairing = dict(exterior)
    reverse = {j: i for i, j in pairing.items()}

    def install(i, j):
        while i not in pairing:
            assert j not in reverse
            pairing[i] = j
            reverse[j] = i
            i, j = up[i], um[j]
        assert pairing[i] == j

    for i, shift in three_inside:
        j = b[pairing[i]]
        for _ in range(shift):
            j = um[j]
        install(a[i], j)

    while True:
        old = len(pairing)
        for i, j in list(pairing.items()):
            if a[i] in pairing:
                other = b[pairing[a[i]]]
                if other in reverse:
                    install(a[reverse[other]], b[j])
            if b[j] in reverse:
                other = a[reverse[b[j]]]
                if other in pairing:
                    install(a[i], b[pairing[other]])
        if len(pairing) == old:
            return pairing


def check(tri, rng):
    x, a, h = get_rows(tri)
    n = len(x)
    b = multiply(h, a)
    u = multiply(inverse(x), a)
    faces = orbits(range(n), u)
    f = labels(faces, n)
    pcomp = labels(orbits(range(n), u, a), n)
    mcomp = labels(orbits(range(n), u, b), n)
    parents = {}

    def root(v):
        parents.setdefault(v, v)
        while parents[v] != v:
            v = parents[v]
        return v

    candidates = []
    for i, face in enumerate(faces):
        pos = face[0]
        v, w = root((0, pcomp[pos])), root((1, mcomp[pos]))
        if v != w:
            parents[w] = v
        else:
            candidates.append(i)
    assert len(candidates) == 1 + n//6
    perm = list(range(n))
    rng.shuffle(perm)
    pinv = inverse(perm)
    um = [perm[u[i]] for i in pinv]
    bm = [perm[b[i]] for i in pinv]
    squares = orbits(range(n), a, b)
    trials = largest = odd_marks = 0
    for _ in range(50):
        rng.shuffle(candidates)
        chosen = set()
        for i in candidates:
            if all(f[neighbour[j]] not in chosen for j in faces[i] for neighbour in (a, b)):
                chosen.add(i)
        if not chosen:
            continue
        hidden = {j for i in chosen for j in faces[i]}
        exterior = {j: perm[j] for j in range(n) if j not in hidden}
        special = []
        for sq in squares:
            outside = [j for j in sq if j not in hidden]
            if len(outside) == 1:
                i, = outside
                current = b[i]
                shift = 0
                while current != a[i]:
                    current = u[current]
                    shift += 1
                    assert shift < len(faces[f[current]])
                special.append((i, shift))
        known = recover(u, um, a, bm, exterior, special)
        assert all(j == perm[i] for i, j in known.items())
        assert len(known) == n
        trials += 1
        odd_marks += len(special)
        largest = max(largest, len(hidden))
    return trials, largest, odd_marks


if __name__ == "__main__":
    rng = Random(19073)
    for tri in (regina.Example3.threeSphere(), regina.Example3.lens(5, 2)):
        print(tri.isoSig(), check(tri, rng))
