"""Reconstruct the high rows of a two-block shuffle along their successor disks."""

import argparse

from fan_archive_compression import Certificate, recone_certificate
from iterated_owner_resets import Carrier
from one_sided_hub_refunds import refund, write
from slit_boundary_tools import extract


def reconstruct(word):
    if not word or set(word) - set("LH") or "H" not in word:
        raise ValueError("Use a nonempty L/H word with at least one H")
    n, nl = len(word), word.count("L")
    blocks = {"L": list(range(n, n+nl)), "H": list(range(n+nl, 2*n))}
    order = [blocks[letter].pop() for letter in word]
    carrier, tree, lengths = Carrier.initial(2*n), set(), []
    for i, target in enumerate(order):
        carrier, tree, length, _, _ = write(carrier, tree, i, target,
                                            list(range(i+1, n)), order[i+1:])
        lengths.append(length)
        if word[i] == "L":
            assert length == 2
    refund(carrier, lengths)
    tri = carrier.tri
    high = [i for i in range(n) if word[i] == "H"]
    succ = dict(zip(high, high[1:]))
    charts, index_at = {}, {}
    for tet in tri.tetrahedra():
        parts = tet.description().split("|")
        if parts[0] == "one-side":
            stage, bank, near, sector = map(int, parts[1:])
            assert bank != near
            if word[stage] == "H":
                charts[tet.index()] = stage, sector
                index_at[stage, sector] = tet.index()
    cells = set(charts)
    cut, kept_disks = set(), set()
    for stage in high:
        t = tri.tetrahedron(index_at[stage, 0])
        wrap = [f for f in (2, 3) if charts[t.adjacentTetrahedron(f).index()] ==
                (stage, lengths[stage]-1)]
        # A two-sector cycle has two choices. Its paid path is empty.
        f = wrap[0]
        cut.add((t.index(), f))
        cut.add((t.adjacentTetrahedron(f).index(), t.adjacentGluing(f)[f]))
    for t_idx, (stage, pos) in charts.items():
        t = tri.tetrahedron(t_idx)
        for f in (0, 1):
            nbr, gl = t.adjacentTetrahedron(f).index(), t.adjacentGluing(f)
            if nbr not in charts:
                continue
            other_stage, other_pos = charts[nbr]
            g = gl[f]
            assert g in (0, 1) and {gl[2], gl[3]} == {2, 3}
            if succ.get(stage) == other_stage and pos >= 2 and other_pos == pos:
                kept_disks.add((stage, pos))
            elif succ.get(other_stage) == stage and other_pos >= 2 and pos == other_pos:
                pass
            else:
                cut.add((t_idx, f))
                cut.add((nbr, g))
    assert kept_disks == {(i, p) for i in high[:-1] for p in range(2, lengths[i])}
    old_block, _ = extract(tri, cells, set())
    block, _ = extract(tri, cells, cut)
    assert all(part.isBall() for part in block.triangulateComponents())
    expected = 6*len(high)+2*(lengths[high[-1]]-2)
    assert block.countBoundaryTriangles() == expected
    cert = Certificate(cells, cut, [], True, "two descending target blocks",
                       old_block.countBoundaryTriangles(), expected)
    new, kept = recone_certificate(tri, cert)
    carrier.transport(new, lambda t: kept[t.index()]).audit()
    return {"word": word, "high_input_sectors": len(cells),
            "kept_successor_faces": len(kept_disks), "new_high_tets": expected,
            "old_total": tri.size(), "new_total": new.size()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("word", nargs="?", default="LH"*6)
    print(reconstruct(parser.parse_args().word))
