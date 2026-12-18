"""Check binary descent directly on the quartic permutations and row matrix."""

from itertools import permutations
from random import Random

from verify_schreier_fibre_forests import ct, inv


def compose(*ps):
    out = list(range(len(ps[0])))
    for p in reversed(ps):
        out = [p[i] for i in out]
    return tuple(out)


def quartic(p, a):
    n = len(p)
    rot = tuple((i + 1) % n for i in range(n))
    return compose(p, rot, p, inv(a), p, p)


def matrix(p, a):
    n = len(p)
    k = compose(inv(a), p, p)
    rows = []
    for i in range(n):
        j = (p[k[i]] + 1) % n
        rows.append((1 << i) ^ (1 << p[i]) ^ (1 << k[i]) ^ (1 << j))
    return rows


def solve(rows, values):
    pivots = {}
    for bits, val in zip(rows, values):
        while bits:
            i = bits.bit_length() - 1
            if i not in pivots:
                pivots[i] = bits, val
                break
            basis, charge = pivots[i]
            bits ^= basis
            val ^= charge
        else:
            assert val == 0
    x = 0
    for i in sorted(pivots):
        bits, val = pivots[i]
        if (bits & x).bit_count() % 2 != val:
            x |= 1 << i
    return x, len(pivots)


def restriction(p, size):
    out = tuple(p[i] % size for i in range(size))
    if all(j % size == out[i % size] for i, j in enumerate(p)):
        return out
    return None


def verify(p, a, b):
    n = len(p)
    rot = tuple((i + 1) % n for i in range(n))
    mi = lambda f: n - ct(f)
    h = compose(rot, p)
    k = compose(inv(a), p, p)
    assert compose(h, h, inv(a)) == compose(rot, b, inv(p), inv(p))
    if mi(a) + mi(compose(rot, a)) == n - 1:
        assert mi(compose(p, p, inv(k))) + mi(compose(h, p, inv(k))) == n - 1
    if mi(b) + mi(compose(rot, b)) == n - 1:
        assert mi(compose(p, h, k)) + mi(compose(h, h, k)) == n - 1
    rows = matrix(p, a)
    rows[b.index(p[0])] ^= 1
    if solve(rows, [0] * n)[1] != n:
        return 0, 0
    success = failure = 0
    for d in range(1, n // 2 + 1):
        if n % (2 * d):
            continue
        pd, ad, bd = (restriction(f, d) for f in (p, a, b))
        fine_a, fine_b = (restriction(f, 2 * d) for f in (a, b))
        if None in (pd, ad, bd, fine_a, fine_b):
            continue
        expected = (ct(fine_a) + ct(fine_b)) % 2 == 1
        fine_p = restriction(p, 2 * d)
        assert expected == (fine_p is not None)
        if not expected:
            failure += 1
            continue
        q = [pd[i % d] + d * (i // d) for i in range(2 * d)]
        if q[0] != p[0] % (2 * d):
            q[0], q[d] = q[d], q[0]
        endpoint = quartic(q, fine_a)
        bits = [int(x != y) for x, y in zip(endpoint, fine_b)]
        assert bits[:d] == bits[d:] and sum(bits[:d]) % 2 == 0
        theta, rank = solve(matrix(pd, ad) + [1], bits[:d] + [0])
        assert rank == d
        decoded = tuple(
            (q[i] + d * ((theta >> (i % d)) & 1)) % (2 * d) for i in range(2 * d)
        )
        assert decoded == fine_p
        success += 1
    return success, failure


def main():
    rng = Random(1087221)
    test = []
    for n in (2, 4, 6):
        ps = list(permutations(range(n)))
        candidates = ps if n < 6 else rng.sample(ps, 100)
        a_set = [
            a for a in ps if restriction(a, 2) is not None
            and ct(a) + ct([(j + 1) % n for j in a]) == n + 1
        ]
        test.extend((p, a) for p in candidates for a in a_set)
    for n in (8, 16):
        test.extend(
            (tuple((s * i + c) % n for i in range(n)), tuple((a - i) % n for i in range(n)))
            for a in range(n) for c in range(n) for s in (1, -1)
        )
    test.append(((0, 2, 3, 4, 5, 1), tuple(range(6))))
    test.append(((0, 1, 7, 6, 2, 5, 3, 4), (2, 1, 0, 7, 6, 5, 4, 3)))
    counts = [0, 0]
    for p, a in test:
        s, f = verify(p, a, quartic(p, a))
        counts[0] += s
        counts[1] += f
    assert all(counts)
    print(f"Verified {counts[0]} binary reconstructions and {counts[1]} failed sign tests.")


if __name__ == "__main__":
    main()
