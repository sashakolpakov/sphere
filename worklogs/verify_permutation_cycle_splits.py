"""Check the zero-join equivalence and a family of native charts requiring joins."""

from functools import cache
from itertools import combinations, permutations
from random import Random

from verify_planar_edge_fold_gate_criterion import classes
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def planar(a, w):
    orbit = classes(cycles(a) + cycles(w), len(w))
    return len(cycles(a)) + len(cycles(w)) + len(cycles(compose(a, w))) == (
        len(w) + 2 * len(set(orbit))
    )


def merge(partition, left, right):
    x, y = sorted((partition[left], partition[right]))
    return tuple(x if value == y else value for value in partition)


def complete_fold(a, b, w):
    n = len(w)
    sides = [classes(cycles(row), n) for row in (a, b)]
    label = classes(cycles(w), n)
    edges = tuple(range(n))
    while True:
        pair = next(
            ((i, j) for i, j in combinations(range(n), 2)
             if label[i] == label[j] and edges[i] != edges[j]
             and any(side[i] == side[j] for side in sides)),
            None,
        )
        if pair is None:
            return len(set(edges)) == len(set(label))
        edges = merge(edges, *pair)
        sides = [merge(side, *pair) for side in sides]


def minimum_double_joins(a, b, w):
    @cache
    def solve(left, right, remaining):
        best = None
        for block in cycles(remaining):
            for i, j in combinations(block, 2):
                after = tuple(j if x == i else i if x == j else x for x in remaining)
                exceptional = left[i] != left[j] and right[i] != right[j]
                score = exceptional + solve(merge(left, i, j), merge(right, i, j), after)
                if best is None or score < best:
                    best = score
                if best == 0:
                    return 0
        return 0 if best is None else best

    return solve(classes(cycles(a), len(w)), classes(cycles(b), len(w)), w)


def barbell_wedge(r):
    a, b, w = [], [], []
    for k in range(r):
        offset = 6 * k
        a.extend(offset + i for i in (1, 2, 0, 4, 5, 3))
        b.extend(offset + i for i in (1, 0, 3, 2, 5, 4))
        w.extend(offset + i for i in (3, 5, 4, 0, 2, 1))
    for k in range(r):
        a[6*k + 2] = 6 * ((k + 1) % r)
    return tuple(a), tuple(b), tuple(w)


def native_table(a, b, w):
    from regina import engine as regina

    table = regina.Triangulation3()
    n = len(w)
    cells = table.newTetrahedra(2*n)
    rows = (range(n), compose(a, inverse(b)), a, compose(a, w))
    for colour, row in enumerate(rows):
        for site, target in enumerate(row):
            cells[site].join(colour, cells[n + target], regina.Perm4())
    return table


def verify_wedges():
    for r in range(1, 5):
        a, b, w = barbell_wedge(r)
        assert planar(a, inverse(b)) and planar(a, w) and planar(b, w)
        assert not complete_fold(a, b, w)
        assert minimum_double_joins(a, b, w) == r
        assert native_table(a, b, w).isSphere()
        print(f"{r} copies, {12*r} tetrahedra, minimum {r} simultaneous joins")
        for pi in permutations(range(r)):
            register = list(range(6*r))
            for i, j in enumerate(pi):
                for left, right in ((0, 3), (1, 5), (2, 4)):
                    u, v = 6*i + left, 6*j + right
                    register[u], register[v] = v, u
            assert planar(a, register) and planar(b, register)
            group = native_table(a, b, register).group()
            assert group.countRelations() == 0
            assert group.countGenerators() == r - len(cycles(pi))


def verify_folding():
    rng = Random(3217)
    checked = 0
    for n in range(2, 8):
        sites = range(n)
        for _ in range(250):
            a, b, w = (tuple(rng.sample(sites, n)) for _ in range(3))
            if planar(a, w) and planar(b, w):
                assert complete_fold(a, b, w) == (minimum_double_joins(a, b, w) == 0)
                checked += 1
    print(f"Compared the two independent predicates on {checked} plane examples")


if __name__ == "__main__":
    verify_folding()
    verify_wedges()
