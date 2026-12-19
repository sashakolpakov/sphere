"""Verify the reduced words against the native square for unrestricted involutions."""

from regina import engine as regina
from verify_dihedral_packets_with_one_open_return import chi, permutation, square
from verify_three_moved_letters import cycles, inverse, mul, orbit_labels, word_group


def c_pair(p, l):
    r = mul(p, mul(l, p))
    return r, mul(r, mul(l, r))


def plane(a, b):
    return chi(a, b) == 2 and orbit_labels(a, b)[1] == 1


def inv_word(w):
    return [-t for t in reversed(w)]


def reduced(p, l, f, h):
    r, c = c_pair(p, l)
    a = mul(f, l)
    ff = mul(a, c)
    moved = [orb for orb in cycles(f) if h not in orb]
    letter = {i: k + 1 for k, orb in enumerate(moved) for i in orb}
    H = []
    for i in range(len(f)):
        terms = [
            -letter.get(i, 0),
            letter.get(p[i], 0),
            -letter.get(l[p[i]], 0),
            letter.get(r[i], 0),
        ]
        H.append([j for j in terms if j])
    holonomies = []
    omitted = inverse(mul(l, c))[h]
    for orb in cycles(ff):
        if omitted in orb:
            continue
        word = []
        for i in reversed(orb):
            word.extend(H[c[i]])
            word.extend(inv_word(H[i]))
        holonomies.append(word)
    assert len(moved) == len(holonomies)
    return letter, H, holonomies


def seamed(p, l, f, h):
    m = len(f)
    ff = list(f) + [f[h]]
    ff[h] = m
    k, _, zz = square((*p, m), (*l, m), tuple(ff))
    z = list(zz)
    z[m], z[3 * m + 2] = z[3 * m + 2], z[m]
    y = mul(mul(k, k), mul(inverse(z), inverse(k)))
    assert plane(y, z)
    return k, z


def regina_group(n, words):
    grp = regina.GroupPresentation(n)
    for w in words:
        relation = regina.GroupExpression()
        for t in w:
            relation.addTermLast(abs(t) - 1, 1 if t > 0 else -1)
        grp.addRelation(relation)
    grp.simplify()
    return grp


def value(w, assignment, unit):
    result = unit
    for t in w:
        g = assignment[abs(t) - 1]
        result = mul(result, g if t > 0 else inverse(g))
    return result


def certified_solution(p, l, f, h, data, assignment):
    # Build all the original noncommutative letters from a reduced S4 solution.
    letter, H, words = data
    unit = tuple(range(4))
    assert all(value(w, assignment, unit) == unit for w in words)
    n = len(f)
    r, c = c_pair(p, l)
    a_codes, _ = orbit_labels(mul(f, l))
    hh = [value(w, assignment, unit) for w in H]
    s = {a_codes[h]: unit}
    todo = [a_codes[h]]
    while todo:
        a = todo.pop()
        for i, ai in enumerate(a_codes):
            if ai != a:
                continue
            ac = a_codes[c[i]]
            other = mul(mul(hh[c[i]], inverse(hh[i])), s[a])
            if ac in s:
                assert s[ac] == other
            else:
                s[ac] = other
                todo.append(ac)
    u = [assignment[letter[i] - 1] if i in letter else unit for i in range(n)]
    w = [mul(inverse(hh[r[i]]), s[a_codes[r[i]]]) for i in range(n)]
    g = [mul(u[i], w[i]) for i in range(n)]
    ww = [mul(g[i], inverse(g[l[i]])) for i in range(n)]
    b = [mul(inverse(g[i]), ww[p[i]]) for i in range(n)]
    i = r[l[h]]
    gauge = mul(b[i], ww[r[i]])
    letters = [mul(g_i, gauge) for g_i in g] + [unit]
    letters.extend(mul(inverse(gauge), b_i) for b_i in b)
    letters.extend([unit, *ww, unit])
    k, z = seamed(p, l, f, h)
    assert all(mul(letters[i], letters[k[i]]) == letters[z[i]] for i in range(len(k)))


def check(p, l, f, h, solutions=()):
    _, c = c_pair(p, l)
    assert all(plane(a, b) for a, b in ((f, p), (f, l), (mul(f, l), c)))
    data = reduced(p, l, f, h)
    k, z = seamed(p, l, f, h)
    big = word_group(len(k), k, z)
    little = regina_group(len(cycles(f)) - 1, data[2])
    assert str(big.abelianisation()) == str(little.abelianisation())
    if not little.countGenerators():
        assert not big.countGenerators()
    for assignment in solutions:
        certified_solution(p, l, f, h, data, assignment)
    return little


def alternating(n):
    p = tuple((i + (1 if i % 2 else -1)) % n for i in range(n))
    return p, tuple(i ^ 1 for i in range(n))


def main():
    for n in (4, 6, 10, 12, 18):
        p, l = alternating(n)
        f = permutation(n, [list(range(n))])
        check(p, l, f, 0, [()])
    # An open alternating path, including fixed darts of both involutions.
    p = permutation(5, [[0, 1], [2, 3]])
    l = permutation(5, [[1, 2], [3, 4]])
    check(p, l, permutation(5, [list(range(5))]), 0, [()])
    p, l = alternating(6)
    f = permutation(6, [[0, 2], [1, 3, 4, 5]])
    first = (1, 2, 0, 3)
    second = (1, 3, 2, 0)
    assert mul(first, second) != mul(second, first)
    little = check(p, l, f, 1, [(first,)])
    assert str(little.abelianisation()) == "Z_3"
    root = [1, 3, 4, 5, 7, 9, 10, 11]
    joined = permutation(12, [[0, 2], [6, 8], root])
    check(
        (*p, *(i + 6 for i in p)),
        (*l, *(i + 6 for i in l)),
        joined,
        1,
        [(first, second)],
    )
    f = (0, 1, 3, 4, 5, 2)
    c = c_pair(p, l)[1]
    assert plane(f, p) and plane(mul(f, l), c) and not plane(f, l)
    k, z = seamed(p, l, f, 0)
    assert word_group(len(k), k, z).abelianisation().rank() > 0
    print(
        "Checked unrestricted packet lengths, fixed darts, dual necessity and nonabelian transport."
    )


if __name__ == "__main__":
    main()
