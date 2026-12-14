"""Verify a degree-one record on two flags in the link of a true edge."""

from argparse import ArgumentParser
from collections import defaultdict

from regina import engine as R
from verify_repeated_radial_splices import bisect_map, glue, images


def edges_between(table, first, second):
    ends = {first, second}
    return [
        edge
        for edge in table.edges()
        if {edge.vertex(i).index() for i in range(2)} == ends
    ]


def angular_word(edge):
    return [
        flag.simplex().vertex(flag.vertices()[2]).index() for flag in edge.embeddings()
    ]


def flatten_pure_edge(table, edge, first, second):
    """Flatten a three-tetrahedron ball across its two matched hemispheres."""
    inside = {flag.simplex().index() for flag in edge.embeddings()}
    assert len(inside) == edge.degree() == 3
    attachments = []
    for flag in edge.embeddings():
        tet = flag.simplex()
        word = [tet.vertex(i).index() for i in range(4)]
        assert len(set(word)) == 4
        i, j = word.index(first), word.index(second)
        left, right = tet.adjacentTetrahedron(i), tet.adjacentTetrahedron(j)
        assert left.index() not in inside and right.index() not in inside
        p, q = tet.adjacentGluing(i), tet.adjacentGluing(j)
        attachments.append(
            (left.index(), p[i], right.index(), q * R.Perm4(i, j) * p.inverse())
        )

    result = R.Triangulation3(table)
    keep = {
        tet.index(): result.tetrahedron(tet.index())
        for tet in table.tetrahedra()
        if tet.index() not in inside
    }
    for i in sorted(inside, reverse=True):
        result.removeTetrahedronAt(i)
    for i, facet, j, perm in attachments:
        keep[i].join(facet, keep[j], perm)
    transport = images(
        table, result, {i: [(tet.index(), range(4))] for i, tet in keep.items()}
    )
    assert all(len(choices) == 1 for choices in transport.values())
    return result, {i: next(iter(choices)) for i, choices in transport.items()}


def print_across_edge(table, vertices, first_tip, second_tip):
    """Print between X,Y and keep the daughter carrying the specified guard.

    The named entries are material vertex indices. The guard occurs once on the
    input rail. This implementation uses a unique true ma and unique target-tip
    occurrences to locate the chart. The local construction can also be supplied
    with explicit face flags in a table that has parallel true edges.
    """
    table = R.Triangulation3(table)
    vertices = dict(vertices)
    old_size = table.size()
    m, a, g = (vertices[key] for key in ("m", "a", "guard"))
    x, y = vertices[first_tip], vertices[second_tip]
    (rail,) = edges_between(table, m, a)
    old_row = angular_word(rail)
    assert len({m, a, g, x, y}) == 5
    assert all(old_row.count(key) == 1 for key in (g, x, y))
    assert table.move02(rail, old_row.index(x), old_row.index(y))
    daughters = edges_between(table, m, a)
    (retired,) = [edge for edge in daughters if g not in angular_word(edge)]
    assert len(daughters) == 2
    cost = retired.degree()
    assert len({f.simplex().index() for f in retired.embeddings()}) == cost
    table, transported, midpoint = bisect_map(table, retired)
    vertices = {key: transported[v] for key, v in vertices.items()}
    old_row = [transported[v] for v in old_row]
    m, a = vertices["m"], vertices["a"]
    x, y = vertices[first_tip], vertices[second_tip]

    (seam,) = [
        f
        for f in table.triangles()
        if {f.vertex(k).index() for k in range(3)} == {m, x, y}
        and {emb.simplex().vertex(emb.face()).index() for emb in f.embeddings()}
        == {a, midpoint}
    ]
    before = R.Triangulation3(table)
    for tet in table.tetrahedra():
        tet.setDescription(str(tet.index()))
    assert table.pachner(seam)
    transported = images(
        before,
        table,
        {
            int(tet.description()): [(tet.index(), range(4))]
            for tet in table.tetrahedra()
            if tet.description()
        },
    )
    for tet in table.tetrahedra():
        old_id = int(tet.description()) if tet.description() else None
        tet.setDescription(
            "" if old_id is None else before.tetrahedron(old_id).description()
        )
    vertices = {key: next(iter(transported[v])) for key, v in vertices.items()}
    old_row = [next(iter(transported[v])) for v in old_row]
    midpoint = next(iter(transported[midpoint]))
    m, a, x, y = (vertices[k] for k in ("m", "a", first_tip, second_tip))
    (fresh,) = [
        e
        for e in edges_between(table, a, midpoint)
        if e.degree() == 3 and set(angular_word(e)) == {m, x, y}
    ]
    table, transported = flatten_pure_edge(table, fresh, a, midpoint)
    vertices = {key: transported[v] for key, v in vertices.items()}
    assert table.isValid() and table.isClosed()
    old_row = [transported[v] for v in old_row]
    (restored,) = edges_between(table, vertices["m"], vertices["a"])
    new_row = angular_word(restored)
    assert len(new_row) == len(old_row)
    at_old = old_row.index(vertices["guard"])
    at_new = new_row.index(vertices["guard"])
    expected = old_row[at_old:] + old_row[:at_old]
    actual = new_row[at_new:] + new_row[:at_new]
    assert actual in (expected, expected[:1] + expected[:0:-1])
    assert any(
        edge.degree() == 1
        for edge in edges_between(table, vertices[first_tip], vertices[second_tip])
    )
    assert table.size() == old_size + cost
    return table, vertices, cost


def fixture(width):
    axes = ["m", "a", "u"]
    ring = ["guard", *(f"x{i}" for i in range(width))]
    table = R.Triangulation3()
    names = {}
    ports = defaultdict(list)
    for i, v in enumerate(axes):
        for j, x in enumerate(ring):
            word = (v, axes[(i + 1) % len(axes)], x, ring[(j + 1) % len(ring)])
            tet = table.newTetrahedron()
            names[tet.index()] = 0, word
            for k in range(4):
                ports[frozenset(word[:k] + word[k + 1 :])].append((tet.index(), k))
    for left, right in ports.values():
        glue(table, names, left, right)
    vertices = {
        v: table.tetrahedron(i).vertex(k).index()
        for i, (_, word) in names.items()
        for k, v in enumerate(word)
    }
    return table, vertices


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=12)
    args = parser.parse_args()
    if args.width < 6 or args.width % 2:
        parser.error("choose an even width of at least six")
    table, vertices = fixture(args.width)
    pairing = [(f"x{i}", f"x{i + args.width // 2}") for i in range(args.width // 2)]
    initial = table.size()
    total = 0
    for x, y in pairing:
        table, vertices, cost = print_across_edge(table, vertices, x, y)
        total += cost
        assert table.isSphere()
    for x, y in pairing:
        assert any(
            e.degree() == 1 for e in edges_between(table, vertices[x], vertices[y])
        )
    assert table.size() == initial + total
    print(
        f"{len(pairing)} pair records, {initial} -> {table.size()} tetrahedra, total cost {total}"
    )


if __name__ == "__main__":
    main()
