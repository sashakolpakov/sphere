"""Recover marked closed cores after nested arbitrary-interior ball substitutions."""

from random import Random

from verify_pillow_slit_words import pillow
from verify_stellar_slit_words import IDENTITY, Example3, key
from verify_three_vertex_rainbow_substitution import banks, concat, erase, insert, rainbow_classes


def closed_regions(tri, root):
    candidates = []
    for sheets in rainbow_classes(tri).values():
        if len(sheets) < 2:
            continue
        cut = {face.index() for face in sheets}
        outside = {root}
        queue = [root]
        while queue:
            tet = tri.tetrahedron(queue.pop())
            for face in IDENTITY:
                neighbour = tet.adjacentTetrahedron(face).index()
                if tet.triangle(face).index() not in cut and neighbour not in outside:
                    outside.add(neighbour)
                    queue.append(neighbour)
        inside = frozenset(range(tri.size())) - outside
        assert inside
        candidates.append(inside)
    assert all(not a & b or a <= b or b <= a for a in candidates for b in candidates)
    return {a for a in candidates if not any(a < b for b in candidates)}


def slit(tri, face):
    bank = face.embedding(0)
    bank.simplex().unjoin(bank.face())
    assert tri.isBall() and tri.countVertices() > 3
    return tri


def nested_insert(rng):
    outer = Example3.simplicialSphere()
    inner = Example3.simplicialSphere()
    assert inner.pachner(inner.tetrahedron(0))
    slit(inner, rng.choice(list(inner.triangles())))
    insert(outer, rng.choice(list(outer.triangles())), inner, banks(inner))
    return slit(outer, rng.choice(list(outer.triangles())))


def main():
    rng = Random(21)
    instances = 18
    insertions = 0
    largest = 0
    for run in range(instances):
        if run % 3 == 2:
            core = Example3.bingsHouse()
            first = pillow(core, 0, 3)
            pillow(core, first, 2)
        else:
            core = Example3.simplicialSphere()
            if run % 3:
                assert core.pachner(core.tetrahedron(0))
        rims = rainbow_classes(core)
        assert all(len(sheets) == 1 for sheets in rims.values())
        root = rng.randrange(core.size())
        order = tuple(rng.sample(IDENTITY, 4))
        original = key(core, root, order)
        slots = [sheets[0].embedding(0) for sheets in rims.values()]
        slots = [(bank.simplex().index(), bank.face()) for bank in slots]
        rng.shuffle(slots)
        planted = set()
        for j, (i, face) in enumerate(slots[: 1 + run]):
            ball = nested_insert(rng)
            payload = concat([(ball, banks(ball))] * (1 + j % 2))
            planted.add(insert(core, core.tetrahedron(i).triangle(face), *payload))
        assert core.isSphere()
        relabel = core.randomiseLabelling(False)
        marked = core.tetrahedron(relabel.simpImage(root))
        frame = tuple(relabel.facetPerm(root)[a] for a in order)
        found = closed_regions(core, marked.index())
        assert found == {frozenset(relabel.simpImage(i) for i in g) for g in planted}
        largest = max(largest, core.size())
        erase(core, found)
        assert key(core, marked.index(), frame) == original
        insertions += len(found)
    print(f"Recovered {insertions} maximal balls and all {instances} flagged cores "
          f"after relabelling, up to {largest} tetrahedra.")


if __name__ == "__main__":
    main()
