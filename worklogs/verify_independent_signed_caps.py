"""Build the open signed maps and fill their mixed rotations by explicit assignments."""
from itertools import permutations, product
from random import Random

from regina import engine as regina
from verify_full_wreath_native_doubling import compose, inverse, triangulation
from verify_incidence_path_splices import cycles
from verify_sector_interval_splices import components
from verify_splicing_crossing_sphere_orders import rows


def open_rows(table):
    retained = []
    for row in zip(*table):
        partial = list(row)
        for plus in (1, 2):
            for minus in (0, 3):
                if partial[plus] is not None and partial[plus] == partial[minus]:
                    partial[plus] = partial[minus] = None
        if any(x is not None for x in partial):
            retained.append(partial)
    columns = sorted({x for row in retained for x in row if x is not None})
    renaming = {x: i for i, x in enumerate(columns)}
    return [[None if x is None else renaming[x] for x in row] for row in retained], len(columns)


def bank(data, n, blue):
    names = (0, 2, 1, 3) if blue else (0, 1, 2, 3)
    h = [None] * (2*n)
    switches = {}
    used = [set() for _ in range(n)]
    for index, row in enumerate(data):
        p0, p1, p2, p3 = (row[k] for k in names)
        for colour, col in enumerate((p0, p1, p2, p3)):
            if col is not None:
                used[col].add(colour)
        if p0 is not None and p1 is not None:
            h[2*p0] = 2*p1
        if p2 is not None and p3 is not None:
            h[2*p3+1] = 2*p2+1
        if p0 is None and p2 is None:
            h[2*p3+1] = 2*p1
            switches[2*p3+1] = ('row', index, (names[0], names[2]))
        if p1 is None and p3 is None:
            h[2*p0] = 2*p2+1
            switches[2*p0] = ('row', index, (names[1], names[3]))
    for i, colours in enumerate(used):
        if 0 not in colours:
            if 2 not in colours:
                h[2*i] = 2*i+1
                switches[2*i] = ('col', i, (names[0], names[2]))
            else:
                h[2*i] = 2*i
        if 3 not in colours:
            if 1 not in colours:
                h[2*i+1] = 2*i
                switches[2*i+1] = ('col', i, (names[1], names[3]))
            else:
                h[2*i+1] = 2*i+1
    assert sorted(h) == list(range(2*n))
    alpha = tuple(i ^ 1 for i in range(2*n))
    labels, verts = components(h, alpha)
    planar = len(cycles(h)) + len(cycles(compose(h, alpha))) == n+2*verts
    return h, switches, labels[::2], planar


def fundamental_group(data, n, red, blue):
    ids = {(flag, l): idx for idx, (flag, l) in enumerate(
        [(0, l) for l in set(red)] + [(1, l) for l in set(blue)])}
    forest = list(range(len(ids)))
    def root(a):
        while a != forest[a]:
            a = forest[a]
        return a
    generators = []
    rank = 0
    for i in range(n):
        a, b = root(ids[0,red[i]]), root(ids[1,blue[i]])
        if a == b:
            generators.append(rank)
            rank += 1
        else:
            generators.append(None)
            forest[b] = a
    connected = len({root(i) for i in range(len(ids))}) == 1
    group = regina.GroupPresentation(rank)
    for row in data:
        rel = regina.GroupExpression()
        for j, sign in ((1,1), (0,-1), (2,1), (3,-1)):
            site = row[j]
            if site is not None and generators[site] is not None:
                rel.addTermLast(generators[site], sign)
        group.addRelation(rel)
    group.simplify()
    return connected, group


def cap(bank_map, markers, data, n):
    h = bank_map[:]
    markers = dict(markers)
    while markers:
        x = next(iter(markers))
        y = h[x]
        while y not in markers:
            y = h[y]
        assert (x ^ y) & 1
        left, right = markers.pop(x), markers.pop(y)
        if left[0] == right[0] == 'row':
            col = n
            n += 1
            for kind, row_id, pair in (left, right):
                for j in pair:
                    data[row_id][j] = col
            h.extend([None, None])
            h[2*col+(x%2)], h[2*col+(y%2)] = h[y], h[x]
            h[x], h[y] = 2*col+(x%2), 2*col+(y%2)
        else:
            if left[0] == right[0] == 'col':
                row = [None]*4
                for kind, col, pair in (left, right):
                    for j in pair:
                        row[j] = col
                data.append(row)
            else:
                (_, row_id, pair), (_, col, other) = (left,right) if left[0]=='row' else (right,left)
                assert set(pair) == set(other)
                for j in pair:
                    data[row_id][j] = col
            h[x], h[y] = h[y], h[x]
    return n


def check(table):
    data, n = open_rows(table)
    if not n:
        return None
    red = bank(data, n, False)
    blue = bank(data, n, True)
    if not red[-1] or not blue[-1]:
        return None
    connected, group = fundamental_group(data, n, red[2], blue[2])
    if not connected:
        return None
    old = [row[:] for row in data]
    new = cap(red[0], red[1], data, n)
    blue_h = blue[0][:] + list(range(2*n, 2*new))
    new = cap(blue_h, blue[1], data, new)
    assert len(data) == new
    assert all(sorted(p) == list(range(new)) for p in zip(*data))
    p0,p1,p2,p3 = map(tuple,zip(*data))
    red_rot = compose(p1,inverse(p0)), compose(p2,inverse(p3))
    blue_rot = compose(p2,inverse(p0)), compose(p1,inverse(p3))
    for (u,v), old_labels in zip((red_rot,blue_rot), (red[2],blue[2])):
        labels, count = components(u,v)
        assert len(cycles(u))+len(cycles(v))+len(cycles(compose(u,v))) == new+2*count
        assert all((labels[i] == labels[j]) == (old_labels[i] == old_labels[j])
                   for i in range(n) for j in range(n))
    r = compose(p3, inverse(p0))
    native = triangulation(rows(*red_rot, r))
    if group.countGenerators() == 0:
        assert native.isSphere()
        success = True
    else:
        assert group.abelianisation() == native.homology()
        if not group.abelianisation().isTrivial():
            assert not native.isSphere()
        success = False
    # Triple coincidence can switch a socket mask, but preserves the signed
    # column counts. Rows of total positive mass two retain even their order.
    def signature(row):
        values = [0]*n
        for j, sign in ((1,1), (0,-1), (2,1), (3,-1)):
            if row[j] is not None:
                values[row[j]] += sign
        return tuple(values)
    recovered, recovered_n = open_rows((p0,p1,p2,p3))
    assert recovered_n == n and len(recovered) == len(old)
    for source, restored in zip(old,recovered):
        assert signature(source) == signature(restored)
        if None not in source:
            assert source == restored
    return success, len(cycles(r)), new-n, len(data)-len(old)


if __name__ == '__main__':
    rng = Random(1701)
    for n in range(1,8):
        stock = list(permutations(range(n)))
        samples = product(stock, repeat=3) if n <= 4 else (
            (rng.choice(stock), rng.choice(stock), rng.choice(stock)) for _ in range(1500))
        active = positive = multirim = neutral_cols = neutral_rows = 0
        for a, q, r in samples:
            result = check((tuple(range(n)),a,q,r))
            if result:
                success, rims, nc, nr = result
                active += 1
                positive += success
                multirim += success and rims > 1
                neutral_cols += nc
                neutral_rows += nr
        print(n, active, positive, multirim, neutral_cols, neutral_rows)
