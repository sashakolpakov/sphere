"""Check the separate orders, joined order and free-mother returns for repeated chords."""

from itertools import product
from random import Random

from verify_alternating_paired_products import back, literal, read
from verify_arbitrary_paired_chords import path_rows
from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm


def rotations(pairs):
    n = 4 * len(pairs)
    p = perm(n, *pairs)
    m = perm(n, *(edge for a, b, c, d in pairs for edge in ((a, b), (c, d))))
    q = perm(n, *(edge for a, b, c, d in pairs for edge in ((a, d), (b, c))))
    return p, m, q


def start_at(cycle, t):
    j = cycle.index(t)
    return cycle[j:] + cycle[:j]


def words(pairs):
    p, _, _ = rotations(pairs)
    letters = [0] * len(p)
    for i, (a, b, c, d) in enumerate(pairs, 1):
        letters[a] = letters[c] = -i
        letters[b] = letters[d] = i
    d = mul(p, perm(len(p), list(range(len(p)))))
    rows = list(orbits(d))
    star = next(cycle for cycle in rows if p[0] in cycle)
    rows.remove(star)
    rows.insert(0, start_at(star, p[0]))
    return [[letters[t] for t in row] for row in rows]


def returns(word, transports):
    """First returns from the generator arrows. Arrow numbers are type-major."""
    n = len(transports[0])
    ends = []
    records = []
    for s in range(n):
        row = []
        for a in word:
            i = abs(a) - 1
            if a < 0:
                s = inv(transports[i])[s]
            row.append((1 if a > 0 else -1) * (n * i + s + 1))
            if a > 0:
                s = transports[i][s]
        ends.append(s)
        records.append(row)
    return tuple(ends), [[a for s in c for a in records[s]] for c in orbits(ends)]


def canonical(rows):
    return sorted(min(c[j:] + c[:j] for j in range(len(c))) for c in rows)


def blocks(*gens):
    return {frozenset(c) for c in orbits(*gens)}


