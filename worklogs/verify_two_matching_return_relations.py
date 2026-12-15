"""Check simultaneous subdivisions using the six full Schreier-word families."""

from itertools import combinations, permutations, product

from verify_clock_cycle_substitution import compatible, cycles, inverse, six_word_nullity, transitive


def batch(rows, sources, p, q):
    x, y, z = rows
    n = len(x)
    new_y = list(y) + [y[i] for i in sources]
    for k, i in enumerate(sources):
        new_y[i] = n + k
    return (list(x) + [n + k for k in inverse(p)], new_y,
            list(z) + [n + k for k in inverse(q)])


def is_matching(perm):
    return all(perm[j] == i for i, j in enumerate(perm))


def count_small(n):
    cases = 0
    sym = list(permutations(range(n)))
    for rows in product(sym, repeat=3):
        if not transitive(rows):
            continue
        old_rank = six_word_nullity(rows)
        x, y, z = rows
        for k in range(1, n + 1):
            matchings = [p for p in permutations(range(k)) if is_matching(p)]
            for sites in combinations(range(n), k):
                allowed_p = [p for p in matchings if compatible((z, y, x), sites, p)]
                allowed_q = [q for q in matchings if compatible(rows, sites, q)]
                for p, q in product(allowed_p, allowed_q):
                    new_rank = six_word_nullity(batch(rows, sites, p, q))
                    assert new_rank <= old_rank
                    cases += 1
    return cases


def rotation_example(h):
    n = 2 * h + 1
    x, y, z = ([] for _ in range(3))
    for step, row in ((1, x), (0, y), (2, z)):
        row.extend(n + (i - step) % n for i in range(n))
        row.extend((i + step) % n for i in range(n))
    positive = list(range(0, n, 2))
    negative = sorted([n - 1, *range(1, n, 2)], reverse=True)
    sources = positive + [n + i for i in negative]
    perm = []
    for block in (positive, negative):
        offset = len(perm)
        perm.extend(offset + (j - 1) % len(block) for j in range(len(block)))
    old = (x, y, z)
    assert compatible((z, y, x), sources, perm) and compatible(old, sources, perm)
    new = batch(old, sources, perm, perm)
    assert six_word_nullity(old) == 2 * h
    assert six_word_nullity(new) == 0

    # Directly read the short old intervals from both banks.
    def intervals(start, marks, direction, jump):
        i = start
        word = []
        while not word or i not in marks:
            word.append(i)
            i = (i + direction * jump) % n
        return i, word

    killed = set()
    for marks, sign in ((positive, 1), (negative, -1)):
        for start in marks:
            end1, word1 = intervals(start, marks, sign, 1)
            end2, word2 = intervals(start, marks, sign, 2)
            assert end1 == end2
            if word2 == [start] and len(word1) == 2:
                killed.add(word1[1])
    assert set(range(n - 1)) <= killed
    return len(new[0])


def factorial_family(b):
    """Compare the predicted old and new nullities for every permutation f."""
    count = 0
    n = 2 * b
    pi = [(i + 1) % n for i in range(n)]
    sites = list(range(0, n, 2))
    clock = [(j - 1) % b for j in range(b)]
    for f in permutations(range(b)):
        tau = [0] * n
        for i, j in enumerate(f):
            tau[2 * i] = 2 * j + 1
            tau[2 * j + 1] = (2 * i + 2) % n
        def bank_involution(return_order):
            return [n + j for j in inverse(return_order)] + list(return_order)
        x, y, z = map(bank_involution, (pi, range(n), tau))
        old = x, y, z
        rank = b - len(cycles(f))
        assert six_word_nullity(old) == 2 * rank
        assert compatible((z, y, x), sites, clock) and compatible(old, sites, clock)
        new = batch(old, sites, clock, clock)
        assert six_word_nullity(new) == rank
        assert sorted(map(len, cycles(new[0]))) == sorted([2] * n + [b])
        count += 1
    return count


if __name__ == '__main__':
    for n in range(1, 4):
        print(f"degree {n}: {count_small(n)} compatible pairs of partial matchings")
    for h in (1, 2, 3, 4, 8, 16, 32):
        print(f"rank {2*h} to zero on {rotation_example(h)} final sheets")
    for b in (3, 4, 5, 6):
        print(f"b = {b}: {factorial_family(b)} factorial-family parents")
