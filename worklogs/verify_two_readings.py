"""Test the maximum-length propagation, including arbitrary cycle mixtures."""

from collections import defaultdict
from itertools import pairwise, permutations, product
from random import Random

from verify_short_commutator import commutes, inv, mul, orbit, parts, read


def terminal(y, z, d):
    lengths = [len(orbit(z, i)) for i in z]
    p, q = min(lengths), max(lengths)
    zi = inv(z)
    x = mul(y, d)
    shifts = [mul(z, d, zi)]
    for _ in range(q - 1):
        shifts.append(mul(zi, shifts[-1], z))
    even = [mul(t, s) for s, t in pairwise(shifts)]
    for perm in even:
        assert perm == x
        x = mul(zi, x, z)
    # A list of zero products generates the trivial group.
    if not even:
        even = [tuple(range(len(z)))]
    reps = parts(even)
    if len(parts([d, z])) == 1:
        assert len(parts(shifts)) <= p
        assert len(reps) <= 2 * p
        if any(i == j for i, j in enumerate(y)):
            assert len(reps) == len(parts(shifts))
    return even, reps


def family_check(y, z, family):
    length = max(len(orbit(z, i)) for i in z)
    rows = {(d, b): read(y, d, b) for d, b in product(family, repeat=2)}
    k = max(len({rows[d, b] for b in family}) for d in family)
    for first in family:
        even, reps = terminal(y, z, first)
        survivors = family
        for r in range(length - 1):
            d = first if r == 0 else survivors[-1]
            table = defaultdict(list)
            for b in survivors:
                table[rows[d, b]].append(b)
            for fibre in table.values():
                for b, c in product(fibre, repeat=2):
                    assert all(commutes(mul(c, b), x) for x in even[: r + 1])
            survivors = max(table.values(), key=len)
        signatures = {tuple(mul(b, survivors[0])[i] for i in reps) for b in survivors}
        assert len(signatures) == len(survivors)
        assert len(family) <= k ** (length - 1) * len(signatures)


def check(n):
    invs = [b for b in permutations(range(n)) if inv(b) == b]
    nontrivial = 0
    for z in permutations(range(n)):
        families = defaultdict(list)
        for b in invs:
            families[mul(b, z, b, inv(z), b)].append(b)
        for y, family in families.items():
            family_check(y, z, family)
            nontrivial += len(family) > 1
    print(f"n={n} nontrivial charts={nontrivial}")


def arbitrary_lengths():
    rng = Random(913)
    cases = 0
    for lengths in ((2, 3), (2, 3, 5), (3, 5, 7), (4, 5, 6), (7, 8, 9, 10)):
        z = []
        for size in lengths:
            base = len(z)
            z.extend([*range(base + 1, base + size), base])
        z = tuple(z)
        for t in range(100):
            order = list(range(len(z)))
            rng.shuffle(order)
            d = list(range(len(z)))
            for i in range(t % 2, len(z) - 1, 2):
                u, v = order[i : i + 2]
                d[u], d[v] = v, u
            d = tuple(d)
            if len(parts([d, z])) != 1:
                continue
            y = mul(d, z, d, inv(z), d)
            terminal(y, z, d)
            cases += 1
    assert cases > 0
    print(f"connected mixed-length examples={cases}")


if __name__ == "__main__":
    for n in range(1, 6):
        check(n)
    arbitrary_lengths()
