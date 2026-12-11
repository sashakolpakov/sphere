"""Check the exact flag-weighted lune balance for every pair of sphere types."""

from argparse import ArgumentParser
from collections import Counter
from itertools import combinations

from regina import engine as R

from verify_lune_cut_mergers import cut_partitions


def forward_hosts(table):
    for first, second in combinations(range(table.countTriangles()), 2):
        f, g = table.triangle(first), table.triangle(second)
        for i in range(3):
            for j in range(3):
                if f.edge(i) == g.edge(j):
                    target = R.Triangulation3(table)
                    assert target.move02(target.triangle(first), i, target.triangle(second), j)
                    yield target.isoSig()


def inverse_hosts(table):
    for edge in table.edges():
        if edge.degree() != 2 or not table.has20(edge):
            continue
        host = R.Triangulation3(table)
        mark = host.edge(edge.index())
        old_banks = []
        for emb in mark.embeddings():
            tet, p = emb.simplex(), emb.vertices()
            for facet in (p[0], p[1]):
                other, gluing = tet.adjacentTetrahedron(facet), tet.adjacentGluing(facet)
                old_banks.append((other, gluing[facet], gluing[p[2]], gluing[p[3]]))
        assert host.move20(mark)
        restored = {
            (other.triangle(f).index(), other.edge(R.Edge3.edgeNumber[i][j]).index())
            for other, f, i, j in old_banks
        }
        assert len(restored) == 2 and len({e for _, e in restored}) == 1
        if not cut_partitions(host):
            assert host.countVertices() == 1 and host.isSphere()
            yield host.isoSig()


def check_relative_charts(table, original_stable):
    for count in (1, 2):
        for positions in combinations(range(1, table.size()), count):
            output = R.Triangulation3(table)
            for position in positions:
                corner = output.tetrahedron(position)
                args = []
                for facet, other in ((0, 1), (1, 0)):
                    args.extend((corner.triangle(facet), corner.triangleMapping(facet).inverse()[other]))
                assert output.move02(*args)
            assert not cut_partitions(output) and output.countVertices() == 1
            result = sum(1 for _ in inverse_hosts(output))
            assert 2 * count <= result <= original_stable + 8 * count


def census(maximum):
    flags, pairs, stable = Counter(), Counter(), Counter()
    forward, reverse = Counter(), Counter()
    for n in range(1, maximum + 1):
        def pairing(facets, automorphisms):
            def gluing(perms):
                table = perms.triangulate()
                if table.countVertices() != 1 or cut_partitions(table) or not table.isSphere():
                    return
                key = table.isoSig()
                symmetry = len(table.findAllIsomorphisms(table))
                weight, remainder = divmod(24 * n, symmetry)
                assert not remainder
                flags[n] += weight
                if n <= maximum - 2:
                    for output in forward_hosts(table):
                        forward[key, output] += (n + 2) * weight
                        pairs[n] += weight
                if n >= 3:
                    original_stable = 0
                    for source in inverse_hosts(table):
                        reverse[source, key] += (n - 2) * weight
                        stable[n] += weight
                        original_stable += 1
                    if n <= 4:
                        check_relative_charts(table, original_stable)

            R.GluingPermSearcher3.findAllPerms(
                facets, automorphisms, True, True, R.Flags_CensusPurge(), gluing
            )
        R.FacetPairing3.findAllPairings(n, R.BoolSet(False), 0, pairing)
    assert forward == reverse
    for n in range(1, maximum - 1):
        assert (n + 2) * pairs[n] == n * stable[n + 2]
    return dict(flags), dict(pairs), dict(stable), len(forward)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=5)
    args = parser.parse_args()
    print(census(args.through))
