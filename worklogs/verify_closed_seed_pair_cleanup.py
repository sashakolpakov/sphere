"""Check the relative pair cleanup in actual closed seeded three-spheres."""

from itertools import combinations

import regina

from verify_indexed_closed_seed import indexed_seed


def join_matching(tet, names, opposite, other, other_names, other_opp, translation):
    image = [other_opp if i == opposite else other_names.index(translation[name])
             for i, name in enumerate(names)]
    tet.join(opposite, other, regina.Perm4(*image))


def station_sphere(stations):
    triangulation = regina.Triangulation3()
    sectors = {}
    unpaired = {}
    for i, first in enumerate(stations):
        second = stations[(i + 1) % len(stations)]
        for pole in 'ab':
            for height in 'HV':
                names = (pole, height, first, second)
                tet = triangulation.newTetrahedron()
                sectors[pole, height, i] = tet, names
                for opposite in range(4):
                    face = frozenset(names[:opposite] + names[opposite + 1:])
                    mate = unpaired.pop(face, None)
                    if mate is None:
                        unpaired[face] = tet, names, opposite
                    else:
                        other, other_names, other_opp = mate
                        join_matching(tet, names, opposite, other, other_names,
                                      other_opp, {name: name for name in names})
    assert not unpaired
    return triangulation, sectors


def insert_seed(triangulation, sectors, stations, index, owner=None):
    """Insert at a new target, optionally reusing the same innermost source face."""
    block = indexed_seed(extra_owner=False)
    offset = triangulation.size()
    triangulation.insertTriangulation(block.tri)
    cells = {key: triangulation.tetrahedron(offset + tet.index())
             for key, tet in block.tets.items()}
    owner, target = owner if owner is not None else f'g{index}', f'w{index}'
    translate = {'Z': owner, 'w': target, 'X': f'X{index}', '1': 'V',
                 '2': 'V', 'a': 'a', 'b': 'b'}
    for role, pole, station in [('K', 'a', owner), ('A', 'a', target), ('S', 'b', target)]:
        loc = stations.index(station)
        before, after = (loc - 1) % len(stations), loc
        native, names = sectors[pole, 'V', after if station == owner else before]
        opposite = next(i for i, name in enumerate(names) if name not in (pole, 'V', station))
        other = native.adjacentTetrahedron(opposite)
        gluing = native.adjacentGluing(opposite)
        # A repeated source can have a previous seed on its opposite bank.
        other_names = [None] * 4
        for i, name in enumerate(names):
            other_names[gluing[i]] = name
        attachments = [(native, names, opposite), (other, other_names, gluing[opposite])]
        native.unjoin(opposite)
        for side, (native, names, opposite) in zip('12', attachments):
            key = 'S' + side if role == 'S' else role
            label = block.labels[key]
            face = {pole, side, 'Z' if station == owner else 'w'}
            missing = next(i for i, name in enumerate(label) if name not in face)
            join_matching(cells[key], label, missing, native, names, opposite, translate)
    return cells, block.labels


def named_edge(seed, key, first, second):
    cells, labels = seed
    names = labels[key]
    edge = regina.Edge3.edgeNumber[names.index(first)][names.index(second)]
    return cells[key].edge(edge)


def sector_labels(sectors, seeds):
    labels = {tet.vertex(i).index(): name for tet, names in sectors.values()
              for i, name in enumerate(names)}
    for i, (cells, _) in enumerate(seeds):
        labels[cells['R'].vertex(1).index()] = f'X{i}'
    return labels


def check_records(triangulation, labels, seeds, left, right):
    wanted = {f'X{left}', f'X{right}'}
    ranks = [edge for edge in triangulation.edges()
             if {labels[edge.vertex(i).index()] for i in (0, 1)} == wanted]
    assert len(ranks) == 1 and ranks[0].degree() == 1
    for seed in seeds:
        assert named_edge(seed, 'R', 'Z', 'X').degree() == 1


def build_bank(count):
    stations = [f'g{i}' for i in range(count)] + ['P']
    for i in reversed(range(count)):
        stations.extend((f'w{i}', f'I{i}'))
    triangulation, sectors = station_sphere(stations)
    seeds = [insert_seed(triangulation, sectors, stations, i) for i in range(count)]
    assert triangulation.isSphere()
    return triangulation, seeds, sectors, stations


def remap_live_seed(seed, kept):
    """Transport the six cells of one unopened seed through an old-index to new-tet map."""
    cells, names = seed
    return {key: kept[tet.index()] for key, tet in cells.items()}, names


