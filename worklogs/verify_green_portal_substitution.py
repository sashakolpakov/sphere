"""Read all three physical disks of the relative Catalan portal substitutions."""

from verify_multiband_green_paths import disk_regions, matchings


def path_module(order, plus):
    """Join consecutive outer a's and the old parent, routing the inner copy."""
    m = len(order)
    p = m + 1
    assert order[-1] == 1 and m >= 2
    pairs = list(zip(order, (*order[1:], p)))
    # Every (j,i) is the occurrence through handle i of path edge j.
    ar = {v: [] for v in (*order, p)}
    ac = []
    for j, (u, v) in enumerate(pairs):
        ar[u].append((j, u))
        ar[v].append((j, v))
        ac.append(((j, u), (j, v)))

    def a(i):
        return 2 * i - 1

    def b(i):
        return 2 * i

    nc, bc = [], []
    occ = {a(i): v[:] for i, v in ar.items()}
    for i in range(1, m + 1):
        occ[b(i)] = []
    mate = {}
    for j, (u, v) in enumerate(pairs):
        if j not in plus and v != p:
            nc.append(((j, u), (j, v)))
            continue
        tmp = []
        for i in (u, v):
            mark = ("b", j, i)
            own = (j, i)
            if i == p:
                through = m
            elif ar[i][-1] == own:
                through = i
            else:
                through = (i - 2) % m + 1
            occ[b(through)].append(mark)
            mate[mark] = own
            nc.append((mark, own))
            tmp.append(mark)
        bc.append(tuple(tmp))

    neg_order = [a(p), *(k for i in range(m, 0, -1) for k in (b(i), a(i)))]
    for i in range(1, m + 1):
        e = b(i)
        start = neg_order.index(e)
        local = neg_order[start + 1 :] + neg_order[:start]
        around = [v for t in local if t % 2 for v in reversed(occ[t])]
        # Chords meeting one N port arrive in reverse order there. The physical
        # order on the other end of each band reverses this once again.
        occ[e].sort(key=lambda v: around.index(mate[v]))
    pos_order = [*range(2, 2 * m + 1, 2), *(a(i) for i in (*order, p))]
    # Two independent positive chips: the b's form one interval, a's another.
    neutral_ends = {v for k, row in occ.items() if not k % 2 for v in row}
    assert all(x in neutral_ends for pair in bc for x in pair)
    disk_regions(pos_order, occ, bc + ac, 0)
    disk_regions(neg_order, occ, nc, 1)
    assert sum(len(v) for e, v in occ.items() if not e % 2) <= 2 * m
    assert len(occ[a(p)]) == 1
    ports = [
        {u: v for x, y in edges for u, v in ((x, y), (y, x))} for edges in (ac + bc, nc)
    ]
    e_by = {u: k for k, row in occ.items() for u in row}
    for j, (first, second) in enumerate(pairs):
        start = (j, first)
        cur, side, word = start, 0, []
        while True:
            e = e_by[cur]
            if e % 2:
                word.append((1 - 2 * side) * ((e + 1) // 2))
            side = 1 - side
            cur = ports[side][cur]
            if (cur, side) == (start, 0):
                break
        assert word == [first, -second]
    return occ, ac + bc, nc


def run():
    count = 0
    for n in range(1, 9):
        h = 2 * n
        for matching in matchings(0, h):
            top = {u: v for a, b in matching for u, v in ((a, b), (b, a))}
            bot = {(u + 1) % h: (v + 1) % h for u, v in top.items()}
            seq = [0]
            for j in range(h - 1):
                seq.append((top, bot)[j % 2][seq[-1]])
            target = [v + 1 for v in reversed(seq)]
            for parity in (0, 1):
                path_module(target, set(range(parity, h - 1, 2)))
                count += 1
    print("relative disk substitutions checked:", count)


if __name__ == "__main__":
    run()
