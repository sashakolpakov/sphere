"""Check the seam Euler and rational cohomology inequalities on explicit splices."""

from fractions import Fraction

from verify_wheel_registration_counts import compose, inverse


def orbits(*rows):
    seen = set()
    components = []
    for i in range(len(rows[0])):
        if i in seen:
            continue
        seen.add(i)
        block = [i]
        for j in block:
            for row in rows:
                if row[j] not in seen:
                    seen.add(row[j])
                    block.append(row[j])
        components.append(block)
    return components


def cycle_on(size, sites):
    result = list(range(size))
    for a, b in zip(sites, sites[1:]+sites[:1]):
        result[a] = b
    return tuple(result)


def first_return(p, marks):
    out = list(range(len(p)))
    for i in marks:
        j = p[i]
        while j not in marks:
            j = p[j]
        out[i] = j
    return tuple(out)


def rational_rank(rows):
    base = {}
    for row in rows:
        v = list(map(Fraction, row))
        for j in range(len(v)):
            if v[j] == 0:
                continue
            if j not in base:
                base[j] = [x/v[j] for x in v]
                break
            coeff = v[j]
            v = [x-coeff*y for x, y in zip(v, base[j])]
    return len(base)


def check(x0, r0, y0, brick_marks, count, seam_order):
    n = len(r0)
    size = count*n

    def copies(row):
        return tuple(n*j+dest for j in range(count) for dest in row)

    x, r, y = map(copies, (x0, r0, y0))
    s = compose(r, compose(inverse(y), x))
    marks = sorted(j*n+p for j in range(count) for p in brick_marks)
    h = cycle_on(size, [marks[j] for j in seam_order])

    for p, q in ((r, x), (s, y)):
        for block in orbits(p, q):
            marked = set(marks).intersection(block)
            assert marked
            for rotation in (p, compose(p, q)):
                assert any(marked <= set(c) for c in orbits(rotation))
        assert len(orbits(p))+len(orbits(q))+len(orbits(compose(p, q))) == size+2*len(orbits(p, q))

    alpha, beta = first_return(r, marks), first_return(s, marks)
    open_r = compose(inverse(alpha), r)
    open_s = compose(inverse(beta), s)
    delta = compose(inverse(alpha), beta)
    xi, eta = compose(h, alpha), compose(h, beta)
    assert compose(open_r, compose(inverse(y), compose(x, inverse(open_s)))) == delta
    r, s = compose(h, r), compose(h, s)
    assert len(orbits(x, r, y, s)) == 1
    c = len(orbits(x, open_r, y, open_s))

    def mark_orbits(*rows):
        return sum(bool(set(block).intersection(marks)) for block in orbits(*rows))

    k = mark_orbits(xi, eta)
    c_delta, c_xi, c_eta = (mark_orbits(p) for p in (delta, xi, eta))
    cycle_rank = c_delta-c-k+1
    twice_genus = len(marks)+2*k-c_xi-c_eta-c_delta
    assert cycle_rank >= 0 and twice_genus >= 0 and twice_genus % 2 == 0
    assert (c_xi, c_eta) == (len(orbits(x, r)), len(orbits(y, s)))

    # Finite rational matrix of the literal square relations on the site edges.
    rows = []
    xi0, yi = inverse(x), inverse(y)
    for i in range(size):
        v = [0]*size
        for index, sign in ((i, 1), (yi[i], -1), (r[yi[i]], 1), (xi0[i], -1)):
            v[index] += sign
        rows.append(v)
    betti = size-rational_rank(rows)-c_xi-c_eta+1
    assert betti >= cycle_rank+twice_genus
    return betti, cycle_rank, twice_genus


if __name__ == '__main__':
    circle4 = (1, 2, 3, 0)
    # A coupled cut diagram with two marked ports per brick.
    one = check((0, 3, 2, 1), circle4, (2, 1, 0, 3), (0, 1), 1, (0,))
    two = check((0, 3, 2, 1), circle4, (2, 1, 0, 3), (0, 1), 2, (0, 2, 1, 3))
    # Three ports; opposite pieces are joined differently in the two original banks.
    three = check((0, 1, 3, 2), tuple(range(4)), (0, 3, 2, 1), (0, 1, 2), 2,
                  (1, 4, 2, 5, 0, 3))
    assert one[1] and two[1] and three[2] == 2
    print('Actual Betti number, incidence cycle rank, twice seam genus:', one, two, three)
