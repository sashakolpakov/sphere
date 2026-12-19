"""Check marked four-cycle tests against all sites of the dihedral table."""

from random import Random

from verify_auxiliary_split_return_matchings import count, table
from verify_split_three_bank_cycle import cyclic, first_return
from verify_unrestricted_dihedral_returns import (
    cycles,
    inv_word,
    inverse,
    mul,
    orbit_labels,
    permutation,
    plane,
    reduced,
    regina_group,
)


def expand(tau, v):
    n = len(tau)
    prev = inverse(tau)
    m = 13 * n

    def x(i, j):
        return 4 * n + 9 * i + j - 1

    slots = (
        [list(range(x(i, 1), x(i, 5))) for i in range(n)]
        + [[x(i, 5)] for i in range(n)]
        + [[x(i, 6), x(i, 7)] for i in range(n)]
        + [[x(i, 8), x(i, 9)] for i in range(n)]
    )
    C = []
    D = []
    for i, j in enumerate(prev):
        C.extend([(x(i, 1), x(i, 5)), (x(i, 2), x(j, 6)), (x(i, 3), x(j, 9))])
        D.extend([(x(i, 2), x(i, 8)), (x(i, 3), x(j, 7)), (x(i, 4), x(j, 5))])
    c, d = permutation(m, C), permutation(m, D)
    z = permutation(m, [[a for i in row for a in [i, *slots[i]]] for row in cycles(v)])
    return c, d, z


def product_plane(v, rotation):
    # The imported plane() uses the inverse-first convention.
    return plane(inverse(v), rotation)


def check(tau, v):
    n = len(tau)
    m = 4 * n
    prev = inverse(tau)
    U = permutation(m, [(i, n + i, 2 * n + j, 3 * n + j) for i, j in enumerate(prev)])
    W = permutation(m, [(i, 3 * n + i, 2 * n + j, n + j) for i, j in enumerate(prev)])
    nu = tuple(h * n + i for h in range(4) for i in (tau if h % 2 == 0 else prev))
    c, d, z = expand(tau, v)
    p, l = c, mul(c, mul(d, c))
    f = mul(z, mul(d, c))
    for small, big in ((U, c), (W, d), (nu, mul(d, c))):
        perm = mul(z, big)
        assert first_return(perm, range(m)) == mul(v, small)
        assert count(perm) == count(mul(v, small))
    assert product_plane(v, U) == plane(z, c)
    assert product_plane(v, W) == plane(z, d)
    if count(f) != count(v):
        return False
    letter, H, rows = reduced(p, l, f, 0)
    a, b, aa, bb = [[letter.get(j * n + i, 0) for i in range(n)] for j in range(4)]
    words = [[-aa[prev[j]], bb[i], -aa[j], a[i]] for i, j in enumerate(prev)]
    words.extend([[-a[i], b[i]] for i in range(n)])
    words.extend([[-b[tau[i]], aa[i]] for i in range(n)])
    words.extend([[-bb[tau[i]], aa[j]] for i, j in enumerate(prev)])
    for orb in cycles(z):
        raw = []
        short = []
        for i in reversed(orb):
            raw += H[c[i]] + inv_word(H[i])
            if i < m:
                short += words[i]
        assert cyclic(raw) == cyclic([x for x in short if x])
    if not product_plane(v, U) or not product_plane(v, W):
        return False
    if regina_group(len(rows), rows).countGenerators():
        return False
    assert plane(f, p) and plane(f, l)
    return True


def main():
    rng = Random(727)
    for n in range(1, 10):
        for _ in range(20):
            tau = tuple(rng.sample(range(n), n))
            v = tuple(rng.sample(range(4 * n), 4 * n))
            check(tau, v)
    for pi in [
        (0, 2, 1),
        (0, 3, 5, 1, 6, 2, 4),
        (0, 6, 5, 4, 3, 2, 1),
        (0, 2, 1, 4, 3, 6, 5, 8, 7),
    ]:
        n = len(pi)
        tau = tuple((i + 1) % n for i in range(n))
        unit = tuple(range(n))
        assert orbit_labels(pi, mul(inverse(tau), mul(pi, tau)))[1] == 1
        data = table(pi, [[unit], [unit]])
        v = mul(data.s, data.r)
        assert count(v) == 2 * n + 1
        nu = tuple(
            h * n + i for h in range(4) for i in (tau if h % 2 == 0 else inverse(tau))
        )
        assert count(mul(v, nu)) == 4 * count(mul(pi, tau)) - 1
        assert check(tau, v) == (count(mul(pi, tau)) == (n + 1) // 2)
    print(
        "Verified both rotations, the marked group words and the matching cycle formula."
    )


if __name__ == "__main__":
    main()
