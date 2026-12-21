"""Compare constructive partial completions with the original mixed permutations."""

from itertools import permutations
from random import Random

from verify_higher_roots import orbits, size
from verify_ternary_cubic import cycles, inv, mul, perm


def complete(x, w, active):
    n = len(x)
    rho = perm(
        2 * n, *(tuple(z for i in c for z in (2 * i, 2 * i + 1)) for c in cycles(w))
    )
    match = list(range(2 * n))
    for i, j in active.items():
        a = 2 * inv(x)[i] + 1
        b = 2 * j
        match[a], match[b] = b, a
    while True:
        comps = orbits(rho, match)
        rot = mul(rho, match)
        empty = {i for i, j in enumerate(match) if i == j}
        if size(w) - n + len(empty) // 2 + size(rot) != 2 * len(comps):
            return None
        pairs = []
        for c in cycles(rot):
            left = [i for i in c if i in empty]
            if left:
                assert all(
                    (a + b) % 2 for a, b in zip(left, left[1:] + left[:1], strict=True)
                )
                pairs.append(left[:2])
        if len(comps) > 1:
            available = [set(c) & empty for c in comps]
            if not all(available):
                return None
            u = next(i for i in available[0] if i % 2 == 1)
            v = next(i for i in available[1] if i % 2 == 0)
        elif pairs:
            u, v = pairs[0]
        else:
            y = tuple(match[2 * inv(x)[i] + 1] // 2 for i in range(n))
            assert all(y[i] == j for i, j in active.items())
            assert valid(x, w, y)
            return y
        match[u], match[v] = v, u


def valid(x, w, y):
    q = mul(y, x)
    p = mul(w, inv(q))
    return len(orbits(p, q)) == 1 and size(p) + size(q) + size(w) == len(x) + 2


def main():
    rng = Random(148)
    seen = set()
    for n in range(1, 12):
        for _ in range(75):
            x = tuple(rng.sample(range(n), n))
            w = list(range(n))
            for row in cycles(x):
                k = rng.choice([i for i in range(1, len(row) + 1) if len(row) % i == 0])
                for i, j in enumerate(row):
                    w[j] = row[(i + k) % len(row)]
            omit = rng.sample(range(n), rng.randint(0, min(n, 5)))
            keep = sorted(set(x) - set(omit))
            active = dict(zip(keep, rng.sample(keep, len(keep)), strict=True))
            witness = complete(x, w, active)
            found = False
            for order in permutations(omit):
                y = active | dict(zip(omit, order, strict=True))
                if valid(x, w, tuple(y[i] for i in range(n))):
                    found = True
                    break
            assert (witness is not None) == found
            seen.add(found)
    assert seen == {True, False}
    print(
        "Partial criterion and constructive completion agree with all mixed-word checks."
    )


if __name__ == "__main__":
    main()
