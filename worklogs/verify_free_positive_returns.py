"""Compare three returns in the free mother, positive words and block descent."""

from itertools import permutations, product
from random import Random

from verify_all_commuting_registers import based, invariants
from verify_one_conjugator_words import count, positive
from verify_register_first_return import hom
from verify_residue_complements import cycles, inv, length, mul


def data(u, v):
    w = mul(inv(v), u, v)
    z = mul(inv(u), w)
    return count(u, w) == 1 and length(z) == 2 * len(cycles(u)) - 2, z


def check(u, v, seen, base=None):
    ok, z = data(u, v)
    if not ok:
        return
    n = len(u)
    raw = based((u, v), [(1,), (2,), (2, 1, -2, -1)])
    size, rows = positive(v, v, u)
    model = invariants(size, rows)
    assert invariants(2 * n, raw) == model
    if n <= 6:
        num = hom(size, rows, {})
        assert hom(2 * n, raw, {}) == num
        if num > 1:
            seen.add("nontrivial")
    if base:
        x, y, m = base
        for alpha, beta in [(u, x), (v, y)]:
            assert all(j // m == beta[i // m] for i, j in enumerate(alpha))
        down, k = data(x, y)
        assert down
        eu = m * len(cycles(x)) - len(cycles(u))
        ez = m * len(cycles(k)) - len(cycles(z))
        assert 2 * eu + ez == 2 * m - 2
        if eu:
            seen.add("moving")
        if ez:
            seen.add("commutator")
        if model == (0, []):
            assert invariants(*positive(y, y, x)) == (0, [])
            seen.add("descent")


def layers(t, vs, seen):
    b, m = len(vs), len(t)
    u = tuple(range(m, b * m)) + t
    v = tuple(j * m + x for j, r in enumerate(vs) for x in r)
    end = mul(inv(t), vs[0], t)
    ds = [mul(inv(y), x) for x, y in zip(vs, [*vs[1:], end], strict=True)]
    z = tuple(j * m + x for j, r in enumerate(ds) for x in r)
    assert data(u, v)[1] == z
    if b == 2:
        h = inv(t)
        a, beta = vs
        p = mul(inv(a), h, a)
        k = mul(inv(beta), a)
        ell = mul(p, inv(h), k)
        assert ds == [k, mul(h, inv(p), inv(k))]
        assert length(ell) == length(ds[-1])
        assert invariants(*positive(v, v, u)) == invariants(*positive(a, beta, h))
    if (
        count(t, *vs) == 1
        and sum(map(length, ds)) == 2 * len(cycles(t)) - 2
        and invariants(*positive(v, v, u)) == (0, [])
    ):
        assert data(u, v)[0]
    check(u, v, seen, (tuple((i + 1) % b for i in range(b)), tuple(range(b)), m))


def main():
    seen = set()
    for m in range(1, 4):
        for a, b, t in product(permutations(range(m)), repeat=3):
            layers(t, [a, b], seen)
    rng = Random(3193)
    for m in range(2, 6):
        for _ in range(15):
            t, *vs = [tuple(rng.sample(range(m), m)) for _ in range(4)]
            layers(t, vs, seen)
            check(t, vs[0], seen)
    assert seen == {"descent", "moving", "commutator", "nontrivial"}
    print("Verified positive presentation, doubling and projected return budget.")


if __name__ == "__main__":
    main()
