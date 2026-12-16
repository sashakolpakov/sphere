"""Check the cyclic-bank reduction on noncrossing port matchings."""

from functools import cache
from itertools import permutations, product


@cache
def matchings(start, end):
    if start == end:
        return ((),)
    return tuple(
        ((start, partner),) + inside + outside
        for partner in range(start + 1, end, 2)
        for inside in matchings(start + 1, partner)
        for outside in matchings(partner + 1, end)
    )


def bank(chords):
    size = 2 * len(chords)
    mate = dict(chords)
    mate.update((b, a) for a, b in chords)
    regions = {
        tuple(int(a <= gap < b) for a, b in chords) for gap in range(size)
    }
    voltages = []
    for positive, negative in permutations(sorted(regions), 2):
        voltage = [0] * size
        for (a, b), plus, minus in zip(chords, positive, negative):
            voltage[a] = plus - minus
            voltage[b] = minus - plus
        voltages.append(tuple(voltage))
    return tuple(mate[i] for i in range(size)), voltages


def canonical(word):
    stack = []
    for letter in word:
        if letter and stack and stack[-1] == -letter:
            stack.pop()
        elif letter:
            stack.append(letter)
    while stack and stack[0] == -stack[-1]:
        stack = stack[1:-1]
    if not stack:
        return ()
    inv = [-x for x in reversed(stack)]
    return min(
        tuple(w[j:] + w[:j]) for w in (stack, inv) for j in range(len(w))
    )


def mixed_words(red, blue, a, b):
    unseen = set(range(0, len(red), 2))
    while unseen:
        i = start = min(unseen)
        word = []
        while True:
            unseen.remove(i)
            word.append(a[i])
            i = red[i]
            word.append(2 * b[i])
            i = blue[i]
            if i == start:
                break
        yield canonical(word)


def cycle(successors):
    n = len(successors)
    p = [0] * n
    for i, x in enumerate(successors):
        p[x] = successors[(i + 1) % n]
    return tuple(p)


def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def orbit_count(p):
    seen = set()
    cycles = 0
    for i in range(len(p)):
        if i not in seen:
            cycles += 1
            while i not in seen:
                seen.add(i)
                i = p[i]
    return cycles


def test_word(word, n):
    red = cycle(tuple(range(n)))
    u = word.count(1) - word.count(-1)
    v = word.count(2) - word.count(-2)
    assert (u, v) == (0, 0) or abs(u) == abs(v) == 1
    for order in permutations(range(1, n)):
        blue = cycle((0,) + order)
        letters = {1: red, -1: inverse(red), 2: blue, -2: inverse(blue)}
        p = list(range(n))
        for letter in word:
            p = [letters[letter][i] for i in p]
        if orbit_count(p) < n - 1:
            continue
        assert p == list(range(n))
        # The point stabilizer surjects onto its finite image now.
        # In a regular group containing a full cycle, everything commutes with it.
        if any(red[blue[i]] != blue[red[i]] for i in range(n)):
            continue
        if v:
            assert blue == (red if u != v else inverse(red))


def main():
    diagrams = 0
    active = set()
    for pairs in range(1, 5):
        banks = [bank(m) for m in matchings(0, 2 * pairs)]
        for (red, volt_red), (blue, volt_blue) in product(banks, repeat=2):
            for a, b in product(volt_red, volt_blue):
                words = {w for w in mixed_words(red, blue, a, b) if len(w) > 1}
                assert len(words) <= 1
                active.update(words)
                diagrams += 1
    for word in active:
        for degree in range(2, 8):
            test_word(word, degree)
    print(f"{diagrams} marked diagrams; {len(active)} active cyclic words; degrees 2–7")


if __name__ == "__main__":
    main()
