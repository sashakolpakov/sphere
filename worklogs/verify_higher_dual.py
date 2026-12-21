"""Free-word and numerical checks for the uniform higher-root representation."""

from itertools import product
from random import Random

from verify_higher_roots import inverse, reduce
from verify_partial_higher_roots import complete, valid
from verify_ternary_cubic import cycles, mul, perm


def power(w, exponent):
    if exponent < 0:
        return power(inverse(w), -exponent)
    return reduce(*([w] * exponent))


def shifts(t):
    return (1, 1, 2) if t == 1 else (3, 3, 3)


def test_free_potentials(t):
    m = (1,)
    u = [(2,), (3,), (4,)]
    v = [(5,), (6,), (7,)]
    starts = [0]
    for distance in shifts(t):
        starts.append(starts[-1] + 1 + 3 * distance)
    assert starts.pop() == 15 * t

    def potential(i):
        j = i % 3
        q, a = divmod(i - starts[j], 15)
        return reduce(power(m, q), v[j] if a == 0 else u[j])

    def h(i):
        return reduce(inverse(potential(i)), potential(i - 1))

    def r(i):
        return reduce(h(i), h(i - 1), h(i - 2))

    mon = [reduce(inverse(z), inverse(m), z) for z in u]
    x = [
        reduce(inverse(u[i]), power(m, -t if i == 0 else 0), u[i - 1]) for i in range(3)
    ]
    for j, b in enumerate(starts):
        a = b + 3
        w = reduce(inverse(u[j]), v[j])
        assert h(a) == x[j] and h(b) == reduce(inverse(w), x[j])
        assert r(a) == w and r(b) == reduce(inverse(w), mon[j])
        assert all(not r(a + 3 * k) for k in range(1, 4))
        assert mon[j - 1] == reduce(inverse(x[j]), mon[j], x[j])
        assert reduce(x[j], x[j - 1], x[j - 2]) == power(mon[j], t)


def test_digons(length):
    x = [(k + 1,) for k in range(length)]
    for f in product(range(2), repeat=length):
        if all(f):
            continue
        d, t, mon = [], [], []
        for j in range(length):
            k = next(h for h in range(1, length + 1) if not f[j - h])
            d.append(power(x[j - k], (-1) ** (k - 1)))
            t.append(reduce(x[j], d[j]))
        for j in range(length):
            mon.append(reduce(x[j], x[j - 1], d[j - 1], d[j]))
            if f[j - 1] or (length % 2 == 0 and sum(f) == length - 1):
                assert mon[j] == reduce(x[j], x[j - 1])
            a, b = x[j - 1], reduce(inverse(t[j]), x[j])
            ra, rb = t[j - 1], reduce(inverse(t[j]), mon[j])
            assert reduce(a, b) == power(ra, f[j - 1])
            assert reduce(inverse(a), ra, a) == rb
            assert reduce(inverse(b), rb, b) == ra


def expand(sigma, y, powers):
    """Use Y order for the pieces, then invert each for the slot construction."""
    sig, pieces = list(sigma), []

    def cut(row, k):
        p = len(sig)
        sig.extend((p + 1, p))
        return row[:k] + (p,), row[k:] + (p + 1,)

    for row, t in zip(cycles(y), powers, strict=True):
        while len(row) > 3:
            r, row = cut(row, 2)
            pieces.append((r, 1))
        for _ in range(1 if t is None else abs(t - 1)):
            r, row = cut(row, 1)
            pieces.append((r, None if t is None else 2 * (t > 1)))
        pieces.append((row, 1))
    assert valid(tuple(sig), mul(sig, sig), perm(len(sig), *(r for r, _ in pieces)))
    return sig, pieces


def test_slots(sigma, y, powers):
    sig, pieces = expand(sigma, y, powers)
    z = sum(abs(t or 0) for t in powers)
    assert len(pieces) <= 2 * len(y) + z
    starts, ends, active = {}, {}, {}
    for k, (row, t) in enumerate(pieces):
        assert t == 1 or len(row) == 2
        b = 0
        for h, step in enumerate(shifts(2 if t == 2 else 1)):
            left, right = 15 * k + b, 15 * k + (b + 3) % 15
            if h < len(row):
                i = row[-h]
                starts[i], ends[i] = left, right
            elif t is not None:
                active[right] = right
            b = (b + 1 + 3 * step) % 15
        assert b == 0
    for j in range(len(sig)):
        a, b = ends[j], starts[sig[j]]
        active[a], active[b] = b, a
    x = perm(
        15 * len(pieces),
        *(tuple(range(15 * i, 15 * i + 15)) for i in range(len(pieces))),
    )
    assert complete(x, mul(x, x, x), active) is not None


def main():
    for t in (1, 2):
        test_free_potentials(t)
    for n in range(1, 9):
        test_digons(n)
    rng = Random(1296)
    seen = set()
    for n in range(2, 9):
        for _ in range(80):
            sigma = tuple(rng.sample(range(n), n))
            y = tuple(rng.sample(range(n), n))
            if not valid(sigma, mul(sigma, sigma), y):
                continue
            values = [rng.choice([None, -2, 0, 1, 2, 3]) for _ in cycles(y)]
            test_slots(sigma, y, values)
            seen.update(values)
            if len(seen) == 6:
                break
    assert seen == {None, -2, 0, 1, 2, 3}
    print(
        "Uniform slots, completions, free potential identities and digon powers agree."
    )


if __name__ == "__main__":
    main()
