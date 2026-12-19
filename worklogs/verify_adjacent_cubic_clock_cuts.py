"""Check the two clock cuts and noncrossing boundary states. Run this file directly."""

from collections import Counter
from itertools import permutations, product
from random import Random


def mul(first, second):
    return tuple(first[i] for i in second)


def inverse(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def cycles(p):
    seen = set()
    result = []
    for i in range(len(p)):
        if i in seen:
            continue
        walk = []
        while i not in seen:
            walk.append(i)
            seen.add(i)
            i = p[i]
        result.append(walk)
    return result


def circular(order):
    out = list(range(len(order)))
    for i, j in zip(order, order[1:] + order[:1]):
        out[i] = j
    return tuple(out)


def coefficient_maps(m, clock):
    z = mul(m, clock)
    y = mul(clock, mul(m, inverse(clock)))
    return y, z, mul(y, z)


def first_returns(p, sites):
    selected = set(sites)
    out = {}
    without = 0
    for cyc in cycles(p):
        visits = [i for i in cyc if i in selected]
        if not visits:
            without += 1
        for i, j in zip(visits, visits[1:] + visits[:1]):
            out[i] = j
    return tuple(sites.index(out[i]) for i in sites), without


def check_cut(m, clock, rng):
    ends = [clock[i] for i, j in enumerate(m) if clock[i] == j]
    if not ends or len(m) == 2:
        return 0
    rng.shuffle(ends)
    ends = ends[: rng.randrange(1, len(ends) + 1)]
    cuts = set(ends)
    starts = []
    ident = list(clock)
    pred = inverse(clock)
    for e in ends:
        i = pred[e]
        while pred[i] not in cuts:
            i = pred[i]
        ident[e] = i
        starts.append(i)
    y, z, _ = coefficient_maps(m, tuple(ident))
    p, a = first_returns(z, ends)
    q, b = first_returns(mul(z, y), ends)
    perm = list(range(len(ends)))
    rng.shuffle(perm)
    changed = ident.copy()
    for i, e in enumerate(ends):
        changed[e] = starts[perm[i]]
    _, nz, nw = coefficient_maps(m, tuple(changed))
    assert a + len(cycles(mul(p, perm))) == len(cycles(nz))
    assert b + len(cycles(mul(q, perm))) == len(cycles(nw))
    unselected = [i for i, j in enumerate(m) if i < j and {i, j}.isdisjoint(cuts)]
    assert all(
        (changed[i], changed[m[i]]) == (ident[i], ident[m[i]]) for i in unselected
    )
    assert Counter(changed[e] for e in ends) == Counter(starts)
    return 1


def check_parallel(m, old, p, q):
    n = len(m)
    a, b, c, C, B, A = range(n, n + 6)
    extended = m + (A, B, C, c, b, a)
    order = []
    for i in range(n):
        order.append(i)
        if i == p:
            order.extend((a, b, c))
        if i == q:
            order.extend((C, B, A))
    _, new_z, new_w = coefficient_maps(extended, circular(order))
    _, z, w = old
    same = any(p in cyc and q in cyc for cyc in cycles(z))
    assert len(cycles(new_z)) - len(cycles(z)) == (3 if same else 1)
    assert len(cycles(new_w)) == len(cycles(w))


def nc_words(size):
    if size == 0:
        yield ()
        return
    for a in range(size):
        for left in nc_words(a):
            for right in nc_words(size - 1 - a):

                def shift(word, offset):
                    return tuple(x + offset if x > 0 else x - offset for x in word)

                yield (1,) + shift(left, 1) + (-1,) + shift(right, a + 1)


def check_states():
    # Evaluate all internal assignments in the smallest nonabelian group.
    sym = tuple(permutations(range(3)))
    unit = sym[0]
    seen = Counter()
    for n in range(4):
        for word in nc_words(n):
            counts = Counter()
            for generators in product(sym, repeat=n):
                values = [
                    generators[x - 1] if x > 0 else inverse(generators[-x - 1])
                    for x in word
                ]
                for t in sym:
                    ext = values + [t]
                    if all(
                        mul(ext[i], ext[i + 1]) == ext[word.index(-x) + 1]
                        for i, x in enumerate(word)
                        if x > 0
                    ):
                        counts[ext[0], t] += 1
            possible = {
                "I": {(x, x) for x in sym},
                "L": {(x, unit) for x in sym},
                "R": {(unit, x) for x in sym},
                "both free": set(product(sym, repeat=2)),
                "both pinned": {(unit, unit)},
            }
            (state,) = [
                key for key, support in possible.items() if support == set(counts)
            ]
            (multiplicity,) = set(counts.values())
            while multiplicity > 1:
                assert multiplicity % len(sym) == 0
                multiplicity //= len(sym)
            seen[state] += 1
    assert set(seen) == set(possible)
    return sum(seen.values())


def main():
    rng = Random(4051)
    cut_count = triple_count = 0
    for n in range(2, 32, 2):
        successor = circular(list(range(n)))
        for _ in range(30):
            names = list(range(n))
            rng.shuffle(names)
            m = list(range(n))
            for i, j in zip(names[::2], names[1::2]):
                m[i], m[j] = j, i
            m = tuple(m)
            maps = coefficient_maps(m, successor)
            cut_count += check_cut(m, successor, rng)
            p = rng.randrange(n)
            for q in (p, (p + 1) % n, rng.randrange(n)):
                check_parallel(m, maps, p, q)
                triple_count += 1
    print(
        f"{cut_count} sets of cuts, {triple_count} triple insertions, "
        f"{check_states()} noncrossing boundary systems over S3"
    )


if __name__ == "__main__":
    main()
