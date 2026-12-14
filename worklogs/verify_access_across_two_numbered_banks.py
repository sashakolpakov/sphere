"""Open access across a mixed pair while retaining its true three-edge numerical path."""

import json
from pathlib import Path

from verify_compressed_radial_scar import rotation
from verify_folding_an_embedded_bigon import R, fold_bigon
from verify_sphere_mixed_carrier_publication import routes


def vertex(table, flag):
    return table.tetrahedron(flag[0]).vertex(flag[1]).index()


def edge(table, flag):
    return table.tetrahedron(flag[0]).edge(*flag[1:])


def has_edge(table, a, b):
    return any({e.vertex(0).index(), e.vertex(1).index()} == {a, b} for e in table.edges())


def verify():
    path = Path(__file__).with_name("fixtures") / "repairing-access-across-two-numbered-banks.json"
    data = json.loads(path.read_text())
    table = R.Triangulation3.tightDecoding(data["table"])
    assert table.isValid() and table.isClosed() and table.isSphere()
    root, a, b, c, d = data["root"]
    register = edge(table, (root, a, b))
    embeds = list(register.embeddings())
    assert embeds[0].simplex().index() == root and [embeds[0].vertices()[j] for j in range(4)] == [a, b, c, d]
    flags = [(em.simplex().index(), em.vertices()[0], em.vertices()[1]) for em in embeds]
    guard_flags = {int(j): (embeds[p].simplex().index(), embeds[p].vertices()[2])
                   for j, p in data["guards"].items()}
    live = {int(j): (i, tuple(cs)) for j, (i, cs) in data["stations"].items()}

    def check_receipt():
        stitch = edge(table, data["stitch"])
        tips = [stitch.vertex(j).index() for j in (0, 1)]
        targets = [vertex(table, guard_flags[j]) for j in data["written_targets"]]
        assert len(set(tips + targets)) == 4
        assert sorted(tuple(i for i, v in enumerate(targets) if has_edge(table, tip, v))
                      for tip in tips) == [(0,), (1,)]

    def available_pairs():
        found = routes(table, vertex(table, data["q"]), vertex(table, data["X"]), live)
        return {(i, j) for i in data["donors"] for j in data["targets"] if found[i, j]}

    check_receipt()
    before = available_pairs()
    assert len(before) == 35
    old_size = table.size()
    assert len(data["disk"]) == 22
    fold_bigon(table, data["disk"], vertex(table, data["q"]), vertex(table, data["X"]))
    assert table.size() == old_size + 48 and table.isValid() and table.isClosed() and table.isSphere()
    check_receipt()
    after = available_pairs()
    assert after == {(i, j) for i in data["donors"] if i != 9 for j in data["targets"]}

    numbers = {vertex(table, f): j for j, f in guard_flags.items()}
    assert len(numbers) == len(guard_flags)
    descendants = {edge(table, f).index() for f in flags}
    assert len(descendants) == 2
    # Marks select the old guard sectors. Each guarded target interval reads in its old order.
    intervals = []
    for ei in descendants:
        order = [numbers[v] for v in rotation(table.edge(ei)) if v in numbers]
        assert len(order) == len(set(order))
        intervals.append(order)
    for bank in (list(range(13, 19)), list(range(19, 24))):
        assert any(any((row + row)[i:i + len(bank)] == bank for i in range(len(row)))
                   for order in intervals for row in (order, order[::-1]))
    print(f"S^3, {old_size} -> {table.size()} tetrahedra. The true three-edge receipt survives. "
          f"Reachable pairs {len(before)} -> {len(after)}. The two target intervals remain ordered.")


if __name__ == "__main__":
    verify()
