"""Independently check local circuit lengths and chart sizes for moving-hub moves.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_root_moving_circuit_splits.py
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations

from verify_alternating_johansson_pairs import compose, cycles, inverse
from verify_lossless_origami_mergers import cyclic_orbit_size, phase_tables
from verify_pointed_pure_triple_packets import frame, native


def parts(rows):
    back = inverse(rows[0])
    steps = [compose(back, row) for row in rows[1:]]
    remaining = set(range(len(back)))
    groups = []
    while remaining:
        queue = [remaining.pop()]
        for s in queue:
            for step in steps:
                v = step[s]
                if v in remaining:
                    remaining.remove(v)
                    queue.append(v)
        groups.append(frozenset(queue))
    return groups


def topology(rows):
    back = inverse(rows[0])
    return native([compose(back, p) for p in rows[1:]]).isSphere()


def serial(rows, c, a, b, references):
    extended = [list(p) for p in rows]
    for ref in references:
        u, v = len(extended[0]), len(extended[0]) + 1
        for j, row in enumerate(extended):
            if j != c:
                row.extend((u, v) if j == ref else (v, u))
            else:
                row.extend((row[a], row[b]))
                row[a], row[b] = u, v
        a, b = u, v
    return tuple(map(tuple, extended))


def dipole(rows, c, d, a, b):
    u = len(rows[0])
    extended = [list(p) + [u] for p in rows]
    for colour, source in ((c, a), (d, b)):
        p = extended[colour]
        p[source], p[u] = p[u], p[source]
    return tuple(map(tuple, extended))


def cycles_at(rows, c, d, a, b):
    p = compose(inverse(rows[d]), rows[c])
    circuit = [a]
    while p[circuit[-1]] != a:
        circuit.append(p[circuit[-1]])
    return circuit, circuit.index(b) if b in circuit else None


def inherited_components(old, new, colours):
    o = parts([old[c] for c in colours])
    n = parts([new[c] for c in colours])
    old_sites = set(range(len(old[0])))
    return set(o), {h & old_sites for h in n if h & old_sites}


def check():
    counts = Counter()
    for n in range(2, 5):
        for y in phase_tables(n):
            if not cyclic_orbit_size(y):
                continue
            maps, _ = frame(y)
            rows = (tuple(range(n)), *maps)
            if not topology(rows):
                continue
            for c in range(4):
                others = sorted(set(range(4)) - {c})
                for a, b in combinations_with_replacement(range(n), 2):
                    lengths = {j: cycles_at(rows, c, j, a, b) for j in others}
                    for d in others:
                        circuit, dist = lengths[d]
                        if dist is None:
                            continue
                        child = dipole(rows, c, d, a, b)
                        back = compose(inverse(child[d]), child[c])
                        old_length = len(circuit)
                        j = (-dist) % old_length
                        got = sorted(
                            len(s) for s in cycles(back) if set(s) & set(circuit + [n])
                        )
                        assert got == sorted((j + 1, old_length - j))
                        for cols in combinations(range(4), 3):
                            before, after = inherited_components(rows, child, cols)
                            assert before == after
                        assert topology(child)
                        counts["two-dipole"] += 1
                    if a == b:
                        continue
                    if c != 0:
                        child = serial(rows, c, a, b, [0])
                        if topology(child):
                            assert any(
                                lengths[j][1] is not None for j in others if j != 0
                            )
                            for j in others:
                                if j == 0 or lengths[j][1] is not None:
                                    continue
                                assert all(
                                    not {a, b} <= comp
                                    for comp in parts([rows[k] for k in (0, c, j)])
                                )
                            counts["single sphere packet"] += 1
                    for k, l in permutations(others, 2):
                        if lengths[k][1] is None or lengths[l][1] is None:
                            continue
                        child = serial(rows, c, a, b, (k, l))
                        assert topology(child)
                        for j in (k, l):
                            circuit, dist = lengths[j]
                            p = compose(inverse(child[j]), child[c])
                            affected = set(circuit) | set(range(n, n + 4))
                            assert sorted(
                                len(s) for s in cycles(p) if set(s) & affected
                            ) == sorted((dist + 2, len(circuit) - dist + 2))
                        for cols in combinations(range(4), 3):
                            before, after = inherited_components(rows, child, cols)
                            assert before == after
                        counts["serial pair"] += 1
    print(dict(counts))


if __name__ == "__main__":
    check()
