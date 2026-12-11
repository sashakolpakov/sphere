"""Check marked 2–3 and all 0–2 moves on every one-vertex orientable closed type."""

from argparse import ArgumentParser
from collections import Counter
from itertools import combinations_with_replacement

from regina import engine as R


def side_port(face, side):
    emb = face.front()
    p = emb.vertices()
    return emb.simplex(), p[3], p[side]


def side_name(port):
    tet, facet, third = port
    return tet.triangle(facet).index(), tet.triangleMapping(facet).inverse()[third]


def opposite(edge):
    emb = edge.front()
    p = emb.vertices()
    return emb.simplex().edge(R.Edge3.edgeNumber[p[2]][p[3]])


def peel_lune(table, centre):
    """Read only the old banks across the marked pair. Then flatten and read sides."""
    cells = {emb.simplex().index() for emb in centre.embeddings()}
    assert len(cells) == 2
    banks = []
    for emb in centre.embeddings():
        tet, p = emb.simplex(), emb.vertices()
        for i in (0, 1):
            f = p[i]
            other, gluing = tet.adjacentTetrahedron(f), tet.adjacentGluing(f)
            if other.index() not in cells:
                banks.append((other, gluing[f], gluing[p[1-i]]))
    assert table.move20(centre)
    names = [side_name(bank) for bank in banks]
    if len(banks) == 4:
        counts = Counter(names)
        assert len(counts) == 2 and set(counts.values()) == {2}
        assert len({f for f, _ in counts}) == 2
        return tuple(sorted(counts))
    assert len(banks) == 2 and names[0][0] == names[1][0]
    return tuple(sorted(names))