def write_seed_pair(triangulation, left_seed, right_seed):
    """Write two unopened seeds on one physical rail, using only their six-cell tables.

    Mutate the supplied sphere in place. Return the new rank tetrahedron before
    owner-path compression or the optional bE flip. Other seed slots, the native
    station charts and construction-time vertex numbers are not inputs.
    """
    initial_size = triangulation.size()
    rail = named_edge(left_seed, 'S1', 'b', '1')
    ports = []
    for seed in (left_seed, right_seed):
        cells, names = seed
        assert rail == named_edge(seed, 'S1', 'b', '1')
        face = cells['S1'].triangle(names['S1'].index('w'))
        ports.append(next(i for i, emb in enumerate(rail.embeddings())
                          if emb.simplex().triangle(emb.vertices()[3]) == face))
    assert triangulation.zeroTwoMove(rail, *ports)
    cells, names = left_seed
    pillow = cells['S1'].adjacentTetrahedron(names['S1'].index('w'))
    true_v = cells['R'].vertex(names['R'].index('1')).index()
    opposite_v = next(i for i in range(4) if pillow.vertex(i).index() == true_v)
    assert triangulation.pachner(pillow.triangle(opposite_v))
    for seed in (left_seed, right_seed):
        edge = named_edge(seed, 'S1', 'b', 'X')
        assert edge.degree() == 3 and triangulation.pachner(edge)
        edge = named_edge(seed, 'W', 'X', 'w')
        assert edge.degree() == 2 and triangulation.move20(edge)
    assert triangulation.isValid() and triangulation.size() == initial_size - 3
    rank_tet = cells['R'].adjacentTetrahedron(names['R'].index('Z'))
    other_cells, other_names = right_seed
    assert rank_tet == other_cells['R'].adjacentTetrahedron(other_names['R'].index('Z'))
    return rank_tet


def write_on_common_rail(triangulation, seeds, sectors, left, right):
    write_seed_pair(triangulation, seeds[left], seeds[right])
    assert triangulation.isSphere()
    labels = sector_labels(sectors, seeds)
    check_records(triangulation, labels, seeds, left, right)
    loop = named_edge(seeds[left], 'R', '1', '2')
    assert loop == named_edge(seeds[right], 'R', '1', '2') and loop.degree() == 9
    link = [labels[emb.simplex().vertex(emb.vertices()[2]).index()] for emb in loop.embeddings()]
    expected = [f'X{left}', f'g{left}', 'a', f'w{left}', 'b', f'w{right}',
                'a', f'g{right}', f'X{right}']
    assert any(link == cycle[i:] + cycle[:i] for cycle in (expected, expected[::-1])
               for i in range(9))


def build_clean_pair(count, left, right):
    """Return the closed sphere, seed cells, native sectors and station order before the bE flip."""
    if not 0 <= left < right < count:
        raise ValueError('expected two different seed indices in increasing order')
    result = build_bank(count)
    write_on_common_rail(*result[:3], left, right)
    return result


def check_run(count, left, right):
    triangulation, seeds, sectors, stations = build_clean_pair(count, left, right)
    before_flip = triangulation.size()
    labels = sector_labels(sectors, seeds)
    loop = named_edge(seeds[left], 'R', '1', '2')
    for emb in loop.embeddings():
        tet = emb.simplex()
        names = [labels[tet.vertex(i).index()] for i in range(4)]
        if 'b' in names and f'w{left}' in names:
            assert triangulation.pachner(tet.triangle(names.index(f'w{left}')))
            break
    else:
        raise AssertionError('Missing b-side loop triangle')
    assert triangulation.isSphere() and triangulation.size() == before_flip + 1
    labels = sector_labels(sectors, seeds)
    check_records(triangulation, labels, seeds, left, right)
    edges = {tuple(sorted(labels[edge.vertex(i).index()] for i in (0, 1))): edge
             for edge in triangulation.edges()}
    target_edge = edges[tuple(sorted((f'w{left}', f'w{right}')))]
    assert target_edge.degree() == 3
    rails = [edge for edge in triangulation.edges()
             if {labels[edge.vertex(i).index()] for i in (0, 1)} == {'b', 'V'}]
    assert len(rails) == 2
    runs = set()
    for edge in rails:
        entries = [labels[emb.simplex().vertex(emb.vertices()[2]).index()]
                   for emb in edge.embeddings()]
        runs.add(frozenset(entry for entry in entries if entry.startswith('X')))
    assert runs == {frozenset(f'X{i}' for i in range(left + 1, right)),
                    frozenset(f'X{i}' for i in range(count) if i < left or i > right)}


def noncrossing_matchings(indices):
    if not indices:
        yield ()
        return
    for other in range(1, len(indices), 2):
        for inside in noncrossing_matchings(indices[1:other]):
            for outside in noncrossing_matchings(indices[other + 1:]):
                yield ((indices[0], indices[other]),) + inside + outside


def check_matching(matching):
    tr, seeds, sectors, _ = build_bank(2 * len(matching))
    initial_size = tr.size()
    written = []
    for left, right in matching:
        write_on_common_rail(tr, seeds, sectors, left, right)
        written.append((left, right))
        labels = sector_labels(sectors, seeds)
        for a, b in written:
            check_records(tr, labels, seeds, a, b)
    assert tr.size() == initial_size - 3 * len(matching)


if __name__ == '__main__':
    for left, right in combinations(range(5), 2):
        check_run(5, left, right)
    print('Verified all 10 pairs on the five-seed sphere, including both residual bV runs.')
    matchings = list(noncrossing_matchings(tuple(range(8))))
    assert len(matchings) == 14
    for matching in matchings:
        check_matching(matching)
    print('Verified all 14 complete noncrossing matchings on eight seeds through four writes.')
