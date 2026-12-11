"""Trace unspent peripheral holes in the actual paired cap and bank replacements."""

from verify_paired_bank_corridor import direct_corridor
from verify_paired_hole_cap_union import cap_data, geometric_union
from verify_paired_hole_closed_meridian_exchange import CUFFS, PAIRS
from verify_separated_paired_cap_normal_form import paired_table, separated_table
from verify_two_successive_paired_meridian_clocks import initial


def private_to_public(height):
    spare = tuple(range(31, 35))
    source, final, columns, image = direct_corridor(
        height, return_chart=True, total=37,
        pairs=(*PAIRS, (30, 35)), cuffs=(*CUFFS, spare),
    )
    gate, _, pole, _, public = columns[0][-1]
    green = gate.vertex(public)
    terminal = gate.vertex(pole)
    selected, _, _ = geometric_union(source)
    rows, caps = cap_data(source)

    def rim_vertex(j):
        cell, _, u, _, _ = rows[j]
        return cell.vertex(u).index()

    assert {rim_vertex(j) for j in spare}.isdisjoint(selected)
    for j in spare:
        assert all(e.tetrahedron().index() in image for e in caps[j].embeddings())

    green_preimages = set()
    terminal_preimages = set()
    for before, after in image.items():
        old = source.tetrahedron(before)
        new = final.tetrahedron(after)
        if new.component() != gate.component():
            continue
        for k in range(4):
            v = old.vertex(k).index()
            if v not in selected:
                continue
            if new.vertex(k) == green:
                green_preimages.add(v)
            else:
                assert new.vertex(k) == terminal
                terminal_preimages.add(v)
    assert green_preimages == {rim_vertex(j) for j in (23, 26)}
    private = {rim_vertex(j) for cuff in CUFFS for j in cuff}
    assert private.isdisjoint(green_preimages)
    assert private & terminal_preimages == {rim_vertex(j) for j in (2, 8, 9)}
    assert {rim_vertex(j) for j in (5, 11)}.isdisjoint(terminal_preimages)
    return gate.component().size()


def two_pairs(height):
    spare_rows = ((46, 47), (60, 61))
    layout = dict(spare_pairs=((45, 48), (59, 62)), spare_cuffs=spare_rows)
    source = initial(height, **layout)
    expected, removed = separated_table(source, height)
    survived = {i for i, _ in expected}
    spare_caps = set()
    for tet in source.tetrahedra():
        fields = tet.description().split()
        if "private-cap" in fields:
            where = fields.index("private-cap")
            sign, row = map(int, fields[where + 1:])
            if any(row in cuff for cuff in spare_rows):
                assert tet.index() in survived
                spare_caps.add((sign, row))
    assert len(spare_caps) == 2 * sum(map(len, spare_rows))
    for schedule in ((50, 55), (55, 50)):
        assert paired_table(height, schedule, source.size(), **layout) == expected
    return source.size(), len(survived), removed


if __name__ == "__main__":
    for h in (2, 3, 5):
        print("one release", h, private_to_public(h), flush=True)
    for h in (3, 4):
        print("two releases", h, *two_pairs(h), flush=True)
