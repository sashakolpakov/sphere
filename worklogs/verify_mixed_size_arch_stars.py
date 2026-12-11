"""Recover outer arch seams in a rooted star with unrestricted one-vertex leaves."""

from itertools import combinations
from random import Random

from verify_independent_face_port_geometry import face_choices, join_ports, new_port
from verify_one_vertex_face_port_return import (
    IDENTITY,
    ORDERS,
    Example3,
    Triangulation3,
    components_after,
    plant_arch,
    strip_arch,
)


def dual(tri):
    return {
        t.index(): [t.adjacentTetrahedron(f).index() for f in IDENTITY]
        for t in tri.tetrahedra()
    }


def allowable(tri, flag, folds):
    i, order = flag
    j = tri.tetrahedron(i).adjacentTetrahedron(order[3]).index()
    return i == j or i not in folds or j not in folds


def arch_ports(tri, pair, rng):
    banks = [(tri.tetrahedron(i), f) for i, f in pair]
    tet, f = banks[0]
    corners = [i for i in IDENTITY if i != f]
    rng.shuffle(corners)
    a, b, c = corners
    other, g = banks[1]
    remote = {other.vertex(i).index(): i for i in IDENTITY if i != g}
    assert len(remote) == 3
    return [
        (banks[0], (a, b)),
        (banks[1], (remote[tet.vertex(a).index()], remote[tet.vertex(c).index()])),
    ]


def make_star(centre, leaves, rng, twist, mode="clean", first_face=None):
    tri = Triangulation3()
    adjacency = dual(centre)
    folds = {i for i, row in adjacency.items() if i in row}
    if mode == "clean":
        assert all(
            len(components_after(adjacency, i, j)) <= 1
            for i, j in combinations(folds, 2)
        )
    ports, shadows = [], []
    for k, body in enumerate([centre, *leaves]):
        assert body.countVertices() == 1 and body.isSphere()
        offset = tri.size()
        options = face_choices(body, rng)
        if k == 0 and mode == "clean":
            options = [flag for flag in options if allowable(body, flag, folds)]
        if k == 0 and mode == "exposed":
            # Open a folded-to-folded face but leave both original loops intact.
            first = next(flag for flag in options if not allowable(body, flag, folds))
            i, order = first
            j = body.tetrahedron(i).adjacentTetrahedron(order[3]).index()
            options = [first] + [
                flag
                for flag in options
                if flag != first
                and not (
                    flag[0] in (i, j)
                    and body.tetrahedron(flag[0])
                    .adjacentTetrahedron(flag[1][3])
                    .index()
                    == flag[0]
                )
            ]
        if k == 0 and first_face is not None:
            options.sort(
                key=lambda flag: (
                    body.tetrahedron(flag[0]).triangle(flag[1][3]).index() != first_face
                )
            )
            i, order = options[0]
            assert body.tetrahedron(i).triangle(order[3]).index() == first_face
        chosen = options[: 1 if k else len(leaves)]
        assert len(chosen) == (1 if k else len(leaves))
        prepared = Triangulation3(body)
        local = [new_port(prepared, flag) for flag in chosen]
        ports.append([(offset + i, order) for i, order in local])
        tri.insertTriangulation(prepared)
        if k:
            shadows.append(frozenset(range(offset, tri.size())))
    seams = [
        join_ports(tri, ports[0][k], ports[k + 1][0], twist) for k in range(len(leaves))
    ]
    assert tri.isSphere() and tri.countVertices() == 1 + 2 * len(leaves)
    before = tri.isoSig()
    arch_sites = [arch_ports(tri, pair, rng) for pair in seams]
    truth = {}
    for shore, pair in zip(shadows, arch_sites, strict=True):
        arches = frozenset(plant_arch(tri, bank, edge) for bank, edge in pair)
        truth[arches] = shore
    assert tri.isSphere() and tri.countVertices() == 1
    assert tri.size() == centre.size() + sum(p.size() + 10 for p in leaves)
    return tri, before, truth


def candidates(adjacency, root):
    folds = [i for i, row in adjacency.items() if i != root and i in row]
    found = {}
    for a, b in combinations(folds, 2):
        parts = components_after(adjacency, a, b)
        if len(parts) == 2:
            (far,) = [part for part in parts if root not in part]
            found[frozenset((a, b))] = frozenset(far)
    return found


