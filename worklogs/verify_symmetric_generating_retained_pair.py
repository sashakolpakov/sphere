"""Check the symmetric-generating anchor extension at the native triangle table."""

from itertools import permutations, product
from math import factorial, isqrt, lcm
from sympy.combinatorics import Permutation, PermutationGroup

from verify_growing_common_power_roots import (
    boundary_euler, compose, connected, cycles, inverse, native_table, power, relative,
)


def insert(active, other, source):
    site = len(active)
    active.append(active[source])
    active[source] = site
    other.append(site)
    return site


def prime_for(j):
    p = max(3, isqrt(j) + 1)
    while any(p % d == 0 for d in range(2, isqrt(p) + 1)):
        p += 1
    return p


def extend(a, b):
    j = len(a)
    p = prime_for(j)
    end = j + j // p + p + 2
    a, b = list(a), list(b)
    for part in cycles(tuple(a)):
        if len(part) % p == 0:
            insert(a, b, part[0])
    site = insert(b, a, 0)
    cursor = site
    for _ in range(p - 1):
        cursor = insert(a, b, cursor)
    if (len(a) - len(cycles(tuple(a)))) % 2 == 0:
        leaf = insert(b, a, 0)
        insert(a, b, leaf)
    while len(a) < end:
        insert(b, a, 0)
    assert len(a) == end
    return tuple(a), tuple(b), site


def cycle_words(row, j):
    parts = []
    for part in cycles(row):
        old = [i for i in part if i < j]
        if old:
            pos = old.index(min(old))
            parts.append(tuple(old[pos:] + old[:pos]))
    return sorted(parts)


def check(a, b, partners, order=True):
    j = len(a)
    aa, bb, site = extend(a, b)
    n = len(aa)
    ident = tuple(range(j))
    ext_ident = tuple(range(n))
    assert connected(aa, bb) and boundary_euler((ext_ident, aa, bb)) == 2
    p = prime_for(j)
    other = lcm(*(len(c) for c in cycles(aa) if site not in c))
    gamma = power(aa, other * pow(other, -1, p))
    conjugate = compose(bb, compose(gamma, inverse(bb)))
    triple = compose(gamma, inverse(conjugate))
    assert {i for i in range(n) if triple[i] != i} == {site, aa[site], bb[site]}
    if order:
        action = PermutationGroup(Permutation(aa), Permutation(bb))
        assert action.order() == factorial(n)
    hits = total = 0
    images = set()
    for partner in partners:
        ext = tuple(partner) + tuple(range(j, n))
        for row, lifted in zip((ident, a, b), (ext_ident, aa, bb)):
            assert cycle_words(relative(ext, lifted), j) == cycle_words(relative(partner, row), j)
        image = tuple(relative(ext, compose(row, ext)) for row in (aa, bb))
        assert image not in images
        images.add(image)
        old = native_table(a, relative(partner, b), partner)
        new = native_table(aa, relative(ext, bb), ext)
        assert old.isSphere() == new.isSphere()
        hits += old.isSphere()
        total += 1
    return total, hits


if __name__ == "__main__":
    for j in range(1, 5):
        perm = list(permutations(range(j)))
        ident = tuple(range(j))
        anchors = trials = spheres = 0
        for a, b in product(perm, repeat=2):
            if not connected(a, b) or boundary_euler((ident, a, b)) != 2:
                continue
            count, hits = check(a, b, perm)
            anchors += 1
            trials += count
            spheres += hits
        print(f"j={j}: {anchors} anchors, {trials} conjugates, {spheres} spheres", flush=True)
    for j in (15, 25, 96):
        p = prime_for(j)
        a = tuple(i - i % p + (i + 1) % p if i < j - j % p else i for i in range(j))
        b = tuple((i + 1) % j for i in range(j))
        check(a, b, [tuple(range(j)), inverse(b)], order=j <= 25)
        print(f"j={j}: modified {j // p} old cycles of length {p}", flush=True)
