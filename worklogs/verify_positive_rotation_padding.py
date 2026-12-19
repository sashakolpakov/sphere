"""Construct common full cycles and check the two positive-presentation paddings."""

from itertools import combinations, permutations, product as cartesian_product
from math import pi, sin
from random import Random

from verify_three_phase_full_contour import cycles, inverse, product


def commutator(u, v):
    return product(inverse(u), inverse(v), u, v)


def face_names(p):
    names = [0] * len(p)
    for orbit in cycles(p):
        for i in orbit:
            names[i] = min(orbit)
    return names


def length(p):
    return len(p) - len(cycles(p))


def prefix(a, b):
    return length(a) + length(product(inverse(a), b)) == length(b)


def restrict(p, size):
    out = []
    for j in p[:size]:
        while j >= size:
            j = p[j]
        out.append(j)
    return tuple(out)


def positive_words(u, v):
    labels = face_names(u)
    return [[labels[i] for i in orbit] for orbit in cycles(v)]


def subdivide(u, v, j, dual):
    n = len(u)
    a, b = (v, u) if dual else (u, v)
    a2 = a + (n + 1, n)
    b2 = list(b) + [n, j]
    b2[b.index(j)] = n + 1
    b2 = tuple(b2)
    u2, v2 = (b2, a2) if dual else (a2, b2)
    old_faces = face_names(commutator(u, v))
    new_d = commutator(u2, v2)
    new_faces = face_names(new_d)
    assert restrict(new_d, n) == commutator(u, v)
    assert new_faces[:n] == old_faces
    assert new_faces[n:] == [old_faces[a[j]], old_faces[j]]
    assert restrict(u2, n) == u and restrict(v2, n) == v
    rows = positive_words(u2, v2)
    if dual:
        assert rows.pop() == [n, face_names(u)[j]]
    else:
        assert rows.pop() == [n]
        rows = [[x for x in word if x != n] for word in rows]
    assert rows == positive_words(u, v)
    return u2, v2


class Forest:
    def __init__(self, labels):
        self.parent = {i: i for i in labels}

    def root(self, i):
        while self.parent[i] != i:
            i = self.parent[i]
        return i

    def join(self, i, j):
        a, b = self.root(i), self.root(j)
        self.parent[a] = b
        return a != b


def tree(labels, chords):
    f = Forest(labels)
    return len(chords) == len(set(labels)) - 1 and all(
        f.join(labels[a], labels[b]) for a, b in chords
    )


def uncross(d, labels, selected):
    selected = list(selected)
    faces = face_names(d)
    pos = {}
    periods = {}
    for face in cycles(d):
        periods[min(face)] = len(face)
        pos.update((x, i) for i, x in enumerate(face))

    def chord_length(e):
        x, y = e
        return sin(pi * abs(pos[x] - pos[y]) / periods[faces[x]])

    def crossing(e, f):
        if faces[e[0]] != faces[f[0]] or not set(e).isdisjoint(f):
            return False
        i, j = sorted(pos[x] for x in e)
        return (i < pos[f[0]] < j) != (i < pos[f[1]] < j)

    assert all(tree(lab, selected) for lab in labels)
    while True:
        pair = next(
            ((e, f) for e, f in combinations(selected, 2) if crossing(e, f)), None
        )
        if pair is None:
            return selected
        e, f = pair
        rest = [g for g in selected if g not in pair]
        candidates = combinations(combinations(e + f, 2), 2)
        for h, k in candidates:
            if chord_length(h) + chord_length(k) >= chord_length(e) + chord_length(f) - 1e-10:
                continue
            if all(tree(lab, rest + [h, k]) for lab in labels):
                selected = rest + [h, k]
                break
        else:
            raise AssertionError("no shorter common tree")


def complete(u, v, selected):
    d = commutator(u, v)
    selected = uncross(d, (face_names(u), face_names(v)), selected)
    blocks = Forest(range(len(u)))
    for i, j in selected:
        assert blocks.join(i, j)
    q = list(range(len(u)))
    for face in cycles(d):
        parts = {}
        for i in face:
            parts.setdefault(blocks.root(i), []).append(i)
        for part in parts.values():
            for i, j in zip(part, part[1:] + part[:1]):
                q[i] = j
    l = product(u, q)
    f = product(inverse(v), u, v)
    p = inverse(l)
    assert prefix(q, d) and prefix(u, l) and prefix(f, l)
    assert len(cycles(p)) == len(cycles(product(p, u, v))) == 1
    return p