def next_pair(adjacency, boundary, shore):
    """Follow the only inward edge of each boundary fold, then two pillow layers."""
    prior = tuple(boundary)
    first = [[x for x in adjacency[i] if x in shore] for i in prior]
    if any(len(row) != 1 for row in first):
        return None
    layer = tuple(row[0] for row in first)
    used = set()
    for _ in range(2):
        a, b = layer
        if a == b or a not in shore or b not in shore or used.intersection(layer):
            return None
        if adjacency[a].count(b) != 2 or adjacency[b].count(a) != 2:
            return None
        forward = []
        for i, j, back in ((a, b, prior[0]), (b, a, prior[1])):
            if adjacency[i].count(back) != 1:
                return None
            other = [x for x in adjacency[i] if x not in (j, back)]
            if len(other) != 1:
                return None
            forward.append(other[0])
        used.update(layer)
        prior, layer = layer, tuple(forward)
    a, b = layer
    if a == b or used.intersection(layer) or not {a, b} <= shore:
        return None
    if any(i not in adjacency[i] for i in layer):
        return None
    return frozenset(layer), shore - used - set(layer)


def check(centre, leaves, rng, twist, mode):
    graph = dual(centre)
    folds = [i for i, row in graph.items() if i in row]
    assert all(
        len(components_after(graph, i, j)) <= 1 for i, j in combinations(folds, 2)
    )
    tri, before, truth = make_star(centre, leaves, rng, twist, mode)
    relabel = tri.randomiseLabelling(False)

    def image(ids):
        return frozenset(relabel.simpImage(i) for i in ids)

    truth = {image(arches): image(shore) for arches, shore in truth.items()}
    adjacency = dual(tri)
    hidden = enlarged = ambiguous = roots = 0
    for old_root in range(centre.size()):
        root = relabel.simpImage(old_root)
        all_shores = candidates(adjacency, root)
        outer = {
            pair: shore
            for pair, shore in all_shores.items()
            if not any(shore < other for other in all_shores.values())
        }
        assert len(outer) == len(truth)
        actual = set()
        for pair, shore in outer.items():
            options = {pair: shore}
            alternative = next_pair(adjacency, pair, shore)
            if alternative:
                inner, inner_shore = alternative
                if all_shores.get(inner) == inner_shore:
                    options[inner] = inner_shore
            correct = [(x, side) for x, side in options.items() if truth.get(x) == side]
            assert len(correct) == 1
            seam, side = correct[0]
            assert len(shore) - len(side) == (0 if seam == pair else 6)
            assert seam not in actual
            actual.add(seam)
            enlarged += seam != pair
            ambiguous += len(options) == 2
        assert actual == set(truth)
        if mode == "clean":
            assert outer == truth
        hidden += len(all_shores) - len(outer)
        roots += 1
    for i in sorted(set().union(*truth), reverse=True):
        strip_arch(tri, i)
    assert tri.isoSig() == before
    return roots, hidden, enlarged, ambiguous


def main():
    rng = Random(129385)
    centre = Triangulation3.fromIsoSig("eLAkabcddbcgaf")
    tiny = Example3.threeSphere()
    two = Example3.bingsHouse()
    internal, _, inner_pairs = make_star(two, [tiny, centre], rng, ORDERS[0])
    assert internal.size() == 27 and len(inner_pairs) == 2
    assert any(
        len(components_after(dual(internal), *pair)) == 2 for pair in inner_pairs
    )
    totals = [0] * 4
    cases = 0
    for twist in ORDERS:
        for mode in ("clean", "exposed", "any"):
            for body, leaves in (
                (centre, [tiny, two, internal]),
                (two, [internal, centre]),
            ):
                result = check(body, leaves, rng, twist, mode)
                if mode == "exposed":
                    if body.size() == 4:
                        # Two choices away from the exposed face and two on its folds.
                        assert result[2] == 2
                    else:
                        # In the two-chamber centre the root is always on that pair.
                        assert result[2] == 0
                totals = [a + b for a, b in zip(totals, result, strict=True)]
                cases += 1
        result = check(centre, [tiny, two, centre, internal] * 2, rng, twist, "any")
        totals = [a + b for a, b in zip(totals, result, strict=True)]
        cases += 1
    roots, hidden, enlarged, ambiguous = totals
    assert hidden and enlarged and ambiguous
    print(
        f"{cases} relabelled stars and {roots} original root choices. "
        f"{hidden} strictly nested candidates; {enlarged} enlarged maximal shores; "
        f"{ambiguous} two-option local tests. Every true leaf and seam lay in the "
        "predicted list; stripping the true pairs restored all precursor signatures."
    )


if __name__ == "__main__":
    main()
