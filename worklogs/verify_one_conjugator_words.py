"""Check the two positive systems against the based four return words."""

from itertools import permutations, product
from random import Random

from verify_all_commuting_registers import invariants
from verify_register_first_return import group, hom
from verify_residue_complements import clock, cycles, inv, length, mul
from verify_simultaneous_forest import orbits


def count(*ps):
    return len(set(orbits(*ps)))


def positive(a, b, h):
    name = {i: j for j, c in enumerate(cycles(h), 1) for i in c}
    words = [[name[i] for i in c] for perm in (a, b) for c in cycles(perm)]
    return len(cycles(h)), words


def check(a, b, h, seen):
    n = len(a)
    if count(a, b, h) != 1:
        return
    s = tuple(range(n, 2 * n)) + inv(h)
    r = a + tuple(n + i for i in inv(b))
    v = inv(s)
    p = mul(inv(a), h, a)
    k = mul(inv(b), a)
    ell = mul(p, inv(h), k)
    assert mul(v, r, s, r) == k + tuple(n + i for i in mul(a, ell, inv(a)))
    components = count(h, p, k)
    oa, ob = count(a, b), count(mul(h, a, inv(h)), b)

    def c(x):
        return len(cycles(x))

    defect = length(k) + length(ell) - 2 * (c(h) - 1)
    lower = 2 * n + 1 - c(h) - c(a) - c(b) - c(k) - c(ell) + oa + ob
    exact = components == 1 and defect == 0
    nonab = n <= 3 and exact
    (free, diag), num = group(r, s, v, nonab)
    assert 2 * free >= 2 * lower >= defect
    assert free >= components - 1
    assert free or exact
    size, words = positive(a, b, h)
    pf, pd = invariants(size, words)
    assert pf >= components - 1
    if not exact:
        seen.add("rank" if components == 1 else "orbits")
        return
    assert (free, diag) == (2 * pf, sorted(pd * 2))
    if nonab:
        sol = hom(size, words, {})
        assert num == sol**2
        if sol > 1:
            seen.add("solutions")
    if pd:
        seen.add("torsion")
    if pf:
        seen.add("free")
    if not pf and not pd:
        seen.add("invertible")
        assert lower == 0
    if len(cycles(mul(inv(h), k))) > 1:
        seen.add("multiple")


def main():
    seen = set()
    for n in range(1, 4):
        for a, b, h in product(permutations(range(n)), repeat=3):
            check(a, b, h, seen)
    rng = Random(611)
    for n in range(4, 9):
        for _ in range(30):
            a, b, h = [tuple(rng.sample(range(n), n)) for _ in range(3)]
            check(a, b, h, seen)
            check(a, mul(a, clock(n)), tuple(range(n)), seen)
            check(a, a, h, seen)
    assert seen == {
        "solutions",
        "torsion",
        "free",
        "invertible",
        "multiple",
        "rank",
        "orbits",
    }, seen
    print("Verified rank bound, free-product invariants and S3 counts.")


if __name__ == "__main__":
    main()
