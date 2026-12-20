"""Compare rational windows and the orbit bound in the positive extension."""

from random import Random

from verify_five_directed_returns import parts
from verify_three_layer_character_defects import rank
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def check(a, b, beta, k, d, rng, *, klein=False):
    n = len(a)
    assert d == mul(inv(a), k, inv(b), k, beta)
    assert mul(k, d) == mul(d, k) and mul(k, k) == perm(n)
    alpha = mul(inv(b), k, beta)
    assert alpha == mul(k, a, d)
    rows = []
    for i in range(n):
        j = d[i]
        rows.append([i + 1, k[i] + 1])
        rows.append(
            [i + 1, beta[k[i]] + 1, -beta[i] - 1, -j - 1, -a[k[j]] - 1, a[j] + 1]
        )
    cyclesums = []
    for orbit in parts(d):
        rows.append([z for i in orbit for z in (beta[i] + 1, -a[i] - 1)])
        cyclesums.append([i + 1 for i in orbit])
    anti = n - rank(rows)
    for mode in [0, 1]:
        ks, ls, p = [[0] * n for _ in range(3)]
        for orbit in parts(d):
            m = len(orbit)
            shift = orbit.index(k[orbit[0]])
            assert shift == 0 or shift * 2 == m
            delta = rng.choice([-1, 1])
            length = shift + m * mode
            while length < 2:
                length += m
            for j, i in enumerate(orbit):
                assert k[i] == orbit[(j + shift) % m]
                ks[i] = length
                ls[i] = 2 * length + delta
                p[i] = orbit[(j + delta) % m]

        def run(i, length, p=p):
            walk = []
            for _ in range(length):
                walk.append(i + 1)
                i = p[i]
            return walk

        words = [
            run(i, ls[i]) + [-v for j in (beta[i], alpha[i]) for v in run(j, ks[j])]
            for i in range(n)
        ]
        assert n - rank(words + cyclesums) == anti
        assert n - rank(words) >= anti
    if not klein:
        return anti
    assert beta == inv(a)
    s = mul(inv(a), inv(a), b, a)
    c = mul(a, b, a)
    plus, minus = mul(a, k, inv(a)), mul(inv(a), k, a)
    assert k == mul(plus, minus)
    assert d == mul(minus, inv(c), plus)
    assert mul(s, k) == mul(k, s)
    assert transitive(a, s) and cycles(a) + cycles(s) == n + 1
    excess = 1 + cycles(k) - len(parts(a, k)) - len(parts(s, k))
    assert anti >= excess >= 0
    constraint = [[i + 1, -a[i] - 1] for i in range(n)]
    constraint += [[c[i] + 1, -k[c[i]] - 1, -i - 1, k[i] + 1] for i in range(n)]
    assert n - rank(constraint) - len(parts(a, k)) == excess
    # On the f variables all the anti-mode rows must follow.
    substitutions = [
        [t for j in row for t in (j, (-1 if j > 0 else 1) * (k[abs(j) - 1] + 1))]
        for row in rows
    ]
    assert rank(constraint + substitutions) == rank(constraint)
    return excess


def regular(rng, m, length):
    """Three periodic matchings on a star of A cycles."""
    n = m * length
    a = perm(n, *[tuple(range(j, j + length)) for j in range(0, n, length)])
    s = perm(n, tuple(range(0, n, length)))
    b = mul(a, a, s, inv(a))
    z = tuple((i + m // 2) % m for i in range(m))
    order = rng.sample(range(m // 2), m // 2)
    pairs = []
    for i, j in zip(order[::2], order[1::2]):
        if rng.randrange(2):
            j = z[j]
        pairs.extend(((i, j), (z[i], z[j])))
    w = perm(m, *pairs)
    rows = [z, w, mul(z, w)]
    k = tuple(rows[j % 3][i] * length + j for i in range(m) for j in range(length))
    d = mul(inv(a), k, inv(b), k, inv(a))
    assert check(a, b, inv(a), k, d, rng, klein=True) >= m // 4


def mixed(rng, m):
    """Each A cycle has one third fixed names of K and two thirds moved."""
    n = m * 12
    a = perm(n, *[tuple(range(j, j + 12)) for j in range(0, n, 12)])
    s = perm(n, tuple(range(0, n, 12)))
    b = mul(a, a, s, inv(a))
    k = tuple(
        12 * i + ((j + 6) % 12 if j % 3 else j) for i in range(m) for j in range(12)
    )
    d = mul(inv(a), k, inv(b), k, inv(a))
    check(a, b, inv(a), k, d, rng, klein=True)


if __name__ == "__main__":
    rng = Random(137492)

    def random_perm(n):
        return tuple(rng.sample(range(n), n))

    for n in range(1, 26):
        for _ in range(4):
            a, b, d = [random_perm(n) for _ in range(3)]
            k = list(range(n))
            for orbit in parts(d):
                if len(orbit) % 2 == 0 and rng.randrange(2):
                    for j, i in enumerate(orbit):
                        k[i] = orbit[(j + len(orbit) // 2) % len(orbit)]
            k = tuple(k)
            beta = mul(k, b, k, a, d)
            check(a, b, beta, k, d, rng)
    for m in [4, 8]:
        for length in [3, 9]:
            regular(rng, m, length)
    for m in [1, 2, 3]:
        mixed(rng, m)
    print("100 window checks and 7 periodic Klein checks passed.")
