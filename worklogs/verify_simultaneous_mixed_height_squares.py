"""Find and install simultaneous Q_i/R_sigma(i) equality squares in the raw chart."""

from collections import defaultdict
from itertools import product
from random import Random

from verify_private_triple_height_ribbon import build, entries, triple_phases
from verify_primitive_fills_of_the_full_height_root import Components
from verify_reversing_cycle_registrations import cycles, inverse
from verify_ternary_square_triangle_test import cycle


def orbits(*generators):
    names = [-1] * len(generators[0])
    pieces = []
    for root in range(len(names)):
        if names[root] >= 0:
            continue
        j = len(pieces)
        names[root] = j
        queue = [root]
        for x in queue:
            for g in generators:
                y = g[x]
                if names[y] < 0:
                    names[y] = j
                    queue.append(y)
        pieces.append(queue)
    return names, pieces


def cut_returns(c):
    ports = [d for d, t in enumerate(c) if d == t]
    index = {d: i for i, d in enumerate(ports)}
    returns = []
    for mode in (1, 3):
        mate = [i ^ mode for i in range(len(c))]
        face = [c[i] for i in mate]
        _, fragments = orbits(c, mate)
        vertex = orbits(c)[0]
        face_id, walks = orbits(face)
        for fragment in fragments:
            exposed = {face_id[d] for d in fragment if d in index}
            chi = (len({vertex[d] for d in fragment}) - len(fragment) // 2
                   + len({face_id[d] for d in fragment}))
            if len(exposed) != 1 or chi != 2:
                return None
        row = [-1] * len(ports)
        for walk in walks:
            p = [index[d] for d in walk if d in index]
            for x, y in zip(p, p[1:] + p[:1]):
                row[x] = y
        assert -1 not in row
        returns.append(tuple(row))
    return ports, returns


def planar_joint(rows):
    u, v = rows
    ui = inverse(u)
    f = tuple(ui[j] for j in v)
    return (sum(1 for row in (u, v, f) for _ in cycles(row)) - len(u)
            == 2 * len(orbits(u, v)[1]))


def complete(sigma):
    ph = triple_phases(sigma)[1]
    ref = triple_phases(tuple(range(len(sigma))))[1]
    ports_r, (u, v) = cut_returns(build(ref)[0])
    c = build(ph)[0]
    ports, rows = cut_returns(c)
    assert planar_joint((u, v)) and planar_joint(rows)
    rotation = list(inverse(u))
    pred = list(u)
    parts = Components(len(u))
    for i, j in enumerate(rotation):
        parts.unite(i, j)
    choices = list(range(len(u)))
    Random(0).shuffle(choices)
    for i in choices:
        if parts.unite(i, v[i]):
            j = rotation[v[i]]
            a, b = pred[i], pred[j]
            rotation[a], rotation[b] = j, i
            pred[i], pred[j] = b, a
    addr = {0: 0}
    pending = [0]
    originals = (u, v, inverse(u), inverse(v))
    targets = (*rows, *map(inverse, rows))
    for i in pending:
        for r, t in zip(originals, targets):
            j, dst = r[i], t[addr[i]]
            if j not in addr:
                addr[j] = dst
                pending.append(j)
            assert addr[j] == dst
    for i in range(len(ports_r)):
        addr.setdefault(i, i)
    assert len(set(addr.values())) == len(ports)
    E = [ports[addr[i]] for orbit in cycles(rotation) for i in orbit]
    complete_c = list(c)
    cycle(complete_c, E)
    return c, complete_c, E, rows, ph


def face_coordinates(c, mode):
    coords = [None] * len(c)
    for f, boundary in enumerate(cycles(tuple(c[d ^ mode] for d in range(len(c))))):
        for j, d in enumerate(boundary):
            coords[d ^ mode] = (f, j)
    return coords


