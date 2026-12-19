"""Check the end caps and translation rules in the variable flag marker."""

from collections import Counter

from verify_alternating_flag_marker import A, B, C, I, cycles, insert, mul, triples


def inverse(p):
    out = list(range(len(p)))
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


WIDTH = len(A)
BMOD = mul(inverse(A), B)
PORT = triples(inverse(A), I)
MATE = tuple(C[j] for j in PORT)


def raw(k):
    copies = k+2
    expand = lambda arr: tuple(WIDTH*j+x for j in range(copies) for x in arr)
    cc = list(expand(C))

    def link(j, u, l, v):
        x, y = WIDTH*j+u, WIDTH*l+v
        cc[x], cc[y] = y, x

    for u, v, w in zip(triples(A, 1), PORT, MATE):
        link(0, u, k, v)
        link(0, C[u], 1, w)
        for j in range(1, k):
            link(j, v, j+1, w)
    for u, v, w in zip(triples(A, 0), PORT, MATE):
        link(0, u, k+1, v)
        link(0, C[u], k+1, w)
    return expand(A), expand(B), tuple(cc)


def wword(b, r, compose, invert):
    s = compose(b, compose(r, invert(b)))
    t = compose(invert(b), compose(r, b))
    si = invert(s)
    return compose(compose(si, si), compose(t, compose(r, compose(r, r))))


def finite(k):
    a, b, c = raw(k)
    p = mul(b, c)
    q = 8*k+15
    rows = list(cycles(p))
    big = [row for row in rows if len(row) == q]
    assert len(big) == 2 and any(1 in row for row in big)
    locations = {i for row in big for i in row}
    r = tuple(v if i in locations else i for i, v in enumerate(p))
    modular = mul(inverse(a), b)
    w = wword(modular, r, mul, inverse)
    holes = set(PORT+MATE)
    assert sorted(len(row) for row in rows if holes.intersection(row)) == [2,2,2,2,4,4]
    assert all(c[i] == C[i] for row in rows if holes.intersection(row) for i in row)
    assert all(len(row) <= 9 for row in rows if row not in big)
    cert = next(row for row in big if 10 in row)
    assert (cert.index(11) - cert.index(10)) % q == 4*k+8
    assert triples(modular, 9) == (9, 10, 11)
    moved = [row for row in cycles(w) if len(row)>1]
    assert [row for row in moved if len(row)==3] == [[9,10,11]]
    assert sorted(map(len, moved)) == [3,4,12*k+4,18*k+49]
    return p, w


def compose_voltages(f, g):
    return tuple((d+f[i][0],f[i][1]) for d, i in g)


def invert_voltages(f):
    g = list(f)
    for i, (d, j) in enumerate(f):
        g[j] = (-d, i)
    return tuple(g)


def height_table(f):
    heights = [0]*WIDTH
    circuits = []
    for row in cycles(tuple(v for _, v in f)):
        d = 0
        for i in row:
            heights[i] = d
            d += f[i][0]
        circuits.append((tuple(row), d))
    return heights, circuits


def infinite():
    lift = lambda arr: tuple((0,i) for i in arr)
    c = list(lift(C))
    for x, y in zip(PORT, MATE):
        c[x], c[y] = (1,y), (-1,x)
    p = compose_voltages(lift(B), c)
    _, pc = height_table(p)
    active = {i for row, d in pc if d for i in row}
    r = tuple(v if i in active else (0,i) for i, v in enumerate(p))
    w = wword(lift(BMOD), r, compose_voltages, invert_voltages)
    assert sorted((len(row), d) for row, d in pc if d) == [(2,-1),(2,-1),(2,1),(2,1),(4,-1),(4,1)]
    return p, w


def splice(shorter, longer, voltage, center):
    heights, _ = height_table(voltage)
    relabel = {}
    for i in range(len(longer)):
        cell, role = divmod(i, WIDTH)
        left = center + heights[role]
        if cell < left:
            relabel[i] = i
        elif cell >= left+2:
            relabel[i] = i-2*WIDTH
    assert len(set(relabel.values())) == len(shorter)
    increments, new = [], []
    for row in cycles(longer):
        kept = [relabel[i] for i in row if i in relabel]
        if not kept:
            new.append(len(row))
            continue
        assert all(shorter[x] == y for x,y in zip(kept,kept[1:]+kept[:1]))
        if len(row) != len(kept):
            increments.append((len(kept),len(row)-len(kept)))
    return sorted(increments), Counter(new)


if __name__ == "__main__":
    assert WIDTH == 60 and PORT == (37,44,45) and MATE == (54,59,50)
    small = (A,B,C)
    for j in (1,1,1,1,0):
        small = insert(*small,j)
    assert raw(4) == small
    k0 = 32
    for k in range(2,k0,2):
        finite(k)
    short = finite(k0)
    long = finite(k0+2)
    pinf, winf = infinite()
    heights, wc = height_table(winf)
    assert max(map(abs,heights)) <= 2
    assert sorted((r[0],len(r),d) for r,d in wc if d) == [
        (12,6,-2),(13,6,2),(21,6,2),(22,6,-2),(42,3,-2),(43,3,2)]
    assert all(d or len(r)==1 for r,d in wc)
    for val, finite_map in zip((pinf,winf),short):
        for cell in range(8,k0-7):
            for role, (delta, image) in enumerate(val):
                assert finite_map[WIDTH*cell+role] == WIDTH*(cell+delta)+image
    pchanges, pnew = splice(short[0], long[0], pinf, k0//2)
    wchanges, wnew = splice(short[1], long[1], winf, k0//2)
    assert pchanges == [(8*k0+15,16)]*2 and max(pnew) <= 9
    assert wchanges == [(12*k0+4,24),(18*k0+49,36)] and wnew == {1:60}
    print("Verified the two repeated marker bands, their end pairings, the gap, and the isolated three-cycle.")