def check_labels(lifted, d, q, red_rows, ordinary, n):
    """Check (5) and (6) in S3, including nontrivial solutions."""
    faces = list(orbits(mul(q, d)))
    sector = {t: i for i, face in enumerate(faces) for t in face}
    red_count = arrow_count = 0
    for values in product(range(6), repeat=len(lifted)):
        if literal(red_rows, values):
            red_count += 1
            # Take unrelated initial factors on the different copies.
            jumps = [0] * len(d)
            for (p, _, u, _), a in zip(lifted, values, strict=True):
                jumps[p], jumps[u] = a, back[a]
            m = []
            for t in range(len(d)):
                if t % (len(d) // n) == 0:
                    value = (1 + t // (len(d) // n)) % 6
                value = read((value, jumps[t]))
                m.append(value)
            for face in faces:
                assert len({m[t] for t in face}) == 1
            arrows = []
            for p, w, u, v in lifted:
                a = read((m[p], back[m[v]]))
                assert a == read((m[u], back[m[w]]))
                arrows.append(a)
            assert literal(ordinary, arrows)
        if literal(ordinary, values):
            arrow_count += 1
            at = [0] * len(d)
            for (p, w, u, v), a in zip(lifted, values, strict=True):
                at[w] = at[v] = a
                at[p] = at[u] = back[a]
            g = {0: 0}
            while len(g) < len(faces):
                old = len(g)
                for t in range(len(d)):
                    if sector[q[t]] in g:
                        g.setdefault(sector[t], read((g[sector[q[t]]], at[t])))
                assert len(g) > old
            for t in range(len(d)):
                assert g[sector[t]] == read((g[sector[q[t]]], at[t]))
            z = [read((g[sector[u]], back[g[sector[p]]])) for p, _, u, _ in lifted]
            assert literal(red_rows, z)
    assert arrow_count == red_count * 6 ** (n - 1)
    return red_count


def check(pairs, transports, *, labels=False, components=True):
    k = len(pairs)
    n = len(transports[0])
    width = 4 * k
    size = width * n
    assert len(transports) == k
    order = perm(n, list(range(n)))
    lifted = []
    for (p, w, u, v), a in zip(pairs, transports, strict=True):
        for s, t in enumerate(a):
            lifted.append((width * s + p, width * t + w, width * s + u, width * t + v))
    p, m, q = rotations(lifted)
    h0 = perm(size, *(list(range(i, i + width)) for i in range(0, size, width)))
    d0 = mul(p, h0)
    d1 = mul(p, perm(size, list(range(size))))
    names = [0] * size
    for i, (a, b, c, d) in enumerate(lifted, 1):
        names[a] = names[c] = -i
        names[b] = names[d] = i
    actual = [[names[t] for t in c] for c in orbits(d0)]
    transport_words = [returns(w, transports) for w in words(pairs)]
    star = transport_words[0][0]
    ordinary = [row for _, rows in transport_words for row in rows]
    assert canonical(actual) == canonical(ordinary)
    assert cycles(d1) == len(ordinary) - cycles(star) + cycles(mul(star, order))
    # Compare the action at the actual cut, not just its cycle type.
    for s in range(n):
        t = width * s + width - 1
        u = d1[t]
        while u % width != width - 1:
            u = d1[u]
        assert u // width == star[order[s]]
    parts = blocks(*transports)
    passed_count = cycles(d1) == k * n + 1
    if components:
        classes = {
            frozenset(width * i + j for i in c for j in range(width)) for c in parts
        }
        assert blocks(q, d0) == blocks(m, d0) == classes
        plane = cycles(d0) == (k - 1) * n + 2 * len(parts)
        prefix = cycles(star) + cycles(mul(star, order)) == n + 1
        assert passed_count == (plane and prefix and blocks(star) == parts)
        if passed_count:
            assert star == inv(perm(n, *(sorted(c) for c in parts)))
    if labels:
        assert len(blocks(q, d0)) == 1 and len(ordinary) == (k - 1) * n + 2
        red = [(a, c) for a, _, c, _ in lifted]
        blue = [(b, d) for _, b, _, d in lifted]
        return passed_count, check_labels(
            lifted, d0, q, path_rows(red, blue), ordinary, n
        )
    return passed_count


def main():
    # Two independent pairs. The distinguished return reads a then b.
    plain = [(0, 2, 1, 3), (4, 6, 5, 7)]
    assert words(plain)[0] == [1, -1, 1, 2, -2, 2]
    a, b = perm(3, (0, 1)), perm(3, (1, 2))
    assert check(plain, (a, b), labels=True) == (True, 1)
    assert not check(plain, (b, a))
    # The seam prefix is correct, but the separate chart has positive Euler defect.
    l = perm(3, (0, 1, 2))
    assert not check(plain, (l, l))
    # One red equation reads across a chord on a different sheet.
    triangular = [(0, 4, 2, 5), (6, 1, 7, 3)]
    assert check(triangular, (a, l), labels=True) == (True, 1)
    # Fail the group test alone. Nontrivial labels check inverses in the formulas.
    cross = [(0, 1, 2, 3)]
    assert check(cross, (l,), labels=True, components=False) == (True, 4)
    double = cross + [(4, 5, 6, 7)]
    assert check(double, ((0,), (0,)), labels=True, components=False) == (True, 16)
    # Several orbits, including singleton parts and two nested nonsingletons.
    p = perm(9, (0, 6, 8), (1, 3, 5))
    assert check(plain, (inv(p), perm(9)))
    assert not check(plain, (perm(4, (0, 2), (1, 3)), perm(4)))
    rng = Random(6432)
    for n in (2, 5, 8, 13):
        for _ in range(10):
            transports = [tuple(rng.sample(range(n), n)) for _ in plain]
            check(plain, transports)
            check(triangular, transports)
    print(
        "Verified first returns, reversed cut order, orbit partitions and S3 potentials."
    )


if __name__ == "__main__":
    main()
