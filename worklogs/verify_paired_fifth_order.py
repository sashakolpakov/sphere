"""Check the two determinant factors, with and without reversing involutions."""

from random import Random

from verify_fifth_order_orbits import cycles, det, iv, mul, system


def factor(a, p):
    counts = cycles(a)
    obs = cycles(p)
    e = len(obs)
    assert len(counts) == 2 * e and all(len(o) == 5 for o in counts)
    D = [
        tuple(sum((-1) ** j for j, i in enumerate(o) if i in row) for o in obs)
        for row in counts
    ]
    used = set()
    loc = {}
    d = []
    for i, w in enumerate(D):
        if i in used:
            continue
        j = next(
            (
                j
                for j in range(i + 1, len(counts))
                if j not in used and all(x == -y for x, y in zip(D[j], w))
            ),
            None,
        )
        if j is None:
            assert abs(det(system(a, p))) != 1
            return
        for k in counts[i] + counts[j]:
            loc[k] = len(d)
        used.update([i, j])
        d.append(w)
    Q = [[0] * e for _ in range(e)]
    for i in range(e):
        Q[i][i] = -5
    for row in obs:
        b = [0] * e
        for i in row:
            j = loc[i]
            b = [int(j == k) - v for k, v in enumerate(b)]
            for k, v in enumerate(b):
                Q[j][k] += v
        assert not any(b)
    assert all(Q[j][k] == -Q[k][j] for j in range(e) for k in range(e))
    for i in range(e):
        Q[i][i] += 1
    assert abs(det(system(a, p))) == det(d) ** 2 * det(Q)
    return det(Q), abs(det(d))


def build(pairs, rng):
    a = [0] * (2 * len(pairs))
    for j in range(0, len(pairs), 5):
        for v in zip(*pairs[j : j + 5]):
            x = rng.sample(v, 5)
            for i, h in zip(x, x[1:] + x[:1]):
                a[i] = h
    return tuple(a)


if __name__ == "__main__":
    rng = Random(83)
    skew = False
    for e in [1, 2, 3]:
        n = 10 * e
        p = tuple(i // 10 * 10 + (i + 1) % 10 for i in range(n))
        for k in range(16):
            # Place the two signed halves of each p-cycle into pairs.
            pairs = []
            for h in range(0, n, 10):
                x = list(range(h + 1, h + 10, 2))
                if k % 2:
                    rng.shuffle(x)
                else:
                    x.reverse()
                for i, j in zip(range(h, h + 10, 2), x):
                    pairs.append((i, j) if rng.randrange(2) else (j, i))
            rng.shuffle(pairs)
            a = build(pairs, rng)
            q, d = factor(a, p)
            if d and k % 2 == 0:
                assert q == 1
            if d and q > 1:
                skew = True
            factor(mul(mul(iv(p), a), p), p)
    assert skew
    print("Checked both determinant factors and nonzero skew obstructions.")
