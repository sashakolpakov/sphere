"""Check the whole cubic doubled-polygon coset and the maximal-genus involution count."""

from itertools import permutations, product
from math import comb, prod
from sys import flags


def cycles(permutation):
    unseen = set(range(len(permutation)))
    while unseen:
        start = min(unseen)
        row = []
        current = start
        while current in unseen:
            row.append(current)
            unseen.remove(current)
            current = permutation[current]
        assert current == start
        yield row


def full_mod_three_rank(rows, generators):
    pivots = {}
    for row in rows:
        column = [0] * generators
        for edge in row:
            column[edge // 3] = (column[edge // 3] + 1) % 3
        for index in range(generators):
            lead = column[index]
            if not lead:
                continue
            if index not in pivots:
                pivots[index] = [(value * lead) % 3 for value in column]
                break
            column = [(a - lead * b) % 3 for a, b in zip(column, pivots[index], strict=True)]
    return len(pivots) == generators


def native_census(g):
    successes = 0
    for grouping in permutations(range(g)):
        for shifts in product(range(3), repeat=g):
            # Edges 3*j + i start at P_j. Tracks 0,1 enter M_j, track 2 enters M_{j-1}.
            successor = []
            for source in range(g):
                for track in range(3):
                    minus = (source - int(track == 2)) % g
                    successor.append(3 * grouping[minus] + (track + shifts[minus]) % 3)
            words = list(cycles(successor))
            passes = full_mod_three_rank(words, g)
            if not any(shifts):
                old_cycles = len(list(cycles(grouping)))
                third = [grouping[(j - 1) % g] for j in range(g)]
                third_cycles = len(list(cycles(third)))
                assert len(words) == 2 * old_cycles + third_cycles
                assert passes == (g + 1 == old_cycles + third_cycles)
            else:
                assert not passes
            if passes:
                assert len(words) >= g + 2
                successes += 1
    catalan = comb(2 * g, g) // (g + 1)
    assert successes == catalan
    print(f"g={g}: {successes} of the full cubic coset have full mod-three rank")


def pairings(sites):
    if not sites:
        yield ()
        return
    head, *rest = sites
    for idx, partner in enumerate(rest):
        remaining = rest[:idx] + rest[idx + 1:]
        for tail in pairings(remaining):
            yield ((head, partner), *tail)


def check_high_genus(r):
    n = 4 * r
    count = 0
    for matching in pairings(range(n)):
        pi = [0] * n
        for x, y in matching:
            pi[x], pi[y] = y, x
        if len(list(cycles([pi[(j - 1) % n] for j in range(n)]))) != 1:
            continue
        pi.append(n)
        g = n + 1
        first = len(list(cycles(pi)))
        second = len(list(cycles([pi[(j - 1) % g] for j in range(g)])))
        assert 2 * first + second == g + 2
        assert g + 1 - first - second == 2 * r
        count += 1
    expected = prod(range(1, n, 2)) // (2 * r + 1)
    assert count == expected
    print(f"g={n + 1}: {count} selected registrations with b1={2 * r} and {n + 3} words")


def main():
    if flags.optimize:
        raise SystemExit("Run without -O so verification assertions are enabled.")
    for g in range(1, 5):
        native_census(g)
    for r in range(1, 4):
        check_high_genus(r)


if __name__ == "__main__":
    main()
