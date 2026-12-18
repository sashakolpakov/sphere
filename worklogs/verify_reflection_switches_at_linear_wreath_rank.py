"""Check all independent reflection switches on the two smallest prime templates."""

from verify_two_rail_involution_path import after, cycles, inverse
from verify_universal_involutive_comparison import first_betti_mod_two


def orbits(*rows):
    unseen = set(range(len(rows[0])))
    count = 0
    while unseen:
        count += 1
        todo = [unseen.pop()]
        while todo:
            i = todo.pop()
            for row in rows:
                j = row[i]
                if j in unseen:
                    unseen.remove(j)
                    todo.append(j)
    return count


def check(p):
    h = p - 2
    m = (h - 1) // 2
    ident = tuple(range(p))
    t = ident[1:] + ident[:1]
    b = tuple(-i % h for i in range(h)) + (h, h + 1)
    c = list(b)
    c[0], c[h + 1], c[h] = h + 1, h, 0
    c = tuple(c)
    d = after(c, t)
    a0 = tuple((i + m + 1) % h for i in range(h)) + (h, h + 1)
    assert orbits(c, d) == 1 and len(cycles(c)) + len(cycles(d)) == p + 1
    assert sorted(map(len, cycles(after(c, c)))) == [1] * (p - 3) + [3]
    for bits in range(1 << m):
        k = bits.bit_count()
        switch = list(ident)
        for i in range(1, m + 1):
            if bits & (1 << (i - 1)):
                switch[i], switch[h - i] = h - i, i
        a = after(switch, a0)
        assert after(a, d, inverse(a)) == b
        assert after(inverse(c), inverse(a), b, a) == t
        assert len(cycles(a)) == 3 + k
        assert orbits(a, c) == 1 and orbits(a, d) == 3
        for row in (c, d):
            assert sum(len(cycles(f)) for f in (a, row, after(inverse(row), a))) == p + 2 * orbits(a, row)
        assert first_betti_mod_two((ident, a, c, d)) == k
        assert first_betti_mod_two((ident, a, b, c)) == 0
        assert p + 1 - len(cycles(a)) - len(cycles(after(t, inverse(a)))) == 2 * (m - k)
    return 1 << m


if __name__ == '__main__':
    total = sum(check(p) for p in (13, 17))
    print(f'Checked both ranks, numerical genus, clock and conjugation for {total} switches.')
