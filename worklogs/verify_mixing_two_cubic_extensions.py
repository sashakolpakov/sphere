"""Check mixed lifts of the eight-site cubic extension by local graph propagation."""

from itertools import permutations, product
from random import Random

from verify_relative_involutions import (
    check_group,
    components,
    compose,
    cycles,
    inverse,
)

Q = [1, 5, 7, 0, 2, 6, 4, 3]
K = [1, 2, 4, 7, 3, 6, 0, 5]
Y = [1, 3, 4, 0, 2, 6, 7, 5]
Z = [2, 1, 0, 3, 5, 4, 6, 7]


def local_rule(q, k, y, z):
    """Check every projected choice on one row, allowing repeated base sites."""
    assert compose(q, q) == compose(y, q, z)
    assert compose(k, k) == compose(y, k, z)
    active = [a != b for a, b in zip(q, k)]
    roots = q, k
    for i in range(len(q)):
        for left, middle, right in product(range(2), repeat=3):
            j = roots[left][i]
            sites = i, j, z[i]
            choices = left, middle, right
            selected = [b for u, b in zip(sites, choices) if active[u]]
            assert len(selected) != 1
            valid = roots[middle][j] == y[roots[right][z[i]]]
            assert valid == (len(set(selected)) <= 1)


def lift(base, steps, m):
    return [m * base[i] + steps[i][x] for i in range(len(base)) for x in range(m)]


def multiply(*words):
    """Reduced word in A,B. Multiplication acts rightmost first."""
    out = []
    for word in words:
        for x in word:
            if out and out[-1] == -x:
                out.pop()
            else:
                out.append(x)
    return tuple(out)


def reverse(word):
    return tuple(-x for x in reversed(word))


def transport_words():
    f = [(2,), (-2, 1), (-2, 1, 2), (), (), (-2, 1, 2), (-2, -1, 2), (-1, 2)]
    g = [(), (1,), (1,), (1,), (-1,), (), (-1,), (1, 2, -1)]
    z = [(), (1,), (), (2,), (), (), (), ()]
    return f, g, z


def formal_elimination(base, steps, z):
    # x_i(T t) is represented by (i,T), with T a reduced word in A,B.
    values = {i: (i, ()) for i in range(8)}

    def row(i):
        out = []
        for j, shift, sign in ((i, (), 1), (base[i], steps[i], 1), (Z[i], z[i], -1)):
            if values[j] is None:
                continue
            label, word = values[j]
            term = label, multiply(word, shift)
            if out and out[-1] == (term, -sign):
                out.pop()
            else:
                out.append((term, sign))
        while len(out) > 1 and out[0] == (out[-1][0], -out[-1][1]):
            out = out[1:-1]
        return out

    def kill(i, name):
        reduced = row(i)
        assert len(reduced) == 1 and reduced[0][0][0] == name
        # A word of permutations is bijective, so this kills the whole fibre.
        for j, old in values.items():
            if old is not None and old[0] == name:
                values[j] = None

    def identify(i, src, dst, word):
        reduced = row(i)
        assert len(reduced) == 2 and {t[0][0] for t in reduced} == {src, dst}
        for j, old in values.items():
            if old is not None and old[0] == src:
                values[j] = dst, multiply(word, old[1])
        assert row(i) == []

    if base == Q:
        kill(6, 4)
        kill(7, 3)
        kill(3, 0)
        identify(4, 2, 5, ())
        identify(0, 5, 1, (2,))
        kill(1, 1)
        kill(2, 7)
        kill(5, 6)
    else:
        kill(6, 0)
        kill(7, 5)
        identify(0, 2, 1, ())
        kill(1, 1)
        kill(2, 4)
        kill(4, 3)
        kill(5, 6)
        kill(3, 7)
    assert all(v is None for v in values.values())


def formal_checks():
    local_rule(Q, K, Y, Z)
    f, g, z = transport_words()
    for base, words in ((Q, f), (K, g)):
        for i in range(8):
            assert multiply(words[base[i]], words[i]) == multiply(words[Z[i]], z[i])
        formal_elimination(base, words, z)
    pi = compose(inverse(Q), K)
    steps = [multiply(reverse(f[pi[i]]), g[i]) for i in range(8)]
    returns = {
        part[0]: multiply(*(steps[j] for j in reversed(part))) for part in cycles(pi)
    }
    assert returns == {
        0: (-2,),
        1: (-1, 2, 1, 2, -1, -2, 1),
        2: (1,),
        5: (-2, -1, 2),
    }


def tables(a, b):
    m = len(a)
    one = list(range(m))
    alphabet = {1: a, 2: b, -1: inverse(a), -2: inverse(b)}

    def evaluate(word):
        return compose(*(alphabet[x] for x in word)) if word else one

    f, g, z = [[evaluate(w) for w in row] for row in transport_words()]
    return lift(Q, f, m), lift(K, g, m), lift(Y, [one] * 8, m), lift(Z, z, m)


