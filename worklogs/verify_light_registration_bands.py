"""Check the actual marked boundary circuits used by the registration decoder."""

from collections import Counter
from itertools import permutations, product
from math import gcd
from random import Random

from verify_full_cycle_coset_matchings import binary_basis
from verify_incidence_path_splices import cycles
from verify_residual_circuit_incidence import components, xor_row


def circular(rows):
    return sorted(tuple(row[row.index(min(row)):] + row[:row.index(min(row))]) for row in rows if row)


def boundaries(rotations, pairing):
    next_dart = {x: row[(i + 1) % len(row)] for row in rotations for i, x in enumerate(row)}
    walk = {x: next_dart[pairing[x]] for x in pairing}
    seen = set()
    result = []
    for start in walk:
        if start in seen:
            continue
        x = start
        row = []
        while x not in seen:
            seen.add(x)
            row.append(x)
            x = walk[x]
        result.append(row)
    return result


def inspect(perm, masks):
    m = len(perm)
    k = m // 2
    one, two, three = masks
    base = cycles(perm)
    loc = {d: i for i, row in enumerate(base) for d in row}
    edges = [(loc[2*i], loc[2*i+1]) for i in range(k)]
    if len(set(components(len(base), edges))) > 1:
        return
    rows = [xor_row(row) for mask in (0, one, two, three)
            for row in cycles([j ^ ((mask >> (j//2)) & 1) for j in perm])]
    if len(binary_basis(rows)) != k+1:
        return
    pc = [components(len(base), [e for j, e in enumerate(edges) if mask & (1 << j)])
          for mask in (one, two, one & two)]
    j_edges = {}
    traces = {}
    for j in range(k):
        for z in range(2):
            v = edges[j][z]
            for kind in (0, 1):
                key = kind, pc[2][v]
                j_edges[key] = (2, pc[2][v]), (kind, pc[kind][v])
        a, b = edges[j]
        if (one | two) & (1 << j):
            if pc[2][a] == pc[2][b]:
                continue
            col = 0 if one & (1 << j) else 1
            if three & (1 << j):
                for z, v in enumerate((a, b)):
                    traces.setdefault((col, pc[2][v]), []).append(2*j + z)
        else:
            j_edges[2, j] = (2, pc[2][a]), (2, pc[2][b])
            if three & (1 << j):
                traces[2, j] = [2*j]
    roots = {v: v for edge in j_edges.values() for v in edge}
    def root(v):
        while roots[v] != v:
            v = roots[v]
        return v
    light = []
    heavy_keys = []
    for key in sorted(j_edges, key=lambda e: -len(traces.get(e, []))):
        v, w = map(root, j_edges[key])
        if v != w:
            roots[v] = w
        elif len(traces[key]) > 1:
            heavy_keys.append(key)
        else:
            light.append(key)

    rotations = [[i for i in row if three & (1 << (i // 2))] for row in base]
    ordinary = {i: i ^ 1 for row in rotations for i in row}
    old_faces = boundaries(rotations, ordinary)
    relocated = {i: i for i in ordinary}
    pending = []
    cut_w = set()
    next_id = m
    for key in light:
        x, = traces[key]
        if key[0] == 2:
            cut_w.add(x // 2)
            pending.append((x, x ^ 1))
        else:
            relocated[x] = next_id
            rotations.append([next_id, next_id+1])
            pending.append((x, next_id+1))
            next_id += 2
    upper = {relocated[i]: relocated[j] for i, j in ordinary.items() if i//2 not in cut_w}
    for x, y in pending:
        upper[x], upper[y] = x, y
    faces = boundaries(rotations, upper)
    # Read the heavy charges on the initial faces before reconnecting light bands.
    if len(heavy_keys) == 1:
        endpoints = set(traces[heavy_keys[0]])
        weights = {relocated[x]: int(x in endpoints) - int((x ^ 1) in endpoints)
                   for x in ordinary}
        exponents = [sum(weights.get(i, 0) for i in row) for row in faces]
        assert gcd(*exponents) % 2 == 1
        if len(endpoints) == 2:
            assert gcd(*exponents) == 1
    where = {x: (c, k) for c, row in enumerate(faces) for k, x in enumerate(row)}
    for x, y in pending:
        assert where[x][0] == where[y][0]
        c = where[x][0]
        i, j = sorted([where[x][1], where[y][1]])
        for u, v in pending:
            if where[u][0] == c:
                assert (i < where[u][1] < j) == (i < where[v][1] < j)
        upper[x], upper[y] = y, x
    restored = [[i for i in row if i in ordinary] for row in boundaries(rotations, upper)]
    assert circular(restored) == circular(old_faces)
    return bool(one & two), len(heavy_keys), len(light), any(key[0] < 2 for key in light)


def main():
    counts = Counter()
    rng = Random(9091601)
    for m in (3, 5, 7, 9, 13, 19):
        k = m // 2
        perms = permutations(range(m)) if m <= 5 else (rng.sample(range(m), m) for _ in range(5000))
        for perm in perms:
            masks = (product(range(1 << k), repeat=3) if m <= 5 else
                     [tuple(rng.randrange(1 << k) for _ in range(3))])
            for one, two, three in masks:
                if one & two & ~three:
                    continue
                record = inspect(perm, (one, two, three))
                if record is None:
                    continue
                shared, heavy, light, registrations = record
                counts['full'] += 1
                counts['shared with light bands'] += bool(shared and light)
                counts['light occurrence registrations'] += registrations
                counts['heavy cycle rank positive'] += bool(heavy)
    print(dict(counts))


if __name__ == '__main__':
    main()
