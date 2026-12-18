"""Verify the four word systems of the two-edge Schreier tree extension."""

from collections import Counter
from itertools import permutations


def product(left, right):
    return tuple(left[i] for i in right)


def inverse(p):
    inv = [0] * len(p)
    for i, j in enumerate(p):
        inv[j] = i
    return tuple(inv)


def cycles(p):
    seen = set()
    result = []
    for i in range(len(p)):
        if i in seen:
            continue
        row = []
        while i not in seen:
            row.append(i)
            seen.add(i)
            i = p[i]
        result.append(tuple(row))
    return result


def insert_after(p, old, new):
    p[old], p[new] = new, p[old]


def extend(p, s, r, t, u):
    e, f = len(p), len(p) + 1
    pn, sn, rn = [list(q) + [e, f] for q in (p, s, r)]
    insert_after(pn, t, f)
    insert_after(pn, f, e)
    insert_after(sn, p[u], e)
    rn[e], rn[f] = f, e
    return tuple(pn), tuple(sn), tuple(rn)


def dual(p, s, r):
    return product(s, p), inverse(s), r


def systems(p, s, r):
    return p, product(r, product(s, p)), product(s, p), product(r, p)


def invert_word(word):
    return tuple(-i for i in reversed(word))


def cyclic_word(word):
    stack = []
    for i in word:
        if stack and stack[-1] == -i:
            stack.pop()
        else:
            stack.append(i)
    while len(stack) > 1 and stack[0] == -stack[-1]:
        stack = stack[1:-1]
    return min((tuple(stack[i:] + stack[:i]) for i in range(len(stack))), default=())


def word_rows(perm, alphabet):
    rows = Counter(
        cyclic_word([value for i in row for value in alphabet[i]])
        for row in cycles(perm)
    )
    rows.pop((), None)
    return rows


def recover(p, s, r):
    e, f = len(p) - 2, len(p) - 1
    assert r[e] == f and r[f] == e and s[f] == f and p[f] == e
    t, v = inverse(p)[f], inverse(s)[e]
    pn, sn = list(p[:e]), list(s[:e])
    pn[t], sn[v] = p[e], s[e]
    return (tuple(pn), tuple(sn), r[:e]), t, inverse(pn)[v]


def verify_extension(p, s, r, t, u):
    old = systems(p, s, r)
    new_chart = extend(p, s, r, t, u)
    assert recover(*new_chart) == ((p, s, r), t, u)
    new = systems(*new_chart)
    assert tuple(len(cycles(q)) for q in new) == tuple(
        len(cycles(q)) + increment for q, increment in zip(old, (0, 0, 1, 1))
    )

    # Follow the old segment strictly after u and through t, the word M y_t.
    z = []
    i = u
    while i != t:
        i = old[2][i]
        z.append(i + 1)
    old_letters = [(i + 1,) for i in range(len(p))]
    new_letters = old_letters + [tuple(z), ()]
    new_letters[t] = old_letters[t] + invert_word(z)
    for before, after in zip(old, new):
        assert word_rows(before, old_letters) == word_rows(after, new_letters)
    return new_chart


def exhaustive(max_degree):
    checked = 0
    for h in range(2, max_degree + 1):
        clock = tuple((i + 1) % h for i in range(h))
        perms = list(permutations(range(h)))
        for s in perms:
            r = product(clock, inverse(s))
            if len(cycles(s)) + len(cycles(r)) != h + 1:
                continue
            for p in perms:
                for row in cycles(product(s, p)):
                    for t, u in permutations(row, 2):
                        verify_extension(p, s, r, t, u)
                        checked += 1
    return checked


def verify_dense_chain(rounds):
    chart = ((1, 2, 0), (1, 0, 2), (2, 1, 0))
    for j in range(1, rounds + 1):
        for in_dual in (False, True):
            if in_dual:
                chart = dual(*chart)
            p, s, r = chart
            t = next(i for i in range(len(p)) if s[p[i]] != i)
            chart = verify_extension(*chart, t, s[p[t]])
            if in_dual:
                chart = dual(*chart)
        h = len(chart[0])
        counts = [len(cycles(q)) for q in systems(*chart)]
        assert len(cycles(product(chart[2], chart[1]))) == 1
        assert h == 4 * j + 3
        assert (h + 1 - sum(counts[:2]), h + 1 - sum(counts[2:])) == (2*j+2, 2*j)
    return len(chart[0])


if __name__ == "__main__":
    print(f"Directed branch extensions with exact free-word recovery: {exhaustive(4)}")
    print(f"Alternating dense chain through degree {verify_dense_chain(30)}")
