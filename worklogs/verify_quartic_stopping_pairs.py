"""Verify the quartic ports, numerical dihedral path and native pivot stopping sets."""

from verify_quartic_hexagon_registration import Components, classes
from verify_two_rail_involution_path import after, cycles, inverse
from verify_universal_involutive_comparison import first_betti_mod_two


def permutation(size, parts):
    row = list(range(size))
    for part in parts:
        for i, j in zip(part, part[1:] + part[:1]):
            row[i] = j
    return tuple(row)


def build(repeat):
    size = 32 if repeat else 28
    rotations = [(0, 1, 11, 18), (2, 3, 7, 20), (4, 10, 9, 22), (5, 15, 16, 19),
                 (6, 21, 8, 17), (12, 13, 14, 23), (24, 25, 26, 27)]
    idle = [(20, 27), (21, 24), (22, 23), (25, 26)]
    if repeat:
        rotations.append((28, 29, 30, 31))
        idle.extend([(18, 28), (19, 29), (30, 31)])
    else:
        idle.append((18, 19))
    b = [(i, i + 1) for i in range(0, 18, 2)]
    c = [(j + i, j + (i + 1) % 6) for j in range(0, 18, 6) for i in (1, 3, 5)]
    return permutation(size, rotations), permutation(size, b + idle), permutation(size, c + idle)


def open_terminals(chart, ports):
    a, b, c = chart
    back = inverse(a)
    q = after(back, b, a)
    cuts = {v for port in ports for v in port}
    groups = Components(len(a))
    for i in range(len(a)):
        if i not in cuts:
            groups.join(i, c[i])
        if a[i] not in cuts:
            groups.join(i, q[i])
    result = {}
    for j, port in enumerate(ports):
        for k, x in enumerate(port):
            for label, site in [('C', x), ('Q', back[x])]:
                result.setdefault(groups.root(site), set()).add((j, label, k))
    assert len(result) == len({groups.root(i) for i in range(len(a))})
    return {frozenset(path) for path in result.values()}


def connect(prefix, out_pair, tile):
    offset = len(prefix[0])
    rows = [list(f) + [offset + i for i in g] for f, g in zip(prefix, tile)]
    for f in rows[1:]:
        assert f[out_pair[0]] == out_pair[1] and f[offset + 18] == offset + 28
        for x, y in zip(out_pair, (offset + 18, offset + 28)):
            f[x], f[y] = y, x
    return tuple(map(tuple, rows)), (offset + 30, offset + 31)


def check(chart, centres, m):
    a, b, c = chart
    n = len(a)
    assert n == 32 * m - 4 and all(len(z) == 4 for z in cycles(a))
    for row in (b, c):
        assert len(set(classes((a, row)))) == 1
        assert len(cycles(after(inverse(a), row))) == 2 + n // 4
    assert len(cycles(after(c, inverse(a), b, a))) == 2
    common = classes((a, tuple(v if v == c[i] else i for i, v in enumerate(b))))
    assert len(set(common)) == 2 * m + 1
    central, = {common[i] for i in centres}
    seen = set()
    for start in range(n):
        if b[start] == c[start] or start in seen:
            continue
        labels = []
        site = start
        for row in (b, c) * 3:
            assert site not in seen
            seen.add(site)
            labels.append(common[site])
            site = row[site]
        assert site == start and len(set(labels)) == 3 and central in labels
        for i, v in enumerate(labels):
            if v != central:
                j = 1
                while labels[(i + j) % 6] == central:
                    j += 1
                assert j % 2 or v != labels[(i + j) % 6]
    assert len(seen) == 18 * m
    assert first_betti_mod_two((tuple(range(n)), a, b, c)) == 0


if __name__ == '__main__':
    seed, tile = build(False), build(True)
    out_pair = (25, 26)
    states = [{(0, 'C', 0), (0, 'Q', 1)}, {(0, 'C', 1), (0, 'Q', 0)}]
    assert open_terminals(seed, [out_pair]) == set(map(frozenset, states))
    states = [{(0, 'C', 0), (0, 'C', 1)}, {(0, 'Q', 0), (1, 'Q', 0)},
              {(0, 'Q', 1), (1, 'C', 1)}, {(1, 'C', 0), (1, 'Q', 1)}]
    assert open_terminals(tile, [(18, 28), (30, 31)]) == set(map(frozenset, states))
    chart, centres = seed, [25]
    for m in range(1, 13):
        check(chart, centres, m)
        offset = len(chart[0])
        chart, out_pair = connect(chart, out_pair, tile)
        centres.append(offset + 30)
    print('Checked both boundary transition tables and all disjoint stopping pairs on 12 prefixes.')
