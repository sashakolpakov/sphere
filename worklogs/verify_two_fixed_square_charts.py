"""Verify the simultaneous root joins and both fixed charts of the cubic equation."""

from itertools import permutations, product

from verify_four_cycle_rotations import (
    count,
    cycles,
    inverse,
    mul,
    orbit_labels,
    regina_group,
)
from verify_three_cycle_transfer_of_squares import repeat


def lift(p, sheets):
    n = len(sheets[0])
    return tuple(8 * sheets[i][s] + p[i] for s in range(n) for i in range(8))


def switches(y, z):
    n = len(y)
    lab = list(range(n))
    result = []
    for p, a in [(mul(z, inverse(y)), 3), (inverse(z), 7)]:
        for cycle in cycles(p):
            for s in cycle:
                t = p[s]
                x, b = lab[s], lab[t]
                if x != b:
                    result.append((8 * s + a, 8 * t + a))
                    lab = [x if i == b else i for i in lab]
    assert len(result) == n - 1
    return result


def build(y, z, k):
    n = len(y)
    assert mul(k, k) == mul(y, mul(k, z))
    assert orbit_labels(y, z)[1] == 1
    assert count(y) + count(z) + count(mul(z, inverse(y))) == n + 2
    unit = tuple(range(n))
    sigma = repeat((2, 5, 6, 4, 7, 1, 0, 3), n)
    red = repeat((1, 0, 3, 2, 5, 4, 7, 6), n)
    b = (3, 2, 1, 0, 7, 6, 5, 4)
    ki, zi = inverse(k), inverse(z)
    blue = lift(b, (k, k, ki, ki, z, z, zi, zi))
    assert mul(blue, blue) == tuple(range(8 * n))
    assert mul(red, blue) == mul(blue, red)
    raw = mul(sigma, blue)
    at3 = mul(z, inverse(y))
    for s in unit:
        j = 8 * s + 3
        for _ in range(5):
            j = raw[j]
        assert j == 8 * at3[s] + 3 and raw[8 * s + 7] == 8 * zi[s] + 7
    target = lift(b, (unit, unit, unit, unit, z, inverse(y), y, zi))
    change = lift(
        tuple(range(8)),
        tuple([k, mul(k, k), unit][i] for i in (0, 1, 0, 2, 2, 1, 0, 2)),
    )
    assert mul(change, blue) == mul(target, change)
    assert count(raw) == n + 2
    sigma = list(sigma)
    inv = list(inverse(sigma))
    for a, c in switches(y, z):
        s, t = inv[a], inv[c]
        sigma[s], sigma[t] = c, a
        inv[a], inv[c] = t, s
    sigma = tuple(sigma)
    assert mul(change, sigma) == mul(sigma, change)
    assert count(sigma) == 2 * n + 1
    for p in [red, blue, target]:
        assert count(mul(sigma, p)) == 2 * n + 1
        assert orbit_labels(sigma, p)[1] == 1
    return sigma, red, blue


def test(y, z, k, group=True):
    sigma, red, blue = build(y, z, k)
    n = len(y)
    names, number = orbit_labels(sigma)
    assert number == 2 * n + 1
    v = {names[8 * s]: s + 1 for s in range(n)}
    w = {names[8 * s + 1]: n + s + 1 for s in range(n)}
    values = {**v, **w, names[3]: 0}
    assert len(values) == 2 * n + 1
    words = []
    for s in range(n):
        for start in [8 * s, 8 * s + 4]:
            a, b, c, d = (
                values[names[j]]
                for j in (start, red[start], blue[red[start]], blue[start])
            )
            words.append([i for i in (-c, b, -a, d) if i])
    short = []
    for i, j in enumerate(k):
        assert words[2 * i] == [-j - 1, n + 1 + i, -i - 1]
        assert words[2 * i + 1] == [-z[i] - 1, n + 1 + i]
        short.append([i + 1, j + 1, -z[i] - 1])
    if group:
        old = regina_group(2 * n, words)
        new = regina_group(n, short)
        assert str(old.abelianisation()) == str(new.abelianisation())
        assert bool(old.countGenerators()) == bool(new.countGenerators())


def check_extra_relators():
    from verify_four_cycle_rotations import permutation

    k = permutation(6, [(0, 4, 2), (1, 3)])
    z = permutation(6, [(1, 2), (3, 4, 5)])
    y = mul(mul(k, k), inverse(mul(k, z)))
    sigma, red, blue = build(y, z, k)
    assert not regina_group(
        6, [[i + 1, k[i] + 1, -z[i] - 1] for i in range(6)]
    ).countGenerators()

    def rows(data):
        return [tuple(map(int, s)) for s in data.split()]

    v = rows("523410 135402 420351 501432 251043 410253")
    t = rows("450312 201345 012345 025341 213045 023145")
    h = [mul(a, mul(inverse(b), inverse(a))) for a, b in zip(v, t, strict=True)]
    w = [mul(v[z[i]], mul(b, b)) for i, b in enumerate(t)]
    unit = tuple(range(6))
    letter = {}
    ext = {}
    for i in range(6):
        for d, val in enumerate([v[i], w[i], v[i], unit, unit, w[i], v[i], unit]):
            letter[8 * i + d] = val
    for i in range(6):
        for start, sq in [(8 * i, h[i]), (8 * i + 4, t[i])]:
            sites = (start, red[start], blue[red[start]], blue[start])
            a, b, c, d = [letter[j] for j in sites]
            q = mul(inverse(c), b)
            assert mul(sq, sq) == mul(q, mul(inverse(a), d))
            twist = mul(inverse(q), mul(sq, q))
            ext.update(
                zip(sites, [inverse(twist), twist, inverse(sq), sq], strict=True)
            )
    for row in cycles(sigma):
        prod = unit
        for j in row:
            prod = mul(ext[j], prod)
        assert prod == unit
    gens = v + t
    assert all(count(g) % 2 == 0 for g in gens)
    closure = {unit}
    queue = [unit]
    for g in queue:
        for h in gens:
            p = mul(g, h)
            if p not in closure:
                closure.add(p)
                queue.append(p)
    assert len(closure) == 360


def main():
    check_extra_relators()
    for n in range(1, 5):
        for k, z in product(permutations(range(n)), repeat=2):
            y = mul(mul(k, k), inverse(mul(k, z)))
            if (
                count(y) + count(z) + count(mul(z, inverse(y))) == n + 2
                and orbit_labels(y, z)[1] == 1
            ):
                test(y, z, k)
    from verify_universal_symmetric_extensions import construct, flag_matchings, regina

    for example in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        raw = flag_matchings(example)
        rows = (tuple(range(len(raw[0]))), *raw)
        b, y, z, _, _ = construct(tuple(rows[i] for i in (3, 0, 2, 1)))
        k = mul(b, z)
        test(y, z, k, False)
    print(
        "Verified both fixed charts, root transports, square words and the A6 quotient."
    )


if __name__ == "__main__":
    main()
