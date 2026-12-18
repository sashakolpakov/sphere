"""Compare the meander bijections with the native Schreier cycle tests."""

from functools import cache
from itertools import permutations, product

from verify_two_rail_involution_path import after, cycles, inverse
from verify_universal_involutive_comparison import first_betti_mod_two


def clock(n):
    return tuple((i + 1) % n for i in range(n))


def is_full(row):
    return len(cycles(row)) == 1


@cache
def matchings(pairs):
    if not pairs:
        return ((),)
    rows = []
    for inside in range(pairs):
        mate = 2 * inside + 1
        for inner, outer in product(matchings(inside), matchings(pairs - inside - 1)):
            rows.append((mate,) + tuple(i + 1 for i in inner) + (0,) + tuple(i + mate + 1 for i in outer))
    return tuple(rows)


def perm_from_matching(matching):
    assert all(matching[j] % 2 == 0 for j in range(1, len(matching), 2))
    return tuple(matching[j] // 2 for j in range(1, len(matching), 2))


def append(row, singleton):
    n = len(row)
    if singleton:
        return row + (n,)
    return row[:-1] + (n, row[-1])


def shortcut(row, n):
    def next_old(i):
        j = row[i]
        while j >= n:
            j = row[j]
        return j
    return tuple(next_old(i) for i in range(n))


def check_full(n):
    a = clock(n)
    ident = tuple(range(n))
    noncrossing = tuple(map(perm_from_matching, matchings(n)))
    expected = {r for r in permutations(ident) if len(cycles(r)) + len(cycles(after(inverse(a), r))) == n + 1}
    assert set(noncrossing) == expected
    if n <= 4:
        for c, t in product(permutations(ident), repeat=2):
            if is_full(after(inverse(c), t)):
                group = (ident, a, after(a, t, inverse(a)), c)
                assert (first_betti_mod_two(group) == 0) == (c in expected and t in expected)
    count = 0
    padded = set()
    for c, t in product(noncrossing, repeat=2):
        if not is_full(after(inverse(c), t)):
            continue
        count += 1
        if n % 2:
            continue
        j = next(j for j in range(4) if (len(cycles(c)) + j) % 2 == 0 and len(cycles(c)) + j != len(cycles(t)) + 3 - j)
        ec, et = c, t
        for i in range(3):
            ec, et = append(ec, i < j), append(et, i >= j)
        new_a = clock(n + 3)
        assert is_full(after(inverse(ec), et))
        assert len(cycles(ec)) != len(cycles(et)) and len(cycles(ec)) % 2 == len(cycles(et)) % 2 == 0
        for row in (ec, et):
            assert len(cycles(row)) + len(cycles(after(inverse(new_a), row))) == n + 4
        assert (shortcut(ec, n), shortcut(et, n)) == (c, t)
        padded.add((ec, et))
    if n % 2 == 0:
        assert len(padded) == count
    return count


def numerical_name(c, t, a):
    order = cycles(after(c, t))
    assert len(order) == 1
    orbit = list(order[0])
    origin = orbit.index(0)
    old = tuple(orbit[origin:] + orbit[:origin])
    name = inverse(old)
    return tuple(after(name, row, old) for row in (c, t, a))


def check_reflections(m, expected):
    p = 2 * m + 1
    a0 = clock(p)
    numeric_c = tuple(-i % p for i in range(p))
    numeric_t = after(numeric_c, a0)
    reverse = tuple(range(p - 1, -1, -1))
    survivors = {}
    for upper, lower in product(matchings(m), repeat=2):
        if len(cycles(after(upper, lower))) != 2:
            continue
        c = list(upper) + [upper[0]]
        c[upper[0]], c[0] = p - 1, 0
        t = lower + (p - 1,)
        nc, nt, a = numerical_name(tuple(c), t, a0)
        assert (nc, nt) == (numeric_c, numeric_t) and a[m] == 0
        assert a not in survivors
        survivors[a] = after(reverse, c, reverse) == t
    assert len(survivors) == expected
    assert sum(survivors.values()) <= len(matchings(m))
    if m <= 4:
        ident = tuple(range(p))
        interior = tuple(i for i in ident if i not in (0, m))
        for arrangement in permutations(interior):
            order = (0,) + arrangement + (m,)
            a = after(order, a0, inverse(order))
            b = after(a, numeric_t, inverse(a))
            assert (first_betti_mod_two((ident, a, b, numeric_c)) == 0) == (a in survivors)
            if a in survivors:
                eta = after(order, reverse, inverse(order))
                g = after(a, eta)
                graph = after(g, b, inverse(g)) == numeric_c and after(g, numeric_c, inverse(g)) == b
                assert survivors[a] == graph


if __name__ == '__main__':
    counts = [check_full(n) for n in range(1, 7)]
    assert counts == [1, 2, 8, 42, 262, 1828]
    for m, count in enumerate(counts, 1):
        check_reflections(m, count)
    print(f'Both bijections recover {counts}. Native ranks, padding inverse and reversal obstructions checked.')
