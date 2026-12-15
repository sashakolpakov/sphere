"""Compare separate native cones, radial homology and same-fibre component joins."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_native_auxiliary_fold_spheres import native
from verify_planar_edge_fold_gate_criterion import classes, rank, stats
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def components(*maps):
    return classes([c for perm in maps for c in cycles(perm)], len(maps[0]))


def plane_domain(p, b, k):
    return len(cycles(p)) + len(cycles(b)) + len(cycles(compose(p, inverse(b)))) == len(p) + 2*k


def check(p, b, rho):
    m = len(p) // 2
    comp = components(p, b)
    k = len(set(comp))
    if k == 1 or len(set(components(p, b, rho))) != 1 or not plane_domain(p, b, k):
        return None
    gp, rp = stats(p, rho, m)
    gb, rb = stats(b, rho, m)
    if gp or gb:
        return None
    separate_rank = m - rank(rp + rb) - k + 1
    tri = native(p, b, rho)
    ab = tri.homology()
    assert ab.rank() + ab.torsionRank(2) == separate_rank
    sphere = tri.isSphere()
    while k > 1:
        d = next(i for i, j in enumerate(rho) if comp[i] != comp[j])
        h = rho[d]
        x = inverse(p)[d]
        new = list(p)
        new[x], new[h] = new[h], new[x]
        p = tuple(new)
        comp = components(p, b)
        k -= 1
        assert len(set(comp)) == k and plane_domain(p, b, k)
        genus, rows = stats(p, rho, m)
        assert genus == 0 and m - rank(rows + rb) == separate_rank + k - 1
    joined = native(p, b, rho)
    assert joined.homology() == ab and joined.isSphere() == sphere
    return sphere


if __name__ == "__main__":
    for m in (1, 2, 3):
        n = 2*m
        rho = tuple(i ^ 1 for i in range(n))
        perms = list(permutations(range(n)))
        rng = Random(44715)
        pairs = (product(perms, repeat=2) if m <= 2 else
                 ((rng.choice(perms), rng.choice(perms)) for _ in range(10000)))
        answers = Counter()
        for p, b in pairs:
            answer = check(p, b, rho)
            if answer is not None:
                answers[answer] += 1
        assert answers[True]
        print(m, "sphere tables", answers[True], "other tables", answers[False], flush=True)
