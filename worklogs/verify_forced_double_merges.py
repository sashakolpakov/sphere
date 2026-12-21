"""Verify the 12-name insertion, including every order of the matching arrows."""

from itertools import permutations
from random import Random

from verify_all_parallel_classes import generated
from verify_residue_complements import cycles, inv
from verify_simultaneous_forest import comp, orbits, plane, rows
from verify_tight_chains import swap

BLOCK = (
    tuple(range(12)),
    (1, 2, 0, 4, 5, 3, 7, 6, 9, 8, 11, 10),
    (3, 4, 7, 6, 8, 10, 0, 2, 1, 11, 5, 9),
    (7, 11, 3, 8, 10, 6, 1, 0, 2, 4, 9, 5),
)


def check_relators():
    rels = [[i + 1 for i in z] for t in BLOCK[1:] for z in cycles(t) if 0 not in z]
    assert len(rels) == 11

    def reduce_word(w):
        t = []
        for g in w:
            if t and t[-1] == -g:
                t.pop()
            else:
                t.append(g)
        return t

    def inverse_word(w):
        return [-i for i in w[::-1]]

    for x in "hgjkledbcif":
        g = ord(x) - 96
        i = next(j for j, w in enumerate(rels) if w.count(g) + w.count(-g) == 1)
        w = rels.pop(i)
        h = g if g in w else -g
        pos = w.index(h)
        tail = w[pos + 1 :] + w[:pos]
        repl = {h: inverse_word(tail), -h: tail}
        rels = [reduce_word(y for a in v for y in repl.get(a, [a])) for v in rels]
    assert not rels


def factor(t, rng):
    while len(rows(t)) != len(t):
        e = tuple(rng.sample(rng.choice([z for z in cycles(t) if len(z) > 1]), 2))
        yield e
        t = inv(swap(inv(t), e))


def verify(arrows, rng):
    m = len(arrows[0])
    n = 12 * m
    unit = tuple(range(n))
    loc = [tuple(m * t[i // m] + i % m for i in unit) for t in BLOCK]
    core = [p + unit[m:] for p in arrows]
    new = [comp(x, y) for x, y in zip(core, loc, strict=True)]
    for x, y in zip(arrows, new, strict=True):
        for i in range(m):
            j = y[i]
            while j >= m:
                j = y[j]
            assert j == x[i]
    for p, q, r, s in permutations(range(4)):

        def terms(h, p=p):
            old = comp(inv(core[p]), core[h])
            local = comp(loc[h], inv(loc[p]))
            out = comp(old, local)
            assert out == comp(loc[p], comp(inv(new[p]), comp(new[h], inv(loc[p]))))
            return out, local, old

        a, al, _ = terms(q)
        b, bl, _ = terms(r)
        c, cl, co = terms(s)
        assert max((z & w).bit_count() for z in rows(al) for w in rows(bl)) == 1
        assert plane(a, b) and len(set(orbits(a, b))) == 1
        assert len(rows(a) + rows(b) + rows(c)) == n + 2
        u, v = a, b
        seen = set()
        doubles = 0
        for e in factor(inv(c), rng):
            i, j = e
            d = all((z := orbits(x))[i] != z[j] for x in (u, v))
            touched = {i % m for i in e if i >= m}
            if touched - seen:
                assert d
            seen |= touched
            doubles += int(d)
            u, v = swap(u, e), swap(v, e)
        assert len(seen) == m and 2 * doubles >= m
        pref = unit
        for k in range(m):
            copy = tuple(i if i % m != k else cl[i] for i in unit)
            assert n - len(rows(copy)) <= 8
            pref = comp(pref, inv(copy))
            ranks = sum(len(rows(x)) - len(set(orbits(x, pref))) for x in (a, b))
            assert ranks == n - len(rows(pref))
        assert comp(pref, inv(co)) == inv(c)
        assert len(rows(pref)) + len(rows(co)) == n + len(rows(c))


if __name__ == "__main__":
    check_relators()
    rng = Random(1213)
    for n in range(1, 8):
        unit = tuple(range(n))
        full = unit[1:] + unit[:1]
        verify((unit, unit, full, full), rng)
        verify((unit, *generated(n, rng)), rng)
    print("Private relators eliminated, 336 orders verified")
