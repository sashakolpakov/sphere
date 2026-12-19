"""Read peripheral and based coefficient words for the unrestricted ten-site lift."""

from math import isqrt

from verify_ten_sheet_voltage_chart import A, P, cycles, inverse


def reduced(word):
    result = []
    for x in word:
        if result and result[-1] == -x:
            result.pop()
        else:
            result.append(x)
    return tuple(result)


def cyclic(word):
    word = reduced(word)
    while len(word) > 1 and word[0] == -word[-1]:
        word = word[1:-1]
    return min((word[i:] + word[:i] for i in range(len(word))), default=())


def check():
    b, a = (1,), (2,)
    h = b
    k = reduced(b + inverse(a) + inverse(b) + a)
    s = reduced(inverse(b) + inverse(k) + inverse(h))
    potential = ((), h + a, h + h + a, h + h + a, h + a, (),
                 b, k + b, b, a)
    t = tuple(A[A[j]] for j in range(10))
    arrows = {}
    for j in range(10):
        v = t[j]
        seam = h if v == 0 else k if v == 5 else ()
        weight = reduced(inverse(potential[j]) + seam + potential[v])
        arrows[j, "t"] = v, weight
        arrows[v, "T"] = j, inverse(weight)
        p_seam = s if P[j] == 0 else ()
        arrows[j, "p"] = P[j], p_seam
        arrows[P[j], "P"] = j, inverse(p_seam)

    def walk(j, word):
        result = []
        for x in word:
            j, label = arrows[j, x]
            result.extend(label)
        return j, reduced(result)

    assert walk(0, "ttttt") == (0, h)
    assert walk(5, "ttttt") == (5, k)
    u = inverse(b) + inverse(a) + b
    x = b + a
    expected = {
        ("pttt", 3): cyclic(x),
        ("pttt", 5): cyclic(inverse(a)),
        ("PTTTTTP", 1): cyclic(inverse(x) + u + a + inverse(u)),
    }
    adj = [[] for _ in t]
    for family in ("pttt", "ttp", "PTTTTTP"):
        paths = [walk(j, family) for j in range(10)]
        for row in cycles(tuple(j for j, _ in paths)):
            label = cyclic(letter for i in row for letter in paths[i][1])
            assert label == expected.get((family, min(row)), ())
        if family != "PTTTTTP":
            for j, (v, weight) in enumerate(paths):
                adj[j].append((v, weight))
                adj[v].append((j, inverse(weight)))

    paths = {0: ()}
    stack = [0]
    while stack:
        j = stack.pop()
        for v, weight in adj[j]:
            if v not in paths:
                paths[v] = reduced(paths[j] + weight)
                stack.append(v)
    assert len(paths) == 10
    based = {reduced(paths[j] + w + inverse(paths[v]))
             for j in range(10) for v, w in adj[j]}
    # A common conjugation changes the reference lift. These are full
    # based words, so this check also identifies the coefficient subgroup.
    based = {reduced(inverse(b) + w + b) for w in based}
    y = reduced(u + a + inverse(u))
    assert based == {(), x, inverse(x), y, inverse(y)}


def check_long_returns(size):
    """Check the two ten-site seam words on a prescribed fibre action."""
    def multiply(left, right):
        return tuple(right[j] for j in left)

    def undo(permutation):
        return tuple(sorted(range(size), key=permutation.__getitem__))

    r = isqrt(size)
    x = tuple((i + 1) % size for i in range(size))
    a = list(range(size))
    start = r + (r % 2)
    first = list(range(start, start + 2*r, 2))
    last_even = size - (size % 2)
    rest = list(range(start + 2*r, last_even, 2))
    for row in [first] + [rest[i:i+3] for i in range(0, len(rest), 3)]:
        for i, j in zip(row, row[1:] + row[:1]):
            a[i] = j
    a = tuple(a)
    commutator = multiply(a, multiply(undo(x), multiply(undo(a), x)))
    assert multiply(commutator, a) == multiply(a, commutator)
    assert 1 + len(tuple(cycles(a))) + len(tuple(cycles(multiply(undo(x), a)))) == size + 2
    b = multiply(x, undo(a))
    k = multiply(b, multiply(undo(a), multiply(undo(b), a)))
    assert max(map(len, cycles(b))) >= r - 1
    assert k[first[0]] == first[1]
    assert first in [list(row) for row in cycles(k)]


if __name__ == "__main__":
    check()
    for size in (64, 81, 997):
        check_long_returns(size)
    print("Verified the twelve face classes, both pentagon transports, the based subgroup, and the long-return construction.")