def forward_moves(source, maximum, charts):
    n = source.size()
    for face in source.triangles():
        a, b = face.embeddings()
        distinct = a.simplex() != b.simplex()
        assert source.hasPachner(face) == distinct
        if not distinct or n + 1 > maximum:
            continue
        out = R.Triangulation3(source)
        assert out.pachner(out.triangle(face.index()))
        assert out.size() == n + 1 and out.countVertices() == 1 and out.isValid()
        yield out.isoSig(), 3, False

    if n + 2 > maximum:
        return
    total = 0
    for carrier in source.edges():
        sites = [(f.index(), i) for f in source.triangles() for i in range(3) if f.edge(i) == carrier]
        assert len(sites) == carrier.degree()
        for first, second in combinations_with_replacement(sites, 2):
            out = R.Triangulation3(source)
            args = [(out.triangle(f), i) for f, i in (first, second)]
            gold = [side_port(f, i) for f, i in args]
            assert out.move02(*args[0], *args[1])
            assert out.size() == n + 2 and out.countVertices() == 1 and out.isValid()
            cells = {n, n + 1}
            tet = out.tetrahedron(n)
            centres = {tet.edge(j).index() for j in range(6) if tet.edge(j).degree() == 2 and
                       {emb.simplex().index() for emb in tet.edge(j).embeddings()} == cells}
            assert len(centres) == 1
            centre = out.edge(centres.pop())
            assert out.has20(centre)
            if first[0] == second[0]:
                mutual = sum(tet.adjacentTetrahedron(f).index() == n + 1 for f in range(4))
                assert mutual in (2, 3)
                self_faces = sum(out.tetrahedron(i).adjacentTetrahedron(f).index() == i
                                 for i in cells for f in range(4))
                assert (mutual, self_faces) in ((2, 2), (3, 0))
                charts[mutual, first == second] += 1
            leaves = [e for e in out.edges() if e.degree() == 1 and
                      e.front().simplex().index() in cells and opposite(e) == centre]
            assert len(leaves) == (first == second)
            if first[0] == second[0]:
                # Reflect the two-bank attachment through the original
                # parameter triangle, leaving every old tetrahedron fixed.
                alternative = R.Triangulation3(out)
                banks = list(source.triangle(first[0]).embeddings())
                h, k = [alternative.tetrahedron(emb.simplex().index()) for emb in banks]
                f, g = [emb.face() for emb in banks]
                old_map = source.tetrahedron(h.index()).adjacentGluing(f)
                left, right = h.adjacentTetrahedron(f), k.adjacentTetrahedron(g)
                left_map, right_map = h.adjacentGluing(f), k.adjacentGluing(g)
                h.unjoin(f)
                k.unjoin(g)
                h.join(f, right, right_map * old_map)
                k.join(g, left, left_map * old_map.inverse())
                same_chart = any(
                    all(iso.simpImage(k) == k and iso.facetPerm(k) == R.Perm4() for k in range(n))
                    for iso in out.findAllIsomorphisms(alternative))
                assert same_chart == (first == second)
                if not same_chart:
                    yield alternative.isoSig(), 2, True
                local = next(j for j in range(6) if tet.edge(j) == centre)
                alternative_sites = peel_lune(alternative, alternative.tetrahedron(n).edge(local))
                assert alternative == source
                assert alternative_sites == tuple(sorted((first, second)))
            signature = out.isoSig()
            yield signature, 2, False
            if leaves:
                yield signature, 1, False
            observed = peel_lune(out, centre)
            assert observed == tuple(sorted(side_name(p) for p in gold))
            assert out == source
            total += 1 + bool(leaves)
    assert total == sum(e.degree() * (e.degree() + 3) // 2 for e in source.edges())


def reverse_moves(target):
    n = target.size()
    for edge in target.edges():
        d = edge.degree()
        if d > 3:
            continue
        host = R.Triangulation3(target)
        pivot = host.edge(edge.index())
        if d == 3:
            if not host.hasPachner(pivot):
                continue
            assert host.pachner(pivot) and host.size() == n - 1
        else:
            if n <= 2:
                continue
            centre = opposite(pivot) if d == 1 else pivot
            if centre.degree() != 2 or not host.has20(centre):
                continue
            sites = peel_lune(host, centre)
            if d == 1:
                assert sites[0] == sites[1]
        assert host.isValid() and host.countVertices() == 1
        yield host.isoSig(), d


def census(maximum):
    basic, forward, reverse = Counter(), Counter(), Counter()
    charts, flags, counts = Counter(), Counter(), Counter()
    sphere_types = set()
    for n in range(1, maximum + 1):
        def pairing(facets, automorphisms):
            def gluing(perms):
                tri = perms.triangulate()
                if tri.countVertices() != 1:
                    return
                key = tri.isoSig()
                assert key not in flags
                flags[key], rem = divmod(24 * n, len(tri.findAllIsomorphisms(tri)))
                assert not rem
                counts[n] += 1
                if tri.isSphere():
                    sphere_types.add(key)
                for out, d, reflected in forward_moves(tri, maximum, charts):
                    destination_size = n + (1 if d == 3 else 2)
                    mass = destination_size * flags[key]
                    forward[key, out, d] += mass
                    if not reflected:
                        basic[key, out, d] += mass
                incoming = 0
                for prior, d in reverse_moves(tri):
                    source_size = n - (1 if d == 3 else 2)
                    reverse[prior, key, d] += source_size * flags[key]
                    incoming += 1
                assert incoming <= tri.countEdges() == n + 1
            R.GluingPermSearcher3.findAllPerms(
                facets, automorphisms, True, True, R.Flags_CensusPurge(), gluing)
        R.FacetPairing3.findAllPairings(n, R.BoolSet(False), 0, pairing)
        print(f"Completed n={n}: {counts[n]} one-vertex orientable closed types.", flush=True)

    assert forward == reverse, (list((forward-reverse).items())[:3], list((reverse-forward).items())[:3])
    assert not (basic - reverse)
    if maximum >= 3:
        assert reverse - basic and all(k[2] == 2 for k in reverse - basic)
    by_degree, sphere_degree = Counter(), Counter()
    for source, target, d in forward:
        assert (source in sphere_types) == (target in sphere_types)
        by_degree[d] += 1
        if source in sphere_types:
            sphere_degree[d] += 1
    if maximum == 5:
        assert dict(counts) == {1: 3, 2: 11, 3: 58, 4: 397, 5: 3651}
        assert len(sphere_types) == 1449
        assert dict(by_degree) == {1: 641, 2: 2527, 3: 1958}
        assert dict(sphere_degree) == {1: 254, 2: 1110, 3: 670}
        assert dict(charts) == {(2, True): 1194, (2, False): 180, (3, False): 145}
    print("Exact (source, target, marked degree) balances, all manifolds:", dict(sorted(by_degree.items())))
    print("Exact balances restricted to spheres:", dict(sorted(sphere_degree.items())))
    print("Same-face charts (mutual faces, repeated site):", dict(charts))
    print(f"{len(flags)} one-vertex manifold types, including {len(sphere_types)} sphere types.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=5)
    census(parser.parse_args().through)
