"""Read sphere words of arbitrary clean embedded-face donors and a single snapped cell."""

from itertools import permutations, product
from random import Random

from regina import engine as R
from verify_pillow_slit_words import IDENTITY, from_key, key

FOLD = R.Perm4(0, 1, 3, 2)
OUT = (1, 2, 3, 0)
IN = (2, 3, 0, 1)


def transfer(source, target):
    return R.Perm4(*(target[source.index(i)] for i in range(4)))


def clean(tet, f):
    tri = tet.triangulation()
    face = tet.triangle(f)
    if len({face.vertex(i).index() for i in range(3)}) != 3:
        return False
    rim = {face.edge(i).index() for i in range(3)}
    return not any(other != face and all(other.edge(i).index() in rim for i in range(3))
                   for other in tri.triangles())


def encode(raws):
    tri = R.Triangulation3()
    anchor = tri.newTetrahedron()
    anchor.join(2, anchor, FOLD)
    last, frame = anchor, OUT
    for raw in raws:
        t = from_key(raw)
        near = t.tetrahedron(0)
        assert clean(near, 3)
        base = tri.size()
        other, phi = near.adjacentTetrahedron(3).index(), near.adjacentGluing(3)
        near.unjoin(3)
        assert t.isBall() and t.countBoundaryTriangles() == 2
        tri.insertTriangulation(t)
        last.join(frame[-1], tri.tetrahedron(base), transfer(frame, IDENTITY))
        last, frame = tri.tetrahedron(base+other), tuple(phi[i] for i in range(4))
    last.join(frame[-1], anchor, transfer(frame, IN))
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    assert tri.size() == 1 + sum(len(raw)//4 for raw in raws)
    return tri


def decode(tri, root, root_frame):
    anchor = tri.tetrahedron(root)
    entry_frame = tuple(root_frame[v] for v in OUT)
    marked = anchor.triangle(entry_frame[3])
    assert marked.triangleType() == R.TriangleType.DunceHat
    e = marked.edge(0)
    seams = {}
    for face in tri.triangles():
        if not all(face.edge(i) == e for i in range(3)):
            continue
        assert face.triangleType() == R.TriangleType.DunceHat
        for side in face.embeddings():
            old = side.simplex()
            f = side.face()
            seams[old.index(), f] = old.adjacentTetrahedron(f).index(), old.adjacentGluing(f)
    for (i, f), (j, phi) in seams.items():
        if (i, f) < (j, phi[f]):
            tri.tetrahedron(i).unjoin(f)
    # Freeze the partners before any donor is closed. The actual face labels can change.
    banks = {}
    for i, f in seams:
        banks.setdefault(tri.tetrahedron(i).component().index(), []).append((i, f))
    other = {}
    for ends in banks.values():
        a, b = ends
        other[a], other[b] = b, a
    assert (root, root_frame[1]) == other[root, entry_frame[3]]
    i = root
    result = []
    while True:
        j, phi = seams[i, entry_frame[3]]
        frame = tuple(phi[v] for v in entry_frame)
        if j == root:
            assert frame == tuple(root_frame[v] for v in IN)
            break
        exit_i, exit_f = other[j, frame[3]]
        near, far = tri.tetrahedron(j), tri.tetrahedron(exit_i)
        names = {far.vertex(v).index(): v for v in range(4) if v != exit_f}
        assert len(names) == 3
        out = tuple(names[near.vertex(v).index()] for v in frame[:3]) + (exit_f,)
        near.join(frame[3], far, transfer(frame, out))
        result.append(key(tri, j, frame))
        i, entry_frame = exit_i, out
    assert len(result) == len(banks)-1
    return tuple(result)


def main():
    seeds = [R.Example3.sphere(), R.Example3.simplicialSphere()]
    subdivided = R.Triangulation3(seeds[-1])
    assert subdivided.pachner(subdivided.tetrahedron(0))
    seeds.append(subdivided)
    # Generalized donors reached by native 2->3 moves, including parallel edges.
    for old in list(seeds):
        for face in range(old.countTriangles()):
            tri = R.Triangulation3(old)
            if tri.pachner(tri.triangle(face)):
                seeds.append(tri)
                break
    stock = sorted({key(tri, tet.index(), frame) for tri in seeds for tet in tri.tetrahedra()
                    for frame in permutations(IDENTITY) if clean(tet, frame[-1])})
    assert len({len(raw)//4 for raw in stock}) >= 4
    rng = Random(909)
    fixtures = {(), *((raw,) for raw in stock)}
    by_size = {len(raw)//4: raw for raw in stock}
    reps = tuple(by_size.values())
    fixtures.update(product(reps, repeat=2))
    fixtures.update((raw, raw, raw) for raw in reps)
    fixtures.update(tuple(rng.choice(stock) for _ in range(rng.randrange(2, 9))) for _ in range(96))
    rooted = set()
    for word in sorted(fixtures):
        tri = encode(word)
        label = tri.randomiseLabelling(False)
        i, frame = label.simpImage(0), tuple(label.facetPerm(0)[j] for j in range(4))
        signature = key(tri, i, frame)
        assert signature not in rooted
        rooted.add(signature)
        assert decode(tri, i, frame) == word
    print(f'{len(stock)} eligible flags, sizes {sorted(by_size)}, {len(fixtures)} distinct '
          'flagged word tables, including the empty word and repeated letters')


if __name__ == '__main__':
    main()
