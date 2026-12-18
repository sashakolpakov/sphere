"""Check multiport attachments simultaneously, including the five-row rank and read-back."""

from itertools import combinations
from math import comb
from random import Random

from verify_folded_double_star_packets import count, mul
from verify_two_step_matching_rotation import cycles, inverse, mod_two_rank


def check(s, length, k, rng):
    h = 2 * s * k + 2
    n = h + k * length
    assert h > length
    ident = list(range(n))
    a = ident.copy()
    b = ident.copy()
    tau = ident.copy()
    opts = [x for x in combinations(range(1, length), s)
            if all((i - j) % 2 for i, j in zip(x, x[1:]))]
    assert len(opts) == comb((length+s-1)//2, s) + comb((length+s-3)//2, s)
    for start, size in [(0, h)] + [(h + j * length, length) for j in range(k)]:
        a[start], a[start+1] = start+1, start
        for i in range(size):
            b[start+i] = start + (i+1) % size
    for j in range(k):
        picks = rng.choice(opts)
        phase = rng.randrange(s)
        for i in range(s):
            x = 2 * (j*s+i+1)
            y = h + j*length + picks[(phase-i) % s]
            tau[x], tau[y] = y, x
    c = mul(b, tau)
    assert count(c) == 1+k*(s-1)
    assert mul(inverse(b), c) == tuple(tau)
    assert count(mul(c, mul(b, a))) == 1
    assert all(inverse(c)[b[x]] == tau[x] for x in range(2, h, 2))
    table = (ident, a, b, c)
    relators = []
    for i, j in combinations(range(4), 2):
        if (i,j) == (1,3):
            continue
        for orbit in cycles(mul(inverse(table[j]), table[i])):
            mask = sum(1 << x for x in orbit)
            relators.append((mask << (n*i)) | (mask << (n*j)))
    assert mod_two_rank(relators) == 2*n+1


if __name__ == '__main__':
    rng = Random(134258)
    count_cases = 0
    for s, length, k in [(1,6,4),(3,10,3),(5,14,3),(7,12,2)]:
        for _ in range(8):
            check(s, length, k, rng)
            count_cases += 1
    print(f'{count_cases} multi-donor programs; cycle counts, five-row binary ranks and every marked partner verified.')
