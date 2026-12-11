"""Decode variable-length outside sequences from named support slots and finite frames."""

from random import Random

from regina import engine as R

from verify_connected_face_insertions import active_start, side_key
from verify_one_lune_chain_closure import cuts, framed_port, join_ports
from verify_single_flag_lune_chain import angular_sites, cross, face_side, opposite_edge, other, remove_sentinel


def physical(site):
    f, i = face_side(site)
    return f.edge(i)


def slot(tet, facet, side):
    p = tet.triangleMapping(facet)
    return tet, tuple(p[i] for i in ((side+1)%3, (side+2)%3, side, 3))


def install(table, entrance, choices, rng):
    walk = angular_sites(physical(entrance))
    positions = {side_key(site): idx for idx, site in enumerate(walk)}
    start = positions[side_key(entrance)]
    choices = sorted((positions[side_key(site)] for site in choices), key=lambda idx: (idx-start)%len(walk))
    current = entrance
    first = None
    for idx, position in enumerate(choices):
        goal = walk[position]
        if idx+1 == len(choices):
            donor = R.Triangulation3.fromIsoSig("eLPkbcdddacbff")
            entrance_port, exit_port = [framed_port(donor.triangle(f), donor.edge(0), table.size(), rng)
                                        for f in (0, 4)]
            table.insertTriangulation(donor)
            join_ports(table, (goal[0].index(), goal[1]), entrance_port, (0,1,2))
            goal = table.tetrahedron(exit_port[0]), exit_port[1]
        assert table.move02(*face_side(current), *face_side(goal))
        active = cross(goal)
        if idx and cross(other(active))[0] != current[0]:
            a, p = active
            m = a.adjacentGluing(p[0])
            active = a.adjacentTetrahedron(p[0]), tuple(m[v] for v in p)
        if idx:
            assert cross(other(active))[0] == current[0]
        if first is None:
            first = active
        current = active
    assert not cuts(table)
    active, frame = first
    bank = cross(entrance)[0]
    local = R.Edge3.edgeNumber[frame[2]][frame[3]]
    passive = bank != active
    if passive:
        m = active.adjacentGluing(frame[0])
        local = R.Edge3.edgeNumber[m[frame[2]]][m[frame[3]]]
    rechecked, ends, _ = active_start(bank, local, passive)
    assert rechecked == active
    return local, passive, ends.index(frame[3])


def recover(table, entrance, header):
    local, passive, gate_bit = header
    a, ends, side = active_start(cross(entrance)[0], local, passive)
    current = a, (*side, ends[1-gate_bit], ends[gate_bit])
    found = []
    while True:
        a, p = current
        next_frame = other(cross(current))
        b, m = a.adjacentTetrahedron(p[0]), a.adjacentGluing(p[0])
        passive_target = cross((b, tuple(m[i] for i in p)))
        assert table.move20(opposite_edge(current))
        if cuts(table):
            found.append(remove_sentinel(table, entrance, passive_target))
            assert not cuts(table)
            return found
        found.append(passive_target)
        current = next_frame


def check(sig, grow, seed):
    table = R.Triangulation3.fromIsoSig(sig)
    rng = Random(seed)
    old_n = table.size()
    source = R.Triangulation3(table)
    ports = {}
    for f in table.triangles():
        bank = f.front()
        for i in range(3):
            ports[f.index(),i] = slot(bank.simplex(), bank.face(), i)
    support = {0}
    base = [table.triangle(0).front().simplex()]
    if grow:
        parent = rng.choice([ports[0,i] for i in range(3)])
        target = rng.choice([p for (f,_),p in ports.items() if f and physical(p) == physical(parent)])
        support.add(face_side(target)[0].index())
        assert table.move02(*face_side(parent), *face_side(target))
        base = [table.tetrahedron(old_n), table.tetrahedron(old_n+1)]
    core = R.Triangulation3(table)
    entrances = {}
    for tet in base:
        for f in range(4):
            if grow and tet.adjacentTetrahedron(f) in base:
                continue
            if not grow and tet.triangle(f).index() != 0:
                continue
            for i in range(3):
                p = slot(tet, f, i)
                entrances.setdefault(physical(p).index(), p)
    # Preserve original physical face and parameter-side identifiers while
    # grouping targets by whichever new daughter actually contains them.
    groups = {}
    selected = {}
    for fid in range(1, source.countTriangles()):
        available = [(i, physical(ports[fid,i]).index()) for i in range(3)
                     if physical(ports[fid,i]).index() in entrances]
        if fid in support or not available or rng.randrange(7) == 0:
            continue
        i, owner = rng.choice(available)
        groups.setdefault(owner, []).append(ports[fid,i])
        selected[fid] = i
    records = [(entrances[e], install(table, entrances[e], group, rng)) for e, group in groups.items()]
    found = []
    for entrance, frame in reversed(records):
        found.extend(recover(table, entrance, frame))
    assert table == core
    expected = {side_key(ports[f,i]) for f,i in selected.items()}
    assert {side_key(p) for p in found} == expected and len(found) == len(expected)
    shared = len({(p[0].index(),p[1][3]) for p, _ in records}) < len(records)
    return len(records), shared, len(found)


if __name__ == "__main__":
    counts = []
    for seed in range(8):
        for grow in (False, True):
            counts.append(check("eLPkbcdddacvow", grow, seed))
    assert any(shared for _, shared, _ in counts)
    print(f"{len(counts)} supports, {sum(n for n, _, _ in counts)} inferred sequence lengths,"
          f" {sum(shared for _, shared, _ in counts)} shared-slot-facet cases,"
          f" {sum(n for _, _, n in counts)} exact terminal sides.")
