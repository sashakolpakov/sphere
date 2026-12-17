"""Test the two-tree rotation criterion, the star-pair inverse, and the odd rung equations."""

from itertools import permutations


def cycles(p):
    unseen = set(range(len(p)))
    result = []
    while unseen:
        i = min(unseen)
        row = []
        while i in unseen:
            row.append(i)
            unseen.remove(i)
            i = p[i]
        result.append(row)
    return result


def indices(k):
    i, j = list(range(3 * k)), list(range(3 * k))
    for a in range(0, 3 * k, 3):
        i[a], i[a + 1] = a + 1, a
        j[a + 1], j[a + 2] = a + 2, a + 1
    return i, j


def tree(m, matching):
    names = {x: i for i, row in enumerate(cycles(m)) for x in row}
    parent = list(range(max(names.values()) + 1))

    def root(i):
        while i != parent[i]:
            i = parent[i]
        return i

    for x, y in enumerate(matching):
        if x < y:
            a, b = root(names[x]), root(names[y])
            if a == b:
                return False
            parent[a] = b
    return len({root(i) for i in range(len(parent))}) == 1


def admissible(p, matching):
    rows = cycles(p)
    if len(rows) != 1:
        return False
    stack, seen = [], set()
    for i in rows[0]:
        if i == matching[i]:
            continue
        edge = min(i, matching[i])
        if edge not in seen:
            seen.add(edge)
            stack.append(edge)
        elif stack.pop() != edge:
            return False
    return not stack


def check_stars(order):
    k = len(order) + 1
    m = list(range(3 * k))
    for row in ([1] + [3 * i for i in range(1, k)], [0, 2] + [3 * i + 2 for i in order]):
        for a, b in zip(row, row[1:] + row[:1]):
            m[a] = b
    i, j = indices(k)
    s = [m[d] for d in i]
    x = [m[d] for d in j]
    assert admissible(s, i) and admissible(x, j)
    assert all(s[3 * h] == 3 * h + 1 and x[3 * h + 2] == 3 * h + 1 for h in range(1, k))
    names = {}
    dart = m[1]
    while dart != 1:
        names[j[i[dart]]] = len(names) + 1
        dart = m[dart]
    observed = []
    dart = m[2]
    while dart != 0:
        observed.append(names[dart])
        dart = m[dart]
    assert tuple(observed) == order


def reduce_word(word, t):
    out = []
    for a in word:
        if out and (out[-1] == -a or a == t == out[-1]):
            out.pop()
        else:
            out.append(a)
    return out


def check_rungs(height):
    b = len(height)
    assert b % 2
    t = 1 + max(abs(x) for w in height for x in w)
    pref = [[]]
    for j in range(1, b):
        pref.append(reduce_word(pref[-1] + height[j], t))
    assert not reduce_word(pref[-1] + height[0], t)
    step = (b + 1) // 2
    z = [reduce_word([-v for v in reversed(pref[j])] + [t] + pref[(j + step - 1) % b], t)
         for j in range(b)]
    for j in range(b):
        nxt = (j + step) % b
        assert not reduce_word(z[j] + height[nxt] + z[nxt], t)
    visited = set()
    j = side = 0
    while (j, side) not in visited:
        visited.add((j, side))
        j, side = (j + step) % b, side ^ 1
    assert len(visited) == 2 * b


if __name__ == '__main__':
    for k in (1, 2):
        i, j = indices(k)
        for m in permutations(range(3 * k)):
            for pairing in (i, j):
                assert tree(m, pairing) == admissible([m[d] for d in pairing], pairing)
    for k in (3, 5, 7, 9):
        for order in permutations(range(1, k)):
            check_stars(order)
    for size in (1, 9, 37, 101):
        check_rungs([[]] + [[h] for h in range(1, size + 1)] + [[-h] for h in range(size, 0, -1)])
    print('Tree criterion, star-pair recovery through 8! orders, and nested rung equations verified.')
