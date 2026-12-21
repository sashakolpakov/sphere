"""Test both Hurwitz exchanges, coarse ranks, recovery of M and the Catalan suffix."""

from collections import Counter
from itertools import combinations, permutations
from random import Random

from verify_all_parallel_classes import generated
from verify_residue_complements import cycles, inv
from verify_simultaneous_forest import comp, orbits, rows
from verify_tight_chains import check, swap


def apply(p, word):
    for e in word:
        p = swap(p, e)
    return p


def kinds(a, b, word):
    u, v = a, b
    pref = tuple(range(len(a)))
    delta = 0
    ret = []
    for e in word:
        i, j = e
        val = []
        for base, cur in [(a, u), (b, v)]:
            fine, coarse = orbits(cur), orbits(base, pref)
            merge = fine[i] != fine[j]
            assert merge == (coarse[i] != coarse[j])
            val.append(merge)
        ret.append(tuple(val))
        delta += sum(val) - 1
        assert delta >= 0
        pref = swap(pref, e)
        u, v = swap(u, e), swap(v, e)
    assert delta == 0
    return ret


def trial(a, b, c, rng, count):
    n = len(a)
    unit = tuple(range(n))
    word = []
    d = inv(c)
    while d != unit:
        e = rng.choice([e for z in cycles(d) for e in combinations(z, 2)])
        word.append(e)
        d = inv(swap(inv(d), e))
    assert apply(unit, word) == inv(c)
    signs = kinds(a, b, word)
    for j in range(1, len(word)):
        while j > 0 and sum(signs[j - 1]) < sum(signs[j]):
            t, u = word[j - 1 : j + 1]
            p = swap(unit, u)
            v = (p[t[0]], p[t[1]])
            assert apply(unit, [t, u]) == apply(unit, [u, v])
            word[j - 1 : j + 1] = u, v
            count["merge forward" if all(signs[j]) else "split back"] += 1
            signs[j - 1 : j + 1] = signs[j], signs[j - 1]
            j -= 1
    assert apply(unit, word) == inv(c)
    assert signs == kinds(a, b, word)
    j = signs.count((True, True))
    assert j == signs.count((False, False))
    k = len(word) - j
    assert all(sum(x) == 1 for x in signs[j:k])
    h = apply(unit, word[:j])
    assert len(rows(h)) == n - j
    u, v = comp(a, h), comp(b, h)
    check(u, v, word[j:k], count)
    tail = apply(unit, word[k:])
    assert len(rows(tail)) == n - j
    for p in [u, v]:
        q = apply(p, word[j:k])
        assert len(rows(comp(q, tail))) == len(rows(q)) + j
        assert len(rows(comp(tail, q))) == len(rows(q)) + j
    count["nonempty ends"] += int(j > 0)


if __name__ == "__main__":
    rng = Random(7203)
    stats = Counter()
    for n in (8, 16, 32):
        for _ in range(20):
            a, b, c = generated(n, rng)
            for p, q, r, s in permutations((tuple(range(n)), a, b, c)):
                trial(comp(inv(p), q), comp(inv(p), r), comp(inv(p), s), rng, stats)
    print(dict(stats))
