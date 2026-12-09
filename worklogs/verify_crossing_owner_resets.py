"""Check a second ideal reset and its six-face filling across a previous owner split."""

from collections import defaultdict
from itertools import combinations

import regina as R
from verify_closed_seed_pair_cleanup import named_edge, write_seed_pair
from verify_owner_merger_reset import build_reset, reset_existing
from verify_owner_page_fan import copy_seeds, insert_cycle_fan, native_owner_fill
from verify_owner_pair_compression import compress_owner_path


def second_reset(count, first, second, track_native=False, track_caps=False):
    earlier = build_reset(count, *first)
    filled = native_owner_fill(earlier, first[0])
    if track_native:
        for old, tet in earlier['kept'].items():
            names = earlier['labels'][old]
            if len(set(names)) == 4 and not any(name.startswith('X') for name in names):
                filled.tetrahedron(tet.index()).setDescription('|'.join(names))
    if track_caps:
        for tet in earlier['cones']:
            filled.tetrahedron(tet.index()).setDescription('reset-cap')
    source = {}
    for old, tet in earlier['kept'].items():
        names = earlier['labels'][old]
        if 'a' in names and 'H' in names:
            for corner, name in enumerate(names):
                if name.startswith('g'):
                    source[int(name[1:])] = filled.tetrahedron(tet.index()), corner
    old_tip = next((filled.tetrahedron(t.index()), 0) for t in earlier['cones']
                   if t.component().size() > 2)
    seeds = copy_seeds(earlier, filled)
    left, right = second
    write_seed_pair(filled, seeds[left], seeds[right])
    rank = compress_owner_path(filled, seeds[left], seeds[right])
    targets = {q: seed for q, seed in seeds.items() if q not in second}
    sample, cells = next(iter(targets.values()))
    b = sample['S1'], cells['S1'].index('b')
    v = sample['S1'], cells['S1'].index('1')
    a_tet = seeds[left][0]['A']
    w = a_tet.vertex(seeds[left][1]['A'].index('w')).index()

    def vertex(corner):
        return corner[0].vertex(corner[1]).index()

    roles = {w: 'w', vertex(v): 'V', vertex(b): 'b'}
    labels = {t.index(): [roles.get(t.vertex(k).index(), str(t.vertex(k).index())) for k in range(4)]
              for t in filled.tetrahedra()}
    result = reset_existing(filled, rank, 'w', labels)
    kept = result['kept']
    if track_native or track_caps:
        for old, tet in kept.items():
            tet.setDescription(filled.tetrahedron(old).description())
    if track_caps:
        for tet in result['cones']:
            tet.setDescription('reset-cap')

    def carry(corner):
        return kept[corner[0].index()], corner[1]

    source = {index: carry(corner) for index, corner in source.items()}
    targets = {q: ({key: kept[t.index()] for key, t in cells.items()}, names)
               for q, (cells, names) in targets.items()}
    return (result['tri'], targets, source, [vertex(carry(b)), vertex(carry(v)),
            vertex(source[first[0]]), vertex(source[left]), vertex(carry(old_tip))])


def marked_cycles(tri, ids):
    """Enumerate only simple lifts of the fixed six-vertex bypass word."""
    b, v, old, new, m = ids
    word = [b, new, b, old, m, old, b]
    labels = {}
    adjacent = defaultdict(list)
    for face in tri.triangles():
        corners = [face.vertex(i).index() for i in range(3)]
        if corners.count(v) != 1 or len(set(corners)) != 3:
            continue
        at = corners.index(v)
        x, y = (at+1) % 3, (at+2) % 3
        first, last = face.edge(y).index(), face.edge(x).index()
        labels[first], labels[last] = corners[x], corners[y]
        adjacent[first].append((last, face))
        adjacent[last].append((first, face))

    def extend(path, edges):
        if len(path) == len(word):
            if path[0] == path[-1]:
                yield edges
            return
        for nxt, face in adjacent[path[-1]]:
            if labels[nxt] != word[len(path)] or face in edges:
                continue
            if nxt in path and (len(path) < len(word)-1 or nxt != path[0]):
                continue
            yield from extend(path + [nxt], edges + [face])

    seen = set()
    for start in labels:
        if labels[start] == b:
            for faces in extend([start], []):
                key = frozenset(f.index() for f in faces)
                if key not in seen:
                    seen.add(key)
                    yield [(face, [v, word[i], word[i+1]]) for i, face in enumerate(faces)]


def check(count, first, second):
    tri, seeds, source, ids = second_reset(count, first, second)
    assert tri.isValid() and tri.isOrientable()
    components = sorted(tri.triangulateComponents(), key=lambda piece: piece.size(), reverse=True)
    assert components[0].isSolidTorus() and all(piece.isSphere() for piece in components[1:])
    checked = 0
    for position, cycle in enumerate(marked_cycles(tri, ids)):
        filled = insert_cycle_fan(tri, cycle)
        assert filled.size() == tri.size() + 6
        assert filled.isValid() and filled.isOrientable() and filled.isClosed()
        assert all(piece.isSphere() for piece in filled.triangulateComponents())
        readings = {i: filled.tetrahedron(t.index()).vertex(corner).index()
                    for i, (t, corner) in source.items()}
        assert len(set(readings.values())) == count - 2
        assert readings[first[0]] == readings[first[1]] and readings[second[0]] == readings[second[1]]
        rails = set()
        for cells, names in seeds.values():
            seed = {key: filled.tetrahedron(t.index()) for key, t in cells.items()}, names
            rails.update(named_edge(seed, key, 'b', pole).index() for key, pole in [('S1','1'), ('S2','2')])
            assert named_edge(seed, 'R', 'Z', 'X').degree() == 1
        assert len(rails) == 1
        if position == 0:
            # Each open interval of the four used reference positions has one owner rail.
            first_seed = next(iter(seeds.values()))
            sample = filled.tetrahedron(first_seed[0]['S1'].index())
            b, v = (sample.vertex(first_seed[1]['S1'].index(role)).index() for role in ('b', '1'))
            by_owner = defaultdict(set)
            for face in filled.triangles():
                corners = [face.vertex(i).index() for i in range(3)]
                if b not in corners or v not in corners or len(set(corners)) != 3:
                    continue
                for q in seeds:
                    if readings[q] in corners:
                        by_owner[q].add(face.edge(corners.index(readings[q])).index())
            endpoints = sorted(first + second)
            sectors = defaultdict(set)
            for q in seeds:
                sector = sum(x < q for x in endpoints) % 4
                assert len(by_owner[q]) == 1
                sectors[sector].update(by_owner[q])
            assert len(set.union(*sectors.values())) == len(sectors)
        checked += 1
    assert checked > 0
    return checked


if __name__ == '__main__':
    for a, b, c, d in combinations(range(5), 4):
        check(5, (a, c), (b, d))
        check(5, (b, d), (a, c))
    number = check(20, (0, 13), (2, 16))
    print(f'Crossing second reset: {number} marked six-face fillings on the 20-seed carrier.')
    print('Both owner mergers survive, all unused targets share one rail, and the main component is a sphere.')
