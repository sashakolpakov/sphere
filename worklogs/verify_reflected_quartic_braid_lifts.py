"""Binary character and chord certificates for the reflected nine-sheet lifts."""

from itertools import combinations, permutations

from verify_quartic_binary_blocks import compose
from verify_quartic_rail_equation import inv
from verify_schreier_fibre_forests import ct


def product(*words):
    # Free product of C2=<4> and a Klein four group labelled 0,1,2,3 by bits.
    out = []
    for w in words:
        for x in w:
            if out and ((out[-1] == 4) == (x == 4)):
                x ^= out.pop()
            if x:
                out.append(x)
    return tuple(out)


def inverse(w):
    return tuple(reversed(w))


def after(*arrows):
    out = list(enumerate([()] * len(arrows[0])))
    for arrows_at_site in arrows:
        out = [(arrows_at_site[j][0], product(w, arrows_at_site[j][1])) for j, w in out]
    return out


def reverse(arrows):
    out = [None] * len(arrows)
    for i, (j, w) in enumerate(arrows):
        out[j] = i, inverse(w)
    return out


def pairs(n, edges):
    p = list(enumerate([()] * n))
    for i, j, w in edges:
        p[i], p[j] = (j, w), (i, inverse(w))
    return p


def symbolic_data():
    d, e, p = (1,), (2,), (4,)
    b = product(p, e, p)
    a = product(b, d)
    alpha = product(d, b, d)
    pi = product(p, a)
    shift = product(inverse(a), inverse(a))
    fixed_lift = product(inverse(a), inverse(pi), e, d, pi, a)
    v = pairs(9, [(0, 2, product(pi, alpha)), (1, 4, pi),
                  (6, 3, product(alpha, pi, alpha)), (5, 7, product(inverse(a), alpha)),
                  (8, 8, fixed_lift)])
    u = pairs(9, [(1, 6, alpha), (2, 4, alpha)])
    f = [((i + 4) % 9, a if i + 4 < 9 else inverse(a)) for i in range(9)]
    h = after(reverse(f), v)
    assert after(h, h, h) == list(enumerate([()] * 9))
    assert after(v, u, v) == pairs(9, [(0, 1, ()), (3, 4, alpha)])
    hi = reverse(h)
    roles = (after(v, hi), after(v, h), after(hi, v, h), after(hi, v, h, h), v)
    target = [(5 * roles[r][i][0] + (r + 1) % 5, roles[r][i][1])
              for i in range(9) for r in range(5)]
    a0 = [(5 * i + (0, 4, 2, 3, 1)[r], ()) for i in range(9) for r in range(5)]
    successor = [((i + 1) % 45, () if i < 44 else shift) for i in range(45)]
    refl = product(inverse(a), inverse(a), inverse(a), d)
    assert product(refl, refl) == ()
    return u, h, target, a0, successor, refl


def binary_rows(use_sevens):
    u, h, p, a0, successor, refl = symbolic_data()
    switch = list(enumerate([()] * 45))
    for i, (j, w) in enumerate(u):
        switch[5 * i + 1] = 5 * j + 1, w
    if use_sevens:
        i = h[7][0]
        j = 5 * i
        switch[j + 2], switch[j + 3] = switch[j + 3], switch[j + 2]
    a = after(switch, a0)
    middle = after(p, p, reverse(a))
    last = after(middle, p, successor)
    rows = {}
    for i in range(45):
        slots = {}
        for j, w in [(i, ()), p[i], middle[i], last[i]]:
            slots.setdefault(j, set()).symmetric_difference_update([w])
        rows[i] = {j: s for j, s in slots.items() if s}
    return rows, refl


def pivot(rows, rid, col):
    base = rows.pop(rid)
    entry = base.pop(col)
    assert len(entry) == 1
    unit = inverse(next(iter(entry)))
    base = {j: {product(unit, w) for w in s} for j, s in base.items()}
    for row in rows.values():
        if col not in row:
            continue
        occurrence = row.pop(col)
        for j, values in base.items():
            target = row.setdefault(j, set())
            for z in occurrence:
                for w in values:
                    target.symmetric_difference_update([product(z, w)])
            if not target:
                del row[j]


