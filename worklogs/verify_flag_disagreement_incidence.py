"""Check the incidence rank identity and the elimination of degree-two packets.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_flag_disagreement_incidence.py
"""

from collections import Counter
from functools import reduce
from operator import xor
from random import Random

from verify_disagreement_cycles import pairing, rank
from verify_flag_origami_realization import flag_matchings
from verify_residual_flag_actions import forest, inverse, orbits, product, regina


def closure(raw, initial):
    supplied = initial.copy()
    while True:
        before = len(supplied)
        for row in raw:
            if sum(e in supplied for e in row) == 2:
                supplied.update(row)
        if before == len(supplied):
            return supplied


def classify(packet, row_id, kinds):
    """Each row end has three names, including the two ends of a loop."""
    counts = Counter(kinds[row_id[i]] for i in packet)
    return {
        (12, 0, 0): "A",
        (6, 6, 0): "B",
        (0, 12, 0): "C22",
        (0, 9, 3): "C31",
        (0, 0, 12): "D",
    }[counts[0], counts[1], counts[3]]


def modified_circuits(a, u, v, edge_id, rows, binary, supplied):
    """Replace v on the two unsupplied slots on each side of a binary row."""
    w = list(v)
    for j in binary:
        start = rows[j][0]
        for i in (start, v[start]):
            x, y = [z for z in (i, a[i], a[a[i]]) if edge_id[z] not in supplied]
            w[x], w[y] = y, x
    unseen = {i for i, e in enumerate(edge_id) if e not in supplied}
    while unseen:
        walk = [unseen.pop()]
        for i in walk:
            for z in (u[i], w[i]):
                assert edge_id[z] not in supplied
                if z in unseen:
                    unseen.remove(z)
                    walk.append(z)
        yield walk


def check_elimination(d, active_rows, pure_rows, graph_j, forest_j, allowance):
    """Check the basis, nonforest seeds and all-equal class rule of (7)."""
    basis = []
    kept = set()
    for x in range(d):
        column = sum((row.count(x) % 2) << j for j, row in enumerate(pure_rows))
        if rank(basis + [column]) > len(basis):
            basis.append(column)
            kept.add(x)
    assert d - len(kept) <= allowance
    known = set(range(d)) - kept
    known.update(x for j, (x, _) in enumerate(graph_j) if j not in forest_j)
    assert len(known) <= allowance + len(graph_j) - len(forest_j)
    known.update(row[0] for row in active_rows if len(set(row)) == 1)
    while True:
        before = len(known)
        for row in pure_rows:
            missing = [x for x in row if x not in known]
            if len(missing) == 1:
                known.update(missing)
        if before == len(known):
            break
    assert len(known) == d


def rank_three(mat):
    basis = {}
    for row in mat:
        v = [x % 3 for x in row]
        while any(v):
            i = next(j for j, x in enumerate(v) if x)
            if i not in basis:
                basis[i] = [x * v[i] % 3 for x in v]
                break
            v = [(x - v[i] * y) % 3 for x, y in zip(v, basis[i])]
    return len(basis)


def signed(a, u, v, edge_id, edges, rows):
    # Each uv cycle of starts orients all v crossings of its label.
    signs = [0] * len(a)
    for part in edges:
        i = part[0]
        while not signs[i]:
            signs[i] = 1
            signs[v[i]] = -1
            i = u[v[i]]
        assert i == part[0]
    assert all(signs)
    result = []
    for f in rows:
        i = f[0]
        row = [0] * len(edges)
        for j in (i, a[i], a[a[i]]):
            row[edge_id[j]] += signs[j]
        result.append(row)
    return result


