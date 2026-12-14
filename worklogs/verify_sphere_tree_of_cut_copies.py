"""Recover a complete sphere-bundle triangulation from a capped tree of cut copies."""

import json
from collections import deque
from pathlib import Path

from regina import engine as R


def cut_system(tri, systems):
    """Open each indicated sphere, then orient its pairings by actual boundary bank."""
    cut = R.Triangulation3(tri)
    seams = []
    for system in systems:
        pairs = []
        for i, f in system:
            tet = cut.tetrahedron(i)
            dest = tet.adjacentTetrahedron(f).index()
            perm = tet.adjacentGluing(f)
            pairs.append((i, f, dest, perm))
            tet.unjoin(f)
        seams.append(pairs)
    assert cut.isValid() and cut.isConnected()
    assert cut.countBoundaryComponents() == 2 * len(systems)
    assert all(b.eulerChar() == 2 for b in cut.boundaryComponents())

    def bank(i, f):
        return cut.tetrahedron(i).triangle(f).boundaryComponent().index()

    for pairs in seams:
        i, f, j, perm = pairs[0]
        left, right = bank(i, f), bank(j, perm[f])
        assert left != right
        for index, (i, f, j, perm) in enumerate(pairs):
            if bank(i, f) != left:
                i, f, j, perm = j, perm[f], i, perm.inverse()
            assert (bank(i, f), bank(j, perm[f])) == (left, right)
            pairs[index] = i, f, j, perm
    return cut, seams


def capped_tree(tri, systems):
    cut, seams = cut_system(tri, systems)
    n, rank = cut.size(), len(seams)
    out = R.Triangulation3(cut)
    for _ in seams:
        out.insertTriangulation(cut)
    for sheet, pairs in enumerate(seams, start=1):
        for i, f, j, perm in pairs:
            out.tetrahedron(i).join(f, out.tetrahedron(sheet * n + j), perm)
    assert out.finiteToIdeal()
    assert out.isValid() and out.isClosed()
    area = sum(map(len, seams))
    assert out.size() == (rank + 1) * n + 2 * rank * area
    roles = ["centre"] * n + ["leaf"] * (rank * n)
    roles.extend(["cap"] * (out.size() - len(roles)))
    roots = {k * n: R.Perm4() for k in range(rank + 1)}
    return out, roles, roots


def read_quotient(out, roles, roots):
    """Only a finite palette of tetrahedron roles and ordered root flags is supplied."""
    central = [i for i, role in enumerate(roles) if role == "centre"]
    (root,) = [i for i in roots if roles[i] == "centre"]
    match = {}
    for leaf, flag in roots.items():
        if roles[leaf] != "leaf":
            continue
        pending = deque([(leaf, root, roots[root] * flag.inverse())])
        while pending:
            i, j, iso = pending.popleft()
            if i in match:
                assert match[i] == (j, iso)
                continue
            match[i] = j, iso
            a, b = out.tetrahedron(i), out.tetrahedron(j)
            for f in range(4):
                g = iso[f]
                u, v = a.adjacentTetrahedron(f).index(), b.adjacentTetrahedron(g).index()
                assert (roles[u] == "leaf") == (roles[v] == "centre")
                if roles[u] == "leaf":
                    next_iso = b.adjacentGluing(g) * iso * a.adjacentGluing(f).inverse()
                    pending.append((u, v, next_iso))
    assert len(match) == roles.count("leaf")

    result = R.Triangulation3()
    index = {i: result.newTetrahedron().index() for i in central}
    for i in central:
        old, new = out.tetrahedron(i), result.tetrahedron(index[i])
        for f in range(4):
            j, perm = old.adjacentTetrahedron(f).index(), old.adjacentGluing(f)
            if roles[j] == "cap":
                continue
            if roles[j] == "leaf":
                j, iso = match[j]
                perm = iso * perm
            dest = result.tetrahedron(index[j])
            if new.adjacentTetrahedron(f) is None:
                new.join(f, dest, perm)
            else:
                assert new.adjacentTetrahedron(f) == dest and new.adjacentGluing(f) == perm
    assert result.isClosed() and result.isValid()
    return result


def check():
    data = json.loads(
        Path(__file__).with_name("fixtures").joinpath("four-face-zero-surgery.json").read_text()
    )
    source = R.Triangulation3.fromIsoSig(data["signature"])
    n = source.size()
    systems = [data["cut_faces"]]
    cut, _ = cut_system(source, systems)

    def endpoints(tri, sheet, key):
        i, *corners = data[key]
        cell = tri.tetrahedron(sheet * n + i)
        return [cell.vertex(v).index() for v in corners]

    def printed(tri, sheet):
        return endpoints(tri, sheet, "printed_edge")

    def registered(tri, sheet):
        x, y = [endpoints(tri, sheet, k) for k in ("x_on_rail", "y_on_rail")]
        assert set(x[:2]) == set(y[:2])
        # Both witnesses belong to the very same true numerical edge.
        physical = []
        for key in ("x_on_rail", "y_on_rail"):
            i, a, b, _ = data[key]
            physical.append(tri.tetrahedron(sheet * n + i).edge(a, b).index())
        assert physical[0] == physical[1]
        return [x[-1], y[-1]]

    assert printed(source, 0) == registered(source, 0)
    assert printed(cut, 0)[0] != registered(cut, 0)[0]
    assert printed(cut, 0)[1] == registered(cut, 0)[1]
    out, roles, roots = capped_tree(source, systems)
    p = [printed(out, sheet) for sheet in (0, 1)]
    r = [registered(out, sheet) for sheet in (0, 1)]
    assert any(p[i] == [r[1 - i][0], r[i][1]] for i in (0, 1))
    small = R.Triangulation3(out)
    small.simplify()
    assert small.isSphere()

    relabel = out.randomiseLabelling(False)
    new_roles = [None] * out.size()
    for i, role in enumerate(roles):
        new_roles[relabel.simpImage(i)] = role
    new_roots = {relabel.simpImage(i): relabel.facetPerm(i) * flag for i, flag in roots.items()}
    restored = read_quotient(out, new_roles, new_roots)
    assert restored.isoSig() == data["signature"]
    print(f"{n} source tetrahedra, {out.size()} in the sphere; original edge and full table recovered.")


if __name__ == "__main__":
    check()
