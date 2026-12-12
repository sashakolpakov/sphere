"""Count sphere-producing permutations and check their topology in native face tables."""

from collections import Counter
from itertools import permutations
from math import factorial, prod


def partitions(n, maximum=None):
    if n == 0:
        yield ()
        return
    limit = min(n, maximum) if maximum else n
    for d in range(1, limit + 1):
        for rest in partitions(n - d, d):
            yield (d, *rest)


def incidence_data(degrees, perm):
    """Return the graph components' cycle ranks, excess mouths, and cyclic orders."""
    owners = [i for i, degree in enumerate(degrees) for _ in range(degree)]
    seen = set()
    neighbours = [[] for _ in degrees]
    cycles = []
    for start in range(len(perm)):
        if start in seen:
            continue
        cycle_vertex = len(neighbours)
        neighbours.append([])
        cycle = []
        i = start
        while i not in seen:
            seen.add(i)
            cycle.append(i)
            owner = owners[i]
            neighbours[owner].append((cycle_vertex, i))
            neighbours[cycle_vertex].append((owner, i))
            i = perm[i]
        cycles.append(cycle)
    seen.clear()
    ranks = []
    excess = set(range(len(perm)))
    for start in range(len(neighbours)):
        if start in seen:
            continue
        component = [start]
        seen.add(start)
        for v in component:
            for u, mouth in neighbours[v]:
                if u not in seen:
                    component.append(u)
                    seen.add(u)
                    excess.remove(mouth)
        edges = sum(len(neighbours[v]) for v in component) // 2
        ranks.append(edges - len(component) + 1)
    return sorted(ranks), excess, cycles


def remove_handles(perm, excess, cycles):
    sphere = list(range(len(perm)))
    runs = {}
    for cycle in cycles:
        retained = [i for i in cycle if i not in excess]
        assert retained
        for h, i in enumerate(retained):
            following = retained[(h + 1) % len(retained)]
            sphere[i] = following
            run = []
            u = perm[i]
            while u != following:
                run.append(u)
                u = perm[u]
            runs[i] = run
    return sphere, runs


def check_surgery(degrees, perm, ranks, excess, cycles):
    """Cut all handles, encode one permutation of the removed mouths, and restore."""
    if len(ranks) != 1:
        return
    sphere, runs = remove_handles(perm, excess, cycles)
    r = len(excess)
    assert r == ranks[0] and incidence_data(degrees, sphere)[0] == [0]
    assert sum(x != y for x, y in zip(perm, sphere)) <= 2 * r
    order = [i for y in sorted(runs) for i in runs[y]]
    assert len(order) == r and set(order) == excess
    restored = list(sphere)
    offset = 0
    for y in sorted(runs):
        length = len(runs[y])
        chain = [y, *order[offset:offset + length], sphere[y]]
        for start, end in zip(chain, chain[1:]):
            restored[start] = end
        offset += length
    assert tuple(restored) == perm


def verify_count():
    profiles = trials = 0
    for b in range(1, 8):
        for degrees in partitions(b):
            count = 0
            for perm in permutations(range(b)):
                ranks, excess, cycles = incidence_data(degrees, perm)
                count += ranks == [0]
                check_surgery(degrees, perm, ranks, excess, cycles)
            c = b - len(degrees) + 1
            assert count * factorial(c) == factorial(b - 1) * prod(degrees)
            profiles += 1
            trials += factorial(b)
    return profiles, trials


def native_checks():
    from regina import engine as R
    from verify_cyclic_two_triangle_ball_gluings import atom

    ball, _ = atom(True)

    def sew(template, sockets, perm, alternate):
        tri = R.Triangulation3(template)
        faces = []
        for i, j in enumerate(perm):
            source, f, apex = sockets[i][1]
            dest, g, other_apex = sockets[j][0]
            aligned = alternate and i % 2 == 0
            gluing = next(p for p in R.Perm4.S4 if p.sign() == -1 and p[f] == g
                          and (p[apex] == other_apex) == aligned)
            tri.tetrahedron(source).join(f, tri.tetrahedron(dest), gluing)
            faces.append((source, f))
        return tri, faces

    def restore_table(sphere, records):
        """Each record lists the oriented anchor and its satellites, with the old maps."""
        restored = R.Triangulation3(sphere)
        joins = []
        for run in records:
            sources = [sphere.tetrahedron(t) for (t, _), _ in run]
            targets = [s.adjacentTetrahedron(f).index()
                       for s, ((_, f), _) in zip(sources, run)]
            for ((t, f), old_map), dest in zip(run, targets[1:] + targets[:1]):
                restored.tetrahedron(t).unjoin(f)
                joins.append((t, f, dest, old_map))
        for t, f, dest, old_map in joins:
            restored.tetrahedron(t).join(f, restored.tetrahedron(dest), old_map)
        return restored

    cases = Counter()
    for degrees in ((1,), (2,), (3,), (1, 1), (2, 1), (2, 2), (3, 1),
                    (1, 1, 1), (2, 1, 1), (2, 2, 1)):
        template = R.Triangulation3()
        sockets = []
        for degree in degrees:
            piece = R.Triangulation3(ball)
            for _ in range(degree - 1):
                piece.connectedSumWith(ball)
            piece.orient()
            offset = template.size()
            for boundary in piece.boundaryComponents():
                banks = []
                for face in boundary.triangles():
                    emb = face.embedding(0)
                    tet, f = emb.simplex(), emb.face()
                    vertices = {i: tet.vertex(i).index() for i in range(4) if i != f}
                    apex = next(i for i, v in vertices.items()
                                if list(vertices.values()).count(v) == 1)
                    banks.append((offset + tet.index(), f, apex))
                assert len(banks) == 2
                sockets.append(banks)
            template.insertTriangulation(piece)
        assert len(sockets) == sum(degrees)
        for perm in permutations(range(len(sockets))):
            expected, excess, cycles = incidence_data(degrees, perm)
            for alternate in (False, True):
                tri, faces = sew(template, sockets, perm, alternate)
                assert tri.size() == template.size() and tri.isValid() and tri.isClosed()
                assert tri.isOrientable()
                pieces = tri.triangulateComponents()
                groups = [p.homology() for p in pieces]
                assert all(g.isFree(g.rank()) for g in groups)
                assert sorted(g.rank() for g in groups) == expected
                assert all(p.isSphere() == (g.rank() == 0)
                           for p, g in zip(pieces, groups))
                cases["tables"] += 1
                cases["connected spheres"] += expected == [0]
                if len(expected) == 1 and expected[0] > 0:
                    sphere_perm, runs = remove_handles(perm, excess, cycles)
                    sphere, _ = sew(template, sockets, sphere_perm, alternate)
                    assert sphere.isSphere() and sphere.size() == tri.size()
                    records = []
                    for anchor, satellites in runs.items():
                        if satellites:
                            run = []
                            for i in [anchor, *satellites]:
                                t, f = faces[i]
                                run.append(((t, f), tri.tetrahedron(t).adjacentGluing(f)))
                            records.append(run)
                    assert restore_table(sphere, records) == tri
                    cases["whole positive-rank tables reconstructed"] += 1
    return cases


if __name__ == "__main__":
    profiles, trials = verify_count()
    print(f"{trials} permutations over {profiles} mouth profiles through seven mouths.")
    for case, n in native_checks().items():
        print(f"{case}: {n}")
