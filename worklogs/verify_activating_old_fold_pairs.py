"""Open each of the six faces of old archive pairs, then recover the new sphere leaves."""

from itertools import combinations
from random import Random

from verify_independent_face_port_geometry import face_choices, join_ports, new_port
from verify_mixed_size_arch_stars import allowable, arch_ports, dual, make_star
from verify_one_vertex_face_port_return import (
    IDENTITY,
    ORDERS,
    Example3,
    Triangulation3,
    components_after,
    plant_arch,
)


def collared(tri, root):
    adjacency = dual(tri)
    folds = []
    for tet in tri.tetrahedra():
        if tet.index() == root:
            continue
        for f in IDENTITY:
            if tet.adjacentTetrahedron(f) != tet:
                continue
            p = tet.adjacentGluing(f)
            if all(p[v] == v for v in IDENTITY if v not in (f, p[f])):
                folds.append(tet.index())
                break
    candidates = {}
    for a, b in combinations(folds, 2):
        parts = components_after(adjacency, a, b)
        if len(parts) != 2:
            continue
        for part in parts:
            near = [v for v in adjacency[a] if v in part]
            far = [v for v in adjacency[b] if v in part]
            if len(near) != 1 or len(far) != 1 or near[0] == far[0]:
                break
            if adjacency[near[0]].count(far[0]) < 2:
                break
        else:
            shore = next(part for part in parts if root not in part)
            candidates[frozenset((a, b))] = frozenset(shore)
    assert len(set().union(*candidates)) == 2 * len(candidates)
    return candidates


def attached(centre, attachments, leaf, twist, rng):
    tri = Triangulation3(centre)
    centre_ports = [new_port(tri, flag) for flag in attachments]
    leaves = []
    for _ in attachments:
        part = Triangulation3(leaf)
        p, frame = new_port(part, face_choices(part, rng)[0])
        leaves.append((tri.size() + p, frame))
        tri.insertTriangulation(part)
    seams = [
        join_ports(tri, a, b, twist) for a, b in zip(centre_ports, leaves, strict=True)
    ]
    sites = [arch_ports(tri, pair, rng) for pair in seams]
    truth = [
        frozenset(plant_arch(tri, bank, edge) for bank, edge in pair) for pair in sites
    ]
    assert tri.isSphere() and tri.countVertices() == 1
    iso = tri.randomiseLabelling(False)
    return (
        tri,
        {frozenset(iso.simpImage(i) for i in pair) for pair in truth},
        [iso.simpImage(i) for i in range(centre.size())],
    )


def main():
    rng = Random(75492)
    tiny = Example3.threeSphere()
    base = Example3.bingsHouse()
    centre, _, prior = make_star(base, [tiny, tiny], rng, ORDERS[0])
    assert set(collared(centre, 0)) == set(prior)
    options = face_choices(centre, rng)
    adjacency = dual(centre)
    old_folds = {i for i, row in adjacency.items() if i in row}
    allowed = [slot for slot in options if allowable(centre, slot, old_folds)]
    groups = []
    for pair in prior:
        slots = [
            slot
            for slot in allowed
            if slot[0] in pair or adjacency[slot[0]][slot[1][3]] in pair
        ]
        assert len(slots) == 6
        groups.append(slots)
    assert len(set(groups[0]) | set(groups[1])) == 12
    checked = 0
    for choice in range(6):
        slots = [group[(choice + j) % 6] for j, group in enumerate(groups)]
        tri, truth, centres = attached(centre, slots, centre, ORDERS[choice], rng)
        for root in centres:
            all_pairs = collared(tri, root)
            maximal = {
                p
                for p, s in all_pairs.items()
                if not any(s < t for t in all_pairs.values())
            }
            assert maximal == truth
            checked += 1
    chain = tiny
    root, tip = 0, 0
    for _ in range(5):
        option = next(
            flag
            for flag in face_choices(chain, rng)
            if flag[0] == tip
            and chain.tetrahedron(tip).adjacentTetrahedron(flag[1][3]).index() == tip
        )
        chain, last_pair, images = attached(chain, [option], tiny, ORDERS[0], rng)
        root = images[root]
        (last_pair,) = last_pair
        tip_side = collared(chain, root)[last_pair]
        adjacency = dual(chain)
        (tip,) = (i for i in tip_side if i in adjacency[i])
    separated = collared(chain, root)
    minimal = [
        side
        for side in separated.values()
        if not any(other < side for other in separated.values())
    ]
    assert len(separated) >= 5 and len(minimal) == 1
    initial_marker = min(minimal[0])
    adjacent = dual(chain)
    old_folds = {i for i, row in adjacent.items() if i in row}
    choices = [
        flag for flag in face_choices(chain, rng) if allowable(chain, flag, old_folds)
    ]
    for twist in ORDERS:
        rng.shuffle(choices)
        tri, truth, centres = attached(chain, choices[:4], tiny, twist, rng)
        marker = centres[initial_marker]
        filtered = {
            pair: side
            for pair, side in collared(tri, centres[root]).items()
            if marker not in pair and marker not in side
        }
        maximal = {
            pair
            for pair, side in filtered.items()
            if not any(side < other for other in filtered.values())
        }
        assert maximal == truth
    print(
        f"One marked chamber resolved {len(separated)} nested old candidates in all six unrestricted star trials."
    )
    print(
        f"Two old collared pairs, every one of their six activators, {checked} centre roots; all true joins recovered."
    )


if __name__ == "__main__":
    main()
