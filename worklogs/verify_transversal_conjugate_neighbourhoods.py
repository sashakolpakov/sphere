"""Compare the transversal formulas with native sphere recognition and distance."""
from functools import cache
from itertools import combinations, permutations, product
from math import comb, prod

from verify_cyclic_linear_forest_spheres import binary_rank
from verify_growing_common_power_roots import (
    boundary_euler, compose, connected, cycles, native_table, orbit_names, relative,
)


def first_return(row, sites):
    indices = {site: j for j, site in enumerate(sites)}
    result = []
    for site in sites:
        j = row[site]
        while j not in indices:
            j = row[j]
        result.append(indices[j])
    return tuple(result)


def embed(row, sites, degree):
    out = list(range(degree))
    for j, site in enumerate(sites):
        out[site] = sites[row[j]]
    return tuple(out)


@cache
def trial(a, b, x):
    rows = (x, relative(a, x), relative(b, x))
    rank = binary_rank(sum(1 << i for i in c) for row in rows for c in cycles(row))
    return len(x) - rank, native_table(a, relative(x, b), x).isSphere()


def catalan_product(row):
    return prod(comb(2 * len(c), len(c)) // (len(c) + 1) for c in cycles(row))


def check_anchor(a, b, all_rows):
    n = len(a)
    face_row = relative(a, b)
    faces = cycles(face_row)
    references = tests = positives = 0
    for seed in all_rows:
        if len(cycles(relative(a, seed))) + len(cycles(relative(b, seed))) != n + len(faces):
            continue
        references += 1
        for marks in product(*[(None, *face) for face in faces]):
            sites = tuple(v for v in marks if v is not None)
            sigma = first_return(seed, sites)
            hits = 0
            for tau in permutations(range(len(sites))):
                mixed = compose(sigma, tau)
                components = len(set(orbit_names(tau, mixed).values()))
                residual = len(tau) - len(cycles(tau)) - len(cycles(mixed)) + components
                x = compose(seed, embed(tau, sites, n))
                actual_rank, sphere = trial(a, b, x)
                assert (actual_rank, sphere) == (residual, residual == 0)
                hits += sphere
                tests += 1
            assert hits == catalan_product(sigma)
            positives += hits
    assert references == catalan_product(face_row)
    return tests, positives


def cover_distance(face_row, y):
    faces = tuple(map(set, cycles(face_row)))
    runs = tuple(map(set, cycles(y)))
    cover = next(k for k in range(1, len(runs) + 1)
                 if any(all(any(f & c for c in chosen) for f in faces)
                        for chosen in combinations(runs, k)))
    return len(y) - len(runs) - len(faces) + cover


def check_distance(face_row, y, all_rows):
    faces = tuple(map(set, cycles(face_row)))
    exact = cover_distance(face_row, y)
    def allowed(tau):
        support = {i for i, j in enumerate(tau) if i != j}
        return all(len(f & support) <= 1 for f in faces)
    assert exact == min(len(y) - len(cycles(relative(tau, y))) for tau in all_rows if allowed(tau))


def check_arbitrary_seed(a, b, seed):
    n = len(seed)
    tests = 0
    for mask in range(1 << n):
        sites = tuple(i for i in range(n) if mask & (1 << i))
        rows = [first_return(row, sites) for row in (seed, relative(a, seed), relative(b, seed))]
        distance, p, r = min((len(sites) - len(cycles(relative(rows[i], rows[j]))),
                              rows[i], rows[3 - i - j])
                             for i, j in combinations(range(3), 2))
        for tau in permutations(range(len(sites))):
            u, v = compose(p, tau), compose(r, tau)
            count = len(set(orbit_names(u, v).values()))
            rank = len(sites) - len(cycles(u)) - len(cycles(v)) + count
            x = compose(seed, embed(tau, sites, n))
            assert rank <= trial(a, b, x)[0] + distance
            tests += 1
    return tests


PADDING = ((0, 1, 3, 2), (2, 3, 1, 0), (1, 0, 2, 3))


def direct_sum(left, right):
    return tuple(left) + tuple(j + len(left) for j in right)


def geodesic_seeds(a, b):
    face_count = len(cycles(relative(a, b)))
    return [z for z in permutations(range(len(a)))
            if len(cycles(relative(a, z))) + len(cycles(relative(b, z))) == len(a) + face_count]


def check_join(a, b, all_rows):
    d = len(a)
    link = list(range(d + 4))
    link[0], link[d] = link[d], link[0]
    aa, bb = [compose(link, direct_sum(row, extra)) for row, extra in zip((a, b), PADDING)]
    assert connected(aa, bb) and boundary_euler((tuple(range(d + 4)), aa, bb)) == 2
    base_seeds = geodesic_seeds(a, b)
    extra_seeds = geodesic_seeds(*PADDING[:2])
    seeds = [compose(link, direct_sum(z, w)) for z, w in product(base_seeds, extra_seeds)]
    assert len(set(seeds)) == catalan_product(relative(aa, bb))
    for x in all_rows:
        xx = compose(link, direct_sum(x, PADDING[2]))
        assert trial(a, b, x) == trial(aa, bb, xx)
        old = min(cover_distance(relative(a, b), relative(z, x)) for z in base_seeds)
        new = min(cover_distance(relative(aa, bb), relative(z, xx)) for z in seeds)
        assert new == old + 1


if __name__ == "__main__":
    for n in range(1, 5):
        all_rows = list(permutations(range(n)))
        identity = all_rows[0]
        comparisons = positives = anchors = 0
        for a, b in product(all_rows, repeat=2):
            check_distance(a, b, all_rows)
            if connected(a, b) and boundary_euler((identity, a, b)) == 2:
                checks, hits = check_anchor(a, b, all_rows)
                comparisons += checks
                positives += hits
                anchors += 1
        print(n, anchors, comparisons, positives, "native tables", trial.cache_info().currsize)
        trial.cache_clear()
    for n in range(1, 4):
        rows = list(permutations(range(n)))
        for a, b in product(rows, repeat=2):
            if connected(a, b) and boundary_euler((rows[0], a, b)) == 2:
                check_join(a, b, rows)
    print("four-sheet transfer checked for all original anchors and partners through degree 3")
    totals = 0
    for n in range(1, 4):
        rows = list(permutations(range(n)))
        for a, b in product(rows, repeat=2):
            if connected(a, b) and boundary_euler((rows[0], a, b)) == 2:
                totals += sum(check_arbitrary_seed(a, b, z) for z in rows)
    check_join(*PADDING[:2], [PADDING[2]])
    print("arbitrary seed, subset and permutation checks", totals)
