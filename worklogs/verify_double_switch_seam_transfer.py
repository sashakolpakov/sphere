"""A finite seam transfer for every permutation of paired spacer columns."""

from collections import defaultdict
from itertools import permutations

from verify_fission_table_with_a_square_root import right_word
from verify_hidden_full_root_height_clock import build
from verify_primitive_fills_of_the_full_height_root import Components
from verify_reversing_cycle_registrations import cycles, inverse
from verify_simultaneous_mixed_height_squares import cut_returns, planar_joint
from verify_ternary_square_triangle_test import cycle


BANK_ORDER = ((0, "s"), (1, "s"), (0, "t"), (1, "t"))


def data(order, opened=False):
    h = len(order)
    assert sorted(order) == list(range(h))
    m = 2 * h
    partner = [None] * m
    for i, j in enumerate(order):
        partner[i] = h + j
        partner[h + j] = i

    sites = []
    for i in range(m):
        sites.append(("G", i, 0))
        sites.extend((role, i, phase) for role in "QA" for phase in range(3))
    for i in range(m):
        sites.append(("G", m + i, 0))
        sites.extend(("R", i, phase) for phase in range(3))
    index = {site: i for i, site in enumerate(sites)}
    n = len(sites)
    ident = tuple(range(n))
    block = dict(zip("AQR", "QRA"))
    k = []
    move = []
    root = list(ident)
    for role, j, phase in sites:
        if role == "G":
            k.append(index["G", (j + 1) % (2*m), 0])
            move.append(index["G", (j + m) % (2*m), 0])
        else:
            k.append(index[role, j, (phase+1) % 3])
            move.append(index[block[role], j, phase])
    clock = (*ident[1:], 0)
    for i, other in enumerate(partner):
        for phase in (1, 2):
            cycle(root, [index[r, i, phase] for r in "ARQ"])
        cycle(root, [index["Q", i, 0], index["R", other, 0],
                     index["G", (m+i+1) % (2*m), 0],
                     index["G", (other+1) % (2*m), 0]])
    assert right_word(root, root) == right_word(move, inverse(k), clock)
    if opened:
        for site, j in index.items():
            if site[0] == "G":
                k[j] = j
    phases = {"A": right_word(root, inverse(move)), "K": k, "D": root, "B": ident}
    c, _ = build(phases)
    flip = list(range(len(c)))
    for i in range(h):
        for site in [("G", i+1, 0), ("R", partner[i], 0)]:
            start = 4 * (n + index[site])
            flip[start+2], flip[start+3] = start+3, start+2
    c = tuple(flip[c[flip[j]]] for j in range(len(c)))
    ports = {}
    for i in range(m):
        for name, g in [("s", i+1), ("t", m+i+1)]:
            address = index["G", g % (2*m), 0]
            ports[4*(14*n + address)+2] = (i, name)
    return c, index, ports


def bank_labels(c, seams):
    n = len(c)
    uf = Components(2*n)
    for offset, side in ((0, 1), (n, 3)):
        for x in range(n):
            uf.unite(offset+x, offset+c[x])
            if x not in seams and (x ^ side) not in seams:
                uf.unite(offset+x, offset+c[x ^ side])
            if c[x] == x:
                uf.unite(x, n+x)
    tags = defaultdict(set)
    for offset, side in ((0, 1), (n, 3)):
        for b, (which, _) in seams.items():
            for x in (b, b ^ side):
                tags[uf.root(offset+x)].add(which)
                tags[uf.root(offset+c[x ^ side])].add(which)
    assert all(len(s) == 1 for s in tags.values())
    return [{d: next(iter(tags[uf.root(off+d)]))
             for d in range(n) if uf.root(off+d) in tags} for off in (0, n)]


def boundary_state(uf, terminals, marks):
    marked = {uf.root(i) for i in marks}
    roots = {uf.root(i) for i in range(len(uf.parent))}
    names = {}
    partition, bits = [], []
    for terminal in terminals:
        root = uf.root(terminal)
        partition.append(names.setdefault(root, len(names)))
        bits.append(root in marked)
    closed = roots - names.keys()
    return (tuple(partition), tuple(bits)), (len(closed), len(closed & marked))


