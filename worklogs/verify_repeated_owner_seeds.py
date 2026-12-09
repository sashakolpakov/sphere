"""Exercise duplicate owner directions and the two signs of the second reset."""

from verify_closed_seed_pair_cleanup import (
    insert_seed, named_edge, remap_live_seed, station_sphere, write_seed_pair,
)
from verify_owner_merger_reset import reset_existing
from verify_owner_pair_compression import compress_owner_path


def build_repeated_bank(groups):
    owners = list(dict.fromkeys(groups))
    stations = [f'g{g}' for g in owners] + ['P']
    for i in reversed(range(len(groups))):
        stations.extend((f'w{i}', f'I{i}'))
    tri, sectors = station_sphere(stations)
    seeds = {i: insert_seed(tri, sectors, stations, i, owner=f'g{g}')
             for i, g in enumerate(groups)}
    reference = {}
    for g in owners:
        tet, names = sectors['a', 'H', stations.index(f'g{g}')]
        reference[g] = tet, names.index(f'g{g}')
        radial = {named_edge(seeds[i], 'R', 'Z', '1').index()
                  for i, label in enumerate(groups) if label == g}
        assert len(radial) == 1
    assert len({named_edge(seed, 'S1', 'b', '1').index() for seed in seeds.values()}) == 1
    assert tri.isValid() and tri.isSphere()
    return tri, seeds, reference


def reset(tri, seeds, reference, left, right, turn, slit):
    first, second = seeds[left], seeds[right]
    other = {i: seed for i, seed in seeds.items() if i not in (left, right)}
    write_seed_pair(tri, first, second)
    rank = compress_owner_path(tri, first, second)
    sample, sample_names = next(iter(other.values()))
    b = sample['S1'].vertex(sample_names['S1'].index('b')).index()
    v = rank.vertex(2).index()
    cells, names = first
    w = cells['A'].vertex(names['A'].index('w')).index()
    roles = {b: 'b', v: 'V', w: 'w'}
    labels = {t.index(): [roles.get(t.vertex(i).index(), str(t.vertex(i).index()))
                          for i in range(4)] for t in tri.tetrahedra()}
    result = reset_existing(tri, rank, 'w', labels, turn, slit)
    kept = result['kept']
    return (result['tri'], {i: remap_live_seed(seed, kept) for i, seed in other.items()},
            {g: (kept[t.index()], k) for g, (t, k) in reference.items()})


def check(second_sign, same_origin, slit):
    groups = [0, 1, 1, 1, 2, 3, 4, 4, 4, 5, 6]
    tri, seeds, reference = build_repeated_bank(groups)
    tri, seeds, reference = reset(tri, seeds, reference, 2, 7, -1, slit)
    main, bubble = sorted(tri.triangulateComponents(), key=lambda p: -p.size())
    assert main.isSolidTorus() and bubble.isSphere()
    second = (1, 3) if same_origin else (1, 6)
    left = named_edge(seeds[second[0]], 'R', 'Z', '1')
    assert left == named_edge(seeds[second[1]], 'R', 'Z', '1')
    tri, seeds, reference = reset(tri, seeds, reference, *second, second_sign, slit)
    assert tri.isValid() and tri.isOrientable()
    main, *bubbles = sorted(tri.triangulateComponents(), key=lambda p: -p.size())
    assert all(bubble.isSphere() for bubble in bubbles)
    owners = {g: t.vertex(k).index() for g, (t, k) in reference.items()}
    assert owners[1] == owners[4] and len(set(owners.values())) == len(owners) - 1
    rails = {i: named_edge(seed, 'S1', 'b', '1').index() for i, seed in seeds.items()}
    if second_sign < 0:
        assert not same_origin and main.isSolidTorus() and len(set(rails.values())) == 1
        return
    if same_origin:
        assert main.isClosed() and main.homology().isZ() and len(set(rails.values())) == 1
        return
    assert main.isSphere()
    assert rails[0] == rails[9] != rails[4] == rails[5]
    sample, names = next(iter(seeds.values()))
    b, v = (sample['S1'].vertex(names['S1'].index(k)).index() for k in ('b', '1'))
    owner_rails = {g: set() for g in set(owners.values())}
    for face in tri.triangles():
        corner = [face.vertex(i).index() for i in range(3)]
        if b not in corner or v not in corner or len(set(corner)) < 3:
            continue
        j = next(i for i in range(3) if corner[i] not in (b, v))
        if corner[j] in owner_rails:
            owner_rails[corner[j]].add(face.edge(j).index())
    assert all(hits == {rails[0]} for hits in owner_rails.values())


if __name__ == '__main__':
    for slit in (0, 1):
        check(+1, False, slit)
        check(-1, False, slit)
        check(+1, True, slit)
    print('Repeated owners share radial edges. Cross-origin + gives a sphere and splits target access.')
    print('Cross-origin - retains the solid torus. Same-origin straddling + is closed with H1 = Z.')
