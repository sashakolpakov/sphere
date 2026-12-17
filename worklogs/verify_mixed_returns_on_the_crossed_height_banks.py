"""Check the signed height rimbands, their simultaneous pairings and probes."""

from itertools import product
from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon
from verify_fission_table_with_a_square_root import TABLE
from verify_hidden_full_root_height_clock import build, stock
from verify_primitive_fills_of_the_full_height_root import Components, completion
from verify_reversing_cycle_registrations import cycles, compose, inverse


def skip_zero(c, keep):
    n = len(c)
    rotation = tuple(inverse(tuple(c[i ^ 1] for i in range(n)))) + tuple(n+c[i ^ 3] for i in range(n))
    remaining = [i for i in range(2*n) if keep[i % n]]
    successor = {}
    for i in remaining:
        j = rotation[i]
        while not keep[j % n]:
            j = rotation[(j+n) % (2*n)]
        successor[i] = j
    return successor


def disk_data(successor):
    flags = sorted(successor)
    index = {d: i for i, d in enumerate(flags)}
    disks = [[flags[i] for i in disk] for disk in cycles(tuple(index[successor[t]] for t in flags))]
    owners = {d: i for i, disk in enumerate(disks) for d in disk}
    return disks, owners


def system(pairing, compare_completion=False):
    m = len(pairing)
    b = 2*m+1
    n = 2*b+1
    half = 60*n
    assert all(pairing[pairing[j]] == j != pairing[j] for j in range(m))

    def high(j):
        return m+1+j

    def ref(j):
        return m-1-j

    def dart(square, slot, sheet, second=False):
        return 4*(square*n+sheet)+slot + (half if second else 0)

    def opp(d):
        return (d+half) % (2*half)

    mu = tuple(ref(t) for t in pairing)
    mi = inverse(mu)
    pi = tuple(high(t) for t in mu) + (m,) + tuple(mi)
    phases = stock(pi)
    c, _ = build(phases)
    keep = []
    for square, row in enumerate(TABLE):
        kinds = [None] + list(row)
        if square == 14:
            kinds[2] = (13, "K")
        for _ in range(n):
            for entry in kinds:
                label = entry[0] if isinstance(entry, tuple) else entry
                keep.append(label is not None and label not in (3, 7))
    successor = skip_zero(c, keep)
    if compare_completion:
        assert successor == skip_zero(completion(phases), keep)
    disks, owners = disk_data(successor)
    u = owners[dart(2, 3, 1)]
    v = owners[dart(0, 2, 1)]
    private = [owners[dart(2, 3, 2*t)] for t in range(b)]
    star = set()
    for t, disk in enumerate(private):
        if t <= m:
            arm = dart(1, 2, 2*t)
        else:
            arm = dart(1, 1, 2*high(mu[t-m-1])+1, True)
        assert owners[arm] == v and owners[opp(arm)] == disk
        star.update((arm, opp(arm)))
    flags = sorted(set(successor)-star)
    index = {t: i for i, t in enumerate(flags)}
    rotation = []
    for d in flags:
        x = successor[d]
        while x in star:
            x = successor[opp(x)]
        rotation.append(index[x])
    partner = tuple(index[opp(t)] for t in flags)
    rows = []
    for i in range(m):
        root = ref(mu[i])
        end = mi[root-1] if root else m
        u_row = (dart(2, 3, 2*high(mu[mu[i]])+1), dart(10, 1, 2*end+1, True))
        v_row = (dart(2, 3, 2*ref(i)), dart(10, 1, 2*high(i), True))
        private_rows = []
        for site in (i, high(mu[i])):
            choices = [d for d in disks[u] if d % half // (4*n) == 2 and
                       d % 4 == 1 and owners[opp(d)] == private[site]]
            assert len(choices) == 2
            private_rows.append((choices[0], opp(choices[1])))
        rows.append(tuple(tuple(index[t] for t in row) for row in (*private_rows, u_row, v_row)))
    probes = [(index[dart(0, 2, 2*i+1)], index[dart(0, 2, n-1, True)]) for i in range(m)]
    return tuple(rotation), partner, rows, probes, mu


