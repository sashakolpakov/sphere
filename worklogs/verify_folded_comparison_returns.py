"""Check the free-word formula on the folded comparison tree."""

from collections import defaultdict
from itertools import chain, permutations
from math import gcd
from random import Random

from verify_cross_cycle_label_exchanges import smith
from verify_crossing_comparison_pairing import rank
from verify_modular_corner_returns import cycles


def product(a, b):
    return tuple(a[j] for j in b)


def inverse(a):
    result = list(a)
    for i, j in enumerate(a):
        result[j] = i
    return tuple(result)


def reverse(word):
    return tuple(-letter for letter in reversed(word))


def reduce_word(word):
    reduced = []
    for letter in word:
        if letter and reduced and reduced[-1] == -letter:
            reduced.pop()
        elif letter:
            reduced.append(letter)
    return tuple(reduced)


def cyclic(word):
    word = reduce_word(word)
    while word and word[0] == -word[-1]:
        word = word[1:-1]
    return min((word[i:] + word[:i] for i in range(len(word))), default=())


def labels(parts, n):
    result = [None] * n
    for name, part in enumerate(parts):
        for site in part:
            result[site] = name
    return result


class Components:
    def __init__(self, n):
        self.parent = list(range(n))

    def root(self, i):
        while i != self.parent[i]:
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i

    def join(self, i, j):
        a, b = self.root(i), self.root(j)
        if a == b:
            return False
        self.parent[a] = b
        return True


def folded_words(p, s, t):
    n = len(p)
    u = product(inverse(t), s)
    c = product(p, s)
    parts = sorted(cycles(c), key=lambda row: -len(row))
    black = labels(cycles(s), n)
    offset = max(black) + 1
    white = [offset + j for j in labels(cycles(u), n)]
    folded = Components(n + 1)
    for row in parts:
        for j in row[1:]:
            folded.join(black[row[0]], black[j])
            folded.join(white[row[0]], white[j])
    tree = Components(n + 1)
    z = [0] * n
    generator_count = 0
    repeated_cotree = False
    for row in parts:
        i = row[0]
        if not tree.join(folded.root(black[i]), folded.root(white[i])):
            generator_count += 1
            repeated_cotree |= len(row) > 1
            for j in row:
                z[j] = generator_count
    neighbours = defaultdict(list)
    for b, w, letter in zip(black, white, z):
        neighbours[b].append((w, letter))
        neighbours[w].append((b, -letter))
    frame = {0: ()}
    stack = [0]
    while stack:
        i = stack.pop()
        for j, letter in neighbours[i]:
            if j not in frame:
                frame[j] = reduce_word((*frame[i], letter))
                stack.append(j)
    assert len(frame) == n + 1
    x = [reduce_word(frame[black[i]] + reverse(frame[black[p[i]]])) for i in range(n)]
    for i in range(n):
        assert x[i] == reduce_word(frame[white[inverse(t)[i]]] + reverse(frame[white[p[i]]]))
    return u, c, z, x, generator_count, repeated_cotree


def binary_word(word):
    result = 0
    for letter in word:
        result ^= 1 << (abs(letter) - 1)
    return result


def check_partial_words(s, u, c, z, is_forest):
    n = len(c)
    sigma = product(inverse(s), c) + tuple(n+i for i in inverse(u))
    matches = list(range(2*n))
    signs = [0] * (2*n)
    exposed = []
    for i in range(n):
        if c[i] == i and z[i]:
            exposed.append(i)
        else:
            matches[i], matches[n+i] = n+i, i
            signs[i], signs[n+i] = z[i], -z[i]

    all_splits = True
    for k in exposed:
        old = product(sigma, matches)
        positive = [old[k]]
        while positive[-1] not in (k, n+k):
            positive.append(old[positive[-1]])
        splits = positive[-1] == n+k
        all_splits &= splits
        matches[k], matches[n+k] = n+k, k
        signs[k], signs[n+k] = z[k], -z[k]
        if splits:
            negative = [old[n+k]]
            while negative[-1] != k:
                negative.append(old[negative[-1]])
            first = tuple(signs[i] for i in positive[:-1])
            second = tuple(signs[i] for i in negative[:-1])
            new = product(sigma, matches)
            for start, expected in ((k, (z[k],)+second), (n+k, (-z[k],)+first)):
                sheet = new[start]
                word = [signs[start]]
                while sheet != start:
                    word.append(signs[sheet])
                    sheet = new[sheet]
                assert tuple(word) == expected
    assert all_splits == is_forest


