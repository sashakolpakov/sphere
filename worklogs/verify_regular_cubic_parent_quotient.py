"""Trace the 144 native rectangle returns of the regular cubic parent into F3."""

from collections import Counter
from itertools import combinations, product

from verify_nine_k33_returns import cyclic_word


def gate(bits):
    alpha, beta, epsilon = bits & 1, (bits >> 1) & 1, bits >> 2
    return alpha if epsilon else 2 + beta


def flag_step(shore, bits, colour):
    if colour:
        return shore, bits ^ (1 << (colour - 1)), []
    letter = gate(bits)
    return shore ^ 1, bits, [(-letter if shore else letter)] if letter else []


def voltage_step(site, role):
    """The white Klein generators follow the two actual matching edges."""
    shore, bits, colour = site
    if role == 0:
        return site, []
    flip = 2 if role in (1, 3) else 3
    new_colour = colour ^ flip
    if role in (1, 2):
        return (shore, bits, new_colour), []
    white, at_white, first = flag_step(shore, bits, colour)
    black, at_black, second = flag_step(white, at_white, new_colour)
    return (black, at_black, new_colour), first + second


def main():
    grid = ((0, 0, 0), (0, 1, 2), (0, 3, 4))
    sites = {(bits.bit_count() % 2, bits, colour)
             for bits, colour in product(range(8), range(4))}
    reached = {next(iter(sites))}
    queue = list(reached)
    for site in queue:
        for role in range(1, 5):
            other, forward = voltage_step(site, role)
            back, reverse = voltage_step(other, role)
            assert back == site
            assert not cyclic_word(forward + reverse)
            if other not in reached:
                reached.add(other)
                queue.append(other)
    assert reached == sites

    counts = Counter()
    for i, k in combinations(range(3), 2):
        for j, l in combinations(range(3), 2):
            roles = grid[i][j], grid[k][j], grid[k][l], grid[i][l]
            unseen = sites.copy()
            while unseen:
                first = next(iter(unseen))
                site = first
                word = []
                period = 0
                while site in unseen:
                    unseen.remove(site)
                    period += 1
                    for role in roles:
                        site, steps = voltage_step(site, role)
                        word.extend(steps)
                assert site == first and period == 2
                counts[cyclic_word(word)] += 1

    expected = Counter({(): 128})
    for i, j in combinations(range(4), 2):
        word = ([-i] if i else []) + [j]
        expected[cyclic_word(word)] += 4 if (i, j) in ((0, 1), (2, 3)) else 2
    assert counts == expected
    print("144 two-step rectangle returns: 128 trivial, 16 in six prescribed word classes.")


if __name__ == "__main__":
    main()
