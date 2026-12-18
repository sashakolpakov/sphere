"""Trace the cap and split rows and the interface degrees of the symbolic strip seed."""

from verify_nine_k33_returns import cyclic_word, inverse


def cycles(p):
    unseen = set(range(len(p)))
    result = []
    while unseen:
        i = min(unseen)
        part = []
        while i in unseen:
            unseen.remove(i)
            part.append(i)
            i = p[i]
        result.append(part)
    return result


def rotation(t, f):
    back = inverse(t)
    return [back[i] for i in f]


def after(part, site):
    i = part.index(site) + 1
    return part[i:] + part[:i - 1]


def split(t, states, r, s):
    u, v = len(t), len(t) + 1
    new_t = t + [t[r], t[s]]
    new_t[r], new_t[s] = u, v
    for f in states:
        old = next(part for part in cycles(rotation(t, f)) if r in part)
        assert s in old
        f.extend([v, u])
        new = cycles(rotation(new_t, f))
        first = next(part for part in new if u in part)
        second = next(part for part in new if v in part)
        assert first != second
        # The two rows are L first_tail and L^-1 second_tail after basing.
        original = after(first, u) + after(second, v)
        assert cyclic_word([i + 1 for i in original]) == cyclic_word([i + 1 for i in old])
    return new_t, u


def check(g):
    n = 4 * g
    t = list(range(1, n)) + [0]
    x = [i ^ 2 for i in range(n)]
    left = [(i ^ 2) if i % 2 else i for i in range(n)]
    right = [i if i % 2 else (i ^ 2) for i in range(n)]
    states = (left, x, right)
    a_rows = {tuple(sorted(row)) for row in cycles(rotation(t, right))}
    b_rows = {tuple(sorted(row)) for row in cycles(rotation(t, left))}
    for i in range(0, n, 4):
        assert (i, i + 1) in a_rows and (i + 1, i + 2) in b_rows
        assert left[i] == i and left[i + 1] == x[i + 1]
        assert right[i + 1] == i + 1 and right[i] == x[i]
    r = n - 1
    for block in range(g - 2, -1, -1):
        t, r = split(t, states, r, 4 * block + 3)
    assert len(cycles(t)) == 1
    assert set(map(len, cycles(x))) == {2}
    vertices = cycles(rotation(t, x))
    assert sorted(map(len, vertices)) == [5, 5] + [6] * (g - 2)
    assert [sorted(i for i in part if i < n) for part in vertices] == [
        list(range(i, i + 4)) for i in range(0, n, 4)
    ]
    assert (len(t) + 1 - len(cycles(x)) - len(vertices)) // 2 == g


if __name__ == "__main__":
    for genus in (2, 7, 23, 61):
        check(genus)
    print("All cap rows, split-row products and interface degrees agree at genera 2, 7, 23, 61.")
