"""Check the finite tables in the all-length classification of the binary sphere links."""
from dessin_census import rotate

# The residues of the two long cycles, each with its displacement at period zero.
LONG_A = ((0, 0), (26, 0), (40, 1), (46, 1), (27, 0), (41, 0), (25, -1))
LONG_B = ((10, 0), (28, 0), (45, 1), (32, 1), (36, 2), (37, 2), (31, 1))
SHORT = ((1, 24, 2, 13, 14), (3, 17, 18, 11, 30, 47, 39, 29, 9, 20),
         (4, 19, 16, 7, 34), (5, 33, 44, 42, 35, 6, 23, 21, 8, 15),
         (12,), (22,), (38,), (43,))
FIXED = ((0, 10), (25, 28), (26, 31), (27, 32), (36, 46), (37, 40), (41, 45))


def long_edges(residue):
    """Return oriented edges (dart type, dart type, displacement minus m)."""
    for j, (a, alpha) in enumerate(LONG_A):
        carry, index = divmod(residue - j, 7)
        b, beta = LONG_B[index]
        yield a, b, beta + carry - alpha


def project_long():
    for residue in range(7):
        adj = [set() for _ in range(16)]
        for a, b, shift in long_edges(residue):
            adj[a // 3].add(b // 3)
            adj[b // 3].add(a // 3)
            if residue == 0:
                assert shift == 0
        seen = [0]
        for v in seen:
            seen.extend(w for w in sorted(adj[v]) if w not in seen)
        assert len(seen) >= 5 if residue else set(seen) == {0, 3}
        print(f'Long offset residue {residue}, projected component of triangle 0: {sorted(seen)}')
    types = {(a // 3, b // 3) for a, b, _ in long_edges(0)}
    assert {(8, 10), (9, 10), (8, 9)} <= types
    assert {tuple(sorted((a, b))) for a, b, _ in long_edges(0)} == set(FIXED)


def reversing_pairs(first, second, shift):
    return [(v, second[(shift - j) % len(second)]) for j, v in enumerate(first)]


def involution(pairs):
    u = {}
    for x, y in pairs:
        assert x != y and u.setdefault(x, y) == y and u.setdefault(y, x) == x
    return u


def cube_consistent(u):
    for x in u:
        start = rotate(x, 1)
        z = start
        for step in range(1, 4):
            before = rotate(z, -1)
            if before not in u:
                break
            z = u[before]
            if (z == start) != (step == 3):
                return False
    return True


def translated(values, block):
    return tuple(48 * block + x for x in values)


def width_ten():
    c, d = SHORT[1], SHORT[3]
    for block, other in ((0, d), (1, c), (1, d)):
        fixed = list(FIXED)
        if block:
            fixed.extend((x + 48, y + 48) for x, y in FIXED)
        allowed = []
        for shift in range(10):
            u = involution(fixed + reversing_pairs(c, translated(other, block), shift))
            if cube_consistent(u):
                allowed.append(shift)
        assert allowed == ([] if block else [2, 8])
        print(f'Degree-ten partner at block {block}, first dart {other[0]}: {allowed}')


def force_phase(phase):
    c, d = SHORT[1], SHORT[3]
    u = involution(list(FIXED) + reversing_pairs(c, d, phase))
    forward, backward = {}, {}
    for orbit in SHORT:
        for j, x in enumerate(orbit):
            forward[x] = orbit[(j + 1) % len(orbit)]
            backward[x] = orbit[j - 1]

    def add(pairs):
        extra = involution(pairs)
        assert all(x not in u or u[x] == y for x, y in extra.items())
        fresh = [(x, y) for x, y in extra.items() if x < y and x not in u]
        u.update(extra)
        return sorted(fresh)

    while True:
        pairs = []
        for x, y in u.items():
            if rotate(y, -1) in u:
                z = u[rotate(y, -1)]
                pairs.append((rotate(z, -1), rotate(x, 1)))
        cubic = add(pairs)
        cusp = add([(forward[x], backward[y]) for x, y in u.items() if x in forward])
        if not cubic and not cusp:
            break
        print(f'Phase {phase} adds cubic pairs {cubic} and cusp pairs {cusp}')
    assert set(u) == set(range(48)) and cube_consistent(u)
    return u


def check_link_table():
    """Compare the formula with all local transitions of the reference block and its joining faces."""
    from sphere_link_chain import chain, link

    k = 5
    b, crossing = link(chain((0,) * k))
    order = [x for first in range(0, len(b), 3) for x in (first, b[first], b[b[first]])]
    labels = {x: i for i, x in enumerate(order)}
    frontier = [rotate(labels[crossing[x]], -1) for x in order]

    def verify(orbit):
        assert all(frontier[x] == orbit[(i + 1) % len(orbit)] for i, x in enumerate(orbit))

    for block in range(k):
        for orbit in SHORT:
            verify(translated(orbit, block))
    for spec, step in ((LONG_A, -1), (LONG_B, 1)):
        verify([48 * ((shift + step * period) % k) + dart
                for period in range(k) for dart, shift in spec])
    # The face identifications between blocks change the block index by at most one. Checking modulo five certifies
    # the integer displacements of each successor between consecutive residues.
    for spec, step in ((LONG_A, -1), (LONG_B, 1)):
        shifts = [v for _, v in spec]
        assert all(abs(y - x) <= 1 for x, y in zip(shifts, shifts[1:] + [shifts[0] + step]))
    print('Verified every local cusp transition against the marked block and its joining faces.')


if __name__ == '__main__':
    check_link_table()
    project_long()
    width_ten()
    assert force_phase(2) != force_phase(8)
