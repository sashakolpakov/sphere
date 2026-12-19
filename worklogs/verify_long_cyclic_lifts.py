"""Verify the common cyclic lift of the two passing matching extensions."""

from collections import Counter
from itertools import product

from verify_uniform_reset_doubly_cubic import cycles, set_cycle


def perm(n, *lists):
    values = list(range(n))
    for entries in lists:
        set_cycle(values, list(entries))
    return tuple(values)


def compose(*perms):
    result = tuple(range(len(perms[0])))
    for f in reversed(perms):
        result = tuple(f[i] for i in result)
    return result


def inverse(f):
    inv = [0] * len(f)
    for i, j in enumerate(f):
        inv[j] = i
    return tuple(inv)


def orbits(*perms):
    remaining = set(range(len(perms[0])))
    result = []
    while remaining:
        todo = [min(remaining)]
        remaining.remove(todo[0])
        for i in todo:
            for f in perms:
                if f[i] in remaining:
                    remaining.remove(f[i])
                    todo.append(f[i])
        result.append(frozenset(todo))
    return result


def pairs(m):
    return [(i, j) for i, j in enumerate(m) if i < j]


def signed_sites(m, positive_values):
    assert len(pairs(m)) == len(positive_values)
    values = [0] * len(m)
    for (i, j), value in zip(pairs(m), positive_values):
        values[i], values[j] = value, -value
    return values


z = perm(14, (0, 1, 2), (3, 4, 5), (6, 7, 8), (9, 10, 11), (12, 13))
y = perm(14, (0, 5), (1, 4), (2, 13), (3, 7), (8, 10), (9, 11))
b = perm(14, (1, 6), (2, 9), (4, 12), (5, 10), (7, 11), (8, 13))
c = perm(14, (1, 12), (2, 10), (4, 6), (5, 11), (7, 9), (8, 13))
eta = [int(i == 0) - int(i == 5) for i in range(14)]
volt = (
    signed_sites(b, [1, 2, 0, 1, 1, -1]),
    signed_sites(c, [-1, 0, 0, -1, -1, -1]),
)
raw_rows = (
    [(1, 5, -2), (2, -4), (3, -6, -4), (4, -5), (5, -2, -6), (6, -3, 1)],
    [(1, -6, -2), (2, -4), (3, 5, -4), (4, -5), (5, -2, -6), (6, -1, 3)],
)


def reduced(word):
    result = []
    for x in word:
        if result and result[-1] == -x:
            result.pop()
        else:
            result.append(x)
    return result


def substitute(word, replacements):
    return reduced(v for u in word for v in replacements.get(u, [u]))


def check_words(m, words, shifts):
    letters = signed_sites(m, range(1, 7))
    rows = []
    for i, j in pairs(m):
        row = (letters[i], letters[z[j]], -letters[z[i]])
        rows.append(tuple(x for x in row if x))
        assert shifts[i] + shifts[z[j]] - shifts[z[i]] == eta[m[z[i]]]
    assert rows == words
    assert [eta[m[z[i]]] for i, _ in pairs(m)] == [0, 1, 0, 0, 0, 0]

    # Delete the charged row and carry out Tietze substitutions in free words.
    rows = rows[:1] + rows[2:]
    # The charged row reads b d^-1 before adding the inverse of t.
    charge = list(words[1])
    remaining = set(range(1, 7))
    while rows:
        choices = [
            (len(row), idx, pos, x)
            for idx, row in enumerate(rows)
            for pos, x in enumerate(row)
            if sum(abs(y) == abs(x) for y in row) == 1
        ]
        _, idx, pos, x = min(choices)
        remaining.remove(abs(x))
        row = rows.pop(idx)
        tail = list(row[pos + 1 :]) + list(row[:pos])
        inv = [-v for v in reversed(tail)]
        replacements = {x: inv, -x: tail}

        rows = [substitute(word, replacements) for word in rows]
        charge = substitute(charge, replacements)
    assert len(charge) == 1 and remaining == {abs(charge[0])}


def lift(f, shifts, p):
    return tuple(
        p * f[i] + (k + shifts[i]) % p for i in range(len(f)) for k in range(p)
    )


def check_pair(y1, z1, b1, c1, p):
    for m in (b1, c1):
        assert compose(m, z1, m) == compose(y1, m, z1)
    assert len(orbits(y1, z1)) == 1
    assert sum(len(cycles(x)) for x in (y1, z1, compose(y1, z1))) == len(y1) + 2
    assert {i for i, j in enumerate(b1) if i == j} == {
        i for i, j in enumerate(c1) if i == j
    }
    h = compose(b1, c1)
    t = compose(b1, y1, b1)
    beta = compose(t, inverse(h), t)
    assert compose(z1, h, inverse(z1)) == compose(beta, h)
    moved = {i for i, j in enumerate(h) if i != j}
    td, zd = {t[i] for i in moved}, {z1[i] for i in moved}
    lengths = sorted(len(w) for w in cycles(h) if len(w) > 1)
    assert lengths == [2 * p, 2 * p, 3 * p, 3 * p]
    assert len(moved & td & zd) == 2 * p
    active = moved | td | zd
    parts = [part for part in orbits(h, beta) if part & active]
    assert len(parts) == 5 and all(part <= active for part in parts)
    # Independent Euler evaluation of twice the comparison defect.
    assert 3 * (len(moved) - len(lengths)) - 2 * len(active) + 2 * len(parts) == 2 * (
        p - 1
    )