def check_kernel(seven):
    rows, refl = binary_rows(seven)
    prefix = [(1, 38), (25, 27), (0, 0), (21, 13), (27, 1), (2, 2),
              (42, 43), (3, 3), (10, 42), (4, 4), (31, 10), (5, 5)]
    tail_empty = [(26, 23), (6, 6), (30, 18), (8, 7), (17, 8), (9, 41),
                  (12, 12), (13, 14), (15, 15), (36, 33), (16, 16), (33, 17),
                  (19, 21), (14, 24), (11, 28), (35, 37), (18, 29), (40, 31),
                  (23, 32), (24, 35), (44, 20), (22, 9), (28, 11), (34, 36),
                  (43, 25), (32, 39), (38, 26), (39, 22), (7, 34), (20, 30)]
    tail_all = [(6, 6), (30, 18), (8, 7), (17, 8), (9, 41), (12, 12),
                (13, 14), (16, 16), (33, 17), (19, 21), (26, 23), (14, 24),
                (18, 26), (11, 28), (35, 37), (40, 31), (23, 32), (15, 36),
                (22, 22), (28, 35), (44, 20), (24, 29), (38, 9), (36, 11),
                (34, 15), (43, 25), (32, 33), (39, 39), (7, 34), (20, 30)]
    pivots = prefix + (tail_all if seven else tail_empty)
    for rid, col in pivots:
        pivot(rows, rid, col)
    assert set(range(45)) - {j for _, j in pivots} == {19, 40, 44}
    assert {i: set(r) for i, r in rows.items()} == {29: {44}, 37: {44}, 41: {40, 44}}
    assert all({product(w, refl) for w in s} == s for r in rows.values() for s in r.values())


def compatible(chords):
    return not any(a < c < b < d or c < a < d < b
                   for (a, b), (c, d) in combinations(chords, 2))


def face_capacity(i_type, b_type):
    # '*' means the ordinary aligned edge, 0 or 1 means the unique fixed
    # point of P, and None means the corresponding edges are absent.
    chords = []
    for j in (0, 1):
        other = j ^ 1
        cases = []
        if i_type == '*':
            cases.extend([(0, 7, j), (1, 0, other)])
        if i_type == j:
            cases.extend([(0, 7, other), (1, 0, j)])
        if b_type == '*':
            cases.extend([(3, 2, other), (4, 6, other)])
        if b_type == j:
            cases.append((3, 2, j))
        if b_type == other:
            cases.append((4, 6, j))
        for start, end, copy in cases:
            chords.append(tuple(sorted((27 * j + 3 * start + 1, 27 * copy + 3 * end))))
    return max(k for k in range(len(chords) + 1)
               if any(compatible(q) for q in combinations(chords, k)))


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length()
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return len(pivots)


def check_three():
    # All unpunctured row variants imposed together, before choosing a cut.
    m = 3
    u, h, p, a0, rot, _ = symbolic_data()
    count = 0
    for center in range(m):
        alpha = [(center-i) % m for i in range(m)]
        a = [(i+1) % m for i in range(m)]
        d = compose(alpha, a)
        b = compose(inv(a), alpha, a)
        for P in permutations(range(m)):
            idx = tuple(range(m))
            if compose(P, P) != idx or ct(compose(P, d)) != 1:
                continue
            e = compose(P, b, P)
            if compose(e, d) != compose(d, e):
                continue
            actions = {1: d, 2: e, 3: compose(e, d), 4: P}

            def expand(per):
                out = []
                for j in range(m):
                    for dest, w in per:
                        z = j
                        for symbol in w:
                            z = actions[symbol][z]
                        out.append(len(per) * z + dest)
                return out

            fine_u, fine_h, fine_p, first, successor = map(expand, (u, h, p, a0, rot))
            fine_v = compose(inv(fine_h), fine_u, fine_h)
            old_chords = [(3*i+2, 3*j+2) for i, j in enumerate(fine_v) if i < j]
            size = len(fine_h)
            base = list(range(5 * size))
            for i, j in enumerate(fine_u):
                base[5*i+1] = 5*j+1

            def make_rows(what):
                middle = compose(inv(compose(first, what)), fine_p, fine_p)
                end = compose(successor, fine_p, middle)
                return [(1 << i) ^ (1 << fine_p[i]) ^ (1 << middle[i]) ^ (1 << end[i])
                        for i in range(5*size)]

            rows = make_rows(base)
            for i in range(size):
                dest = (fine_h.index(i) + 1) % size
                chord = tuple(sorted((3*i+1, 3*dest)))
                if compatible(old_chords + [chord]):
                    temp = base[:]
                    z = 5 * fine_h[i]
                    temp[z+2], temp[z+3] = z+3, z+2
                    rows += make_rows(temp)
            assert rank(rows) == 5*size-2
            assert list(P) == alpha
            count += 1
    assert count == 3


if __name__ == "__main__":
    for seven in (False, True):
        check_kernel(seven)
    for i in ('*', None, 0, 1):
        for b in ('*', None, 0, 1):
            excess = (1 if i in (0, 1) else 0) + (2 if b in (0, 1) else 0)
            assert face_capacity(i, b) <= 2 + excess
    check_three()
    print("Both universal 42-pivot certificates, all paired-face chord bounds, and m=3 verified.")
