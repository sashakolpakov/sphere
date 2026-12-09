"""Recover fresh-edge events and precedence directly from an unlabelled tetrahedron table."""
from collections import Counter
from itertools import combinations
import json

from route_permutations_on_all_physical_edges import move_with_tip
from verify_interleaved_two_hub_reset import R
from verify_material_chord_reset import cycle_join


def pairs(quartet):
    return {tuple(sorted(e)) for e in combinations(quartet, 2)}


def decode(t):
    quartets = Counter(tuple(sorted(tet.vertex(i).index() for i in range(4)))
                       for tet in t.tetrahedra())
    assert all(len(set(q)) == 4 and count in (1, 2) for q, count in quartets.items())
    seed = {q for q, count in quartets.items() if count == 1}
    known = set().union(*(pairs(q) for q in seed))
    remaining = {q for q, count in quartets.items() if count == 2}
    producer, dependencies, layers = {}, {}, []
    while remaining:
        ready = {}
        for q in remaining:
            missing = pairs(q) - known
            assert missing
            if len(missing) == 1:
                ready[q], = missing
        assert ready and len(set(ready.values())) == len(ready)
        for q in ready:
            dependencies[q] = {producer[e] for e in pairs(q) if e in producer}
        producer.update((output, q) for q, output in ready.items())
        known.update(ready.values())
        remaining.difference_update(ready)
        layers.append(list(ready.values()))
    return seed, dependencies, layers


def trial(two_chains):
    n = 12
    t = cycle_join(n)
    anchors = (0, n) if two_chains else (0,)
    span = n-2 if two_chains else 2*n-2
    for offset in range(2, span+1):
        for start in anchors:
            previous = start+offset-1
            move_with_tip(t, (previous, 0, 2), (start, 2), target=(start+offset, 2))
    assert t.isSphere() and t.size() == 8*n + 2*len(anchors)*(span-1)
    anon = R.Triangulation3.fromIsoSig(t.isoSig())
    seed, deps, layers = decode(anon)
    assert len(seed) == 8*n and len(layers) == span-1
    assert all(len(layer) == len(anchors) for layer in layers)
    assert sorted(map(len, deps.values())) == [0]*len(anchors) + [1]*(len(deps)-len(anchors))
    old = set().union(*(pairs(q) for q in seed))
    degree = Counter(v for edge in old for v in edge)
    assert Counter(degree.values()) == {2*n+2: 4, 6: 2*n}
    sites = {v for v in degree if degree[v] == 6}
    assert all(set(edge) <= sites for layer in layers for edge in layer)
    incident = Counter(v for layer in layers for edge in layer for v in edge)
    assert len([v for v in incident if incident[v] == span-1]) == len(anchors)
    return dict(tetrahedra=anon.size(), events=len(deps), chains=len(anchors),
                initial_quartets=len(seed), recovered_from_isosig=True)


if __name__ == '__main__':
    print(json.dumps([trial(False), trial(True)], indent=2))