def face_quotient(rotation, partner):
    """Represent edge chains modulo facial boundaries by deleting a dual forest."""
    faces = list(cycles(compose(rotation, partner)))
    owner = {dart: i for i, face in enumerate(faces) for dart in face}
    dsu = Components(len(faces))
    tree = [[] for _ in faces]
    mask = [0]*len(partner)
    free = 0
    for d, e in enumerate(partner):
        if d > e:
            continue
        x, y = owner[d], owner[e]
        if dsu.unite(x, y):
            tree[x].append((y, d, e))
            tree[y].append((x, e, d))
        else:
            mask[d] = mask[e] = 1 << free
            free += 1
    for root in {dsu.root(i) for i in range(len(faces))}:
        seen, queue, order = {root}, [root], []
        for x in queue:
            for y, d, e in tree[x]:
                if y not in seen:
                    seen.add(y)
                    queue.append(y)
                    order.append((y, d, e))
        for y, d, e in reversed(order):
            value = 0
            for t in faces[y]:
                value ^= mask[t]
            mask[d] = mask[e] = value
    return mask


def rank(vectors):
    basis = {}
    for v in vectors:
        while v:
            k = v.bit_length()
            if k not in basis:
                basis[k] = v
                break
            v ^= basis[k]
    return len(basis)


def interlace(a, b, x, y):
    return (min(a, b) < x < max(a, b)) != (min(a, b) < y < max(a, b))


def verify(pairing, sew=False):
    m = len(pairing)
    rotation, partner, rows, probes, mu = system(pairing, compare_completion=sew)
    disks = list(cycles(rotation))
    owner = {d: i for i, disk in enumerate(disks) for d in disk}
    position = {d: i for disk in disks for i, d in enumerate(disk)}
    mask = face_quotient(rotation, partner)
    signs = tuple(1 if d < e else -1 for d, e in enumerate(partner))

    def arcs(curve):
        return [(partner[d], curve[(i+1) % len(curve)]) for i, d in enumerate(curve)]

    def crossing(x, y):
        result = 0
        for a, b in arcs(x):
            for c, d in arcs(y):
                if owner[a] == owner[c]:
                    result ^= interlace(position[a], position[b], position[c], position[d])
        return result

    for i, (pl, ph, u, v) in enumerate(rows):
        for j, probe in enumerate(probes):
            assert crossing(pl, probe) == (i == j)
            assert crossing(ph, probe) == 0
            assert crossing(u, probe) == ((i < j) != (mu[i] < j))
            t = pairing[j]
            assert crossing(v, probe) == ((i < t) != (mu[i] < t))

    pairs = [(i, t) for i, t in enumerate(pairing) if i < t]
    maximal = 0
    for bits in product((0, 1), repeat=len(pairs)):
        sides = [(z[bit], z[1-bit]) for z, bit in zip(pairs, bits)]
        curves = [curve for a, b in sides for curve in (rows[a][0], rows[b][1], rows[a][3], rows[b][2])]
        total_genus = 2*m+2 - rank(mask[a] ^ mask[b] for a, b in curves)
        fold = [(2*a, 2*(m-1-b)+1) for a, b in sides]
        interlacement = [sum(int(interlace(a, b, c, d)) << j for j, (c, d) in enumerate(fold))
                         for a, b in fold]
        assert rank(interlacement) <= m//2+2-total_genus
        if total_genus == m//2+2:
            assert not any(interlacement)
            maximal += 1
        if sew:
            cut, across, _, _ = cut_normal_ribbon(rotation, partner, signs, curves)
            disks = list(cycles(cut))
            disk_id = {d: i for i, disk in enumerate(disks) for d in disk}
            connected = Components(len(disks))
            for d, e in enumerate(across):
                connected.unite(disk_id[d], disk_id[e])
            chi = len(disks) - len(across)//2 + len(list(cycles(compose(cut, across))))
            assert total_genus == len({connected.root(i) for i in range(len(disks))}) - chi//2
    return maximal


def matchings(n):
    def visit(order):
        try:
            a = order.index(-1)
        except ValueError:
            yield tuple(order)
            return
        for b in range(a+1, n):
            if order[b] == -1:
                order[a], order[b] = b, a
                yield from visit(order)
                order[a] = order[b] = -1
    yield from visit([-1]*n)


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser()
    parser.add_argument("m", type=int, nargs="?", default=6)
    parser.add_argument("--sew", action="store_true")
    parser.add_argument("--sample", type=int)
    args = parser.parse_args()
    if args.m < 2 or args.m % 2:
        raise ValueError("Use a positive even number of addresses")
    source = matchings(args.m)
    if args.sample is not None:
        sequence = list(range(args.m))
        Random(args.sample).shuffle(sequence)
        pairing = [-1]*args.m
        for i, j in zip(sequence[::2], sequence[1::2]):
            pairing[i], pairing[j] = j, i
        source = [tuple(pairing)]
    count = inventory = 0
    for pairing in source:
        count += 1
        inventory += verify(pairing, args.sew) > 0
    print(f"{inventory}/{count} indexed matchings admit a maximal-genus frontier.")
