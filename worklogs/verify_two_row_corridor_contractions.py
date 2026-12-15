"""Replay six three-sweep histories, including their archived hits before contraction."""

import json
from itertools import permutations
from pathlib import Path

from verify_arbitrary_length_pole_routes import lift_banks
from verify_compressed_radial_scar import rotation
from verify_folding_an_embedded_bigon import R, fold_bigon
from verify_lune_midpoint_vertices import bisect
from verify_synchronized_temporal_writes import edges_of

FIXTURE = Path(__file__).with_name("fixtures") / "two-row-corridor-contractions.json"


def weld(table, numerical, receipt, swap):
    banks = [lift_banks(table, disk) for disk in (numerical, receipt)]
    for disk in banks:
        for (cell, corners), _ in disk:
            table.tetrahedron(cell).unjoin(corners[3])
    for left, right in zip(*banks, strict=True):
        for bank in (0, 1):
            i, x = left[bank]
            j, y = right[bank ^ swap]
            table.tetrahedron(i).join(x[3], table.tetrahedron(j),
                                      R.Perm4(*(y[x.index(c)] for c in range(4))))
    assert table.isValid() and table.isClosed() and table.isOrientable()
    assert table.isConnected() and table.homology().isFree(1)


def cut_and_cap(table, surface, active):
    # The equator consists of two distinct true edges with the same two endpoints.
    counts, _ = edges_of(table, surface)
    assert len(surface) == 4 and set(counts.values()) == {2}
    banks = lift_banks(table, surface)
    for (cell, corners), _ in banks:
        table.tetrahedron(cell).unjoin(corners[3])
    assert table.isValid() and table.isConnected()
    assert [c.eulerChar() for c in table.boundaryComponents()] == [2, 2]
    start = table.size()
    for bank in (0, 1):
        cells = [table.newTetrahedron(), table.newTetrahedron()]
        for i, cell in enumerate(cells):
            cell.join(2, cells[1-i], R.Perm4(2, 3))
        for i, cell in enumerate(cells):
            for side in (0, 1):
                neighbour, (d, p, q, other) = banks[2*i+side][bank]
                order = (d, other, p, q) if side == 0 else (other, d, q, p)
                cell.join(1-side, table.tetrahedron(neighbour), R.Perm4(*order))
    assert table.isValid() and table.isClosed() and table.isOrientable()
    assert table.collapseEdge(table.tetrahedron(start + 2*active).edge(0, 1))


def sweep(table, data):
    for edge, first, second in data["opens"]:
        assert table.move02(table.edge(edge), first, second)
    for faces, p, q in data["folds"]:
        fold_bigon(table, faces, p, q)
    for edge in data["subdivisions"]:
        table, _ = bisect(table, table.edge(edge))
    weld(table, *data["weld"])
    cut_and_cap(table, data["wall"], data["active_cap"])

    identified = data["before"]
    for j, sites, edge in zip(data["choices"], identified["sites"],
                              identified["new_archive"], strict=True):
        assert set(rotation(table.edge(edge))) & set(sites) == {sites[j]}
    assert len(data["contractions"]) == 4
    for edge in data["contractions"]:
        assert table.collapseEdge(table.edge(edge))
    return table


def run():
    data = json.loads(FIXTURE.read_text())
    assert sorted(tuple(c["first_column"]) for c in data["cases"]) == list(permutations((2, 5, 8)))
    reference = None
    reference_numbers = None
    for case in data["cases"]:
        table = R.Triangulation3.tightDecoding(data["initial"])
        assert table.isSphere()
        for first, second, step in zip(case["first_column"], data["second_column"], case["steps"],
                                      strict=True):
            assert step["choices"] == [first, second]
            table = sweep(table, step)
        assert table.isClosed() and table.isValid() and table.size() == case["size"]
        if reference is None:
            assert table.isSphere()
            reference = R.Triangulation3(table)
            reference_numbers = [
                reference.tetrahedron(t).vertex(c).index()
                for row in case["final_number_flags"] for t, c in row
            ]
        assert table.isoSig() == reference.isoSig()
        flags = [flag for row in case["final_number_flags"] for flag in row]
        for iso in table.findAllIsomorphisms(reference):
            image = [
                reference.tetrahedron(iso.simpImage(t)).vertex(iso.facetPerm(t)[c]).index()
                for t, c in flags
            ]
            if image == reference_numbers:
                break
        else:
            raise AssertionError("No isomorphism preserved all final numerical material vertices")
        print(f'{tuple(case["first_column"])} gives the same {table.size()}-tetrahedron sphere.')


if __name__ == "__main__":
    run()
