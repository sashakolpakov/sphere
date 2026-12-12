"""Decode all three positive-orientation seam choices, including aligned apexes."""

from itertools import permutations, product
from random import Random

from regina import engine as R
from verify_pillow_slit_words import IDENTITY, key
from verify_three_cell_dunce_sphere_words import coords, prepare


ROOTS = tuple(p for p in permutations(IDENTITY) if p.index(2) < p.index(3))
SEAMS = {p.index(0): R.Perm4(*p) for p in permutations(IDENTITY)
         if p[0] == 1 and R.Perm4(*p).sign() == -1}
assert len(ROOTS) == 12 and set(SEAMS) == {1, 2, 3}


def encode(atoms, digits, root_order):
    tri = R.Triangulation3()
    banks = []
    for atom, old_size in atoms:
        front = tri.size() + old_size
        banks.append((front, front + 2))
        tri.insertTriangulation(atom)
    for (_, end), (front, _), digit in zip(banks, banks[1:] + banks[:1], digits, strict=True):
        tri.tetrahedron(end).join(0, tri.tetrahedron(front), SEAMS[digit])
    return tri, banks[0][0], root_order


def entry_axes(a):
    outside = {f: a.adjacentTetrahedron(f) for f in IDENTITY if a.adjacentTetrahedron(f) != a}
    assert len(outside) == 2
    previous = [f for f, neighbour in outside.items()
                if any(neighbour.adjacentTetrahedron(v) == neighbour for v in IDENTITY)]
    assert len(previous) == 1
    incoming = previous[0]
    inward = next(f for f in outside if f != incoming)
    return inward, incoming


def decode(tri, root, root_flag):
    entry = tri.tetrahedron(root)
    a0, a1 = entry_axes(entry)
    start_frame = (a0, a1, *(v for v in root_flag if v not in (a0, a1)))
    root_order = tuple(start_frame.index(v) for v in root_flag)
    letters, digits = [], []
    frame = start_frame
    while True:
        first = entry.adjacentGluing(frame[0])
        middle = entry.adjacentTetrahedron(frame[0])
        b = coords(first, (frame[1], frame[0], frame[2], frame[3]))
        last = middle.adjacentTetrahedron(b[0])
        second = middle.adjacentGluing(b[0])
        c = coords(second, (b[1], b[0], b[2], b[3]))
        following = last.adjacentTetrahedron(c[0])
        seam = last.adjacentGluing(c[0])
        a0, a1 = entry_axes(following)
        assert seam[c[0]] == a1
        tail = [v for v in IDENTITY if v not in (a0, a1)]
        next_frames = []
        for order in (tail, tail[::-1]):
            candidate = (a0, a1, *order)
            chart = tuple(candidate.index(seam[v]) for v in c)
            if R.Perm4(*chart).sign() == -1:
                next_frames.append((candidate, chart.index(0)))
        assert len(next_frames) == 1
        next_frame, digit = next_frames[0]
        digits.append(digit)

        near, far = middle.adjacentTetrahedron(b[2]), middle.adjacentTetrahedron(b[3])
        left, right = middle.adjacentGluing(b[2]), middle.adjacentGluing(b[3])
        old_frame = coords(left, (b[0], b[1], b[3], b[2]))
        far_frame = coords(right, b)
        middle.unjoin(b[2])
        middle.unjoin(b[3])
        old_pairing = R.Perm4(*(far_frame[old_frame.index(i)] for i in IDENTITY))
        near.join(old_frame[3], far, old_pairing)
        letters.append(key(tri, near.index(), old_frame))

        if following.index() == root:
            assert next_frame == start_frame
            return letters, tuple(digits), root_order
        entry, frame = following, next_frame


def main():
    rng = Random(3105)
    stock = {}
    for tri in (R.Example3.threeSphere(), R.Example3.bingsHouse(),
                R.Example3.sphere(), R.Example3.simplicialSphere()):
        for tet in tri.tetrahedra():
            for flag in permutations(IDENTITY):
                stock[key(tri, tet.index(), flag)] = tri.countVertices()
    atoms = {letter: prepare(letter) for letter in stock}
    for letter, (atom, _) in atoms.items():
        assert atom.countVertices() == stock[letter] + 2 and atom.countBoundaryTriangles() == 2
    fixture = next(iter(stock))
    total, aligned, keys_checked = 0, 0, 0
    for length in range(1, 5):
        rooted = set()
        for digits in product((1, 2, 3), repeat=length):
            letters = [fixture] * length if length < 4 else rng.choices(list(stock), k=length)
            for order in ROOTS:
                tri, root, frame = encode([atoms[x] for x in letters], digits, order)
                assert tri.isValid() and tri.isClosed() and tri.isSphere()
                assert tri.size() == sum(len(x) // 4 + 3 for x in letters)
                assert tri.countVertices() == 1 + sum(stock[x] - 1 for x in letters) + digits.count(1)
                if length < 4:
                    rooted.add(key(tri, root, frame))
                iso = tri.randomiseLabelling(False)
                actual = decode(tri, iso.simpImage(root), coords(iso.facetPerm(root), frame))
                assert actual == (letters, digits, order)
                total += 1
                aligned += 1 in digits
        if length < 4:
            assert len(rooted) == 12 * 3**length
            keys_checked += len(rooted)
    for letter, atom in atoms.items():
        for digit in SEAMS:
            tri, root, frame = encode([atom], [digit], rng.choice(ROOTS))
            assert tri.isSphere() and tri.countVertices() == stock[letter] + (digit == 1)
            assert decode(tri, root, frame) == ([letter], (digit,), frame)
            total += 1
            aligned += digit == 1
    print(f"{len(stock)} donor flags, {total} decoded words, {aligned} with aligned apexes, "
          f"{keys_checked} distinct rooted fixed-letter outputs at lengths one through three.")


if __name__ == "__main__":
    main()
