"""Reconstruct every based quaternion return as an exact word in 17 named returns."""

from itertools import combinations


UNITS = (1, 2, 7)
TREE = {2, 3, 14, 15, 16, 20, 21}
# Each pair replaces the current generator belonging to a cotree edge by a return.
PIVOTS = (
    (1, 19), (5, 18), (11, 22), (7, 1), (0, 13), (23, 12),
    (13, 7), (12, 6), (3, 17), (6, 10), (14, 23), (19, 9),
    (18, 24), (15, 5), (22, 11), (17, 4), (9, 8),
)
RESIDUAL = (2, 4, 8, 10, 16, 20, 21)


def multiply(x, y):
    """Right product in the order 1,i,j,k,-1,-i,-j,-k."""
    a, b = x % 4, y % 4
    if a == 0 or b == 0:
        unit, negate = a or b, False
    elif a == b:
        unit, negate = 0, True
    else:
        unit, negate = 6-a-b, (a-b) % 3 == 1
    return unit + 4 * ((x >= 4) ^ (y >= 4) ^ negate)


def inverse(word):
    return [-a for a in reversed(word)]


def reduce_word(word):
    result = []
    for a in word:
        if result and result[-1] == -a:
            result.pop()
        else:
            result.append(a)
    return result


def cyclic_length(word):
    start, end = 0, len(word)
    while end-start > 1 and word[start] == -word[end-1]:
        start += 1
        end -= 1
    return end-start


def trace_returns():
    """Return the 24 signed edge words, and the three vertices of each triangle."""
    words, triangles = [], []
    for g in range(8):
        for i in range(3):
            word, vertices, h = [], [g], g
            for j, sign in ((i, -1), ((i+2) % 3, 1), ((i+1) % 3, -1), (i, 1), (i, 1)):
                new_h = multiply(h, UNITS[j] ^ (4 if sign == -1 else 0))
                start = h if sign == 1 else new_h
                word.append(sign*(1+3*start+j))
                vertices.append(new_h)
                h = new_h
            assert h == g and vertices[1] == vertices[4] and word[0] == -word[-1]
            words.append(word)
            triangles.append(frozenset(vertices[1:4]))
    return words, triangles


def substitute(word, edge, replacement):
    opposite = inverse(replacement)
    return reduce_word(a for d in word for a in
                       (replacement if d == edge else opposite if d == -edge else [d]))


def reconstruct():
    """Output tokens ±(25+j) denote the literal named returns U_j and their inverses."""
    words, _ = trace_returns()
    original = [reduce_word(a for a in w if abs(a) not in TREE) for w in words]
    words = original.copy()
    for j, edge in PIVOTS:
        word = words[j]
        assert sum(abs(a) == edge for a in word) == 1
        pos = next(i for i, a in enumerate(word) if abs(a) == edge)
        replacement = inverse(word[:pos]) + [25+j] + inverse(word[pos+1:])
        if word[pos] < 0:
            replacement = inverse(replacement)
        words = [substitute(w, edge, replacement) for w in words]
    basis = {j for j, _ in PIVOTS}
    assert sorted(set(range(24))-basis) == list(RESIDUAL)
    assert all(words[j] == [25+j] for j in basis)
    for j, word in enumerate(words):
        assert all(abs(t)-25 in basis for t in word)
        # Completely independent check of every equality back in the cotree edge basis.
        expansion = (a for t in word for a in
                     (original[t-25] if t > 0 else inverse(original[-t-25])))
        assert reduce_word(expansion) == original[j]
    return words


def verify_graph():
    all_edges = {frozenset((g, multiply(g, s))) for g in range(8) for s in UNITS}
    assert len(all_edges) == 24
    assert all(frozenset((g, g ^ 4)) not in all_edges for g in range(8))
    seen = {0}
    while True:
        reached = seen.copy()
        for d in TREE:
            g, i = divmod(d-1, 3)
            pair = {g, multiply(g, UNITS[i])}
            if pair & seen:
                reached.update(pair)
        if reached == seen:
            break
        seen = reached
    assert len(seen) == 8 and len(TREE) == 7
    _, triangles = trace_returns()
    assert len(set(triangles)) == 24
    tetrahedra = [frozenset(t) for t in combinations(range(8), 4)
                  if len({g % 4 for g in t}) == 4]
    equators = []
    for g in range(8):
        equator = frozenset(multiply(g, unit ^ 4) for unit in UNITS)
        equators.append(equator)
        for apex in (g, g ^ 4):
            assert all(frozenset((*pair, apex)) in triangles for pair in combinations(equator, 2))
        assert all((equator | {apex}) in tetrahedra for apex in (g, g ^ 4))
        assert equator not in triangles
    assert len(set(equators)) == 8
    assert all(sum(e <= t for e in equators) == 1 for t in tetrahedra)


if __name__ == '__main__':
    verify_graph()
    rows = reconstruct()
    print('Seven residual word lengths:', [len(rows[j]) for j in RESIDUAL])
    print('Total cyclic length:', sum(cyclic_length(rows[j]) for j in RESIDUAL))
    assert sum(len(rows[j]) for j in RESIDUAL) == 201
    assert sum(cyclic_length(rows[j]) for j in RESIDUAL) == 115
