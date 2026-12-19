"""Check the flow characters and interval decoder in two Schreier square models."""

from itertools import permutations
from random import Random

from verify_complementary_matching_forests import number
from verify_seven_block_lifts import cycles, inverse, mul
from verify_two_clock_cycle_flows import rank_mod


def forest(rotation, transport):
    n = len(rotation)
    q = mul(rotation, rotation, rotation)
    e = {i for i in range(n) if transport[transport[i]] != q[i]}
    cuts = e | {i for i in range(n) if transport[i] in e}
    orbits = cycles(q)
    label = {j: v for v, orbit in enumerate(orbits) for j in orbit}
    dirty = {label[i] for i in cuts}
    r = tuple(label[rotation[o[0]]] for o in orbits)
    t = tuple(i if i in dirty else label[transport[o[0]]] for i, o in enumerate(orbits))
    assert mul(r, r, r) == tuple(range(len(r))) and mul(t, t) == tuple(range(len(t)))
    assert all(label[transport[j]] in dirty for i in dirty for j in orbits[i])
    recovered = [None] * n
    for i, orbit in enumerate(orbits):
        if i not in dirty:
            origin = transport[orbit[0]]
            assert label[origin] == t[i]
            for j in orbit:
                recovered[j] = origin
                origin = q[origin]
    start = {q[i] for i in cuts}
    for source in start:
        j, dest = source, transport[source]
        while True:
            recovered[j] = dest
            j, dest = q[j], q[dest]
            if j in start:
                break
    assert tuple(recovered) == transport
    rank = sum(j > i for i, j in enumerate(t)) - len(cycles(r)) + number(r, t)
    # Rows equating or killing the pulled-back y variables. Their exact nullity
    # checks conservation on both degenerate and ordinary cubic rotations.
    restrictions = []
    for i in range(n):
        for sites in ((i, transport[i]), (i, rotation[i], rotation[rotation[i]])):
            row = [0] * len(r)
            for j in sites:
                row[label[j]] += 1
            restrictions.append(row)
    for i in dirty:
        row = [0] * len(r)
        row[i] = 1
        restrictions.append(row)
    assert len(r) - rank_mod(restrictions, 1009) == rank
    return rank, len(e)


def check_square(d, z):
    n = len(d)
    t = mul(d, z)
    y = mul(d, d, inverse(t))
    defect = mul(inverse(y), z)
    rank, size = forest(d, t)
    rows = []
    for i in range(n):
        row = [0] * n
        row[i] += 1
        row[d[i]] += 1
        row[z[i]] -= 1
        rows.append(row)
    assert size == sum(i != j for i, j in enumerate(defect))
    assert rank <= n - rank_mod(rows, 1009)


def check_seven(k, p, h, unknown):
    n = len(k)
    r = mul(k, unknown)
    t = mul(r, k)
    c = mul(unknown, k, inverse(unknown))
    rho = mul(inverse(unknown), h, unknown)
    assert mul(t, inverse(mul(unknown, k, unknown))) == mul(h, c, h, inverse(c))
    rank, size = forest(r, t)
    assert size <= 2 * sum(i != j for i, j in enumerate(h))
    rows = []
    for i in range(n):
        j, jj = unknown[i], rho[unknown[i]]
        row = [0] * n
        for v, sign in ((i, 1), (j, 1), (jj, -1), (k[jj], 1), (k[i], -1)):
            row[v] += sign
        rows.append(row)
    assert rank <= n - rank_mod(rows, 1009) + n - len(cycles(h))
    assert mul(inverse(r), t) == k and mul(inverse(h), k) == p


def main():
    rng = Random(193)
    for n in range(1, 21):
        names = list(range(n))
        for _ in range(60):
            check_square(tuple(rng.sample(names, n)), tuple(rng.sample(names, n)))
        # An exact cubic/involutive action, followed by a two-site defect.
        d, t = list(names), list(names)
        for i in range(0, n - 2, 3):
            d[i : i + 3] = (i + 1, i + 2, i)
        for i, j in zip(*[iter(rng.sample(names, n))] * 2):
            t[i], t[j] = j, i
        check_square(tuple(d), mul(inverse(d), t))
        if n > 1:
            t[0], t[1] = t[1], t[0]
            check_square(tuple(d), mul(inverse(d), t))
    count = 0
    for n in range(1, 6):
        perms = list(permutations(range(n)))
        k = tuple(range(1, n)) + (0,)
        for p in perms:
            h = mul(k, inverse(p))
            if len(cycles(h)) + len(cycles(p)) != n + 1:
                continue
            for unknown in perms:
                c = mul(unknown, k, inverse(unknown))
                if mul(c, h, unknown, inverse(c)) == p:
                    check_seven(k, p, h, unknown)
                    count += 1
    print(
        f"Verified the universal flow and interval identities and {count} seven-block actions."
    )


if __name__ == "__main__":
    main()
