"""Check region Euler counts, restriction ranks and copy symmetries of passing shuffles."""
from itertools import combinations, permutations, product
from random import Random

from verify_complementary_matching_forests import orbit_labels
from verify_forest_enrichment_of_return_orders import first_return
from verify_incidence_path_splices import cycles
from verify_mixed_face_port_maps import compose, inverse


def orbits(*rows):
    groups = {}
    for i, label in enumerate(orbit_labels(*rows)):
        groups.setdefault(label, []).append(i)
    return list(groups.values())


def nc(p, r):
    return len(cycles(p))+len(cycles(compose(inverse(p), r))) == len(r)+1


def check(a, k, r, sites):
    n = len(r)
    l, q = compose(inverse(a), r), compose(inverse(k), r)
    ar, kr = first_return(a, sites), first_return(k, sites)
    d = compose(inverse(kr), ar)
    size = len(sites)
    rshort = tuple((i+1) % size for i in range(size))

    def extend(short):
        result = list(range(n))
        for i, value in enumerate(short):
            result[sites[i]] = sites[value]
        return tuple(result)

    assert nc(ar, rshort) and nc(kr, rshort)
    wa, wk = (compose(inverse(extend(p)), r) for p in (ar, kr))
    regions = list(orbits(wa, wk))
    o = len(list(orbits(ar, kr)))
    assert len(regions) == 1+len(cycles(d))-o
    types = {}
    for region in regions:
        inside = set(region)
        assert all(l[i] in inside and q[i] in inside for i in region)
        assert any(i in sites for i in region)
        ordered = sorted(region)
        key = (tuple(ordered.index(l[i]) for i in ordered),
               tuple(ordered.index(q[i]) for i in ordered),
               tuple(i in sites for i in ordered))
        types.setdefault(key, []).append(ordered)
    symmetries = []
    for copies in types.values():
        if len(copies) < 2:
            continue
        gamma = list(range(n))
        for u, v in zip(*copies[:2]):
            gamma[u], gamma[v] = v, u
        assert compose(gamma, l) == compose(l, gamma) and compose(gamma, q) == compose(q, gamma)
        symmetries.append(gamma)
    ncomp = len(list(orbits(a, k)))
    passing = 0
    for short in permutations(range(size)):
        tau = extend(short)
        new_r, new_a, new_k = (compose(tau, p) for p in (r, a, k))
        if len(cycles(new_r)) != 1 or len(list(orbits(new_a, new_k))) != ncomp:
            continue
        cell_count = len(cycles(new_a))+len(cycles(new_k))+len(cycles(compose(inverse(new_k), new_a)))
        if cell_count != n+2*ncomp:
            continue
        aa, kk = compose(short, ar), compose(short, kr)
        assert first_return(new_a, sites) == aa and first_return(new_k, sites) == kk
        assert len(list(orbits(aa, kk))) == o
        assert len(cycles(aa))+len(cycles(kk)) == len(cycles(ar))+len(cycles(kr))
        for gamma in symmetries:
            rim = compose(gamma, new_r, gamma)
            extra = compose(rim, inverse(r))
            assert all(extra[i] == i for i in range(n) if i not in sites)
            assert compose(rim, inverse(l)) == compose(gamma, new_a, gamma)
            assert compose(rim, inverse(q)) == compose(gamma, new_k, gamma)
        passing += 1
    return passing


def main():
    rng = Random(731)
    checked = passing = 0
    for n in range(1, 8):
        r = tuple((i+1) % n for i in range(n))
        stock = [p for p in permutations(range(n)) if nc(p, r)]
        if n <= 4:
            inputs = ((a, k, sites) for a, k in product(stock, repeat=2)
                      for m in range(1, n+1) for sites in combinations(range(n), m))
        else:
            inputs = ((rng.choice(stock), rng.choice(stock), tuple(sorted(rng.sample(range(n), rng.randrange(1, 6)))))
                      for _ in range(130))
        for a, k, sites in inputs:
            passing += check(a, k, r, sites)
            checked += 1
    print(f"{checked} seeds and selected subsets; {passing} successful red-planar shuffles.")


if __name__ == "__main__":
    main()
