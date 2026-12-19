"""Check the free substitution and the induced first return on the five-site copies."""

from random import Random

from verify_complementary_positive_systems import positive_group
from verify_split_cubic_clock import product, pure, reverse
from verify_three_block_twisted_square import cycles, inverse, word_rows
from verify_three_block_twisted_square import product as mul
from verify_twisted_square_cycles import check

Y = (1, 0, 3, 2, 4)
Z = (1, 3, 2, 4, 0)
D = (1, 4, 0, 3, 2)
K = (1, 2, 3, 0, 4)
EXPS = (0, -1, -2, 1, 2)


def run(t):
    m = len(t)
    v = list(t), [(i + 1,) for i in range(m)]
    powers = {0: pure(list(range(m))), 1: v, 2: product(v, v)}
    for q in (1, 2):
        powers[-q] = reverse(powers[q])

    def copy(a):
        return tuple(5 * i + r for i in range(m) for r in a)

    y, z, k = map(copy, [Y, Z, K])
    rho = list(range(5 * m))
    for i in range(m - 1):
        j = 5 * i + 4
        rho[j], rho[j + 1] = j + 1, j
    k = mul(rho, k)
    d = []
    words = []
    for i in range(m):
        for r, q in enumerate(EXPS):
            p, w = powers[q]
            d.append(5 * p[i] + D[r])
            words.append(w[i])
    data = (d, words)
    assert product(data, data) == product(pure(z), data, pure(y))
    d = tuple(d)
    rows, c, err = check(y, k, z, d)
    assert err == tuple(range(5 * m))
    x = [words[i] for i in inverse(d)]
    fv, wv = powers[-1]
    fw, ww = powers[1]
    ports = [5 * i for i in range(m)] + [5 * i + 4 for i in range(m)]
    swap = [ports.index(rho[p]) for p in ports]
    f = product(pure(swap), (fv + [j + m for j in fw], wv + ww))
    assert word_rows(c, x) == word_rows(*f)
    count = len(cycles(f[0]))
    assert (count >= m + 1) == (t == list(range(m)))
    if m <= 5 and count >= m + 1:
        g = positive_group(rows)
        g.simplify()
        assert not g.countGenerators()


if __name__ == "__main__":
    rng = Random(8317)
    for m in [1, 2, 3, 4, 5, 13, 29, 61]:
        samples = [list(range(m)), list(range(1, m)) + [0]] + [
            rng.sample(range(m), m) for _ in range(4)
        ]
        for t in samples:
            run(t)
    print("Checked powers, full returns and the two-row reduction through degree 61.")
