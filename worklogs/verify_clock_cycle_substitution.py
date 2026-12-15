"""Compare the insertion criterion with abelianized six-word Schreier presentations."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb


def cycles(permutation):
    unseen = set(range(len(permutation)))
    result = []
    while unseen:
        start = min(unseen)
        cycle = []
        i = start
        while i in unseen:
            unseen.remove(i)
            cycle.append(i)
            i = permutation[i]
        result.append(cycle)
    return result


def inverse(permutation):
    result = [0] * len(permutation)
    for i, j in enumerate(permutation):
        result[j] = i
    return result


def transitive(rows):
    reached = {0}
    while True:
        grown = reached.union(*(set(row[i] for i in reached) for row in rows))
        if reached == grown:
            return len(reached) == len(rows[0])
        reached = grown


def six_word_nullity(rows):
    """Rank of H1 over F2 of the connected labelled Schreier presentation."""
    n = len(rows[0])
    inverse_rows = list(map(inverse, rows))
    relations = {}
    for a, b in ((0, None), (1, None), (2, None), (0, 1), (0, 2), (1, 2)):
        following = [rows[a][i] if b is None else inverse_rows[b][rows[a][i]]
                     for i in range(n)]
        for circuit in cycles(following):
            vector = 0
            for i in circuit:
                vector ^= 1 << (a * n + i)
                if b is not None:
                    vector ^= 1 << (b * n + following[i])
            while vector:
                lead = vector.bit_length()
                if lead not in relations:
                    relations[lead] = vector
                    break
                vector ^= relations[lead]
    return 2 * n + 1 - len(relations)


def insert(rows, sites, clock):
    x, y, z = rows
    n = len(x)
    x_new = list(x) + list(range(n, n + len(sites)))
    y_new = list(y) + [y[i] for i in sites]
    for j, i in enumerate(sites):
        y_new[i] = n + j
    z_new = list(z) + [n + j for j in inverse(clock)]
    return x_new, y_new, z_new


def compatible(rows, sites, clock):
    _, y, z = rows
    back = inverse(z)
    returns = cycles([back[j] for j in y])
    index = {i: j for j, i in enumerate(sites)}
    for circuit in returns:
        marked = [index[i] for i in circuit if i in index]
        if not marked:
            continue
        positions = {j: k for k, j in enumerate(marked)}
        if any(clock[j] not in positions for j in marked):
            return False
        sub = [positions[clock[j]] for j in marked]
        combined = [(dest + 1) % len(marked) for dest in sub]
        if len(cycles(sub)) + len(cycles(combined)) != len(marked) + 1:
            return False
    return True


def check_all(n):
    sym = list(permutations(range(n)))
    counts = Counter()
    for rows in product(sym, repeat=3):
        if not transitive(rows):
            continue
        old_nullity = six_word_nullity(rows)
        for k in range(1, n + 1):
            for sites in combinations(range(n), k):
                for clock in permutations(range(k)):
                    new_nullity = six_word_nullity(insert(rows, sites, clock))
                    good = compatible(rows, sites, clock)
                    if good:
                        assert new_nullity == old_nullity
                    else:
                        assert new_nullity > 0
                    counts[good] += 1
    return counts


def check_count(n):
    long_cycle = tuple((i + 1) % n for i in range(n))
    rows = (long_cycle, tuple(range(n)), long_cycle)
    for k in range(1, n + 1):
        sites = tuple(range(k))
        count = sum(compatible(rows, sites, clock) for clock in permutations(range(k)))
        assert count == comb(2 * k, k) // (k + 1)


if __name__ == "__main__":
    for degree in range(1, 4):
        counts = check_all(degree)
        print(f"degree {degree}: {counts[True]} compatible, {counts[False]} incompatible")
    check_count(7)
    print("Single-cycle Catalan counts agree through seven marks.")
