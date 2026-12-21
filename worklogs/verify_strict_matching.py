"""Check tight intervals, signed substitutions and every submatching."""

from collections import Counter
from functools import cache
from itertools import combinations, pairwise, permutations
from random import Random

from verify_all_parallel_classes import generated, restricted
from verify_forced_double_merges import BLOCK
from verify_residue_complements import cycles, from_cycles, inv
from verify_simultaneous_forest import comp, orbits, plane
from verify_tight_chains import swap


def length(t):
    return len(t) - len(cycles(t))


def reduce_word(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def inverse(word):
    return tuple(-i for i in word[::-1])


def split_list(source, target):
    while source != target:
        i = next(i for i in target if source[i] != target[i])
        j = inv(source)[target[i]]
        after = swap(source, (i, j))
        assert length(after) == length(source) - 1
        source = after


def copy(z, t):
    return from_cycles([tuple(j for i in row for j in z[i]) for row in cycles(t)])


def expand(p, r, m, stats):
    paths = cycles(m)
    assert min(map(len, paths)) >= 2
    n = length(m)
    appearances = [[] for _ in m]
    physical = []
    reverse = {}
    for z in paths:
        expr = ()
        for i, j in pairwise(z):
            g = len(physical) + 1
            physical.append((i, j))
            appearances[i].insert(0, g)
            appearances[j].insert(0, -g)
            expr = (i + 1,) + expr
            reverse[g] = expr
            reverse[-g] = inverse(expr)
        assert tuple(reversed([i + 1 for i in z])) == (z[-1] + 1,) + expr
        assert reduce_word(x for i in z[::-1] for x in appearances[i]) == ()
        for i in z:
            w = reduce_word(x for y in appearances[i] for x in reverse[y])
            assert w == ((i + 1,) if i != z[-1] else inverse(expr))
    for g, expr in reverse.items():
        if g > 0:
            assert reduce_word(x for i in expr for x in appearances[i - 1]) == (g,)
    names = [tuple(2 * (abs(x) - 1) + int(x < 0) for x in w) for w in appearances]
    a, b = copy(names, p), copy(names, r)
    assert plane(a, b) and len(set(orbits(a, b))) == 1
    q = tuple(i ^ 1 for i in range(2 * n))
    assert plane(a, q) and plane(b, q)
    assert plane(comp(a, q), comp(b, q))
    assert len(set(orbits(comp(a, q), comp(b, q)))) == 1
    stats["intervals"] += 1
    stats["nonunit"] += n > 1
    stats["max"] = max(stats["max"], n)
    stats["duplicated"] += 2 * n > len(m)
    for mask in range(1 << n):
        stats["subsets"] += 1
        sub = tuple(i ^ ((mask >> (i // 2)) & 1) for i in range(2 * n))
        delta = 0
        for u, v in ((p, a), (r, b)):
            product = u
            for j, e in enumerate(physical):
                if (mask >> j) & 1:
                    product = swap(product, e)
            assert len(cycles(product)) == len(cycles(comp(v, sub)))
            delta += len(cycles(product)) - len(cycles(u))
        assert delta == 0 if mask in (0, (1 << n) - 1) else delta < 0


@cache
def prefixes(t):
    result = {t}
    for z in cycles(t):
        for pair in combinations(z, 2):
            result.update(prefixes(swap(t, pair)))
    return frozenset(result)


def verify(a, b, c, stats):
    levels = sorted(
        (length(t), t) for t in prefixes(inv(c)) if plane(comp(a, t), comp(b, t))
    )
    for i, (k, t) in enumerate(levels):
        u, v = comp(a, t), comp(b, t)
        assert len(set(orbits(u, v))) == 1
        split_list(c, comp(t, c))
        later = []
        for j, h in levels[i + 1 :]:
            m = comp(inv(t), h)
            if length(m) != j - k:
                continue
            if any(mid in prefixes(m) for mid in later):
                continue
            later.append(m)
            split_list(comp(c, t), inv(m))
            s = tuple(x for x in m if x != m[x])
            p, r, g = (restricted(f, s) for f in (u, v, m))
            assert plane(p, r) and len(set(orbits(p, r))) == 1
            assert plane(comp(p, g), comp(r, g))
            assert len(set(orbits(comp(p, g), comp(r, g)))) == 1
            expand(p, r, g, stats)
    prefixes.cache_clear()


if __name__ == "__main__":
    stats = Counter()
    rng = Random(37)
    for n in range(2, 9):
        for _ in range(4):
            verify(*generated(n, rng), stats)
    for x in permutations(BLOCK):
        verify(*(comp(inv(x[0]), p) for p in x[1:]), stats)
    print(dict(stats))
