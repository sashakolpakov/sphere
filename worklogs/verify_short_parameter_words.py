"""Finite checks for short-parameter-words-in-the-universal-cubic-extension.md.

Read paths in traversal order. A signed integer denotes a variable, and a
tuple denotes a fixed permutation. No packages are required.
"""

from itertools import combinations


def identity(n):
    return tuple(range(n))


def transposition(n, i, j):
    a = list(range(n))
    a[i], a[j] = j, i
    return tuple(a)


def inverse(a):
    b = [0] * len(a)
    for i, j in enumerate(a):
        b[j] = i
    return tuple(b)


def backwards(word):
    return [-a if isinstance(a, int) else inverse(a) for a in reversed(word)]


def compose(*perms):
    y = perms[0]
    for p in perms[1:]:
        y = tuple(p[i] for i in y)
    return y


def support(a):
    return {i for i, j in enumerate(a) if i != j}


def evaluate(word, values):
    def letter(a):
        if isinstance(a, tuple):
            return a
        return values[a] if a > 0 else inverse(values[-a])

    return compose(*map(letter, word))


def witness(word, count, critical):
    """Realize count simultaneous nonclosures by partial bijections."""
    coeffs, letters = word[::2], word[1::2]
    n = len(coeffs[0])
    used = set()
    chosen = {}
    order = critical + [i for i in range(len(coeffs)) if i not in critical]
    for i in order:
        c = coeffs[i]
        for r in range(count):
            u = next(
                u
                for u in range(n)
                if u not in used
                and c[u] not in used
                and (i not in critical or u != c[u])
            )
            chosen[i, r] = u, c[u]
            used.update((u, c[u]))

    values = {}
    for i, j in enumerate(letters):
        table = values.setdefault(abs(j), {})
        for r in range(count):
            a, b = chosen[i, r][1], chosen[i + 1, r][0]
            if j < 0:
                a, b = b, a
            assert a not in table and b not in table.values()
            table[a] = b
    for j, table in values.items():
        rest = iter(sorted(set(range(n)) - set(table.values())))
        values[j] = tuple(table[i] if i in table else next(rest) for i in range(n))
    test = evaluate(word, values)
    for r in range(count):
        start = chosen[0, r][0]
        assert test[start] == chosen[len(letters), r][1] != start
    return values