def mixed_roots(q, k, y, z, m):
    """Start with all fibre images over either projected answer at each site.

    Each row s has a triangle of unknown arrows s -> t, z[s] -> v,
    t -> y[v]. Support filtering on these triangles and bijectivity
    propagate after every branch. No assumed lifted transports are used.
    """
    n = len(y)
    assert n == len(q) * m
    initial = [
        {m * j + u for j in (q[s // m], k[s // m]) for u in range(m)} for s in range(n)
    ]

    def propagate(D):
        while True:
            old = sum(map(len, D))
            fixed = {next(iter(row)) for row in D if len(row) == 1}
            if len(fixed) != sum(len(row) == 1 for row in D):
                return False
            pred = [[] for _ in range(n)]
            for i, row in enumerate(D):
                if len(row) > 1:
                    row.difference_update(fixed)
                for j in row:
                    pred[j].append(i)
            for j, incoming in enumerate(pred):
                if not incoming:
                    return False
                if len(incoming) == 1:
                    D[incoming[0]].intersection_update({j})

            for s, u in enumerate(z):
                left, right, middle = set(), set(), set()
                for t in D[s]:
                    for v in D[u]:
                        w = y[v]
                        if w not in D[t]:
                            continue
                        if (
                            (s == u) != (t == v)
                            or (s == t) != (t == w)
                            or (u == t) != (v == w)
                        ):
                            continue
                        left.add(t)
                        right.add(v)
                        middle.add(w)
                if not left:
                    return False
                D[s].intersection_update(left)
                D[u].intersection_update(right)
                if len(left) == 1:
                    D[next(iter(left))].intersection_update(middle)
            if not all(D):
                return False
            if old == sum(map(len, D)):
                return True

    def search(D):
        if not propagate(D):
            return
        targets = [i for i, row in enumerate(D) if len(row) > 1]
        if not targets:
            root = tuple(next(iter(row)) for row in D)
            assert sorted(root) == list(range(n))
            assert compose(root, root) == compose(y, root, z)
            yield root
            return
        # Split a projected direction first, then a still ambiguous fibre image.
        dirs = [i for i in targets if len({v // m for v in D[i]}) == 2]
        i = min(dirs or targets, key=lambda s: len(D[s]))
        groups = {}
        for v in D[i]:
            groups.setdefault(v // m if dirs else v, set()).add(v)
        for block in groups.values():
            child = [row.copy() for row in D]
            child[i] = block
            yield from search(child)

    return set(search(initial))


def compare(a, b, *, search=True):
    m = len(a)
    q, k, y, z = tables(a, b)
    local_rule(q, k, y, z)
    # Direct free reduction of the lifted relators, allowing binary eliminations.
    check_group(q, z)
    check_group(k, z)
    rel = compose(inverse(q), k)
    pi = compose(inverse(Q), K)
    for i, value in enumerate(rel):
        assert value // m == pi[i // m]
    for base, action in ((0, inverse(b)), (2, a)):
        part = next(part for part in cycles(pi) if base in part)
        for x in range(m):
            s = m * base + x
            for _ in part:
                s = rel[s]
            assert s == m * base + action[x]
    fibre_orbits = list(components(a, b))
    assert len(list(components(y, z))) == len(fibre_orbits)
    assert len(list(cycles(z))) == 4 * m + len(list(cycles(a))) + len(list(cycles(b)))
    assert len(list(cycles(compose(inverse(y), z)))) == len(list(cycles(compose(a, b))))
    if search:
        predicted = set()
        for bits in product((0, 1), repeat=len(fibre_orbits)):
            which = {x: bit for part, bit in zip(fibre_orbits, bits) for x in part}
            root = tuple((q, k)[which[i % m]][i] for i in range(len(q)))
            assert compose(root, root) == compose(y, root, z)
            check_group(root, z)
            predicted.add(root)
        assert len(predicted) == 2 ** len(fibre_orbits)
        actual = mixed_roots(Q, K, y, z, m)
        assert actual == predicted, (a, b, actual - predicted, predicted - actual)


def main():
    formal_checks()
    # These tests branch only on images that survive the local graph rules.
    count = 0
    for m in (1, 2, 3):
        for a, b in product(permutations(range(m)), repeat=2):
            compare(list(a), list(b))
            count += 1
    rng = Random(239401)
    for m in (4, 5, 8, 13, 21):
        for _ in range(3):
            compare(rng.sample(range(m), m), rng.sample(range(m), m), search=False)
    print(
        "Free words verify the two lifted squares, native eliminations and relative returns."
    )
    print(
        f"Triangle propagation agrees with independent orbit choices for {count} tiny pairs."
    )


if __name__ == "__main__":
    main()
