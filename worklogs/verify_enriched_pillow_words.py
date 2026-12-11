"""Check the two independently stacked banks and all positions of transparent letters."""

from random import Random

from verify_pillow_slit_words import (
    IDENTITY,
    ORDERS,
    TRIANGLE,
    Example3,
    Perm4,
    Triangulation3,
    boundary_edges,
    from_key,
    key,
    original_flag,
    prepare,
    word,
)


def other_side(raw):
    tri = from_key(raw)
    first = tri.tetrahedron(0)
    p = first.adjacentGluing(3)
    return key(tri, first.adjacentTetrahedron(3).index(), tuple(p[a] for a in IDENTITY))


def stellar_on_bank(raw, insert):
    tri = from_key(raw)
    first = tri.tetrahedron(0)
    far = first.adjacentTetrahedron(3)
    to_far = first.adjacentGluing(3)
    # The opposite tetrahedron and its rim face survive either local Pachner move.
    assert tri.pachner(first if insert else first.vertex(3))
    far_face = to_far[3]
    back = far.adjacentGluing(far_face)
    return key(tri, far.adjacentTetrahedron(far_face).index(), tuple(back[to_far[a]] for a in IDENTITY))


def add_stacks(raw, near, far):
    block = key(*prepare(raw))
    for height in (near, far):
        for _ in range(height):
            block = stellar_on_bank(block, True)
        block = other_side(block)
    return from_key(block), 0, IDENTITY


def peel_stacks(raw):
    heights = []
    for _ in range(2):
        height = 0
        tri = from_key(raw)
        while tri.tetrahedron(0).vertex(3).degree() == 4:
            raw = stellar_on_bank(raw, False)
            height += 1
            tri = from_key(raw)
        assert tri.tetrahedron(0).vertex(3).degree() >= 5
        heights.append(height)
        raw = other_side(raw)
    return original_flag(raw), *heights


def transparent():
    tri = Triangulation3()
    near, far = tri.newTetrahedron(), tri.newTetrahedron()
    for j in IDENTITY:
        near.join(j, far, Perm4())
    return tri, 0, IDENTITY


def read(tri, root, frame):
    start_tet = tri.tetrahedron(root)
    rim = boundary_edges(start_tet, frame[:3])
    numbers = [start_tet.vertex(a).index() for a in frame[:3]]
    ports, neighbours = {}, {}
    for t in tri.tetrahedra():
        for f in IDENTITY:
            vertices = [a for a in IDENTITY if a != f]
            if boundary_edges(t, vertices) == rim:
                k = t.index(), f
                ports[k] = tuple(next(a for a in vertices if t.vertex(a).index() == j) for j in numbers) + (f,)
                neighbours[k] = t.adjacentTetrahedron(f).index(), t.adjacentFacet(f)
    for (t, f), mate in neighbours.items():
        if (t, f) < mate:
            tri.tetrahedron(t).unjoin(f)
    groups = {}
    for k in ports:
        groups.setdefault(tri.tetrahedron(k[0]).component().index(), []).append(k)
    next_entry = {}
    for left, right in groups.values():
        next_entry[left], next_entry[right] = neighbours[right], neighbours[left]
        l, r = ports[left], ports[right]
        tri.tetrahedron(left[0]).join(left[1], tri.tetrahedron(right[0]), Perm4(*(r[l.index(a)] for a in IDENTITY)))

    payload, charts = [], []
    start = k = root, frame[3]
    while True:
        t, bank = tri.tetrahedron(k[0]), ports[k]
        degrees = tuple(t.vertex(a).degree() for a in bank[:3])
        if degrees == (2, 2, 2):
            assert t.component().size() == 2
            payload.append(None)
            charts.append(None)
        else:
            chart = tuple(sorted(TRIANGLE, key=degrees.__getitem__))
            low, mid, high = (degrees[j] for j in chart)
            assert mid == low + 2 and high > mid
            letter = peel_stacks(key(tri, t.index(), tuple(bank[a] for a in chart) + (bank[3],)))
            assert low == 2 + 2 * (letter[1] + letter[2])
            payload.append(letter)
            charts.append(chart)
        k = next_entry[k]
        if k == start:
            break
    first = next((chart for chart in charts if chart is not None), TRIANGLE)
    normalized = [tuple(first.index(a) for a in chart) if chart is not None else TRIANGLE for chart in charts]
    return payload, normalized, tuple(first.index(j) for j in TRIANGLE)


def main():
    sources = [Example3.threeSphere(), Example3.bingsHouse(), Example3.simplicialSphere()]
    keys = [key(source, 0, IDENTITY) for source in sources]
    folded = next(raw for source, raw in zip(sources, keys, strict=True)
                  if len({source.tetrahedron(0).vertex(j).index() for j in TRIANGLE}) == 1)
    rng = Random(29)
    tests = [([None] * length, [TRIANGLE] * length, TRIANGLE) for length in (1, 2, 5)]
    for chart in ORDERS:
        for first in ORDERS:
            tests.append(([None, (folded, 2, 0), None, (folded, 1, 3), None],
                          [TRIANGLE, TRIANGLE, TRIANGLE, chart, TRIANGLE], first))
    for _ in range(30):
        payload = [None if rng.randrange(3) == 0 else (rng.choice(keys), rng.randrange(3), rng.randrange(3))
                   for _ in range(rng.randrange(1, 8))]
        charts = [rng.choice(ORDERS) if p is not None else TRIANGLE for p in payload]
        data = next((i for i, p in enumerate(payload) if p is not None), None)
        order = TRIANGLE if data is None else rng.choice(ORDERS)
        if data is not None:
            charts[data] = TRIANGLE
        tests.append((payload, charts, order))
    for payload, charts, order in tests:
        letters = [transparent() if p is None else add_stacks(*p) for p in payload]
        tri, i, frame = word(letters, charts, order)
        assert tri.size() == sum(2 if p is None else len(p[0]) // 4 + 4 + 3 * (p[1] + p[2]) for p in payload)
        assert tri.isValid() and tri.isClosed() and tri.isSphere()
        moving = tri.randomiseLabelling(False)
        recovered = read(tri, moving.simpImage(i), tuple(moving.facetPerm(i)[j] for j in frame))
        assert recovered == (payload, charts, order)
    print(f"{len(tests)} enriched words recognized and decoded, including transparent roots and folded letters.")


if __name__ == "__main__":
    main()