def verify(tri):
    a, u, v = flag_matchings(tri)
    b = product(inverse(a), u)
    t = product(inverse(a), v)
    p_id, p_sets = orbits(b, t)
    q_id, packets = orbits(a, b)
    edge_id, edges = orbits(u, v)
    row_id, rows = orbits(a, t)
    n, nv, ne = len(packets), len(p_sets), len(edges)
    assert ne == n + nv
    pp = [(p_id[e[0]], p_id[u[e[0]]]) for e in edges]
    qq = [(q_id[f[0]], q_id[v[f[0]]]) for f in rows]
    raw = [[edge_id[i], edge_id[a[i]], edge_id[a[a[i]]]] for i, *_ in rows]
    matrix = [reduce(xor, (1 << e for e in row)) for row in raw]
    assert rank(matrix) == n + 1
    oriented = signed(a, u, v, edge_id, edges, rows)
    assert rank_three(oriented) == n + 1
    for row, bits in zip(oriented, matrix):
        assert sum((x % 2) << j for j, x in enumerate(row)) == bits
    for i in range(n):
        assert all(
            sum(z * ((s == i) - (t == i)) for z, (s, t) in zip(column, qq)) == 0
            for column in zip(*oriented)
        )
    restricted = pairing(matrix, pp, qq)
    stats = Counter()
    rng = Random(1199)
    masks = range(1 << ne) if ne <= 11 else [rng.getrandbits(ne) for _ in range(250)]
    for mask in masks:
        initial = {i for i in range(ne) if mask >> i & 1}
        k_initial = len(initial) - len(forest(nv, pp, initial)[0])
        supplied = closure(raw, initial)
        forest_p, _ = forest(nv, pp, supplied)
        k = len(supplied) - len(forest_p)
        kinds = [sum(e in supplied for e in row) for row in raw]
        active = [j for j, kind in enumerate(kinds) if kind == 0]
        binary = [j for j, kind in enumerate(kinds) if kind == 1]
        packet_types = [classify(packet, row_id, kinds) for packet in packets]
        counts = Counter(packet_types)
        r = restricted(supplied, active)

        # Discard isolated supplied edges of L and isolated packets of Q_0.
        graph_l = [[e for e in raw[j] if e not in supplied] for j in binary]
        forest_l, labels = forest(ne, graph_l)
        beta_l = len(graph_l) - len(forest_l)
        classes = {labels[e] for e in range(ne) if e not in supplied}
        d = len(classes)
        class_id = {label: i for i, label in enumerate(sorted(classes))}
        x = {e: class_id[labels[e]] for e in range(ne) if e not in supplied}
        _, component = forest(n, qq, active)
        components = {component[qq[j][0]] for j in active}
        q = len(components)
        part_id = {label: d + i for i, label in enumerate(sorted(components))}
        assert d == nv - 1 - len(forest_p) + counts["A"] + q - r

        graph_j = []
        s = 0
        for walk in modified_circuits(a, u, v, edge_id, rows, binary, supplied):
            s += 1
            assert len({x[edge_id[i]] for i in walk}) == 1
            parts = {component[q_id[i]] for i in walk if kinds[row_id[i]] == 0}
            assert len(parts) <= 1
            if parts:
                graph_j.append((x[edge_id[walk[0]]], part_id[parts.pop()]))
        assert s <= beta_l + d
        assert s == len(graph_j) + counts["C22"] + counts["C31"]
        forest_j, labels_j = forest(d + q, graph_j)
        beta_j = len(graph_j) - len(forest_j)

        # Identify packets assigned to a common J component, keeping each D.
        groups = {label: i for i, label in enumerate(sorted(set(labels_j)))}
        next_id = len(groups)
        packet_group = []
        for packet in packets:
            ids = {groups[labels_j[x[edge_id[i]]]] for i in packet if edge_id[i] in x}
            assert len(ids) <= 1
            if ids:
                packet_group.append(ids.pop())
            else:
                packet_group.append(next_id)
                next_id += 1
        assert next_id == len(groups) + counts["D"]
        graph_k = []
        for j, (left, right) in enumerate(qq):
            if kinds[j] == 3:
                graph_k.append((packet_group[left], packet_group[right]))
            else:
                assert packet_group[left] == packet_group[right]
        forest_k, _ = forest(next_id, graph_k)
        assert len(forest_k) == next_id - 1
        beta_k = len(graph_k) - len(forest_k)
        assert beta_k + beta_j + beta_l + d - s == k - r
        assert beta_k >= len(supplied) - len(initial)
        assert beta_j <= k_initial - r

        if len(forest_p) == nv - 1:
            mixed = {component[i] for i, typ in enumerate(packet_types) if typ == "A"}
            active_rows = [[x[e] for e in raw[j]] for j in active]
            pure = {}
            for j, row in zip(active, active_rows):
                part = component[qq[j][0]]
                if part not in mixed:
                    assert pure.setdefault(part, sorted(row)) == sorted(row)
            assert len(pure) == q - len(mixed)
            # Tree hits and rank in characteristic three.
            b_zero = d - (
                ne
                - len(supplied)
                - rank_three([[oriented[i][e] for e in x] for i in binary])
            )
            assert 0 <= b_zero <= d + beta_l - s
            degrees = Counter(j for _, j in graph_j)
            pure_degrees = [degrees[part_id[part]] for part in pure]
            assert set(pure_degrees) <= {1, 3}
            assert pure_degrees.count(1) <= r + b_zero
            assert d + len(groups) <= counts["A"] + 2 * len(mixed) + 2 * k_initial
            if len(initial) == nv - 1 and not k_initial and not mixed:
                assert len(supplied) == ne and not d
                stats["tree closures"] += 1
            if len(initial) - k_initial == nv - 1:
                extra = {next(e for e in x if x[e] == cid) for cid in range(d)}
                known = initial | extra
                pivots = []
                while len(known) < ne:
                    i = next(
                        i
                        for i, row in enumerate(raw)
                        if sum(e not in known for e in row) == 1
                    )
                    e = next(e for e in raw[i] if e not in known)
                    assert abs(oriented[i][e]) == 1
                    pivots.append(i)
                    known.add(e)
                rest = set(range(len(rows))) - set(pivots)
                assert len(forest(n, qq, rest)[0]) == n - 1
                assert len(rest) - n + 1 == k_initial + d
                stats["triangular complements"] += 1
            check_elimination(
                d,
                active_rows,
                list(pure.values()),
                graph_j,
                forest_j,
                counts["A"] + len(mixed),
            )
            stats["connected"] += 1
            stats["pure-B components"] += len(pure)
        stats["checks"] += 1
        stats["positive beta J"] += beta_j > 0
        stats["positive beta K"] += beta_k > 0
        stats["strict"] += beta_k + beta_j < k - r
    return stats


if __name__ == "__main__":
    total = Counter()
    for tri in (
        regina.Example3.threeSphere(),
        regina.Example3.bingsHouse(),
        regina.Example3.simplicialSphere(),
        regina.Example3.poincare(),
        regina.Triangulation3.fromIsoSig("hLLMMkbdedffggabafhjmg"),
    ):
        total.update(verify(tri))
    assert total["pure-B components"] and total["positive beta J"] and total["strict"]
    assert total["tree closures"] and total["triangular complements"]
    print(dict(total))
