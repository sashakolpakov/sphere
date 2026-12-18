"""Check the unmerged surface formula and its cycle-identification budget."""

from random import Random

from verify_permutation_cycle_splits import native_table, planar
from verify_planar_edge_fold_gate_criterion import classes
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def swap(f, g):
    return tuple(len(f) + j for j in f) + tuple(g)


def orbit_count(a, b):
    return len(set(classes(cycles(a) + cycles(b), len(a))))


def surface_budget(alpha, p, zeta):
    m = len(p)
    nu = compose(inverse(p), zeta)
    delta = compose(alpha, zeta)
    theta = compose(alpha, p)
    assert compose(delta, inverse(nu)) == theta
    components = orbit_count(nu, delta)
    twice_genus = (2*components + m - len(cycles(delta))
                   - len(cycles(nu)) - len(cycles(theta)))
    incidence_rank = len(cycles(theta)) - orbit_count(alpha, p) - components + 1
    assert twice_genus >= 0 and not twice_genus % 2 and incidence_rank >= 0
    return twice_genus + incidence_rank


def singleton_forest(alpha, p, c, zeta, is_zero, is_sphere):
    m = len(p)
    nu = compose(inverse(p), zeta)
    phi = compose(alpha, p)
    delta = compose(alpha, zeta)
    orbits_x = classes(cycles(alpha) + cycles(p) + cycles(c), m)
    orbits_y = classes(cycles(nu) + cycles(c), m)
    vertices = list(range(2*m))
    missing = []
    surplus = 0
    for block in sorted(cycles(c), key=len, reverse=True):
        i = block[0]
        a, b = vertices[orbits_x[i]], vertices[m + orbits_y[i]]
        if a != b:
            vertices = [a if k == b else k for k in vertices]
        elif len(block) > 1:
            surplus += 1
        else:
            missing.append(i)
    d, v = tuple(delta), tuple(nu)
    forest = True
    for k in missing:
        j = inverse(v)[k]
        parents = classes(cycles(d), m)
        assert parents[j] == parents[phi[k]]
        if parents[j] == parents[k]:
            forest = False
            break
        v, d = list(v), list(d)
        v[j], v[k] = v[k], v[j]
        d[j], d[k] = d[k], d[j]
    if forest:
        assert all(v[k] == k for k in missing)
        assert tuple(d) == compose(phi, v)
        assert len(cycles(delta)) - len(cycles(d)) == len(missing)
    if is_zero:
        assert forest
    if surplus == 0:
        assert is_sphere == forest


def random_noncrossing(rng, sites, alpha):
    if len(sites) < 2:
        return
    target = rng.randrange(len(sites))
    if target:
        i, j = sites[0], sites[target]
        alpha[i], alpha[j] = j, i
        random_noncrossing(rng, sites[1:target], alpha)
    random_noncrossing(rng, sites[target+1:], alpha)


def main():
    rng = Random(501477)
    base_count, deformed_count, nonzero = 0, 0, 0
    for m in (4, 5, 6, 7, 8, 10):
        identity = tuple(range(m))
        zeta = identity[1:] + identity[:1]
        b = swap(zeta, inverse(zeta))
        for _ in range(140):
            alpha = list(identity)
            random_noncrossing(rng, identity, alpha)
            alpha = tuple(alpha)
            p = tuple(rng.sample(identity, m))
            x = swap(identity, alpha)
            defect = surface_budget(alpha, p, zeta)
            assert planar(x, inverse(b))
            w0 = swap(p, inverse(p))
            assert planar(x, w0) == planar(alpha, p)
            if not planar(x, w0):
                continue
            assert planar(b, w0)
            base = native_table(x, b, w0)
            assert base.homology().rank() == defect
            assert base.isSphere() == (defect == 0)
            singleton_forest(alpha, p, identity, zeta, defect == 0, base.isSphere())
            base_count += 1
            nonzero += bool(defect)
            c = list(identity)
            for _ in range(rng.randrange(1, 1 + m//2)):
                i, j = rng.sample(identity, 2)
                c[i], c[j] = c[j], c[i]
            w = swap(p, compose(c, inverse(p)))
            if planar(x, w) and planar(b, w):
                deformed = native_table(x, b, w)
                assert deformed.homology().rank() >= defect - (m - len(cycles(c)))
                singleton_forest(alpha, p, c, zeta, deformed.homology().rank() == 0, deformed.isSphere())
                deformed_count += 1
    print("Native unmerged charts:", base_count, "of positive rank:", nonzero)
    print("Planar deformations checked:", deformed_count)


if __name__ == "__main__":
    main()
