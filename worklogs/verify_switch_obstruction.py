"""From the repo root run PYTHONPATH=worklogs python3 -B worklogs/verify_switch_obstruction.py."""

from verify_dihedral_conjugator import nullity
from verify_two_hub_rotations import c, cyc, mul, o, orbs


def data(d):
    n = 4 * d + 4
    a = [4 * d] + [4 * i for i in range(d)] + [4 * d + 2]
    b = [x + 1 if x >= 4 * d else x + 2 for x in a]
    q0 = [(4 * i + 1, 4 * i + 3) for i in range(d)] + list(zip(a[:-1], b[1:]))
    q1 = [(4 * i + j, 4 * i + 3 - j) for i in range(d) for j in (0, 1)] + [(a[0], b[0])]
    q2 = [(4 * i + j, 4 * i + 1 + j) for i in range(d) for j in (0, 2)] + [
        (a[-1], b[-1])
    ]
    B = [cyc(n, *rows) for rows in [q0, q1, q2]]
    V = [mul(B[j], B[(j + 1) % 3], B[j]) for j in range(3)]
    S = tuple((i + n) % (3 * n) for i in range(3 * n))
    bb = tuple(i + n * j for j, q in enumerate(B) for i in q)
    v = tuple(i + n * j for j, q in enumerate(V) for i in q)
    assert mul(S, bb, v, bb) == mul(bb, S)
    assert c(S) + c(v) + c(mul(S, v)) == 3 * n + 2 and o(S, v) == 1
    assert c(mul(V[2], V[1], V[0])) == 2 * d + 1
    assert 3 * n + 1 - c(S) - c(v) == 2 * d
    assert all(len({i // n for i in part}) == 1 for part in orbs(bb, v))
    rank = nullity(
        [(i, bb[i]) for i in range(3 * n)]
        + [(i, v[bb[i]], S[i]) for i in range(3 * n)],
        3 * n,
    )
    assert rank == int((d + 1) % 3 == 0)
    return B


def update(perm, labels):
    return [mul(labels[i], inv3(labels[j])) for i, j in enumerate(perm)]


def inv3(p):
    return tuple(p.index(i) for i in range(len(p)))


def verify_group(d):
    from itertools import permutations

    B = data(d)
    n = len(B[0])
    identity = tuple(range(3))
    for g in permutations(range(3)):
        z = [identity, g]
        for _ in range(d):
            z.append(mul(z[-1], inv3(z[-2])))
        labels = [identity] * n
        for i, x in enumerate(z[1:-1]):
            labels[4 * i : 4 * i + 4] = [x, inv3(x), x, inv3(x)]
        out = labels
        for p in B:
            out = update(p, out)
        assert (out == labels) == (z[-1] == identity)


def direct(d):
    from itertools import permutations, product

    B = data(d)
    n = len(B[0])
    count = 0
    for vals in product(permutations(range(3)), repeat=2 * d + 1):
        labels = [tuple(range(3))] * n
        for (i, j), x in zip(
            (row for row in orbs(B[0]) if len(row) == 2), vals, strict=True
        ):
            labels[i] = x
            labels[j] = inv3(x)
        out = labels
        for p in B[1:] + B[:1]:
            out = update(p, out)
        count += out == labels
    assert count == (6 if (d + 1) % 3 == 0 else 1)


if __name__ == "__main__":
    for d in range(1, 101):
        verify_group(d)
    for d in (1, 2):
        direct(d)
    print("Passed 100 three-layer checks, with both small S3 tests.")