def check(p, s, t):
    n = len(p)
    u, c, z, x, free_rank, repeated_cotree = folded_words(p, s, t)
    native = [p, product(t, p), product(s, p), product(product(t, inverse(s)), p)]
    native_rows = [cycles(a) for a in native]
    images = [[cyclic(chain.from_iterable(x[i] for i in row)) for row in rows]
              for rows in native_rows]
    assert not any(chain.from_iterable(images[:3]))
    b = product(product(inverse(s), c), inverse(u))
    word_pairs = [(z[i], -z[j]) for i, j in enumerate(inverse(u))]
    final = [cyclic(chain.from_iterable(word_pairs[i] for i in row)) for row in cycles(b)]
    assert sorted(images[3]) == sorted(final)
    direct = [sum(1 << j for j in row) for rows in native_rows for row in rows]
    g = (n + 1 - len(native_rows[0]) - len(native_rows[1])) // 2
    assert free_rank <= g
    direct_deficit = n - rank(direct)
    residual_deficit = free_rank - rank([binary_word(word) for word in final])
    if free_rank == g:
        assert direct_deficit == residual_deficit
    else:
        assert direct_deficit > 0
    retained = {z[row[0]]: row for row in cycles(c) if z[row[0]]}
    multiple = [row for row in retained.values() if len(row) > 1]
    assert repeated_cotree == bool(multiple)
    final_parts = cycles(b)
    owner = labels(final_parts, n)
    components = Components(len(final_parts))
    forest = True
    for row in retained.values():
        if len(row) == 1:
            k = row[0]
            forest &= components.join(owner[k], owner[u[k]])
    check_partial_words(s, u, c, z, forest)
    if not forest:
        assert residual_deficit > 0
    if not multiple:
        assert forest == (residual_deficit == 0)
    if free_rank == g and forest and len(multiple) == 1:
        totals = defaultdict(int)
        for k in multiple[0]:
            totals[components.root(owner[k])] += 1
            totals[components.root(owner[u[k]])] -= 1
        order = gcd(*totals.values())
        matrix = [[int(j in row) for j in range(n)] for rows in native_rows for row in rows]
        diagonal = smith(matrix)
        assert diagonal == ([1] * (n-1) + ([order] if order else []))
    return free_rank, direct_deficit, repeated_cotree


def main():
    cases = 0
    for n in range(1, 6):
        t = tuple((i+1) % n for i in range(n))
        for s in permutations(range(n)):
            if len(cycles(s)) + len(cycles(product(inverse(t), s))) != n+1:
                continue
            for p in permutations(range(n)):
                check(p, s, t)
                cases += 1
    rng = Random(817)
    for n in (12, 23, 64):
        t = tuple((i+1) % n for i in range(n))
        for _ in range(100):
            # Take a truncated transposition factorization of the full cycle.
            s = list(t)
            for _ in range(rng.randrange(n)):
                candidates = [row for row in cycles(s) if len(row) > 1]
                i, j = rng.sample(rng.choice(candidates), 2)
                s[i], s[j] = s[j], s[i]
            p = list(range(n))
            rng.shuffle(p)
            check(p, s, t)
            cases += 1
    print(f"Checked signed words, free ranks, singleton forests and cyclic quotients on {cases} inputs.")


if __name__ == "__main__":
    main()
