"""Refund both deep copies of a chronological red trunk in the closed paired chart."""

from verify_two_successive_paired_meridian_clocks import crush, edge_ref, reconnect, run


def check(height, second_height):
    green = (50, 55)
    source = run(height, *green, second_height=second_height)
    result, image = crush(source, height, green, second_height=second_height)
    result, joins = reconnect(
        result, image, source, green, height, second_height=second_height
    )
    main = joins[0][0][0].component()
    rows = {}
    for old, tet in image.items():
        if tet.component() != main:
            continue
        fields = source.tetrahedron(old).description().split()
        if "on" in fields:
            continue
        if "front" in fields:
            i = fields.index("front")
            row, _ = map(int, fields[i + 1 :])
            level = 0
        elif "deep" in fields:
            i = fields.index("deep")
            level, row, _, _, _, _ = map(int, fields[i + 1 :])
        else:
            continue
        rows[level, row] = tet
    permanent = {0, 21, 22, 23, 44, 45, 46, 47, 48, 49, 53, 54, 58, 59, 60, 61, 62, 63}
    for level in range(height):
        extra = {24, 43} if level > second_height else set()
        assert {row for l, row in rows if l == level} == permanent | extra
    red = edge_ref((rows[height - 1, 24], 2, 3))
    archived = {(l, r) for l in range(second_height + 1, height) for r in (24, 43)}
    own = {(l, r) for l in (second_height - 1, second_height) for r in (23, 44)}
    star = {em.tetrahedron().index() for em in red.embeddings()}
    assert {key for key, tet in rows.items() if tet.index() in star} == archived | own
    assert red.degree() == len(archived) + 8
    assert all(edge_ref((rows[k], 2, 3)) == red for k in archived)
    for level in range(height):
        for row in (23, 44):
            rows[level, row].setDescription(f"refund {level} {row}")
    degree = red.degree()
    assert result.collapseEdge(red)
    views = {}
    for tet in result.tetrahedra():
        words = tet.description().split()
        if words[:1] == ["refund"]:
            level, row = map(int, words[1:])
            views[level, row] = tet
    for level in range(height):
        if level in (second_height - 1, second_height):
            assert (level, 23) not in views and (level, 44) not in views
            continue
        a, b = views[level, 23], views[level, 44]
        assert a.adjacentTetrahedron(2) == b
        pairing = a.adjacentGluing(2)
        assert [pairing[k] for k in range(3)] == [0, 1, 3]
    main = views[0, 23].component()
    assert result.triangulateComponents()[main.index()].isSphere()
    return len(archived), degree, main.size()


if __name__ == "__main__":
    for h, t in ((6, 2), (7, 2), (7, 3)):
        print(h, t, *check(h, t))
