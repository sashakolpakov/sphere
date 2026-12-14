"""Make the centre of a previous sphere filling a flank for the next write."""

from functools import partial

from verify_alternating_link_separators import (
    R,
    gate,
    incident_faces,
    launch,
    local_move,
    print_on_faces,
    q,
    rotation,
    same_cycle,
    seed,
    step,
    true_edges,
)


def face_between(tri, names, face, ends):
    wanted = sorted(names[z] for z in ends)
    matches = []
    for idx in incident_faces(tri, names, face):
        f = tri.triangle(idx)
        if (
            sorted(em.simplex().vertex(em.face()).index() for em in f.embeddings())
            == wanted
        ):
            matches.append(f)
    (found,) = matches
    return found


def receipt_gate(tri, names, pole, prior):
    other = "a" if pole == "K" else "K"
    p, qlabel = prior
    centre = "receipt_centre"
    names = dict(names, receipt_centre=names["last_cap"])
    old_size = tri.size()
    for triangle, opposite in (
        ((pole, p, qlabel), (centre, "u")),
        (("u", p, qlabel), (centre, other)),
        ((centre, "u", p), (pole, other)),
    ):
        face = face_between(tri, names, triangle, opposite)
        names = local_move(tri, names, partial(tri.pachner, face))
        assert names is not None
    assert tri.size() == old_size + 3
    head = face_between(tri, names, ("a", "K", "u"), (centre, p))
    return names, head.index()


def check():
    tri, names, rim = seed(16)
    names, first = launch(tri, names, 1, 9)
    tri, names, second, _, _ = step(tri, names, 5, 13)
    tri, names, third, pole, _ = step(tri, names, 4, 12)
    names, head = receipt_gate(tri, names, pole, second)
    for s in (10, 11, 14, 15, 16):
        target = gate(tri, names, s).index()
        fresh = (q(3 * s - 1), q(3 * s + 1))
        for selected in ("receipt_centre", second[0]):
            data = [selected, *fresh]
            assert not any(true_edges(tri, names[selected], names[z]) for z in fresh)
            out, labels, printed, _, length = print_on_faces(
                tri, names, (head, target), data, preferred=selected
            )
            assert length == 6 and out.size() == 292
            old_c = labels["receipt_centre"]
            assert all(true_edges(out, old_c, labels[z]) for z in second)
            assert all(
                true_edges(out, labels[x], labels[y])
                for x, y in (first, second, third, printed)
            )
            (rail,) = true_edges(out, labels["t"], labels["H"])
            assert same_cycle(rotation(rail), [labels[z] for z in rim])
            small = R.Triangulation3(out)
            small.simplify()
            assert small.isSphere()
    print(
        "Five destination sites, both receipt flanks, ten verified sphere fillings of size 292."
    )


if __name__ == "__main__":
    check()
