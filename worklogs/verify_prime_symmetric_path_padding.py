"""Check the prime-index padding directly on signed four-matching return words."""

from itertools import combinations, permutations
from math import isqrt
from random import Random

from verify_two_rail_involution_path import after, cycles, inverse, product


def least_prime_above(x):
    y = x + 1
    while any(y % k == 0 for k in range(2, isqrt(y) + 1)):
        y += 1
    return y


def defect(p):
    return sum((len(orbit) - 1) // 2 for orbit in cycles(p))


def signed_rows(table, old_size):
    result = {}
    for i, j in combinations(range(4), 2):
        rot = product(inverse(table[j]), table[i])
        words = []
        for orbit in cycles(rot):
            word = []
            for x in orbit:
                if i and x < old_size:
                    word.append(i * old_size + x + 1)
                if j and rot[x] < old_size:
                    word.append(-(j * old_size + rot[x] + 1))
            if word:
                words.append(min(tuple(word[k:] + word[:k]) for k in range(len(word))))
        result[i, j] = sorted(words)
    return result


def pad(table, row, tail, length):
    n = len(table[0])
    extended = [list(p) + list(range(n, n + length)) for p in table]
    p = extended[row]
    destination = p[tail]
    p[tail] = n
    for x in range(n, n + length - 1):
        p[x] = x + 1
    p[-1] = destination
    padded = tuple(tuple(p) for p in extended)
    assert signed_rows(padded, n) == signed_rows(table, n)
    return padded


def remove(table, row, deleted):
    keep = [x for x in range(len(table[0])) if x not in deleted]
    index = {x: i for i, x in enumerate(keep)}
    result = []
    for i, p in enumerate(table):
        if i != row:
            assert all(p[x] == x for x in deleted)
        restored = []
        for x in keep:
            y = p[x]
            while y in deleted:
                y = p[y]
            restored.append(index[y])
        result.append(tuple(restored))
    return tuple(result)


def check(original, rng):
    n = len(original[0])
    h = least_prime_above(2 * (n + 1))
    table = original
    b_marked = (n - len(cycles(table[2]))) % 2 == 0
    if b_marked:
        table = pad(table, 2, rng.randrange(n), 1)
    m = len(table[0])
    tail = rng.randrange(m)
    table = pad(table, 1, tail, h - m)
    ident, a, b, c = table
    clock = after(c, b, a)
    assert len(cycles(clock)) == 1
    assert (h - len(cycles(b))) % 2 == 1
    string = set()
    x = tail
    for _ in range(h - m):
        x = a[x]
        string.add(x)
    restored = remove(table, 1, string)
    if b_marked:
        restored = remove(restored, 2, {n})
    assert restored == original

    orbit = []
    x = clock[tail]
    for _ in range(h):
        orbit.append(x)
        x = clock[x]
    old_interval = orbit[h - m:]
    support = [i for i, x in enumerate(old_interval) if b[x] != x]
    distance = max(support) - min(support)
    shift = ident
    for _ in range(distance):
        shift = product(clock, shift)
    moved = after(shift, b, inverse(shift))
    comm = after(b, moved, inverse(b), inverse(moved))
    assert [len(rot) for rot in cycles(comm) if len(rot) > 1] == [3]
    for j, reference in enumerate(table):
        normalized = [product(inverse(reference), row) for i, row in enumerate(table) if i != j]
        assert sum(map(defect, normalized)) >= (h - m) // 2
        # An independent elementary Nielsen basis, with word lengths 3,1,1.
        left, middle, right = normalized
        changed = (after(middle, left, inverse(right)), middle, right)
        long_sites = max(sum(len(rot) for rot in cycles(word) if len(rot) > 2) for word in changed)
        assert long_sites >= h - m - 8 * 3


if __name__ == '__main__':
    rng = Random(19345)
    total = 0
    for m in range(1, 5):
        ident = tuple(range(m))
        clock = ident[1:] + ident[:1]
        for a in permutations(range(m)):
            for b in permutations(range(m)):
                c = after(clock, inverse(a), inverse(b))
                check((ident, a, b, c), rng)
                total += 1
    for m in range(5, 27):
        ident = tuple(range(m))
        a, b = (tuple(rng.sample(ident, m)) for _ in range(2))
        c = after(ident[1:] + ident[:1], inverse(a), inverse(b))
        check((ident, a, b, c), rng)
        total += 1
    print(f'{total} full-product tables; signed native returns, marked inverse, all references, symmetric-image 3-cycle verified.')
