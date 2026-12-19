"""Compare inverse pairings, table returns and the C2 * Z * C2 presentation."""

from itertools import permutations
from random import Random

from verify_five_directed_returns import parts, plane
from verify_one_common_fixed_site import allowed, cofactor, words
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive
from verify_universal_slot_lifts import TABLE, defect, family

MOTHER = [(1,), (3,), (2,), (1, 2), (2, 3), (1, 2, 3)]


def check(a, u, d, b):
    n = len(a)
    r = n // 2
    v = mul(d, u)
    labels = {i: j for j, c in enumerate(parts(a), 1) for i in c}
    back = inv(u)
    extra = []
    for i, j in parts(d):
        extra.append([-labels[back[i]], labels[i], -labels[back[j]], labels[j]])
    assert family(words(a, u, v, [labels[i] - 1 for i in range(n)])) == family(extra)
    reduced = nullity((perm(r),), extra + [[1]])
    assert (cofactor(a, u, v, 0) is not None) == (reduced == 0)
    if not reduced:
        assert transitive(a, v)
    numerical = cycles(v) + cycles(mul(v, a)) == r + 2
    assert (numerical and not reduced) == (allowed(a, u, v) and not reduced)
    if transitive(a, v) and plane(a, v):
        assert defect((a, u, v), TABLE) == defect((a, u, d), MOTHER) == reduced
    # Insert a common fixed point and then recover the original action.
    flip = perm(n + 1, (b, n))
    aa = a + (n,)
    uu, vv = (mul(g + (n,), flip) for g in (u, v))
    assert mul(uu, inv(vv)) == d + (n,)
    assert inv(uu)[n] == inv(vv)[n] == b
    assert allowed(aa, uu, vv) == allowed(a, u, v)
    assert defect((aa, uu, vv), TABLE) == defect((a, u, v), TABLE)

    def delete(g):
        return tuple(g[i] if g[i] != n else g[n] for i in range(n))

    assert (delete(uu), delete(vv)) == (u, v)


def main():
    rng = Random(2306)
    count = 0
    for n in (2, 4, 6, 8):
        a = perm(n, *[(i, i + 1) for i in range(0, n, 2)])
        for u in permutations(range(n)):
            if n == 8 and rng.randrange(32):
                continue
            if not transitive(a, u) or not plane(a, u):
                continue
            p = tuple(rng.sample(range(n), n))
            d = mul(inv(p), a, p)
            check(a, u, d, rng.randrange(n))
            count += 1
    print("Mother, inverse equations, common-site suppression and group ranks", count)


if __name__ == "__main__":
    main()