def tile(c, seams, mode):
    n = len(c)
    ports = {d for d in range(n) if c[d] == d}
    by_name = {name: dart for dart, name in seams.items()}
    terminals = [by_name[name] for name in BANK_ORDER]
    if mode in ("c1", "c3"):
        side = int(mode[1])
        uf = Components(n)
        for j in range(n):
            uf.unite(j, c[j])
            if j not in seams and (j ^ side) not in seams:
                uf.unite(j, j ^ side)
        return boundary_state(uf, terminals+[j ^ side for j in terminals], ports)

    sides = (1, 3) if mode in ("joint", "face") else (int(mode[1]),)
    uf = Components(2*n*len(sides))
    marks, left, right = set(), [], []
    for layer, side in enumerate(sides):
        out = 2*n*layer
        inc = out + n
        for j in range(n):
            if mode != "face" or j not in ports:
                uf.unite(inc+j, out+c[j])
            if j not in seams and (j ^ side) not in seams:
                uf.unite(out+j, inc+(j ^ side))
            if j in ports:
                marks.add(out+j)
        for src, dst in ((inc, out), (out, inc)):
            left.extend(src+j for j in terminals)
            right.extend(dst+(j ^ side) for j in terminals)
    if len(sides) == 2:
        for j in ports:
            uf.unite(j, 2*n+j)
            if mode == "face":
                uf.unite(n+j, 3*n+j)
    return boundary_state(uf, left+right, marks)


def load_state(uf, offset, partition):
    first = {}
    for j, name in enumerate(partition):
        uf.unite(offset+j, first.setdefault(name, offset+j))


def concatenate(first, second):
    (x, a), (y, b) = first, second
    n = len(x)
    h = n // 2
    uf = Components(2*n)
    load_state(uf, 0, x)
    load_state(uf, n, y)
    for i in range(h):
        uf.unite(h+i, n+i)
    marks = [j for j, v in enumerate(a+b) if v]
    return boundary_state(uf, [*range(h), *range(n+h, 2*n)], marks)


def close(state):
    x, a = state
    h = len(x)//2
    uf = Components(len(x))
    load_state(uf, 0, x)
    for j in range(h):
        bank = j % 4
        uf.unite(h+j, j-bank + (bank+1) % 4)
    return boundary_state(uf, [], [j for j, mark in enumerate(a) if mark])[1]


CENSUS = {
    "c1": ((293, 293), (292, 292)), "c3": ((308, 308), (308, 308)),
    "f1": ((300, 293), (298, 292)), "f3": ((330, 308), (330, 308)),
    "joint": ((52, 23), (50, 22)), "face": ((112, 83), (110, 82)),
}


def main():
    c, index, seams = data((0,), opened=True)
    assert sum(1 for _ in cycles(c)) == 946
    assert sum(j == t for j, t in enumerate(c)) == 638
    tags = bank_labels(c, seams)
    for column in (0, 1):
        for phase in range(3):
            darts = [4*index[r, column, phase]+3 for r in "AQR"]
            assert [[side[d] for d in darts] for side in tags] == [[0,1,0], [0,0,1]]
    for mode, (first, delta) in CENSUS.items():
        state, inside = tile(c, seams, mode)
        repeat, hidden = concatenate(state, state)
        assert repeat == state
        assert tuple(a+b for a, b in zip(inside, close(state))) == first
        assert tuple(a+b for a, b in zip(inside, hidden)) == delta
        print(mode, first, delta)
    for l in range(1, 4):
        for order in permutations(range(l)):
            native, _, _ = data(order)
            fixed, rows = cut_returns(native)
            assert len(fixed) == 638*l and planar_joint(rows)
    print("Both rooted chart bank tags and all nine direct permutations verified.")


if __name__ == "__main__":
    main()
