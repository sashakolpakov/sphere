"""Direct Regina counts of closed nonorientable triangulations by size and vertices."""

import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path
from subprocess import check_output

import regina

from face_pairing_census import canonical_link, link_perms, parity
from marked_cosets import orbit_list


def unoriented_link_profile(tri):
    table = []
    transition_sign = []
    for tet in tri.tetrahedra():
        for f in range(4):
            p = tet.adjacentGluing(f)
            table.append((tet.adjacentTetrahedron(f).index(), tuple(p[i] for i in range(4))))
        for v in range(4):
            transition_sign.extend(1 if parity(table[4*tet.index() + f][1]) else -1
                                   for f in range(4) if f != v)
    rot, side = link_perms(table)
    codes = []
    for orbit in orbit_list(rot, side):
        number = {x: i for i, x in enumerate(orbit)}
        sign = {orbit[0]: 1}
        pending = [orbit[0]]
        for x in pending:
            for y, required in ((rot[x], sign[x]), (side[x], sign[x]*transition_sign[x])):
                if y in sign:
                    assert sign[y] == required
                else:
                    sign[y] = required
                    pending.append(y)
        assert len(sign) == len(orbit)
        rotation = [number[rot[x] if sign[x] == 1 else rot[rot[x]]] for x in orbit]
        mirror = [rotation[rotation[i]] for i in range(len(rotation))]
        crossing = [number[side[x]] for x in orbit]
        codes.append(min(canonical_link(rotation, crossing), canonical_link(mirror, crossing)))
    return bytes(x for code in sorted(codes) for x in (len(code)//2, *code)).hex()


def census(n, profiles=False, pointed=False):
    unrooted = Counter()
    rooted = Counter()

    def visit(perms):
        tri = perms.triangulate()
        if tri.isOrientable():
            return
        assert tri.isValid() and tri.isClosed() and tri.isConnected()
        v = tri.countVertices()
        key = (v, unoriented_link_profile(tri)) if profiles else v
        automorphisms = tri.findAllIsomorphisms(tri)
        aut_order = len(automorphisms)
        assert (24 * n) % aut_order == 0
        if pointed:
            fixed = 0
            representatives = [vertex.embedding(0) for vertex in tri.vertices()]
            for iso in automorphisms:
                for representative in representatives:
                    tet = representative.simplex()
                    corner = representative.face()
                    image = tri.tetrahedron(iso.simpImage(tet.index()))
                    fixed += tet.vertex(corner) == image.vertex(iso.facetPerm(tet.index())[corner])
            assert fixed % aut_order == 0
            unrooted[key] += fixed // aut_order
            rooted[key] += (24 * n // aut_order) * v
        else:
            unrooted[key] += 1
            rooted[key] += 24 * n // aut_order

    def pairing(faces, autos):
        regina.GluingPermSearcher3.findAllPerms(
            faces, autos, False, True, regina.Flags_CensusPurge(), visit)

    regina.FacetPairing3.findAllPairings(n, regina.BoolSet(False), 0, pairing)
    return unrooted, rooted


def free_reversing_involution(tri, sym):
    chart = sym.facetPerm(0)
    other = sym.simpImage(0)
    if chart.sign() != -1 or sym.simpImage(other) != 0:
        return False
    if not (sym.facetPerm(other) * chart).isIdentity():
        return False
    for tet in tri.tetrahedra():
        u = tri.tetrahedron(sym.simpImage(tet.index()))
        if u == tet:
            return False
        p = sym.facetPerm(tet.index())
        for i in range(4):
            if u.vertex(p[i]) == tet.vertex(i) or u.triangle(p[i]) == tet.triangle(i):
                return False
        for i, j in combinations(range(4), 2):
            source = regina.Edge3.edgeNumber[i][j]
            target = regina.Edge3.edgeNumber[p[i]][p[j]]
            if u.edge(target) == tet.edge(source):
                return False
    return True


def by_double(n):
    """Enumerate every orientable triangulation of twice the downstairs size."""
    unrooted = Counter()
    rooted = Counter()

    def key(sym):
        return sym.simpImage(0), sym.facetPerm(0).permCode2()

    def visit(perms):
        tri = perms.triangulate()
        if tri.countVertices() % 2:
            return
        tri.orient()
        group = tri.findAllIsomorphisms(tri)
        free = {key(s): s for s in group if free_reversing_involution(tri, s)}
        if not free:
            return
        v = tri.countVertices() // 2
        numerator = 48 * n * len(free)
        assert numerator % len(group) == 0
        rooted[v] += numerator // len(group)
        while free:
            sym = next(iter(free.values()))
            orbit = {key(g * sym * g.inverse()) for g in group}
            assert orbit <= free.keys()
            for s in orbit:
                del free[s]
            unrooted[v] += 1

    def pairing(faces, autos):
        regina.GluingPermSearcher3.findAllPerms(
            faces, autos, True, True, regina.Flags_CensusPurge(), visit)

    regina.FacetPairing3.findAllPairings(2*n, regina.BoolSet(False), 0, pairing)
    return unrooted, rooted


def from_fixed_action(executable, n, mode, profiles, pointed):
    options = [mode]
    if profiles:
        options.append("--link-profiles")
    if pointed:
        options.append("--vertex-pointed")
    rows = check_output([str(executable), str(n), *options], text=True).splitlines()[1:]
    counts = Counter()
    for row in rows:
        v, count, *profile = row.split()
        assert len(profile) == int(profiles)
        key = (int(v), profile[0]) if profiles else int(v)
        assert key not in counts
        counts[key] = int(count)
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sizes", type=int, nargs="*", default=list(range(1, 8)))
    parser.add_argument("--check-doubles", action="store_true",
                        help="compare with an independent upstairs census when N ≤ 3")
    parser.add_argument("--profiles", action="store_true",
                        help="also record the complete unoriented vertex links")
    parser.add_argument("--vertex-pointed", action="store_true",
                        help="also mark one vertex in each class")
    parser.add_argument("--compare", type=Path,
                        help="check both nonorientable modes of cyclic_fixed_census")
    args = parser.parse_args()
    if args.check_doubles and (args.profiles or args.vertex_pointed):
        parser.error("--check-doubles uses vertex counts without additional markings")
    print("tetrahedra\tvertices\tunrooted\tflag_rooted" +
          ("\tlink_profile" if args.profiles else ""), flush=True)
    for n in args.sizes:
        unrooted, rooted = census(n, args.profiles, args.vertex_pointed)
        if args.check_doubles and n <= 3:
            assert (unrooted, rooted) == by_double(n)
        if args.compare:
            executable = args.compare.resolve()
            assert unrooted == from_fixed_action(executable, n, "--nonorientable",
                                                 args.profiles, args.vertex_pointed), n
            assert rooted == from_fixed_action(executable, n, "--nonorientable-rooted",
                                               args.profiles, args.vertex_pointed), n
        for key in sorted(unrooted):
            v, suffix = (key[0], [key[1]]) if args.profiles else (key, [])
            print(n, v, unrooted[key], rooted[key], *suffix, sep="\t", flush=True)
        print(n, "all", sum(unrooted.values()), sum(rooted.values()), sep="\t", flush=True)
