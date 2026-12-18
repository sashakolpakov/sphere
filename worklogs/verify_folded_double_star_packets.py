"""Check multiport reduction and contour decoding against the four original rows."""

from itertools import permutations

from verify_two_step_matching_rotation import cycles, inverse, mod_two_rank


def mul(a, b):
    return tuple(a[x] for x in b)


def table(n, orbit):
    p = list(range(n))
    for x, y in zip(orbit, orbit[1:] + orbit[:1]):
        p[x] = y
    return tuple(p)


def restrict(a, slots):
    index = {x: i for i, x in enumerate(slots)}
    result = []
    for x in slots:
        y = a[x]
        while y not in index:
            y = a[y]
        result.append(index[y])
    return tuple(result)


def parts(*ps):
    labels = list(range(len(ps[0])))
    for p in ps:
        for x, y in enumerate(p):
            source, target = labels[x], labels[y]
            if source != target:
                labels = [target if item == source else item for item in labels]
    return len(set(labels))


def count(p):
    return len(cycles(p))


def check(n, black_size, c):
    black = list(range(black_size))
    white = [0] + list(range(black_size, n))
    s = table(n, black)
    u = table(n, white)
    clock = mul(s, inverse(u))
    p = mul(c, inverse(s))
    native = (p, mul(clock, p), mul(s, p), mul(mul(clock, inverse(s)), p))
    rows = [sum(1 << x for x in orbit) for perm in native for orbit in cycles(perm)]
    binary = n - mod_two_rank(rows)
    for page in (s, u):
        if count(page) + count(c) + count(mul(c, inverse(page))) != n + 2 * parts(page, c):
            assert binary > 0
            return False, False

    block = {x: i for i, rot in enumerate(cycles(c)) for x in rot}
    active = {block[x] for x in black}
    keep = [i for i, x in enumerate(white) if block[x] in active]
    pure = {block[x] for x in white}.difference(active)
    rho = restrict(c, white)
    h = restrict(mul(inverse(s), c), white)
    uw = restrict(u, white)
    sigma = mul(rho, inverse(uw))
    theta = mul(h, inverse(uw))
    assert count(rho) + count(sigma) == len(white) + 1
    formal_rank = len(white) - count(sigma) - count(theta) + parts(sigma, theta)
    assert binary == formal_rank - len(pure)
    rho, h, sigma, theta = (restrict(a, keep) for a in (rho, h, sigma, theta))
    components = parts(rho, sigma)
    assert len(keep) - count(sigma) - count(theta) + parts(sigma, theta) == binary + 1 - components
    if binary:
        return True, False
    assert components == parts(rho, h) == 1

    r = restrict(c, black)
    h0 = mul(inverse(restrict(s, black)), r)
    assert count(r) + count(h0) == len(black) + 1
    packets = []
    white_index = {white[w]: i for i, w in enumerate(keep)}
    for b in black:
        slots = [white_index[b]] if b == 0 else []
        y = c[b]
        while y not in black:
            slots.append(white_index[y])
            y = c[y]
        packets.append(slots)
    live = [b for b, slots in enumerate(packets) if slots]
    firsts = [packets[b][0] for b in live]
    for perm, rotation in ((rho, r), (h, h0)):
        assert restrict(perm, firsts) == restrict(rotation, live)
        for slots in packets:
            assert all(perm[x] == y for x, y in zip(slots, slots[1:]))
    zeta = mul(h, inverse(rho))
    assert count(restrict(zeta, firsts)) == 1
    assert all(zeta[x] == sigma[x] == x for x in range(len(keep)) if x not in firsts)
    for a in (rho, sigma):
        reduced = restrict(a, firsts)
        contour = restrict(zeta, firsts)
        assert count(reduced) + count(mul(contour, reduced)) == len(firsts) + 1
    return True, True


if __name__ == '__main__':
    checked = planar = successes = 0
    for size in range(1, 8):
        for left in range(1, size + 1):
            for registration in permutations(range(size)):
                gate, success = check(size, left, registration)
                checked += 1
                planar += gate
                successes += success
    print(f'{checked} four-system charts, {planar} planar gates, {successes} forest certificates.')