def reduce_or_refute(word):
    """Pair every occurrence or produce an assignment violating the law."""
    original = word[:]
    cost = 0
    length = len(word) // 2
    while len(word) > 1:
        assert cost + 1 <= 9 ** (length - len(word) // 2)
        sizes = sorted(
            (len(support(word[2 * i])), i)
            for i in range(1, len(word) // 2)
            if word[2 * i - 1] == -word[2 * i + 1]
        )
        j = next(
            (j for j, (s, _) in enumerate(sizes, 1) if s <= 8 * j * (cost + 1)), None
        )
        if j is None:
            values = witness(word, cost + 1, [i for _, i in sizes])
            for a in original[1::2]:
                values.setdefault(abs(a), identity(len(original[0])))
            assert support(evaluate(original, values))
            return cost, False
        pairs = []
        for i in sorted(i for _, i in sizes[:j]):
            if not pairs or i > pairs[-1] + 1:
                pairs.append(i)
        assert 2 * len(pairs) >= j
        for i in reversed(pairs):
            cost += len(support(word[2 * i]))
            word[2 * i - 2 : 2 * i + 3] = [compose(word[2 * i - 2], word[2 * i + 2])]
    return cost, True


def check_witnesses():
    n = 640
    one = identity(n)
    a = transposition(n, 0, 1)
    shift = one[1:] + one[:1]
    assert reduce_or_refute([one, 1, one, 2, a, -2, one, -1, one]) == (2, True)
    assert reduce_or_refute([one, 1, a, -1, one, 2, a, -2, one]) == (4, True)
    assert reduce_or_refute([one, 1, shift, -1, one, 2, a, -2, one]) == (2, False)
    assert reduce_or_refute([one, 1, one, 2, one, -1, one, -2, one]) == (0, False)


def joined_system(n):
    """The fixed connected twisted square on n / 8 copies."""

    def repeat(a):
        return tuple(i + x for i in range(0, n, 8) for x in a)

    y = repeat((1, 3, 4, 0, 2, 6, 7, 5))
    z = repeat((2, 1, 0, 3, 5, 4, 6, 7))
    positive = repeat((1, 5, 7, 0, 2, 6, 4, 3))
    negative = (1, 2, 4, 7, 3, 6, 0, 5) + positive[8:]
    for i in range(0, n - 8, 8):
        y = compose(transposition(n, i + 6, i + 9), y)
        z = compose(z, transposition(n, i + 5, i + 8))
    seen = {0}
    while True:
        new = seen | {p[i] for p in (y, z) for i in seen}
        if new == seen:
            break
        seen = new
    assert len(seen) == n
    for k in (positive, negative):
        assert compose(k, k) == compose(z, k, y)
        killed = {k[i] for i in range(n) if z[i] == i}
        while True:
            new = set(killed)
            for s in range(n):
                row = (s, k[s], z[s])
                if sum(i in killed for i in row) >= 2:
                    new.update(row)
            if new == killed:
                break
            killed = new
        assert len(killed) == n
    return y, z, positive, negative


def indicator(n):
    """Four commutators detect precisely pi^-1({0,1}) = {1,3}."""
    u = [1, transposition(n, 0, 1), -1]
    for i, j in [(0, 1), (2, 3), (0, 4), (2, 5)]:
        a = [transposition(n, i, j)]
        u = u + a + backwards(u) + a
    return u


def rename(n, source, target):
    tail = set(range(n))
    p = dict(zip(source, target))
    p.update(zip(sorted(tail - set(source)), sorted(tail - set(target))))
    return tuple(p[i] for i in range(n))


def make_word(n, positive):
    # The active indicator is (2 5 4). Conjugate to the two disjoint
    # 3-cycles of negative * positive^-1.
    word = [positive]
    for target in [(5, 2, 3), (7, 4, 0)]:
        h = rename(n, target, (2, 5, 4))
        word += [h] + indicator(n) + [inverse(h)]
    return word


def decode(word, pair):
    """Only the images of the two supported names under the leaf gauge."""
    data = []
    while word:
        if word[0] == 1:
            assert word[:3] == [1, transposition(len(word[1]), 0, 1), -1]
            data.append(transposition(len(word[1]), *pair))
            word = word[3:]
        else:
            assert isinstance(word[0], tuple)
            data.append(word[0])
            word = word[1:]
    return compose(*data)


def check_decoder():
    n = 8
    _, _, positive, negative = joined_system(n)
    word = make_word(n, positive)
    for a, b in combinations(range(n), 2):
        pi = rename(n, (a, b), (0, 1))
        k = evaluate(word, {1: pi})
        assert k == decode(word, (a, b))
        assert k == (negative if (a, b) == (1, 3) else positive)


def check_folds():
    # A larger degree checks a genuinely partial set of good folds.
    n = 256
    y, z, positive, negative = joined_system(n)
    word = make_word(n, positive)
    pi = rename(n, (1, 3), (0, 1))
    assert evaluate(word, {1: pi}) == negative
    # One leaf for each variable excursion in K. The reverse word
    # traverses the very same excursions in reversed order.
    leaves = word.count(1)
    indices = list(range(leaves))
    square = word + word + [inverse(y)] + backwards(word) + [inverse(z)]
    leaf = indices + indices + indices[::-1]
    good_folds = set()
    bad = set()
    for s in range(n):
        x = s
        path = []
        good = True
        for a in square:
            if a == 1:
                path.append((leaf[len(path)], x))
                x = pi[x]
            elif a == -1:
                x = inverse(pi)[x]
                if x != path[-1][1]:
                    good = False
            else:
                x = a[x]
        assert x == s and len(path) == len(leaf)
        if good:
            good_folds.update(path)
        else:
            bad.add(s)
    assert 0 < len(bad) <= 2 * len(leaf) < n
    assert n * leaves - len(good_folds) <= leaves * len(bad)
    # Position j of a path on sheet x has index n*j+x. Collapse
    # constants and make both ends of every loop the common root.
    parent = list(range((len(word) + 1) * n))

    def representative(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def identify(a, b):
        parent[representative(a)] = representative(b)

    for x in range(n):
        identify(0, x)
        identify(0, n * len(word) + x)
    for i, c in enumerate(word):
        if isinstance(c, tuple):
            for x, y in enumerate(c):
                identify(n * i + x, n * (i + 1) + y)
    positive_edges = [i for i, c in enumerate(word) if c == 1]

    def rank(edges):
        vertices = sum(i == p for i, p in enumerate(parent))
        return edges - vertices + 1

    def fold(j, x):
        i = positive_edges[j]
        assert word[i + 2] == -1
        a, b = n * i + x, n * (i + 3) + x
        u, v = n * (i + 1) + pi[x], n * (i + 2) + pi[x]
        if (j, x) in good_folds:
            assert representative(u) == representative(v)
        identify(a, b)
        identify(u, v)

    edges = 2 * n * leaves
    assert rank(edges) == n
    for j, x in good_folds:
        fold(j, x)
        edges -= 1
    after_good = rank(edges)
    assert after_good <= len(bad)
    for j in indices:
        for x in range(n):
            if (j, x) not in good_folds:
                fold(j, x)
                edges -= 1
    after_all = rank(edges)
    assert after_all == leaves and after_all <= after_good + n * leaves - len(
        good_folds
    )
    return n, len(bad), leaves, after_good, after_all


def reduced(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def check_sparse():
    # A cycle of length eight contributes two private arrows, with all
    # other arrows known. The input path reads a full cycle and then an
    # extra pair of mutually inverse calls through a second permutation.
    _, z, k, _ = joined_system(8)
    cycle = tuple(range(1, 8)) + (0,)
    extra = inverse(k)
    word = [1] * 8 + [2, -2, k]
    assert evaluate(word, {1: cycle, 2: extra}) == k
    known = {i: cycle[i] for i in range(8) if i not in {0, 2}}
    paths = []
    for s in range(8):
        private = []
        x = s
        for _ in range(8):
            if x not in known:
                private.append(x + 1)
            x = cycle[x]
        paths.append(reduced(private + [x + 9, -x - 9]))
    rels = [
        reduced(paths[s] + paths[k[s]] + tuple(backwards(paths[z[s]])))
        for s in range(8)
    ]
    # The two path words do not commute, have rank two and both occur
    # as relators. All eight relation words are nonempty.
    assert set(paths) == {(1, 3), (3, 1)}
    assert all(rels) and set(paths) <= set(rels)
    # The reduced path at zero already includes both private letters.
    # Supply only this starting name and its full ten query answers.
    answers = tuple(range(1, 8)) + (0, extra[0], 0)
    x = 0
    for y in answers[:8]:
        known[x] = y
        x = y
    known_extra = {x: answers[8]}
    assert answers[9] == x
    for s in range(8):
        x = s
        for _ in range(8):
            x = known[x]
        if s == 0:
            y = known_extra[x]
            x = next(i for i in known_extra if known_extra[i] == y)
        # At other starts the masks skip the whole inverse pair.
        assert k[x] == k[s]


if __name__ == "__main__":
    check_sparse()
    check_witnesses()
    check_decoder()
    n, bad, leaves, partial, full = check_folds()
    print(
        f"Checked witnesses and all 28 supported pairs. Degree {n}, {bad} bad starts, "
        f"{leaves} leaves, ranks {partial} and {full} after partial and full folds."
    )
