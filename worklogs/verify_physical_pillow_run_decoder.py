"""Replay a physical 24-ary predecessor code from an anonymous isoSig."""
from itertools import combinations
import json
import random
from measure_fresh_edge_quartet_chains import pages
from measure_time_ordered_directory import pillow
from verify_fixed_tip_grid_handoffs import seed
from verify_interleaved_two_hub_reset import R


def choose(c, packet, rng):
    choices = {}
    for i in packet:
        for f in range(4):
            first = min((i, f), c.mates[i][f])
            for a, b in combinations([v for v in range(4) if v != f], 2):
                x, = set(range(4)) - {a, b, f}
                for other, tip in pages(c, (i, a, b)):
                    if tip != c.cells[i][x] and first != other:
                        key = tuple(sorted((first, other)))
                        choices.setdefault(key, ((i, a, b), (i, f), other))
    return rng.choice(list(choices.values()))


def undo(t, core):
    banks = {}
    for emb in core.embeddings():
        for j in (0, 1):
            tet = emb.simplex().adjacentTetrahedron(emb.vertices()[j])
            banks[tet.index()] = tet
    assert 1 <= len(banks) <= 4 and t.move20(core)
    candidates = sorted({tet.edge(e).index() for tet in banks.values() for e in range(6)})
    assert len(candidates) <= 24
    return candidates


def run(q, k):
    rng = random.Random(316)
    model = seed(q)
    signatures = [model.regina().isoSig()]
    latest, births = [0], []
    outer = repeated = 0
    quartets = set()
    for depth in range(k):
        axis, first, second = choose(model, latest, rng)
        outer += bool(depth and first[1] >= 2)
        i = pillow(model, axis, first, second, native=True)
        quad = frozenset(model.cells[i])
        repeated += quad in quartets
        quartets.add(quad)
        births.append(i)
        latest = [i, i+1]
        signatures.append(model.regina().isoSig())
    original = model.regina()
    anon = R.Triangulation3.fromIsoSig(signatures[-1])
    iso = original.isIsomorphicTo(anon)
    roots = [(anon.tetrahedron(iso.simpImage(i)),
              R.Edge3.edgeNumber[iso.facetPerm(i)[2]][iso.facetPerm(i)[3]]) for i in births]
    last = roots[-1][0].edge(roots[-1][1]).index()
    code = []
    for i in range(k-1, -1, -1):
        tet, e = roots[i]
        candidates = undo(anon, tet.edge(e))
        assert anon.isoSig() == signatures[i]
        if i:
            old, f = roots[i-1]
            code.append(candidates.index(old.edge(f).index()))
    replay = R.Triangulation3.fromIsoSig(signatures[-1])
    idx = last
    for i in range(k):
        candidates = undo(replay, replay.edge(idx))
        assert replay.isoSig() == signatures[k-i-1]
        if i < k-1:
            idx = candidates[code[i]]
    assert replay.isSphere() and outer and repeated
    return dict(seed=q*q, events=k, final=q*q+2*k, exterior_first_banks=outer,
                repeated_quartets=repeated, maximum_predecessor_ordinal=max(code),
                all_anonymous_reverse_prefixes_verified=True)


if __name__ == '__main__':
    print(json.dumps(run(5, 32), indent=2))