def raw_rosters(sigma, ph):
    n = 9 * len(sigma)
    table = entries()
    si = inverse(sigma)
    sites = defaultdict(lambda: [[], []])
    for d in range(60 * n):
        kind, phase = table[d // (4 * n), d % 4]
        if kind not in (0, 4, 10, 11, 13):
            continue
        j = d // 4 % n
        if phase:
            j = ph[phase][j]
        if kind in (4, 10, 11):
            j = ph['A'][j]
        role = j // 3 % 3
        if role == 0:
            continue
        sign = (-1 if kind == 11 else 1) * (1 if role == 1 else -1)
        name = j // 9 if role == 1 else si[j // 9]
        sites[name, sign][role - 1].append(d)
    return sites


def interleave(chords1, chords2):
    return any(a < c < b < d or c < a < d < b
               for (a, b) in chords1 for (c, d) in chords2 if a[0] == c[0])


def candidates(sigma, ph, c, E):
    F = [face_coordinates(c, m) for m in (1, 3)]
    cells = [(a[0], b[0]) for a, b in zip(*F)]
    sectors = defaultdict(list)
    for d in E:
        sectors[cells[d]].append(d)
    raw = raw_rosters(sigma, ph)
    options = []
    for i in range(len(sigma)):
        group = []
        for sign in (1, -1):
            for y, z in product(*raw[i, sign]):
                (fy, gy), (fz, gz) = cells[y], cells[z]
                for a, b in product(sectors[fy, gz], sectors[fz, gy]):
                    for order in range(2 if a == b else 1):
                        darts = (a, y, b, z)
                        ties = (order, 0, 1 - order, 0)
                        chords = []
                        for f, pairs in zip(F, (((0, 1), (2, 3)), ((0, 3), (1, 2)))):
                            slots = [(*f[d], t) for d, t in zip(darts, ties)]
                            lines = [tuple(sorted((slots[r], slots[s]))) for r, s in pairs]
                            assert all(a[0] == b[0] for a, b in lines)
                            if interleave(lines[:1], lines[1:]):
                                break
                            chords.append(lines)
                        else:
                            group.append((darts, ties, chords))
        options.append(group)
    return options


def pick_all(options):
    groups = sorted((g for g in options if g), key=len)

    def choose(j, used, sides):
        if j == len(groups):
            return []
        for option in groups[j]:
            darts, _, chords = option
            if used.intersection(darts) or any(interleave(x, y) for x, y in zip(sides, chords)):
                continue
            tail = choose(j + 1, used.union(darts), [x + y for x, y in zip(sides, chords)])
            if tail is not None:
                return [option] + tail
        return None

    return choose(0, set(), [[], []])


def extend(c, chosen, E):
    ext = list(c) + list(range(len(c), len(c) + 4 * len(chosen)))
    inserted = defaultdict(list)
    new_ports = set(E)
    for j, (darts, ties, _) in enumerate(chosen):
        base = len(c) + 4 * j
        new_ports.update((base, base + 2))
        for pos, (d, order) in enumerate(zip(darts, ties)):
            inserted[d].append((order, base + pos))
    for d, after in inserted.items():
        chain = [d] + [x for _, x in sorted(after)]
        for a, b in zip(chain, chain[1:] + [c[d]]):
            ext[a] = b
    for mode in (1, 3):
        m = [d ^ mode for d in range(len(ext))]
        assert len(orbits(ext, m)[1]) == 1
        assert (sum(1 for _ in cycles(ext)) + sum(1 for _ in cycles(tuple(ext[d] for d in m)))
                - len(m) // 2 == 2)
    assert set(next(cc for cc in cycles(ext) if E[0] in cc)) == new_ports
    for i in new_ports:
        ext[i] = i
    return ext


def shortcut(row, old):
    out = []
    for i in range(old):
        j = row[i]
        while j >= old:
            j = row[j]
        out.append(j)
    return tuple(out)


def verify_stock(k):
    p = (k - 1) // 2
    seq = list(range(p))
    Random(42).shuffle(seq)
    sigma = list(range(k))
    for x, y in zip(seq[::2], seq[1::2]):
        a, b = 2 * x + 1, 2 * y + 1
        sigma[a], sigma[b] = b, a
    old_c, c, E, old_rows, ph = complete(sigma)
    opt = candidates(sigma, ph, c, E)
    chosen = pick_all(opt)
    assert chosen is not None and len(chosen) == sum(bool(x) for x in opt)
    ext = extend(c, chosen, E)
    ports, rows = cut_returns(ext)
    assert planar_joint(rows)
    assert all(shortcut(row, len(E)) == base for row, base in zip(rows, old_rows))
    hit = [i for i, g in enumerate(opt) if g]
    print(f'k={k} individually feasible={hit} simultaneously verified={len(chosen)}, '
          f'moving odds={len([i for i in hit if i != sigma[i]])}/{p}')


def verify_crossing():
    k = 9
    sig = (0, 5, 2, 7, 4, 1, 6, 3, 8)
    ph = triple_phases(sig)[1]
    cut = build(ph)[0]
    n = len(ph['K'])
    rho = raw_rosters(sig, ph)
    for selected, expected in (([1], True), ([3], True), ([1, 3], False)):
        ext = list(cut) + list(range(len(cut), len(cut) + 4 * len(selected)))
        for t, i in enumerate(selected):
            y = 4 * (3*n + 9*i + 2) + 1
            z = 4 * (3*n + 9*i + 5) + 3
            a, b = rho[i, -1]
            assert y in a and z in b
            for d, slot in ((y, 1), (z, 3)):
                new = len(cut) + 4*t + slot
                ext[d], ext[new] = new, ext[d]
        _, rows = cut_returns(ext)
        ok = planar_joint(rows)
        assert ok == expected
    print('k=9 crossing mixed-square pair rejected by the joint Euler test')


if __name__ == '__main__':
    for size in (5, 9, 17):
        verify_stock(size)
    verify_crossing()
