"""Compare the square reduction of the open path with the native positive rows."""

from itertools import permutations

from verify_perfect_matching_cubic_mother import after, compare, components, positive
from verify_two_cyclic_return_splittings import regina


def orbit_names(*rows):
    names = [0] * len(rows[0])
    parts = components(*rows)
    for name, part in enumerate(parts):
        for i in part:
            names[i] = name
    return len(parts), names


def identify(part, a, b):
    a, b = part[a], part[b]
    if a != b:
        for i in range(len(part)):
            if part[i] == b:
                part[i] = a
    return a != b


def check(pi):
    k = len(pi)
    n = 2 * k + 1
    e = n - 1
    a = [i ^ 1 for i in range(e)] + [e]
    v = list(range(n))
    t = v.copy()
    for i, j in enumerate(pi):
        t[2*i], t[2*j+1] = 2*j+1, 2*i
        end = 2*((i+1) % k)+1 if i else e
        v[2*i], v[end] = end, 2*i
    w = after(a, after(v, t))
    b = after(a, after(v, a))
    counts = [orbit_names(w, x) for x in (a, b)]
    faces, face = orbit_names(w)
    for x, (orbits, _) in zip((a, b), counts):
        if faces + len(components(x)) + len(components(after(x, w))) != n + 2*orbits:
            return False
    (na, left), (nb, right) = counts
    vertices = list(range(na+nb))
    chords = [0] * faces
    rank = 0
    for cycle in components(w):
        i = min(cycle)
        if not identify(vertices, left[i], na + right[i]):
            rank += 1
            chords[face[i]] = rank
    assert rank == faces + 1 - na - nb
    group = regina.GroupPresentation(rank)
    ports = list(range(faces))
    unshortened = 0
    for i, j in enumerate(t):
        if i > j:
            continue
        a0, b0, b1, a1 = face[i], face[a[j]], face[j], face[a[i]]
        assert left[i] == left[a[i]] and right[i] == right[a[j]]
        edges = [(a0, 1), (a1, -1)] if i == j else [(a0, 1), (b0, -1), (b1, 1), (a1, -1)]
        word = regina.GroupExpression()
        for edge, sign in edges:
            if chords[edge]:
                word.addTermLast(chords[edge]-1, sign)
        group.addRelation(word)
        if a0 == a1:
            identify(ports, b0, b1)
        elif b0 == b1:
            identify(ports, a0, a1)
        elif a0 == b0:
            identify(ports, a1, b1)
        elif a1 == b1:
            identify(ports, a0, b0)
        else:
            unshortened += 1
    native = positive(a, v, t)
    if native.abelianisation().rank() == 0:
        assert len(set(ports)) + 1 - na - nb <= unshortened
    compare(native, group)
    return True


if __name__ == '__main__':
    total = planar = 0
    for k in range(1, 9):
        for tail in permutations(range(1, k)):
            planar += check((0, *tail))
            total += 1
    print(f'Checked {planar} marginally planar square presentations among {total} path registrations.')
