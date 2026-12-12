"""Recover local permutations solely from the cyclic equality pattern of a word."""

from itertools import permutations, product
from math import factorial, isqrt
from random import Random


def factors(word):
    """Duval factorization of a finite word into nonincreasing Lyndon factors."""
    i = 0
    while i < len(word):
        j, k = i + 1, i
        while j < len(word) and word[k] <= word[j]:
            k = i if word[k] < word[j] else k + 1
            j += 1
        length = j - k
        while i <= k:
            yield word[i:i + length]
            i += length


def encode(tables, b, depth):
    contexts = b ** (depth - 1)
    n = contexts * b
    rule = [u*b + tables[u][a] for a in range(b) for u in range(contexts)]
    seen = set()
    roots = []
    for i in range(n):
        if i not in seen:
            roots.append(i)
            state = i
            while state not in seen:
                seen.add(state)
                state = rule[state]
            assert state == i
    # The extra singleton states appear last in the meridian, in reverse
    # alphabet order, then the origin marker. These strands start as identities.
    rule.extend(range(n, n + b + 1))
    roots.extend(range(n, n + b + 1))
    following = {root: roots[i - 1] for i, root in enumerate(roots)}
    start = n + b
    state = start
    word = []
    while True:
        word.append(state // contexts if state < n else n + b - 1 - state)
        dest = rule[state]
        state = following.get(dest, dest)
        if state == start:
            break
    assert len(word) == n + b + 1
    return tuple(word)


def decode(reading, b, depth):
    """An unoriented edge can supply two readings. Try both after finding the marker."""
    counts = {}
    for x in reading:
        counts[x] = counts.get(x, 0) + 1
    marker, = [x for x in counts if counts[x] == 1]
    origin = reading.index(marker)
    contexts = b ** (depth - 1)
    for sign in (-1, 1):
        seq = [reading[(origin + sign*i) % len(reading)] for i in range(1, len(reading))]
        names = {x: i for i, x in enumerate(seq[:b])}
        if len(names) != b:
            continue
        rows = [[None] * b for _ in range(contexts)]
        valid = True
        for w in factors(tuple(names[x] for x in seq[b:])):
            for i, a in enumerate(w):
                u = 0
                for k in range(1, depth):
                    u = b*u + w[(i+k) % len(w)]
                if rows[u][a] is not None:
                    valid = False
                rows[u][a] = w[(i+depth) % len(w)]
        if valid and all(set(row) == set(range(b)) for row in rows):
            yield tuple(map(tuple, rows))


def three_stages(matching):
    """Edge-colour a small regular packet multigraph using exhaustive Hall matchings."""
    width = isqrt(len(matching) - 1) + 1
    padded = tuple(matching) + tuple(range(len(matching), width**2))
    remaining = [[[] for _ in range(width)] for _ in range(width)]
    for site, target in enumerate(padded):
        remaining[site // width][target // width].append((site % width, target % width))
    inputs = [[None] * width for _ in range(width)]
    middle = []
    outputs = [[None] * width for _ in range(width)]
    for colour in range(width):
        factor = next(p for p in permutations(range(width))
                      if all(remaining[u][v] for u, v in enumerate(p)))
        middle.append(factor)
        for u, v in enumerate(factor):
            a, b = remaining[u][v].pop()
            inputs[u][a] = colour
            outputs[v][colour] = b
    return tuple(map(tuple, inputs + middle + outputs))


def check_three_stages(matching):
    stages = three_stages(matching)
    width = len(stages) // 3
    alphabet = 2 * width
    slots = stages + (tuple(range(width)),) * width
    rows = tuple(slots[2*i] + tuple(width + x for x in slots[2*i + 1])
                 for i in range(alphabet))
    for record in decode(encode(rows, alphabet, 2), alphabet, 2):
        if record != rows:
            continue
        stages_read = []
        for row in record:
            stages_read.extend([row[:width], tuple(x - width for x in row[width:])])
        for site, target in enumerate(matching):
            u, a = divmod(site, width)
            colour = stages_read[u][a]
            v = stages_read[width + colour][u]
            b = stages_read[2*width + v][colour]
            assert width * v + b == target
        return
    raise AssertionError("The combined edge lost the three switching stages")


def main():
    rng = Random(45671)
    tested = 0
    for b, depth, exhaustive in ((2, 2, True), (2, 3, True), (2, 4, True),
                                 (3, 2, True), (4, 2, False), (3, 4, False)):
        contexts = b ** (depth-1)
        letters = tuple(permutations(range(b)))
        samples = (product(letters, repeat=contexts) if exhaustive else
                   (tuple(rng.choice(letters) for _ in range(contexts)) for _ in range(120)))
        distinct = set()
        for rows in samples:
            word = encode(rows, b, depth)
            if exhaustive:
                assert word not in distinct
                distinct.add(word)
            rename = rng.sample(range(550, 900), b+1)
            word = tuple(rename[x+1] for x in word)
            cut = rng.randrange(len(word))
            word = word[cut:] + word[:cut]
            if rng.randrange(2):
                word = word[::-1]
            assert rows in decode(word, b, depth)
            tested += 1
        if exhaustive:
            assert len(distinct) == factorial(b) ** contexts
    print(f"{tested} local table systems recovered after origin, direction and alphabet were erased.")
    matchings = 0
    for size in range(1, 7):
        for matching in permutations(range(size)):
            check_three_stages(matching)
            matchings += 1
    for size in (8, 9, 10, 16, 24, 25):
        for _ in range(12):
            check_three_stages(rng.sample(range(size), size))
            matchings += 1
    print(f"{matchings} original bank matchings recovered from the three stages on one edge.")


if __name__ == "__main__":
    main()
