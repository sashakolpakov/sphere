"""Recover occupied spokes, check laminar visits, and replace their terminal fans."""
from collections import defaultdict
from random import Random
import regina as R
from iterated_owner_resets import Carrier
from one_sided_hub_refunds import EDGE, write
from one_sided_tree_model import FarStar


def replay(count, seed):
    ranks = list(range(count))
    Random(seed).shuffle(ranks)
    car, tree, model = Carrier.initial(2 * count), set(), FarStar(count)
    sites = {}
    for stage, x in enumerate(ranks):
        path = model.path(x)
        old_slots = [getattr(node, 'incoming_slot', None) for node in path[1:]]
        for pos, slot in enumerate(reversed(old_slots), 2):
            if slot is not None:
                sites[stage, pos] = slot
        car, tree, length, _, _ = write(car, tree, stage, count+x, list(range(stage+1, count)),
                                         [count+y for y in ranks[stage+1:]])
        assert model.write(x) == length == len(old_slots)+2
        model.audit_chains()
    return car, model, sites, ranks


def index_strips(car, model, sites, ranks):
    cells, spokes, visits = {}, defaultdict(set), defaultdict(list)
    for t in car.tri.tetrahedra():
        if not t.description().startswith('one-side|'):
            continue
        stage, bank, near, pos = map(int, t.description().split('|')[1:])
        cells[stage, bank, pos] = t
        if bank == near:
            for c in (2, 3):
                spokes[t.edge(EDGE[1-bank][c]).index()].add(stage)
            label = t.edge(EDGE[2][3]).index()
            visits[label].append((stage, pos))
    slot_to_edge, edge_to_slot = {}, {}
    by_chain = defaultdict(lambda: defaultdict(list))
    for (stage, pos), slot in sites.items():
        cell = cells[stage, 0, pos]
        label = cell.edge(EDGE[2][3]).index()
        assert spokes[label] == {slot[0]}
        assert slot_to_edge.setdefault(slot, label) == label
        assert edge_to_slot.setdefault(label, slot) == slot
        by_chain[model.slot_chain[slot]][stage].append((pos, slot))
    assert set(slot_to_edge) == set(model.slot_chain)
    groups = []
    for root, stages in by_chain.items():
        chain = [root]
        while chain[-1] in model.slot_successor:
            chain.append(model.slot_successor[chain[-1]])
        where = {s:i for i,s in enumerate(chain)}
        terminal = max(stages)
        assert model.chain_minima[root] == ranks[terminal]
        old_ranges = []
        for j, pairs in sorted(stages.items()):
            pairs.sort()
            coords = [where[s] for _,s in pairs]
            assert coords == list(range(min(coords), max(coords)+1))
            assert pairs[-1][0]-pairs[0][0]+1 == len(pairs)
            lo, hi = min(coords), max(coords)
            assert all(b < lo or hi < a or (lo <= a and b <= hi) for a,b in old_ranges)
            old_ranges.append((lo,hi))
        positions = [pos for pos,_ in stages[terminal]]
        assert len(positions) == len(chain)
        near = int(cells[terminal, 0, positions[0]].description().split('|')[3])
        block = [positions[0]]
        for pos in positions[1:]:
            prev = block[-1]
            assert cells[terminal, near, prev].adjacentTetrahedron(2) == cells[terminal, near, pos]
            if cells[terminal, 1-near, prev].adjacentTetrahedron(2) != cells[terminal, 1-near, pos]:
                groups.append((terminal, block))
                block = []
            block.append(pos)
        groups.append((terminal, block))
    for slot, e in slot_to_edge.items():
        birth = slot[0]
        terminal, pos = max(visits[e])
        flanks = [cells[terminal, bank, pos].adjacentTetrahedron(1-bank) for bank in (0,1)]
        assert any(t.description().startswith(f'one-side|{birth}|') for t in flanks)
    return cells, groups, len(slot_to_edge)


def refill(car, cells, groups):
    tri = car.tri
    gone = {cells[stage, bank, pos].index()
            for stage, positions in groups for bank in (0,1) for pos in positions}
    out, boundary = R.Triangulation3(), {}
    kept = {}
    for tet in tri.tetrahedra():
        if tet.index() not in gone:
            new = out.newTetrahedron()
            new.setDescription(tet.description())
            kept[tet.index()] = new
            for f in range(4):
                boundary[tet.index(), f] = new, f
    identity = R.Perm4()
    for stage, positions in groups:
        row = [out.newTetrahedron() for _ in positions]
        for i in range(len(row)-1):
            row[i].join(2, row[i+1], R.Perm4(2,3))
        left, right, centre = [out.newTetrahedron() for _ in range(3)]
        row[0].join(3, centre, identity)
        row[-1].join(2, centre, identity)
        left.join(0, right, R.Perm4(0,1))
        left.join(1, centre, identity)
        right.join(0, centre, identity)
        for i, pos in enumerate(positions):
            for bank in (0,1):
                boundary[cells[stage, bank, pos].index(), 1-bank] = row[i], 1-bank
        for bank, cap in enumerate((left, right)):
            boundary[cells[stage, bank, positions[0]].index(), 3] = cap, 3
            boundary[cells[stage, bank, positions[-1]].index(), 2] = cap, 2
    for (old, f), (new, g) in boundary.items():
        if new.adjacentTetrahedron(g) is not None:
            continue
        t = tri.tetrahedron(old)
        p = t.adjacentGluing(f)
        mate, h = boundary[t.adjacentTetrahedron(f).index(), p[f]]
        assert f == g and p[g] == h
        new.join(g, mate, p)
    assert out.isClosed() and out.isValid()
    car.hubs = []
    car.transport(out, lambda t: kept[t.index()]).audit()
    return out


def check(count, seed):
    car, model, sites, ranks = replay(count, seed)
    cells, groups, maiden = index_strips(car, model, sites, ranks)
    out = refill(car, cells, groups)
    width = sum(len(pos) for _, pos in groups)
    assert width == maiden == sum(model.chain_lengths.values())
    assert out.size() == car.tri.size() - width + 3*len(groups)
    return dict(ranks=ranks, chains=len(model.chain_lengths), terminal_sectors=width,
                uninterrupted_blocks=len(groups), opened_internal=len(groups)-len(model.chain_lengths),
                terminal_sectors_with_maiden_flank=maiden,
                old_tetrahedra=car.tri.size(), new_tetrahedra=out.size())


if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--count', type=int, default=15)
    p.add_argument('--seed', type=int, default=1729)
    args = p.parse_args()
    print(check(args.count, args.seed))
