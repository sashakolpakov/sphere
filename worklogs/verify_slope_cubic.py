"""Independent checks for the three slopes when K consists of triples."""

from itertools import permutations, product
from math import gcd
from random import Random


def compose(a, b):
    return tuple(a[i] for i in b)


def inverse(a):
    out = [0] * len(a)
    for i, j in enumerate(a):
        out[j] = i
    return tuple(out)


def permutation(n, cycles):
    t = list(range(n))
    for cycle in cycles:
        for i, j in zip(cycle, cycle[1:] + cycle[:1], strict=True):
            t[i] = j
    assert sorted(t) == list(range(n))
    return tuple(t)


def orbits(t):
    seen = set()
    out = []
    for i in range(len(t)):
        if i in seen:
            continue
        orbit = []
        while i not in seen:
            seen.add(i)
            orbit.append(i)
            i = t[i]
        out.append(tuple(orbit))
    return out


def coefficients(t, plane=False):
    m = len(t)
    assert m % 3 == 0
    k = tuple(i // 3 * 3 + (i + 1) % 3 for i in range(m))
    z = compose(t, inverse(k))
    y = compose(inverse(t), inverse(k))
    assert compose(k, k) == compose(y, compose(k, z))
    assert compose(z, inverse(y)) == compose(t, t)
    if plane:
        assert sum(len(orbits(p)) for p in (y, z, compose(inverse(y), z))) == m + 2
        seen = {0}
        while True:
            more = {p[i] for p in (y, z) for i in seen} - seen
            if not more:
                break
            seen.update(more)
        assert len(seen) == m
    return k, z


def slope(size, marked):
    if marked:
        g = gcd(2, size)
        return -(size // g), 2 // g
    return ((1 - size) // 2, 1) if size % 2 else (1, 0)


def columns(t, marked):
    out = []
    for i, cycle in enumerate(orbits(t)):
        if i in marked:
            g = gcd(len(cycle), 2)
            for j in range(g):
                out.append([(v, 1) for v in cycle[j::g]])
        elif len(cycle) % 2 == 0:
            out.append([(v, (-1) ** j) for j, v in enumerate(cycle)])
    return out


def absolute_det(matrix):
    """Integer elimination without normalizing or discarding nonunit pivots."""
    n = len(matrix)
    a = [row[:] for row in matrix]
    denominator = 1
    for j in range(n):
        i = next((i for i in range(j, n) if a[i][j]), None)
        if i is None:
            return 0
        a[i], a[j] = a[j], a[i]
        for i in range(j + 1, n):
            for l in range(j + 1, n):
                value = a[i][l] * a[j][j] - a[i][j] * a[j][l]
                a[i][l], remainder = divmod(value, denominator)
                assert remainder == 0
        denominator = a[j][j]
    return abs(denominator)


def check_matrix(t, marked):
    k, z = coefficients(t)
    m = len(t)
    q = m // 3
    cols = columns(t, marked)
    assert len(cols) >= q

    def row(*terms):
        result = [0] * (2 * m)
        for pos, count in terms:
            result[pos] += count
        return result

    # Assemble the original abelianization on all x,d, replacing the
    # first transport row of each cycle by its primitive slope row.
    a = [row((m + i, 1), (m + t[i], -1)) for i in range(m)]
    weight = 0
    for i, cycle in enumerate(orbits(t)):
        p, b = slope(len(cycle), i in marked)
        assert gcd(p, b) == 1
        weight += abs(p) + len(cycle) * abs(b)
        a[cycle[0]] = row((m + cycle[0], p), *((j, b) for j in cycle))
    assert weight <= 3 * m
    a += [row((m + z[i], 1), (i, 1), (k[i], 1), (z[i], -1)) for i in range(m)]
    d = absolute_det(a)
    if len(cols) == q:
        incidence = [[0] * q for _ in range(q)]
        for j, col in enumerate(cols):
            for site, sign in col:
                incidence[site // 3][j] += sign
        assert d == absolute_det(incidence) ** 2
    else:
        assert d == 0
    return d


def matrix_tests():
    rng = Random(20261221)
    nonzero = 0
    tested = 0
    for sizes, marked in [
        ([4, 1, 1], {1}),
        ([2, 1, 1, 1, 1], {0}),
        ([3, 2, 1], {0}),
        ([5, 2, 2], {0}),
        ([6, 2, 1], {0}),
        ([4, 3, 2, 2, 1], {1}),
        ([6, 4, 3, 1, 1], {0, 2, 4}),
        ([4, 4, 4, 3, 2, 1], {0, 3}),
        ([6, 4, 4, 3, 2, 1, 1], {1, 3, 5}),
        ([2, 2, 2, 1, 1, 1], {0, 3}),  # more columns than triples
    ]:
        # Keep marked cycle indices tied to the chosen parts after shuffling.
        for _ in range(6):
            names = list(range(sum(sizes)))
            rng.shuffle(names)
            pieces = []
            start = 0
            for size in sizes:
                pieces.append(tuple(names[start : start + size]))
                start += size
            t = permutation(len(names), pieces)
            marks = {min(pieces[j]) for j in marked}
            indices = {i for i, c in enumerate(orbits(t)) if c[0] in marks}
            nonzero += bool(check_matrix(t, indices))
            tested += 1
    assert 0 < nonzero < tested
    return tested


# Products of the *labels* are in traversal order. Use S3 lookup tables.
SYM = tuple(permutations(range(3)))
MUL = tuple(tuple(SYM.index(compose(a, b)) for b in SYM) for a in SYM)
INV = tuple(SYM.index(inverse(a)) for a in SYM)


def word(letters):
    result = 0
    for letter in letters:
        result = MUL[result][letter]
    return result


def power(a, exponent):
    if exponent < 0:
        a = INV[a]
    return word([a] * abs(exponent))


def check_recurrence():
    # Generate noncommuting transports directly, including arbitrary
    # initial d. Enforce the marked slope by taking B and d as powers.
    rng = Random(421)
    for size in range(1, 12):
        g = gcd(2, size)
        for _ in range(10):
            group_element = rng.randrange(6)
            d = power(group_element, 2 // g)
            b = power(group_element, size // g)
            x = [rng.randrange(6) for _ in range(size - 1)]
            x.append(MUL[INV[word(x)]][b])
            assert word(x) == b
            labels = [d]
            for letter in x:
                labels.append(word((INV[letter], labels[-1], letter)))
            assert labels[-1] == d
            u = [word((INV[labels[i]], x[i], x[(i + 1) % size])) for i in range(size)]
            for i in range(size):
                step = [(i + 2 * j) % size for j in range(size // g)]
                assert word(u[j] for j in step) == 0


def check_erasure():
    # Check both orientations of a shared triple. A gap of even
    # length with known u gives x_{Tr} = x_s, the input equality.
    for r, s, other in product(range(6), repeat=3):
        for order in ((r, s, other), (r, other, s)):
            if word(order) != MUL[r][s]:
                continue
            assert other == 0
            second = 1 if order == (r, s, other) else 2
            u_s = word(order[second:] + order[:second])
            assert MUL[INV[s]][u_s] == r


def check_plane_example(t, marked):
    k, z = coefficients(t, plane=True)
    m = len(t)
    assert check_matrix(t, marked) == 1
    cycles = orbits(t)
    solutions = 0
    for x in product(range(len(SYM)), repeat=m):
        # The first row of (1) determines d for every x.
        d = [0] * m
        for i in range(m):
            d[z[i]] = word((x[z[i]], INV[x[k[i]]], INV[x[i]]))
        if any(MUL[x[i]][d[t[i]]] != MUL[d[i]][x[i]] for i in range(m)):
            continue
        for j, cycle in enumerate(cycles):
            a, b = slope(len(cycle), j in marked)
            value = word(x[i] for i in cycle)
            if MUL[power(d[cycle[0]], a)][power(value, b)]:
                break
        else:
            assert not any(x) and not any(d)
            solutions += 1
    assert solutions == 1


def check_expansions():
    """Arbitrary K words. Compare the whole presentation after substitution."""
    rng = Random(20261222)

    def cyclic_words(k, x):
        out = [None] * len(k)
        for cycle in orbits(k):
            for j, i in enumerate(cycle):
                out[i] = word(x[h] for h in cycle[j:] + cycle[:j])
        return out

    def targets(k, t):
        ki = inverse(k)
        return compose(t, ki), compose(inverse(t), ki)

    def restrict(p, n):
        a = []
        for i in range(n):
            j = p[i]
            while j >= n:
                j = p[j]
            a.append(j)
        return tuple(a)

    for size in (1, 2, 5, 9, 16, 30):
        for _ in range(8):
            k = tuple(rng.sample(range(size), size))
            t = tuple(rng.sample(range(size), size))
            k0, t0 = k, t
            org = targets(k, t)
            x = [rng.randrange(6) for _ in k]
            old = cyclic_words(k, x)
            pads = set()
            cuts = set()
            while any(len(c) != 3 for c in orbits(k)):
                rows = orbits(k)
                active = next(i for i, c in enumerate(rows) if len(c) != 3)
                c = rows.pop(active)
                p = len(k)
                previous = cyclic_words(k, x)
                if len(c) < 3:
                    pads.add(p)
                    t += (p,)
                    rows.append(c + (p,))
                    x.append(0)
                else:
                    split = rng.randrange(2, len(c) - 1)
                    left, right = c[:split], c[split:]
                    cuts.update((p, p + 1))
                    t += (p + 1, p)
                    rows.extend((left + (p,), right + (p + 1,)))
                    x.extend((word(x[j] for j in right), word(x[j] for j in left)))
                k = permutation(len(t), rows)
                current = cyclic_words(k, x)
                assert current[:p] == previous
                if p in cuts:
                    assert current[p] == MUL[x[p]][x[p + 1]]
                    assert current[p + 1] == MUL[x[p + 1]][x[p]]
                new = targets(k, t)
                for a, b in zip(new, org, strict=True):
                    assert restrict(a, size) == b
                    assert len(orbits(a)) == len(orbits(b))
            assert len(k) <= 3 * size
            assert cyclic_words(k, x)[:size] == old
            z, y = targets(k, t)
            assert compose(k, k) == compose(y, compose(k, z))
            assert t[:size] == t0
            for i in range(size):
                j = k[i]
                while j in pads or j in cuts:
                    j = k[t[j]]
                assert j == k0[i]


def main():
    n = matrix_tests()
    check_recurrence()
    check_erasure()
    check_expansions()
    # The marked singleton kills the second triple. In the alternating
    # column the remaining three occurrences all belong to the first
    # triple. Erase two opposite slots before the final pivot.
    check_plane_example(permutation(6, [(0, 1, 2, 3)]), {1})
    # Both parity classes of the marked even cycle are singletons.
    check_plane_example(permutation(6, [(0, 3)]), {0})
    print(
        f"{n} matrices, S3 recurrences, erasures, expansions and two plane tests passed"
    )


if __name__ == "__main__":
    main()
