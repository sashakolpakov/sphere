"""Verify the three-rail parity bound with arbitrary paired interval lengths."""

from itertools import accumulate, product
from math import gcd
from random import Random

from verify_cubic_square_root_rails import inverse
from verify_modular_corner_returns import cycles


def check(mate, length, shift, mirror):
    k = len(mate)
    offsets = [0, *accumulate(length)]
    n = 3 * offsets[-1]

    def dart(rail, i, t):
        return 3 * (offsets[i] + t % length[i]) + rail

    root = [None] * n
    pair_gcd = []
    phase_gcd = []
    for i, j in enumerate(mate):
        assert i != j and mate[j] == i and length[i] == length[j]
        assert (mirror[i] + mirror[j] - 1) % length[i] == 0
        if i < j:
            pair_gcd.append(gcd(length[i], shift[i] + shift[j]))
        phase_gcd.append(gcd(length[i], mirror[i] - shift[i]))
        for t in range(length[i]):
            root[dart(0, i, t)] = dart(1, j, t + shift[i])
            root[dart(1, j, t)] = dart(0, i, t + 1 - shift[i])
            root[dart(2, i, t)] = dart(2, j, t + mirror[i])
    cuts = [(root[v] - 3) % n for v in root]
    conjugate = [(v - 1) % n for v in root]
    head = [conjugate[v] for v in inverse(cuts)]
    cut_length = n - len(cycles(cuts))
    returns = len(cycles(conjugate))
    head_cycles = len(cycles(head))
    assert cut_length == 3 * (k - 1)
    assert returns == 1 + sum(pair_gcd) + sum(phase_gcd) - k
    untouched = (sum(max(0, g - 2) for g in pair_gcd)
                 + sum(max(0, h - 3) for h in phase_gcd))
    assert head_cycles >= untouched
    deviation = abs(returns - cut_length - 1)
    assert 4 * head_cycles >= k - 2 * (3 + deviation)
    return int(deviation == 0)


if __name__ == '__main__':
    passing_counts = 0
    for ell in range(1, 10):
        for f, ff, g in product(range(ell), repeat=3):
            passing_counts += check([1, 0], [ell, ell], [f, ff], [g, 1 - g])
    rng = Random(109)
    for k in (4, 12, 40):
        for _ in range(100):
            sites = list(range(k))
            rng.shuffle(sites)
            mate = [None] * k
            length = [None] * k
            mirror = [None] * k
            for i, j in zip(sites[::2], sites[1::2]):
                mate[i], mate[j] = j, i
                length[i] = length[j] = rng.randint(1, 16)
                mirror[i] = rng.randrange(length[i])
                mirror[j] = 1 - mirror[i]
            shifts = [rng.randrange(ell) for ell in length]
            passing_counts += check(mate, length, shifts, mirror)
    assert passing_counts > 0
    print(f'Checked all shift triples through length nine and 300 mixed actions; '
          f'{passing_counts} met the required C-cycle count.')