def transversal(u, v):
    u_cycles = cycles(u)
    v_name = face_names(v)
    if len(u_cycles) != len(set(v_name)):
        return None
    match = {}

    def augment(row, visited):
        for site in u_cycles[row]:
            column = v_name[site]
            if column in visited:
                continue
            visited.add(column)
            if column not in match or augment(match[column][0], visited):
                match[column] = (row, site)
                return True
        return False

    for row in range(len(u_cycles)):
        if not augment(row, set()):
            return None
    return tuple(site for row, site in sorted(match.values()))


def pad(u, v, marked):
    old_u, old_v = u, v
    chords = []
    faces = face_names(commutator(u, v))
    root = marked[0]

    def copy(j, witness, dual):
        nonlocal u, v
        n = len(u)
        u, v = subdivide(u, v, j, dual)
        chords.append((n, witness))
        return n + 1

    witnesses = []
    for dual in (False, True):
        a = v if dual else u
        names = face_names(commutator(u, v))
        found = {names[root]: root}
        while len(found) < len(set(faces)):
            for j in range(len(a)):
                source, dest = names[a[j]], names[j]
                if source in found and dest not in found:
                    found[dest] = copy(j, found[source], dual)
                    break
            else:
                raise AssertionError("disconnected directed face graph")
        witnesses.append(found)
    both = {}
    for face, j in witnesses[1].items():
        parent = face_names(commutator(u, v))[u[j]]
        both[face] = copy(j, witnesses[0][parent], False)
    chords.extend((j, both[faces[j]]) for j in marked[1:])
    p = complete(u, v, chords)
    assert len(u) == len(old_u) + 6 * len(set(faces)) - 4
    assert restrict(u, len(old_u)) == old_u and restrict(v, len(old_u)) == old_v
    return u, v, p


def small_example():
    u, v = (0, 3, 1, 2), (1, 2, 0, 3)
    f = product(inverse(v), u, v)
    assert not any(
        len(cycles(p)) == len(cycles(product(p, u, v))) == 1
        and prefix(u, inverse(p)) and prefix(f, inverse(p))
        for p in permutations(range(4))
    )
    pad(u, v, transversal(u, v))
    return u, v


def crossing_patterns():
    # All middle-component choices for the two crossing edges of a quadrilateral.
    for mid1, mid2 in cartesian_product(cartesian_product((0, 2), (1, 3)), repeat=2):
        labels = []
        for m in (mid1, mid2):
            lab = [0, 0, 0, 0]
            for value, i in enumerate(sorted(set(range(4)) - set(m)), 1):
                lab[i] = value
            labels.append(lab)
        uncross((1, 2, 3, 0), labels, [(0, 2), (1, 3)])


if __name__ == "__main__":
    crossing_patterns()
    base = small_example()
    pad((0,), (0,), (0,))
    rng = Random(8119)
    # Subdivision preserves the number of faces. Equal full rotations give
    # arbitrarily many singleton faces, including coincident insertion gaps.
    for n in range(2, 13):
        u = tuple(range(1, n)) + (0,)
        v = u
        pad(u, v, (0,))
    for u, v in (
        ((8, 1, 7, 4, 2, 3, 5, 6, 0), (0, 4, 6, 2, 7, 3, 8, 1, 5)),
        ((3, 5, 9, 8, 6, 4, 1, 7, 0, 2), (3, 4, 2, 6, 5, 9, 7, 0, 8, 1)),
        ((5, 6, 8, 7, 1, 11, 4, 0, 9, 10, 2, 3), (5, 11, 3, 9, 10, 2, 1, 6, 7, 0, 4, 8)),
    ):
        pad(u, v, transversal(u, v))
    for _ in range(15):
        u, v = base
        for step in range(6):
            u, v = subdivide(u, v, rng.randrange(len(u)), bool(step % 2))
        pad(u, v, transversal(u, v))
    print("Verified both subdivisions, all crossing types, common full cycles and marked recovery.")
