"""Cut the private polar handlebodies along their two-face meridian spheres."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import permutations

import regina as R
from verify_private_polar_loop_matchings import (
    angular_faces,
    disk_faces,
    edge_at,
    seed,
    stamp,
    vertex,
)


def cap_pair(tri, face_ids):
    """Open two folded triangles, then cone their two spherical banks separately."""
    flags = []
    for i in face_ids:
        emb = tri.triangle(i).embedding(0)
        tet, p = emb.simplex(), emb.vertices()
        other = tet.adjacentTetrahedron(p[3])
        gluing = tet.adjacentGluing(p[3])
        flags.extend([(tet.index(), tuple(p[k] for k in range(4))),
                      (other.index(), tuple(gluing[p[k]] for k in range(4)))])
    assert len(flags) == 4
    for i, corners in flags[::2]:
        tri.tetrahedron(i).unjoin(corners[3])

    pairings = defaultdict(list)
    for bank, (i, corners) in enumerate(flags):
        tet = tri.tetrahedron(i)
        for k in range(3):
            a, b = [j for j in range(3) if j != k]
            local = R.Edge3.edgeNumber[corners[a]][corners[b]]
            if tet.edgeMapping(local)[0] != corners[a]:
                a, b = b, a
            pairings[tet.edge(local).index()].append((bank, k, a, b))

    assert len(pairings) == 6 and all(len(pair) == 2 for pair in pairings.values())
    caps = tri.newTetrahedra(4)
    for tet, (i, corners) in zip(caps, flags, strict=True):
        tet.join(3, tri.tetrahedron(i), R.Perm4(*corners))
    for (first, k, a, b), (second, h, c, d) in pairings.values():
        image = {3: 3, k: h, a: c, b: d}
        caps[first].join(k, caps[second], R.Perm4(*(image[j] for j in range(4))))
    assert len({tet.vertex(3).index() for tet in caps}) == 2


def check_box(tri, cells, source, target, count):
    """Trace actual external facet germs, including when two ports use one rim gap."""
    roles = {((source - 1) % count, 2): "source", (source + 1, 3): "source",
             (target - 1, 2): "target", (target, 3): "target"}
    unused = set(cells)
    components = []
    while unused:
        reached = {next(iter(unused))}
        todo = list(reached)
        ports = Counter()
        while todo:
            tet = tri.tetrahedron(todo.pop())
            for f in range(4):
                other = tet.adjacentTetrahedron(f)
                if other.index() in cells:
                    if other.index() not in reached:
                        reached.add(other.index())
                        todo.append(other.index())
                else:
                    gap = int(other.description().removeprefix("rim "))
                    ports[gap, tet.adjacentGluing(f)[f]] += 1
        assert sorted(ports.values()) == [2, 2]
        assert {roles[port] for port in ports} == {"source", "target"}
        components.append(len(reached))
        unused -= reached
    assert len(components) == 2 and sum(components) == 15


def verify(order, choices=None):
    n = len(order)
    assert n >= 1 and sorted(order) == list(range(n))
    if choices is None:
        choices = [0] * n
    assert len(choices) == n and all(side in (0, 1) for side in choices)
    tri, u, loops, sites = seed(n)
    cells = [{emb.simplex().index() for emb in edge_at(tri, loops[i]).embeddings()}
             for i in range(n)]
    receipts = []
    for i, target in enumerate(order):
        first = tri.size()
        receipts.append(stamp(tri, disk_faces(tri, loops[i], u, sites[2 * n + target])))
        cells[i].update(range(first, tri.size()))

    chosen = []
    for i in range(n):
        source = vertex(tri, sites[2 * i])
        receipt = vertex(tri, receipts[i])
        loop = edge_at(tri, loops[i])
        (left,), (right,) = [angular_faces(loop, v) for v in (source, receipt)]
        first = tri.size()
        assert tri.zeroTwoMove(*left, *right)
        cells[i].update((first, first + 1))
        tet = tri.tetrahedron(first + choices[i])
        a, b = [j for j in range(4) if tet.vertex(j).index() not in (source, receipt)]
        chosen.append((tet.index(), a, b))

    for i, ref in enumerate(chosen):
        axis = edge_at(tri, ref)
        faces = []
        for v in (vertex(tri, sites[2 * i]), vertex(tri, receipts[i])):
            (panel,) = [f for f in tri.triangles() if any(f.edge(k) == axis for k in range(3))
                        and any(f.vertex(k).index() == v for k in range(3))]
            assert len({panel.edge(k).index() for k in range(3)}) == 2
            faces.append(panel.index())
        first = tri.size()
        cap_pair(tri, faces)
        cells[i].update(range(first, tri.size()))
        assert tri.isValid() and tri.isConnected() and tri.isOrientable()
        assert tri.homology().isFree(n - i - 1)

    assert tri.size() == 19 * n + 4 and tri.isSphere()
    for i, gift in enumerate(order):
        check_box(tri, cells[i], 2 * i, 2 * n + gift, 3 * n + 2)
    return tri.size()


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("order", nargs="*", type=int, help="optional zero-based permutation")
    parser.add_argument("--mask", type=int, default=0, help="bits selecting the loop daughters")
    args = parser.parse_args()
    orders = [args.order] if args.order else [(0,), *permutations(range(3)), (1, 3, 0, 2)]
    for p in orders:
        sides = [(args.mask >> i) & 1 for i in range(len(p))]
        print(f"{tuple(p)}, shores {sides}, S3 with {verify(p, sides)} tetrahedra")