def with_marker(y1, z1, b1, c1):
    n = len(z1)
    extra = tuple(range(n, n + 4))
    new_z = list(z1 + extra)
    new_z[0] = extra[0]
    new_z[n:] = [*extra[1:], z1[0]]
    return y1 + extra, tuple(new_z), b1 + extra, c1 + extra


def check_marker(y1, z1):
    n = len(z1)
    r = compose(*([z1] * 36))
    seven = {i for i in range(n) if r[i] != i}
    assert len(seven) == 7
    assert len([i for i in seven if y1[i] not in seven]) == 3
    t = compose(y1, r, y1)
    words = {"R": r, "r": inverse(r), "T": t}
    three = compose(*(words[ch] for ch in "RRRTrTRRRTT"))
    moved = {i for i in range(n) if three[i] != i}
    assert len(moved) == 3 and moved & seven and moved - seven
    assert (n - len(cycles(y1))) % 2 == 0 and (n - len(cycles(z1))) % 2 == 1


def check_disjoint_table():
    # Include a singleton and cycles on which s and its inverse differ.
    s = perm(10, (1, 4, 9), (2, 8, 6, 7), (3, 5))
    si = inverse(s)
    n = len(s)

    def at(u, i):
        return u * n + i

    y1 = list(lift(y, [0] * 14, n))
    z1 = lift(z, [0] * 14, n)
    for i in range(n):
        y1[at(0, i)], y1[at(5, s[i])] = at(5, s[i]), at(0, i)
    found = set()
    orbs = cycles(s)
    for bits in product((0, 1), repeat=len(orbs)):
        choice = {i: bit for bit, orb in zip(bits, orbs) for i in orb}
        m = list(range(n * 14))
        for i in range(n):
            a, bx, cx = at(2, si[i]), at(5, i), at(7, i)
            links = [(at(8, i), at(13, si[i]))]
            if choice[i]:
                links.extend(
                    [
                        (at(6, i), at(1, si[i])),
                        (at(12, i), at(4, i)),
                        (a, at(9, s[i])),
                        (bx, at(10, s[i])),
                        (cx, at(11, s[i])),
                    ]
                )
            else:
                links.extend(
                    [
                        (at(6, i), at(4, i)),
                        (at(12, i), at(1, s[i])),
                        (a, at(10, si[i])),
                        (bx, at(11, si[i])),
                        (cx, at(9, si[i])),
                    ]
                )
            for u, v in links:
                assert m[u] == u and m[v] == v
                m[u], m[v] = v, u
        assert compose(m, z1, m) == compose(y1, m, z1)
        assert {i for i, j in enumerate(m) if i == j} == {
            at(u, i) for i in range(n) for u in (0, 3)
        }
        found.add(tuple(m))
    assert len(found) == 2 ** len(orbs)


def main():
    check_disjoint_table()
    assert sorted(map(len, cycles(compose(y, z)))) == [1, 2, 11]
    for m, words, shifts in zip((b, c), raw_rows, volt):
        check_words(m, words, shifts)
    h = compose(b, c)
    sums = [sum(volt[1][i] + volt[0][c[i]] for i in cycle) for cycle in cycles(h)]
    assert Counter(sums) == Counter([0, 0, 0, 0, 2, -2, 6, -6])
    check_pair(y, z, b, c, 1)
    for p in (5, 7, 11, 17):
        y1, z1 = lift(y, eta, p), lift(z, [0] * 14, p)
        b1, c1 = (lift(m, shifts, p) for m, shifts in zip((b, c), volt))
        check_pair(y1, z1, b1, c1, p)
        y2, z2, b2, c2 = with_marker(y1, z1, b1, c1)
        check_pair(y2, z2, b2, c2, p)
        check_marker(y2, z2)
        assert Counter(map(len, cycles(compose(c2, z2)))) == {14: p - 1, 18: 1}
        assert Counter(map(len, cycles(compose(b2, z2)))) == {
            4: p - 1,
            8: 1,
            4 * p: 1,
            6 * p: 1,
        }
    print(
        "Verified both free cyclic groups, the integer transports, full symmetric marker and comparison counts."
    )


if __name__ == "__main__":
    main()
