"""Build a nonplanar supporting ribbon from the hexagons of a native Heegaard diagram."""

from random import Random

from verify_stellar_slit_words import Example3, Perm4, Triangulation3
from verify_zero_cost_odd_return_welds import cycles


def raw_diagram(tri):
    polygons = {}
    attachments = {}
    for tet in tri.tetrahedra():
        i = tet.index()
        for v in range(4):
            a, b, c = [w for w in range(4) if w != v]
            polygon = [(a, c), (b, c), (b, a), (c, a), (c, b), (a, b)]
            polygons[i, v] = polygon
            for side, (w, f) in enumerate(polygon):
                wx, fx = polygon[(side + 1) % 6]
                if w == wx:
                    attachments[i, v, side] = ((i, w), (v, f), (v, fx))
                else:
                    q = tet.adjacentGluing(f)
                    other = tet.adjacentTetrahedron(f)
                    assert f == fx
                    attachments[i, v, side] = (
                        (other.index(), q[v]),
                        (q[w], q[f]),
                        (q[wx], q[f]),
                    )
    partners = {}
    signs = {(0, 0): 1}
    queue = [(0, 0)]
    for key in queue:
        for side in range(6):
            target, start, end = attachments[*key, side]
            poly = polygons[target]
            old = poly.index(start)
            if poly[(old + 1) % 6] == end:
                mate = old
                required = -signs[key]
            else:
                mate = (old - 1) % 6
                assert poly[mate] == end
                required = signs[key]
            partners[*key, side] = (*target, mate)
            if target not in signs:
                signs[target] = required
                queue.append(target)
            assert signs[target] == required
    assert len(signs) == 4 * tri.size()
    ids = {side: j for j, side in enumerate(partners)}
    face = [None] * len(ids)
    edges = [None] * len(ids)
    for key, j in ids.items():
        i, v, side = key
        face[j] = ids[i, v, (side + signs[i, v]) % 6]
        edges[j] = ids[partners[key]]
    rotate = [face[j] for j in edges]
    vertices = cycles(rotate)
    assert all(len(c) == 4 for c in vertices)
    ren = {
        dart: 4 * k + j for k, vs in enumerate(vertices) for j, dart in enumerate(vs)
    }
    out = [None] * len(ren)
    for a, b in enumerate(edges):
        out[ren[a]] = ren[b]
    return tuple(out)


def patched(edges):
    n = len(edges)
    x, y, z = n, n + 4, n + 8
    pairs = (
        (0, x + 2),
        (x, y + 2),
        (y, edges[0]),
        (x + 3, y + 3),
        (x + 1, z),
        (y + 1, z + 1),
        (z + 2, z + 3),
    )
    out = list(edges) + [None] * 12
    for a, b in pairs:
        out[a], out[b] = b, a
    return tuple(out)


def native(pair):
    tri = Triangulation3()
    for _ in range(2 * len(pair[0])):
        tri.newTetrahedron()
    for c, s in zip((0, 2), pair, strict=True):
        for i, j in enumerate(s):
            tri.tetrahedron(2 * i).join(c, tri.tetrahedron(2 * j + 1), Perm4())
            tri.tetrahedron(2 * i + 1).join(c + 1, tri.tetrahedron(2 * j), Perm4())
    return tri


def rotate(edges):
    return tuple(4 * (i // 4) + (i + 1) % 4 for i in range(len(edges)))


def self_crossing_components(rotation, edges):
    step = tuple(rotation[rotation[j]] for j in edges)
    loops = cycles(step)
    return {
        frozenset({*cy, *(edges[a] for a in cy)})
        for cy in loops
        if len({a // 4 for a in cy}) < len(cy)
    }


def map_key(rotation, edges, start):
    order = [start]
    numbers = {start: 0}
    rows = []
    for x in order:
        row = []
        for y in (rotation[x], edges[x]):
            if y not in numbers:
                numbers[y] = len(order)
                order.append(y)
            row.append(numbers[y])
        rows.append(tuple(row))
    assert len(rows) == len(rotation)
    return tuple(rows)


def unpatch(rotation, edges):
    face = {a: rotation[edges[a]] for a in rotation}
    odd = [cy for cy in cycles(tuple(face[i] for i in range(len(face)))) if len(cy) % 2]
    monogon, triangle = sorted(odd, key=len)
    assert len(monogon) == 1 and len(triangle) == 3

    def straight(a):
        return rotation[rotation[edges[a]]]

    ray = set()
    x = monogon[0]
    while x not in ray:
        ray.add(x)
        x = straight(x)
    auxiliary = ray | {edges[a] for a in ray}
    removed = {
        a
        for d in auxiliary
        for a in (
            d,
            rotation[d],
            rotation[rotation[d]],
            rotation[rotation[rotation[d]]],
        )
    }

    def leave(d):
        while d in removed:
            assert d not in auxiliary
            d = edges[rotation[rotation[d]]]
        return d

    (middle,) = set(triangle) - auxiliary
    source = leave(edges[middle])
    keep = set(rotation) - removed
    return {a: rotation[a] for a in keep}, {a: leave(edges[a]) for a in keep}, source


def stats(tri):
    h = tri.homology()
    return h.rank(), tuple(
        int(h.invariantFactor(i).stringValue())
        for i in range(h.countInvariantFactors())
    )


def run():
    for tri in (
        Example3.threeSphere(),
        Example3.bingsHouse(),
        Example3.lens(3, 1),
        Example3.lens(5, 1),
        Example3.s2xs1(),
    ):
        old = raw_diagram(tri)
        rot = rotate(old)
        rf = tuple(rot[j] for j in old)
        assert set(map(len, cycles(rf))) == {6} and not self_crossing_components(
            rot, old
        )
        new = patched(old)
        g = rotate(new)
        r = tuple(g[j] for j in new)
        assert len(new) == 24 * tri.size() + 12
        assert sorted(len(cy) for cy in cycles(r) if len(cy) % 2) == [1, 3]
        (aux,) = self_crossing_components(g, new)
        assert len(aux) == 8
        labels = list(range(len(new)))
        Random(2026 + len(new)).shuffle(labels)
        rot_dict = {labels[a]: labels[g[a]] for a in range(len(new))}
        edge_dict = {labels[a]: labels[new[a]] for a in range(len(new))}
        old_g, old_s, recovered_dart = unpatch(rot_dict, edge_dict)
        assert map_key(old_g, old_s, recovered_dart) == map_key(rot, old, 0)
        cut = native((r, g))
        assert cut.isValid() and cut.isClosed() and cut.isOrientable()
        rank, tors = stats(tri)
        doublerank, doubletors = stats(cut)
        assert (doublerank, doubletors) == (2 * rank, tuple(sorted(tors + tors)))
        cut.simplify()
        assert cut.isSphere() == tri.isSphere()
        print(
            f"source {tri.isoSig()}, supporting genus {tri.size() + 1}, {len(new)} stations, doubled H_1 rank {doublerank} and factors {doubletors}"
        )


if __name__ == "__main__":
    run()
