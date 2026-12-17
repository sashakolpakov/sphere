"""Check the surface-factor rank against the literal signed slot presentation."""

from itertools import product


def matchings(sites):
    if not sites:
        yield ()
        return
    for j, b in enumerate(sites[1:], 1):
        for rest in matchings(sites[1:j] + sites[j+1:]):
            yield ((sites[0], b),) + rest


def alternating(a, b):
    seen = set()
    for s in range(len(a)):
        if s in seen:
            continue
        word = []
        t = s
        while t not in seen:
            seen.update((t, b[t]))
            word.append(t)
            t = a[b[t]]
        assert t == s
        yield word


def bit_rank(rows):
    basis = {}
    for row in rows:
        while row:
            p = row.bit_length() - 1
            if p not in basis:
                basis[p] = row
                break
            row ^= basis[p]
    return len(basis)


def check_case(tree_rings, pairs, phases):
    e = len(pairs)
    c = [None]*(6*e)
    m = [None]*(6*e)
    side = [None]*(2*e)
    vertex = [None]*(2*e)
    # Tree dart i is paired with i xor 1.
    for v, ring in enumerate(tree_rings):
        for p, i in enumerate(ring):
            vertex[i] = v
            nxt = ring[(p+1) % len(ring)]
            c[3*i] = 3*(i ^ 1)
            c[3*i+1], c[3*nxt+2] = 3*nxt+2, 3*i+1
    # A marked completed band side is absent from the original open local chart.
    band = [None]*(4*e)
    rail = [None]*(4*e)
    marked = set()
    components = [{j} for j in range(len(tree_rings))]
    for h, ((i, j), phase) in enumerate(zip(pairs, phases)):
        side[i], side[j] = h+1, -h-1
        first = next(s for s in components if vertex[i] in s)
        second = next(s for s in components if vertex[j] in s)
        if first != second:
            first.update(second)
            components.remove(second)
        for x in range(3):
            y = (phase-x) % 3
            m[3*i+x], m[3*j+y] = 3*j+y, 3*i+x
        for x in (1, 2):
            y = (phase-x) % 3
            missing = y == 0
            if missing:
                y = phase
            a, b = 2*i+x-1, 2*j+y-1
            band[a], band[b] = b, a
            if missing:
                marked.update((a,b))
    for i in range(2*e):
        for x in (1, 2):
            t = c[3*i+x]
            rail[2*i+x-1] = 2*(t//3) + (t % 3)-1

    words = list(alternating(c, m))
    rows = []
    q = 0
    for w in words:
        q += any(t % 3 == 0 or m[t] % 3 == 0 for t in w)
        mask = 0
        for t in w:
            mask ^= 1 << (abs(side[t//3])-1)
        rows.append(mask)
    native = e-bit_rank(rows)

    surface = e-len(components)+1-q
    assert surface >= 0
    boundaries = list(alternating(rail, band))
    for component in components:
        edges = sum(vertex[i] in component for i, _ in pairs)
        local = [b for b in boundaries if vertex[b[0]//2] in component]
        good = sum(not any(t in marked for t in b) for b in local)
        chi = len(component)-edges+good
        surface += 1 + int(good == len(local)) - chi
    assert native == surface, (tree_rings, pairs, phases, native, surface)
    return native == 0


if __name__ == '__main__':
    for e in range(1, 5):
        path = [(0,)] + [(2*i-1,2*i) for i in range(1,e)] + [(2*e-1,)]
        star = [tuple(range(0,2*e,2))] + [(2*i+1,) for i in range(e)]
        for name, rings in [('path',path),('star',star)]:
            passing_charts = passing_pairings = 0
            for pairs in matchings(tuple(range(2*e))):
                n = sum(check_case(rings, pairs, p) for p in product(range(3), repeat=e))
                passing_charts += n
                passing_pairings += n > 0
            print(name, e, passing_pairings, passing_charts)
